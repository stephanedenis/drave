#!/usr/bin/env python3
"""ecart_natif_nipada.py — l'écart entre le modèle natif Drave et Panini-Nipada, mesuré.

POURQUOI. Les deux projets emploient le même mot (« sens », « RSN », « atomes ») pour des
objets différents. Ce banc mesure ce qui est commensurable et nomme ce qui ne l'est pas.

TROIS MESURES.
  M1  profil d'invariance. Quelles transformations de surface laissent la représentation
      inchangée ? On compare les DEUX lectures déclarées du sens : la signature V14
      (projecteur v360, EN/FR) et `z` (la moyenne des états cachés, la lecture du protocole
      sémantique). La dernière position est la lecture « séquence », pas une lecture du sens :
      elle sert de contraste.
  M2  restitution. La DTP est-elle un codec de positions ou un modèle de séquence ? On
      reconstruit le texte et sa version mélangée : un codec position-wise rend le MÊME WER.
  M3  coût et couverture. Ce que chaque bord paie pour rendre son « sens ».

CONTRÔLES NÉGATIFS.
  - non-sens : un texte dont les caractères sont mélangés (mêmes octets, aucun mot) doit
    être le plus loin, des deux côtés ;
  - dénominateur apparié en longueur : la distance à un autre article, tronqué au même
    nombre d'octets, pour que la longueur ne fabrique pas le ratio ;
  - M2 : si le WER du texte mélangé diffère du WER du texte original, la thèse « position-wise »
    est fausse et le banc le dit (champ `identique`).

SORTIE. `reports/ecart-natif-nipada.json`, et un tableau markdown sur la sortie standard.

USAGE.
  python3 tools/ecart_natif_nipada.py
  python3 tools/ecart_natif_nipada.py --langues eng,fra --articles 8 --graines 4 --fenetre 192
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import random
import sys
import unicodedata
from functools import lru_cache

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
PANINI = (RACINE.parent / "Panini-Research").resolve()
if not (PANINI / "src").exists():  # le clone peut s'appeler Panini/research
    PANINI = (RACINE.parent / "Panini" / "research").resolve()

ATOMES = ["ÊTRE", "DIFFÉRENCE", "RAPPORT", "ORIENTATION", "SUJET", "TEMPS", "MODALITÉ",
          "NOMBRE", "ESPACE", "OPÉRATION", "FONCTION", "STRUCTURE", "SYMÉTRIE", "ÉQUATION"]

PONCTUATION = ".,;:!?«»\"'()[]–—…"


# ─────────────────────────────────────────────────────────────── corpus
def lire_articles(chemins, langues, n_articles):
    """Rend {langue: {article: texte}} depuis les JSONL de la DUDH (Drave)."""
    textes = {l: {} for l in langues}
    for chemin in chemins:
        if not chemin.exists():
            continue
        with open(chemin, encoding="utf-8") as f:
            for ligne in f:
                d = json.loads(ligne)
                l = d.get("iso3")
                a = d.get("art")
                if l in textes and isinstance(a, int) and 1 <= a <= n_articles:
                    textes[l][a] = d.get("texte", "")
    return {l: dict(sorted(t.items())) for l, t in textes.items() if t}


# ─────────────────────────────────────────────────────── transformations
def melange_mots(texte, graine):
    mots = texte.split()
    random.Random(graine).shuffle(mots)
    return " ".join(mots)


def melange_caracteres(texte, graine):
    """Mêmes caractères, aucun mot : le contrôle « non-sens »."""
    car = list(texte)
    random.Random(graine).shuffle(car)
    return "".join(car)


def sans_ponctuation(texte):
    return "".join(c for c in texte if c not in PONCTUATION)


def sans_diacritiques(texte):
    return "".join(c for c in unicodedata.normalize("NFD", texte)
                   if unicodedata.category(c) != "Mn")


def texte_de_meme_longueur(autres, n_octets):
    """Un texte d'un AUTRE contenu, de MÊME longueur : concatène les autres articles.

    Le contrôle de longueur est indispensable : sans lui, la distance au texte différent
    mesurerait la différence de taille. On concatène donc les autres articles jusqu'à
    dépasser `n_octets`, on coupe au dernier espace, et on complète par des espaces.
    """
    brut = b""
    for t in autres:
        brut += t.encode("utf-8") + b" "
        if len(brut) >= n_octets:
            break
    brut = brut[:n_octets]
    i = brut.rfind(b" ")
    if i > n_octets // 2:
        brut = brut[:i]
    return brut.decode("utf-8", "ignore") + " " * max(0, n_octets - len(brut))


def fenetre(texte, n_octets):
    """Le texte borné à `n_octets`, coupé au dernier espace (la fenêtre d'analyse)."""
    brut = texte.encode("utf-8")
    if len(brut) <= n_octets:
        return texte
    brut = brut[:n_octets]
    i = brut.rfind(b" ")
    return (brut[:i] if i > n_octets // 2 else brut).decode("utf-8", "ignore")


# ─────────────────────────────────────────────────── instruments
class Lecteur:
    """Une lecture du « sens » : un vecteur par texte et une distance entre vecteurs."""

    def __init__(self, nom, vecteur, distance):
        self.nom, self.vecteur, self.distance = nom, vecteur, distance


class PaniniV14:
    """La lecture « sens » de Panini : la signature V14 du projecteur v360 (EN/FR)."""

    def __init__(self):
        sys.path.insert(0, str(PANINI / "src"))
        from nipada.core.v14_projector_v360 import V14ProjectorV360
        self.p = V14ProjectorV360()

    def signature(self, texte, langue):
        s = self.p.project(texte, langue)
        return np.array([s.get(a, 0.0) for a in ATOMES], dtype=np.float64)

    @staticmethod
    def distance(a, b):
        """Variation totale (L1/2) entre deux signatures de masse 1."""
        return float(np.abs(a - b).sum() / 2.0)


class Natif:
    """La lecture « sens » de Drave : `z`, la moyenne des états cachés, et trois lectures."""

    def __init__(self, drvm):
        sys.path.insert(0, str(RACINE))
        from tools.drvm_infere import charger, _bloc, _linear
        self._bloc, self._linear = _bloc, _linear
        self.t, self.cfg, self.impls = charger(str(drvm))

    def etats(self, ids):
        """Passe avant jusqu'à la cellule de pensée — miroir de `drvm_infere.logits`."""
        t, cfg = self.t, self.cfg
        x = t["embed.weight"][ids] + t["pos.weight"][0:len(ids)]
        for i in range(cfg["n_blocks"]):
            x = self._bloc(x, t, cfg, i, self.impls[i] if self.impls else "defaut")
            if i == cfg["n_blocks"] // 2 - 1:
                x = x + self._linear(x, t["bridge.weight"], t["bridge.bias"])
        h0 = x.copy()
        for _ in range(cfg["thought_steps"]):
            x = np.tanh(self._linear(x, t["thought.weight"], t["thought.bias"])
                        + self._linear(h0, t["thought_in.weight"], t["thought_in.bias"]))
        return x.astype(np.float64)

    @lru_cache(maxsize=256)
    def lectures(self, texte):
        """Une passe avant, deux lectures : `z` (moyenne) et la dernière position."""
        x = self.etats(list(texte.encode("utf-8")))
        return {"z_moyenne": x.mean(0), "derniere": x[-1]}

    @staticmethod
    def distance(a, b):
        na, nb = np.linalg.norm(a), np.linalg.norm(b)
        return float(1.0 - float(a @ b) / (na * nb)) if na > 0 and nb > 0 else float("nan")


class PaniniDTP:
    """La voie produit de Nipada : décomposition → programme DTP → exécution."""

    def __init__(self, graphe):
        sys.path.insert(0, str(PANINI / "src"))
        from nipada.compute.multilevel_decomposer import MultiLevelDecomposer
        self.d = MultiLevelDecomposer(str(graphe))

    def restitue(self, texte):
        r = self.d.reconstruct_dtp(texte)
        dec = self.d.decompose(texte)
        couverts = sum(1 for tok in dec.tokens if tok.lower() in self.d.lexicon_en)
        return {"wer": float(r["wer"]), "tokens": int(r["tokens"]), "couverts": int(couverts),
                "reconstruit": r["reconstructed"]}


# ─────────────────────────────────────────────────────────────── mesures
def m1_profil(textes, lecteurs, graines, taille_fenetre=192):
    """Profil d'invariance : distance(transformé, original) / distance(autre article)."""
    lignes = []
    for art, brut in textes.items():
        print(f"[m1] article {art}", file=sys.stderr, flush=True)
        texte = fenetre(brut, taille_fenetre)
        n = len(texte.encode("utf-8"))
        base = {lec.nom: lec.vecteur(texte) for lec in lecteurs}
        autres = [fenetre(t, taille_fenetre) for a, t in textes.items() if a != art]
        den = {}
        for lec in lecteurs:
            variantes = [texte_de_meme_longueur(autres[i:] + autres[:i], n) for i in range(min(2, len(autres)))]
            den[lec.nom] = float(np.mean([lec.distance(base[lec.nom], lec.vecteur(v)) for v in variantes]))
        transformes = {
            "ordre": [melange_mots(texte, g) for g in range(graines)],
            "ponctuation": [sans_ponctuation(texte)],
            "casse": [texte.lower()],
            "non_sens": [melange_caracteres(texte, 0)],
        }
        # les diacritiques ne changent rien à l'anglais : la transformation est déclarée par langue
        if any(unicodedata.combining(c) for c in unicodedata.normalize("NFD", texte)):
            transformes["diacritiques"] = [sans_diacritiques(texte)]
        distances = {}
        for nom_t, variantes in transformes.items():
            distances[nom_t] = {lec.nom: float(np.mean([lec.distance(base[lec.nom], lec.vecteur(v))
                                                        for v in variantes])) for lec in lecteurs}
        ratios = {lec.nom: {t: (float(v[lec.nom] / den[lec.nom])
                               if den[lec.nom] and not math.isnan(den[lec.nom]) else float("nan"))
                            for t, v in distances.items()} for lec in lecteurs}
        lignes.append({"article": art, "octets": n, "denominateur": den,
                       "distances": distances, "ratios": ratios})

    agregat = {}
    transformations = sorted({t for l in lignes for t in l["distances"]})
    for lec in lecteurs:
        agregat[lec.nom] = {}
        for t in transformations:
            vals = [l["ratios"][lec.nom][t] for l in lignes
                    if l["ratios"][lec.nom].get(t) is not None
                    and not math.isnan(l["ratios"][lec.nom][t])]
            agregat[lec.nom][t] = {"moyenne": float(np.mean(vals)) if vals else float("nan"),
                                   "ecart_type": float(np.std(vals)) if vals else float("nan"),
                                   "n": len(vals)}
    return {"textes": lignes, "agregat": agregat,
            "n_denominateur_nul": sum(1 for l in lignes
                                      if any(not d or math.isnan(d) for d in l["denominateur"].values()))}


def m2_restitution(dtp, articles, graine):
    out = []
    for art, texte in articles.get("eng", {}).items():
        orig = dtp.restitue(texte)
        mel = dtp.restitue(melange_mots(texte, graine))
        fous = dtp.restitue(melange_caracteres(texte, graine))
        out.append({"article": art, "tokens": orig["tokens"], "wer": orig["wer"],
                    "wer_melange": mel["wer"], "identique": orig["wer"] == mel["wer"],
                    "couverts": orig["couverts"], "couverture": orig["couverts"] / max(orig["tokens"], 1),
                    "reconstruit": orig["reconstruit"][:120],
                    "reconstruit_melange": mel["reconstruit"][:120],
                    "wer_non_sens": fous["wer"]})
    return out


def m3_cout(chemin_drvm, chemin_graphe, lexicon_en):
    d = json.load(open(RACINE / "work/n2ac/mix1024-60k.pt.json", encoding="utf-8"))
    return {
        "natif": {"parametres": d["parametres"], "drvm_octets": chemin_drvm.stat().st_size,
                  "corpus_octets": d["octets"], "pas": d["pas"], "duree_s": round(d["duree_s"], 1),
                  "ppl_val": round(d["ppl_val"], 4), "vocab": 256, "fenetre": d["window"]},
        "nipada": {"atomes": len(ATOMES), "lexique_en": lexicon_en,
                   "graphe_octets": chemin_graphe.stat().st_size, "parametres_entraines": 0},
        "rapports": {"parametres_par_mot_de_lexique": round(d["parametres"] / lexicon_en, 1),
                     "octets_modele_par_octet_corpus": round(chemin_drvm.stat().st_size / d["octets"], 6)},
    }


# ─────────────────────────────────────────────────────────────── sortie
def tableau_md(res):
    L = ["## Profil d'invariance (ratio = distance au transformé / distance à un autre texte)", ""]
    L.append("| lecture | langue | ordre | ponctuation | casse | diacritiques | non-sens |")
    L.append("|---|---|---:|---:|---:|---:|---:|")
    for langue in ("eng", "fra"):
        if langue not in res["m1_invariance"]:
            continue
        for nom, ag in res["m1_invariance"][langue]["agregat"].items():
            cells = []
            for t in ("ordre", "ponctuation", "casse", "diacritiques", "non_sens"):
                v = ag.get(t, {}).get("moyenne")
                cells.append("—" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.3f}")
            L.append(f"| `{nom}` | {langue} | " + " | ".join(cells) + " |")
    L += ["", "## Restitution DTP", "",
          "| article | tokens | WER | WER mélangé | identique | couverture |", "|---:|---:|---:|---:|:---:|---:|"]
    for r in res["m2_restitution"]:
        L.append(f"| {r['article']} | {r['tokens']} | {r['wer']:.4f} | {r['wer_melange']:.4f} | "
                 f"{'oui' if r['identique'] else 'NON'} | {r['couverture']:.3f} |")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langues", default="eng,fra")
    ap.add_argument("--articles", type=int, default=8)
    ap.add_argument("--graines", type=int, default=4)
    ap.add_argument("--fenetre", type=int, default=192)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--json", default=str(RACINE / "reports/ecart-natif-nipada.json"))
    a = ap.parse_args()

    langues = [l.strip() for l in a.langues.split(",") if l.strip()]
    articles = lire_articles([RACINE / "data/udhr/articles.jsonl"], langues, a.articles)
    if not articles:
        sys.exit("corpus introuvable : data/udhr/articles.jsonl")

    signature = PaniniV14()
    natif = Natif(pathlib.Path(a.drvm))
    graphe = PANINI / "nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json"
    dtp = PaniniDTP(graphe)

    profils = {}
    for langue in langues:
        lecteurs = [
            Lecteur("v14", lambda t, _l=langue: signature.signature(t, _l), PaniniV14.distance),
            Lecteur("z_moyenne", lambda t: natif.lectures(t)["z_moyenne"], Natif.distance),
            Lecteur("derniere", lambda t: natif.lectures(t)["derniere"], Natif.distance),
        ]
        profils[langue] = m1_profil(articles[langue], lecteurs, a.graines, a.fenetre)
        partiel = RACINE / "work/ecart-natif-nipada.partiel.json"
        partiel.parent.mkdir(parents=True, exist_ok=True)
        partiel.write_text(json.dumps({"m1_invariance": profils}, ensure_ascii=False), encoding="utf-8")

    res = {
        "schema": "drave.ecart-natif-nipada", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "corpus": {"source": "data/udhr/articles.jsonl", "langues": langues,
                   "articles": {l: sorted(t) for l, t in articles.items()},
                   "fenetre_octets": a.fenetre},
        "m1_invariance": profils,
        "m2_restitution": m2_restitution(dtp, articles, 0),
        "m3_cout": m3_cout(pathlib.Path(a.drvm), graphe, len(dtp.d.lexicon_en)),
    }
    res["controles"] = {
        "m2_tous_identiques": all(r["identique"] for r in res["m2_restitution"]),
        "m2_wer_moyen": float(np.mean([r["wer"] for r in res["m2_restitution"]])) if res["m2_restitution"] else None,
        "m2_wer_non_sens_moyen": float(np.mean([r["wer_non_sens"] for r in res["m2_restitution"]])) if res["m2_restitution"] else None,
    }
    pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.json).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(tableau_md(res))
    print(f"\nJSON : {a.json}")


if __name__ == "__main__":
    main()
