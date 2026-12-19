"""Tests du POC bloc_fonctionnel (surface native / profils matriciel et natif)."""
import copy
import unittest

from tools.bloc_fonctionnel import BlocFonctionnel, RefusBloc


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

    def test_controle_negatif_poids_modifies(self):
        b = _bloc()
        mauvais = copy.deepcopy(b)
        mauvais.couches[0]["poids"][0][0] = 2.0
        self.assertNotEqual(
            b.sortie_dense(b.executer([0.2, -0.4], profil="matriciel")),
            mauvais.sortie_dense(mauvais.executer([0.2, -0.4], profil="matriciel")))


if __name__ == "__main__":
    unittest.main()
