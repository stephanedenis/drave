"""Tests de tools.interactions.panini_hub (C5b + C5c FUSE/verrou) — rapides."""
import copy
import fcntl
import json
import os
import pathlib
import stat
import tempfile
import time
import unittest

from tools.interactions import formats as F
from tools.interactions import panini_hub as H
from tools.interactions.commun import Refus
from tools.interactions.socle import Socle

TEXTES = ["Le chat dort.", "Le chien mange la souris.", "Le dragon dort.",
          "Le chat mange la souris."]


def _id_de(s, texte):
    for o in s.objets():
        if s.decoder(o)["texte"] == texte:
            return o["id"]
    raise AssertionError(texte)


def _socle():
    s = Socle()
    for t in TEXTES:
        r = s.enregistrer(t, langue="fr")
        assert r["ok"], r
    return s


class TestPaniniHub(unittest.TestCase):
    def test_index_deterministe_et_reconstruit(self):
        s = _socle()
        ids = [o["id"] for o in s.objets()]
        H.annoter(s, ids[0], {"role": "theme", "valeur": "chat"})
        i1 = H.construire_index(s)
        i2 = H.construire_index(s)
        self.assertEqual(i1, i2)
        self.assertEqual(i1["schema"], "drave.panini.index")
        self.assertEqual(i1["version"], 1)
        self.assertEqual(set(i1), H.CLES_INDEX)
        self.assertEqual(set(i1["objets"]), set(ids))
        for oid, e in i1["objets"].items():
            self.assertEqual(set(e), H.CLES_ENTREE)
            self.assertEqual(e["sha256"], oid.split(":", 1)[1])
        self.assertIn(ids[0], i1["par_role"]["theme"])
        self.assertEqual(i1["par_hash"][i1["objets"][ids[0]]["sha256"]], [ids[0]])
        self.assertTrue(H.verifier_index(s, i1)["ok"])
        self.assertEqual(H.verifier_index(s, copy.deepcopy(i1))["nb_objets"], len(ids))
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "socle.jsonl"
            s2 = Socle(chemin=p)
            for t in TEXTES:
                s2.enregistrer(t, langue="fr")
            H.annoter(s2, ids[0], {"role": "theme", "valeur": "chat"})
            i3 = H.construire_index(s2)
            self.assertEqual(i1, i3)
            s3 = Socle(chemin=p)
            self.assertEqual(H.construire_index(s3), i1)

    def test_index_refus_et_dedup(self):
        s = _socle()
        oid = s.objets()[0]["id"]
        sha = s.objets()[0]["sha256"]
        r1 = s.enregistrer("Le chat dort.", langue="fr")
        self.assertEqual(r1["objet"]["id"], oid)
        self.assertEqual(len(s.objets()), len(TEXTES))
        idx = H.construire_index(s)
        self.assertEqual(idx["par_hash"][sha], [oid])
        bad = copy.deepcopy(idx)
        bad["objets"][oid]["sha256"] = "0" * 64
        with self.assertRaises(Refus) as c:
            H.verifier_index(s, bad)
        self.assertEqual(c.exception.code, "INDEX_INVALIDE")
        bad2 = copy.deepcopy(idx)
        bad2["par_type"] = {}
        with self.assertRaises(Refus) as c:
            H.verifier_index(s, bad2)
        self.assertEqual(c.exception.code, "INDEX_INVALIDE")
        bad3 = copy.deepcopy(idx)
        bad3["objets"]["sha256:" + "0" * 64] = copy.deepcopy(idx["objets"][oid])
        with self.assertRaises(Refus) as c:
            H.verifier_index(s, bad3)
        self.assertEqual(c.exception.code, "OBJET_INCONNU")
        bad4 = copy.deepcopy(idx)
        bad4["objets"][oid]["annotations"] = ["invente"]
        bad4["par_role"].setdefault("invente", []).append(oid)
        with self.assertRaises(Refus) as c:
            H.verifier_index(s, bad4)
        self.assertEqual(c.exception.code, "INDEX_INVALIDE")
        # hash altéré dans le socle
        base = copy.deepcopy(s._objets)
        s._objets[oid]["sha256"] = "f" * 64
        with self.assertRaises(Refus) as c:
            H.construire_index(s)
        self.assertIn(c.exception.code, ("HASH_INVALIDE", "OBJET_INVALIDE"))
        s._objets = base

    def test_requetes_filtres_et_refus(self):
        s = _socle()
        ids = sorted(o["id"] for o in s.objets())
        o0 = s.objets()[0]
        id_chat = _id_de(s, "Le chat dort.")
        id_chien = _id_de(s, "Le chien mange la souris.")
        H.annoter(s, id_chat, {"role": "theme", "valeur": "chat"})
        H.annoter(s, id_chien, {"role": "theme", "valeur": "chien"})
        H.annoter(s, id_chien, {"role": "note", "valeur": 42})
        for req, n in [
            ({"type": "representation"}, len(TEXTES)),
            ({"codec": "dictionnaire-v1"}, len(TEXTES)),
            ({"codec": "autre"}, 0),
            ({"role": "theme"}, 2),
            ({"role": "note"}, 1),
            ({"role": "absent"}, 0),
            ({"valeur": "chat"}, 1),
            ({"valeur": "inconnu"}, 0),
            ({}, len(TEXTES)),
            ({"annotation": {"langue": "fr"}}, len(TEXTES)),
            ({"dictionnaire": {"nom": s.dictionnaire["nom"]}}, len(TEXTES)),
            ({"dictionnaire": "autre"}, 0),
            ({"id": id_chat}, 1),
            ({"sha256": o0["sha256"]}, 1),
            ({"sha": o0["sha256"]}, 1),
            ({"hash": "sha256:" + o0["sha256"]}, 1),
            ({"sha256": "0" * 64}, 0),
            ({"texte": "CHAT"}, 2),
            ({"texte": "éléphant"}, 0),
            ({"texte": "chat", "role": "theme"}, 1),
            ({"type": "representation", "role": "theme", "texte": "dragon"}, 0),
        ]:
            r = H.requeter(s, req)
            self.assertTrue(r["ok"])
            self.assertEqual(r["n"], n, req)
            self.assertEqual(r["compter"], n)
            self.assertEqual(H.compter(s, req), n)
            self.assertEqual(r["ids"], sorted(r["ids"]))
            self.assertEqual([x["id"] for x in r["resultats"]], sorted(r["ids"]))
        idx = H.construire_index(s)
        self.assertEqual(H.requeter(s, {"role": "theme"}, index=idx)["n"], 2)
        for bad in [None, "x", {"inconnue": 1}, {"type": 3}, {"type": ""},
                    {"codec": []}, {"role": ""}, {"texte": 3}, {"annotation": []},
                    {"valeur": float("nan")}, {"sha256": "abc"},
                    {"id": "pas-un-id"}, {"dictionnaire": 3},
                    {"dictionnaire": {"autre": 1}}]:
            with self.assertRaises(Refus) as c:
                H.requeter(s, bad)
            self.assertEqual(c.exception.code, "REQUETE_INVALIDE", bad)

    def test_annoter_patcher_versionner_promouvoir(self):
        s = _socle()
        oid = s.objets()[0]["id"]
        avant = copy.deepcopy(s.objets()[0])
        r = H.annoter(s, oid, {"role": "theme", "valeur": "chat", "source": "humain"})
        self.assertTrue(r["ok"])
        self.assertEqual(r["id"], oid)
        self.assertIn("version", r)
        obj = s.lire(oid)["objet"]
        self.assertEqual(obj["sha256"], avant["sha256"])
        self.assertEqual(obj["id"], oid)
        self.assertEqual(obj["corps"], avant["corps"])
        self.assertEqual(obj["provenance"], avant["provenance"])
        self.assertEqual(len(H._records(obj["annotation"])), 1)
        H.annoter(s, oid, {"role": "note", "valeur": 7})
        obj = s.lire(oid)["objet"]
        self.assertEqual([x["role"] for x in H._records(obj["annotation"])],
                         ["theme", "note"])
        p = H.patcher(s, oid, {"annotations": [{"role": "statut", "valeur": "ok"}],
                               "provenance": {"source_test": True},
                               "raison": "test"})
        self.assertTrue(p["ok"])
        obj2 = s.lire(oid)["objet"]
        self.assertEqual(obj2["sha256"], avant["sha256"])
        self.assertEqual(obj2["corps"], avant["corps"])
        self.assertTrue(obj2["provenance"]["source_test"])
        self.assertEqual(obj2["provenance"]["operateur"], avant["provenance"]["operateur"])
        self.assertEqual(len(obj2["provenance"]["journal"]), 1)
        self.assertEqual([x["role"] for x in H._records(obj2["annotation"])],
                         ["theme", "note", "statut"])
        self.assertEqual(H.requeter(s, {"role": "statut", "valeur": "ok"})["n"], 1)
        for bad_id in ["inconnu", None, 3]:
            with self.assertRaises(Refus) as c:
                H.annoter(s, bad_id, "x")
            self.assertEqual(c.exception.code, "OBJET_INCONNU")
        for bad_ann in [{}, [], "", {"role": ""}, {"role": "a", "x": 1},
                        {"role": "a", "valeur": float("nan")}]:
            with self.assertRaises(Refus) as c:
                H.annoter(s, oid, bad_ann)
            self.assertEqual(c.exception.code, "ANNOTATION_INVALIDE", bad_ann)
        for bad_patch in [None, {}, {"x": 1}, {"raison": "seule"},
                          {"provenance": []}, {"annotations": []}]:
            with self.assertRaises(Refus) as c:
                H.patcher(s, oid, bad_patch)
            self.assertEqual(c.exception.code, "PATCH_INVALIDE", bad_patch)
        self.assertEqual(H.requeter(s, {"role": "statut"})["n"], 1)
        v = H.versionner(s)
        self.assertTrue(v["ok"])
        self.assertEqual(v["version"], s.version)
        with self.assertRaises(Refus) as c:
            H.versionner(s, {"schema": "drave.dictionnaire"})
        self.assertEqual(c.exception.code, "DICTIONNAIRE_INVALIDE")
        # promotion : dragon présent dans 2 contenus, annotation préservée
        s2 = Socle()
        s2.enregistrer("Le dragon dort.", langue="fr")
        s2.enregistrer("Le dragon mange.", langue="fr")
        oid2 = s2.objets()[0]["id"]
        H.annoter(s2, oid2, {"role": "theme", "valeur": "dragon"})
        v_avant = s2.version
        fait = {"porte": True, "controle_negatif": {"temoin": "hash", "attendu": "refus"}}
        p2 = H.promouvoir(s2, "dragon", fait)
        self.assertTrue(p2["ok"])
        self.assertNotEqual(p2["version"], v_avant)
        self.assertEqual(s2.version, p2["version"])
        anns = [r for o in s2.objets() for r in H._records(o["annotation"])]
        self.assertTrue(any(r["role"] == "theme" and r["valeur"] == "dragon" for r in anns))
        self.assertTrue(all("promotion" in o["provenance"] for o in s2.objets()))
        with self.assertRaises(Refus) as c:
            H.promouvoir(s2, "dragon", fait)
        self.assertIn(c.exception.code, ("DEJA_PRESENT", "CANDIDAT_INCONNU"))
        with self.assertRaises(Refus) as c:
            H.promouvoir(s2, "zzz", fait)
        self.assertEqual(c.exception.code, "CANDIDAT_INCONNU")

    def test_projection_6_formats_fidele(self):
        s = _socle()
        oid = s.objets()[0]["id"]
        H.annoter(s, oid, {"role": "theme", "valeur": "chat"})
        ref = F.formats_ids()
        self.assertEqual(len(ref), 6)
        r = H.projeter(s, [oid])
        self.assertTrue(r["ok"])
        self.assertEqual(r["formats"], sorted(ref))
        self.assertEqual(r["n"], 6)
        self.assertEqual(len(r["projections"]), 6)
        texte = s.decoder(oid)["texte"]
        for p in r["projections"]:
            self.assertTrue(p["fidele"], p["format"])
            self.assertIn(p["format"], ref)
            self.assertEqual(p["id"], oid)
            relu = F.lire(p["surface"], p["format"])
            self.assertTrue(relu["ok"])
            self.assertEqual(relu["corps"]["titre"], texte)
            self.assertEqual(p["annotation"], s.lire(oid)["objet"]["annotation"])
            self.assertEqual(p["provenance"], s.lire(oid)["objet"]["provenance"])
            self.assertGreater(p["octets"], 0)
        r2 = H.projeter(s, [oid], formats=[ref[0], ref[-1]])
        self.assertEqual(r2["n"], 2)
        with self.assertRaises(Refus) as c:
            H.projeter(s, [oid], formats=["inconnu"])
        self.assertEqual(c.exception.code, "FORMAT_INCONNU")
        with self.assertRaises(Refus) as c:
            H.projeter(s, ["inconnu"])
        self.assertEqual(c.exception.code, "OBJET_INCONNU")
        with self.assertRaises(Refus) as c:
            H.projeter(s, "pas-une-liste")
        self.assertEqual(c.exception.code, "PROJECTION_INVALIDE")

    def test_export_import_ontowave_et_dedup(self):
        s = _socle()
        oid = s.objets()[0]["id"]
        H.annoter(s, oid, {"role": "theme", "valeur": "chat"})
        H.patcher(s, oid, {"provenance": {"marque": "c5b"}, "raison": "export"})
        avant = s.objets()
        with tempfile.TemporaryDirectory() as d:
            dest = pathlib.Path(d) / "export"
            r = H.exporter_importer(s, dest)
            self.assertTrue(r["ok"])
            self.assertTrue(r["fidele"])
            self.assertEqual(r["nb_objets"], len(avant))
            self.assertGreater(r["octets_apres"], 0)
            self.assertIsInstance(r["octets_avant"], int)
            self.assertIn("compression", r)
            imp = {o["id"]: o for o in avant}
            for o in r["objets"]:
                self.assertEqual(o["id"], imp[o["id"]]["id"])
                self.assertEqual(o["sha256"], imp[o["id"]]["sha256"])
                self.assertEqual(o["annotation"], imp[o["id"]]["annotation"])
                self.assertEqual(o["provenance"], imp[o["id"]]["provenance"])
            # dédup par contenu : même contenu => même hash, un seul fichier objet
            self.assertEqual(s.enregistrer("Le chat dort.", langue="fr")["objet"]["id"], oid)
            self.assertEqual(len(s.objets()), len(avant))
            self.assertGreaterEqual(r["fichiers"], 2 + len(avant))
        v = H.vue_neutre(s)
        self.assertTrue(v["ok"])
        self.assertTrue(v["vue"]["schema"] == "drave.vue_ontowave")
        self.assertEqual(v["nb_noeuds"], len(v["vue"]["noeuds"]))
        self.assertEqual(v["empreinte"], v["vue"]["meta"]["empreinte"])
        with self.assertRaises(Refus) as c:
            H.exporter_importer(object(), "/tmp/x")  # type: ignore[arg-type]
        self.assertEqual(c.exception.code, "INDEX_INVALIDE")
        self.assertIn("vue", v)

    def test_fuse_parcours_reel_ou_refus_nomme(self):
        s = _socle()
        oid = _id_de(s, "Le chat dort.")
        H.annoter(s, oid, {"role": "theme", "valeur": "chat"})
        # refus nommé forcé (libfuse3 explicite absente) : pas de crash/hang
        absent = pathlib.Path(tempfile.gettempdir()) / "libfuse3-c5c-absente.so"
        bad = H.parcours_fuse(s, libfuse=str(absent))
        self.assertFalse(bad["ok"])
        self.assertFalse(bad["monte"])
        self.assertEqual(bad["code"], "FUSE_INDISPONIBLE")
        self.assertEqual(bad["refus"]["code"], "FUSE_INDISPONIBLE")
        r = H.parcours_fuse(s, timeout=5.0)
        if not r.get("ok"):
            self.assertFalse(r["monte"])
            self.assertIn(r["code"], ("FUSE_INDISPONIBLE", "FUSE_NON_SUPPORTE"))
            self.assertEqual(r["refus"]["code"], r["code"])
            self.skipTest(f"FUSE indisponible : {r['code']} — {r['preuve']}")
        self.assertTrue(r["monte"])
        self.assertTrue(r["fidele"])
        self.assertEqual(r["objets_lus"], len(s.objets()))
        self.assertGreaterEqual(r["objets_lus"], 1)
        self.assertGreaterEqual(r["fichiers_lus"], 1 + 4)
        self.assertTrue(r["demontage"]["ok"])
        self.assertFalse(r["demontage"]["residuel"])
        self.assertTrue(r["negatifs"]["ecriture_refusee"])
        self.assertTrue(r["negatifs"]["objet_inconnu_refuse"])
        self.assertTrue(r["temp_supprime"])
        self.assertFalse(pathlib.Path(r["point_montage"]).exists())
        self.assertLess(r["temps_montage_ms"], 2000.0)
        for d in r["objets"]:
            for cle in ("hash", "corps", "texte", "annotation", "provenance"):
                self.assertTrue(d[cle], (d["id"], cle))
        with tempfile.TemporaryDirectory() as td:
            point = pathlib.Path(td) / "mnt"
            point.mkdir()
            r2 = H.parcours_fuse(s, point, timeout=5.0)
            self.assertTrue(r2["ok"])
            self.assertTrue(r2["demontage"]["ok"])
            self.assertFalse(r2["demontage"]["residuel"])
            self.assertFalse(os.path.ismount(str(point)))
            self.assertTrue(point.is_dir())

    def test_persistance_verrou_concurrence_sans_perte(self):
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "socle.jsonl"
            s = Socle(chemin=p)
            for t in TEXTES:
                s.enregistrer(t, langue="fr")
            oid = s.objets()[0]["id"]
            with H._verrou_persistance(s) as lock_path:
                self.assertEqual(lock_path.name, p.name + H.VERROU_SUFFIXE)
                self.assertEqual(stat.S_IMODE(lock_path.stat().st_mode), 0o600)
                fd = os.open(lock_path, os.O_RDWR)
                try:
                    with self.assertRaises(BlockingIOError):
                        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                finally:
                    os.close(fd)
            fd = os.open(lock_path, os.O_RDWR)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)
            H.annoter(s, oid, {"role": "init", "valeur": "x"})
            H.patcher(s, oid, {"provenance": {"v": "c5c"}, "raison": "test"})
            H.versionner(s)
            self.assertEqual(stat.S_IMODE(p.stat().st_mode), 0o600)
            fd = os.open(lock_path, os.O_RDWR)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)
            v = H._mesurer_verrou()
            self.assertEqual(v["mode_sidecar"], "0o600")
            self.assertEqual(v["mode_socle"], "0o600")
            self.assertTrue(v["verrou_relache"])
            self.assertEqual(v["concurrence_2_processus"]["annotations_attendues"], 6)
            self.assertEqual(v["concurrence_2_processus"]["annotations_presentes"], 6)
            self.assertTrue(v["concurrence_2_processus"]["sans_perte"])
            self.assertTrue(v["concurrence_2_processus"]["rc_ok"])
            # promotion persistante : verrou relâché et fichier 0600
            p2 = pathlib.Path(td) / "socle2.jsonl"
            s2 = Socle(chemin=p2)
            s2.enregistrer("Le dragon dort.", langue="fr")
            s2.enregistrer("Le dragon mange.", langue="fr")
            oid2 = s2.objets()[0]["id"]
            H.annoter(s2, oid2, {"role": "theme", "valeur": "dragon"})
            fait = {"porte": True, "controle_negatif": {"temoin": "hash", "attendu": "refus"}}
            rp = H.promouvoir(s2, "dragon", fait)
            self.assertTrue(rp["ok"])
            self.assertEqual(stat.S_IMODE(p2.stat().st_mode), 0o600)
            lock2 = p2.parent / (p2.name + H.VERROU_SUFFIXE)
            fd = os.open(lock2, os.O_RDWR | os.O_CREAT, 0o600)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)

    def test_duree_totale(self):
        t0 = time.perf_counter()
        s = _socle()
        idx = H.construire_index(s)
        H.verifier_index(s, idx)
        H.requeter(s, {"texte": "chat"})
        self.assertLess(time.perf_counter() - t0, 2.0)


if __name__ == "__main__":
    unittest.main()
