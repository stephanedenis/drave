#!/usr/bin/env python3
"""banc_semantique.py — la requête française retrouve-t-elle l'article anglais par les atomes ?

POURQUOI. Le banc de recherche (Phase A) est **lexical** : il mesure des mots. Il ne dit rien de
la sémantique — et le mode « sens » y a fait 0,0. Il faut un banc où la **vérité** ne dépend pas
des mots : les 30 articles de la **DUDH** existent en français et en anglais, **appariés par
numéro**. La question : la signature d'un article français (les **14 atomes**, par le lexique)
retrouve-t-elle son article anglais (les 14 atomes, par le décomposeur) ? C'est le test le plus
direct de l'universalité des atomes : si les projections françaises et anglaises se rejoignent
au-delà du hasard, les atomes portent quelque chose qui traverse la langue.

LE DISPOSITIF. `data/udhr/articles.jsonl` (30 articles fra + eng) ; `signer_fr` (le lexique V14
français, 22 999 mots) ; `signer_en` (le décomposeur Panini, 7 542 mots) ; les **14 degrés** de
chaque signature ; le **cosinus** ; le rang de la diagonale. Contrôles : la **permutation** des
colonnes (1 000 tirages), le **baseline lexical** (les mots français contre les mots anglais), le
hasard (1/30).

CE QUI N'EST PAS MESURÉ. Les articles sont courts (383 et 341 caractères en moyenne) et le même
vocabulaire juridique les traverse : la mesure porte sur la **forme** des profils, pas sur une
compréhension. Les lexiques sont déséquilibrés (22 999 mots français contre 7 542 anglais) ; les
rôles manquent en français. Un résultat positif dirait « les atomes traversent la langue » ; il ne
dirait pas « la traduction est jugée ».

USAGE.
  python3 tools/banc_semantique.py
  python3 tools/banc_semantique.py --permutations 2000 --json reports/banc-semantique.json
"""

import argparse
import collections
import json
import pathlib
import random
import re
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.observateur import STOP_FR, STOP_EN  # noqa: E402

ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
STOP = STOP_FR | STOP_EN
MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")


def plier(m):
    return m.translate(PLI)


def articles():
    arts = collections.defaultdict(dict)
    for l in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(l)
        if isinstance(d.get("art"), int) and d.get("iso3") in ("fra", "eng"):
            arts[d["art"]][d["iso3"]] = d.get("texte", "")
    return {a: v for a, v in sorted(arts.items()) if "fra" in v and "eng" in v}


def vecteur(deg):
    return np.array([float((deg or {}).get(a, 0.0)) for a in ATOMES], dtype=np.float32)


def cosinus(A, B, centre=False):
    if centre:
        A = A - A.mean(0, keepdims=True)
        B = B - B.mean(0, keepdims=True)
    na = np.linalg.norm(A, axis=1); na[na == 0] = 1
    nb = np.linalg.norm(B, axis=1); nb[nb == 0] = 1
    return (A / na[:, None]) @ (B / nb[:, None]).T


def js_divergence(A, B):
    """La divergence de Jensen-Shannon entre les distributions d'atomes (0 = identiques)."""
    A = np.clip(A, 0, None); B = np.clip(B, 0, None)
    A = A / np.maximum(A.sum(1, keepdims=True), 1e-9)
    B = B / np.maximum(B.sum(1, keepdims=True), 1e-9)
    S = np.zeros((A.shape[0], B.shape[0]), dtype=np.float32)
    for i in range(A.shape[0]):
        p = A[i]
        for j in range(B.shape[0]):
            q = B[j]
            m = (p + q) / 2
            mask_p = p > 0; mask_q = q > 0
            kl_p = float(np.sum(p[mask_p] * np.log(p[mask_p] / m[mask_p])))
            kl_q = float(np.sum(q[mask_q] * np.log(q[mask_q] / m[mask_q])))
            S[i, j] = 0.5 * kl_p + 0.5 * kl_q
    return S


def rangs(S):
    """Pour chaque ligne i, le rang de la colonne i — avec les ex æquo traités par l'espérance.

    Un score nul partout (textes disjoints) rend tous les rangs possibles : le rang attendu est la
    moyenne des 1/r sur le groupe d'égalité, pas l'ordre d'`argsort` (qui flattait le hasard)."""
    out = []
    for i in range(S.shape[0]):
        s = S[i]
        plus = int(np.sum(s > s[i] + 1e-9))
        egal = int(np.sum(np.abs(s - s[i]) <= 1e-9))
        r_debut, r_fin = plus + 1, plus + egal
        rr = float(np.mean([1.0 / r for r in range(r_debut, r_fin + 1)]))
        p1 = (1.0 / egal) if plus == 0 else 0.0
        p5 = 0.0 if plus >= 5 else min(1.0, (5 - plus) / egal)
        out.append((rr, p1, p5))
    return out


def metriques(rs):
    n = len(rs)
    mrr = sum(x[0] for x in rs) / n
    p1 = sum(x[1] for x in rs) / n
    p5 = sum(x[2] for x in rs) / n
    return round(mrr, 4), round(p1, 4), round(p5, 4)


def baseline_lexical(textes_fr, textes_en):
    """Les mots français contre les mots anglais (sans atomes) : le contrôle lexical."""
    def mots(t):
        return set(plier(m) for m in MOT.findall(t.lower()) if len(m) >= 3 and m not in STOP)
    F = [mots(t) for t in textes_fr]
    E = [mots(t) for t in textes_en]
    S = np.zeros((len(F), len(E)), dtype=np.float32)
    for i, a in enumerate(F):
        for j, b in enumerate(E):
            S[i, j] = len(a & b) / (len(a) + 1)
    return metriques(rangs(S))


def retirer_cognates(textes_fr, textes_en):
    """Retire les mots présents dans les deux langues (cognates, noms propres, emprunts)."""
    def mots(t):
        return set(plier(m) for m in MOT.findall(t.lower()) if len(m) >= 3 and m not in STOP)
    commun = set().union(*[mots(t) for t in textes_fr]) & \
             set().union(*[mots(t) for t in textes_en])
    def filtrer(t):
        gardes = [m for m in MOT.findall(t) if plier(m) not in commun]
        return " ".join(gardes)
    return [filtrer(t) for t in textes_fr], [filtrer(t) for t in textes_en], len(commun)


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--permutations", type=int, default=1000)
    a.add_argument("--sans-cognates", action="store_true",
                   help="retirer les mots communs aux deux langues avant de signer")
    a.add_argument("--json", default=str(RACINE / "reports/banc-semantique.json"))
    args = a.parse_args()

    arts = articles()
    ids = list(arts)
    textes_fr = [arts[i]["fra"] for i in ids]
    textes_en = [arts[i]["eng"] for i in ids]
    print(f"{len(ids)} articles appariés (fra + eng)", flush=True)

    from tools.drave_quotidien import signer_fr, signer_en
    from tools.lexique_v14 import charger
    from tools.rsn_atomes import charger_decomposeur
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    decomp, _ = charger_decomposeur()

    if args.sans_cognates:
        textes_fr, textes_en, n_commun = retirer_cognates(textes_fr, textes_en)
        print(f"cognates retirés : {n_commun} mots communs", flush=True)

    F = np.array([vecteur(signer_fr(t, lex, ybar, langue="fra")["annotation"].get("degres"))
                  for t in textes_fr], dtype=np.float32)
    E = np.array([vecteur(signer_en(t, decomp)["annotation"].get("degres"))
                  for t in textes_en], dtype=np.float32)

    S = cosinus(F, E)
    r_fr_en = rangs(S)
    mrr, p1, p5 = metriques(r_fr_en)
    print(f"FR → EN (cosinus) : MRR@30 {mrr} · P@1 {p1} · P@5 {p5} · hasard 1/{len(ids)}")
    Sc = cosinus(F, E, centre=True)
    r_c = rangs(Sc); m_c, p1_c, _ = metriques(r_c)
    print(f"FR → EN (centré)  : MRR@30 {m_c} · P@1 {p1_c}")
    Sj = -js_divergence(F, E)   # plus proche = plus grand
    r_j = rangs(Sj); m_j, p1_j, _ = metriques(r_j)
    print(f"FR → EN (JS)      : MRR@30 {m_j} · P@1 {p1_j}")

    S2 = cosinus(E, F)
    r_en_fr = rangs(S2)
    mrr2, p12, p52 = metriques(r_en_fr)
    print(f"EN → FR : MRR@30 {mrr2} · P@1 {p12} · P@5 {p52}")

    rng = random.Random(20261130)
    nuls, nuls_c = [], []
    for _ in range(args.permutations):
        perm = list(range(len(ids)))
        rng.shuffle(perm)
        nuls.append(metriques(rangs(cosinus(F, E[perm])))[0])
        nuls_c.append(metriques(rangs(cosinus(F, E[perm], centre=True)))[0])
    p = (1 + sum(1 for x in nuls if x >= mrr)) / (1 + len(nuls))
    p_c = (1 + sum(1 for x in nuls_c if x >= m_c)) / (1 + len(nuls_c))
    print(f"permutation (cosinus) : nul {np.mean(nuls):.4f} ± {np.std(nuls):.4f} · p {p:.4f}")
    print(f"permutation (centré)  : nul {np.mean(nuls_c):.4f} ± {np.std(nuls_c):.4f} · p {p_c:.4f}")

    lex_mrr, lex_p1, lex_p5 = baseline_lexical(textes_fr, textes_en)
    print(f"baseline lexicale (mots) : MRR {lex_mrr} · P@1 {lex_p1}")

    res = {
        "schema": "drave.banc-semantique", "version": 1, "date": "2026-11-30",
        "dispositif": {"articles": len(ids), "langues": ["fra", "eng"],
                        "sans_cognates": bool(args.sans_cognates),
                        "metriques": {"cosinus": [mrr, p1, p5],
                                       "centre": [m_c, p1_c],
                                       "js": [m_j, p1_j]},
                        "signature_fr": "lexique V14 22 999 mots",
                        "signature_en": "décomposeur Panini 7 542 mots",
                        "metrique": "cosinus des 14 degrés, rang de l'article apparié",
                        "permutations": args.permutations},
        "fr_vers_en": {"mrr@30": mrr, "p@1": p1, "p@5": p5, "rangs": r_fr_en},
        "en_vers_fr": {"mrr@30": mrr2, "p@1": p12, "p@5": p52, "rangs": r_en_fr},
        "permutation": {"nul_moyen": round(float(np.mean(nuls)), 4),
                         "nul_ecart": round(float(np.std(nuls)), 4), "p": round(p, 4),
                         "centre_nul_moyen": round(float(np.mean(nuls_c)), 4),
                         "centre_nul_ecart": round(float(np.std(nuls_c)), 4),
                         "centre_p": round(p_c, 4)},
        "baseline_lexicale": {"mrr@30": lex_mrr, "p@1": lex_p1, "p@5": lex_p5},
        "hasard": round(1.0 / len(ids), 4),
    }
    pathlib.Path(args.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(args.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"JSON : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
