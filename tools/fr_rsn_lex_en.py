#!/usr/bin/env python3
"""fr_rsn_lex_en.py — extension optionnelle du lexique V14 anglais (CPU, sans réseau).

DEUX APPORTS, MESURÉS SÉPARÉMENT :
  1. **repli morphologique** : pour un mot anglais inconnu du lexique Panini (7 542 mots),
     essayer des formes de base par suffixe (`sleeps`→`sleep`, `nations`→`nation`,
     `studied`→`study`, `running`→`run`, …) et reprendre le vecteur V14 exact de la base
     quand elle est au lexique ; c'est déterministe et sans apprentissage.
  2. **modèle ridge de caractères** : n-grammes de caractères (2–4, hachage signé 1 024
     dimensions, L2), régression ridge (λ = 10) des 7 542 vecteurs V14 anglais ; évalué
     sur deux découpes 80/20 (aléatoire et groupée par préfixe de 4 caractères), avec
     baselines (constante Ȳ, majoritaire) et contrôle par permutations des cibles. C'est
     un **petit signal** (le nom d'un mot prédit mal sa sémantique) ; il n'est utilisé
     qu'en dernier recours, après le lexique et la morphologie.

Le module ne modifie pas le pack `en` par défaut : `fr_rsn.analyser_en` reste sur le
lexique Panini seul ; l'extension est opt-in (`extension_lexicale="morphologie"` ou
`"morphologie+modele"`).

Usage :
  python3 tools/fr_rsn_lex_en.py --evaluer --json reports/fr-rsn-lex-en.json
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import pathlib
import random
import sys
import time
import zlib

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

DIM = 1024
NGRAMMES = (2, 3, 4)
LAMBDA = 10.0
GRAINE = 20261221
PERMUTATIONS = 20
EXTENSIONS = ("aucune", "morphologie", "morphologie+modele")

_MODELE_CACHE = None


# --------------------------------------------------------------------------- morphologie


def normaliser_mot(mot: str) -> str:
    return mot.lower().replace("’", "'").strip()


def candidats_morphologiques(mot: str, pos: str | None = None) -> list[str]:
    """Formes de base candidates, dans l'ordre déterministe (longueur de base ≥ 3).

    Flexions toujours essayées ; dérivations seulement si `pos` est fourni et compatible
    (NOUN : -ness/-ity/-ment/-ation/-tion/-sion ; ADJ : -ful/-less/-able/-ible/-ous/-ive/-al/-er/-est).
    """
    w = normaliser_mot(mot)
    cands: list[str] = []

    def ajouter(x: str):
        if len(x) >= 3 and x != w and x not in cands:
            cands.append(x)

    if w.endswith("'s"):
        ajouter(w[:-2])
    if w.endswith("ies") and len(w) > 4:
        ajouter(w[:-3] + "y")
    if w.endswith("ied") and len(w) > 4:
        ajouter(w[:-3] + "y")
    if w.endswith("es") and len(w) > 3:
        ajouter(w[:-2])
        ajouter(w[:-1])
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        ajouter(w[:-1])
    if w.endswith("ed") and len(w) > 3:
        ajouter(w[:-2])
        ajouter(w[:-1])
        if len(w) > 4 and w[-3] == w[-4]:
            ajouter(w[:-3])
    if w.endswith("ing") and len(w) > 4:
        ajouter(w[:-3])
        ajouter(w[:-3] + "e")
        if len(w) > 5 and w[-4] == w[-5]:
            ajouter(w[:-4])
    if w.endswith("ly") and len(w) > 4:
        ajouter(w[:-2])

    # Dérivations contrôlées par le POS du mot observé (heuristique anglaise).
    if pos == "NOUN":
        if w.endswith("ness") and len(w) > 5:
            b = w[:-4]
            if len(b) >= 3:
                ajouter(b)
                if b.endswith("i"):
                    ajouter(b[:-1] + "y")
        if w.endswith("ity") and len(w) > 5:
            b = w[:-3]
            if len(b) >= 4:
                ajouter(b)
                if b.endswith("i"):
                    ajouter(b[:-1] + "y")
        if w.endswith("ment") and len(w) > 5:
            ajouter(w[:-4])
        if w.endswith("ation") and len(w) > 6:
            stem = w[:-5]
            if len(stem) >= 4:
                ajouter(stem + "ate")
        elif w.endswith("tion") and len(w) > 7:
            stem = w[:-4]
            if len(stem) >= 5:
                ajouter(stem + "t")
                ajouter(stem + "e")
        elif w.endswith("sion") and len(w) > 7:
            stem = w[:-4]
            if len(stem) >= 5:
                ajouter(stem + "t")
                ajouter(stem + "e")
    elif pos == "ADJ":
        for suf, minlen, allow_y in (("ful", 3, True), ("less", 3, True),
                                      ("able", 4, True), ("ible", 4, True)):
            if w.endswith(suf) and len(w) > len(suf) + 2:
                b = w[:-len(suf)]
                if len(b) >= minlen:
                    ajouter(b)
                    if allow_y and b.endswith("i"):
                        ajouter(b[:-1] + "y")
        if w.endswith("ous") and len(w) > 6:
            b = w[:-3]
            if len(b) >= 4 and not b.endswith("u"):
                ajouter(b)
                if b.endswith("i"):
                    ajouter(b[:-1] + "y")
        if w.endswith("ive") and len(w) > 6:
            b = w[:-3]
            if len(b) >= 4:
                ajouter(b)
                ajouter(b + "e")
        if w.endswith("al") and len(w) > 6:
            b = w[:-2]
            if len(b) >= 4:
                ajouter(b)
                ajouter(b + "e")
                if b.endswith("i"):
                    ajouter(b[:-1] + "y")
        if w.endswith("er") and len(w) > 5:
            b = w[:-2]
            if len(b) >= 3:
                from tools import fr_rsn
                if fr_rsn._heuristique()._pos("en", b)[0] in ("ADJ", "ADV"):
                    ajouter(b)
        if w.endswith("est") and len(w) > 6:
            b = w[:-3]
            if len(b) >= 3:
                from tools import fr_rsn
                if fr_rsn._heuristique()._pos("en", b)[0] in ("ADJ", "ADV"):
                    ajouter(b)
    return cands


def resoudre_morphologie(mot: str, degres: dict,
                         pos: str | None = None) -> tuple[tuple[float, ...], str] | None:
    """Rend `(vecteur, base)` si une forme de base est au lexique, sinon `None`."""
    w = normaliser_mot(mot)
    # forme exacte avec apostrophe normalisée d'abord
    if w in degres:
        return tuple(degres[w]), w
    for c in candidats_morphologiques(w, pos):
        if c in degres:
            return tuple(degres[c]), c
    return None


# --------------------------------------------------------------------------- ridge caractères


def extraire_caracteristiques(mot: str, dim: int = DIM) -> dict[int, float]:
    """N-grammes de caractères 2–4 avec bords `^`/`$`, hachage signé déterministe, L2."""
    w = normaliser_mot(mot)
    s = "^" + w + "$"
    out: dict[int, float] = {}
    for n in NGRAMMES:
        for i in range(len(s) - n + 1):
            h = zlib.crc32(s[i:i + n].encode("utf-8"))
            idx = h % dim
            signe = 1.0 if ((h // dim) & 1) == 0 else -1.0
            out[idx] = out.get(idx, 0.0) + signe
    norme = math.sqrt(sum(v * v for v in out.values())) or 1.0
    return {k: v / norme for k, v in out.items()}


def _matrice_caracteristiques(mots: list[str], dim: int = DIM) -> np.ndarray:
    X = np.zeros((len(mots), dim + 1), dtype=np.float64)
    X[:, -1] = 1.0
    for i, w in enumerate(mots):
        for k, v in extraire_caracteristiques(w, dim).items():
            X[i, k] = v
    return X


def entrainer_ridge(degres: dict, mots: list[str] | None = None,
                    dim: int = DIM, lam: float = LAMBDA) -> dict:
    """Entraîne W (dim+1 × 14) par équations normales ; CPU, déterministe."""
    mots = sorted(mots if mots is not None else degres)
    X = _matrice_caracteristiques(mots, dim)
    Y = np.array([[degres[w][j] for j in range(14)] for w in mots], dtype=np.float64)
    t0 = time.perf_counter()
    A = X.T @ X + lam * np.eye(dim + 1)
    W = np.linalg.solve(A, X.T @ Y)
    duree = time.perf_counter() - t0
    return {"W": W, "dim": dim, "lam": lam, "mots": len(mots), "duree_s": duree}


def predire_ridge(modele: dict, mot: str) -> tuple[float, ...]:
    X = np.zeros(modele["dim"] + 1, dtype=np.float64)
    X[-1] = 1.0
    for k, v in extraire_caracteristiques(mot, modele["dim"]).items():
        X[k] = v
    p = np.clip(X @ modele["W"], 0.0, None)
    s = float(p.sum())
    if s <= 0.0:
        return tuple([0.0] * 14)
    return tuple(float(x) / s for x in p)


def modele_lexique_en() -> dict:
    """Modèle ridge entraîné sur tout le lexique Panini (cache processus)."""
    global _MODELE_CACHE
    if _MODELE_CACHE is None:
        from tools import fr_rsn
        degres = fr_rsn._instrument_en()["degres"]
        _MODELE_CACHE = entrainer_ridge(degres)
    return _MODELE_CACHE


# --------------------------------------------------------------------------- évaluation


def _metriques(P: np.ndarray, T: np.ndarray) -> dict:
    P = np.clip(P, 0.0, None)
    s = P.sum(axis=1, keepdims=True)
    P = np.divide(P, s, out=np.zeros_like(P), where=s > 0)
    den = np.maximum(1e-12, np.linalg.norm(P, axis=1) * np.linalg.norm(T, axis=1))
    cos = float(np.mean(np.sum(P * T, axis=1) / den))
    return {
        "top1": round(float((P.argmax(1) == T.argmax(1)).mean()), 4),
        "cosinus": round(cos, 4),
        "mae": round(float(np.abs(P - T).mean()), 4),
    }


def _decoupes(degres: dict) -> dict:
    mots = sorted(degres)
    rng = random.Random(GRAINE)
    idx = list(range(len(mots)))
    rng.shuffle(idx)
    test_r = sorted(idx[:len(mots) // 5])
    train_r = sorted(idx[len(mots) // 5:])
    test_g = [i for i, w in enumerate(mots) if (zlib.crc32(w[:4].encode("utf-8")) % 5) == 0]
    test_set = set(test_g)
    train_g = [i for i in range(len(mots)) if i not in test_set]
    return {"mots": mots, "test_alea": test_r, "train_alea": train_r,
            "test_groupe": test_g, "train_groupe": train_g}


def evaluer_ridge(degres: dict, permutations: int = PERMUTATIONS) -> dict:
    """Évalue le ridge sur deux découpes 80/20 + baselines + permutations des cibles."""
    dec = _decoupes(degres)
    mots = dec["mots"]
    Y = np.array([[degres[w][j] for j in range(14)] for w in mots], dtype=np.float64)
    X = _matrice_caracteristiques(mots)

    def fit_eval(tr, te):
        W = entrainer_ridge({w: degres[w] for w in [mots[i] for i in tr]},
                            [mots[i] for i in tr])
        # W est réordonné par sorted(mots_tr) ; on calcule avec X[tr] trié de la même façon
        tr_mots = sorted(mots[i] for i in tr)
        Xtr = _matrice_caracteristiques(tr_mots)
        Ytr = np.array([[degres[w][j] for j in range(14)] for w in tr_mots], dtype=np.float64)
        A = Xtr.T @ Xtr + LAMBDA * np.eye(DIM + 1)
        W = np.linalg.solve(A, Xtr.T @ Ytr)
        P = X[te] @ W
        return P, Y[te], tr_mots, Ytr

    sortie = {}
    for nom, tr, te in (("alea", dec["train_alea"], dec["test_alea"]),
                        ("groupe", dec["train_groupe"], dec["test_groupe"])):
        t0 = time.perf_counter()
        P, T, tr_mots, Ytr = fit_eval(tr, te)
        m = _metriques(P, T)
        duree = time.perf_counter() - t0
        ybar = Ytr.mean(axis=0)
        const = np.tile(ybar, (len(te), 1))
        m_const = _metriques(const, T)
        maj = int(Ytr.argmax(1).sum() and np.bincount(Ytr.argmax(1), minlength=14).argmax())
        maj_top1 = round(float((T.argmax(1) == maj).mean()), 4)
        # contrôle : étiquettes cibles permutées à l'entraînement
        rng = random.Random(GRAINE + (1 if nom == "groupe" else 0))
        nul_cos, nul_top1 = [], []
        for _ in range(permutations):
            perm = list(range(len(tr_mots)))
            rng.shuffle(perm)
            Yperm = Ytr[perm]
            Ap = _matrice_caracteristiques(tr_mots)
            Wp = np.linalg.solve(Ap.T @ Ap + LAMBDA * np.eye(DIM + 1), Ap.T @ Yperm)
            mp = _metriques(X[te] @ Wp, T)
            nul_cos.append(mp["cosinus"])
            nul_top1.append(mp["top1"])
        mc = sum(nul_cos) / len(nul_cos)
        mt = sum(nul_top1) / len(nul_top1)
        p_cos = (1 + sum(1 for x in nul_cos if x >= m["cosinus"])) / (1 + len(nul_cos))
        p_top1 = (1 + sum(1 for x in nul_top1 if x >= m["top1"])) / (1 + len(nul_top1))
        sortie[nom] = {
            "n_train": len(tr_mots), "n_test": len(te),
            "top1": m["top1"], "cosinus": m["cosinus"], "mae": m["mae"],
            "baseline_constante": m_const, "baseline_majoritaire_top1": maj_top1,
            "controle_cibles_permutees": {
                "permutations": permutations,
                "nul_cosinus_moyen": round(mc, 4),
                "nul_top1_moyen": round(mt, 4),
                "p_cosinus": round(p_cos, 4), "p_top1": round(p_top1, 4),
            },
            "duree_s": round(duree, 3),
        }
    return sortie


def evaluer_morphologie(degres: dict) -> dict:
    """Test synthétique : formes régulières générées depuis des bases tenues à l'écart."""
    dec = _decoupes(degres)
    mots = dec["mots"]
    test = [mots[i] for i in dec["test_groupe"]]
    regles = {
        "pluriel_s": lambda w: w + "s",
        "pluriel_es": lambda w: w + "es",
        "passe_ed": lambda w: w + "ed",
        "participe_ing": lambda w: w + "ing",
        "adverbe_ly": lambda w: w + "ly",
    }
    detail = {}
    for nom, f in regles.items():
        ok = tot = 0
        exemples = []
        for w in test:
            if len(w) < 4 or not w.isalpha():
                continue
            infle = f(w)
            if infle in degres:
                continue  # forme déjà connue : ce n'est pas un mot inconnu
            tot += 1
            res = resoudre_morphologie(infle, degres)
            if res is not None and res[1] == w:
                ok += 1
                if len(exemples) < 5:
                    exemples.append([infle, w])
        detail[nom] = {"n": tot, "corrects": ok,
                       "taux": round(ok / tot, 4) if tot else None,
                       "exemples": exemples}
    return detail


def mesurer(work: pathlib.Path | None = None) -> dict:
    """Banc F4 : modèle ridge, morphologie, et aval sur les 3 documents anglais."""
    from tools import fr_rsn
    inst = fr_rsn._instrument_en()
    degres = inst["degres"]
    t0 = time.perf_counter()
    ridge = evaluer_ridge(degres)
    d_ridge = time.perf_counter() - t0
    t0 = time.perf_counter()
    morpho = evaluer_morphologie(degres)
    d_morpho = time.perf_counter() - t0
    t0 = time.perf_counter()
    pleine = entrainer_ridge(degres)
    d_plein = time.perf_counter() - t0
    # aval : lexique seul, morphologie, morphologie+modèle
    aval = {}
    for mode in EXTENSIONS:
        res = fr_rsn.mesurer_en(work=(work if work is not None else None),
                                extension_lexicale=mode)
        docs = []
        for d in res["documents"]:
            docs.append({
                "id": d["id"],
                "couverture": d["rsn"]["couverture"],
                "inconnu": d["rsn"]["inconnu"],
                "confiance": d["rsn"]["confiance"],
                "statut_l3": d["rsn"]["statut_l3"],
                "atomes": d["rsn"]["atomes"],
                "extension": d["rsn"].get("extension_lexicale"),
                "rsn_valide": d["rsn"]["refus"] == [],
                "complet_exact": d["rejeu"]["complet"]["texte_exact"],
                "structure_lignes": d["rejeu"]["complet"]["structure_lignes_identique"],
                "semantique_chrf": d["rejeu"]["ablations"]["semantique"]["chrf"],
                "semantique_nu_chrf": d["rejeu"]["ablations"]["semantique_nu"]["chrf"],
                "atomes_accord_semantique": d["rejeu"]["ablations"]["semantique"]["accord_atomes"],
                "hash_semantique": d["rejeu"]["ablations"]["semantique"]["hash_identique"],
            })
        aval[mode] = {"agregat": res["agregat"], "documents": docs}

    def moyenne(vals):
        vals = [v for v in vals if isinstance(v, (int, float))]
        return round(sum(vals) / len(vals), 4) if vals else None

    ag = {}
    for mode, res in aval.items():
        ds = res["documents"]
        ag[mode] = {
            "couverture_moyenne": moyenne([d["couverture"] for d in ds]),
            "inconnu_moyen": moyenne([d["inconnu"] for d in ds]),
            "confiance_moyenne": moyenne([d["confiance"] for d in ds]),
            "semantique_chrf_macro": res["agregat"]["chrf_semantique_macro"],
            "semantique_nu_chrf_macro": res["agregat"]["chrf_semantique_nu_macro"],
            "complet_exact": res["agregat"]["complet_exact"],
            "structure_lignes_complet": res["agregat"]["structure_lignes_complet"],
            "miroir_hash_semantique": res["agregat"]["miroir_hash_semantique"],
            "atomes_accord_semantique_min": min(d["atomes_accord_semantique"] for d in ds),
        }
    return {
        "schema": "drave.fr-rsn-lex-en", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "langue": "eng", "modele": fr_rsn.VERSION_MODELE,
        "dispositif": {
            "commande": "python3 tools/fr_rsn_lex_en.py --evaluer --json reports/fr-rsn-lex-en.json --work work/fr-rsn-en-lex",
            "lexique_en": {"source": inst["source"], "mots": inst["mots"], "graphe": inst["graphe"]},
            "ridge": {"caracteristiques": "n-grammes de caracteres 2–4 avec bords ^/$",
                      "hachage_signe": DIM, "lambda": LAMBDA, "graine": GRAINE},
            "morphologie": {"regles": "possessif 's, pluriel -s/-es/-ies, passe -ed/-ied, participe -ing, adverbe -ly ; base de longueur >= 3",
                            "base": "reprend le vecteur V14 exact de la base au lexique"},
            "extensions": list(EXTENSIONS),
            "note": "extension opt-in ; le pack en par défaut reste le lexique Panini seul",
        },
        "modele_ridge": {"decoupes": ridge, "duree_evaluation_s": round(d_ridge, 3),
                         "entrainement_plein_s": round(d_plein, 3),
                         "entrainement_plein": {"mots": pleine["mots"], "dim": pleine["dim"],
                                                "lam": pleine["lam"], "duree_s": round(pleine["duree_s"], 3)}},
        "morphologie": {"test_formes_regulieres": morpho, "duree_s": round(d_morpho, 3)},
        "aval": aval,
        "agregat": ag,
        "limites": [
            "Le modèle ridge de caractères est faible : top1 ~31 % contre 27 % pour la majorité et cosinus ~0,78 contre 0,77 pour la constante ; il n'est qu'un dernier recours après le lexique et la morphologie.",
            "Le repli morphologique ne couvre que les flexions régulières (pas les verbes irréguliers, les noms propres ni les mots jamais vus) ; aucune validation humaine des analyses.",
            "Le lexique Panini (7 542 mots) est externe au dépôt et sa couverture reste partielle ; l'extension ne crée pas de sens, elle réutilise des vecteurs de base.",
            "Trois documents anglais du banc seulement ; le mode par défaut du pack en reste le lexique seul (extension opt-in).",
            "Le test morphologique synthétique ajoute des suffixes sans les règles d'orthographe anglaises complètes ; il mesure la reconnaissance des formes générées, pas la qualité linguistique.",
        ],
    }


def _main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Extension lexicale anglaise V14 (morphologie + ridge)")
    ap.add_argument("--evaluer", action="store_true", help="évaluer et écrire le JSON F4")
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-lex-en.json"))
    ap.add_argument("--work", help="répertoire de travail pour le banc aval")
    a = ap.parse_args(argv)
    if not a.evaluer:
        ap.print_help()
        return 0
    res = mesurer(pathlib.Path(a.work) if a.work else None)
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    r = res["modele_ridge"]["decoupes"]
    print(f"ridge aléa top1 {r['alea']['top1']} cos {r['alea']['cosinus']} (const {r['alea']['baseline_constante']['cosinus']})")
    print(f"aval : {res['agregat']}")
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(_main())
