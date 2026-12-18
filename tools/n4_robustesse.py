#!/usr/bin/env python3
"""N4.12 — orchestrateur reproductible de robustesse de N4.11.

Deux bras pré-enregistrés avant tout entraînement :
  A. capacité  : init 34 M `work/n2ac/mix1024-60k.pt`, corpus 784 paires, 800 pas ;
  B. stabilité  : init q28 142 M `work/nuit-26-11/q28.pt`, même corpus, 1 200 pas.
Évaluation : E80 (`work/n4-couverture/eval_tenus_canonique.jsonl`), greedy 32 o,
exact/préfixe globaux et par règle, plus contrôles bases non entraînées et fuite 0.
Sorties uniquement sous `work/n4-robustesse/` + `reports/rapport-n4-12-robustesse.md`
et `reports/resultats-n4-12-robustesse.json` (créés par cet outil).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parents[1]
WORK = RACINE / "work" / "n4-robustesse"
CORPUS = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
BASE_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
BASE_34M = RACINE / "work" / "n2ac" / "mix1024-60k.pt"
SFT = RACINE / "tools" / "sft_natif.py"
EVAL = RACINE / "work" / "n4-sft-142m" / "eval_split.py"
REF_EVAL = RACINE / "work" / "n4-couverture" / "eval_q28-couverture.json"
RAPPORT = RACINE / "reports" / "rapport-n4-12-robustesse.md"
JSON_RESULTATS = RACINE / "reports" / "resultats-n4-12-robustesse.json"
PYTHON_GPU = pathlib.Path.home() / "gpu-env" / "bin" / "python"

SEUIL_PORTE = 0.80
N_PORTE = 80
REGLES_ORDRE = [
    "repete", "maj", "min", "deux", "parentheses", "guillemets", "crochets", "trois_fois",
]
LIBELLES = {
    "repete": "Répète",
    "maj": "Mets en majuscules",
    "min": "Mets en minuscules",
    "deux": "Écris deux fois",
    "parentheses": "Mets entre parenthèses",
    "guillemets": "Mets entre guillemets",
    "crochets": "Mets entre crochets",
    "trois_fois": "Écris trois fois",
}

BRAS = {
    "A": {
        "nom": "capacite_34m_800pas",
        "titre": "Bras A — capacité 34 M, 800 pas",
        "question": "capacité réduite (34 M) à budget de pas égal (800)",
        "init": BASE_34M,
        "pas": 800,
        "lot": 4,
        "lr": 1e-4,
        "terminateur": True,
        "checkpoint": WORK / "bras-a-34m-800.pt",
        "eval_json": WORK / "eval-bras-a-34m-800.json",
        "log_train": WORK / "bras-a-34m-800-train.log",
        "log_eval": WORK / "bras-a-34m-800-eval.log",
    },
    "B": {
        "nom": "stabilite_142m_1200pas",
        "titre": "Bras B — stabilité 142 M (q28), 1 200 pas",
        "question": "entraînement prolongé (1 200 pas au lieu de 800) sur q28 142 M",
        "init": BASE_Q28,
        "pas": 1200,
        "lot": 4,
        "lr": 1e-4,
        "terminateur": True,
        "checkpoint": WORK / "bras-b-142m-1200.pt",
        "eval_json": WORK / "eval-bras-b-142m-1200.json",
        "log_train": WORK / "bras-b-142m-1200-train.log",
        "log_eval": WORK / "bras-b-142m-1200-eval.log",
    },
}

BASES = {
    "base_q28_non_entrainee": {
        "nom": "base_q28_non_entrainee",
        "titre": "Base q28 142 M non entraînée",
        "modele": BASE_Q28,
        "eval_json": WORK / "eval-base-q28.json",
        "log": WORK / "eval-base-q28.log",
    },
    "base_34m_init": {
        "nom": "base_34m_init",
        "titre": "Base 34 M `mix1024-60k.pt` non entraînée",
        "modele": BASE_34M,
        "eval_json": WORK / "eval-base-34m.json",
        "log": WORK / "eval-base-34m.log",
    },
}


# ---------------------------------------------------------------------------
# Utilitaires purs (testables sans GPU)
# ---------------------------------------------------------------------------

def horodatage_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def parser_horodatage(texte: str) -> dt.datetime:
    return dt.datetime.strptime(texte, "%Y-%m-%d %H:%M:%S UTC").replace(tzinfo=dt.timezone.utc)


def ordre_temporel_strict(avant_utc: str, apres_utc: str) -> bool:
    return parser_horodatage(apres_utc) > parser_horodatage(avant_utc)


def sha256(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def charger_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [
        json.loads(ligne)
        for ligne in chemin.read_text(encoding="utf-8").splitlines()
        if ligne.strip()
    ]


def verifier_fuite(exemples_train: list[dict], mots_tenus: list[str]) -> dict:
    """Occurrences (sous-chaîne insensible à la casse) des mots tenus dans q + r."""
    par_mot = {m: 0 for m in mots_tenus}
    for e in exemples_train:
        texte = (str(e["q"]) + " " + str(e["r"])).casefold()
        for mot in mots_tenus:
            if mot.casefold() in texte:
                par_mot[mot] += 1
    total = sum(par_mot.values())
    return {
        "mots_tenus": list(mots_tenus),
        "occurrences_train": total,
        "occurrences_par_mot": {k: v for k, v in par_mot.items() if v},
        "fuite": total != 0,
    }


def statistiques_donnees() -> dict:
    corpus = charger_jsonl(CORPUS)
    e80 = charger_jsonl(E80)
    counts_train = {r: sum(1 for e in corpus if e.get("regle") == r) for r in REGLES_ORDRE}
    counts_e80 = {r: sum(1 for e in e80 if e.get("regle") == r) for r in REGLES_ORDRE}
    mots_tenus = sorted({e["mot"] for e in e80})
    fuite = verifier_fuite(corpus, mots_tenus)
    return {
        "n_train": len(corpus),
        "n_e80": len(e80),
        "train_par_regle": counts_train,
        "e80_par_regle": counts_e80,
        "mots_tenus": mots_tenus,
        "fuite": fuite,
    }


def bloc_score(n: int, exact_n: int, prefix_n: int) -> dict:
    return {
        "n": n,
        "exact_n": exact_n,
        "exact": f"{exact_n}/{n}",
        "exact_pct": round(100.0 * exact_n / n, 2) if n else 0.0,
        "prefixe_n": prefix_n,
        "prefixe": f"{prefix_n}/{n}",
        "prefixe_pct": round(100.0 * prefix_n / n, 2) if n else 0.0,
    }


def resumer_eval(details: list[dict], q_vers_regle: dict[str, str]) -> dict:
    """Agrège les détails eval_split en global + par règle (ordre canonique)."""
    par: dict[str, dict] = {}
    for regle in REGLES_ORDRE:
        items = [d for d in details if q_vers_regle.get(d["q"]) == regle]
        par[regle] = bloc_score(
            len(items),
            sum(1 for d in items if d["exact"]),
            sum(1 for d in items if d["prefixe"]),
        )
    n = len(details)
    exact_n = sum(1 for d in details if d["exact"])
    prefix_n = sum(1 for d in details if d["prefixe"])
    total = bloc_score(n, exact_n, prefix_n)
    total["par_regle"] = par
    assert sum(v["n"] for v in par.values()) == n
    assert sum(v["exact_n"] for v in par.values()) == exact_n
    assert sum(v["prefixe_n"] for v in par.values()) == prefix_n
    return total


def lire_eval_modele(chemin: pathlib.Path, q_vers_regle: dict[str, str],
                     nom_jeu: str = "E80") -> dict:
    d = json.loads(chemin.read_text(encoding="utf-8"))
    jeux = d.get("jeux", {})
    if nom_jeu not in jeux:
        raise ValueError(f"jeu {nom_jeu!r} absent de {chemin}")
    resume = resumer_eval(jeux[nom_jeu]["details"], q_vers_regle)
    resume["parametres"] = d.get("parametres")
    return resume


def verdict_bras(lettre: str, exact_n: int, n: int = N_PORTE) -> dict:
    pct = round(100.0 * exact_n / n, 2) if n else 0.0
    porte = (n > 0) and (exact_n / n >= SEUIL_PORTE)
    if porte:
        negatif = None
    else:
        negatif = (
            f"Bras {lettre} sous la porte : {exact_n}/{n} exact ({pct} %) < 80 %"
        )
    return {"porte": porte, "exact_n": exact_n, "n": n, "exact_pct": pct,
            "negatif_nomme": negatif}


def reference_n4_11() -> dict | None:
    if not REF_EVAL.exists():
        return None
    d = json.loads(REF_EVAL.read_text(encoding="utf-8"))
    par = {}
    for regle in REGLES_ORDRE:
        v = d["jeux"][f"tenus_{regle}"]
        par[regle] = bloc_score(v["n"], v["exact_n"], v["prefixe_n"])
    n = sum(v["n"] for v in par.values())
    ex = sum(v["exact_n"] for v in par.values())
    pre = sum(v["prefixe_n"] for v in par.values())
    total = bloc_score(n, ex, pre)
    total["par_regle"] = par
    total["source"] = "work/n4-couverture/eval_q28-couverture.json (jeux tenus_<regle>)"
    return total


def ecrire_json_strict(chemin: pathlib.Path, obj: object) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    chemin.write_text(texte, encoding="utf-8")


def fmt_pct(x: float) -> str:
    return f"{x:.2f}".replace(".", ",") + " %"


def texte_preregistrement(quand_utc: str, hashes: dict, stats: dict) -> str:
    tenus = ", ".join(stats["mots_tenus"])
    return f"""## 0. Pré-enregistrement (écrit avant tout entraînement N4.12, seuils gelés)

**Horodatage d'écriture (UTC)** : {quand_utc} — rédigé **avant** tout lancement
d'entraînement N4.12. Copie horodatée : `work/n4-robustesse/preregistrement.md`.

**Référence N4.11** : split par donnée, q28 142 M, 800 pas, lot 4, lr 1e-4, terminateur,
graine 1 : **73/80 exact (91,25 %)** sur E80 ; porte pré-enregistrée **≥ 80 % exact (≥ 64/80)**.

### Question

La porte N4.11 (≥ 80 % exact sur E80) est-elle robuste à **(A) une capacité réduite**
(34 M au lieu de 142 M, même budget de 800 pas) et **(B) un entraînement plus long**
(1 200 pas au lieu de 800 sur le même q28 142 M) ? On pose explicitement : **est-ce que
A ou B retombe sous 80 % exact sur E80 ?** Un bras sous la porte est rapporté comme
**négatif nommé**, jamais masqué.

### Deux bras pré-enregistrés

| bras | question | init | corpus | pas | lot | lr | terminateur | évaluation |
|---|---|---|---|---|---|---|---|---|
| **A — capacité** | 34 M suffit-il ? | `work/n2ac/mix1024-60k.pt` (34 M) | `work/n4-couverture/corpus_train_couverture.jsonl` (784 paires) | 800 | 4 | 1e-4 | oui | E80 `work/n4-couverture/eval_tenus_canonique.jsonl` (80 paires) |
| **B — stabilité** | 1 200 pas dégrade-t-il ? | `work/nuit-26-11/q28.pt` (q28, 142 M) | idem (784 paires) | 1 200 | 4 | 1e-4 | oui | idem E80 (80 paires) |

Commandes pré-enregistrées (GPU 1 uniquement, `CUDA_VISIBLE_DEVICES=1`,
`~/gpu-env/bin/python`, `PYTHONPATH=.`) :

- **A** : `tools/sft_natif.py --init work/n2ac/mix1024-60k.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-robustesse/bras-a-34m-800.pt`
- **B** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 1200 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-robustesse/bras-b-142m-1200.pt`
- **Éval** : `work/n4-sft-142m/eval_split.py --modele <checkpoint> --device cuda --jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl --sortie <json>` (greedy 32 octets, arrêt sur `\\n`).

### Dispositif gelé et données

- Split par donnée N4.11 rejoué tel quel : **784 paires** train = 8 règles × 49 mots vus × 2 casses
  (98 paires/règle) ; **E80** = 8 règles × 10 mots tenus (10 paires/règle). Mots tenus :
  {tenus}.
- **Fuite** pré-enregistrée à vérifier : **0 occurrence** des 10 mots tenus dans le corpus
  d'entraînement (sous-chaîne insensible à la casse, `q` et `r`).
- Évaluation **exact et préfixe**, **globaux et par règle**, sur E80 ; la porte porte sur
  l'**exact global E80**.
- Graines fixées par `tools/sft_natif.py` : `torch.manual_seed(1)`, mélange `random.Random(0)`.
- Empreintes SHA-256 : corpus `{hashes['corpus']}` ; E80 `{hashes['e80']}` ;
  `tools/sft_natif.py` `{hashes['sft_natif']}` ; `work/n4-sft-142m/eval_split.py` `{hashes['eval_split']}`.
- Sorties, logs et checkpoints uniquement sous `work/n4-robustesse/` ; **aucun checkpoint
  existant n'est modifié** ; aucun commit.

### Critère de succès pré-enregistré (gelé, non révisable)

1. **Porte** : **exact ≥ 80 % sur E80**, soit **≥ 64/80**, évaluée **indépendamment sur chaque bras**.
2. **Observation principale** : si A ou B tombe sous 64/80, c'est un **négatif nommé**
   (bras concerné, exact/préfixe global et par règle) ; aucun seuil n'est déplacé après mesure.
3. **Rapports obligatoires** : exact et préfixe globaux et par règle pour A, B et la référence N4.11.
4. **Contrôles négatifs pré-enregistrés** (doivent échouer) : base q28 non entraînée sur E80
   (0/80 déjà publié, rejoué ici) et base 34 M `mix1024-60k.pt` non entraînée sur E80 ;
   exact attendu **≤ 10 %** (0/80 attendu) ; fuite des 10 mots tenus dans le train = 0 occurrence.

### Limites anticipées

Un seul seed par bras, un seul couple lot/lr, E80 = 80 paires / 10 mots tenus, évaluation
greedy unique ; on ne teste ni multi-seed, ni d'autres capacités/nombres de pas, ni une règle
inédite. Chaque bras ne modifie qu'un facteur par rapport à N4.11 (capacité pour A, nombre de
pas pour B) ; d'autres facteurs (temps de calcul, dynamique d'optimisation) restent confondus.
Seuils gelés avant entraînement.
"""


def texte_rapport_initial(prereg: str) -> str:
    return (
        "# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas\n\n"
        "> **Statut** : pré-enregistrement écrit **avant** tout entraînement N4.12 (horodatage\n"
        "> ci-dessous) ; les résultats mesurés seront ajoutés après cette section sans modifier\n"
        "> le pré-enregistrement ni ses seuils. Instantané immuable :\n"
        "> `work/n4-robustesse/rapport-pre-enregistrement.md`.\n\n"
        + prereg
        + "\n---\n\n"
        + "<!-- Résultats à ajouter après mesure (orchestrateur `tools/n4_robustesse.py agreger`). -->\n"
    )


def _verdict_honnete(resultats: dict) -> str:
    negatifs = []
    for lettre in ("A", "B"):
        b = resultats["bras"][lettre]
        if not b["porte"]:
            negatifs.append(
                f"**négatif nommé** — bras {lettre} ({b['titre']}) : "
                f"{b['eval']['exact']} exact ({fmt_pct(b['eval']['exact_pct'])}) < 80 %"
            )
    if negatifs:
        return (
            " ; ".join(negatifs)
            + ". Aucun seuil n'est déplacé après mesure ; le bras reste publié tel quel."
        )
    return (
        "Les deux bras tiennent la porte pré-enregistrée (≥ 80 % exact sur E80) : "
        "capacité 34 M (800 pas) et 1 200 pas sur q28 142 M ne font pas retomber le score "
        "sous 80 % sur ce dispositif."
    )


def texte_rapport(resultats: dict, prereg: str) -> str:
    a = resultats["bras"]["A"]
    b = resultats["bras"]["B"]
    ba = resultats["controles"]["base_q28_non_entrainee"]
    bb = resultats["controles"]["base_34m_init"]
    fuite = resultats["controles"]["fuite"]
    ref = resultats["reference_n4_11"]

    def atteinte(x: dict) -> str:
        return "✅ atteinte" if x["porte"] else "❌ non atteinte"

    ref_ligne = ""
    if ref:
        ref_ligne = (
            f" ; référence N4.11 {ref['exact']} exact ({fmt_pct(ref['exact_pct'])})"
        )
    fiche = [
        "# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas",
        f"> **Chiffre** : bras A (capacité 34 M, 800 pas) **{a['eval']['exact']} exact "
        f"({fmt_pct(a['eval']['exact_pct'])})**, préfixe {a['eval']['prefixe']} ; "
        f"bras B (stabilité 142 M, 1 200 pas) **{b['eval']['exact']} exact "
        f"({fmt_pct(b['eval']['exact_pct'])})**, préfixe {b['eval']['prefixe']} ; "
        f"sur E80 (80 paires){ref_ligne}.",
        "> **Mesure** : `tools/sft_natif.py` (corpus 784 paires, lot 4, lr 1e-4, "
        "`--terminateur`, GPU 1) puis `work/n4-sft-142m/eval_split.py` greedy 32 o, arrêt sur "
        "`\\n`, exact/préfixe globaux et par règle sur E80.",
        "> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; "
        "10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, "
        "pré-enregistrement horodaté avant entraînement, sorties sous `work/n4-robustesse/`.",
        f"> **Contrôle négatif** : base q28 non entraînée {ba['eval']['exact']} exact ; base 34 M "
        f"`mix1024-60k.pt` non entraînée {bb['eval']['exact']} exact ; fuite mots tenus "
        f"{fuite['occurrences_train']} occurrence(s) dans le train (attendu 0).",
        "> **Ce qui pourrait le rendre faux** : un seul seed par bras, un seul couple lot/lr, "
        "E80 limité à 80 paires / 10 mots tenus, évaluation greedy 32 o, un seul run par bras ; "
        "un item vaut 1,25 point de pourcentage sur la porte.",
        f"> **Porte (pré-enregistrée ≥ 80 % exact sur E80, ≥ 64/80)** : bras A {atteinte(a)} ; "
        f"bras B {atteinte(b)}.",
        f"> **Verdict honnête** : {_verdict_honnete(resultats)}",
        "> **JSON / tests** : `reports/resultats-n4-12-robustesse.json` (strict) · "
        "`tools/tests/test_n4_robustesse.py` · manifeste "
        "`work/n4-robustesse/manifest.json`.",
        "> **Fichiers** : `reports/rapport-n4-12-robustesse.md`, "
        "`reports/resultats-n4-12-robustesse.json`, `tools/n4_robustesse.py`, "
        "`tools/tests/test_n4_robustesse.py`, `work/n4-robustesse/`.",
    ]
    assert len(fiche) == 10

    lignes_globales = [
        "| modèle | exact | exact % | préfixe | préfixe % | porte ≥ 80 % |",
        "|---|---:|---:|---:|---:|---|",
        f"| {a['titre']} | {a['eval']['exact']} | {fmt_pct(a['eval']['exact_pct'])} | "
        f"{a['eval']['prefixe']} | {fmt_pct(a['eval']['prefixe_pct'])} | {atteinte(a)} |",
        f"| {b['titre']} | {b['eval']['exact']} | {fmt_pct(b['eval']['exact_pct'])} | "
        f"{b['eval']['prefixe']} | {fmt_pct(b['eval']['prefixe_pct'])} | {atteinte(b)} |",
    ]
    if ref:
        lignes_globales.append(
            f"| Référence N4.11 — q28 142 M, 800 pas | {ref['exact']} | "
            f"{fmt_pct(ref['exact_pct'])} | {ref['prefixe']} | {fmt_pct(ref['prefixe_pct'])} | ✅ atteinte |"
        )
    lignes_globales += [
        f"| {ba['titre']} | {ba['eval']['exact']} | {fmt_pct(ba['eval']['exact_pct'])} | "
        f"{ba['eval']['prefixe']} | {fmt_pct(ba['eval']['prefixe_pct'])} | contrôle négatif |",
        f"| {bb['titre']} | {bb['eval']['exact']} | {fmt_pct(bb['eval']['exact_pct'])} | "
        f"{bb['eval']['prefixe']} | {fmt_pct(bb['eval']['prefixe_pct'])} | contrôle négatif |",
    ]

    lignes_regles = [
        "| règle | libellé | A exact | A préfixe | B exact | B préfixe | réf N4.11 exact |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for r in REGLES_ORDRE:
        ar = a["eval"]["par_regle"][r]
        br = b["eval"]["par_regle"][r]
        rr = ref["par_regle"][r]["exact"] if ref else "—"
        lignes_regles.append(
            f"| `{r}` | {LIBELLES[r]} | {ar['exact']} | {ar['prefixe']} | "
            f"{br['exact']} | {br['prefixe']} | {rr} |"
        )

    man = resultats["manifeste"]
    p = man["pre_enregistrement"]
    ta = man["bras"]["A"]
    tb = man["bras"]["B"]
    lignes_temps = [
        f"- Pré-enregistrement écrit : **{p['horodatage_utc']}** "
        f"(sha256 `{p['sha256_preregistrement']}`).",
        f"- Entraînement A : début **{ta['debut_entrainement_utc']}**, fin "
        f"{ta['fin_entrainement_utc']} ; évaluation fin {ta['fin_eval_utc']}.",
        f"- Entraînement B : début **{tb['debut_entrainement_utc']}**, fin "
        f"{tb['fin_entrainement_utc']} ; évaluation fin {tb['fin_eval_utc']}.",
    ]
    par_mot_txt = ", ".join(
        f"`{m}`={n}" for m, n in (fuite.get("occurrences_par_mot") or {}).items()
    ) or "aucun"
    verdict_txt = _verdict_honnete(resultats)
    if ref:
        ecart_a = a["eval"]["exact_n"] - ref["exact_n"]
        ecart_b = b["eval"]["exact_n"] - ref["exact_n"]
        if ecart_b < 0:
            phrase_b = (
                f"B reste sous la référence de 800 pas ({ecart_b:+d} item(s)) "
                "sans retomber sous la porte."
            )
        elif ecart_b > 0:
            phrase_b = f"B dépasse la référence de 800 pas ({ecart_b:+d} item(s))."
        else:
            phrase_b = "B égale la référence de 800 pas."
        comparaison_ref = (
            f"- **Comparaison à la référence N4.11** ({ref['exact']}, "
            f"{fmt_pct(ref['exact_pct'])}) : bras A {a['eval']['exact']} "
            f"(écart {ecart_a:+d} item(s), marge {a['eval']['exact_n'] - 64:+d} au-dessus "
            f"du seuil 64/80) ; bras B {b['eval']['exact']} "
            f"(écart {ecart_b:+d} item(s), marge {b['eval']['exact_n'] - 64:+d} au-dessus "
            f"du seuil 64/80). {phrase_b}\n"
        )
    else:
        comparaison_ref = ""

    return (
        "\n".join(fiche)
        + "\n\n---\n\n"
        + prereg
        + "\n---\n\n"
        + "## 1. Résultats mesurés\n\n"
        + "### 1.1 Globaux sur E80\n\n"
        + "\n".join(lignes_globales)
        + "\n\n"
        + "### 1.2 Par règle sur E80 (exact et préfixe)\n\n"
        + "\n".join(lignes_regles)
        + "\n\n"
        + "### 1.3 Contrôles négatifs et fuite\n\n"
        + f"- **Base q28 non entraînée** (`work/nuit-26-11/q28.pt`) sur E80 : "
        + f"{ba['eval']['exact']} exact, {ba['eval']['prefixe']} préfixe "
        + f"({fmt_pct(ba['eval']['exact_pct'])} exact) — attendu 0/80 (≤ 10 %).\n"
        + f"- **Base 34 M non entraînée** (`work/n2ac/mix1024-60k.pt`) sur E80 : "
        + f"{bb['eval']['exact']} exact, {bb['eval']['prefixe']} préfixe "
        + f"({fmt_pct(bb['eval']['exact_pct'])} exact) — attendu 0/80 (≤ 10 %).\n"
        + f"- **Fuite mots tenus** : {fuite['occurrences_train']} occurrence(s) dans le train "
        + f"({par_mot_txt}) ; `fuite={str(fuite['fuite']).lower()}` — attendu 0.\n"
        + "- **Contrôles de non-régression N4.11** (non rejoués ici, publiés) : règle permutée "
        + "0/80, inversion de casse 0/20, aléatoire 0/80, sans règle 10/80 (dont 10 recopies "
        + "`repete`), témoin mots vus 389/392.\n\n"
        + "### 1.4 Horodatage et preuve d'antériorité\n\n"
        + "\n".join(lignes_temps)
        + f"\n- Manifeste : `work/n4-robustesse/manifest.json` ; instantané du rapport avant "
        + f"entraînement : `work/n4-robustesse/rapport-pre-enregistrement.md` "
        + f"(sha256 `{p['sha256_rapport_pre_enregistrement']}`).\n"
        + f"- Empreinte du pré-enregistrement conservé dans ce rapport : "
        + f"`{p['sha256_preregistrement']}`.\n\n"
        + "## 2. Verdict honnête\n\n"
        + f"{verdict_txt}\n\n"
        + f"- **Bras A (capacité 34 M, 800 pas)** : {a['eval']['exact']} exact "
        + f"({fmt_pct(a['eval']['exact_pct'])}), préfixe {a['eval']['prefixe']} — "
        + ("porte atteinte." if a["porte"] else "**porte non atteinte, négatif nommé**.")
        + "\n"
        + f"- **Bras B (stabilité 142 M, 1 200 pas)** : {b['eval']['exact']} exact "
        + f"({fmt_pct(b['eval']['exact_pct'])}), préfixe {b['eval']['prefixe']} — "
        + ("porte atteinte." if b["porte"] else "**porte non atteinte, négatif nommé**.")
        + "\n"
        + comparaison_ref
        + "- Les deux bras sont rapportés intégralement, sans déplacer le seuil de 80 % ; "
        + "un bras sous la porte reste un négatif publié.\n\n"
        + "## 3. Limites — ce que ça ne prouve pas\n\n"
        + "- Un seul seed par bras (`torch.manual_seed(1)`, mélange `Random(0)`), un seul couple "
        + "lot 4 / lr 1e-4, un seul run : pas de barre d'erreur multi-seed.\n"
        + "- E80 = 80 paires / 10 mots tenus : la résolution est de 1,25 point par item ; "
        + "un score proche de 80 % reste fragile.\n"
        + "- Un seul protocole d'évaluation greedy 32 octets, arrêt sur `\\n`.\n"
        + "- Les bras comparent des budgets de pas (800 vs 1 200) et des capacités (34 M vs 142 M) "
        + "sans séparer temps de calcul, dynamique d'optimisation ou autres hyperparamètres.\n"
        + "- Ne prouve ni la généralisation zéro-shot à une règle inédite, ni la génération libre, "
        + "ni la factorisation règle/donnée au-delà de ce split.\n"
    )


# ---------------------------------------------------------------------------
# Exécution GPU / orchestration
# ---------------------------------------------------------------------------

def _env_gpu1() -> dict:
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONPATH"] = str(RACINE)
    return env


def _rel(chemin: pathlib.Path) -> str:
    return str(chemin.relative_to(RACINE))


def _lire_manifest() -> dict:
    chemin = WORK / "manifest.json"
    if not chemin.exists():
        raise RuntimeError("pré-enregistrement absent : lancer d'abord `pre-registrer`")
    return json.loads(chemin.read_text(encoding="utf-8"))


def _ecrire_manifest(manifest: dict) -> None:
    ecrire_json_strict(WORK / "manifest.json", manifest)


def _verifier_empreintes(manifest: dict) -> None:
    p = manifest["pre_enregistrement"]
    actuels = {
        "corpus": sha256(CORPUS),
        "e80": sha256(E80),
        "sft_natif": sha256(SFT),
        "eval_split": sha256(EVAL),
    }
    for cle, val in actuels.items():
        attendu = p.get(f"sha256_{cle}") or p.get("hashes", {}).get(cle)
        if attendu and val != attendu:
            raise RuntimeError(f"empreinte modifiée pour {cle}: {val} != {attendu}")
    if sha256(WORK / "preregistrement.md") != p["sha256_preregistrement"]:
        raise RuntimeError("preregistrement.md modifié depuis le pré-enregistrement")
    if not ordre_temporel_strict(
        p["horodatage_utc"], horodatage_utc()
    ):
        raise RuntimeError("horloge incohérente avec le pré-enregistrement")


def pre_registrer() -> dict:
    WORK.mkdir(parents=True, exist_ok=True)
    if (WORK / "manifest.json").exists():
        raise RuntimeError("work/n4-robustesse/manifest.json existe déjà ; refus d'écraser")
    for chemin in (CORPUS, E80, BASE_Q28, BASE_34M, SFT, EVAL):
        if not chemin.exists():
            raise FileNotFoundError(chemin)
    if not PYTHON_GPU.exists():
        raise FileNotFoundError(PYTHON_GPU)

    stats = statistiques_donnees()
    if stats["n_train"] != 784:
        raise ValueError(f"corpus train attendu 784, trouvé {stats['n_train']}")
    if stats["n_e80"] != 80:
        raise ValueError(f"E80 attendu 80, trouvé {stats['n_e80']}")
    if any(v != 98 for v in stats["train_par_regle"].values()):
        raise ValueError(f"train par règle attendu 98: {stats['train_par_regle']}")
    if any(v != 10 for v in stats["e80_par_regle"].values()):
        raise ValueError(f"E80 par règle attendu 10: {stats['e80_par_regle']}")
    if len(stats["mots_tenus"]) != 10:
        raise ValueError(f"10 mots tenus attendus: {stats['mots_tenus']}")
    if stats["fuite"]["fuite"]:
        raise ValueError(f"fuite détectée: {stats['fuite']}")

    hashes = {
        "corpus": sha256(CORPUS),
        "e80": sha256(E80),
        "sft_natif": sha256(SFT),
        "eval_split": sha256(EVAL),
    }
    quand = horodatage_utc()
    prereg = texte_preregistrement(quand, hashes, stats)
    initial = texte_rapport_initial(prereg)
    (WORK / "preregistrement.md").write_text(prereg, encoding="utf-8")
    (WORK / "rapport-pre-enregistrement.md").write_text(initial, encoding="utf-8")
    RAPPORT.parent.mkdir(parents=True, exist_ok=True)
    RAPPORT.write_text(initial, encoding="utf-8")
    manifest = {
        "tache": "N4.12 — robustesse de N4.11 (capacité 34 M, stabilité 142 M à 1 200 pas)",
        "ligne_roadmap": "N4",
        "pre_enregistrement": {
            "horodatage_utc": quand,
            "fichier": _rel(WORK / "preregistrement.md"),
            "sha256_preregistrement": sha256(WORK / "preregistrement.md"),
            "rapport_pre_enregistrement": _rel(WORK / "rapport-pre-enregistrement.md"),
            "sha256_rapport_pre_enregistrement": sha256(
                WORK / "rapport-pre-enregistrement.md"
            ),
            "hashes": hashes,
            **{f"sha256_{k}": v for k, v in hashes.items()},
            "statistiques": {
                "n_train": stats["n_train"],
                "n_e80": stats["n_e80"],
                "train_par_regle": stats["train_par_regle"],
                "e80_par_regle": stats["e80_par_regle"],
                "mots_tenus": stats["mots_tenus"],
                "fuite": stats["fuite"],
            },
        },
        "bras": {},
        "bases": {},
    }
    _ecrire_manifest(manifest)
    print(f"pré-enregistrement écrit {quand}")
    print(f"sha256 preregistrement.md : {manifest['pre_enregistrement']['sha256_preregistrement']}")
    print(f"sha256 rapport pré : {manifest['pre_enregistrement']['sha256_rapport_pre_enregistrement']}")
    print(f"fuite : {stats['fuite']['occurrences_train']} occurrence(s) — OK")
    return manifest


def _evaluer(modele: pathlib.Path, sortie_json: pathlib.Path, log: pathlib.Path) -> dict:
    sortie_json.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(PYTHON_GPU), _rel(EVAL),
        "--modele", _rel(modele),
        "--device", "cuda",
        "--jeu", f"E80={_rel(E80)}",
        "--sortie", _rel(sortie_json),
    ]
    debut = horodatage_utc()
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\n")
        f.write("commande: " + " ".join(cmd) + "\n")
        f.flush()
        res = subprocess.run(
            cmd, cwd=RACINE, env=_env_gpu1(), stdout=f, stderr=subprocess.STDOUT
        )
        fin = horodatage_utc()
        f.write(f"code {res.returncode}\nend {fin}\n")
    if res.returncode != 0:
        raise RuntimeError(f"évaluation échouée (code {res.returncode}) : voir {log}")
    if not sortie_json.exists():
        raise RuntimeError(f"sortie d'évaluation absente : {sortie_json}")
    return {"commande": cmd, "debut_eval_utc": debut, "fin_eval_utc": fin,
            "code": res.returncode, "log": _rel(log), "sortie": _rel(sortie_json)}


def executer_bras(lettre: str) -> dict:
    if lettre not in BRAS:
        raise ValueError(f"bras inconnu: {lettre}")
    manifest = _lire_manifest()
    _verifier_empreintes(manifest)
    p = manifest["pre_enregistrement"]
    if "A" in manifest["bras"] or "B" in manifest["bras"]:
        if lettre in manifest["bras"]:
            raise RuntimeError(f"bras {lettre} déjà exécuté (manifest non écrasé)")
    b = BRAS[lettre]
    if not b["init"].exists():
        raise FileNotFoundError(b["init"])
    b["checkpoint"].parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(PYTHON_GPU), _rel(SFT),
        "--init", _rel(b["init"]),
        "--data", _rel(CORPUS),
        "--pas", str(b["pas"]),
        "--lot", str(b["lot"]),
        "--lr", str(b["lr"]),
        "--device", "cuda",
        "--terminateur",
        "--sortie", _rel(b["checkpoint"]),
    ]
    debut = horodatage_utc()
    if not ordre_temporel_strict(p["horodatage_utc"], debut):
        time.sleep(1.05)
        debut = horodatage_utc()
    if not ordre_temporel_strict(p["horodatage_utc"], debut):
        raise RuntimeError("l'entraînement ne commence pas strictement après le pré-enregistrement")
    manifest["bras"][lettre] = {
        "nom": b["nom"],
        "titre": b["titre"],
        "init": _rel(b["init"]),
        "corpus": _rel(CORPUS),
        "eval_jeu": _rel(E80),
        "pas": b["pas"],
        "lot": b["lot"],
        "lr": b["lr"],
        "terminateur": True,
        "graine_torch": 1,
        "graine_melange": 0,
        "checkpoint": _rel(b["checkpoint"]),
        "commande_entrainement": cmd,
        "debut_entrainement_utc": debut,
        "statut": "entrainement_en_cours",
    }
    _ecrire_manifest(manifest)
    with b["log_train"].open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\n")
        f.write("commande: " + " ".join(cmd) + "\n")
        f.flush()
        res = subprocess.run(
            cmd, cwd=RACINE, env=_env_gpu1(), stdout=f, stderr=subprocess.STDOUT
        )
        fin = horodatage_utc()
        f.write(f"code {res.returncode}\nend {fin}\n")
    if res.returncode != 0:
        manifest["bras"][lettre]["statut"] = "echec_entrainement"
        manifest["bras"][lettre]["code_entrainement"] = res.returncode
        _ecrire_manifest(manifest)
        raise RuntimeError(f"entraînement bras {lettre} échoué (code {res.returncode})")
    if not b["checkpoint"].exists():
        raise RuntimeError(f"checkpoint absent après entraînement: {b['checkpoint']}")
    ev = _evaluer(b["checkpoint"], b["eval_json"], b["log_eval"])
    manifest["bras"][lettre].update({
        "fin_entrainement_utc": fin,
        "code_entrainement": res.returncode,
        "log_entrainement": _rel(b["log_train"]),
        "taille_checkpoint_octets": b["checkpoint"].stat().st_size,
        "eval_json": _rel(b["eval_json"]),
        "log_eval": ev["log"],
        "commande_eval": ev["commande"],
        "debut_eval_utc": ev["debut_eval_utc"],
        "fin_eval_utc": ev["fin_eval_utc"],
        "statut": "termine",
    })
    _ecrire_manifest(manifest)
    print(f"bras {lettre}: entraînement {debut} → {fin} ; éval {ev['debut_eval_utc']} → {ev['fin_eval_utc']}")
    return manifest["bras"][lettre]


def evaluer_bases() -> None:
    manifest = _lire_manifest()
    _verifier_empreintes(manifest)
    for cle, base in BASES.items():
        if cle in manifest["bases"]:
            raise RuntimeError(f"base {cle} déjà évaluée (manifest non écrasé)")
        if not base["modele"].exists():
            raise FileNotFoundError(base["modele"])
        ev = _evaluer(base["modele"], base["eval_json"], base["log"])
        manifest["bases"][cle] = {
            "nom": cle,
            "titre": base["titre"],
            "modele": _rel(base["modele"]),
            "eval_json": ev["sortie"],
            "log": ev["log"],
            "commande": ev["commande"],
            "debut_eval_utc": ev["debut_eval_utc"],
            "fin_eval_utc": ev["fin_eval_utc"],
            "code": ev["code"],
            "statut": "termine",
        }
        _ecrire_manifest(manifest)
        print(f"{cle}: éval {ev['debut_eval_utc']} → {ev['fin_eval_utc']}")


def agreger() -> dict:
    manifest = _lire_manifest()
    _verifier_empreintes(manifest)
    p = manifest["pre_enregistrement"]
    for lettre in ("A", "B"):
        if lettre not in manifest["bras"] or manifest["bras"][lettre].get("statut") != "termine":
            raise RuntimeError(f"bras {lettre} non terminé")
        if not ordre_temporel_strict(
            p["horodatage_utc"], manifest["bras"][lettre]["debut_entrainement_utc"]
        ):
            raise RuntimeError(f"bras {lettre} commencé avant le pré-enregistrement")
    for cle in BASES:
        if cle not in manifest["bases"] or manifest["bases"][cle].get("statut") != "termine":
            raise RuntimeError(f"contrôle {cle} non évalué")

    e80 = charger_jsonl(E80)
    q_vers_regle = {e["q"]: e["regle"] for e in e80}
    if len(q_vers_regle) != 80:
        raise ValueError("E80 doit contenir 80 questions uniques")

    stats = statistiques_donnees()
    fuite = stats["fuite"]
    if fuite["fuite"]:
        raise ValueError(f"fuite non nulle: {fuite}")

    bras_res = {}
    for lettre in ("A", "B"):
        b = BRAS[lettre]
        resume = lire_eval_modele(b["eval_json"], q_vers_regle)
        v = verdict_bras(lettre, resume["exact_n"], resume["n"])
        bras_res[lettre] = {
            "nom": b["nom"],
            "titre": b["titre"],
            "question": b["question"],
            "init": _rel(b["init"]),
            "corpus": _rel(CORPUS),
            "eval_jeu": _rel(E80),
            "pas": b["pas"],
            "lot": b["lot"],
            "lr": b["lr"],
            "terminateur": True,
            "graine_torch": 1,
            "graine_melange": 0,
            "checkpoint": _rel(b["checkpoint"]),
            "eval": resume,
            "porte": v["porte"],
            "verdict": v,
        }
    bases_res = {}
    for cle, base in BASES.items():
        resume = lire_eval_modele(base["eval_json"], q_vers_regle)
        bases_res[cle] = {
            "nom": cle,
            "titre": base["titre"],
            "modele": _rel(base["modele"]),
            "eval_jeu": _rel(E80),
            "eval": resume,
        }
    ref = reference_n4_11()
    negatifs = [
        bras_res[l]["verdict"]["negatif_nomme"]
        for l in ("A", "B") if not bras_res[l]["porte"]
    ]
    resultats = {
        "tache": manifest["tache"],
        "ligne_roadmap": "N4",
        "date_utc": horodatage_utc(),
        "pre_enregistrement": p,
        "dispositif": {
            "corpus_train": _rel(CORPUS),
            "n_train": stats["n_train"],
            "train_par_regle": stats["train_par_regle"],
            "eval_jeu": _rel(E80),
            "n_e80": stats["n_e80"],
            "e80_par_regle": stats["e80_par_regle"],
            "mots_tenus": stats["mots_tenus"],
            "seuil_porte_pct": 80.0,
            "seuil_porte_n": 64,
            "protocole_eval": "greedy 32 octets, arrêt sur \\n, exact et préfixe globaux et par règle",
            "gpu": "GPU 1 uniquement (CUDA_VISIBLE_DEVICES=1, ~/gpu-env/bin/python)",
        },
        "bras": bras_res,
        "controles": {
            "base_q28_non_entrainee": bases_res["base_q28_non_entrainee"],
            "base_34m_init": bases_res["base_34m_init"],
            "fuite": fuite,
        },
        "reference_n4_11": ref,
        "verdict": {
            "porte_seuil_exact_pct": 80.0,
            "bras_a_porte": bras_res["A"]["porte"],
            "bras_b_porte": bras_res["B"]["porte"],
            "negatifs_nommes": negatifs,
            "honnete": _verdict_honnete({"bras": bras_res}),
        },
        "manifeste": manifest,
    }
    ecrire_json_strict(JSON_RESULTATS, resultats)
    prereg = (WORK / "preregistrement.md").read_text(encoding="utf-8")
    rapport = texte_rapport(resultats, prereg)
    RAPPORT.write_text(rapport, encoding="utf-8")
    print(f"JSON strict : {_rel(JSON_RESULTATS)}")
    print(f"rapport     : {_rel(RAPPORT)}")
    for lettre in ("A", "B"):
        e = bras_res[lettre]["eval"]
        print(f"bras {lettre}: exact {e['exact']} ({fmt_pct(e['exact_pct'])}) · préfixe {e['prefixe']} · porte={bras_res[lettre]['porte']}")
    for cle in BASES:
        e = bases_res[cle]["eval"]
        print(f"{cle}: exact {e['exact']} · préfixe {e['prefixe']}")
    print(f"fuite: {fuite['occurrences_train']} occurrence(s)")
    return resultats


def tout() -> dict:
    if not (WORK / "manifest.json").exists():
        pre_registrer()
    for lettre in ("A", "B"):
        if lettre not in _lire_manifest()["bras"]:
            executer_bras(lettre)
    if not _lire_manifest()["bases"]:
        evaluer_bases()
    return agreger()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("pre-registrer", help="écrit le pré-enregistrement horodaté avant tout entraînement")
    p_bras = sub.add_parser("bras", help="entraîne puis évalue un bras (A ou B)")
    p_bras.add_argument("--bras", choices=["A", "B"], required=True)
    sub.add_parser("bases", help="évalue les deux bases non entraînées sur E80")
    sub.add_parser("agreger", help="agrège les résultats, écrit le JSON strict et le rapport final")
    sub.add_parser("tout", help="enchaîne pré-enregistrement, bras A, bras B, bases, agrégation")
    a = ap.parse_args(argv)
    if a.cmd == "pre-registrer":
        pre_registrer()
    elif a.cmd == "bras":
        executer_bras(a.bras)
    elif a.cmd == "bases":
        evaluer_bases()
    elif a.cmd == "agreger":
        agreger()
    elif a.cmd == "tout":
        tout()
    return 0


if __name__ == "__main__":
    sys.exit(main())
