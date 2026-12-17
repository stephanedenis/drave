"""Tests C4 — baseline modèle natif sur l'interlingua (rapides, sans réseau)."""
from __future__ import annotations

import json
import unittest

from tools.interactions import actions as A
from tools.interactions import corpus_interlingua as C
from tools.interactions import formats as F
from tools.interactions import interlingua as I
from tools.interactions import modele_interlingua as M
from tools.interactions.commun import Refus
from tools.interactions.sondes import aplatir, features_texte


class TestModeleInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cs = C.corpus_semantique(60, 0)
        docs = cls.cs["documents"]
        cls.formats = list(F.formats_ids())
        cls.train = [d for d in docs if d["fold"] in (2, 3, 4)]
        cls.dev = [d for d in docs if d["fold"] == 1]
        cls.test = [d for d in docs if d["fold"] == 0]
        cls.doc = docs[0]

        def ex(sel, fid):
            fs, ys = [], []
            for d in sel:
                fs.append(M.features_surface(d["surfaces"][fid], fid))
                ys.append(d["classe"])
            return fs, ys

        cls.f_tr, cls.y_tr = ex(cls.train, "markdown")
        cls.f_dev, cls.y_dev = ex(cls.dev, "markdown")
        cls.f_te, cls.y_te = ex(cls.test, "markdown")

    def test_encodeur_entrainement_prediction_determinisme(self) -> None:
        e1 = M.EncodeurSemantique(seed=7).fit(self.f_tr, self.y_tr, self.f_dev, self.y_dev)
        e2 = M.EncodeurSemantique(seed=7).fit(self.f_tr, self.y_tr, self.f_dev, self.y_dev)
        self.assertEqual(e1.modele.etat(), e2.modele.etat())
        self.assertEqual(e1.modele.predict(self.f_te), e2.modele.predict(self.f_te))
        r = e1.encode(self.doc["surfaces"]["markdown"], "markdown")
        self.assertIn(r["classe"], M.CLASSES)
        self.assertGreaterEqual(r["confiance"], M.SEUIL_ABSTENTION)
        self.assertEqual(r["classe"], e2.encode(self.doc["surfaces"]["markdown"], "markdown")["classe"])

    def test_encodeur_invariance_6_formats(self) -> None:
        e = M.EncodeurSemantique(seed=0).fit(self.f_tr, self.y_tr)
        for d in self.test[:4]:
            preds = {e.encode(d["surfaces"][fid], fid)["classe"] for fid in self.formats}
            self.assertEqual(len(preds), 1)
            self.assertEqual(preds, {d["classe"]})

    def test_encodeur_refus(self) -> None:
        with self.assertRaises(Refus) as ctx:
            M.EncodeurSemantique().encode(self.doc["surfaces"]["markdown"], "markdown")
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
        e = M.EncodeurSemantique(seed=0).fit(self.f_tr, self.y_tr)
        for surface, fid in (("<document><titre>incomplet", "xml"),
                             ("bonjour le monde ceci est inconnu", "console-texte")):
            with self.assertRaises(Refus) as ctx:
                e.encode(surface, fid)
            self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        strict = M.EncodeurSemantique(seed=0, seuil_abstention=0.999999).fit(self.f_tr, self.y_tr)
        with self.assertRaises(Refus) as ctx:
            strict.predire_features(self.f_tr[0])
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")

    def test_decodeur_fidelite_determinisme(self) -> None:
        obj = I.creer_objet("document", self.doc["corps"])
        for fid in self.formats:
            r1 = M.projeter(obj, fid)
            r2 = M.decoder(obj, fid)
            self.assertTrue(r1["ok"] and r1["surface"] == r2["surface"])
            relu = F.lire(r1["surface"], fid, langue="fr")
            self.assertTrue(relu["ok"])
            self.assertEqual(relu["corps"], obj["corps"])
            self.assertTrue(I.equivalents(obj, I.creer_objet("document", relu["corps"])))
        with self.assertRaises(Refus):
            M.projeter({"schema": "invalide"}, "markdown")

    def test_interpreteur_action_ab_negatif_et_refus(self) -> None:
        ca = C.corpus_actions()
        tr = [e for e in ca["exemples"] if e["split"] == "train"]
        te = [e for e in ca["exemples"] if e["split"] == "test"]
        it = M.InterpreteurAction(seed=0).fit(
            [M.features_action(e["surface"]) for e in tr], [e["capacite"] for e in tr])
        preds, classique = [], []
        for e in te:
            classique.append(A.interpreter(e["surface"], e["format"])["capacite"])
            try:
                preds.append(it.interpreter(e["surface"])["capacite"])
            except Refus as exc:
                self.assertEqual(exc.code, "HORS_DOMAINE")
                preds.append("__refus__")
        self.assertEqual(classique, [e["capacite"] for e in te])
        self.assertLess(M._exactitude([e["capacite"] for e in te], preds), 1.0)
        with self.assertRaises(Refus) as ctx:
            it.interpreter("voler case:0")
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            M.InterpreteurAction().interpreter(te[0]["surface"])
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")

    def test_politique_rejeu_et_refus(self) -> None:
        ti = C.traces_interaction(30)
        traces = ti["traces"]
        tr, te = traces[:20], traces[20:]
        pol = M.PolitiqueInteraction(seed=0).fit(
            [M.features_evenement(t["evenements"][0]) for t in tr],
            [t["famille"] for t in tr])
        self.assertTrue(ti["rejeu_identique"] and ti["rejeu_altere_different"])
        r = pol.predire_acte(te[1]["evenements"][0])
        self.assertIn(r["acte"], M.FAMILLES)
        self.assertGreaterEqual(r["confiance"], M.SEUIL_ABSTENTION)
        with self.assertRaises(Refus) as ctx:
            pol.predire_acte({"type": "demande", "surface": "xyzzy plugh quux"})
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        with self.assertRaises(Refus) as ctx:
            M.PolitiqueInteraction().predire_acte(te[0]["evenements"][0])
        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")

    def test_aucun_acces_labels_par_feature(self) -> None:
        self.assertEqual(M.features_neutres(self.doc["corps"]),
                         features_texte(aplatir(self.doc["corps"])))
        self.assertFalse(set(M.features_neutres(self.doc["corps"])) & set(M.CLASSES))
        ca = C.corpus_actions()
        for e in ca["exemples"][:6]:
            feats = M.features_action(e["surface"])
            self.assertEqual(feats, features_texte(e["surface"]))
            self.assertNotIn(e["capacite"], feats)
        ev = C.traces_interaction(5)["traces"][0]["evenements"][0]
        self.assertEqual(M.features_evenement(ev), features_texte(ev["surface"]))

    def test_mesure_structure_controles_json_strict(self) -> None:
        m = M.mesurer(seeds=(0,))
        self.assertEqual(m["schema"], "drave.mesure.interlingua_modele_natif")
        self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertTrue(all(v for k, v in m["controles_negatifs"].items()
                            if k not in ("etiquettes_permutees", "corpus_permute",
                                         "chute_etiquettes_permutees", "chute_corpus_permute",
                                         "fuite_train_test", "invariance_format")
                            for v in [bool(v)]))
        self.assertEqual(m["controles_negatifs"]["fuite_train_test"], 0)
        self.assertEqual(m["encodeur"]["invariance"], 1.0)
        self.assertEqual(m["decodeur"]["fidelite"], 1.0)
        self.assertEqual(m["decodeur"]["n_projections"], 60 * 6)
        self.assertLess(m["interpreteur"]["numpy_test"], m["interpreteur"]["classique_test"])
        self.assertTrue(m["politique"]["rejeu_identique"])
        # JSON strict : pas de NaN, sérialisable et relisible
        texte = M._json_strict(m)
        self.assertNotIn("NaN", texte)
        self.assertEqual(json.loads(texte)["version"], 1)


if __name__ == "__main__":
    unittest.main()
