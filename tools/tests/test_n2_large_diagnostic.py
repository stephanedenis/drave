#!/usr/bin/env python3
"""test_n2_large_diagnostic.py — tests légers (CPU) du diagnostic N2 large."""
from __future__ import annotations

import hashlib
import json
import math
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.n2_large_diagnostic import (  # noqa: E402
    ModeleNgramme, allouer_quotas, assembler_domaines, construire_sous_corpus,
    echantillonner_domaine, ecrire_json_strict, offsets_fenetres,
    plus_longue_sous_chaine, recouvrement_exact, recouvrement_shingles, sha256_bytes,
    stats_lignes, stats_texte,
)


class TestQuotasEtEchantillonnage(unittest.TestCase):
    def test_quotas_entiers_somment_a_la_cible(self):
        tailles = {"depot": 3_243_167, "litterature": 15_332_927, "wiki": 10_481_766}
        q = allouer_quotas(tailles, 3_244_858)
        self.assertEqual(sum(q.values()), 3_244_858)
        total = sum(tailles.values())
        for nom, t in tailles.items():
            exact = 3_244_858 * t / total
            self.assertIn(q[nom], (math.floor(exact), math.floor(exact) + 1))
        self.assertEqual(q, allouer_quotas(tailles, 3_244_858))

    def test_echantillonnage_deterministe_et_lignes_entieres(self):
        lignes = [f"passage unique numero {i} avec un peu de texte français.\n".encode()
                  for i in range(80)]
        lignes += [b"\n", b"   \n", lignes[3]]  # vides et doublon exact
        segment = b"".join(lignes)
        a, sa = echantillonner_domaine(segment, 1200, "depot", "graine-test")
        b, sb = echantillonner_domaine(segment, 1200, "depot", "graine-test")
        self.assertEqual(a, b)
        self.assertEqual(sa, sb)
        self.assertLessEqual(len(a), 1200)
        self.assertGreater(len(a), 1100)
        self.assertTrue(a.endswith(b"\n"))
        self.assertNotIn(b"\n\n", a)
        self.assertEqual(sa["passages_retenus"], len(a.splitlines()))
        self.assertEqual(len(a.splitlines()), len(set(a.splitlines())))

    def test_assemblage_respecte_les_quotas_par_domaine(self):
        segs = [("depot", b"depot ligne a\n" * 30), ("wiki", b"wiki ligne b\n" * 30)]
        quotas = {"depot": 100, "wiki": 120}
        out, stats = assembler_domaines(segs, quotas, "g")
        self.assertEqual(len(out), sum(s["octets_retenus"] for s in stats))
        self.assertLessEqual(stats[0]["octets_retenus"], 100)
        self.assertLessEqual(stats[1]["octets_retenus"], 120)
        self.assertEqual(out, assembler_domaines(segs, quotas, "g")[0])


class TestMetriqueHorsModele(unittest.TestCase):
    def test_ngramme_sensible_a_l_ordre_et_permutation(self):
        train = ("Le corpus propre sert de référence à la mesure. " * 40).encode()
        m = ModeleNgramme(train, ordre=4, alpha=0.5)
        ce_reel = m.ce_bits(train[:500])
        perm = bytearray(train[:500])
        import random
        random.Random(0).shuffle(perm)
        ce_perm = m.ce_bits(bytes(perm))
        self.assertLess(ce_reel, 2.0)
        self.assertGreater(ce_perm, ce_reel + 2.0)
        e = m.entropies_internes(4)
        self.assertEqual(set(e), {"1", "2", "3", "4"})
        self.assertGreater(e["1"], e["4"])

    def test_offsets_fenetres_dans_les_chunks_et_apparies(self):
        taille = 22 * 8192
        ov = offsets_fenetres(taille, 1024)
        self.assertEqual(len(ov), 128)
        self.assertEqual(len({x["offset"] for x in ov}), 128)
        self.assertGreaterEqual(len({x["chunk"] for x in ov}), 20)
        for x in ov:
            self.assertEqual(x["offset"] // 8192, (x["offset"] + 1023) // 8192)
            self.assertLess(x["offset"] + 1024, taille)
        self.assertEqual(ov, offsets_fenetres(taille, 1024))

    def test_chantillon_lcs_shingles_et_lignes(self):
        a = b"preambule " + b"bloc commun de test 1234567890 " * 4 + b"fin a\n"
        b = b"autre " + b"bloc commun de test 1234567890 " * 4 + b"fin b\n"
        r = recouvrement_shingles(a, b, 32)
        self.assertGreater(r["shingles_uniques_partages"], 0)
        self.assertGreater(r["positions_couvertes_dans_a"], 0)
        lcs = plus_longue_sous_chaine(a, b)
        self.assertGreaterEqual(lcs["longueur"], 32)
        self.assertLessEqual(lcs["longueur"], min(len(a), len(b)))
        la = b"x" * 70 + b"\nidentique\n"
        lb = b"y" * 70 + b"\nidentique\n"
        st = stats_lignes(la, lb)
        self.assertEqual(st["lignes_partagees_exactes"], 1)
        self.assertEqual(st["lignes_partagees_ge_64_octets"], 0)
        ts = stats_texte(a)
        self.assertEqual(ts["octets"], len(a))
        self.assertEqual(len(ts["histogramme_octets"]), 256)


class TestContaminationNegativeEtJson(unittest.TestCase):
    def test_injection_detectee_avant_et_absente_apres(self):
        ref = (b"REFERENCE-UNIQUE-0123456789-abcdefghijklmnopqrstuvwxyz-" * 12)[:700]
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            ev, propre, contamine = d / "eval.txt", d / "propre.txt", d / "contamine.txt"
            ev.write_bytes(ref)
            propre.write_bytes(b"ligne propre\n" * 4)
            contamine.write_bytes(b"ligne propre\n" + ref[64:192] + b"\n")
            avant = recouvrement_exact(contamine, ev, 128, 64, 0)
            apres = recouvrement_exact(propre, ev, 128, 64, 0)
            self.assertGreater(avant["trouvees"], 0)
            self.assertEqual(apres["trouvees"], 0)

    def test_json_strict_refuse_nan(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "ok.json"
            ecrire_json_strict(p, {"a": 1, "b": "é"})
            self.assertEqual(json.loads(p.read_text(encoding="utf-8"))["a"], 1)
            with self.assertRaises(ValueError):
                ecrire_json_strict(pathlib.Path(d) / "nan.json", {"x": float("nan")})


class TestSousCorpusBoutEnBout(unittest.TestCase):
    def test_construire_sur_corpus_synthetique(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            domaines = [
                ("data/corpus_propre/train.txt", b"depot une ligne de texte\n" * 60),
                ("data/corpus_litt_propre/train.txt", b"litterature une autre ligne\n" * 60),
                ("data/wiki_fr/propre/train.txt", b"wiki encore une ligne ici\n" * 60),
            ]
            grand = d / "grand.txt"
            grand.write_bytes(b"".join(seg for _, seg in domaines))
            meta = {"sources": [
                {"chemin": ch, "octets_retenus": len(seg), "sha256_retenu": sha256_bytes(seg)}
                for ch, seg in domaines
            ]}
            meta_p = d / "meta.json"
            meta_p.write_text(json.dumps(meta), encoding="utf-8")
            sortie = d / "sortie"
            r1 = construire_sous_corpus(large=grand, meta_json=meta_p, sortie_dir=sortie,
                                        cible=1800, graine="test-3mo",
                                        lancer_verifications=False)
            train_p = sortie / "train.txt"
            canal_p = sortie / "train.canal"
            self.assertTrue(train_p.exists() and canal_p.exists())
            self.assertLessEqual(train_p.stat().st_size, 1800)
            self.assertEqual(train_p.stat().st_size, canal_p.stat().st_size)
            self.assertEqual(r1["fichiers"]["train.txt"]["sha256"], sha256_bytes(train_p.read_bytes()))
            self.assertEqual(r1["fichiers"]["train.canal"]["sha256"], sha256_bytes(canal_p.read_bytes()))
            self.assertEqual(sum(r1["quotas_octets"].values()), 1800)
            self.assertTrue(r1["fichiers"]["train.canal"]["classes_dans_0_4"])
            # déterminisme : deuxième génération identique
            r2 = construire_sous_corpus(large=grand, meta_json=meta_p, sortie_dir=d / "sortie2",
                                        cible=1800, graine="test-3mo",
                                        lancer_verifications=False)
            self.assertEqual(r1["fichiers"]["train.txt"]["sha256"],
                             r2["fichiers"]["train.txt"]["sha256"])
            self.assertEqual(r1["fichiers"]["train.canal"]["sha256"],
                             r2["fichiers"]["train.canal"]["sha256"])
            # mauvais sha source -> échec explicite
            bad = json.loads(meta_p.read_text())
            bad["sources"][0]["sha256_retenu"] = "0" * 64
            meta_p.write_text(json.dumps(bad), encoding="utf-8")
            with self.assertRaises(ValueError):
                construire_sous_corpus(large=grand, meta_json=meta_p, sortie_dir=d / "x",
                                       cible=900, graine="g", lancer_verifications=False)


if __name__ == "__main__":
    unittest.main()
