"""Tests du champ optionnel `bloc_fonctionnel` dans DRVM (validation stricte)."""
import copy
import tempfile
import unittest
from pathlib import Path

from tools import drvm
from tools.drvm import DRVMError, TensorSpec, read_drvm, valide_bloc_fonctionnel, write_drvm

RACINE = Path(__file__).resolve().parents[2]


def _bf():
    return {
        "surface": {"entree": "surface", "sortie": "rsn"},
        "profils": ["matriciel", "natif"],
        "profil_actif": "matriciel",
        "couches": [{"nom": "h0", "activation": "relu"}, {"nom": "h1"}],
        "surface_exposee": ["surface_entree", "surface_sortie"],
        "trace": {"surface": True, "interne": False},
        "tolerance": 1e-4,
    }


def _manifeste(bf=None):
    bloc = {"id": "b0", "kind": "local_mixer", "inputs": [], "outputs": []}
    if bf is not None:
        bloc["bloc_fonctionnel"] = bf
    return {
        "format": "DRVM", "version": 0, "model": {"name": "t"},
        "graph": {
            "blocks": [bloc],
            "regions": [{"id": "r0", "blocks": ["b0"]}],
            "routes": [], "heads": [], "thought": None, "bridge": None,
        },
        "execution": {"activation": "DRVF", "placement": "local"},
    }


def _ecrire(dossier, manifeste):
    chemin = Path(dossier) / "m.drvm"
    write_drvm(chemin, copy.deepcopy(manifeste), [
        TensorSpec(name="b0.w", data=b"\x00\x00\x80\x3f", dtype="f32",
                   shape=(1,), bloc="b0")])
    return chemin


class TestDrvmBlocFonctionnel(unittest.TestCase):
    def test_manifeste_valide_accepte(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = _ecrire(d, _manifeste(_bf()))
            with read_drvm(chemin) as f:
                bloc = f.manifest["graph"]["blocks"][0]
                self.assertEqual(bloc["bloc_fonctionnel"], _bf())
        valide_bloc_fonctionnel(_bf())
        # sous-ensemble de surface valide (une seule surface)
        bf = _bf()
        bf["surface_exposee"] = ["surface_sortie"]
        bf["profils"] = ["natif"]
        bf["profil_actif"] = "natif"
        valide_bloc_fonctionnel(bf)

    def test_ancien_manifeste_sans_champ_inchange(self):
        man = _manifeste()
        with tempfile.TemporaryDirectory() as d:
            chemin = _ecrire(d, man)
            with read_drvm(chemin) as f:
                bloc = f.manifest["graph"]["blocks"][0]
                self.assertNotIn("bloc_fonctionnel", bloc)
                self.assertEqual(f.manifest["graph"], man["graph"])
                self.assertEqual(set(bloc), {"id", "kind", "inputs", "outputs"})

    def test_invalides_refuses(self):
        cas = {}

        def ajoute(nom, mut):
            bf = _bf()
            mut(bf)
            cas[nom] = bf

        cas["non_objet"] = [1, 2]
        ajoute("cle_inconnue", lambda b: b.__setitem__("extra", 1))
        ajoute("cle_absente", lambda b: b.pop("tolerance"))
        ajoute("surface_incomplete", lambda b: b["surface"].pop("sortie"))
        ajoute("surface_cle", lambda b: b["surface"].__setitem__("x", 1))
        ajoute("surface_entree_vide", lambda b: b["surface"].__setitem__("entree", ""))
        ajoute("profils_vides", lambda b: b.__setitem__("profils", []))
        ajoute("profil_inconnu", lambda b: b.__setitem__("profils", ["matriciel", "magique"]))
        ajoute("profil_duplique", lambda b: b.__setitem__("profils", ["matriciel", "matriciel"]))
        ajoute("profil_actif_hors", lambda b: b.__setitem__("profil_actif", "inconnu"))
        ajoute("profil_actif_non_str", lambda b: b.__setitem__("profil_actif", 3))
        ajoute("couches_vides", lambda b: b.__setitem__("couches", []))
        ajoute("couche_sans_nom", lambda b: b.__setitem__("couches", [{}]))
        ajoute("couche_cle", lambda b: b.__setitem__(
            "couches", [{"nom": "h0", "poids": 1}]))
        ajoute("couche_nom_vide", lambda b: b.__setitem__("couches", [{"nom": ""}]))
        ajoute("couche_activation_vide", lambda b: b.__setitem__(
            "couches", [{"nom": "h0", "activation": ""}]))
        ajoute("exposee_hors_surface", lambda b: b.__setitem__(
            "surface_exposee", ["couche_interne"]))
        ajoute("exposee_couche_interne", lambda b: b.__setitem__(
            "surface_exposee", ["h0"]))
        ajoute("exposee_pas_liste", lambda b: b.__setitem__("surface_exposee", "surface_entree"))
        ajoute("exposee_dupliquee", lambda b: b.__setitem__(
            "surface_exposee", ["surface_entree", "surface_entree"]))
        ajoute("trace_interne", lambda b: b.__setitem__(
            "trace", {"surface": True, "interne": True}))
        ajoute("trace_surface_false", lambda b: b.__setitem__(
            "trace", {"surface": False, "interne": False}))
        ajoute("trace_cle_absente", lambda b: b.pop("trace"))
        ajoute("trace_cle_inconnue", lambda b: b.__setitem__(
            "trace", {"surface": True, "interne": False, "x": 1}))
        ajoute("trace_interne_absente", lambda b: b.__setitem__(
            "trace", {"surface": True}))
        ajoute("tolerance_zero", lambda b: b.__setitem__("tolerance", 0))
        ajoute("tolerance_negative", lambda b: b.__setitem__("tolerance", -1))
        ajoute("tolerance_chaine", lambda b: b.__setitem__("tolerance", "1e-4"))
        ajoute("tolerance_bool", lambda b: b.__setitem__("tolerance", True))
        ajoute("tolerance_nan", lambda b: b.__setitem__("tolerance", float("nan")))
        for nom, bf in cas.items():
            with self.subTest(nom=nom):
                with self.assertRaises(DRVMError):
                    valide_bloc_fonctionnel(bf)
                with tempfile.TemporaryDirectory() as d:
                    with self.assertRaises(DRVMError):
                        _ecrire(d, _manifeste(bf))

    def test_champ_null_refuse(self):
        man = _manifeste()
        man["graph"]["blocks"][0]["bloc_fonctionnel"] = None
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(DRVMError, "n'est pas un objet"):
                _ecrire(d, man)

    def test_modele_reel_sans_champ_toujours_lu(self):
        chemin = RACINE / "work" / "n2h" / "base-propre.drvm"
        if not chemin.exists():
            self.skipTest("modèle réel absent")
        with read_drvm(chemin, verifier=True) as f:
            blocs = f.manifest["graph"]["blocks"]
            self.assertEqual(len(blocs), 19)
            self.assertTrue(all("bloc_fonctionnel" not in b for b in blocs))
            self.assertEqual(drvm.VERSION, 0)


if __name__ == "__main__":
    unittest.main()
