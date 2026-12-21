#!/usr/bin/env python3
"""test_fr_rsn.py — le modèle linguistique fr-RSN en logique floue (CPU).

Verrouille :
  1. les primitives floues (trapèze, t-norme produit, t-conorme max, défuzzification) ;
  2. les couches universelles structure + style, sans lexique français, y compris sur
     un texte anglais (portabilité) et sur des formes types vers / dialogue / Markdown ;
  3. l'analyse d'un document complet français → RSN v0 valide (corps exact, annotation
     floue standard, structure/style/linguistique en annotation, autorité `rsn_codec`) ;
  4. l'aller-retour `fr → RSN → fr` exact en mode complet, et les ablations
     `sans_style`, `sans_structure`, `semantique` (sans formes lexicales) ;
  5. la table de réalisation apprise hors banc et sa sérialisation refusable ;
  6. les contrôles négatifs (source mélangée, sortie vide, copie source) et les refus
     nommés ;
  7. le déterminisme, la non-fuite des flottants dans le corps et la sonde de style.
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import rsn_codec  # noqa: E402

UDHR = RACINE / "data/udhr/_fra.txt"


class TestFrRSN(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.texte = UDHR.read_text(encoding="utf-8")
        cls.doc = fr_rsn.analyser_fr(cls.texte)
        cls.table = fr_rsn.construire_table_realisation(
            "Le chat dort. La maison est grande. Les droits et la liberté sont proclamés.\n"
        )

    # ------------------------------------------------------------------ flou

    def test_primitives_floues(self):
        self.assertEqual(fr_rsn.appartenance(-1, 0, 10, 45, 65), 0.0)
        self.assertEqual(fr_rsn.appartenance(10, 0, 10, 45, 65), 1.0)
        self.assertEqual(fr_rsn.appartenance(45, 0, 10, 45, 65), 1.0)
        self.assertAlmostEqual(fr_rsn.appartenance(55, 0, 10, 45, 65), 0.5)
        self.assertEqual(fr_rsn.appartenance(70, 0, 10, 45, 65), 0.0)
        self.assertEqual(fr_rsn.appartenance(3, 0, 0, 10, 10), 1.0)
        self.assertAlmostEqual(fr_rsn.tn_produit(0.5, 0.8), 0.4)
        self.assertEqual(fr_rsn.tc_max(0.5, 0.8), 0.8)
        self.assertEqual(fr_rsn.defuzzifier_max({"a": 0.5, "b": 0.5}, ("b", "a")), "b")
        self.assertEqual(fr_rsn.defuzzifier_max({"a": 0.2, "b": 0.7}, ("a", "b")), "b")

    # ------------------------------------------------------------------ couches universelles

    def test_structure_style_universels(self):
        poeme = (
            "Les mots légers\n"
            "Dansent au vent\n"
            "Sur les sentiers\n"
            "Du vieux printemps\n"
        )
        u = fr_rsn.analyser_structure_style(poeme)
        self.assertTrue(any(b["type"] == "vers" for b in u["structure"]["blocs"]))
        self.assertGreater(u["style"]["degres"]["vers"], 0.5)

        theatre = (
            "MERCUTIO.--Bonjour, ami.\n"
            "ROMÉO.--Salut à toi.\n"
            "MERCUTIO.--Viens, partons.\n"
            "ROMÉO.--Allons-y.\n"
        )
        ut = fr_rsn.analyser_structure_style(theatre)
        self.assertTrue(any(b["type"] == "dialogue" for b in ut["structure"]["blocs"]))
        self.assertGreater(ut["style"]["degres"]["dialogue"], 0.5)

        markdown = (
            "# Titre\n\n"
            "Un paragraphe de prose.\n\n"
            "- un\n- deux\n\n"
            "| a | b |\n|---|---|\n| 1 | 2 |\n\n"
            "```python\nx = 1\n```\n"
        )
        um = fr_rsn.analyser_structure_style(markdown)
        types = {b["type"] for b in um["structure"]["blocs"]}
        self.assertTrue({"titre", "liste", "tableau", "code"} <= types, types)
        self.assertGreater(um["style"]["degres"]["technique"], 0.5)
        for deg in um["style"]["degres"].values():
            self.assertGreaterEqual(deg, 0.0)
            self.assertLessEqual(deg, 1.0)

    def test_portabilite_anglais_sans_pack_francais(self):
        anglais = (
            "CAPULET.\n"
            "And too soon marr'd are those so early made.\n"
            "The earth hath swallowed all my hopes but she,\n"
            "\n"
            "[_Exeunt Capulet and Paris._]\n"
        )
        u = fr_rsn.analyser_structure_style(anglais)
        self.assertGreater(u["style"]["degres"]["dialogue"], 0.4)
        self.assertEqual(u["features"]["lignes"], 5)
        self.assertTrue(u["structure"]["blocs"])

    # ------------------------------------------------------------------ analyse RSN

    def test_analyse_udhr_rsn_valide(self):
        doc = self.doc
        self.assertEqual(rsn_codec.verifier(doc), [])
        self.assertEqual(set(doc), {"format", "version", "corps", "annotation",
                                    "identites", "sha256"})
        self.assertEqual(doc["format"], "RSN")
        self.assertEqual(doc["version"], 0)
        corps, ann = doc["corps"], doc["annotation"]
        self.assertEqual(len(corps["ordre"]), len(corps["niveaux"]))
        self.assertEqual(len(corps["ordre"]), len(ann["linguistique"]["unites"]))
        self.assertEqual(len(corps["ordre"]), 1746)
        self.assertTrue(set(corps["atomes"]) <= set(fr_rsn.ATOMES))
        self.assertEqual(sum(corps["atomes"].values()),
                         sum(1 for s in corps["ordre"] if s != "·"))
        for a, n in corps["atomes"].items():
            self.assertEqual(corps["ordre"].count(a), n)
        self.assertEqual(ann["langue"], "fra")
        self.assertEqual(ann["modele"], fr_rsn.VERSION_MODELE)
        self.assertEqual(set(ann["degres"]), set(fr_rsn.ATOMES))
        self.assertAlmostEqual(sum(ann["degres"].values()), 1.0, places=5)
        self.assertAlmostEqual(ann["couverture"] + ann["inconnu"], 1.0, places=4)
        self.assertGreater(ann["couverture"], 0.73)
        self.assertLess(ann["couverture"], 0.78)
        self.assertIsNotNone(ann["confiance"])
        self.assertTrue(0.0 <= ann["confiance"] <= 1.0)
        self.assertEqual(set(ann["statut_l3"]), set(fr_rsn.ATOMES))
        self.assertTrue(set(ann["statut_l3"].values()) <= {"vrai", "inconnu", "faux"})
        self.assertEqual(len(ann["structure"]["blocs"]), 30)
        self.assertTrue(all(b["type"] == "paragraphe" for b in ann["structure"]["blocs"]))
        self.assertEqual(ann["structure"]["lignes"][0]["fin"], "\n")
        self.assertEqual(ann["style"]["traits"]["apostrophe"], "’")
        self.assertEqual(ann["style"]["traits"]["indentation_unite"], "")
        self.assertEqual(ann["modele"], "fr-rsn/1")
        self.assertEqual(ann["ponctuation"]["version"], 0)
        self.assertEqual(ann["morphosyntaxe"]["version"], 0)
        self.assertEqual(len(ann["ponctuation"]["jetons"]), 160)
        self.assertGreater(len(ann["morphosyntaxe"]["ferme"]), 0)
        self.assertGreater(len(ann["morphosyntaxe"]["traits"]), 0)
        self.assertTrue(all("f" in r and isinstance(r["i"], int)
                            for r in ann["ponctuation"]["jetons"]))
        self.assertTrue(all("f" in r and isinstance(r["i"], int)
                            for r in ann["morphosyntaxe"]["ferme"]))

    def test_annotation_floue_et_inconnu(self):
        vide = fr_rsn.analyser_fr("")
        self.assertEqual(rsn_codec.verifier(vide), [])
        self.assertEqual(vide["annotation"]["inconnu"], 1.0)
        self.assertEqual(vide["annotation"]["couverture"], 0.0)
        self.assertIsNone(vide["annotation"]["confiance"])
        self.assertEqual(set(vide["annotation"]["statut_l3"].values()), {"inconnu"})
        self.assertEqual(fr_rsn.realiser_fr(vide, "complet"), "")
        inconnu = fr_rsn.analyser_fr("zorglub xanadu qwerty blorft")
        self.assertEqual(inconnu["annotation"]["couverture"], 0.0)
        self.assertEqual(inconnu["annotation"]["inconnu"], 1.0)
        self.assertEqual(set(inconnu["annotation"]["statut_l3"].values()), {"inconnu"})

    # ------------------------------------------------------------------ aller-retour et ablations

    def test_aller_retour_complet_exact(self):
        out = fr_rsn.realiser_fr(self.doc, "complet")
        self.assertEqual(out, self.texte)
        doc2 = fr_rsn.analyser_fr(out)
        self.assertEqual(doc2, self.doc)
        m = fr_rsn.mesurer_rejeu(self.texte, out, self.doc, doc2)
        self.assertEqual(m["chrf"], 100.0)
        self.assertTrue(m["texte_exact"])
        self.assertEqual(m["lignes_exactes"], 1.0)
        self.assertTrue(m["structure_lignes_identique"])
        self.assertTrue(m["blocs_signature_identique"])
        self.assertTrue(m["hash_identique"])
        self.assertEqual(m["accord_atomes"], 1.0)
        self.assertEqual(m["style_ecart_max"], 0.0)
        self.assertTrue(m["traits_style_identiques"])

    def test_ablations_style_structure(self):
        out_style = fr_rsn.realiser_fr(self.doc, "sans_style")
        self.assertNotEqual(out_style, self.texte)
        doc_style = fr_rsn.analyser_fr(out_style)
        m_style = fr_rsn.mesurer_rejeu(self.texte, out_style, self.doc, doc_style)
        self.assertLess(m_style["chrf"], 100.0)
        self.assertGreater(m_style["chrf"], 90.0)
        self.assertFalse(m_style["traits_style_identiques"])
        self.assertTrue(m_style["hash_identique"])
        self.assertTrue(m_style["corps_identique"])

        out_struct = fr_rsn.realiser_fr(self.doc, "sans_structure")
        self.assertNotIn("\n", out_struct)
        doc_struct = fr_rsn.analyser_fr(out_struct)
        m_struct = fr_rsn.mesurer_rejeu(self.texte, out_struct, self.doc, doc_struct)
        self.assertFalse(m_struct["structure_lignes_identique"])
        self.assertFalse(m_struct["blocs_signature_identique"])
        self.assertEqual(m_struct["lignes_exactes"], 0.0)
        self.assertLess(m_struct["chrf"], 100.0)

    def test_style_et_indentation_reversible(self):
        texte = ("  « Bonjour », dit-elle.\n\n"
                 "  L’homme répondit : « Oui ! »\n")
        doc = fr_rsn.analyser_fr(texte)
        self.assertEqual(fr_rsn.realiser_fr(doc, "complet"), texte)
        self.assertEqual(doc["annotation"]["style"]["traits"]["apostrophe"], "’")
        self.assertEqual(doc["annotation"]["style"]["traits"]["guillemets"],
                         {"ouvrant": "«", "fermant": "»"})
        self.assertEqual(doc["annotation"]["style"]["traits"]["indentation_unite"], "  ")
        sans = fr_rsn.realiser_fr(doc, "sans_style")
        self.assertNotEqual(sans, texte)
        self.assertNotIn("«", sans)
        self.assertIn("'", sans)
        self.assertTrue(sans.startswith('"'))  # indentation perdue, guillemets majoritaires neutralisés

    def test_mode_semantique_sans_formes_lexicales(self):
        doc = copy.deepcopy(self.doc)
        ann = doc["annotation"]
        # Les modes sémantiques ne doivent PAS lire les formes lexicales : on les retire.
        del ann["linguistique"]
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(doc, "complet")
        self.assertEqual(cm.exception.code, "FR_RSN_LINGUISTIQUE")
        sem = fr_rsn.realiser_fr(doc, "semantique", table=self.table)
        sem_nu = fr_rsn.realiser_fr(doc, "semantique_nu", table=self.table)
        self.assertTrue(sem and sem_nu)
        self.assertNotEqual(sem, self.texte)
        doc_sem = fr_rsn.analyser_fr(sem)
        doc_nu = fr_rsn.analyser_fr(sem_nu)
        m = fr_rsn.mesurer_rejeu(self.texte, sem, self.doc, doc_sem)
        m_nu = fr_rsn.mesurer_rejeu(self.texte, sem_nu, self.doc, doc_nu)
        self.assertTrue(m["structure_lignes_identique"])
        self.assertTrue(m_nu["structure_lignes_identique"])
        self.assertGreater(m["accord_atomes"], 0.95)
        self.assertGreater(m["chrf"], m_nu["chrf"])
        self.assertLess(m_nu["chrf"], 30.0)
        self.assertFalse(m["texte_exact"])
        self.assertLess(m["chrf"], 70.0)
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(self.doc, "semantique")
        self.assertEqual(cm.exception.code, "FR_RSN_TABLE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(self.doc, "semantique_nu")
        self.assertEqual(cm.exception.code, "FR_RSN_TABLE")

    # ------------------------------------------------------------------ table de réalisation

    def test_table_realisation_serialisable_refusable(self):
        self.assertTrue(self.table)
        for cle, forme in self.table.items():
            self.assertIn(len(cle), (2, 3))
            atome, pos = cle[0], cle[1]
            self.assertTrue(atome == "·" or atome in fr_rsn.ATOMES)
            self.assertTrue(isinstance(pos, str) and pos)
            self.assertTrue(fr_rsn._auto_tokenisable(forme))
        t2 = fr_rsn.construire_table_realisation(
            "Le chat dort. La maison est grande. Les droits et la liberté sont proclamés.\n")
        self.assertEqual(self.table, t2)
        s = fr_rsn.table_serialisable(self.table)
        self.assertTrue(all("|" in k for k in s))
        self.assertTrue(any(k.count("|") == 2 for k in s))
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "table.json"
            fr_rsn._ecrire_json_strict(p, {"schema": "test", "table": s})
            t3 = fr_rsn.charger_table(p)
            self.assertEqual(t3, fr_rsn._normaliser_table(self.table))
            with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
                fr_rsn.charger_table(pathlib.Path(td) / "absent.json")
            self.assertEqual(cm.exception.code, "FR_RSN_TABLE")

    # ------------------------------------------------------------------ refus et contrôles

    def test_refus_nommes(self):
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.analyser_fr(123)
        self.assertEqual(cm.exception.code, "FR_RSN_TEXTE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.analyser_fr("bonjour", langue="en")
        self.assertEqual(cm.exception.code, "FR_RSN_LANGUE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(self.doc, "magique")
        self.assertEqual(cm.exception.code, "FR_RSN_MODE")
        mauvais = copy.deepcopy(self.doc)
        mauvais["sha256"] = "0" * 64
        mauvais["identites"]["hash"] = "0" * 64
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(mauvais, "complet")
        self.assertEqual(cm.exception.code, "FR_RSN_DOC")
        sans_struct = copy.deepcopy(self.doc)
        del sans_struct["annotation"]["structure"]
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(sans_struct, "complet")
        self.assertEqual(cm.exception.code, "FR_RSN_STRUCTURE")
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.realiser_fr(self.doc, "semantique", table=[])
        self.assertEqual(cm.exception.code, "FR_RSN_TABLE")

    def test_controles_negatifs(self):
        mel = fr_rsn._blocs_melanges(self.texte)
        self.assertNotEqual(mel, self.texte)
        doc_mel = fr_rsn.analyser_fr(mel)
        self.assertEqual(rsn_codec.verifier(doc_mel), [])
        self.assertNotEqual(doc_mel["sha256"], self.doc["sha256"])
        self.assertEqual(fr_rsn.realiser_fr(doc_mel, "complet"), mel)
        out_mel = fr_rsn.realiser_fr(doc_mel, "complet")
        m = fr_rsn.mesurer_rejeu(self.texte, out_mel, self.doc, doc_mel)
        self.assertLess(m["lignes_exactes"], 0.2)
        self.assertFalse(m["structure_lignes_identique"])
        self.assertFalse(m["hash_identique"])
        self.assertLess(m["accord_atomes"], 0.8)
        # sortie vide et copie source : bornes du contrôle
        m_vide = fr_rsn.mesurer_rejeu(self.texte, "", self.doc,
                                      fr_rsn.analyser_fr(""))
        self.assertEqual(m_vide["chrf"], 0.0)
        self.assertEqual(m_vide["lignes_exactes"], 0.0)
        self.assertFalse(m_vide["structure_lignes_identique"])
        m_copie = fr_rsn.mesurer_rejeu(self.texte, self.texte, self.doc, self.doc)
        self.assertEqual(m_copie["chrf"], 100.0)
        self.assertTrue(m_copie["texte_exact"])

    # ------------------------------------------------------------------ déterminisme et sonde

    def test_determinisme_et_json_strict(self):
        d1 = fr_rsn.analyser_fr(self.texte)
        d2 = fr_rsn.analyser_fr(self.texte)
        self.assertEqual(d1, d2)
        canon = json.dumps(d1, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        self.assertNotIn("NaN", canon)
        self.assertNotIn("Infinity", canon)
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "r.json"
            fr_rsn._ecrire_json_strict(p, {"doc": d1})
            obj = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(obj["doc"]["identites"], d1["identites"])

    def test_pack_anglais_rsn_et_aller_retour(self):
        texte = (RACINE / "data/udhr/_eng.txt").read_text(encoding="utf-8")
        doc = fr_rsn.analyser_en(texte)
        self.assertEqual(rsn_codec.verifier(doc), [])
        self.assertEqual(doc["annotation"]["langue"], "eng")
        self.assertEqual(doc["annotation"]["modele"], fr_rsn.VERSION_MODELE)
        self.assertGreater(len(doc["corps"]["atomes"]), 0)
        self.assertTrue(doc["annotation"]["ponctuation"]["jetons"])
        self.assertTrue(doc["annotation"]["morphosyntaxe"]["ferme"])
        self.assertEqual(fr_rsn.realiser_fr(doc, "complet"), texte)
        self.assertEqual(fr_rsn.analyser_en(texte), doc)
        self.assertFalse(fr_rsn.realiser_fr(doc, "sans_structure").count("\n") > 5)
        # mode sémantique anglais : table apprise sur un texte minuscule hors UDHR
        table = fr_rsn.construire_table_realisation_en(
            "The cat sleeps on the roof. The children are playing in the garden.\n")
        self.assertTrue(table)
        self.assertTrue(any(k.count("|") == 2 for k in fr_rsn.table_serialisable(table)))
        sem = fr_rsn.realiser_fr(doc, "semantique", table=table)
        sem_nu = fr_rsn.realiser_fr(doc, "semantique_nu", table=table)
        self.assertNotEqual(sem, texte)
        self.assertGreater(fr_rsn.chrf(sem, texte), fr_rsn.chrf(sem_nu, texte))
        m = fr_rsn.mesurer_rejeu(texte, sem, doc, fr_rsn.analyser_en(sem))
        self.assertTrue(m["structure_lignes_identique"])
        self.assertGreater(m["accord_atomes"], 0.95)

    def test_pack_anglais_determinisme_et_traces(self):
        petit = "Don't stop! The cat sleeps; the dogs are running?\nIt's a sunny day.\n"
        d1 = fr_rsn.analyser_en(petit)
        d2 = fr_rsn.analyser_en(petit)
        self.assertEqual(d1, d2)
        self.assertEqual(fr_rsn.realiser_fr(d1, "complet"), petit)
        self.assertEqual(rsn_codec.verifier(d1), [])

    def test_codec_compact_aller_retour_et_taille(self):
        import lzma
        blob = fr_rsn.encoder_compact(self.doc)
        self.assertEqual(fr_rsn.decoder_compact(blob), self.doc)
        self.assertEqual(fr_rsn.encoder_compact(self.doc), blob)
        brut = json.dumps(self.doc, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":")).encode("utf-8")
        self.assertLess(len(blob), len(brut) / 5)
        self.assertEqual(fr_rsn.rsn_codec.verifier(fr_rsn.decoder_compact(blob)), [])
        # refus nommés : magie, version, empreinte, flux, tronqué
        cas = [
            ("magie", lambda b: b"X" + b[1:], "FR_RSN_COMPACT_MAGIC"),
            ("version", lambda b: b[:7] + bytes([99]) + b[8:], "FR_RSN_COMPACT_VERSION"),
            ("empreinte", lambda b: b[:fr_rsn.ENTETE_COMPACT - 1]
             + bytes([b[fr_rsn.ENTETE_COMPACT - 1] ^ 1]) + b[fr_rsn.ENTETE_COMPACT:],
             "FR_RSN_COMPACT_SHA256"),
            ("charge", lambda b: b[:-1] + bytes([b[-1] ^ 1]), "FR_RSN_COMPACT_LZMA"),
            ("tronque", lambda b: b[:10], "FR_RSN_COMPACT_MAGIC"),
        ]
        for nom, modif, attendu in cas:
            with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
                fr_rsn.decoder_compact(modif(blob))
            self.assertEqual(cm.exception.code, attendu, nom)
        # JSON valide avec empreinte recalculée mais RSN invalide → refus FR_RSN_DOC
        faux = b'{"format":"RSN","version":0}'
        faux_blob = (fr_rsn.MAGIE_COMPACT + bytes([fr_rsn.VERSION_COMPACT])
                     + __import__("hashlib").sha256(faux).digest()
                     + lzma.compress(faux, preset=6))
        with self.assertRaises(fr_rsn.RefusFrRSN) as cm:
            fr_rsn.decoder_compact(faux_blob)
        self.assertEqual(cm.exception.code, "FR_RSN_DOC")

    def test_sonde_style_et_controle(self):
        chunks = [("a", "Les mots légers\nDansent au vent\nSur les sentiers\nDu printemps\n"),
                  ("a", "Un autre poème\nCourt et régulier\nSans ponctuation\nSur la colline\n"),
                  ("b", "# Titre\n\n- un\n- deux\n\n| x | y |\n|---|---|\n| 1 | 2 |\n"),
                  ("b", "## Section\n\nUn paragraphe **technique** avec `code`.\n\n```\nx = 1\n```\n")]
        r1 = fr_rsn.sonde_style(chunks, permutations=20, graine=7)
        r2 = fr_rsn.sonde_style(chunks, permutations=20, graine=7)
        self.assertEqual(r1, r2)
        self.assertEqual(r1["chunks"], 4)
        self.assertGreaterEqual(r1["justesse"], 0.0)
        self.assertLessEqual(r1["justesse"], 1.0)
        self.assertGreaterEqual(r1["p"], 0.0)
        self.assertLessEqual(r1["p"], 1.0)
        self.assertEqual(r1["chance"], 0.5)


if __name__ == "__main__":
    unittest.main()
