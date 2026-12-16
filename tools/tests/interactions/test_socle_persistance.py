#!/usr/bin/env python3
"""test_socle_persistance.py — A14 : persistance JSONL durable du socle sémantique.

Vérifie : roundtrip persistant exact (objets/lire/decoder/candidats), déduplication sans
duplication de ligne, mode 0600 + création du répertoire, append concurrent depuis deux
processus sans perte ni doublon, et refus nommé `SOCLE_CORROMPU` d'un fichier corrompu.
"""
from __future__ import annotations

import json
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


class TestSoclePersistance(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_socle_persistance_")
        self.tmp = pathlib.Path(self._tmp.name)
        self.chemin = self.tmp / "socle.jsonl"

    def tearDown(self):
        self._tmp.cleanup()

    @staticmethod
    def _lignes(chemin: pathlib.Path) -> list[str]:
        return [l for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]

    def test_roundtrip_persistant(self):
        textes = ("Le chat dort.", "Le dragon dort.", "Le chien mange la souris.")
        s1 = S.Socle(chemin=self.chemin)
        for t in textes:
            r = s1.enregistrer(t, langue="fr")
            self.assertTrue(r["ok"], r)
            self.assertTrue(r["cout"]["nouveau"])
        self.assertTrue(self.chemin.exists())
        # nouveau Socle(chemin) : les objets, lire, decoder et candidats sont exacts
        s2 = S.Socle(chemin=self.chemin)
        self.assertEqual(s2.objets(), s1.objets())
        for t in textes:
            obj = s1.encoder(t, langue="fr")
            self.assertEqual(s2.lire(obj["id"])["objet"], obj)
            d = s2.decoder(obj["id"])
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"], t)
            d2 = s2.decoder(s2.lire(obj["id"])["objet"])
            self.assertTrue(d2["ok"], d2)
            self.assertEqual(d2["texte"], t)
        self.assertEqual(s2.candidats()["candidats"], s1.candidats()["candidats"])
        self.assertEqual(s2.candidats()["n"], s1.candidats()["n"])

    def test_doublon_sans_duplication_de_ligne(self):
        s1 = S.Socle(chemin=self.chemin)
        r1 = s1.enregistrer("Le dragon dort.", langue="fr")
        self.assertTrue(r1["ok"])
        self.assertTrue(r1["cout"]["nouveau"])
        octets = self.chemin.read_bytes()
        # même instance : pas de réécriture
        r2 = s1.enregistrer("Le dragon dort.", langue="fr")
        self.assertTrue(r2["ok"])
        self.assertFalse(r2["cout"]["nouveau"])
        self.assertEqual(r2["objet"]["id"], r1["objet"]["id"])
        self.assertEqual(self.chemin.read_bytes(), octets)
        # autre instance sur le même fichier : pas de nouvelle ligne
        s2 = S.Socle(chemin=self.chemin)
        r3 = s2.enregistrer("Le dragon dort.", langue="fr")
        self.assertTrue(r3["ok"])
        self.assertFalse(r3["cout"]["nouveau"])
        self.assertEqual(self.chemin.read_bytes(), octets)
        lignes = self._lignes(self.chemin)
        self.assertEqual(len(lignes), 1)
        self.assertEqual(json.loads(lignes[0])["id"], r1["objet"]["id"])

    def test_mode_0600_et_repertoire_cree(self):
        chemin = self.tmp / "sous" / "repertoire" / "socle.jsonl"
        self.assertFalse(chemin.parent.exists())
        r = S.Socle(chemin=chemin).enregistrer("Le chat dort.")
        self.assertTrue(r["ok"], r)
        self.assertTrue(chemin.is_file())
        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
        # un fichier existant aux permissions larges est resserré à 0600
        large = self.tmp / "large.jsonl"
        large.write_text("", encoding="utf-8")
        large.chmod(0o644)
        r2 = S.Socle(chemin=large).enregistrer("Le chat dort.")
        self.assertTrue(r2["ok"], r2)
        self.assertEqual(stat.S_IMODE(large.stat().st_mode), 0o600)

    def test_append_concurrent_deux_processus(self):
        communs = ("Le dragon dort.", "Le chat dort.")
        uniques = {p: tuple(f"Le chat mange {p}{i}." for i in range(15)) for p in ("a", "b")}
        code = (
            "import sys\n"
            f"sys.path.insert(0, {str(RACINE)!r})\n"
            "from tools.interactions.socle import Socle\n"
            "chemin, prefixe = sys.argv[1], sys.argv[2]\n"
            "s = Socle(chemin=chemin)\n"
            "for t in ('Le dragon dort.', 'Le chat dort.'):\n"
            "    r = s.enregistrer(t, langue='fr')\n"
            "    assert r['ok'], r\n"
            "for i in range(15):\n"
            "    r = s.enregistrer(f'Le chat mange {prefixe}{i}.', langue='fr')\n"
            "    assert r['ok'], r\n"
        )
        procs = [
            subprocess.Popen([sys.executable, "-c", code, str(self.chemin), p],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            for p in ("a", "b")
        ]
        for proc in procs:
            _out, err = proc.communicate(timeout=15)
            self.assertEqual(proc.returncode, 0, err)
        attendus = {t: S.Socle().encoder(t, langue="fr")["id"]
                    for t in list(communs) + list(uniques["a"]) + list(uniques["b"])}
        ids_attendus = set(attendus.values())
        self.assertEqual(len(ids_attendus), len(attendus))
        recharge = S.Socle(chemin=self.chemin)
        objets = recharge.objets()
        ids = [o["id"] for o in objets]
        self.assertEqual(len(ids), len(set(ids)))  # aucun doublon d'id
        self.assertEqual(set(ids), ids_attendus)  # aucune perte
        lignes = self._lignes(self.chemin)
        self.assertEqual(len(lignes), len(ids_attendus))  # aucune ligne dupliquée
        for ligne in lignes:
            oid = json.loads(ligne)["id"]
            self.assertIn(oid, ids_attendus)
        for t, oid in attendus.items():
            d = recharge.decoder(oid)
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"], t)

    def test_refus_fichier_corrompu(self):
        # JSON invalide
        self.chemin.write_text('{"id": "x"}\n{ceci n\'est pas du json\n', encoding="utf-8")
        with self.assertRaises(Refus) as ctx:
            S.Socle(chemin=self.chemin)
        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
        # objet JSON sans id textuel
        self.chemin.write_text('{"schema": "drave.objet"}\n', encoding="utf-8")
        with self.assertRaises(Refus) as ctx:
            S.Socle(chemin=self.chemin)
        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
        # UTF-8 invalide
        self.chemin.write_bytes(b"\xff\xfe\n")
        with self.assertRaises(Refus) as ctx:
            S.Socle(chemin=self.chemin)
        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
        # un Socle déjà chargé refuse d'ajouter à un fichier devenu corrompu (sans écrire)
        bon = self.tmp / "bon.jsonl"
        socle = S.Socle(chemin=bon)
        self.assertTrue(socle.enregistrer("Le chat dort.")["ok"])
        with bon.open("a", encoding="utf-8") as f:
            f.write("{corrompu\n")
        avant = bon.read_bytes()
        r = socle.enregistrer("Le chien dort.")
        self.assertFalse(r["ok"])
        self.assertEqual(r["refus"]["code"], "SOCLE_CORROMPU")
        self.assertEqual(bon.read_bytes(), avant)


if __name__ == "__main__":
    unittest.main(verbosity=2)
