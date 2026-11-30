#!/usr/bin/env python3
"""lexique_de_cooc.py — un lexique V14 allemand par co-occurrence sur les articles parallèles.

POURQUOI. Le transfert par embeddings (bge-m3) est **bloqué** : le serveur d'embeddings ferme la
connexion après 300 à 6 000 tâches (deux tailles de lots, redémarrages, relevé dans
`reports/rapport-lexique-de.md`). Ce script tente le transfert **sans serveur** : les 31 articles
de la DUDH sont **traduits** (fra/deu), donc les mots qui co-occurrent dans un article sont des
traductions probables. On compte les co-occurrences FR × DE, on garde les associations à **PMI
positif**, et chaque mot allemand reçoit la moyenne (pondérée par le PMI) des vecteurs V14 de ses
**k meilleurs voisins français**. L'évaluation est **leave-one-out** : pour chaque article tenu à
l'écart, le lexique allemand est reconstruit **sans ses co-occurrences**, l'article allemand est
signé, et l'on mesure s'il retrouve son article français parmi les 31.

LE DISPOSITIF. `data/udhr/articles.jsonl` (31 articles fra+deu) ; `mots_fr` (lemmatisation
française) ; le lexique FR 22 999 mots ; PMI ; k = 5 ; cosinus **centré** ; permutations ;
baseline lexicale (les mots communs FR/DE).

CE QUI N'EST PAS MESURÉ. La qualité des traductions induites (31 articles, vocabulaire étroit) ;
les mots hors articles ; la polysémie. Le résultat est une **borne basse** du transfert : peu de
données, méthode simple.

USAGE.
  python3 tools/lexique_de_cooc.py --permutations 10000
"""

import argparse
import collections
import json
import math
import pathlib
import random
import re
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.lexique_v14 import ATOMES, charger  # noqa: E402
from tools.drave_quotidien import signer_fr  # noqa: E402
from tools.v14_francais import mots_fr  # noqa: E402

STOP_FR = set("""le la les de des un une et est que qui dans pour avec sur pas il elle nous vous
ils sont au aux ce cette ces du en y à a l d se ne n plus moins très tout tous toute toutes autre
autres même aussi comme son sa ses leur leurs on je tu""".split())
STOP_DE = set("""der die das und in zu von mit sich des auf für ist im dem nicht ein eine als auch
es an werden aus er hat dass sie nach wird bei einer um am sind noch wie einem über einen so zum war
haben nur oder aber vor zur bis mehr durch man sein wurde sei welche ihre ihr wir ich du alle
dieser diese dieses diesen diesem""".split())
MOT_DE = re.compile(r"[a-zäöüß]+")


def articles():
    arts = {}
    for l in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(l)
        if not isinstance(d.get("art"), int):
            continue
        if d.get("iso3") == "fra" and d.get("texte"):
            arts.setdefault(d["art"], {})["fra"] = d["texte"]
        if d.get("iso3") == "deu" and d.get("texte"):
            arts.setdefault(d["art"], {})["deu"] = d["texte"]
    return {a: v for a, v in sorted(arts.items()) if "fra" in v and "deu" in v}


def mots_fr_texte(t):
    return [m for m in mots_fr(t) if m and len(m) >= 3 and m not in STOP_FR]


def mots_de_texte(t):
    return [m for m in MOT_DE.findall(t.lower()) if len(m) >= 3 and m not in STOP_DE]


def cooc(arts, exclus=None):
    """Compte les co-occurrences FR × DE dans les articles (sauf `exclus`)."""
    co = collections.Counter()
    cf, cd = collections.Counter(), collections.Counter()
    for a, v in arts.items():
        if exclu := (exclus is not None and a == exclus):
            continue
        fr, de = mots_fr_texte(v["fra"]), mots_de_texte(v["deu"])
        for w in set(fr):
            cf[w] += 1
        for w in set(de):
            cd[w] += 1
        for x in set(fr):
            for y in set(de):
                co[(x, y)] += 1
    return co, cf, cd


def pmi_table(co, cf, cd, n):
    pmi = {}
    for (x, y), c in co.items():
        p = c / n
        px = cf[x] / n
        py = cd[y] / n
        if px == 0 or py == 0:
            continue
        v = math.log(p / (px * py)) if p > 0 else 0.0
        if v > 0:
            pmi[(x, y)] = v
    return pmi


def lexique_de(pmi, lex_fr, k=5):
    """De mot allemand → vecteur V14 (moyenne pondérée par le PMI de ses k voisins FR)."""
    par_de = collections.defaultdict(list)
    for (x, y), v in pmi.items():
        par_de[y].append((v, x))
    out = {}
    for y, voisins in par_de.items():
        voisins.sort(reverse=True)
        tot = 0.0
        acc = np.zeros(len(ATOMES), dtype=np.float32)
        for v, x in voisins[:k]:
            w = vecteur(lex_fr, x)
            if w is None:
                continue
            acc += v * w
            tot += v
        if tot:
            out[y] = acc / tot
    return out


def vecteur(lex, mot):
    v = lex.get(mot)
    if not v:
        return None
    return np.array([float(v.get(a, 0.0)) for a in ATOMES], dtype=np.float32)


def signer_de(texte, lde):
    de = mots_de_texte(texte)
    acc = np.zeros(len(ATOMES), dtype=np.float32)
    connus = 0
    for m in de:
        w = lde.get(m)
        if w is None:
            continue
        acc += w
        connus += 1
    total = acc.sum()
    if total:
        acc = acc / total
    return acc, round(connus / max(len(de), 1), 4)


def rangs(S):
    out = []
    for i in range(S.shape[0]):
        s = S[i]
        plus = int(np.sum(s > s[i] + 1e-9))
        egal = int(np.sum(np.abs(s - s[i]) <= 1e-9))
        out.append(float(np.mean([1.0 / r for r in range(plus + 1, plus + egal + 1)])))
    return out


def cos(A, B, centre=False):
    if centre:
        A = A - A.mean(0, keepdims=True)
        B = B - B.mean(0, keepdims=True)
    na = np.linalg.norm(A, axis=1); na[na == 0] = 1
    nb = np.linalg.norm(B, axis=1); nb[nb == 0] = 1
    return (A / na[:, None]) @ (B / nb[:, None]).T


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--permutations", type=int, default=10000)
    a.add_argument("--k", type=int, default=5)
    a.add_argument("--json", default=str(RACINE / "reports/banc-semantique-de.json"))
    args = a.parse_args()

    lex_fr, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    arts = articles()
    ids = list(arts)
    F = []
    for i in ids:
        c = signer_fr(arts[i]["fra"], lex_fr, ybar, langue="fra")
        F.append([float(c["annotation"]["degres"].get(x, 0.0)) for x in ATOMES])
    F = np.array(F, dtype=np.float32)

    # leave-one-out : une table par article tenu à l'écart
    D, couv = [], []
    for i in ids:
        co, cf, cd = cooc(arts, exclus=i)
        n = sum(cf.values()) or 1
        pmi = pmi_table(co, cf, cd, n)
        lde = lexique_de(pmi, lex_fr, args.k)
        v, c = signer_de(arts[i]["deu"], lde)
        D.append(v); couv.append(c)
    D = np.array(D, dtype=np.float32)
    print(f"couverture allemande moyenne : {np.mean(couv):.3f} · "
          f"articles : {len(ids)}", flush=True)

    S = cos(F, D, centre=True)
    r = rangs(S)
    mrr = sum(r) / len(r)
    p1 = sum(1 for x in r if x >= 1 - 1e-9) / len(r)
    p5 = sum(1 for x in r if x >= 1 / 5) / len(r)
    print(f"FR → DE (centré, co-occurrence) : MRR {mrr:.4f} · P@1 {p1:.4f} · P@5 {p5:.4f}")
    rng = random.Random(20261130)
    nuls = []
    for _ in range(args.permutations):
        perm = list(range(len(ids))); rng.shuffle(perm)
        nuls.append(sum(rangs(cos(F, D[perm], centre=True))) / len(r))
    p = (1 + sum(1 for x in nuls if x >= mrr)) / (1 + len(nuls))
    print(f"permutation : nul {np.mean(nuls):.4f} ± {np.std(nuls):.4f} · p {p:.4f}")

    res = {"schema": "drave.banc-semantique-de", "version": 1, "date": "2026-11-30",
           "methode": "co-occurrence FR/DE sur 31 articles parallèles, PMI, k=5, leave-one-out",
           "dispositif": {"articles": len(ids), "k": args.k,
                           "couverture_moyenne": round(float(np.mean(couv)), 4),
                           "permutations": args.permutations},
           "fr_vers_de": {"mrr": round(mrr, 4), "p@1": round(p1, 4), "p@5": round(p5, 4),
                           "rangs": [round(x, 4) for x in r]},
           "permutation": {"nul_moyen": round(float(np.mean(nuls)), 4),
                            "nul_ecart": round(float(np.std(nuls)), 4), "p": round(p, 4)},
           "hasard": round(1.0 / len(ids), 4)}
    pathlib.Path(args.json).write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                       encoding="utf-8")
    print(f"JSON : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
