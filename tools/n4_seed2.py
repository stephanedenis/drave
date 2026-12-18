#!/usr/bin/env python3
"""n4_seed2.py — N4.14 : stabilité à un second seed (seed=2) du train N4.13.

Pré-enregistre le critère avant toute mesure : POSITIF si exact(E80) seed=2
>= 64/80 (porte N4 >= 80 %), avec base q28 0/80 et fuite 0 ; sinon NÉGATIF
NOMMÉ (NEGATIF_N4_14_SEED2_STABILITE). Le train copie la boucle de
tools/sft_natif.py (800 pas, lot 4, lr 1e-4, terminateur) avec seed=2
(torch.manual_seed(2), random.Random(2)), sans modifier sft_natif.py.
Évaluation par work/n4-sft-142m/eval_split.py sur E80 et E160.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import random
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

CORPUS = RACINE / "work" / "n4-diacritiques" / "corpus_train_augmente.jsonl"
MANIFESTE = RACINE / "work" / "n4-diacritiques" / "manifeste.json"
EVAL_SEED1 = RACINE / "work" / "n4-diacritiques" / "eval_q28-diacritiques.json"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
EVAL_E160 = RACINE / "work" / "n4-couverture" / "eval_tenus_deux_casses.jsonl"
EVAL_SPLIT = RACINE / "work" / "n4-sft-142m" / "eval_split.py"
SFT_REF = RACINE / "tools" / "sft_natif.py"
SORTIE_DEFAUT = RACINE / "work" / "n4-seed2"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-14-seed2.json"
RAPPORT_MD = RACINE / "reports" / "rapport-n4-14-seed2.md"

SEED = 2
N_PAS = 800
LOT = 4
LR = 1e-4
N_ATTENDU = 1264
N_E80 = 80
SEUIL_EXACT_N = 64
REF_SEED1_E80_N = 78
NOM_NEGATIF = "NEGATIF_N4_14_SEED2_STABILITE"
NOM_POSITIF = "POSITIF_N4_14_SEED2"


def sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def ecrire_json_strict(obj: dict, chemin: pathlib.Path) -> None:
    texte = json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    json.loads(texte)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def python_gpu() -> str:
    candidat = pathlib.Path.home() / "gpu-env" / "bin" / "python"
    return str(candidat) if candidat.exists() else sys.executable


def preregistrer(sortie_dir: pathlib.Path) -> dict:
    """Écrit le pré-enregistrement une seule fois (jamais réécrit ensuite)."""
    chemin = sortie_dir / "preregistrement.md"
    sortie_dir.mkdir(parents=True, exist_ok=True)
    if not chemin.exists():
        texte = (
            "# N4.14 — Pré-enregistrement : stabilité au seed 2 du train N4.13\n\n"
            f"**Horodatage d'écriture (UTC)** : {utc()} — rédigé avant tout entraînement seed=2.\n\n"
            "## Question\n"
            "Le run N4.13 (seed interne 1/0) donne 78/80 exact sur E80. Un second seed (2/2) "
            "tient-il le seuil de la porte N4 (>= 80 % exact sur E80) ?\n\n"
            "## Dispositif gelé\n"
            f"- Corpus : `{CORPUS.relative_to(RACINE)}` ({N_ATTENDU} paires), sha256 `{sha256(CORPUS)}`.\n"
            f"- Initialisation : `{INIT_Q28.relative_to(RACINE)}`, sha256 `{sha256(INIT_Q28)}`.\n"
            f"- Boucle : copie de `{SFT_REF.relative_to(RACINE)}` (sha256 `{sha256(SFT_REF)}`), "
            f"seed=2 (`torch.manual_seed(2)`, `random.Random(2)`), {N_PAS} pas, lot {LOT}, "
            f"lr {LR}, terminateur `\\n`, device cuda (GPU 1 : `CUDA_VISIBLE_DEVICES=1`).\n"
            f"- Évaluation : `{EVAL_SPLIT.relative_to(RACINE)}`, greedy 32 octets, arrêt `\\n`.\n"
            f"- E80 : `{EVAL_E80.relative_to(RACINE)}`, sha256 `{sha256(EVAL_E80)}`.\n"
            f"- E160 (indicatif) : `{EVAL_E160.relative_to(RACINE)}`, sha256 `{sha256(EVAL_E160)}`.\n\n"
            "## Critère pré-enregistré\n"
            f"- **Positif** si et seulement si exact(E80) seed=2 >= {SEUIL_EXACT_N}/{N_E80} "
            "(porte N4 >= 80,00 %), avec base q28 = 0/80 et fuite mots tenus = 0.\n"
            f"- Sinon **négatif nommé** `{NOM_NEGATIF}`, sans requalification.\n"
            "- Comparaison descriptive au run N4.13 (seed=1) : 78/80 exact sur E80.\n\n"
            "## Limites (pré-enregistrées)\n"
            "- Deux seeds seulement (un second seed) : pas une preuve de stabilité multi-seed complète.\n"
            "- Un seul corpus, un seul couple lot/lr, 800 pas, E80 = 80 paires, 10 mots tenus.\n"
            "- E160 est indicatif et secondaire (hors critère).\n"
        )
        chemin.write_text(texte, encoding="utf-8")
    libelle = str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin)
    return {"chemin": libelle, "sha256": sha256(chemin), "ecrit_utc": utc()}


def exemple(p: dict, maxlen: int = 128, terminateur: bool = True):
    """Même encodage que tools/sft_natif.py (terminateur = '\\n' final)."""
    q = ("Q: " + p["q"] + "\nR:").encode()
    r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
    ids = (q + r)[:maxlen]
    n_q = min(len(q), len(ids))
    return list(ids), n_q


def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
    """Copie courte de tools/sft_natif.py avec seed=2 (GPU 1 uniquement)."""
    prereg = sortie_dir / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape prereg")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "1":
        raise SystemExit("CUDA_VISIBLE_DEVICES=1 requis")
    import torch
    import torch.nn.functional as F
    from tools.native_model import NativeConfig, NativeModel

    chemin_log = sortie_dir / "train.log"
    debut = utc()
    data = lire_jsonl(CORPUS)
    if len(data) != N_ATTENDU:
        raise AssertionError(f"corpus attendu {N_ATTENDU} paires, trouvé {len(data)}")
    sortie = sortie_dir / "q28-seed2.pt"
    with chemin_log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\nseed={SEED} pas={pas} lot={LOT} lr={LR} terminateur=True\n")
        f.flush()
        torch.manual_seed(SEED)
        ck = torch.load(INIT_Q28, map_location="cpu", weights_only=False)
        cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
                              if k in NativeConfig.__annotations__})
        m = NativeModel(cfg).to("cuda")
        m.load_state_dict(ck["state"], strict=False)
        opt = torch.optim.AdamW(m.parameters(), lr=LR, weight_decay=0.0)
        rng = random.Random(SEED)
        for p in range(1, pas + 1):
            m.train()
            ex = [exemple(rng.choice(data), terminateur=True) for _ in range(LOT)]
            L = max(len(x[0]) for x in ex)
            x = torch.zeros((LOT, L), dtype=torch.long, device="cuda")
            y = torch.full((LOT, L), -100, dtype=torch.long, device="cuda")
            for i, (ids, nq) in enumerate(ex):
                x[i, :len(ids)] = torch.tensor(ids, device="cuda")
                y[i, nq - 1:len(ids) - 1] = torch.tensor(ids[nq:], device="cuda")
            logits = m(x)["logits"]
            perte = F.cross_entropy(logits.reshape(-1, 256), y.reshape(-1),
                                    ignore_index=-100)
            opt.zero_grad(); perte.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
            if p % 100 == 0:
                ligne = f"pas {p} · perte {perte.item():.4f}"
                print(ligne, flush=True)
                f.write(ligne + "\n"); f.flush()
        m.eval()
        torch.save({"config": cfg.__dict__, "state": m.state_dict()}, sortie)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(), "seed": SEED,
        "torch_manual_seed": SEED, "random_seed": SEED,
        "pas": pas, "lot": LOT, "lr": LR, "terminateur": True,
        "cuda_visible_devices": "1",
        "corpus": str(CORPUS.relative_to(RACINE)), "corpus_sha256": sha256(CORPUS),
        "init_q28": str(INIT_Q28.relative_to(RACINE)), "init_q28_sha256": sha256(INIT_Q28),
        "sft_reference": str(SFT_REF.relative_to(RACINE)),
        "sft_reference_sha256": sha256(SFT_REF),
        "prereg_sha256": sha256(prereg),
        "sortie": str(sortie.relative_to(RACINE)), "sortie_sha256": sha256(sortie),
        "log": str(chemin_log.relative_to(RACINE)),
    }
    ecrire_json_strict(info, sortie_dir / "train_meta.json")
    return info


def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
                sortie: pathlib.Path, log: pathlib.Path) -> dict:
    specs = [f"{nom}={chemin.relative_to(RACINE)}" for nom, chemin in jeux]
    cmd = [python_gpu(), str(EVAL_SPLIT), "--modele", str(modele), "--device", "cuda"]
    for spec in specs:
        cmd += ["--jeu", spec]
    cmd += ["--sortie", str(sortie)]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {utc()}\ncommande: {' '.join(cmd)}\n"); f.flush()
        subprocess.run(cmd, cwd=RACINE, env=env, stdout=f,
                       stderr=subprocess.STDOUT, check=True)
        f.write(f"end {utc()}\n")
    return json.loads(sortie.read_text(encoding="utf-8"))


def evaluer(sortie_dir: pathlib.Path) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    modele = sortie_dir / "q28-seed2.pt"
    if not prereg.exists() or not modele.exists():
        raise SystemExit("pré-enregistrement ou modèle seed=2 absent")
    jeux = [("tenus_canonique", EVAL_E80), ("tenus_deux_casses", EVAL_E160)]
    ev_seed2 = lancer_eval(modele, jeux, sortie_dir / "eval_seed2.json",
                           sortie_dir / "eval_seed2.log")
    ev_base = lancer_eval(INIT_Q28, jeux, sortie_dir / "eval_base.json",
                          sortie_dir / "eval_base.log")
    return {"seed2": ev_seed2, "base": ev_base}


def verifier_fuite_corpus() -> dict:
    from tools import generer_consignes_couverture as g
    tenus = json.loads(MANIFESTE.read_text(encoding="utf-8"))["selection"]["liste_mots_tenus"]
    exemples = lire_jsonl(CORPUS)
    f = g.verifier_fuite(exemples, tenus)
    return {
        "mots_tenus": list(tenus),
        "n_paires": len(exemples),
        "occurrences_train": f["occurrences_train"],
        "occurrences_par_mot": f["occurrences_par_mot"],
        "fuite": bool(f["fuite"]),
        "methode": "sous-chaîne insensible à la casse (casefold) sur q + ' ' + r",
    }


def reference_seed1() -> dict:
    d = json.loads(EVAL_SEED1.read_text(encoding="utf-8"))
    def resume(j: dict) -> dict:
        return {"n": j["n"], "exact": j["exact"], "exact_n": j["exact_n"],
                "exact_pct": round(100.0 * j["exact_n"] / j["n"], 2),
                "prefixe": j["prefixe"], "prefixe_n": j["prefixe_n"],
                "prefixe_pct": round(100.0 * j["prefixe_n"] / j["n"], 2)}
    return {
        "source": str(EVAL_SEED1.relative_to(RACINE)),
        "source_sha256": sha256(EVAL_SEED1),
        "modele": d["modele"],
        "seed_interne_torch": 1, "seed_interne_random": 0,
        "e80": resume(d["jeux"]["tenus_canonique"]),
        "e160": resume(d["jeux"]["tenus_deux_casses"]),
    }


def resumer_eval(resultat: dict, jeu: str) -> dict:
    from tools import generer_consignes_couverture as g
    libelle_vers_regle = {r[1]: r[0] for r in g.REGLES}
    j = resultat["jeux"][jeu]
    det = j["details"]
    par_regle: dict[str, dict] = {}
    for d in det:
        regle = libelle_vers_regle.get(d["q"].split(" : ", 1)[0], "inconnue")
        e = par_regle.setdefault(regle, {"n": 0, "exact_n": 0, "prefixe_n": 0})
        e["n"] += 1; e["exact_n"] += int(bool(d["exact"]))
        e["prefixe_n"] += int(bool(d["prefixe"]))
    for e in par_regle.values():
        e["exact"] = f"{e['exact_n']}/{e['n']}"
        e["prefixe"] = f"{e['prefixe_n']}/{e['n']}"
        e["exact_pct"] = round(100.0 * e["exact_n"] / e["n"], 2)
        e["prefixe_pct"] = round(100.0 * e["prefixe_n"] / e["n"], 2)
    echecs = [
        {"q": d["q"], "attendu": d["attendu"], "obtenu": d["obtenu"],
         "prefixe": bool(d["prefixe"]),
         "regle": libelle_vers_regle.get(d["q"].split(" : ", 1)[0], "inconnue")}
        for d in det if not d["exact"]
    ]
    return {
        "jeu": jeu, "n": j["n"], "exact_n": j["exact_n"],
        "prefixe_n": j["prefixe_n"], "exact": j["exact"], "prefixe": j["prefixe"],
        "exact_pct": round(100.0 * j["exact_n"] / j["n"], 2),
        "prefixe_pct": round(100.0 * j["prefixe_n"] / j["n"], 2),
        "par_regle": {r: par_regle[r] for r in g.LIBELLES if r in par_regle},
        "echecs": echecs,
    }


def decider_verdict(e80: dict, base: dict, fuite_occ: int) -> dict:
    exact_n, n = e80["exact_n"], e80["n"]
    if fuite_occ != 0:
        code, positif = "INVALIDE_FUITE", False
        libelle = f"INVALIDE_FUITE : {fuite_occ} occurrence(s) de mots tenus dans le train"
    elif not (base["n"] == N_E80 and base["exact_n"] == 0):
        code, positif = "INVALIDE_CONTROLE_BASE", False
        libelle = (f"INVALIDE_CONTROLE_BASE : base q28 = {base['exact_n']}/{base['n']} "
                   "(attendu 0/80)")
    elif n != N_E80:
        code, positif = "INVALIDE_E80", False
        libelle = f"INVALIDE_E80 : n = {n} (attendu 80)"
    elif exact_n >= SEUIL_EXACT_N:
        code, positif = NOM_POSITIF, True
        libelle = (f"{NOM_POSITIF} : exact(E80) seed=2 = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) >= {SEUIL_EXACT_N}/{N_E80} (80,00 %)")
    else:
        code, positif = NOM_NEGATIF, False
        libelle = (f"{NOM_NEGATIF} : exact(E80) seed=2 = {exact_n}/{n} "
                   f"({e80['exact_pct']:.2f} %) < {SEUIL_EXACT_N}/{N_E80} (80,00 %) "
                   "— porte N4 non tenue au second seed")
    return {
        "code": code, "positif": positif, "negatif_nomme": None if positif else code,
        "libelle": libelle,
        "critere": (f"exact(E80) seed=2 >= {SEUIL_EXACT_N}/{N_E80} (80,00 %), "
                    "avec base q28 0/80 et fuite 0"),
        "exact_n": exact_n, "n": n,
        "seuil_exact_n": SEUIL_EXACT_N, "porte_n4_pct": 80.0,
        "base_exact_n": base["exact_n"], "base_n": base["n"],
        "fuite_occurrences": fuite_occ,
    }


def construire_synthese(ev_seed2: dict, ev_base: dict,
                        prereg_sha256: str | None = None) -> dict:
    e80 = resumer_eval(ev_seed2, "tenus_canonique")
    e160 = resumer_eval(ev_seed2, "tenus_deux_casses")
    base_e80 = resumer_eval(ev_base, "tenus_canonique")
    base_e160 = resumer_eval(ev_base, "tenus_deux_casses")
    fuite = verifier_fuite_corpus()
    ref1 = reference_seed1()
    verdict = decider_verdict(e80, base_e80, fuite["occurrences_train"])
    delta = e80["exact_n"] - ref1["e80"]["exact_n"]
    return {
        "tache": "N4.14",
        "sujet": "stabilité au second seed (seed=2) du train N4.13",
        "mesure_utc": utc(),
        "seed": {"torch_manual_seed": SEED, "random_seed": SEED},
        "hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1"},
        "corpus": {"chemin": str(CORPUS.relative_to(RACINE)),
                   "n": len(lire_jsonl(CORPUS)), "sha256": sha256(CORPUS)},
        "init_q28": {"chemin": str(INIT_Q28.relative_to(RACINE)),
                     "sha256": sha256(INIT_Q28)},
        "preregistrement": {"chemin": "work/n4-seed2/preregistrement.md",
                            "sha256": prereg_sha256},
        "seed2": {"e80": e80, "e160": e160},
        "base_q28": {"e80": base_e80, "e160": base_e160},
        "controles": {
            "base_q28_e80": f"{base_e80['exact_n']}/{base_e80['n']}",
            "base_q28_ok": base_e80["n"] == N_E80 and base_e80["exact_n"] == 0,
            "fuite": fuite, "fuite_ok": fuite["occurrences_train"] == 0,
        },
        "comparaison_seed1": {
            "reference": ref1,
            "seed1_e80_exact_n": ref1["e80"]["exact_n"],
            "seed2_e80_exact_n": e80["exact_n"],
            "delta_seed2_moins_seed1": delta,
            "seed1_e160_exact_n": ref1["e160"]["exact_n"],
            "seed2_e160_exact_n": e160["exact_n"],
        },
        "verdict": verdict,
        "limites": [
            "deux seeds seulement (seed=1 et seed=2) : pas une preuve de stabilité multi-seed complète",
            "un seul corpus (1264 paires), un seul couple lot/lr (4, 1e-4), 800 pas",
            "E80 = 80 paires / 10 mots tenus ; E160 indicatif hors critère",
            "la comparaison a seed=1 réutilise l'évaluation N4.13 existante (78/80)",
        ],
    }


def ligne_en_cours(synthese: dict) -> str:
    v = synthese["verdict"]
    e = synthese["seed2"]["e80"]
    return (
        f"N4.14 seed=2 : {v['code']} — E80 {e['exact']} ({e['exact_pct']:.2f} %), "
        f"base {synthese['controles']['base_q28_e80']}, "
        f"fuite {synthese['controles']['fuite']['occurrences_train']}, "
        f"seed=1 {synthese['comparaison_seed1']['seed1_e80_exact_n']}/80 ; "
        "deux seeds seulement, pas preuve multi-seed complète."
    )


def ecrire_rapports(sortie_dir: pathlib.Path, synthese: dict) -> dict:
    v = synthese["verdict"]
    e80 = synthese["seed2"]["e80"]
    e160 = synthese["seed2"]["e160"]
    c = synthese["controles"]
    s1 = synthese["comparaison_seed1"]
    synthese["fichiers"] = {
        "orchestrateur": "tools/n4_seed2.py",
        "test": "tools/tests/test_n4_seed2.py",
        "preregistrement": "work/n4-seed2/preregistrement.md",
        "modele_seed2": "work/n4-seed2/q28-seed2.pt",
        "train_log": "work/n4-seed2/train.log",
        "train_meta": "work/n4-seed2/train_meta.json",
        "eval_seed2": "work/n4-seed2/eval_seed2.json",
        "eval_base": "work/n4-seed2/eval_base.json",
        "rapport_json": "reports/resultats-n4-14-seed2.json",
        "rapport_md": "reports/rapport-n4-14-seed2.md",
    }
    synthese["ligne_en_cours"] = ligne_en_cours(synthese)
    synthese["commit"] = "aucun"
    synthese["blocage"] = "aucun"
    ecrire_json_strict(synthese, RAPPORT_JSON)
    par_regle = "\n".join(
        f"| {r} | {x['exact']} | {x['exact_pct']:.2f} % |"
        for r, x in e80["par_regle"].items()
    )
    echecs = "\n".join(
        f"- `{x['q']}` : attendu `{x['attendu']}`, obtenu `{x['obtenu']}` "
        f"(règle {x['regle']}, préfixe={x['prefixe']})"
        for x in e80["echecs"]
    ) or "- aucun échec exact sur E80"
    md = f"""# N4.14 — Stabilité au second seed (seed=2) du train N4.13

**Mesure** : {synthese['mesure_utc']} — GPU 1 (`CUDA_VISIBLE_DEVICES=1`), `~/gpu-env/bin/python`.

## 1. Fait
Entraînement du même corpus `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires) depuis
`work/nuit-26-11/q28.pt` avec **seed=2** (`torch.manual_seed(2)`, `random.Random(2)`), 800 pas,
lot 4, lr 1e-4, terminateur `\\n` ; évaluation greedy 32 octets sur E80 et E160.
**Verdict** : `{v['code']}` — E80 seed=2 = **{e80['exact']} ({e80['exact_pct']:.2f} %)**, E160 =
{e160['exact']} ({e160['exact_pct']:.2f} %), seuil pré-enregistré {v['seuil_exact_n']}/80.

## 2. Fichiers
- Créés : `tools/n4_seed2.py`, `tools/tests/test_n4_seed2.py`, `work/n4-seed2/preregistrement.md`,
  `work/n4-seed2/q28-seed2.pt`, `work/n4-seed2/train.log`, `work/n4-seed2/train_meta.json`,
  `work/n4-seed2/eval_seed2.json`, `work/n4-seed2/eval_base.json`,
  `reports/rapport-n4-14-seed2.md`, `reports/resultats-n4-14-seed2.json`.
- Modifiés : aucun. Commit : aucun.

## 3. Mesure
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_seed2.py --etape tout
```
- E80 : seed=2 {e80['exact']} ({e80['exact_pct']:.2f} %) vs seed=1 {s1['seed1_e80_exact_n']}/80
  ({s1['reference']['e80']['exact_pct']:.2f} %) ; delta {s1['delta_seed2_moins_seed1']:+d}.
- E160 (indicatif) : seed=2 {e160['exact']} ({e160['exact_pct']:.2f} %) vs seed=1
  {s1['seed1_e160_exact_n']}/{s1['reference']['e160']['n']}.
- Préfixe E80 seed=2 : {e80['prefixe']} ({e80['prefixe_pct']:.2f} %).

| Règle | Exact E80 seed=2 | % |
|---|---|---|
{par_regle}

Échecs E80 seed=2 :
{echecs}

## 4. Contrôles négatifs
- Base q28 non entraînée sur E80 : **{c['base_q28_e80']}** (attendu 0/80) — ok={c['base_q28_ok']}.
- Fuite mots tenus dans le train : **{c['fuite']['occurrences_train']}** occurrence(s)
  (sous-chaîne insensible à la casse, {c['fuite']['n_paires']} paires) — ok={c['fuite_ok']}.
- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.

## 5. Ce qui pourrait rendre faux
- Instabilité d'optimisation (seed, ordre d'échantillonnage, non-déterminisme CUDA) : un seul
  second seed ne borne pas la variance entre seeds.
- Corpus/E80 de petite taille (1264 paires, 80 paires, 10 mots tenus) : ±1 exemple = ±1,25 point.
- Réutilisation de l'évaluation seed=1 existante (non ré-exécutée ici) pour la comparaison.

## 6. Limites (non testé)
- Plus de deux seeds, autres couples lot/lr, autres pas, autres corpus, autres jeux E80/E160.
- Généralisation zéro-shot, oubli catastrophique, calibration, latence.

## 7. Prochaine action
Répéter le protocole sur au moins 3 seeds supplémentaires (3–5) avec le même pré-enregistrement
et reporter moyenne/écart-type de l'exact E80 avant de conclure à la stabilité multi-seed.

## 8. Diff d'état — ligne pour en-cours (≤ 60 mots)
{synthese['ligne_en_cours']}

## 9. Commit
Aucun (pas de `git add`).

## 10. Blocage
Aucun.
"""
    RAPPORT_MD.write_text(md, encoding="utf-8")
    return synthese


def rapport(sortie_dir: pathlib.Path) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    ev2 = json.loads((sortie_dir / "eval_seed2.json").read_text(encoding="utf-8"))
    evb = json.loads((sortie_dir / "eval_base.json").read_text(encoding="utf-8"))
    synthese = construire_synthese(ev2, evb, sha256(prereg) if prereg.exists() else None)
    if (sortie_dir / "train_meta.json").exists():
        synthese["train_meta"] = json.loads(
            (sortie_dir / "train_meta.json").read_text(encoding="utf-8"))
    synthese["eval_sha256"] = {
        "eval_seed2": sha256(sortie_dir / "eval_seed2.json"),
        "eval_base": sha256(sortie_dir / "eval_base.json"),
    }
    return ecrire_rapports(sortie_dir, synthese)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--etape", choices=["prereg", "entrainer", "evaluer", "rapport",
                                       "tout"], default="tout")
    ap.add_argument("--sortie-dir", default=str(SORTIE_DEFAUT))
    ap.add_argument("--pas", type=int, default=N_PAS)
    a = ap.parse_args()
    sortie_dir = pathlib.Path(a.sortie_dir)
    if not sortie_dir.is_absolute():
        sortie_dir = RACINE / sortie_dir
    if a.etape in ("prereg", "tout"):
        print(json.dumps(preregistrer(sortie_dir), ensure_ascii=False))
    if a.etape in ("entrainer", "tout"):
        print(json.dumps(entrainer(sortie_dir, a.pas), ensure_ascii=False))
    if a.etape in ("evaluer", "tout"):
        evaluer(sortie_dir)
    if a.etape in ("rapport", "tout"):
        s = rapport(sortie_dir)
        print(json.dumps({"verdict": s["verdict"], "ligne_en_cours": s["ligne_en_cours"]},
                         ensure_ascii=False))


if __name__ == "__main__":
    main()
