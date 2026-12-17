#!/usr/bin/env python3
"""n2_plongement.py — première mesure bornée d'un plongement neuronal N2.

LE BUT. Donner une représentation vectorielle aux faits/requêtes RSN dans l'espace du modèle
natif q28 (`drave-n0`, 142 M, d_model=896), sans toucher au noyau symbolique, et mesurer si
cette similarité suffit à une tâche de **retrieval** :
  - `gold_requete_rsn_fait` : 25 requêtes RSN non nulles (rôle+filtres sérialisés `RSNQ|…`)
    → 34 faits RSN uniques du gold (`RSN1|role=forme>cible`) ;
  - `gold_question_fait` : 21 questions naturelles du gold → les mêmes 34 faits ;
  - `reel61_texte_rsn` : 61 phrases réelles (`test_reel_64.jsonl`) → leurs 61 compacts RSN1 ;
  - `naturel300_texte_rsn` : 300 phrases littéraires tenues (`corpus_naturel/test.jsonl`)
    → leurs 300 compacts RSN1.

CE QUI EST MESURÉ. Similarité cosinus entre plongements poolés (`dernier` jeton réel ou
`moyenne` des états réels) de la sortie `thought` de `NativeModel.forward` ; top-1, top-5, MRR.
Baseline obligatoire : TF-IDF mots (pur Python/numpy, IDF sur les documents). Contrôles :
hasard analytique (classement uniforme), étiquettes permutées (20 permutations), et contraste
avec le noyau symbolique. Aucun entraînement, inférence seule.

USAGE.
  python3 tools/n2_plongement.py eval --device cuda:1 --json reports/n2-plongement.json
  python3 tools/tests/test_n2_plongement.py
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import random
import re
import sys
import time
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
REEL = RACINE / "work/n1-neural/test_reel_64.jsonl"
NATUREL = RACINE / "work/n1-neural/corpus_naturel/test.jsonl"

CHECKPOINTS_DEFAUT = (
    ("q28_base", "work/nuit-26-11/q28.pt"),
    ("q28_gabarits_16k", "work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt"),
    ("q28_nat_mix_16k", "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt"),
)
METHODES = ("dernier", "moyenne")


# --------------------------------------------------------------------------- sérialisation RSN
def normaliser(texte: str) -> str:
    """Minuscules, sans accents, espaces normalisés (comparaison de formes, pas de surface)."""
    t = unicodedata.normalize("NFKD", str(texte))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(t.lower().split())


def serialiser_fait(role: str, forme: str, cible: str) -> str:
    """Un fait RSN au format compact d'une ligne appris par le N1 neural."""
    return f"RSN1|{role}={forme}>{cible}"


def serialiser_faits(predications: list[list[str]] | list[tuple[str, str, str]]) -> str:
    """Plusieurs faits RSN triés, au format compact `RSN1|...;...`."""
    faits = sorted((str(a), str(b), str(c)) for a, b, c in predications)
    return "RSN1|" + ";".join(f"{r}={f}>{c}" for r, f, c in faits)


def serialiser_requete(requete: dict) -> str:
    """Requête RSN (demande + filtres + profondeur éventuelle) en texte canonique déterministe."""
    parties = [str(requete.get("demande", ""))]
    filtres = requete.get("filtres", {}) or {}
    for role in sorted(filtres):
        parties.append(f"{role}={filtres[role]}")
    profondeur = int(requete.get("profondeur", 1) or 1)
    if profondeur > 1:
        parties.append(f"profondeur={profondeur}")
    return "RSNQ|" + "|".join(parties)


def _lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def charger_taches() -> list[dict]:
    """Construit les 4 tâches de retrieval, entièrement déterministes depuis les corpus du dépôt."""
    gold = json.loads(GOLD.read_text(encoding="utf-8"))
    faits = sorted({tuple(str(x) for x in p)
                    for st in gold["statements"] for p in st["predications"]})
    docs_faits = [{"id": f"f{i:02d}", "texte": serialiser_fait(*f)} for i, f in enumerate(faits)]

    def pertinents_faits(demande: str, reponse: str) -> list[int]:
        cible = normaliser(reponse)
        return [i for i, f in enumerate(faits)
                if f[0] == demande and normaliser(f[1]) == cible]

    req_gold = []
    for q in gold["queries"]:
        if q.get("attendu") is None:
            continue
        rel = pertinents_faits(q["requete"]["demande"], q["attendu"])
        assert rel, f"requête gold sans fait pertinent : {q['id']}"
        req_gold.append({"id": q["id"], "texte": serialiser_requete(q["requete"]),
                         "pertinents": rel})

    q_gold = []
    for q in gold["questions"]:
        if q.get("reponse") is None:
            continue
        rel = pertinents_faits(q["requete"]["demande"], q["reponse"])
        assert rel, f"question gold sans fait pertinent : {q['id']}"
        q_gold.append({"id": q["id"], "texte": q["texte"], "pertinents": rel})

    taches = [
        {"nom": "gold_requete_rsn_fait", "description":
         "requête RSN canonique (RSNQ|demande|filtres) → fait RSN unique (RSN1|role=forme>cible)",
         "docs": docs_faits, "requetes": req_gold},
        {"nom": "gold_question_fait", "description":
         "question naturelle du gold → fait RSN unique (RSN1|role=forme>cible)",
         "docs": docs_faits, "requetes": q_gold},
    ]
    for nom, chemin, desc in (
            ("reel61_texte_rsn", REEL,
             "phrase réelle (test_reel_64) → son compact RSN1 (61 candidats)"),
            ("naturel300_texte_rsn", NATUREL,
             "phrase littéraire tenue (corpus_naturel/test) → son compact RSN1 (300 candidats)")):
        rows = _lire_jsonl(chemin)
        docs = [{"id": r.get("id", f"d{i}"), "texte": r["compact"]} for i, r in enumerate(rows)]
        reqs = [{"id": r.get("id", f"q{i}"), "texte": r["texte"], "pertinents": [i]}
                for i, r in enumerate(rows)]
        taches.append({"nom": nom, "description": desc, "docs": docs, "requetes": reqs})
    return taches


# --------------------------------------------------------------------------- pooling / similarité
def pooler_masque(etats: np.ndarray, longueurs, methode: str) -> np.ndarray:
    """Pooling des états cachés réels d'un lot `(B, S, D)` avec longueurs `L_b <= S`.

    `dernier` = état du dernier octet réel ; `moyenne` = moyenne des états réels. Les positions
    de padding à droite ne sont jamais lues (la sortie d'un vecteur de padding ne contamine
    pas les positions réelles grâce au masque causal de l'attention locale).
    """
    etats = np.asarray(etats)
    if etats.ndim != 3:
        raise ValueError(f"etats doit être (B, S, D), reçu {etats.shape}")
    if methode not in METHODES:
        raise ValueError(f"méthode inconnue : {methode!r} (attendu {METHODES})")
    if len(longueurs) != etats.shape[0]:
        raise ValueError("longueurs et lot n'ont pas la même taille")
    sortie = []
    for b, l in enumerate(longueurs):
        l = int(l)
        if l < 1 or l > etats.shape[1]:
            raise ValueError(f"longueur invalide {l} pour S={etats.shape[1]}")
        mat = etats[b, :l]
        if methode == "dernier":
            sortie.append(mat[-1])
        else:
            sortie.append(mat.mean(axis=0))
    return np.stack(sortie, axis=0).astype(np.float32)


def normaliser_lignes(matrice: np.ndarray) -> np.ndarray:
    """Normalise chaque ligne en norme L2 ; une ligne nulle reste nulle."""
    mat = np.asarray(matrice, dtype=np.float32)
    normes = np.linalg.norm(mat, axis=1, keepdims=True)
    return np.where(normes > 0, mat / np.where(normes > 0, normes, 1.0), 0.0).astype(np.float32)


def cosinus(vect_q: np.ndarray, vect_d: np.ndarray) -> np.ndarray:
    """Matrice de similarité cosinus `(Q, D)` (les entrées sont normalisées L2)."""
    q = normaliser_lignes(vect_q)
    d = normaliser_lignes(vect_d)
    return (q @ d.T).astype(np.float32)


# --------------------------------------------------------------------------- baseline lexicale
def tokeniser(texte: str) -> list[str]:
    """Mots Unicode minuscules (accents conservés, ponctuation/séparateurs RSN retirés)."""
    return re.findall(r"[^\W_]+", str(texte).lower(), flags=re.UNICODE)


def tfidf_cosinus(docs: list[str], requetes: list[str]) -> np.ndarray:
    """TF-IDF mots (IDF sur les documents, tf brut, cosinus) — baseline lexicale reproductible."""
    jetons_docs = [tokeniser(d) for d in docs]
    n = len(jetons_docs)
    df: dict[str, int] = {}
    for jetons in jetons_docs:
        for t in set(jetons):
            df[t] = df.get(t, 0) + 1
    idf = {t: math.log((1.0 + n) / (1.0 + v)) + 1.0 for t, v in df.items()}

    def vecteur(jetons: list[str]) -> dict[str, float]:
        tf: dict[str, int] = {}
        for t in jetons:
            if t in idf:
                tf[t] = tf.get(t, 0) + 1
        vec = {t: c * idf[t] for t, c in tf.items()}
        norme = math.sqrt(sum(v * v for v in vec.values()))
        if norme > 0:
            vec = {t: v / norme for t, v in vec.items()}
        return vec

    vd = [vecteur(j) for j in jetons_docs]
    vq = [vecteur(tokeniser(r)) for r in requetes]
    scores = np.zeros((len(requetes), len(docs)), dtype=np.float32)
    for i, q in enumerate(vq):
        for j, d in enumerate(vd):
            if not q or not d:
                continue
            if len(q) <= len(d):
                scores[i, j] = sum(v * d.get(t, 0.0) for t, v in q.items())
            else:
                scores[i, j] = sum(v * q.get(t, 0.0) for t, v in d.items())
    return scores


# --------------------------------------------------------------------------- métriques et contrôles
def metriques(scores: np.ndarray, pertinents: list[list[int]], k: int = 5) -> dict:
    """Top-1, top-k, MRR sur une matrice de scores `(Q, D)` et des ensembles pertinents."""
    scores = np.asarray(scores, dtype=np.float64)
    if scores.ndim != 2 or scores.shape[0] != len(pertinents):
        raise ValueError("scores et pertinents incompatibles")
    n, m = scores.shape
    if n == 0:
        raise ValueError("aucune requête")
    top1 = topk = mrr = 0.0
    kk = min(int(k), m)
    for i, rel in enumerate(pertinents):
        rel_set = {int(j) for j in rel}
        if not rel_set or any(j < 0 or j >= m for j in rel_set):
            raise ValueError(f"ensemble pertinent invalide à la requête {i}: {rel}")
        ordre = sorted(range(m), key=lambda j: (-scores[i, j], j))
        rang = next(r for r, j in enumerate(ordre, start=1) if j in rel_set)
        mrr += 1.0 / rang
        top1 += 1.0 if rang == 1 else 0.0
        topk += 1.0 if rang <= kk else 0.0
    return {"n": n, "m": m, "top1": top1 / n, "top5": topk / n, "mrr": mrr / n}


def hasard_attendu(pertinents: list[list[int]], m: int, k: int = 5) -> dict:
    """Espérance analytique sous classement uniformément aléatoire (sans tirage)."""
    n = len(pertinents)
    kk = min(int(k), m)
    top1 = topk = mrr = 0.0
    for rel in pertinents:
        r = len({int(j) for j in rel})
        if r < 1 or r > m:
            raise ValueError(f"taille pertinente invalide : {r} pour m={m}")
        # P(le premier pertinent est au rang j) = C(m-r, j-1)/C(m, j-1) * r/(m-j+1)
        for j in range(1, m - r + 2):
            p = (math.comb(m - r, j - 1) / math.comb(m, j - 1)) * (r / (m - j + 1))
            if j == 1:
                top1 += p
            if j <= kk:
                topk += p
            mrr += p / j
    return {"n": n, "m": m, "top1": top1 / n, "top5": topk / n, "mrr": mrr / n}


def controle_permute(scores: np.ndarray, pertinents: list[list[int]], tirages: int = 20,
                     graine: int = 0, k: int = 5) -> dict:
    """Contrôle négatif : les ensembles pertinents sont transportés par une permutation
    aléatoire des documents (les paires requête↔cible sont donc fausses), même matrice de scores."""
    scores = np.asarray(scores)
    m = scores.shape[1]
    rng = random.Random(graine)
    valeurs = []
    for _ in range(tirages):
        perm = list(range(m))
        rng.shuffle(perm)
        pert_perm = [[perm[int(j)] for j in rel] for rel in pertinents]
        valeurs.append(metriques(scores, pert_perm, k=k))
    res = {"tirages": tirages, "graine": graine}
    for cle in ("top1", "top5", "mrr"):
        vals = [v[cle] for v in valeurs]
        res[cle] = sum(vals) / len(vals)
        res[cle + "_ecart_type"] = math.sqrt(
            sum((v - res[cle]) ** 2 for v in vals) / len(vals))
    return res


def evaluer_scores(scores: np.ndarray, pertinents: list[list[int]], tirages: int = 20,
                   graine: int = 0, k: int = 5) -> dict:
    """Métriques + hasard analytique + contrôle permuté pour une matrice de scores."""
    m = np.asarray(scores).shape[1]
    return {**metriques(scores, pertinents, k=k),
            "hasard": hasard_attendu(pertinents, m, k=k),
            "permute": controle_permute(scores, pertinents, tirages=tirages, graine=graine, k=k)}


# --------------------------------------------------------------------------- inférence q28
def extraire_etats_pooles(modele, textes: list[str], device: str = "cpu", lot: int = 16,
                          max_octets: int | None = None) -> dict[str, np.ndarray]:
    """Passe avant `NativeModel.forward` sans gradient et pooling de la sortie `thought`."""
    import torch

    max_pos = int(modele.cfg.max_pos)
    max_octets = min(int(max_octets or max_pos), max_pos)
    encodages = []
    for t in textes:
        octets = list(str(t).encode("utf-8"))[:max_octets]
        if not octets:
            octets = [32]
        encodages.append(octets)
    # lots triés par longueur (moins de padding), sortie remise dans l'ordre initial
    ordre = sorted(range(len(encodages)), key=lambda i: (len(encodages[i]), i))
    pool = {m: [None] * len(encodages) for m in METHODES}
    with torch.no_grad():
        for debut in range(0, len(ordre), lot):
            indices = ordre[debut:debut + lot]
            longueurs = [len(encodages[i]) for i in indices]
            s = max(longueurs)
            x = torch.zeros((len(indices), s), dtype=torch.long, device=device)
            for b, i in enumerate(indices):
                x[b, :len(encodages[i])] = torch.tensor(encodages[i], dtype=torch.long,
                                                        device=device)
            etats = modele(x)["thought"].detach().cpu().numpy()
            for methode in METHODES:
                v = pooler_masque(etats, longueurs, methode)
                for b, i in enumerate(indices):
                    pool[methode][i] = v[b]
    return {m: np.stack(pool[m], axis=0) for m in METHODES}


def charger_modele(chemin: pathlib.Path | str, device: str):
    """Charge un checkpoint natif via `generer_natif.charger` et renvoie (modèle, config)."""
    from tools.generer_natif import charger
    return charger(str(chemin), device)


def empreinte_fichier(chemin: pathlib.Path) -> str | None:
    if not chemin.exists():
        return None
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def evaluer_checkpoint(nom: str, chemin_rel: str, taches: list[dict], device: str,
                       lot: int = 16, tirages_perm: int = 20, graine: int = 0) -> dict:
    """Embrique tous les textes uniques des tâches une fois, puis évalue chaque tâche/méthode."""
    chemin = RACINE / chemin_rel
    modele, cfg = charger_modele(chemin, device)
    parametres = int(modele.nb_parametres())
    # tous les textes uniques des tâches (docs + requêtes) : un seul passage avant par texte
    textes = sorted({d["texte"] for t in taches for d in t["docs"]} |
                    {q["texte"] for t in taches for q in t["requetes"]})
    index = {t: i for i, t in enumerate(textes)}
    max_octets = max(len(t.encode("utf-8")) for t in textes)
    t0 = time.time()
    embeddings = extraire_etats_pooles(modele, textes, device=device, lot=lot)
    duree = time.time() - t0
    del modele
    try:
        import torch
        if str(device).startswith("cuda") and torch.cuda.is_available():
            torch.cuda.empty_cache()
    except Exception:
        pass
    res = {
        "checkpoint": nom,
        "chemin": chemin_rel,
        "parametres": parametres,
        "config": {"d_model": int(cfg.d_model), "n_blocks": int(cfg.n_blocks),
                   "n_heads": int(cfg.n_heads), "window": int(cfg.window),
                   "max_pos": int(cfg.max_pos), "thought_steps": int(cfg.thought_steps),
                   "rsn_dim": int(cfg.rsn_dim)},
        "sha256": empreinte_fichier(chemin),
        "taille_octets": chemin.stat().st_size if chemin.exists() else None,
        "dispositif": device,
        "n_textes_uniques": len(textes),
        "max_octets_entree": max_octets,
        "duree_inference_s": round(duree, 2),
        "resultats": [],
    }
    for tache in taches:
        iq = [index[q["texte"]] for q in tache["requetes"]]
        idoc = [index[d["texte"]] for d in tache["docs"]]
        pertinents = [q["pertinents"] for q in tache["requetes"]]
        for methode in METHODES:
            scores = cosinus(embeddings[methode][iq], embeddings[methode][idoc])
            ev = evaluer_scores(scores, pertinents, tirages=tirages_perm, graine=graine)
            res["resultats"].append({"tache": tache["nom"], "methode": methode, **ev})
    return res


def evaluer_baseline(taches: list[dict], tirages_perm: int = 20, graine: int = 0) -> dict:
    """Baseline TF-IDF mots par tâche (mêmes métriques et contrôles que les plongements)."""
    out = {}
    for tache in taches:
        scores = tfidf_cosinus([d["texte"] for d in tache["docs"]],
                               [q["texte"] for q in tache["requetes"]])
        pertinents = [q["pertinents"] for q in tache["requetes"]]
        out[tache["nom"]] = {"methode": "tfidf_mots",
                             **evaluer_scores(scores, pertinents,
                                              tirages=tirages_perm, graine=graine)}
    return out


def evaluer_symbolique() -> dict:
    """Contraste noyau symbolique : exactitude du modèle natif à trois niveaux (gold + holdout)."""
    from tools.modele_natif_3niveaux import ModeleNatif3Niveaux
    gold = json.loads(GOLD.read_text(encoding="utf-8"))
    m = ModeleNatif3Niveaux()
    for st in gold["statements"]:
        m.ingerer(st["texte"], st["id"])
    exacts_gold = 0
    for q in gold["queries"]:
        r = m.repondre(q["requete"])
        exacts_gold += int(r.get("reponse") == q.get("attendu"))
    hold = json.loads((RACINE / "tools/tests/trois_niveaux/holdout.json").read_text(
        encoding="utf-8"))
    mh = ModeleNatif3Niveaux()
    for i, p in enumerate(hold["phrases"]):
        mh.ingerer(p, f"h{i}")
    exacts_hold = 0
    for q in hold["questions"]:
        r = mh.repondre(mh.n1.requete_texte(q["texte"]))
        exacts_hold += int(r.get("reponse") == q.get("attendu"))
    chaine = hold.get("chaines")
    exacts_chaine = total_chaine = 0
    if chaine:
        mc = ModeleNatif3Niveaux()
        for i, p in enumerate(chaine["phrases"]):
            mc.ingerer(p, f"c{i}")
        total_chaine = len(chaine["requetes"])
        for q in chaine["requetes"]:
            r = mc.repondre(q["requete"])
            exacts_chaine += int(r.get("reponse") == q.get("attendu"))
    return {
        "gold_requetes": {"exact": exacts_gold, "n": len(gold["queries"]),
                          "taux": round(exacts_gold / max(1, len(gold["queries"])), 4)},
        "holdout_questions": {"exact": exacts_hold, "n": len(hold["questions"]),
                              "taux": round(exacts_hold / max(1, len(hold["questions"])), 4)},
        "holdout_chaines": {"exact": exacts_chaine, "n": total_chaine,
                            "taux": round(exacts_chaine / max(1, total_chaine), 4)
                            if total_chaine else None},
    }


def arrondir_resultat(res: dict, decimales: int = 4) -> dict:
    """Arrondit les flottants d'un résultat pour un JSON lisible (sans changer les clés)."""
    out = {}
    for k, v in res.items():
        if isinstance(v, float):
            out[k] = round(v, decimales)
        elif isinstance(v, dict):
            out[k] = arrondir_resultat(v, decimales)
        else:
            out[k] = v
    return out


def executer_eval(device: str, lot: int = 16, tirages_perm: int = 20,
                  checkpoints=None, taches_noms: list[str] | None = None,
                  graine: int = 0) -> dict:
    """Évalue baseline + symbolique + checkpoints sur les tâches choisies."""
    checkpoints = checkpoints or list(CHECKPOINTS_DEFAUT)
    toutes = charger_taches()
    if taches_noms:
        taches = [t for t in toutes if t["nom"] in set(taches_noms)]
        if len(taches) != len(set(taches_noms)):
            manquantes = set(taches_noms) - {t["nom"] for t in toutes}
            raise ValueError(f"tâche(s) inconnue(s) : {sorted(manquantes)}")
    else:
        taches = toutes
    meta_taches = {}
    for t in taches:
        meta_taches[t["nom"]] = {
            "description": t["description"],
            "n_requetes": len(t["requetes"]),
            "n_docs": len(t["docs"]),
            "n_multi_cibles": sum(1 for q in t["requetes"] if len(q["pertinents"]) > 1),
            "cles_pertinentes": sorted({len(q["pertinents"]) for q in t["requetes"]}),
        }
    baseline = evaluer_baseline(taches, tirages_perm=tirages_perm, graine=graine)
    baseline = {k: arrondir_resultat(v) for k, v in baseline.items()}
    symbolique = evaluer_symbolique()
    resultats = {}
    for nom, chemin in checkpoints:
        r = evaluer_checkpoint(nom, chemin, taches, device=device, lot=lot,
                               tirages_perm=tirages_perm, graine=graine)
        r["resultats"] = [arrondir_resultat(x) for x in r["resultats"]]
        resultats[nom] = r
    return {
        "schema": "drave.n2-plongement",
        "version": 1,
        "date": "2026-12-17",
        "ligne": "N — N2 plongement neuronal (première mesure bornée)",
        "dispositif": {
            "modele": "drave-n0 q28 (NativeModel, octets, 142 M, d_model=896, 6 blocs, "
                      "fenêtre locale 256, 2 pas de pensée contractante)",
            "sortie_pooled": "forward()['thought'] (B, S, 896) ; comparaison dernier jeton réel "
                             "vs moyenne des états réels ; similarité cosinus",
            "serialisation": "fait = RSN1|role=forme>cible ; requête = "
                             "RSNQ|demande|role=valeur|profondeur=N ; phrase/compact = corpus brut",
            "baseline": "TF-IDF mots (IDF documents, tf brut, cosinus), réimplémenté sans sklearn",
            "controles": f"hasard analytique (classement uniforme), {tirages_perm} permutations "
                         f"des étiquettes de documents (graine {graine}), noyau symbolique",
            "entrainement": "aucun (inférence seule, sans gradient)",
            "graine": graine,
        },
        "taches": meta_taches,
        "symbolique": symbolique,
        "baseline_tfidf": baseline,
        "checkpoints": resultats,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    e = sp.add_parser("eval", help="mesure le retrieval N2 sur les tâches")
    e.add_argument("--device", default="cuda:1", help="cuda:0, cuda:1 ou cpu")
    e.add_argument("--lot", type=int, default=16)
    e.add_argument("--tirages-perm", type=int, default=20)
    e.add_argument("--graine", type=int, default=0)
    e.add_argument("--checkpoint", action="append", default=None,
                   help="nom=chemin (répétable ; défaut : les 3 checkpoints q28)")
    e.add_argument("--tache", action="append", default=None,
                   help="nom de tâche (répétable ; défaut : les 4)")
    e.add_argument("--json", default="reports/n2-plongement.json")
    a = ap.parse_args()
    if a.cmd == "eval":
        ckpts = None
        if a.checkpoint:
            ckpts = [tuple(x.split("=", 1)) for x in a.checkpoint]
        t0 = time.time()
        res = executer_eval(a.device, lot=a.lot, tirages_perm=a.tirages_perm,
                            checkpoints=ckpts, taches_noms=a.tache, graine=a.graine)
        res["duree_totale_s"] = round(time.time() - t0, 1)
        chemin = pathlib.Path(a.json)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n",
                          encoding="utf-8")
        print(f"écrit {chemin} en {res['duree_totale_s']} s")
        for tache, b in res["baseline_tfidf"].items():
            print(f"  TF-IDF  {tache:24s} n={b['n']:3d} top1={b['top1']:.3f} "
                  f"top5={b['top5']:.3f} MRR={b['mrr']:.3f}")
        for nom, c in res["checkpoints"].items():
            for r in c["resultats"]:
                print(f"  {nom:16s} {r['tache']:24s} {r['methode']:7s} "
                      f"top1={r['top1']:.3f} top5={r['top5']:.3f} MRR={r['mrr']:.3f}")


if __name__ == "__main__":
    main()
