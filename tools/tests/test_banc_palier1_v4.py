#!/usr/bin/env python3
"""test_banc_palier1_v4.py — garde CPU du banc palier 1 v4.

Tests purement CPU (stdlib seulement pour le module testé) des fonctions V14,
boucles, trigrammes, GV/ciment et décision jointe R1–R4 sur des entrées
synthétiques. Aucun GPU, aucun checkpoint, aucun corpus n'est requis.

    python3 tools/tests/test_banc_palier1_v4.py
    python3 -m pytest tools/tests/test_banc_palier1_v4.py
"""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

import tools.banc_palier1_critere_v4 as b4  # noqa: E402


class _Etiquette:
    def __init__(self, niveau, type_, meta=None):
        self.niveau = niveau
        self.type = type_
        self.meta = meta or {}


class _Analyse:
    def __init__(self, etiquettes):
        self.etiquettes = etiquettes


class _StubAnalyseur:
    """Analyseur synthétique : `gv` GV, ciment 0,5 (DET + VERB), attachement 1/GV."""

    def __init__(self, gv=1, ciment=0.5):
        self.gv = gv
        self.ciment = ciment

    def analyser(self, texte, langue):
        ets = []
        if self.ciment == 0.5:
            ets += [_Etiquette("pos", "DET"), _Etiquette("pos", "VERB")]
        elif self.ciment == 0.0:
            ets += [_Etiquette("pos", "VERB")]
        elif self.ciment == 1.0:
            ets += [_Etiquette("pos", "DET")]
        else:
            raise ValueError("ciment de test non prévu")
        for _ in range(self.gv):
            ets.append(_Etiquette("syntagme", "GV", {"attachement": {"cible": "x"}}))
        return _Analyse(ets)


def _ligne(v14=0.6, strict=True, invalides=0, trig=1, boucle=False, gv=1, ciment=0.5):
    return {
        "graine": 1,
        "prompt": "x",
        "utf8": {"strict": strict, "invalides": invalides},
        "mots_valides_v14_generation": v14,
        "mots_valides_50k_generation": v14,
        "repetition_trigrammes_generation": trig,
        "boucle_v4": boucle,
        "grammaticalite": {"gv": gv, "gn": 0, "mots": 3, "ciment": ciment, "attaches": 0.0},
        "plus_long_cycle_consecutif": {"longueur": 12 if boucle else 0, "segment": "",
                                       "position": 0},
        "plus_long_segment_repete": {"longueur": 0, "segment": "", "positions": [],
                                     "occurrences": 0},
    }


def _ag(v14=0.7, strict=5, invalides=0, boucles=0, trig=1, gv=5, textes=5, ciment=0.5):
    return {
        "textes": textes,
        "utf8_strict": strict,
        "octets_invalides": invalides,
        "mots_valides_v14_generation": v14,
        "mots_valides_50k_generation": v14,
        "repetition_trigrammes_generation_max": trig,
        "boucles": boucles,
        "gv_moyen": 2.0,
        "sorties_avec_gv": gv,
        "ciment": ciment,
        "attaches": 0.0,
    }


class TestMetriqueV4(unittest.TestCase):
    def test_utf8_strict_et_invalides(self):
        valide = b"Le chat est sur le toit."
        e = b4.utf8_etat(valide)
        self.assertTrue(e["strict"])
        self.assertEqual(e["invalides"], 0)
        self.assertEqual(e["texte"], "Le chat est sur le toit.")

        # octet isolé 0xFF invalide
        e = b4.utf8_etat(b"Le chat \xff est")
        self.assertFalse(e["strict"])
        self.assertGreaterEqual(e["invalides"], 1)

        # queue UTF-8 incomplète : non stricte, mais pas comptée comme U+FFFD (final=False)
        e = b4.utf8_etat("é".encode("utf-8")[:-1])
        self.assertFalse(e["strict"])
        self.assertEqual(e["invalides"], 0)

    def test_v14_sur_texte_synthetique(self):
        # 6 mots : le, chat, est, sur, le, toit ; V14 = {le, chat, est} -> 4/6
        gen = "Le chat est sur le toit.".encode("utf-8")
        mm = b4.mesurer_gen_v4(gen, _StubAnalyseur(), {"le", "chat", "est"}, {"le"})
        self.assertEqual(mm["mots"], 6)
        self.assertAlmostEqual(mm["mots_valides_v14_generation"], 0.6667, places=4)
        self.assertAlmostEqual(mm["mots_valides_50k_generation"], 0.3333, places=4)

        # ponctuation retirée et casse normalisée
        mm = b4.mesurer_gen_v4(b"Le, CHAT !", _StubAnalyseur(), {"le", "chat"}, set())
        self.assertEqual(mm["mots"], 2)
        self.assertEqual(mm["mots_valides_v14_generation"], 1.0)

        # sortie vide : taux 0, pas de division par zéro
        mm = b4.mesurer_gen_v4(b"", _StubAnalyseur(), {"le"}, set())
        self.assertEqual(mm["mots"], 0)
        self.assertEqual(mm["mots_valides_v14_generation"], 0.0)

    def test_boucles_v4_seuils(self):
        # cycle de 12 octets répété immédiatement -> boucle
        m = b4.mesurer_gen_v4(b"abcdefghijkl" * 2, _StubAnalyseur(), set(), set())
        self.assertEqual(m["plus_long_cycle_consecutif"]["longueur"], 12)
        self.assertTrue(m["boucle_v4"])

        # cycle de 10 octets : seuil v4 = 12 (le seuil v2 de 8 ne s'applique plus)
        m = b4.mesurer_gen_v4(b"abcdefghij" * 2, _StubAnalyseur(), set(), set())
        self.assertEqual(m["plus_long_cycle_consecutif"]["longueur"], 10)
        self.assertFalse(m["boucle_v4"])

        # segment de 16 octets répété 3 fois, séparateurs distincts (pas de cycle >= 12)
        S = b"0123456789abcdef"
        gen = b"X" + S + b"12" + S + b"345" + S + b"Y"
        m = b4.mesurer_gen_v4(gen, _StubAnalyseur(), set(), set())
        self.assertLess(m["plus_long_cycle_consecutif"]["longueur"], 12)
        self.assertEqual(m["plus_long_segment_repete"]["longueur"], 16)
        self.assertEqual(m["plus_long_segment_repete"]["occurrences"], 3)
        self.assertTrue(m["boucle_v4"])

        # segment de 15 octets répété 4 fois : sous le seuil de 16 -> pas une boucle
        S15 = b"0123456789abcde"
        gen15 = b"X" + S15 + b"12" + S15 + b"345" + S15 + b"67" + S15 + b"Y"
        m = b4.mesurer_gen_v4(gen15, _StubAnalyseur(), set(), set())
        self.assertEqual(m["plus_long_segment_repete"]["longueur"], 15)
        self.assertEqual(m["plus_long_segment_repete"]["occurrences"], 4)
        self.assertFalse(m["boucle_v4"])

        # segment de 16 octets répété seulement 2 fois : pas une boucle
        gen2 = b"X" + S + b"12" + S + b"Y"
        m = b4.mesurer_gen_v4(gen2, _StubAnalyseur(), set(), set())
        self.assertEqual(m["plus_long_segment_repete"]["longueur"], 16)
        self.assertEqual(m["plus_long_segment_repete"]["occurrences"], 2)
        self.assertFalse(m["boucle_v4"])

    def test_trigrammes_sur_texte_synthetique(self):
        mots = b4.mots_normalises("Le chat est le chat est")
        self.assertEqual(mots, ["le", "chat", "est", "le", "chat", "est"])
        self.assertEqual(b4.repetition_trigrammes_max(mots), 2)
        self.assertEqual(b4.repetition_trigrammes_max(b4.mots_normalises("un deux trois quatre")), 1)
        self.assertEqual(b4.repetition_trigrammes_max([]), 0)
        # (a,b,c) répété 4 fois -> 4 > seuil 3
        mots4 = b4.mots_normalises("a b c d a b c d a b c d a b c d")
        self.assertEqual(b4.repetition_trigrammes_max(mots4), 4)

        mm = b4.mesurer_gen_v4(b"a b c d a b c d a b c d a b c d", _StubAnalyseur(), set(), set())
        self.assertEqual(mm["repetition_trigrammes_generation"], 4)

    def test_gv_et_ciment_synthetiques(self):
        mm = b4.mesurer_gen_v4(b"Le chat est", _StubAnalyseur(gv=2, ciment=0.5),
                               {"le", "chat", "est"}, set())
        self.assertEqual(mm["grammaticalite"]["gv"], 2)
        self.assertEqual(mm["grammaticalite"]["ciment"], 0.5)
        self.assertEqual(mm["grammaticalite"]["attaches"], 1.0)

        mm = b4.mesurer_gen_v4(b"Le chat est", _StubAnalyseur(gv=0, ciment=1.0),
                               {"le", "chat", "est"}, set())
        self.assertEqual(mm["grammaticalite"]["gv"], 0)
        self.assertEqual(mm["grammaticalite"]["ciment"], 1.0)

    def test_gv_heuristique_reelle(self):
        from tools import bloc_linguistique as bl
        mm = b4.mesurer_gen_v4(
            "Le chat de la voisine qui dort sur le toit se réveille.".encode("utf-8"),
            bl.Heuristique(),
            {"le", "chat", "de", "la", "voisine", "qui", "dort", "sur", "toit", "se", "réveille"},
            set(),
        )
        self.assertGreaterEqual(mm["grammaticalite"]["gv"], 1)
        self.assertGreaterEqual(mm["grammaticalite"]["ciment"], 0.0)

    def test_agregation(self):
        lignes = [
            _ligne(v14=0.5, trig=2, boucle=False, gv=1, ciment=0.4),
            _ligne(v14=0.7, trig=3, boucle=True, gv=0, ciment=0.6),
            _ligne(v14=0.6, strict=False, invalides=2, trig=1, boucle=False, gv=2, ciment=0.5),
        ]
        ag = b4.agreger_v4(lignes)
        self.assertEqual(ag["textes"], 3)
        self.assertEqual(ag["utf8_strict"], 2)
        self.assertEqual(ag["octets_invalides"], 2)
        self.assertAlmostEqual(ag["mots_valides_v14_generation"], 0.6, places=4)
        self.assertEqual(ag["repetition_trigrammes_generation_max"], 3)
        self.assertEqual(ag["boucles"], 1)
        self.assertEqual(ag["sorties_avec_gv"], 2)
        self.assertAlmostEqual(ag["ciment"], 0.5, places=4)
        with self.assertRaises(ValueError):
            b4.agreger_v4([])


class TestDecisionV4(unittest.TestCase):
    def test_pass_joint_et_ciment_non_decisif(self):
        ags = [_ag(v14=0.6, boucles=0, trig=2, gv=4, ciment=0.1) for _ in range(5)]
        d = b4.juger_v4(ags)
        self.assertTrue(d["r1_utf8"])
        self.assertTrue(d["r2_mots"])
        self.assertTrue(d["r3_boucle"])
        self.assertTrue(d["r4_syntaxe_gv"])
        self.assertTrue(d["passe_A"])
        self.assertEqual(d["verdict"], "PASSE")
        self.assertEqual(d["motifs_refus"], [])
        self.assertEqual(d["textes"], 25)
        self.assertEqual(d["ciment_moyen"], 0.1)
        self.assertFalse(d["ciment_diag_ge_040"])  # diagnostic seulement, n'empêche pas A

        # 2 boucles sur 25 = 8 % <= 10 % : toléré
        ags = [_ag(boucles=1), _ag(boucles=1)] + [_ag() for _ in range(3)]
        self.assertTrue(b4.juger_v4(ags)["r3_boucle"])

    def test_r1_echoue_si_un_octet_invalide_ou_non_strict(self):
        ags = [_ag() for _ in range(5)]
        ags[2] = _ag(strict=4)
        d = b4.juger_v4(ags)
        self.assertFalse(d["r1_utf8"])
        self.assertFalse(d["passe_A"])
        self.assertIn("r1_utf8", d["motifs_refus"])

        ags = [_ag() for _ in range(5)]
        ags[0] = _ag(invalides=1)
        d = b4.juger_v4(ags)
        self.assertFalse(d["r1_utf8"])
        self.assertFalse(d["passe_A"])

    def test_r2_moyenne_et_min_par_graine(self):
        # moyenne globale >= 0,50 mais une graine < 0,50 : refus (règle par graine)
        ags = [_ag(v14=0.7) for _ in range(4)] + [_ag(v14=0.49)]
        d = b4.juger_v4(ags)
        self.assertGreaterEqual(d["v14_moyen_global"], 0.50)
        self.assertLess(d["v14_min_graine"], 0.50)
        self.assertFalse(d["r2_mots"])
        self.assertFalse(d["passe_A"])
        self.assertIn("r2_mots", d["motifs_refus"])

        # moyenne globale < 0,50
        ags = [_ag(v14=0.40) for _ in range(5)]
        d = b4.juger_v4(ags)
        self.assertFalse(d["r2_mots"])
        self.assertFalse(d["passe_A"])

    def test_r3_boucles_10_pourcent_et_trigrammes(self):
        # 3/25 = 12 % > 10 % -> refus
        ags = [_ag(boucles=1)] * 3 + [_ag()] * 2
        d = b4.juger_v4(ags)
        self.assertEqual(d["boucles"], 3)
        self.assertGreater(d["taux_boucle"], 0.10)
        self.assertFalse(d["r3_boucle"])
        self.assertFalse(d["passe_A"])

        # trigrammes max 4 > 3 -> refus
        ags = [_ag() for _ in range(4)] + [_ag(trig=4)]
        d = b4.juger_v4(ags)
        self.assertEqual(d["trigrammes_max"], 4)
        self.assertFalse(d["r3_boucle"])
        self.assertFalse(d["passe_A"])

        # trigrammes max 3 -> accepté
        ags = [_ag() for _ in range(4)] + [_ag(trig=3)]
        self.assertTrue(b4.juger_v4(ags)["r3_boucle"])

        # développement 15 sorties : 1/15 = 6,7 % passe, 2/15 = 13,3 % échoue
        ags15 = [_ag(boucles=1)] + [_ag() for _ in range(2)]
        self.assertTrue(b4.juger_v4(ags15)["r3_boucle"])
        ags15 = [_ag(boucles=1), _ag(boucles=1), _ag()]
        self.assertFalse(b4.juger_v4(ags15)["r3_boucle"])

    def test_r4_gv_et_seuil_4_sur_5_par_graine(self):
        ags = [_ag(gv=4) for _ in range(5)]
        self.assertTrue(b4.juger_v4(ags)["r4_syntaxe_gv"])
        ags[1] = _ag(gv=3)
        d = b4.juger_v4(ags)
        self.assertFalse(d["r4_syntaxe_gv"])
        self.assertFalse(d["passe_A"])
        self.assertIn("r4_syntaxe_gv", d["motifs_refus"])

    def test_controles_synthetiques_echouent(self):
        # aléatoire/unigramme typiques : UTF-8 0/25, V14 0 -> refusés
        ags = [_ag(v14=0.0, strict=0, invalides=50, gv=5) for _ in range(5)]
        d = b4.juger_v4(ags)
        self.assertFalse(d["r1_utf8"])
        self.assertFalse(d["r2_mots"])
        self.assertFalse(d["passe_A"])
        self.assertIn("r1_utf8", d["motifs_refus"])
        self.assertIn("r2_mots", d["motifs_refus"])

    def test_entree_vide(self):
        with self.assertRaises(ValueError):
            b4.juger_v4([])


if __name__ == "__main__":
    unittest.main(verbosity=2)
