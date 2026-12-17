#!/usr/bin/env python3
"""test_i09_drave_n0.py — I09 : modèle numpy drave-n0, ports N1/N2/N3, A/B et contrôles."""
from __future__ import annotations

import json
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import numpy as np  # noqa: E402

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import drave_n0 as D0  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


def _fixture_positions() -> list[tuple[dict, int]]:
    """12 positions morpion valides (rapides, déterministes) pour N3 en test."""
    base = MO.lire(".../.../...")["etat"]
    rng = random.Random(5)
    out = []
    for g in range(12):
        etat = base
        for _ in range((g % 4) + 1):
            d = MO.decision(etat, "exact")
            if not d["ok"] or d["terminal"]:
                break
            r = MO.coup(etat, {"case": rng.choice(d["coups_legaux"])})
            if not r["ok"]:
                break
            etat = r["etat"]
        d = MO.decision(etat, "exact")
        if d["ok"] and not d["terminal"] and d["decision"]["coup"]:
            out.append((etat, int(d["decision"]["coup"]["case"])))
    return out


class TestDraveN0(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mesure = D0.mesurer(positions=_fixture_positions())

    def test_modele_mlp_numpy_deterministe(self):
        feats = [{"a": 1}, {"b": 1}, {"c": 1}, {"a": 2, "b": 1},
                 {"b": 2}, {"c": 2}, {"a": 1, "c": 1}, {"b": 1, "c": 2}]
        labels = [0, 1, 2, 0, 1, 2, 0, 1]
        m1 = D0.MLP(3, hidden=8, seed=42, epochs=80).fit(feats, labels)
        m2 = D0.MLP(3, hidden=8, seed=42, epochs=80).fit(feats, labels)
        self.assertEqual(m1.predict(feats), m2.predict(feats))
        self.assertIsInstance(m1.W1, np.ndarray)
        self.assertEqual(tuple(m1.W2.shape), (8, 3))
        with self.assertRaises(Refus) as ctx:
            D0.MLP(3, seed=1).predict(feats)
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")

    def test_mesure_ab_tailles_et_controles(self):
        m = self.mesure
        self.assertEqual(m["schema"], "drave.mesure.i09_drave_n0")
        self.assertTrue(m["architecture"]["numpy"])
        self.assertFalse(m["architecture"]["torch"])
        self.assertEqual(len(m["ab"]), 3)
        for x in m["ab"]:
            self.assertIn(x["gagnant"], ("classique", "neuronal"))
            self.assertTrue(x["verdict"])
            self.assertGreaterEqual(x["classique"], 0.9, x)
        self.assertTrue(m["classique_gagne_partout"])
        for tache in ("N1", "N2", "N3"):
            t = m["tailles"][tache]
            self.assertGreater(t["n_train"], 0)
            self.assertGreater(t["n_dev"], 0)
            self.assertGreater(t["n_test"], 0)
            sc = m["scores"][tache]
            self.assertGreaterEqual(sc["exactitude"], 0.0)
            self.assertLessEqual(sc["exactitude"], 1.0)
            self.assertGreaterEqual(sc["recall_macro"], 0.0)
            self.assertLessEqual(sc["recall_macro"], 1.0)
        self.assertTrue(m["split"]["documents_disjoints"])
        self.assertTrue(m["split"]["stratifie"])
        self.assertEqual(set(m["split"]["fuite"].values()), {0})
        self.assertEqual(m["refus"], {k: True for k in m["refus"]})
        self.assertEqual(len(m["refus"]), 5)
        # JSON strict, sans NaN
        json.dumps(m, allow_nan=False)

    def test_controles_negatifs_chutent(self):
        c = self.mesure["controles_negatifs"]
        for tache in ("N1", "N2", "N3"):
            for cle in ("etiquettes_permutees", "corpus_permute", "unigramme"):
                self.assertIn(cle, c[tache])
                self.assertGreaterEqual(c[tache][cle]["exactitude"], 0.0)
                self.assertLessEqual(c[tache][cle]["exactitude"], 1.0)
        # sur les tâches où le MLP réussit, permuter les étiquettes ou le corpus chute.
        self.assertLessEqual(c["N1"]["etiquettes_permutees"]["exactitude"], 0.5)
        self.assertLessEqual(c["N1"]["corpus_permute"]["exactitude"], 0.5)
        self.assertGreater(c["N1"]["etiquettes_permutees"]["chute_vs_modele"], 0.2)
        self.assertLessEqual(c["N2"]["etiquettes_permutees"]["exactitude"], 0.5)
        self.assertGreater(c["N2"]["etiquettes_permutees"]["chute_vs_modele"], 0.0)

    def test_phi_et_refus_des_ports(self):
        docs = D0.documents_formats(12)
        corps = [D0._corps(d) for d in docs[:8]]
        y = [d["_classe"] for d in docs[:8]]
        p2 = D0.PortN2(["classe-a", "classe-b"]).entrainer(corps, y)
        vecs = []
        c0 = D0._corps(docs[0])
        for fid in F.formats_ids():
            lec = F.lire(F.rendre(c0, fid)["surface"], fid)
            self.assertTrue(lec.get("ok"))
            vecs.append(tuple(p2.phi(lec["corps"])))
        self.assertEqual(len(vecs), 6)
        self.assertEqual(len(set(vecs)), 1)
        self.assertEqual(len(p2.phi(c0)), 16)
        with self.assertRaises(Refus) as ctx:
            D0.PortN1(list(F.formats_ids())).predire("TITRE: x\n")
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        with self.assertRaises(Refus) as ctx2:
            D0.PortN2(["classe-a"], entraine=True).predire({"type": "document"}, tache="autre")
        self.assertEqual(ctx2.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx3:
            D0.PortN3(["morpion.jouer"], entraine=True).predire(
                {"corps": {}}, action="maths.calculer")
        self.assertEqual(ctx3.exception.code, "HORS_DOMAINE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
