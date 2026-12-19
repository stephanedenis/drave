"""Tests rapides du banc ring P1 (DRVF / liste-h, 4 workers + hôte).

Couvre :
  * charge réelle work/flux-a6.2/test.drvf (SHA, dimensions, codec réel) ;
  * chemin nominal 5 hops bit-exact, CRC32, TTL, compteurs, routage multi-hop ;
  * déterminisme (deux générations) et rejeu identique ;
  * contrôles négatifs nommés : lien coupé, CRC/version, TTL=0/expiré,
    destination inconnue, doublon, réordonnancement, codec/profil/type inconnus ;
  * porte --porte code 0 et JSON strict allow_nan=False.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import tools.ring_p1_sim as sim  # noqa: E402

SHA_TEST_DRVF = "5824b19645cf6cb3186ca665566bd72f793e695358af7bc02715b5542a215554"


class TestRingP1Sim(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = sim.simuler(sim.CHARGE_DEFAUT)
        cls.negatifs = cls.res["controles_negatifs"]

    def test_charge_reelle_et_codec(self):
        ch = self.res["charge"]
        self.assertEqual(ch["chemin"], "work/flux-a6.2/test.drvf")
        self.assertEqual(ch["sha256"], SHA_TEST_DRVF)
        self.assertEqual(ch["octets"], 517513)
        self.assertEqual(ch["n_layer"], 24)
        self.assertEqual(ch["hidden"], 896)
        self.assertEqual(ch["n_listes"], 192)
        self.assertEqual(ch["n_actifs"], 171603)
        co = self.res["codec_liste_h"]
        self.assertGreater(co["octets_avant_drvf"],
                           co["octets_apres_liste_h"])
        self.assertGreater(co["compression_vs_drvf"], 2.0)
        self.assertGreater(co["compression_vs_f32"], 2.0)
        self.assertEqual(co["sha256_liste_h"],
                         self.res["ring"]["payload_egress_sha256"])
        self.assertTrue(self.res["invariants"]["decode_egress_egal_reference"])

    def test_chemin_5_hops_bit_exact(self):
        inv = self.res["invariants"]
        self.assertTrue(inv["data_path_bit_exact_5_hops"])
        self.assertTrue(inv["chemin_payload_liste_h_identique"])
        self.assertTrue(inv["crc_verifie_chaque_hop"])
        self.assertTrue(inv["aucun_refus_nominal"])
        self.assertTrue(inv["compteurs_coherents"])
        ri = self.res["ring"]
        self.assertEqual(ri["hops_total"], 5)
        self.assertEqual(ri["trames_livrees"], 5)
        self.assertEqual(ri["trames_transmises"], 0)
        self.assertEqual(ri["refus_nominal"], {})
        self.assertGreaterEqual(ri["crc_verifies"], 5)
        for i in ("1", "2", "3", "4"):
            self.assertEqual(ri["recus_par_noeud"][i], 1)
        self.assertEqual(ri["noeud4_trace_sha256"],
                         ri["noeud4_rejeu_sha256"])

    def test_determinisme_et_rejeu(self):
        de = self.res["determinisme"]
        self.assertTrue(de["meme_sha"])
        self.assertEqual(de["sha_gen1"], de["sha_gen2"])
        self.assertTrue(de["rejeu_identique"])
        self.assertEqual(de["sha_rejeu"], de["sha_gen1"])
        self.assertTrue(de["rejeu_local_identique"])
        self.assertTrue(self.res["invariants"]["deux_generations_meme_sha"])
        self.assertTrue(self.res["invariants"]["rejeu_identique"])

    def test_routage_multihop(self):
        self.assertTrue(self.res["invariants"]["routage_multihop_ok"])

    def test_controles_negatifs_nommes(self):
        attendus = {
            "lien_coupe": "LIEN_COUPE",
            "crc_corrompu": "CRC_INVALIDE",
            "version_inconnue": "VERSION_INCONNUE",
            "ttl_zero": "TTL_EPUISE",
            "ttl_expire_transit": "TTL_EPUISE",
            "destination_inconnue": "DESTINATION_INCONNUE",
            "doublon": "DOULON",
            "reordonnance": "REORDONNANCE",
            "codec_inconnu": "CODEC_INCONNU",
            "profil_inconnu": "PROFIL_INCONNU",
            "type_inconnu": "TYPE_INCONNU",
        }
        for nom, code in attendus.items():
            with self.subTest(controle=nom):
                self.assertIn(nom, self.negatifs)
                n = self.negatifs[nom]
                self.assertTrue(n["ok"], n)
                self.assertEqual(n["refus_observe"], code)
                self.assertGreaterEqual(n["compte"], 1)
        self.assertTrue(self.negatifs["petite_charge_valide"]["ok"])
        self.assertTrue(self.res["invariants"]["controles_negatifs_ok"])

    def test_trame_crc_ttl_forward(self):
        payload = b"donnees"
        octets = sim.encoder_trame(sim.TYPE_DRVF, 0, 1, 42, payload, ttl=8)
        t = sim.decoder_trame(octets)
        self.assertEqual(t.payload, payload)
        self.assertEqual(t.seq, 42)
        self.assertEqual(t.src, 0)
        self.assertEqual(t.dst, 1)
        self.assertEqual(t.type, sim.TYPE_DRVF)
        fwd = sim.decoder_trame(sim.trame_suivante(t))
        self.assertEqual(fwd.ttl, 7)
        self.assertEqual(fwd.hop, 1)
        self.assertEqual(fwd.payload, payload)
        self.assertEqual(fwd.crc, t.crc)
        mauvais = bytearray(octets)
        mauvais[sim.ENTETE.size] ^= 0xFF
        with self.assertRaises(sim.RefusRing) as ctx:
            sim.decoder_trame(bytes(mauvais))
        self.assertEqual(ctx.exception.code, "CRC_INVALIDE")
        with self.assertRaises(sim.RefusRing) as ctx:
            sim.decoder_trame(sim.encoder_trame(
                sim.TYPE_DRVF, 0, 1, 0, payload, version=7))
        self.assertEqual(ctx.exception.code, "VERSION_INCONNUE")
        ttl0 = sim.decoder_trame(sim.encoder_trame(
            sim.TYPE_DRVF, 0, 1, 0, payload, ttl=0))
        with self.assertRaises(sim.RefusRing) as ctx:
            sim.trame_suivante(ttl0)
        self.assertEqual(ctx.exception.code, "TTL_EPUISE")

    def test_lien_coupe_et_porte(self):
        a = sim.Anneau()
        a.couper_lien(0, 1)
        brut, _ = sim._petite_charge_codec()
        with self.assertRaises(sim.RefusRing) as ctx:
            a.envoyer_ingress(sim.encoder_trame(
                sim.TYPE_DRVF, 0, 1, 0, brut))
        self.assertEqual(ctx.exception.code, "LIEN_COUPE")
        self.assertEqual(sim.total_refus(a, "LIEN_COUPE"), 1)
        self.assertTrue(self.res["porte"]["ok"])
        self.assertEqual(self.res["porte"]["code"], 0)
        self.assertEqual(self.res["porte"]["echecs"], [])
        texte = json.dumps(self.res, allow_nan=False)
        self.assertEqual(json.loads(texte)["schema"], "drave.ring-p1-sim")

    def test_cli_porte_code_zero_et_json_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            sortie = pathlib.Path(tmp) / "ring.json"
            p = subprocess.run(
                [sys.executable, str(RACINE / "tools" / "ring_p1_sim.py"),
                 "--porte", "--json", str(sortie)],
                cwd=str(RACINE), capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr + p.stdout)
            donnees = json.loads(sortie.read_text(encoding="utf-8"))
            self.assertTrue(donnees["porte"]["ok"])
            self.assertEqual(donnees["porte"]["code"], 0)
            self.assertTrue(donnees["invariants"]["data_path_bit_exact_5_hops"])
            json.dumps(donnees, allow_nan=False)


if __name__ == "__main__":
    unittest.main()
