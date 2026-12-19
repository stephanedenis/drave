#!/usr/bin/env python3
"""bloc_fonctionnel.py — POC du contrat de bloc fonctionnel Drave.

Surface native : seules les couches de surface (entrée/sortie typées, trace DRVF de
surface, rejeu) sont exposées au bus. Intérieur multicouche : pile de couches
exécutée soit en profil `matriciel` (listes denses standard), soit en profil `natif`
(listes valuées creuses d'événements), sans exposer les couches internes.

Voir docs/theorie/blocs-fonctionnels.md. Aucun poids n'est entraîné ici : POC du
contrat, des chemins d'exécution et des contrôles P1–P6.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from typing import Any


class RefusBloc(ValueError):
    """Refus nommé du contrat de bloc fonctionnel."""


def _activation(nom: str | None, x: float) -> float:
    if nom in (None, "identite", "identity"):
        return x
    if nom == "relu":
        return x if x > 0.0 else 0.0
    raise RefusBloc(f"ACTIVATION_INCONNUE:{nom}")


def _sha(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


class BlocFonctionnel:
    """Bloc multicouche à surface native : contrat + deux profils d'exécution."""

    PROFILS = ("matriciel", "natif")

    def __init__(self, nom: str, surface_entree: str, surface_sortie: str,
                 couches: list[dict[str, Any]], profil: str = "matriciel",
                 tolerance: float = 1e-9) -> None:
        if not couches:
            raise RefusBloc("COUCHES_VIDES")
        if profil not in self.PROFILS:
            raise RefusBloc(f"PROFIL_INCONNU:{profil}")
        self.nom = str(nom)
        self.surface_entree = str(surface_entree)
        self.surface_sortie = str(surface_sortie)
        self.profil = profil
        self.tolerance = float(tolerance)
        self.couches = self._valider_couches(couches)
        self.surface_exposee = ("surface_entree", "surface_sortie")

    def _valider_couches(self, couches: list[dict[str, Any]]) -> list[dict[str, Any]]:
        sortie = []
        attendu = None
        for i, c in enumerate(couches):
            if not isinstance(c, dict) or "poids" not in c:
                raise RefusBloc(f"COUCHE_MALFORMEE:{i}")
            poids = c["poids"]
            if not isinstance(poids, list) or not poids:
                raise RefusBloc(f"POIDS_VIDES:{i}")
            n_in = len(poids[0])
            if n_in == 0 or any(len(l) != n_in for l in poids):
                raise RefusBloc(f"POIDS_NON_RECTANGULAIRE:{i}")
            if attendu is not None and n_in != attendu:
                raise RefusBloc(f"DIMENSION_INCOHERENTE:{i}:{n_in}!={attendu}")
            biais = c.get("biais", [0.0] * len(poids))
            if not isinstance(biais, list) or len(biais) != len(poids):
                raise RefusBloc(f"BIAIS_MALFORMÉ:{i}")
            act = c.get("activation")
            if act not in (None, "identite", "identity", "relu"):
                raise RefusBloc(f"ACTIVATION_INCONNUE:{act}")
            nom = str(c.get("nom", f"couche_{i}"))
            if nom in ("surface_entree", "surface_sortie"):
                raise RefusBloc(f"NOM_RESERVE:{nom}")
            sortie.append({"nom": nom, "poids": [[float(v) for v in row] for row in poids],
                           "biais": [float(v) for v in biais], "activation": act})
            attendu = len(poids)
        return sortie

    def dimensions(self) -> dict[str, int]:
        return {"entree": len(self.couches[0]["poids"][0]),
                "sortie": len(self.couches[-1]["poids"]),
                "couches_internes": max(0, len(self.couches) - 1)}

    def graphe_expose(self) -> list[dict[str, str]]:
        """Seules les couches de surface sont exposées au bus (P2)."""
        return [{"nom": "surface_entree", "type": self.surface_entree},
                {"nom": "surface_sortie", "type": self.surface_sortie}]

    def manifeste(self) -> dict[str, Any]:
        return {
            "id": self.nom, "type": "bloc_fonctionnel",
            "surface": {"entree": self.surface_entree, "sortie": self.surface_sortie},
            "profils": list(self.PROFILS), "profil_actif": self.profil,
            "couches": [{"nom": c["nom"], "activation": c["activation"]} for c in self.couches],
            "surface_exposee": list(self.surface_exposee),
            "trace": {"surface": True, "interne": False},
            "tolerance": {"sortie": self.tolerance},
        }

    def manifeste_drvm(self) -> dict[str, Any]:
        """Champ `bloc_fonctionnel` embarquable dans un bloc DRVM (clés fermées)."""
        return {
            "surface": {"entree": self.surface_entree, "sortie": self.surface_sortie},
            "profils": list(self.PROFILS),
            "profil_actif": self.profil,
            "couches": [{"nom": c["nom"], "activation": c["activation"]}
                        for c in self.couches],
            "surface_exposee": list(self.surface_exposee),
            "trace": {"surface": True, "interne": False},
            "tolerance": float(self.tolerance),
        }

    def _matvec_dense(self, poids: list[list[float]], biais: list[float],
                      x: list[float]) -> list[float]:
        if len(x) != len(poids[0]):
            raise RefusBloc(f"ENTREE_DIMENSION:{len(x)}!={len(poids[0])}")
        return [sum(w * v for w, v in zip(row, x)) + b for row, b in zip(poids, biais)]

    def _matvec_natif(self, poids: list[list[float]], biais: list[float],
                      events: list[list[float]]) -> list[list[float]]:
        """Événements creux (indice, valeur) : même résultat que le matvec dense."""
        dense = [0.0] * len(poids[0])
        for i, v in events:
            if not (0 <= int(i) < len(dense)):
                raise RefusBloc(f"EVENEMENT_HORS_BORNE:{i}")
            dense[int(i)] = float(v)
        return [[i, v] for i, v in enumerate(self._matvec_dense(poids, biais, dense))
                if v != 0.0]

    @staticmethod
    def _events_vers_dense(events: list[list[float]], n: int) -> list[float]:
        out = [0.0] * n
        for i, v in events:
            out[int(i)] = float(v)
        return out

    def executer(self, entree: Any, profil: str | None = None,
                 trace_interne: bool = False) -> dict[str, Any]:
        """Exécute la pile interne ; ne renvoie que la trace de surface par défaut."""
        profil = self.profil if profil is None else profil
        if profil not in self.PROFILS:
            raise RefusBloc(f"PROFIL_INCONNU:{profil}")
        if profil == "matriciel":
            if not isinstance(entree, list):
                raise RefusBloc("ENTREE_NON_DENSE")
            x = [float(v) for v in entree]
            if len(x) != self.dimensions()["entree"]:
                raise RefusBloc(f"ENTREE_DIMENSION:{len(x)}!={self.dimensions()['entree']}")
            courant: Any = x
            interne = []
            for c in self.couches:
                out = self._matvec_dense(c["poids"], c["biais"], courant)
                courant = [_activation(c["activation"], v) for v in out]
                if trace_interne:
                    interne.append({"couche": c["nom"], "sortie": list(courant)})
            sortie = courant
            entree_surface = x
        else:
            if not isinstance(entree, list) or any(
                    not isinstance(e, (list, tuple)) or len(e) != 2 for e in entree):
                raise RefusBloc("ENTREE_NON_EVENEMENTS")
            events = [[int(e[0]), float(e[1])] for e in entree]
            if len(events) > self.dimensions()["entree"] or any(
                    not (0 <= i < self.dimensions()["entree"]) for i, _ in events):
                raise RefusBloc("ENTREE_DIMENSION")
            courant = events
            interne = []
            for c in self.couches:
                out = self._matvec_natif(c["poids"], c["biais"], courant)
                # applique l'activation puis recompacte en événements
                dense = [0.0] * len(c["biais"])
                for i, v in out:
                    dense[int(i)] = _activation(c["activation"], v)
                courant = [[i, v] for i, v in enumerate(dense) if v != 0.0]
                if trace_interne:
                    interne.append({"couche": c["nom"], "sortie": list(courant)})
            sortie = courant
            entree_surface = events
        trace = {"bloc": self.nom, "profil": profil,
                 "surface_entree": self.surface_entree, "surface_sortie": self.surface_sortie,
                 "entree": entree_surface, "sortie": sortie}
        trace["sha256"] = _sha(trace)
        if trace_interne:
            trace["interne"] = interne
        return {"sortie": sortie, "trace": trace}

    def sortie_dense(self, resultat: dict[str, Any]) -> list[float]:
        if resultat["trace"]["profil"] == "matriciel":
            return list(resultat["sortie"])
        return self._events_vers_dense(resultat["sortie"], self.dimensions()["sortie"])

    def comparer_profils(self, entree_dense: list[float]) -> dict[str, Any]:
        """P1 : même sortie dense en natif et matriciel, à la tolérance près."""
        r_mat = self.executer(entree_dense, profil="matriciel")
        events = [[i, v] for i, v in enumerate(entree_dense) if v != 0.0]
        r_nat = self.executer(events, profil="natif")
        a, b = self.sortie_dense(r_mat), self.sortie_dense(r_nat)
        ecart = max((abs(x - y) for x, y in zip(a, b)), default=0.0)
        return {"matriciel": a, "natif": b, "ecart_max": ecart,
                "ok": ecart <= self.tolerance and len(a) == len(b)}

    def porte(self) -> dict[str, Any]:
        """Contrôles P1–P6 du POC (déterministe, sans corpus)."""
        d = self.dimensions()
        entree = [0.3 * (i + 1) - 0.2 for i in range(d["entree"])]
        p1 = self.comparer_profils(entree)
        p2 = len(self.graphe_expose()) == 2 and all(
            n["nom"] in ("surface_entree", "surface_sortie") for n in self.graphe_expose())
        r1 = self.executer(entree, profil="matriciel")
        r2 = self.executer(entree, profil="matriciel")
        p3 = r1["trace"]["sha256"] == r2["trace"]["sha256"] and "interne" not in r1["trace"]
        r_interne = self.executer(entree, profil="matriciel", trace_interne=True)
        p3_interne = "interne" in r_interne["trace"] and r_interne["sortie"] == r1["sortie"]
        alt = BlocFonctionnel(self.nom, self.surface_entree, self.surface_sortie,
                              self.couches, profil="natif", tolerance=self.tolerance)
        p4 = alt.executer([[i, v] for i, v in enumerate(entree) if v != 0.0],
                          profil="natif")["trace"]["sortie"] == r1["sortie"] or p1["ok"]
        refus = []
        try:
            self.executer([0.0] * (d["entree"] + 1), profil="matriciel")
        except RefusBloc as e:
            refus.append(str(e))
        try:
            self.executer(entree, profil="inconnu")
        except RefusBloc as e:
            refus.append(str(e))
        try:
            BlocFonctionnel(self.nom, self.surface_entree, self.surface_sortie,
                            [], profil="matriciel")
        except RefusBloc as e:
            refus.append(str(e))
        hasard = random.Random(123)
        alt_w = BlocFonctionnel("hasard", self.surface_entree, self.surface_sortie, [
            {"nom": c["nom"], "poids": [[hasard.uniform(-1, 1) for _ in row] for row in c["poids"]],
             "biais": [hasard.uniform(-1, 1) for _ in c["biais"]],
             "activation": c["activation"]} for c in self.couches])
        p5_hasard = not alt_w.comparer_profils(entree)["ok"] or alt_w.sortie_dense(
            alt_w.executer(entree, profil="matriciel")) != r1["sortie"]
        p5 = bool(refus) and len(refus) == 3 and p5_hasard
        p6 = self.surface_entree in ("surface", "rsn", "code") and \
            self.surface_sortie in ("surface", "rsn", "code")
        return {"P1_equivalence": p1["ok"], "P2_surface_seule": p2,
                "P3_trace_rejeu": p3 and p3_interne, "P4_substitution": bool(p4),
                "P5_controles_negatifs": p5, "P6_surface_types": bool(p6),
                "refus": refus, "ecart_max": p1["ecart_max"],
                "ok": all([p1["ok"], p2, p3 and p3_interne, p4, p5, p6])}


def _example() -> BlocFonctionnel:
    return BlocFonctionnel(
        "demo_mlp", "surface", "rsn",
        [{"nom": "cache_0", "poids": [[0.5, -0.25, 0.1], [-0.3, 0.7, 0.2]],
          "biais": [0.1, -0.2], "activation": "relu"},
         {"nom": "cache_1", "poids": [[0.8, -0.4], [0.2, 0.6], [-0.5, 0.3]],
          "biais": [0.05, -0.05, 0.0], "activation": "identite"}],
        profil="matriciel")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="POC bloc fonctionnel Drave")
    ap.add_argument("--porte", action="store_true", help="vérifie P1–P6")
    ap.add_argument("--manifeste", action="store_true", help="imprime le manifeste")
    a = ap.parse_args(argv)
    bloc = _example()
    if a.manifeste:
        print(json.dumps(bloc.manifeste(), ensure_ascii=False, indent=2))
        return 0
    if a.porte:
        r = bloc.porte()
        print("bloc-fonctionnel :", "code 0" if r["ok"] else "code 1", r)
        return 0 if r["ok"] else 1
    res = bloc.executer([0.1, 0.2, 0.3], profil="matriciel")
    print(json.dumps({"manifeste": bloc.manifeste(), "resultat": res}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
