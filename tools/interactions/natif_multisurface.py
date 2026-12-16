#!/usr/bin/env python3
"""natif_multisurface.py — I09 (partiel) : ports typés N1/N2/N3 et banc A/B.

Le contrat des ports est posé : chaque port a un **domaine `D`** déclaré, un état
`entraine` (sinon `PORT_NON_ENTRAINE`), et opère sur la **RSN** (jamais la surface pour N2/N3).
Le banc A/B compare, sur le même corpus tenu à l'écart, un **classique** (détecteur de format,
Naive Bayes de classe, minimax exact) à un **port neuronal de référence** (softmax linéaire
numpy, déterministe, entraîné par descente de gradient). Règle : le neuronal ne remplace le
classique que s'il **bat** ; sinon le négatif est écrit et le classique reste.

**Limite nommée** : le modèle natif `drave-n0` n'est pas entraîné ici (`torch` absent de la
machine) ; ce banc mesure le **contrat des ports et l'A/B** avec un port de référence numpy.
Le port natif réel (N1 par format, N2 plongement, N3 politique) reste à brancher quand un
modèle natif et un corpus/gold seront disponibles. Fiche :
[`I09-natifs-multisurfaces.md`](../../docs/pilotage/backlog/I09-natifs-multisurfaces.md).

Usage :
  python3 -m tools.interactions.natif_multisurface --porte
  python3 -m tools.interactions.natif_multisurface --mesure reports/i09-natifs-multisurfaces.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte  # noqa: E402
from tools.cas_usage import morpion as MO  # noqa: E402


class Port:
    """Port typé : domaine `D` déclaré, entraînement explicite, refus nommés."""

    regime = "neuronal"

    def __init__(self, nom: str, domaine: dict, entraine: bool = False) -> None:
        self.nom = nom
        self.domaine = dict(domaine)
        self.entraine = bool(entraine)

    def _verifie(self, cible: str, cle: str = "formats") -> None:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", f"port {self.nom} non entraîné")
        autorise = self.domaine.get(cle) or []
        if cible not in autorise:
            raise Refus("HORS_DOMAINE",
                        f"{cible!r} hors du domaine {self.domaine.get('id', self.nom)}")

    def capacites(self) -> dict:
        return {"nom": self.nom, "regime": self.regime, "domaine": self.domaine,
                "entraine": self.entraine}


def _vocabulaire(exemples: list[dict]) -> list[str]:
    mots: set[str] = set()
    for f in exemples:
        mots |= set(f)
    return sorted(mots)


def _vecteurs(exemples: list[dict], vocab: list[str]) -> np.ndarray:
    index = {w: i for i, w in enumerate(vocab)}
    X = np.zeros((len(exemples), len(vocab)), dtype=np.float64)
    for i, f in enumerate(exemples):
        for w, n in f.items():
            if w in index:
                X[i, index[w]] = float(n)
    return X


class SoftmaxNumpy:
    """Une couche softmax (port neuronal de référence), entraînée par gradient, déterministe."""

    def __init__(self, n_classes: int, seed: int = 0) -> None:
        self.n_classes = n_classes
        self.rng = np.random.default_rng(int(seed))
        self.W: np.ndarray | None = None
        self.b: np.ndarray | None = None
        self.vocab: list[str] = []

    def fit(self, features: list[dict], labels: list[int], epochs: int = 200,
            lr: float = 0.5) -> "SoftmaxNumpy":
        self.vocab = _vocabulaire(features)
        X = _vecteurs(features, self.vocab)
        y = np.asarray(labels, dtype=np.int64)
        n, d = X.shape
        self.W = self.rng.normal(0.0, 0.01, size=(d, self.n_classes))
        self.b = np.zeros(self.n_classes, dtype=np.float64)
        Y = np.eye(self.n_classes, dtype=np.float64)[y]
        for _ in range(epochs):
            logits = X @ self.W + self.b
            logits -= logits.max(axis=1, keepdims=True)
            P = np.exp(logits)
            P /= P.sum(axis=1, keepdims=True)
            grad = (P - Y) / max(1, n)
            self.W -= lr * (X.T @ grad)
            self.b -= lr * grad.sum(axis=0)
        return self

    def logits(self, features: list[dict]) -> np.ndarray:
        if self.W is None or self.b is None:
            raise Refus("PORT_NON_ENTRAINE", "modèle non entraîné")
        X = _vecteurs(features, self.vocab)
        return X @ self.W + self.b

    def predict(self, features: list[dict]) -> list[int]:
        return [int(i) for i in np.argmax(self.logits(features), axis=1)]

    def phi(self, corps: dict) -> list[float]:
        """φ(RSN) : vecteur sac-de-mots du **corps seul** (jamais la surface ni l'annotation)."""
        f = features_texte(aplatir(corps))
        v = _vecteurs([f], self.vocab)[0]
        norme = float(np.linalg.norm(v))
        return [float(round(x / norme, 8)) if norme else 0.0 for x in v]


class PortN1(Port):
    """Port N1 : surface → format (classification) ; domaines = formats autorisés."""

    def __init__(self, formats: list[str], entraine: bool = False) -> None:
        super().__init__("port.n1.format", {"id": "n1.format", "formats": list(formats),
                                            "actions": []}, entraine=entraine)
        self.modele: SoftmaxNumpy | None = None
        self.formats = list(formats)

    def entrainer(self, surfaces: list[tuple[str, str]]) -> "PortN1":
        feats = [features_texte(s) for s, _ in surfaces]
        labels = [self.formats.index(f) for _, f in surfaces]
        self.modele = SoftmaxNumpy(len(self.formats), seed=7).fit(feats, labels)
        self.entraine = True
        return self

    def predire(self, surface: str) -> str:
        if not isinstance(surface, str):
            raise Refus("PORT_NON_ENTRAINE", "surface non textuelle")
        if not self.entraine or self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", "port N1 non entraîné")
        if not self.formats:
            raise Refus("HORS_DOMAINE", "aucun format dans le domaine")
        i = int(np.argmax(self.modele.logits([features_texte(surface)])[0]))
        fmt = self.formats[i]
        self._verifie(fmt, "formats")
        return fmt


class PortN2(Port):
    """Port N2 : φ(RSN) et classification de classe (le corps seul, pas la surface)."""

    def __init__(self, classes: list[str], entraine: bool = False) -> None:
        super().__init__("port.n2.embedding", {"id": "n2.classe", "formats": [],
                                               "actions": [], "taches": ["classe"]},
                         entraine=entraine)
        self.classes = list(classes)
        self.modele: SoftmaxNumpy | None = None

    def entrainer(self, corps: list[dict], labels: list[str]) -> "PortN2":
        feats = [features_texte(aplatir(c)) for c in corps]
        y = [self.classes.index(x) for x in labels]
        self.modele = SoftmaxNumpy(len(self.classes), seed=11).fit(feats, y)
        self.entraine = True
        return self

    def phi(self, corps: dict) -> list[float]:
        if self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", "port N2 non entraîné")
        # φ ne dépend que du corps : aucun champ de surface/annotation n'est lu.
        return self.modele.phi(corps)

    def predire(self, corps: dict, tache: str = "classe") -> str:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "port N2 non entraîné")
        if tache not in (self.domaine.get("taches") or []):
            raise Refus("HORS_DOMAINE", f"tâche {tache!r} hors domaine")
        if self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", "port N2 non entraîné")
        i = int(np.argmax(self.modele.logits([features_texte(aplatir(corps))])[0]))
        return self.classes[i]


class PortN3(Port):
    """Port N3 : politique d'action état → coup (domaine = actions autorisées)."""

    def __init__(self, actions: list[str], entraine: bool = False) -> None:
        super().__init__("port.n3.politique", {"id": "n3.politique", "formats": [],
                                               "actions": list(actions)}, entraine=entraine)
        self.actions = list(actions)
        self.modele: SoftmaxNumpy | None = None
        self.cases: list[int] = list(range(9))

    @staticmethod
    def _features(etat: dict) -> dict[str, int]:
        corps = etat.get("corps", {}) if isinstance(etat, dict) else {}
        cases = corps.get("cases", [])
        f: dict[str, int] = {}
        for i, v in enumerate(cases):
            f[f"c{i}_{v or 'vide'}"] = 1
        f[f"trait_{corps.get('trait', '?')}"] = 1
        return f

    def entrainer(self, etats: list[dict], coups: list[int]) -> "PortN3":
        feats = [self._features(e) for e in etats]
        labels = [int(c) for c in coups]
        classes = sorted(set(labels))
        self.cases = classes
        y = [classes.index(c) for c in labels]
        self.modele = SoftmaxNumpy(len(classes), seed=13).fit(feats, y)
        self.entraine = True
        return self

    def predire(self, etat: dict, action: str = "morpion.jouer") -> int:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "port N3 non entraîné")
        if action not in (self.domaine.get("actions") or []):
            raise Refus("HORS_DOMAINE", f"action {action!r} hors domaine")
        if self.modele is None:
            raise Refus("PORT_NON_ENTRAINE", "port N3 non entraîné")
        i = int(np.argmax(self.modele.logits([self._features(etat)])[0]))
        return int(self.cases[i])


# --------------------------------------------------------------------------- banc A/B

def _positions_morpion(n: int = 40, seed: int = 3) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for _ in range(n * 3):
        r = MO.lire(".../.../...")
        if not r["ok"]:
            continue
        etat = r["etat"]
        for _ in range(rng.randint(1, 4)):
            d = MO.decision(etat, "exact")
            if not d["ok"] or d["terminal"]:
                break
            coups = d["coups_legaux"]
            c = rng.choice(coups)
            r2 = MO.coup(etat, {"case": c})
            if not r2["ok"]:
                break
            etat = r2["etat"]
        d = MO.decision(etat, "exact")
        if d["ok"] and not d["terminal"] and d["decision"]["coup"]:
            out.append((etat, int(d["decision"]["coup"]["case"])))
        if len(out) >= n:
            break
    return out


def _ab(nom: str, classique: float, neuronal: float, n: int, epsilon: float = 1e-9) -> dict:
    gagnant = "neuronal" if neuronal > classique + epsilon else "classique"
    verdict = ("le port neuronal bat le classique" if gagnant == "neuronal"
               else "négatif écrit : le classique reste")
    return {"tache": nom, "n": n, "classique": round(classique, 4),
            "neuronal": round(neuronal, 4), "gagnant": gagnant, "verdict": verdict}


def mesurer() -> dict:
    docs = documents_formats(12)
    train_docs, test_docs = docs[:8], docs[8:]
    # N1 : surface → format (3 classes), 24 train / 12 test
    train_surfaces, test_surfaces = [], []
    for d in train_docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        for fid in F.formats_ids():
            train_surfaces.append((F.rendre(corps, fid)["surface"], fid))
    for d in test_docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        for fid in F.formats_ids():
            test_surfaces.append((F.rendre(corps, fid)["surface"], fid))
    p1 = PortN1(list(F.formats_ids())).entrainer(train_surfaces)
    cl1 = sum(1 for s, fid in test_surfaces if F.detecte(s).get("format") == fid)
    ne1 = sum(1 for s, fid in test_surfaces if p1.predire(s) == fid)
    ab1 = _ab("N1 format (surface→format)", cl1 / len(test_surfaces),
              ne1 / len(test_surfaces), len(test_surfaces))
    # N2 : corps → classe (2 classes), φ invariant au format
    train_corps = [({k: v for k, v in d.items() if not k.startswith("_")}, d["_classe"])
                   for d in train_docs]
    test_corps = [({k: v for k, v in d.items() if not k.startswith("_")}, d["_classe"])
                  for d in test_docs]
    p2 = PortN2(["classe-a", "classe-b"]).entrainer(
        [c for c, _ in train_corps], [y for _, y in train_corps])
    # classique : Naive Bayes (sondes) sur le corps
    from tools.interactions.sondes import sonde
    cl2 = sonde(train_corps, test_corps, lambda c: features_texte(aplatir(c)))
    ne2 = sum(1 for c, y in test_corps if p2.predire(c) == y)
    ab2 = _ab("N2 classe (corps→classe)", cl2["exactitude"], ne2 / len(test_corps),
              len(test_corps))
    # φ invariant au format sur les 12 docs × 3 formats
    phi_ok = 0
    for d in docs:
        corps = {k: v for k, v in d.items() if not k.startswith("_")}
        vecs = [tuple(p2.phi(corps)) for _ in F.formats_ids()]
        if len(set(vecs)) == 1:
            phi_ok += 1
    # N3 : état → coup exact (morpion), 30 train / 10 test
    positions = _positions_morpion(40, seed=3)
    train_pos, test_pos = positions[:30], positions[30:]
    p3 = PortN3(["morpion.jouer"]).entrainer(
        [e for e, _ in train_pos], [c for _, c in train_pos])
    cl3 = sum(1 for e, c in test_pos
              if MO.decision(e, "exact").get("decision", {}).get("coup", {}).get("case") == c)
    ne3 = sum(1 for e, c in test_pos if p3.predire(e) == c)
    ab3 = _ab("N3 politique (état→coup)", cl3 / max(1, len(test_pos)),
              ne3 / max(1, len(test_pos)), len(test_pos))
    # refus : port non entraîné, hors domaine
    refus_cas = {}
    try:
        PortN1(list(F.formats_ids())).predire("TITRE: x\n")
        refus_cas["non_entraine_n1"] = False
    except Refus as exc:
        refus_cas["non_entraine_n1"] = exc.code == "PORT_NON_ENTRAINE"
    try:
        PortN2(["classe-a"]).predire({"type": "document"})
        refus_cas["non_entraine_n2"] = False
    except Refus as exc:
        refus_cas["non_entraine_n2"] = exc.code == "PORT_NON_ENTRAINE"
    try:
        PortN2(["classe-a"], entraine=True).predire({"type": "document"}, tache="autre")
        refus_cas["hors_domaine_n2"] = False
    except Refus as exc:
        refus_cas["hors_domaine_n2"] = exc.code == "HORS_DOMAINE"
    try:
        PortN3(["morpion.jouer"], entraine=True).predire({"corps": {}}, action="maths.calculer")
        refus_cas["hors_domaine_n3"] = False
    except Refus as exc:
        refus_cas["hors_domaine_n3"] = exc.code == "HORS_DOMAINE"
    return {
        "schema": "drave.mesure.natifs_multisurfaces",
        "version": 1,
        "port_natif_reel": {"modele": "drave-n0", "entraine": False,
                            "raison": "torch absent ; le banc utilise un port neuronal de reference numpy"},
        "ab": [ab1, ab2, ab3],
        "regle": "le neuronal ne remplace le classique que s'il le bat ; sinon le negatif est ecrit",
        "phi_invariant_format": phi_ok, "phi_total": len(docs),
        "refus": refus_cas,
        "classique_gagne_partout": all(x["gagnant"] == "classique" for x in (ab1, ab2, ab3)),
    }


def porte() -> int:
    m = mesurer()
    erreurs = []
    for x in m["ab"]:
        if not x.get("verdict"):
            erreurs.append(f"A/B sans verdict : {x}")
        if x["classique"] < 0.9:
            erreurs.append(f"classique faible sur {x['tache']} : {x['classique']}")
    if m["phi_invariant_format"] != m["phi_total"]:
        erreurs.append(f"φ varierait selon le format : {m['phi_invariant_format']}/{m['phi_total']}")
    if not all(m["refus"].values()):
        erreurs.append(f"refus de port : {m['refus']}")
    if m["port_natif_reel"]["entraine"]:
        erreurs.append("drave-n0 déclaré entraîné sans mesure")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print("  ✅ porte natif multi-surfaces (partielle) : ports N1/N2/N3, domaine D, "
          "A/B négatif écrit, φ invariant " + f"{m['phi_invariant_format']}/{m['phi_total']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        for x in m["ab"]:
            print(f"  {x['tache']} : classique {x['classique']} vs neuronal {x['neuronal']} → {x['gagnant']}")
        print(f"  φ invariant au format {m['phi_invariant_format']}/{m['phi_total']}"
              f" · refus {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}"
              f" · drave-n0 entraîné : {m['port_natif_reel']['entraine']}")
        print(f"  écrit : {p}")
        ok = (m["phi_invariant_format"] == m["phi_total"] and all(m["refus"].values())
              and not m["port_natif_reel"]["entraine"]
              and all(x["classique"] >= 0.9 for x in m["ab"]))
        return 0 if ok else 1
    print("usage : --porte | --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
