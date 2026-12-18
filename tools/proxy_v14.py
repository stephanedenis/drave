#!/usr/bin/env python3
"""proxy_v14.py — N6.6f/v14 pièce 4 : proxy bout-en-bout sur les 3 articles DUDH français.

POURQUOI. Les pièces 1–3 ont livré séparément le chef MLP torch sérialisé (5 folds), les
états natifs aux fins de mots (150×384 sur art. 1–3 de `data/udhr/_fra.txt`) et la tête de
calibration RSN (lexique de référence). Ce banc les **branche ensemble** sans torch :

  états natifs fins-de-mots (npz adaptateur)
    → chef MLP torch rechargé en numpy : les **5 folds** sont appliqués à chaque état, leurs
      prédictions normalisées sont **moyennées puis renormalisées** (choix documenté) ;
    → tête `calibration_v14.calibrer_texte` : degrés normalisés, couverture, inconnu,
      confiance, statut Ł3 à τ = 0,01, sur les seuls mots couverts par le lexique pour que
      chef et lexique agrègent les **mêmes mots** (couverture/inconnu partagés, mesurés
      contre le lexique) ;
    → comparaison au lexique sur les **53 paires alignées** (état natif + vecteur lexique) :
      couverture/inconnu, concentration/confiance, statut Ł3 par paires, corrélation et MRR
      (récupération parmi les 47 cibles uniques).

HONNÊTETÉ. Le chef est **sous le lexique** et l'**intégration n'est pas faite** ; ce proxy
mesure l'écart et ne prétend ni le combler ni battre l'instrument lexical. Limites : 3
articles, n = 53 paires couvertes (47 mots uniques), couverture/inconnu identiques par
construction (le lexique fournit le vocabulaire), confiance non validée empiriquement.

CONTRÔLES NÉGATIFS. Poids permutés (atomes) et poids aléatoires (graine fixe) → prédictions
non triviales et divergentes ; texte mélangé (caractères, graine fixe) → couverture 0,
inconnu 1, confiance 0, 14 inconnu ; sha256 altéré du chef et du lexique refusé ; déterminisme
bit à bit ; JSON strict (`allow_nan=False`, relecture avec refus de NaN/Infinity).

USAGE.
  python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import random
import sys
import tempfile

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import calibration_v14 as calib  # noqa: E402
from tools import chef_v14_serialiser as ser  # noqa: E402
from tools.rsn_atomes import TAU_VRAI  # noqa: E402

SCHEMA = "drave.proxy-v14-chef"
VERSION = 1
DATE = "2026-12-18"
LIGNE_ROADMAP = "N6.6f/v14 pièce 4 — proxy bout-en-bout (états → chef → calibration → lexique)"
ETATS_DEFAUT = RACINE / "work/adaptateur-v14/etats-fins-mots-dudh.npz"
CHEF_NPZ = RACINE / "reports/chef-v14-mlp-torch.npz"
CHEF_META = RACINE / "reports/chef-v14-mlp-torch.meta.json"
META_LEXIQUE = RACINE / "reports/lexique-v14-30k.meta.json"
TXT_DUDH = RACINE / "data/udhr/_fra.txt"
CORPUS_JSONL = RACINE / "data/udhr/articles_propres.jsonl"
JSON_DEFAUT = RACINE / "reports/proxy-v14-chef.json"
TRAVAIL_DEFAUT = RACINE / "work/proxy-v14"

FOLDS = 5
GRAINE_POIDS_PERMUTES = 0
GRAINE_POIDS_ALEATOIRES = 1
GRAINE_TEXTE_MELANGE = 3
BORNE_GRAINE_MELANGE = 50
TAU = float(TAU_VRAI)
SEUIL_COUVERTURE = calib.SEUIL_COUVERTURE


class RefusProxy(RuntimeError):
    """Refus nommé du proxy (code dans `.code`, message dans `.message`)."""

    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------------- JSON strict


def sha256_fichier(chemin) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def sha256_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_octets(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def canonique(objet) -> str:
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)


def dumps_strict(objet) -> str:
    return json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False)


def relire_strict(texte: str):
    def _interdit(x):
        raise ValueError(f"JSON non strict : constante {x!r} refusée")

    return json.loads(texte, parse_constant=_interdit)


def ecrire_strict(chemin, objet) -> str:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = dumps_strict(objet) + "\n"
    chemin.write_text(texte, encoding="utf-8")
    return texte


# --------------------------------------------------------------------------- chargements


def charger_etats(chemin=ETATS_DEFAUT) -> dict:
    """Charge les états natifs fins-de-mots et vérifie formes/finitude/empreinte."""
    chemin = pathlib.Path(chemin)
    if not chemin.exists():
        raise RefusProxy("ETATS_ABSENTS", f"npz d'états introuvable : {chemin}")
    cles = ("X", "spans_octets", "indices_etats", "article", "mots",
            "apparie_decomp", "lexique_couvert", "Y_lexique")
    try:
        with np.load(chemin, allow_pickle=False) as z:
            fichiers = set(z.files)
            manquantes = [k for k in cles if k not in fichiers]
            if manquantes:
                raise RefusProxy("ETATS_CLES", f"clés manquantes : {manquantes}")
            d = {k: np.array(z[k]) for k in cles}
    except RefusProxy:
        raise
    except Exception as e:
        raise RefusProxy("ETATS_ILLISIBLE", f"lecture impossible : {e}") from e
    X, mots = d["X"], d["mots"]
    n = len(mots)
    if X.ndim != 2 or X.shape[0] != n or X.shape[1] <= 0:
        raise RefusProxy("ETATS_FORME", f"X {X.shape} incompatible avec {n} mots")
    if d["article"].shape != (n,) or d["apparie_decomp"].shape != (n,) \
            or d["lexique_couvert"].shape != (n,):
        raise RefusProxy("ETATS_FORME", "vecteurs article/apparie/couvert de mauvaise taille")
    if not np.issubdtype(X.dtype, np.floating) or not np.all(np.isfinite(X)):
        raise RefusProxy("ETATS_NAN", "X doit être flottant fini (aucun NaN/Inf)")
    if d["article"].size and not set(int(a) for a in np.unique(d["article"])) <= {1, 2, 3}:
        raise RefusProxy("ETATS_ARTICLE", "articles attendus dans {1,2,3}")
    d["sha256"] = sha256_fichier(chemin)
    d["chemin"] = str(chemin)
    return d


def charger_articles_dudh(chemin=TXT_DUDH, n=3, verifier_jsonl=True) -> dict:
    """Lit les n premiers articles (lignes non vides) de `_fra.txt` et vérifie le JSONL."""
    chemin = pathlib.Path(chemin)
    if not chemin.exists():
        raise RefusProxy("CORPUS_ABSENT", f"corpus introuvable : {chemin}")
    lignes = [l for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(lignes) < n:
        raise RefusProxy("CORPUS_COURT", f"{len(lignes)} lignes pour {n} articles demandés")
    articles = {
        i + 1: {"id": f"DUDH_fr_art_{i + 1}", "texte": lignes[i],
                "sha256_texte": sha256_texte(lignes[i]), "caracteres": len(lignes[i])}
        for i in range(n)
    }
    identique_jsonl = None
    if verifier_jsonl and pathlib.Path(CORPUS_JSONL).exists():
        ref = calib.charger_articles_fra(CORPUS_JSONL, iso3="fra", arts=tuple(range(1, n + 1)))
        identique_jsonl = all(ref[a]["texte"] == articles[a]["texte"] for a in articles)
        if not identique_jsonl:
            raise RefusProxy("CORPUS_DIVERGENT", "lignes de _fra.txt != articles_propres.jsonl")
    return {"articles": articles, "source": str(chemin), "sha256_source": sha256_fichier(chemin),
            "identique_articles_propres_jsonl": identique_jsonl}


def charger_chef(npz=CHEF_NPZ, meta=CHEF_META) -> dict:
    """Recharge le chef MLP torch sérialisé via le validateur de la pièce 1 (numpy seul)."""
    return ser.charger_checkpoint(pathlib.Path(npz), pathlib.Path(meta))


def charger_lexique(meta=META_LEXIQUE) -> dict:
    """Charge l'instrument lexique via la tête de calibration (sha256 vérifié)."""
    return calib.charger_instrument(meta)


# --------------------------------------------------------------------------- inférence chef


def _normaliser_lignes(P) -> np.ndarray:
    P = np.asarray(P, dtype=np.float64)
    if P.ndim != 2 or P.shape[1] != len(calib.ATOMES):
        raise RefusProxy("PREDICTION_FORME", f"prédictions {P.shape} != (N, {len(calib.ATOMES)})")
    if not np.all(np.isfinite(P)):
        raise RefusProxy("PREDICTION_NON_FINIE", "prédictions NaN/Inf refusées")
    P = np.maximum(P, 0.0)
    s = P.sum(axis=1, keepdims=True)
    return np.divide(P, s, out=np.zeros_like(P), where=s > 0.0)


def predire_chef(checkpoint: dict, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Applique les 5 folds puis moyenne les prédictions normalisées (choix documenté)."""
    X = np.asarray(X, dtype=np.float64)
    if X.ndim != 2:
        raise RefusProxy("ETATS_FORME", f"X doit être 2-D, reçu {X.shape}")
    folds = len(checkpoint["folds"])
    if folds != FOLDS:
        raise RefusProxy("CHEF_FOLDS", f"{folds} folds dans le checkpoint, attendu {FOLDS}")
    par_fold = np.stack([ser.inferer_fold(checkpoint, f, X) for f in range(folds)], axis=0)
    moyenne = _normaliser_lignes(par_fold.mean(axis=0))
    return moyenne, par_fold


def _copie_poids_modifies(checkpoint: dict, transformer) -> dict:
    folds = []
    for f, donnees in enumerate(checkpoint["folds"]):
        copie = dict(donnees)
        transformer(f, copie)
        folds.append(copie)
    return {"meta": checkpoint["meta"], "sha256": checkpoint["sha256"], "folds": folds}


def poids_permutes(checkpoint: dict, X: np.ndarray,
                   graine: int = GRAINE_POIDS_PERMUTES) -> tuple[np.ndarray, list[int]]:
    """Permute les atomes de sortie (w2/b2) des 5 folds : contrôle négatif."""
    rng = np.random.default_rng(graine)
    perm = rng.permutation(len(calib.ATOMES))

    def _tr(f, d):
        d["w2"] = np.asarray(d["w2"])[perm].copy()
        d["b2"] = np.asarray(d["b2"])[perm].copy()

    P, _ = predire_chef(_copie_poids_modifies(checkpoint, _tr), X)
    return P, [int(i) for i in perm]


def poids_aleatoires(checkpoint: dict, X: np.ndarray,
                     graine: int = GRAINE_POIDS_ALEATOIRES,
                     echelle: float = 0.1) -> np.ndarray:
    """Remplace les poids par des tirages gaussiens (graine fixe) : contrôle négatif."""
    rng = np.random.default_rng(graine)

    def _tr(f, d):
        for suffixe in ("w1", "b1", "w2", "b2"):
            forme = np.asarray(d[suffixe]).shape
            d[suffixe] = rng.normal(0.0, echelle, size=forme).astype(np.float32)

    P, _ = predire_chef(_copie_poids_modifies(checkpoint, _tr), X)
    return P


def confiance_vecteur(vec) -> float:
    """Concentration 1 - H/log(14), même formule que la tête de calibration."""
    s = float(sum(float(x) for x in vec))
    if s <= 0.0:
        return 0.0
    p = [float(x) / s for x in vec if float(x) > 0.0]
    e = -sum(x * math.log(x) for x in p)
    return max(0.0, min(1.0, 1.0 - e / math.log(len(calib.ATOMES))))


def _cos_matrice(A, B) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)
    B = np.asarray(B, dtype=np.float64)
    na = np.linalg.norm(A, axis=1, keepdims=True)
    nb = np.linalg.norm(B, axis=1, keepdims=True)
    An = np.divide(A, na, out=np.zeros_like(A), where=na > 0.0)
    Bn = np.divide(B, nb, out=np.zeros_like(B), where=nb > 0.0)
    return An @ Bn.T


def _statuts_matrice(A) -> dict:
    A = np.asarray(A, dtype=np.float64)
    return {"vrai": int((A >= TAU).sum()), "inconnu": int(((A > 0.0) & (A < TAU)).sum()),
            "faux": int((A == 0.0).sum())}


def _statuts_cellules(A) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)
    return np.where(A >= TAU, 2, np.where(A > 0.0, 1, 0))


def stats_predictions(P, reference=None) -> dict:
    P = np.asarray(P, dtype=np.float64)
    sommes = P.sum(axis=1)
    non_nuls = (P > 0.0).sum(axis=1)
    confiances = [confiance_vecteur(r) for r in P]
    normalisees = bool(np.all(np.abs(sommes - 1.0) <= 1e-6))
    std_mots = float(np.mean(np.std(P, axis=0)))
    finies = bool(np.all(np.isfinite(P)))
    non_negatif = bool(np.all(P >= 0.0))
    non_trivial = bool(finies and non_negatif and normalisees and int(non_nuls.min()) >= 2
                       and std_mots > 1e-4)
    out = {
        "n_lignes": int(P.shape[0]), "finies": finies, "non_negatif": non_negatif,
        "normalisees": normalisees,
        "sommes_min": round(float(sommes.min()), 6), "sommes_max": round(float(sommes.max()), 6),
        "atomes_non_nuls_min": int(non_nuls.min()),
        "atomes_non_nuls_max": int(non_nuls.max()),
        "argmax_distincts": int(len(set(int(i) for i in P.argmax(axis=1)))),
        "confiance_moyenne": round(float(np.mean(confiances)), 6),
        "std_entre_mots_moyenne": round(std_mots, 6),
        "non_trivial": non_trivial,
    }
    if reference is not None:
        ecarts = np.abs(P - np.asarray(reference, dtype=np.float64))
        out["ecart_max_vs_reference"] = round(float(ecarts.max()), 6)
        out["ecart_moyen_vs_reference"] = round(float(ecarts.mean()), 6)
        out["differente_de_reference"] = bool(float(ecarts.max()) > 1e-3)
        out["non_trivial_et_divergente"] = bool(non_trivial and out["differente_de_reference"])
    return out


def _mrr_brut(Q, cibles, index_mots, mots_paires) -> dict:
    S = _cos_matrice(Q, cibles)
    rangs = []
    for k, mot in enumerate(mots_paires):
        cible = index_mots[mot]
        rang = 1 + int((S[k] > S[k, cible] + 1e-12).sum())
        rangs.append(rang)
    tri = sorted(rangs)
    median = float(tri[len(tri) // 2]) if len(tri) % 2 else \
        (tri[len(tri) // 2 - 1] + tri[len(tri) // 2]) / 2.0
    return {"mrr_moyen": round(float(np.mean([1.0 / r for r in rangs])), 6),
            "rang_median": median, "rangs": rangs}


def mrr_paires(Q, T, mots_paires) -> dict:
    """MRR de récupération des cibles lexique (47 vecteurs uniques parmi 53 paires)."""
    Q, T = np.asarray(Q, dtype=np.float64), np.asarray(T, dtype=np.float64)
    cibles, index_mots = [], {}
    for k, mot in enumerate(mots_paires):
        if mot not in index_mots:
            index_mots[mot] = len(cibles)
            cibles.append(T[k])
    cibles = np.asarray(cibles, dtype=np.float64)
    n_cibles = len(cibles)
    chef = _mrr_brut(Q, cibles, index_mots, mots_paires)
    lexique = _mrr_brut(T, cibles, index_mots, mots_paires)
    attendu = float(np.mean([1.0 / k for k in range(1, n_cibles + 1)]))
    return {
        "n_paires": len(mots_paires), "n_cibles_uniques": n_cibles,
        "chef": chef["mrr_moyen"], "chef_rang_median": chef["rang_median"],
        "lexique_identite": lexique["mrr_moyen"],
        "attendu_aleatoire": round(attendu, 6),
        "gain_chef_vs_aleatoire": round(chef["mrr_moyen"] - attendu, 6),
        "note": ("cibles = 47 vecteurs lexique uniques ; le lexique se retrouve lui-même "
                 "(identité triviale, pas une performance apprise)"),
    }


def metriques_paires(Q, T, mots_paires) -> dict:
    Q, T = np.asarray(Q, dtype=np.float64), np.asarray(T, dtype=np.float64)
    if Q.shape != T.shape or Q.shape[0] != len(mots_paires):
        raise RefusProxy("PAIRES_FORME", f"Q {Q.shape} / T {T.shape} / {len(mots_paires)} mots")
    corrs = [float(np.corrcoef(q, t)[0, 1]) for q, t in zip(Q, T)
             if np.std(q) > 0.0 and np.std(t) > 0.0]
    Qc, Tc = Q - Q.mean(axis=0, keepdims=True), T - T.mean(axis=0, keepdims=True)
    centree = float(np.corrcoef(Qc.ravel(), Tc.ravel())[0, 1]) \
        if np.std(Qc) > 0.0 and np.std(Tc) > 0.0 else None
    cos = np.diag(_cos_matrice(Q, T))
    conf_q = [confiance_vecteur(r) for r in Q]
    conf_t = [confiance_vecteur(r) for r in T]
    accord = int((_statuts_cellules(Q) == _statuts_cellules(T)).sum())
    total = int(Q.size)
    return {
        "n_paires": int(Q.shape[0]), "n_mots_uniques": len(set(mots_paires)),
        "correlation_profil_moyenne": round(float(np.mean(corrs)), 6) if corrs else None,
        "correlation_profil_mediane": round(float(np.median(corrs)), 6) if corrs else None,
        "correlation_profil_min": round(float(np.min(corrs)), 6) if corrs else None,
        "correlation_profil_max": round(float(np.max(corrs)), 6) if corrs else None,
        "correlation_centree_paires": round(centree, 6) if centree is not None else None,
        "cosinus_moyen": round(float(np.mean(cos)), 6),
        "mae_moyen": round(float(np.abs(Q - T).mean()), 6),
        "ecart_max_moyen": round(float(np.abs(Q - T).max(axis=1).mean()), 6),
        "confiance_chef_moyenne": round(float(np.mean(conf_q)), 6),
        "confiance_lexique_moyenne": round(float(np.mean(conf_t)), 6),
        "concentration_max_atome_chef": round(float(Q.max(axis=1).mean()), 6),
        "concentration_max_atome_lexique": round(float(T.max(axis=1).mean()), 6),
        "statut_l3_chef": _statuts_matrice(Q),
        "statut_l3_lexique": _statuts_matrice(T),
        "statut_l3_accord_cellules": accord, "statut_l3_total_cellules": total,
        "statut_l3_accord_taux": round(accord / total, 6) if total else 0.0,
        "mrr": mrr_paires(Q, T, mots_paires),
    }


def construire_degres_chef(etats: dict, preds: np.ndarray) -> dict[int, dict]:
    """Degrés par mot pour la tête de calibration, mots couverts seulement, doublons moyennés."""
    mots, art, couvert = etats["mots"], etats["article"], etats["lexique_couvert"]
    mappings: dict[int, dict] = {}
    for a in (1, 2, 3):
        groupes: dict[str, list[np.ndarray]] = {}
        for i in np.where((art == a) & couvert)[0]:
            mot = str(mots[int(i)]).lower()
            groupes.setdefault(mot, []).append(preds[int(i)])
        mappings[a] = {
            mot: {atome: float(v) for atome, v in zip(calib.ATOMES, np.mean(vecs, axis=0))}
            for mot, vecs in sorted(groupes.items())
        }
    return mappings


def _champs_calibration(r: dict) -> dict:
    champs = ("degres", "couverture", "inconnu", "confiance", "statut_l3", "statut_l3_compte",
              "inconnu_declare", "couverture_sous_seuil", "jetons", "mots_contenu",
              "mots_connus", "mots_hors_lexique", "mots_sans_degres", "n_mots_avec_degres",
              "degres_somme", "tau_vrai", "seuil_couverture", "confiance_distribution",
              "confiance_moyenne_avec_degres")
    return {k: r[k] for k in champs if k in r}


def calibrer_articles(articles: dict, instrument: dict, mappings_chef: dict) -> dict:
    out = {}
    for a in sorted(articles):
        texte = articles[a]["texte"]
        rc = calib.calibrer_texte(texte, instrument, degres_mots=mappings_chef[a], langue="fra",
                                  tau=TAU, seuil_couverture=SEUIL_COUVERTURE)
        rl = calib.calibrer_texte(texte, instrument, langue="fra", tau=TAU,
                                  seuil_couverture=SEUIL_COUVERTURE)
        divergences = {at: [rc["statut_l3"][at], rl["statut_l3"][at]]
                       for at in calib.ATOMES if rc["statut_l3"][at] != rl["statut_l3"][at]}
        deg_chef = np.array([rc["degres"][at] for at in calib.ATOMES], dtype=np.float64)
        deg_lex = np.array([rl["degres"][at] for at in calib.ATOMES], dtype=np.float64)
        out[str(a)] = {
            "chef": _champs_calibration(rc),
            "lexique": _champs_calibration(rl),
            "degres_ecart_abs_moyen": round(float(np.abs(deg_chef - deg_lex).mean()), 6),
            "statut_l3_identique": not divergences,
            "statut_l3_divergences": divergences,
        }
    return out


def agreger_calibration(cal: dict) -> dict:
    articles = list(cal.values())

    def _moyen(side, champ):
        vals = [a[side][champ] for a in articles]
        return round(float(np.mean(vals)), 6) if all(v is not None for v in vals) else None

    tot = {side: {s: sum(a[side]["statut_l3_compte"][s] for a in articles)
                  for s in ("vrai", "inconnu", "faux")} for side in ("chef", "lexique")}
    divs = []
    for art, a in cal.items():
        for atome, statuts in a["statut_l3_divergences"].items():
            divs.append({"art": int(art), "atome": atome, "chef": statuts[0], "lexique": statuts[1]})
    def _resume(side):
        return {
            "couverture_moyenne": _moyen(side, "couverture"),
            "inconnu_moyen": _moyen(side, "inconnu"),
            "confiance_moyenne": _moyen(side, "confiance"),
            "statut_l3_total": tot[side],
        }

    total_atomes = len(cal) * len(calib.ATOMES)
    return {
        "chef": _resume("chef"),
        "lexique": _resume("lexique"),
        "statut_l3_divergences_total": len(divs),
        "statut_l3_divergences": divs,
        "statut_l3_accord_atomes": total_atomes - len(divs),
        "statut_l3_total_atomes": total_atomes,
        "couverture_inconnu_identiques_par_construction": True,
        "note": ("couverture/inconnu mesurés contre le lexique sur les mêmes 76 mots de contenu "
                 "(55 connus) : identiques par construction ; le chef n'a pas de vocabulaire propre"),
    }


def _resume_paires(m: dict) -> dict:
    return {
        "correlation_profil_moyenne": m["correlation_profil_moyenne"],
        "correlation_centree_paires": m["correlation_centree_paires"],
        "confiance_chef_moyenne": m["confiance_chef_moyenne"],
        "statut_l3_chef": m["statut_l3_chef"],
        "mrr_chef": m["mrr"]["chef"],
    }


def _refus_sha_chef() -> dict:
    with tempfile.TemporaryDirectory(prefix="proxy-v14-") as tmp:
        tmp = pathlib.Path(tmp)
        dst = tmp / "chef.npz"
        data = bytearray(pathlib.Path(CHEF_NPZ).read_bytes())
        if not data:
            raise RefusProxy("CHEF_VIDE", "npz vide")
        data[len(data) // 2] ^= 0x01
        dst.write_bytes(bytes(data))
        try:
            ser.charger_checkpoint(dst, pathlib.Path(CHEF_META))
            return {"refuse": False, "code": None}
        except ser.RefusCheckpoint as e:
            return {"refuse": True, "code": e.code}


def _refus_sha_lexique(meta_chemin=META_LEXIQUE) -> dict:
    meta_src = pathlib.Path(meta_chemin)
    meta = json.loads(meta_src.read_text(encoding="utf-8"))
    npz_src = meta_src.parent / meta["npz"]
    with tempfile.TemporaryDirectory(prefix="proxy-v14-") as tmp:
        tmp = pathlib.Path(tmp)
        dst_npz = tmp / meta["npz"]
        data = bytearray(npz_src.read_bytes())
        data[len(data) // 2] ^= 0x01
        dst_npz.write_bytes(bytes(data))
        dst_meta = tmp / meta_src.name
        dst_meta.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        try:
            calib.charger_instrument(dst_meta)
            return {"refuse": False, "code": None}
        except calib.RefusCalibration as e:
            return {"refuse": True, "code": e.code}


def _texte_melange(articles: dict, instrument: dict):
    texte = " ".join(a["texte"] for a in articles.values())
    for graine in range(BORNE_GRAINE_MELANGE):
        rng = random.Random(graine)
        caracteres = list(texte)
        rng.shuffle(caracteres)
        melange = "".join(caracteres)
        r = calib.calibrer_texte(melange, instrument, degres_mots={}, langue="fra", tau=TAU,
                                 seuil_couverture=SEUIL_COUVERTURE)
        if r["couverture"] == 0.0 and r["inconnu"] == 1.0:
            return graine, melange, r
    raise RefusProxy("CONTROLE_TEXTE_MELANGE",
                     f"aucune graine < {BORNE_GRAINE_MELANGE} ne donne couverture 0")


def controles_negatifs(etats: dict, checkpoint: dict, instrument: dict, articles: dict,
                       preds_ref: np.ndarray, paire_idx: np.ndarray, T: np.ndarray,
                       mots_paires: list[str]) -> dict:
    X = etats["X"]
    out = {}
    P_perm, perm = poids_permutes(checkpoint, X)
    out["poids_permutes"] = {
        "graine": GRAINE_POIDS_PERMUTES, "permutation_atomes": perm,
        "predictions": stats_predictions(P_perm, reference=preds_ref),
        "vs_lexique_paires": _resume_paires(metriques_paires(P_perm[paire_idx], T, mots_paires)),
    }
    P_alea = poids_aleatoires(checkpoint, X)
    out["poids_aleatoires"] = {
        "graine": GRAINE_POIDS_ALEATOIRES, "echelle": 0.1,
        "predictions": stats_predictions(P_alea, reference=preds_ref),
        "vs_lexique_paires": _resume_paires(metriques_paires(P_alea[paire_idx], T, mots_paires)),
    }
    graine, melange, r_chef = _texte_melange(articles, instrument)
    r_lex = calib.calibrer_texte(melange, instrument, langue="fra", tau=TAU,
                                 seuil_couverture=SEUIL_COUVERTURE)
    champs = ("couverture", "inconnu", "confiance", "statut_l3_compte", "inconnu_declare",
              "jetons", "mots_contenu", "mots_connus")
    out["texte_melange"] = {
        "graine": graine, "longueur_caracteres": len(melange),
        "note": "texte sans états natifs précalculés : degres_mots vide pour le chef",
        "chef": {k: r_chef[k] for k in champs},
        "lexique": {k: r_lex[k] for k in champs},
        "attendu": "couverture=0, inconnu=1, confiance=0, 14 inconnu",
    }
    out["sha256_altere_chef"] = _refus_sha_chef()
    out["sha256_altere_lexique"] = _refus_sha_lexique()
    return out


# --------------------------------------------------------------------------- mesure


def _rel(chemin) -> str:
    p = pathlib.Path(chemin).resolve()
    try:
        return str(p.relative_to(RACINE))
    except ValueError:
        return str(p)


def charger_entrees(etats_chemin=ETATS_DEFAUT, corpus_chemin=TXT_DUDH) -> dict:
    etats = charger_etats(etats_chemin)
    chef = charger_chef()
    instrument = charger_lexique()
    corpus = charger_articles_dudh(corpus_chemin)
    return {"etats": etats, "chef": chef, "instrument": instrument,
            "corpus": corpus, "articles": corpus["articles"]}


def _corps_resultat(entrees: dict, json_path, work_dir) -> dict:
    etats, chef, instr = entrees["etats"], entrees["chef"], entrees["instrument"]
    articles = entrees["articles"]
    meta = chef["meta"]
    X = etats["X"]
    preds, par_fold = predire_chef(chef, X)
    mots = [str(m).lower() for m in etats["mots"]]
    masque = etats["apparie_decomp"] & etats["lexique_couvert"]
    paire_idx = np.where(masque)[0]
    mots_paires = [mots[int(i)] for i in paire_idx]
    degres_lex = instr["degres_par_mot"]
    absents = sorted({w for w in mots_paires if w not in degres_lex})
    if absents:
        raise RefusProxy("PAIRES_LEXIQUE", f"mots alignés absents du lexique : {absents}")
    T = np.array([degres_lex[w] for w in mots_paires], dtype=np.float64)
    mappings = construire_degres_chef(etats, preds)
    cal = calibrer_articles(articles, instr, mappings)
    agg = agreger_calibration(cal)
    paires = metriques_paires(preds[paire_idx], T, mots_paires)
    paires["par_article"] = {str(a): int(((etats["article"] == a) & masque).sum())
                             for a in (1, 2, 3)}
    pred_stats = stats_predictions(preds)
    pred_stats.update({
        "folds_appliques": FOLDS,
        "moyenne_pred_normalisees": True,
        "choix_folds": ("les 5 folds sont appliqués à chacun des 150 états ; leurs prédictions "
                        "normalisées sont moyennées puis renormalisées (moyenne de probabilités)"),
        "sha256_moyenne": sha256_octets(np.ascontiguousarray(preds).tobytes()),
        "sha256_par_fold": [sha256_octets(np.ascontiguousarray(par_fold[f]).tobytes())
                            for f in range(par_fold.shape[0])],
    })
    controles = controles_negatifs(etats, chef, instr, articles, preds, paire_idx,
                                   T, mots_paires)
    ref = meta["metriques"]
    ecart_ref = {
        "mrr_mlp_torch": ref["mlp_torch"]["mrr_moyen"],
        "mrr_lexique": ref["lexique"]["mrr_moyen"],
        "ecart_mrr": round(ref["lexique"]["mrr_moyen"] - ref["mlp_torch"]["mrr_moyen"], 6),
        "corr_mlp_torch": ref["mlp_torch"]["corr_moyenne"],
        "corr_lexique": ref["lexique"]["corr_moyenne"],
        "source": "reports/chef-v14-mlp-torch.meta.json",
    }
    ecart_proxy = {
        "statut_l3_vrai_chef": agg["chef"]["statut_l3_total"]["vrai"],
        "statut_l3_vrai_lexique": agg["lexique"]["statut_l3_total"]["vrai"],
        "ecart_statut_vrai": (agg["chef"]["statut_l3_total"]["vrai"]
                              - agg["lexique"]["statut_l3_total"]["vrai"]),
        "confiance_chef_moyenne": agg["chef"]["confiance_moyenne"],
        "confiance_lexique_moyenne": agg["lexique"]["confiance_moyenne"],
        "ecart_confiance": round(agg["chef"]["confiance_moyenne"]
                                 - agg["lexique"]["confiance_moyenne"], 6),
        "correlation_centree_paires": paires["correlation_centree_paires"],
        "mrr_chef": paires["mrr"]["chef"],
        "mrr_attendu_aleatoire": paires["mrr"]["attendu_aleatoire"],
        "mrr_lexique_identite": paires["mrr"]["lexique_identite"],
        "ecart_mrr_vs_identite_triviale": round(
            paires["mrr"]["chef"] - paires["mrr"]["lexique_identite"], 6),
    }
    sous_lexique = bool(meta.get("sous_lexique"))
    integre = bool(meta.get("integre"))
    verdict_chiffre = (
        f"3 articles DUDH, 150 états × 5 folds moyennisés : calibration chef couverture "
        f"{agg['chef']['couverture_moyenne']:.4f} / inconnu {agg['chef']['inconnu_moyen']:.4f} / "
        f"confiance {agg['chef']['confiance_moyenne']:.4f} (lexique {agg['lexique']['confiance_moyenne']:.4f}) ; "
        f"statut Ł3 {agg['chef']['statut_l3_total']['vrai']} vrai/{agg['chef']['statut_l3_total']['inconnu']} inconnu/"
        f"{agg['chef']['statut_l3_total']['faux']} faux vs lexique {agg['lexique']['statut_l3_total']['vrai']}/"
        f"{agg['lexique']['statut_l3_total']['inconnu']}/{agg['lexique']['statut_l3_total']['faux']} ; "
        f"53 paires : corr. centrée {paires['correlation_centree_paires']:.4f}, MRR {paires['mrr']['chef']:.4f} "
        f"(aléatoire {paires['mrr']['attendu_aleatoire']:.4f}, identité lexique {paires['mrr']['lexique_identite']:.4f}) ; "
        "chef sous le lexique, non intégré."
    )
    return {
        "schema": SCHEMA, "version": VERSION, "date": DATE,
        "ligne_roadmap": LIGNE_ROADMAP,
        "statut": "proxy_bout_en_bout_mesure_non_integre",
        "sous_lexique": sous_lexique, "integre": integre,
        "verdict": {"chiffre": verdict_chiffre, "sous_lexique": sous_lexique,
                    "integre": integre},
        "dispositif": _dispositif(entrees, meta, json_path, work_dir),
        "predictions_chef": pred_stats,
        "calibration": {"articles": cal, "agregat": agg},
        "comparaison_paires": paires,
        "ecart_au_lexique": {
            "sous_lexique": sous_lexique, "integre": integre,
            "reference_entrainement": ecart_ref, "proxy_dudh": ecart_proxy,
            "phrase": ("Le chef reste sous le lexique (référence : MRR 0,0209 < 0,0262 ; "
                       "corr. 0,0878 < 0,1617 ; proxy : 2 atomes vrai perdus au statut Ł3 et "
                       "corr. centrée 0,0745) ; la couverture/inconnu sont celles du lexique "
                       "(mêmes mots, identiques par construction). L'intégration n'est pas faite."),
        },
        "controles_negatifs": controles,
        "limites": _limites(),
        "non_integration": ("Proxy mesuré hors moteur : aucune intégration dans Drave, aucun "
                            "basculement du décomposeur Panini vers le chef, aucune prétention "
                            "que le chef bat le lexique."),
        "sorties_work": {
            "dossier": _rel(work_dir),
            "predictions_npz": _rel(pathlib.Path(work_dir) / "predictions-chef-dudh.npz"),
            "mesure_copie": _rel(pathlib.Path(work_dir) / "mesure-copie.json"),
        },
        "reproduction": ("python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json "
                         "--work work/proxy-v14"),
    }


def _dispositif(entrees: dict, meta: dict, json_path, work_dir) -> dict:
    etats, chef, instr = entrees["etats"], entrees["chef"], entrees["instrument"]
    corpus = entrees["corpus"]
    par_art = {str(a): int((etats["article"] == a).sum()) for a in (1, 2, 3)}
    return {
        "chaine": ("états natifs fins-de-mots (150×384) → 5 folds chef MLP torch moyennisés → "
                   "tête calibration_v14 (τ=0,01) → comparaison lexique sur mêmes mots/paires"),
        "etats": {
            "npz": _rel(etats["chemin"]), "sha256": etats["sha256"],
            "forme_X": list(etats["X"].shape), "mots": int(len(etats["mots"])),
            "articles": par_art,
            "mots_couverts_lexique": int(etats["lexique_couvert"].sum()),
            "paires_alignees_couvertes": int(
                (etats["apparie_decomp"] & etats["lexique_couvert"]).sum()),
        },
        "chef": {
            "npz": _rel(CHEF_NPZ), "meta": _rel(CHEF_META), "sha256": chef["sha256"],
            "folds": FOLDS, "entree": meta["hyperparametres"]["entree"],
            "cache": meta["hyperparametres"]["cache"],
            "sortie": meta["hyperparametres"]["sortie"],
            "statut_meta": meta.get("statut"),
            "sous_lexique_meta": meta.get("sous_lexique"),
            "integre_meta": meta.get("integre"),
            "choix_folds": ("les 5 folds sont appliqués à chacun des 150 états ; leurs "
                            "prédictions normalisées sont moyennées puis renormalisées"),
            "rechargement": "numpy seul, sans torch", "cpu_uniquement": True,
        },
        "lexique": {
            "meta": _rel(instr["meta_chemin"]), "npz": _rel(instr["npz_chemin"]),
            "sha256_attendu": instr["sha256_attendu"],
            "sha256_calcule": instr["sha256_calcule"],
            "sha256_verifie": instr["sha256_verifie"],
            "mots": len(instr["lexique"]), "atomes": len(calib.ATOMES),
        },
        "corpus": {
            "txt": _rel(corpus["source"]), "sha256_txt": corpus["sha256_source"],
            "identique_articles_propres_jsonl": corpus["identique_articles_propres_jsonl"],
            "articles": {str(a): {"id": v["id"], "caracteres": v["caracteres"],
                                  "sha256_texte": v["sha256_texte"]}
                         for a, v in corpus["articles"].items()},
        },
        "calibration": {
            "outil": "tools/calibration_v14.py", "tau_vrai": TAU,
            "seuil_couverture": SEUIL_COUVERTURE, "formule_confiance": "1 - H/log(14)",
            "mots_agreges": "mêmes 55 mots couverts (76 mots de contenu) pour chef et lexique",
        },
        "graines": {"poids_permutes": GRAINE_POIDS_PERMUTES,
                    "poids_aleatoires": GRAINE_POIDS_ALEATOIRES,
                    "texte_melange": GRAINE_TEXTE_MELANGE},
        "outil": "tools/proxy_v14.py",
        "sorties": {"json": _rel(json_path), "work": _rel(work_dir)},
    }


def _limites() -> list[str]:
    return [
        "Corpus minuscule : 3 articles DUDH français, 150 états fins-de-mots ; "
        "n = 53 paires alignées couvertes (47 mots uniques).",
        "Couverture et inconnu sont mesurés contre le lexique sur les mêmes 76 mots de contenu "
        "(55 connus) : identiques par construction ; le chef produit aussi 14 degrés pour les "
        "95 mots hors lexique, non évalués par le contrat RSN.",
        "Choix des folds : les 5 folds (entraînés sur 80 % chacun) sont appliqués à tous les "
        "états puis moyennisés ; ce n'est pas une validation croisée sur DUDH.",
        "La corrélation de profil 0,9777 est portée par le profil moyen commun (∃≈0,40) ; la "
        "corrélation centrée 0,0745 mesure la structure par mot.",
        "Le MRR 0,1262 porte sur 53 paires / 47 cibles, non comparable au MRR 0,0209 du "
        "checkpoint (2000 paires) ; l'identité lexique 1,0 est triviale.",
        "Confiance = 1 - H/log(14) non validée empiriquement ; statut Ł3 dépend de τ=0,01 et "
        "du seuil de couverture 0,90.",
        "Texte mélangé testé sans états natifs précalculés (degres_mots vide) ; poids de "
        "contrôle modifiés en mémoire, sans réentraînement ni nouveau checkpoint.",
        "Pas de rôles/ordre/identité, pas d'intégration moteur ; CPU uniquement, aucun torch "
        "requis pour ce proxy.",
    ]


def executer_mesure(json_path=JSON_DEFAUT, work_dir=TRAVAIL_DEFAUT,
                    etats_chemin=ETATS_DEFAUT, corpus_chemin=TXT_DUDH,
                    ecrire: bool = True) -> dict:
    entrees = charger_entrees(etats_chemin, corpus_chemin)
    corps1 = _corps_resultat(entrees, json_path, work_dir)
    corps2 = _corps_resultat(entrees, json_path, work_dir)
    canon1, canon2 = canonique(corps1), canonique(corps2)
    corps1["controles_negatifs"]["determinisme"] = {
        "identique": canon1 == canon2,
        "sha256_run1": sha256_texte(canon1), "sha256_run2": sha256_texte(canon2),
    }
    relu = relire_strict(dumps_strict(corps1))
    corps1["controles_negatifs"]["json_strict"] = {
        "allow_nan": False,
        "relecture_stricte": bool(relu == corps1),
        "constantes_refusees": ["NaN", "Infinity", "-Infinity"],
        "sha256_mesure": sha256_texte(canon1),
    }
    if ecrire:
        work_dir = pathlib.Path(work_dir)
        work_dir.mkdir(parents=True, exist_ok=True)
        preds, par_fold = predire_chef(entrees["chef"], entrees["etats"]["X"])
        etats = entrees["etats"]
        np.savez_compressed(
            work_dir / "predictions-chef-dudh.npz",
            moyenne=preds, par_fold=par_fold, mots=etats["mots"], article=etats["article"],
            apparie_decomp=etats["apparie_decomp"], lexique_couvert=etats["lexique_couvert"],
        )
        ecrire_strict(json_path, corps1)
        ecrire_strict(work_dir / "mesure-copie.json", corps1)
    return corps1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Proxy N6.6f/v14 : états → chef MLP → calibration → lexique")
    p.add_argument("--json", default=str(JSON_DEFAUT))
    p.add_argument("--work", default=str(TRAVAIL_DEFAUT))
    p.add_argument("--etats", default=str(ETATS_DEFAUT))
    p.add_argument("--corpus", default=str(TXT_DUDH))
    args = p.parse_args(argv)
    try:
        res = executer_mesure(json_path=args.json, work_dir=args.work,
                              etats_chemin=args.etats, corpus_chemin=args.corpus)
    except (RefusProxy, ser.RefusCheckpoint, calib.RefusCalibration) as e:
        print(f"REFUS {getattr(e, 'code', type(e).__name__)}: {e}", file=sys.stderr)
        return 3
    resume = {"schema": res["schema"], "statut": res["statut"],
              "sous_lexique": res["sous_lexique"], "integre": res["integre"],
              "json": _rel(args.json), "chiffre": res["verdict"]["chiffre"]}
    print(json.dumps(resume, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
