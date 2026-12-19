"""Tests du POC bloc_fonctionnel (surface native / profils matriciel et natif)."""
import copy
import unittest
from pathlib import Path

import numpy as np

from tools import drvm
from tools.bloc_fonctionnel import BlocFonctionnel, RefusBloc
from tools.bloc_fonctionnel_ab import (
    RefusAB, charger_mlp, controles_negatifs, champ_bloc_fonctionnel,
    evenements_vers_dense, executer, executer_ab, executer_matriciel,
    executer_natif,
)

RACINE = Path(__file__).resolve().parents[2]


def _bloc(profil="matriciel"):
    return BlocFonctionnel(
        "test", "surface", "rsn",
        [{"nom": "h0", "poids": [[1.0, -0.5], [0.25, 0.75]], "biais": [0.1, -0.1],
          "activation": "relu"},
         {"nom": "h1", "poids": [[0.4, 0.6]], "biais": [0.0], "activation": "identite"}],
        profil=profil)


class TestBlocFonctionnel(unittest.TestCase):
    def test_equivalence_dense_natif(self):
        r = _bloc().comparer_profils([0.2, -0.4])
        self.assertTrue(r["ok"], r)
        self.assertLessEqual(r["ecart_max"], 1e-9)

    def test_surface_seule_et_graine(self):
        b = _bloc()
        self.assertEqual([n["nom"] for n in b.graphe_expose()], ["surface_entree", "surface_sortie"])
        r1 = b.executer([0.2, -0.4], profil="matriciel")
        r2 = b.executer([0.2, -0.4], profil="matriciel")
        self.assertEqual(r1["trace"]["sha256"], r2["trace"]["sha256"])
        self.assertNotIn("interne", r1["trace"])
        ri = b.executer([0.2, -0.4], profil="matriciel", trace_interne=True)
        self.assertEqual(ri["sortie"], r1["sortie"])
        self.assertEqual(len(ri["trace"]["interne"]), 2)

    def test_events_vides_et_hors_bornes(self):
        b = _bloc()
        self.assertTrue(b.executer([], profil="natif")["sortie"])  # biais seuls
        with self.assertRaises(RefusBloc):
            b.executer([[5, 1.0]], profil="natif")

    def test_refus_nommes(self):
        with self.assertRaises(RefusBloc):
            _bloc().executer([0.1], profil="matriciel")
        with self.assertRaises(RefusBloc):
            _bloc().executer([0.1, 0.2], profil="autre")
        with self.assertRaises(RefusBloc):
            BlocFonctionnel("x", "surface", "rsn", [], profil="matriciel")
        with self.assertRaises(RefusBloc):
            BlocFonctionnel("x", "surface", "rsn",
                            [{"nom": "h", "poids": [[1.0, 2.0], [0.3, 0.4]]},
                             {"nom": "g", "poids": [[1.0]]}])

    def test_porte_et_manifeste(self):
        b = _bloc()
        r = b.porte()
        self.assertTrue(r["ok"], r)
        m = b.manifeste()
        self.assertEqual(m["type"], "bloc_fonctionnel")
        self.assertEqual(m["surface_exposee"], ["surface_entree", "surface_sortie"])
        self.assertEqual(m["profils"], ["matriciel", "natif"])
        champ = b.manifeste_drvm()
        drvm.valide_bloc_fonctionnel(champ)
        self.assertIsInstance(champ["tolerance"], float)

    def test_controle_negatif_poids_modifies(self):
        b = _bloc()
        mauvais = copy.deepcopy(b)
        mauvais.couches[0]["poids"][0][0] = 2.0
        self.assertNotEqual(
            b.sortie_dense(b.executer([0.2, -0.4], profil="matriciel")),
            mauvais.sortie_dense(mauvais.executer([0.2, -0.4], profil="matriciel")))


def _petit_mlp():
    return [
        {"nom": "h0", "weight": np.array([[1.0, -0.5], [0.25, 0.75]]),
         "bias": np.array([0.1, -0.1]), "activation": "relu"},
        {"nom": "h1", "weight": np.array([[0.4, 0.6]]),
         "bias": np.array([0.0]), "activation": "identite"},
    ]


class TestBlocFonctionnelAB(unittest.TestCase):
    def test_equivalence_et_refus_synthetique(self):
        couches = _petit_mlp()
        x = np.array([0.2, -0.4])
        events = [[0, 0.2], [1, -0.4]]
        out_mat = executer_matriciel(couches, x)
        out_nat = evenements_vers_dense(executer_natif(couches, events), 1)
        self.assertLessEqual(float(np.max(np.abs(out_mat - out_nat))), 1e-12)
        self.assertTrue(np.allclose(executer(couches, x, "matriciel"), out_mat))
        with self.assertRaisesRegex(RefusAB, "PROFIL_INCONNU"):
            executer(couches, x, "autre")
        with self.assertRaisesRegex(RefusAB, "ENTREE_DIMENSION"):
            executer_matriciel(couches, [0.1])
        with self.assertRaisesRegex(RefusAB, "EVENEMENT_HORS_BORNE"):
            executer_natif(couches, [[5, 1.0]])
        with self.assertRaisesRegex(RefusAB, "EVENEMENT_DUPLIQUE"):
            executer_natif(couches, [[0, 1.0], [0, 2.0]])

    def test_controles_negatifs_synthetique(self):
        couches = _petit_mlp()
        x = np.array([0.2, -0.4])
        events = [[0, 0.2], [1, -0.4]]
        ref = executer_matriciel(couches, x)
        champ = {"surface": {"entree": "surface", "sortie": "rsn"},
                 "profils": ["matriciel", "natif"], "profil_actif": "matriciel",
                 "couches": [{"nom": "h0", "activation": "relu"},
                             {"nom": "h1", "activation": "identite"}],
                 "surface_exposee": ["surface_entree", "surface_sortie"],
                 "trace": {"surface": True, "interne": False}, "tolerance": 1e-12}
        r = controles_negatifs({"couches": couches}, x, events, ref, 1e-12, champ)
        self.assertTrue(all(v["ok"] for v in r.values()), r)

    def test_ab_reel(self):
        chemin = RACINE / "work" / "n2h" / "base-propre.drvm"
        if not chemin.exists():
            self.skipTest("modèle réel absent")
        modele = charger_mlp(chemin)
        self.assertEqual(modele["dimensions"], [224, 2304, 224])
        self.assertEqual(modele["sha256"],
                         "4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880")
        champ = champ_bloc_fonctionnel(modele, tolerance=1e-4)
        drvm.valide_bloc_fonctionnel(champ)
        r = executer_ab(chemin, repetitions=1, tolerance=1e-4)
        self.assertTrue(r["ok"], r)
        self.assertLessEqual(r["equivalence"]["ecart_max"], 1e-4)
        self.assertGreater(r["temps_ms"]["matriciel"]["mediane_ms"], 0.0)
        self.assertGreater(r["temps_ms"]["natif"]["mediane_ms"], 0.0)
        self.assertGreater(r["activations"]["natif"]["evenements_total"], 0)
        self.assertTrue(all(v["ok"] for v in r["controles_negatifs"].values()))


if __name__ == "__main__":
    unittest.main()
