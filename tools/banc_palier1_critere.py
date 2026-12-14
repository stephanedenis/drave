#!/usr/bin/env python3
"""banc_palier1_critere.py — le critère du palier 1 réécrit (v2) et mesuré sur le 142 M q28.

POURQUOI. Le critère du palier 1 disait « 50 octets cohérents sur 3 prompts ; répétition
≤ 3 » ([docs/pilotage/natif-plan.md]). Le banc du 2026-12-01 a montré qu'il ne mesure pas
ce qu'on croit : à 50 octets, « répétition ≤ 3 » est satisfait par du bruit, 50 octets ne
contiennent qu'un cycle, le décodage n'est pas nommé et la cohérence n'est pas définie.
Ce banc **pré-enregistre** un critère v2, puis le mesure sur :
  - le **candidat 142 M** (`work/nuit-26-11/q28.pt`, 141 935 400 paramètres, 100 000 pas,
    PPL val 2,760 sur `data/wiki_mix/propre/val.txt`) ;
  - le **palier 1** 73 M (`work/n2ac/mix1024-100m-palier1.pt`, PPL 3,021) ;
  - la **référence** 34 M (`work/n2ac/mix1024-60k.pt`, PPL 2,404) ;
  - deux **contrôles négatifs** : poids au hasard (même architecture que q28) et unigramme
    d'octets du corpus (aucune structure).

LE CRITÈRE v2 (pré-enregistré avant la mesure) — décodage **top-40 / T = 0,5** (graine
1 234), **3 prompts** fixes, **200 octets** générés par prompt :
  1. **UTF-8** : 3/3 sorties strictes, 0 octet invalide ;
  2. **mots** : mots pleins V14 de la génération ≥ 0,50 en moyenne ;
  3. **boucle** : aucune boucle — cycle consécutif ≥ 8 octets, ou segment ≥ 12 octets
     répété ≥ 3 fois (non chevauchant) — et trigrammes de mots générés ≤ 3 ;
  4. **syntaxe** : ≥ 2/3 sorties avec au moins une GV, et ciment moyen ≥ 0,40.
Le **greedy** est mesuré mais **ne juge pas** (régime bouclant connu) ; les métriques à
**50 octets** sont rapportées (préfixe des mêmes générations) pour la continuité avec le
banc du 01/12, pas pour le verdict.

USAGE (torch, GPU à la nuit) :
  ~/gpu-env/bin/python tools/banc_palier1_critere.py \
      --modeles q28_142m,palier1_73m,reference_34m --controles \
      --sortie reports/palier1-critere.json
"""
from __future__ import annotations

import argparse
import codecs
import collections
import json
import pathlib
import string
import sys
import time

import torch

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.native_model import NativeConfig, NativeModel  # noqa: E402
from tools.banc_grammaticalite import mesurer as mesurer_gram  # noqa: E402
from tools import bloc_linguistique as bl  # noqa: E402

PROMPTS = ["La France est", "Le chat", "Dans la ville"]
N = 200
N_COURT = 50
GRAINE = 1234
REGLAGES = [
    {"nom": "greedy", "top_k": 0, "temperature": 0.0},
    {"nom": "top40_0.5", "top_k": 40, "temperature": 0.5},
]
MODELES = {
    "q28_142m": {
        "pt": "work/nuit-26-11/q28.pt",
        "role": "candidat 142 M (q28, 100 000 pas, PPL val 2,760 sur wiki_mix)",
    },
    "palier1_73m": {
        "pt": "work/n2ac/mix1024-100m-palier1.pt",
        "role": "palier 1 (73 M, 30 000 pas, PPL val 3,021)",
    },
    "reference_34m": {
        "pt": "work/n2ac/mix1024-60k.pt",
        "role": "référence 34 M (PPL val 2,404)",
    },
}
CRITERE = {
    "nom": "palier 1 v2 — pré-enregistré le 2026-12-14",
    "regime_juge": "top40_0.5",
    "prompts": PROMPTS, "octets": N, "graine": GRAINE,
    "regles": [
        "UTF-8 : 3/3 sorties strictes, 0 octet invalide",
        "mots : mots pleins V14 de la génération >= 0,50 en moyenne",
        "boucle : aucun cycle consécutif >= 8 o, aucun segment >= 12 o répété >= 3 fois ; "
        "trigrammes de mots de la génération <= 3",
        "syntaxe : >= 2/3 sorties avec au moins une GV, ciment moyen >= 0,40",
    ],
    "hors_critere": "greedy mesuré mais non jugeant (régime bouclant connu) ; 50 octets rapportés "
                    "pour la continuité avec le banc du 01/12",
}
PONCT = string.punctuation + "«»…—–’‘“”"
VOCAB_V14: set[str] = set()
VOCAB_50K: set[str] = set()


def normaliser(mot: str) -> str:
    return mot.strip(PONCT).lower()


def charger_vocab_v14() -> set[str]:
    import numpy as np
    z = np.load(RACINE / "reports/lexique-v14-30k.npz", allow_pickle=True)
    mots = z["mots"].tobytes().decode("utf-8", "replace").split("\n")
    return {normaliser(m) for m in mots if m.strip()}


def charger_vocab_50k(cache: pathlib.Path) -> set[str]:
    if cache.exists():
        return set(json.loads(cache.read_text(encoding="utf-8")))
    corpus = RACINE / "data/wiki_mix/propre/train.txt"
    c = collections.Counter()
    with corpus.open("r", encoding="utf-8", errors="replace") as f:
        for ligne in f:
            c.update(ligne.split())
    vocab = sorted({m for m, _ in c.most_common(50_000)})
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(vocab, ensure_ascii=False), encoding="utf-8")
    return set(vocab)


def utf8_etat(b: bytes) -> dict:
    try:
        b.decode("utf-8")
        strict = True
    except UnicodeDecodeError:
        strict = False
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    txt = dec.decode(b, final=False)  # la queue incomplète n'est pas une erreur
    return {"strict": strict, "invalides": txt.count("\ufffd"), "texte": txt}


def plus_long_cycle_consecutif(b: bytes) -> dict:
    """Le plus long x tel que xx apparaisse (la boucle immédiate)."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - 2 * L + 1):
            if b[i:i + L] == b[i + L:i + 2 * L]:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "position": i}
    return {"longueur": 0, "segment": "", "position": -1}


def plus_long_segment_repete(b: bytes) -> dict:
    """Le plus long segment (octets) qui reparaît au moins deux fois, sans chevauchement."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - L + 1):
            j = b.find(b[i:i + L], i + L)
            if j != -1:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "positions": [i, j]}
    return {"longueur": 0, "segment": "", "positions": []}


def occurrences_non_chevauchantes(b: bytes, seg: bytes) -> int:
    if not seg:
        return 0
    n, i = 0, 0
    while True:
        j = b.find(seg, i)
        if j < 0:
            return n
        n += 1
        i = j + len(seg)


def mesurer_gen(gen: bytes, analyseur) -> dict:
    """Les métriques d'une génération (200 ou 50 octets) — le juge est sur la génération."""
    e = utf8_etat(gen)
    texte = e["texte"]
    mots = [normaliser(m) for m in texte.split() if m.strip()]
    mots = [m for m in mots if m]
    val14 = sum(1 for m in mots if m in VOCAB_V14) / max(1, len(mots))
    val50 = sum(1 for m in mots if m in VOCAB_50K) / max(1, len(mots))
    tri = collections.Counter(zip(mots, mots[1:], mots[2:]))
    rep_tri = max(tri.values()) if tri else 0
    seg = plus_long_segment_repete(gen)
    seg["occurrences"] = occurrences_non_chevauchantes(gen, seg["segment"].encode("utf-8")) if seg["segment"] else 0
    cyc = plus_long_cycle_consecutif(gen)
    boucle = bool(cyc["longueur"] >= 8 or (seg["longueur"] >= 12 and seg["occurrences"] >= 3))
    gram = mesurer_gram(texte, analyseur)
    return {
        "octets": len(gen), "texte": texte, "utf8": {"strict": e["strict"], "invalides": e["invalides"]},
        "mots": len(mots),
        "mots_valides_v14_generation": round(val14, 4),
        "mots_valides_50k_generation": round(val50, 4),
        "repetition_trigrammes_generation": rep_tri,
        "plus_long_segment_repete": seg,
        "plus_long_cycle_consecutif": cyc,
        "boucle": boucle,
        "grammaticalite": gram,
    }


def charger_modele(chemin: str, device: str):
    ck = torch.load(str(RACINE / chemin), map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = NativeModel(cfg)
    m.load_state_dict(ck["state"])
    m.to(device).eval()
    side = pathlib.Path(str(RACINE / chemin) + ".json")
    sidecar = json.loads(side.read_text(encoding="utf-8")) if side.is_file() else {}
    return m, cfg, sidecar


def charger_aleatoire(cfg: NativeConfig, device: str, graine: int = GRAINE):
    torch.manual_seed(graine)
    m = NativeModel(cfg).to(device).eval()
    return m


@torch.no_grad()
def generer(m, prompt: str, n: int, top_k: int, temperature: float, graine: int = GRAINE) -> bytes:
    ids = list(prompt.encode("utf-8")) or [32]
    debut = len(ids)
    dev = next(m.parameters()).device
    if temperature > 0:
        torch.manual_seed(graine)   # même flux pour chaque prompt/modele : comparaison appariée
    for _ in range(n):
        x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
        logits = m(x)["logits"][0, -1]
        if temperature <= 0:
            suivant = int(logits.argmax())
        else:
            logits = logits / temperature
            if top_k > 0:
                v, i = logits.topk(min(top_k, logits.numel()))
                logits = torch.full_like(logits, float("-inf"))
                logits[i] = v
            suivant = int(torch.multinomial(torch.softmax(logits, -1), 1))
        ids.append(suivant)
    return bytes(ids[debut:])


def generer_unigramme(prompt: str, n: int, graine: int = GRAINE) -> bytes:
    if not hasattr(generer_unigramme, "_p"):
        import numpy as np
        freq = np.zeros(256, dtype=np.float64)
        corpus = RACINE / "data/corpus_wiki_fr_palier1/train.txt"
        with corpus.open("rb") as f:
            bloc = f.read(4 * 1024 * 1024)
        for b in range(256):
            freq[b] = bloc.count(bytes([b]))
        generer_unigramme._p = freq / freq.sum()
        generer_unigramme._rng = np.random.default_rng(graine)
    import numpy as np
    tirage = generer_unigramme._rng.choice(256, size=n, p=generer_unigramme._p)
    return tirage.astype(np.uint8).tobytes()


def agreger(lignes: list[dict]) -> dict:
    n = len(lignes)
    return {
        "textes": n,
        "utf8_strict": sum(1 for l in lignes if l["utf8"]["strict"]),
        "octets_invalides": sum(l["utf8"]["invalides"] for l in lignes),
        "mots_valides_v14_generation": round(sum(l["mots_valides_v14_generation"] for l in lignes) / n, 4),
        "mots_valides_50k_generation": round(sum(l["mots_valides_50k_generation"] for l in lignes) / n, 4),
        "repetition_trigrammes_generation_max": max(l["repetition_trigrammes_generation"] for l in lignes),
        "plus_long_cycle_max": max(l["plus_long_cycle_consecutif"]["longueur"] for l in lignes),
        "plus_long_segment_max": max(l["plus_long_segment_repete"]["longueur"] for l in lignes),
        "boucles": sum(1 for l in lignes if l["boucle"]),
        "gv_moyen": round(sum(l["grammaticalite"]["gv"] for l in lignes) / n, 2),
        "sorties_avec_gv": sum(1 for l in lignes if l["grammaticalite"]["gv"] > 0),
        "gv": [l["grammaticalite"]["gv"] for l in lignes],
        "ciment": round(sum(l["grammaticalite"]["ciment"] for l in lignes) / n, 4),
        "attaches": round(sum(l["grammaticalite"]["attaches"] for l in lignes) / n, 4),
    }


def juger(ag: dict) -> dict:
    """Les quatre règles du critère v2 ; une seule liste de booléens, pas d'ajustement."""
    n = ag["textes"]
    regles = {
        "utf8": ag["utf8_strict"] == n and ag["octets_invalides"] == 0,
        "mots": ag["mots_valides_v14_generation"] >= 0.50,
        "boucle": ag["boucles"] == 0 and ag["repetition_trigrammes_generation_max"] <= 3,
        "syntaxe": ag["sorties_avec_gv"] * 3 >= 2 * n and ag["ciment"] >= 0.40,
    }
    return {**regles, "passe": all(regles.values())}


def mesurer_modele(nom: str, m, cfg: NativeConfig, role: str, reglages, analyseur,
                   n: int = N, avec_controle_determinisme: bool = True) -> dict:
    res = {"role": role, "parametres": m.nb_parametres(), "architecture": cfg.__dict__,
           "regimes": {}}
    for r in reglages:
        lignes, lignes50, det = [], [], None
        for prompt in PROMPTS:
            t0 = time.perf_counter()
            gen = generer(m, prompt, n, r["top_k"], r["temperature"], GRAINE)
            dt = time.perf_counter() - t0
            if avec_controle_determinisme and prompt == PROMPTS[0]:
                gen2 = generer(m, prompt, n, r["top_k"], r["temperature"], GRAINE)
                det = gen2 == gen
            m200 = mesurer_gen(gen, analyseur)
            m50 = mesurer_gen(gen[:min(N_COURT, n)], analyseur)
            m200.update({"prompt": prompt, "regime": r["nom"], "secondes": round(dt, 2),
                         "octets_s": round(n / dt, 1) if dt > 0 else None})
            lignes.append(m200); lignes50.append(m50)
            print(f"[{nom}/{r['nom']}] {prompt!r} → {m200['texte'][:80]!r} "
                  f"({m200['secondes']:.1f} s, boucle={m200['boucle']})", file=sys.stderr, flush=True)
        ag = agreger(lignes)
        ag50 = agreger(lignes50)
        res["regimes"][r["nom"]] = {
            "reglage": r, "deterministe": det, "lignes": lignes,
            "agregat": ag,
            "premiers_50_agregat": {
                "mots_valides_v14_generation": ag50["mots_valides_v14_generation"],
                "repetition_trigrammes_generation_max": ag50["repetition_trigrammes_generation_max"],
                "boucles": ag50["boucles"],
                "ciment": ag50["ciment"],
                "gv_moyen": ag50["gv_moyen"],
            },
            "jugement": juger(ag),
        }
    return res


def main() -> None:
    global VOCAB_V14, VOCAB_50K
    ap = argparse.ArgumentParser()
    ap.add_argument("--modeles", default="q28_142m,palier1_73m,reference_34m")
    ap.add_argument("--controles", action="store_true")
    ap.add_argument("--n", type=int, default=N, help="octets par sortie (défaut 200)")
    ap.add_argument("--graine", type=int, default=GRAINE)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--sortie", default="reports/palier1-critere.json")
    a = ap.parse_args()
    global VOCAB_V14, VOCAB_50K
    VOCAB_V14 = charger_vocab_v14()
    VOCAB_50K = charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
    analyseur = bl.Heuristique()
    t0 = time.perf_counter()
    critere = json.loads(json.dumps(CRITERE))
    critere["octets"] = a.n
    sortie = {
        "schema": "drave.palier1-critere", "version": 1,
        "date": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "critere": critere,
        "dispositif": {
            "outil": "tools/banc_palier1_critere.py", "moteur": "torch (NativeModel, GPU)",
            "lexiques": {"v14": len(VOCAB_V14), "corpus_50k": len(VOCAB_50K)},
            "prompts": PROMPTS, "octets": N, "graine": GRAINE,
            "regimes": REGLAGES, "device": a.device,
        },
        "modeles": {}, "controles": {},
    }
    for nom in [x for x in a.modeles.split(",") if x]:
        spec = MODELES[nom]
        print(f"[{nom}] chargement {spec['pt']} …", file=sys.stderr, flush=True)
        m, cfg, sidecar = charger_modele(spec["pt"], a.device)
        res = mesurer_modele(nom, m, cfg, spec["role"], REGLAGES, analyseur, a.n)
        res["pt"] = spec["pt"]
        res["sidecar"] = {k: sidecar.get(k) for k in ("parametres", "pas", "corpus", "ppl_val", "window", "duree_s")}
        sortie["modeles"][nom] = res
        del m
        if a.device.startswith("cuda"):
            torch.cuda.empty_cache()
    if a.controles:
        # contrôle 1 : poids au hasard, même architecture que q28, régime jugé seulement
        ck = torch.load(str(RACINE / MODELES["q28_142m"]["pt"]), map_location="cpu", weights_only=False)
        cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
        m = charger_aleatoire(cfg, a.device)
        r = mesurer_modele("controle_aleatoire", m, cfg, "contrôle : poids au hasard (graine 1234)",
                           [r for r in REGLAGES if r["nom"] == CRITERE["regime_juge"]], analyseur,
                           a.n, False)
        sortie["controles"]["aleatoire"] = r
        del m
        if a.device.startswith("cuda"):
            torch.cuda.empty_cache()
        # contrôle 2 : unigramme d'octets du corpus (aucune structure)
        lignes = []
        for prompt in PROMPTS:
            gen = generer_unigramme(prompt, a.n, GRAINE)
            m200 = mesurer_gen(gen, analyseur)
            m200.update({"prompt": prompt, "regime": "unigramme_octets", "secondes": 0.0,
                         "octets_s": None})
            lignes.append(m200)
        ag = agreger(lignes)
        sortie["controles"]["unigramme"] = {
            "role": "contrôle : octets tirés à la fréquence du corpus, sans modèle",
            "regimes": {"unigramme_octets": {"lignes": lignes, "agregat": ag, "jugement": juger(ag)}},
        }
    sortie["duree_s"] = round(time.perf_counter() - t0, 1)
    out = RACINE / a.sortie
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(sortie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\nécrit {a.sortie} en {sortie['duree_s']} s", file=sys.stderr)
    # le tableau de lecture
    print(f"| modèle | régime | V14 gén. ({a.n} o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |")
    print("|---|---|---:|---:|---:|---:|---:|---|---|")
    for nom, r in list(sortie["modeles"].items()) + [
        (n, cr["regimes"][CRITERE["regime_juge"]]) for n, cr in sortie["controles"].items()
        if "regimes" in cr]:
        if nom in sortie["modeles"]:
            for reg, rr in r["regimes"].items():
                ag = rr["agregat"]; j = rr["jugement"]; p50 = rr["premiers_50_agregat"]
                verdict = "—" if reg != CRITERE["regime_juge"] else ("PASSE" if j["passe"] else "refusé")
                print(f"| {nom} | {reg} | {ag['mots_valides_v14_generation']:.3f} | "
                      f"{p50['mots_valides_v14_generation']:.3f} | {ag['boucles']} | "
                      f"{ag['repetition_trigrammes_generation_max']} | {ag['ciment']:.3f} | "
                      f"{ag['sorties_avec_gv']}/{ag['textes']} | {verdict} |")
        else:
            ag = r["agregat"]; j = r["jugement"]
            print(f"| {nom} | {CRITERE['regime_juge']} | {ag['mots_valides_v14_generation']:.3f} | — | "
                  f"{ag['boucles']} | {ag['repetition_trigrammes_generation_max']} | {ag['ciment']:.3f} | "
                  f"{ag['sorties_avec_gv']}/{ag['textes']} | {'PASSE' if j['passe'] else 'refusé'} |")


if __name__ == "__main__":
    main()
