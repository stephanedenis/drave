"""Test rapide (<5 s) du compteur de flux HC — sans le modèle 341 Go.

Tout se joue sur :
  * des GGUF **factices** (en-tête + table des tenseurs, quelques centaines d'octets)
    construits dans un répertoire temporaire ;
  * des configs **injectées** (formule paramétrée : aucune constante V4.1 en dur) ;
  * le témoin synthétique `tools/mhc_v41_synthetique.py` (formes des copies).

Contrôles négatifs couverts : modèle absent → `MODELE_ABSENT` ; GGUF sans `hc_*`
→ flux nul ; `hc_mult=1` → flux réduit ; déclarations HC incohérentes →
`CONFIG_INCOHERENTE` ; config incomplète → `CONFIG_INCOMPLETE`.
"""
from __future__ import annotations

import json
import pathlib
import struct
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
CLI = RACINE / "tools" / "compteur_flux_hc.py"
sys.path.insert(0, str(RACINE / "tools"))

import compteur_flux_hc as cf  # noqa: E402

_TYPES = {
    "u32": 4, "i32": 5, "f32": 6, "u64": 10,
    "str": 8, "array_u32": 9,
}


def _chaine(s: str) -> bytes:
    b = s.encode("utf-8")
    return struct.pack("<Q", len(b)) + b


def _valeur(valeur, type_v: int) -> bytes:
    if type_v == 8:                       # chaîne
        return _chaine(valeur)
    if type_v == 9:                       # tableau d'u32
        return struct.pack("<IQ", 4, len(valeur)) + struct.pack(f"<{len(valeur)}I", *valeur)
    if type_v == 4:
        return struct.pack("<I", valeur)
    if type_v == 5:
        return struct.pack("<i", valeur)
    if type_v == 6:
        return struct.pack("<f", valeur)
    if type_v == 10:
        return struct.pack("<Q", valeur)
    raise AssertionError(type_v)


def ecrire_gguf_factice(chemin: pathlib.Path, metas: dict, tenseurs: dict) -> None:
    """GGUF minimal valide pour l'en-tête (pas de données de poids)."""
    with open(chemin, "wb") as f:
        f.write(b"GGUF")
        f.write(struct.pack("<I", 3))
        f.write(struct.pack("<QQ", len(tenseurs), len(metas)))
        for cle, (type_v, valeur) in metas.items():
            f.write(_chaine(cle))
            f.write(struct.pack("<I", type_v))
            f.write(_valeur(valeur, type_v))
        for nom, (dims, ttype) in tenseurs.items():
            f.write(_chaine(nom))
            f.write(struct.pack("<I", len(dims)))
            for d in dims:
                f.write(struct.pack("<Q", d))
            f.write(struct.pack("<I", ttype))
            f.write(struct.pack("<Q", 0))


def gguf_hc(chemin: pathlib.Path, *, hidden: int = 8, couches: int = 2,
            hc: int | None = 4, avec_tenseurs: bool = True,
            raccords: int = 2, dims_fn_forcées: list[int] | None = None,
            decl_hc_mult: bool = True, architecture: str = "deepseek41",
            config_json: dict | None = None) -> None:
    metas: dict = {
        "general.architecture": (8, architecture),
        "general.name": (8, "modele factice"),
        f"{architecture}.hidden_size": (4, hidden),
        f"{architecture}.num_hidden_layers": (4, couches),
    }
    if decl_hc_mult and hc is not None:
        metas[f"{architecture}.hc_mult"] = (4, hc)
        metas[f"{architecture}.hc_sinkhorn_iters"] = (4, 20)
        metas[f"{architecture}.hc_eps"] = (6, 1e-6)
    if config_json is not None:
        metas[f"{architecture}.config"] = (8, json.dumps(config_json))
    tenseurs: dict = {}
    if avec_tenseurs and hc is not None:
        mixes = 2 * hc + hc * hc
        for l in range(couches):
            for i in range(raccords):
                nom = f"blk.{l}.hc_{'attn' if i == 0 else 'ffn'}"
                dims_fn = dims_fn_forcées or [hc * hidden, mixes]
                tenseurs[f"{nom}_fn.weight"] = (dims_fn, 1)
                tenseurs[f"{nom}_base.weight"] = ([mixes], 0)
                tenseurs[f"{nom}_scale.weight"] = ([3], 0)
    ecrire_gguf_factice(chemin, metas, tenseurs)


class TestCompteurFluxHC(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    # ---- (1) probe / config sur un GGUF (factice, sans 341 Go) -----------
    def test_probe_et_flux_gguf_factice_parametre(self) -> None:
        gguf = self.dir / "factice.gguf"
        gguf_hc(gguf, hidden=8, couches=2, hc=4, raccords=2)
        cfg = cf.analyser_gguf(str(gguf))
        self.assertEqual(cfg["statut"], "HC_MESURE")
        self.assertTrue(cfg["present"])
        self.assertTrue(cfg["preuve_presence_locale"] if "preuve_presence_locale" in cfg else True)
        self.assertEqual(cfg["architecture"], "deepseek41")
        self.assertEqual(cfg["hidden"], 8)
        self.assertEqual(cfg["couches"], 2)
        self.assertEqual(cfg["hc_mult"], 4)
        self.assertEqual(cfg["raccords_par_couche"], 2)
        self.assertEqual(cfg["raccords_total"], 4)
        self.assertEqual(cfg["tenseurs_hc"], 2 * 2 * 3)
        self.assertEqual(cfg["dtype_residu"], "f32")

        flux = cf.calculer_flux(cfg, jetons=128)
        # Formule : 2 couches × 2 raccords × (4 copies × 8 hidden) = 128 val/jeton.
        # Aucune constante 1 638 400 de V4.1 ne doit apparaître ici.
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_raccord"], 32)
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_jeton"], 128)
        self.assertEqual(flux["bornes"]["borne_basse"]["octets_par_jeton"], 512)
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_passe"], 128 * 128)
        self.assertEqual(flux["bornes"]["borne_basse"]["octets_par_passe"], 128 * 128 * 4)
        self.assertNotEqual(flux["bornes"]["borne_basse"]["valeurs_par_jeton"], 1638400)

        # CLI : probe puis flux lisent le même GGUF factice.
        r_probe = subprocess.run(
            [sys.executable, str(CLI), "probe", str(gguf)],
            capture_output=True, text=True, timeout=5)
        self.assertEqual(r_probe.returncode, 0, r_probe.stderr)
        sonde = json.loads(r_probe.stdout)
        self.assertEqual(sonde["hidden"], 8)
        self.assertEqual(sonde["raccords_total"], 4)
        self.assertTrue(sonde["preuve_presence_locale"]["os.path.exists"])
        self.assertEqual(sonde["taille_octets"], gguf.stat().st_size)

        r_flux = subprocess.run(
            [sys.executable, str(CLI), "flux", str(gguf), "--texte"],
            capture_output=True, text=True, timeout=5)
        self.assertEqual(r_flux.returncode, 0, r_flux.stderr)
        self.assertIn("borne_basse", r_flux.stdout)
        self.assertIn("16384 val/128", r_flux.stdout.replace("   ", " "))

    # ---- (2) témoin synthétique -----------------------------------------
    def test_temoin_synthetique_formes_et_formule(self) -> None:
        res = cf.valider_temoin_synthetique()
        self.assertEqual(res["statut"], "OK", res)
        self.assertEqual(res["ecarts"], {})
        c = res["controles"]
        self.assertEqual((res["hc"], res["hidden"], res["raccords"]), (4, 2, 2))
        self.assertEqual(c["etat_x0_valeurs"], 8)
        self.assertEqual(c["etat_x1_valeurs"], 8)
        self.assertEqual(c["etat_x2_valeurs"], 8)
        self.assertEqual(c["pre_valeurs"], 4)
        self.assertEqual(c["post_valeurs"], 4)
        self.assertEqual(c["comb_valeurs"], 16)
        self.assertEqual(c["mixes_attendus"], 24)
        self.assertEqual(c["formule_basse_par_jeton"], 16)
        self.assertEqual(c["formule_haute_par_jeton"], 120)
        # La chaîne retardée diffère de la directe (≈67 %) : le témoin discrimine.
        self.assertGreater(res["ecart_tete_retardee_vs_directe"], 0.5)
        r = subprocess.run([sys.executable, str(CLI), "temoin"],
                           capture_output=True, text=True, timeout=10)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout)["statut"], "OK")

    # ---- (3) contrôles négatifs -----------------------------------------
    def test_modele_absent_refus_nomme_sans_invention(self) -> None:
        absent = self.dir / "nulle-part.gguf"
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.analyser_gguf(str(absent))
        self.assertEqual(ctx.exception.code, "MODELE_ABSENT")
        r = subprocess.run([sys.executable, str(CLI), "probe", str(absent)],
                           capture_output=True, text=True, timeout=5)
        self.assertEqual(r.returncode, 2)
        self.assertIn("MODELE_ABSENT", r.stderr)
        self.assertNotIn("hidden", r.stdout)
        self.assertNotIn("5120", r.stdout + r.stderr)

    def test_sans_hc_flux_nul(self) -> None:
        gguf = self.dir / "sans_hc.gguf"
        metas = {
            "general.architecture": (8, "qwen2"),
            "general.name": (8, "sans HC"),
            "qwen2.hidden_size": (4, 16),
            "qwen2.num_hidden_layers": (4, 3),
        }
        ecrire_gguf_factice(gguf, metas, {
            "blk.0.attn_q.weight": ([16, 16], 0),
        })
        cfg = cf.analyser_gguf(str(gguf))
        self.assertEqual(cfg["statut"], "SANS_HC")
        self.assertFalse(cfg["hc_present"])
        self.assertEqual(cfg["raccords_total"], 0)
        flux = cf.calculer_flux(cfg, jetons=128)
        for borne in flux["bornes"].values():
            self.assertEqual(borne["valeurs_par_jeton"], 0)
            self.assertEqual(borne["octets_par_passe"], 0)

    def test_hc_mult_1_flux_reduit(self) -> None:
        gguf = self.dir / "hc1.gguf"
        gguf_hc(gguf, hidden=16, couches=2, hc=1, raccords=2)
        cfg = cf.analyser_gguf(str(gguf))
        self.assertEqual(cfg["statut"], "HC_REDUIT")
        self.assertEqual(cfg["hc_mult"], 1)
        flux = cf.calculer_flux(cfg, jetons=1)
        # 1 copie × 16 hidden × 2 raccords × 2 couches = 64 valeurs (réduit, non nul).
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_jeton"], 64)
        self.assertEqual(flux["bornes"]["borne_basse"]["octets_par_jeton"], 256)

    def test_incoherences_refusees(self) -> None:
        # hc_mult>1 déclaré sans tenseur hc_*.
        gguf = self.dir / "decl_sans_tenseurs.gguf"
        gguf_hc(gguf, hc=4, avec_tenseurs=False)
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.analyser_gguf(str(gguf))
        self.assertEqual(ctx.exception.code, "CONFIG_INCOHERENTE")

        # Tenseurs hc_* présents mais hc_mult absent.
        gguf = self.dir / "tenseurs_sans_decl.gguf"
        gguf_hc(gguf, hc=4, avec_tenseurs=True, decl_hc_mult=False)
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.analyser_gguf(str(gguf))
        self.assertEqual(ctx.exception.code, "CONFIG_INCOHERENTE")

        # Dimensions du tenseur hc_fn contradictoires avec hc_mult × hidden.
        gguf = self.dir / "dims_fausses.gguf"
        gguf_hc(gguf, hc=4, dims_fn_forcées=[99, 24])
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.analyser_gguf(str(gguf))
        self.assertEqual(ctx.exception.code, "CONFIG_INCOHERENTE")

        # Config injectée incomplète : aucun paramètre par défaut inventé.
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.valider_config_injectee({"couches": 40, "hc_mult": 4, "raccords_par_couche": 2})
        self.assertEqual(ctx.exception.code, "CONFIG_INCOMPLETE")
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.valider_config_injectee({"hidden": 8, "couches": 2, "hc_mult": 3,
                                        "raccords_par_couche": 0})
        self.assertEqual(ctx.exception.code, "CONFIG_INCOHERENTE")

        # GGUF illisible / pas GGUF.
        pas_gguf = self.dir / "pas_gguf.bin"
        pas_gguf.write_bytes(b"NOPE" + b"\x00" * 32)
        with self.assertRaises(cf.RefusCompteur) as ctx:
            cf.analyser_gguf(str(pas_gguf))
        self.assertEqual(ctx.exception.code, "FORMAT_NON_GGUF")

    def test_formule_parametree_dtype_et_config_injectee(self) -> None:
        config = {
            "architecture": "factice", "hidden": 7, "couches": 3,
            "hc_mult": 2, "raccords_par_couche": 2,
        }
        cfg = cf.valider_config_injectee(config)
        flux = cf.calculer_flux({"source": "config_injectee", **config},
                                jetons=5, dtype="f32")
        # C = 2×7 = 14 ; par jeton = 3×2×14 = 84 ; ×5 = 420 ; f32 → 1680 o.
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_raccord"], 14)
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_jeton"], 84)
        self.assertEqual(flux["bornes"]["borne_basse"]["valeurs_par_passe"], 420)
        self.assertEqual(flux["bornes"]["borne_basse"]["octets_par_passe"], 1680)
        flux16 = cf.calculer_flux({"source": "config_injectee", **config},
                                  jetons=5, dtype="f16")
        self.assertEqual(flux16["bornes"]["borne_basse"]["octets_par_passe"], 840)
        # La borne haute suit les paramètres : 3×2×(4×14 + (2·2+2²) + 2) × 5.
        haute = 3 * 2 * (4 * 14 + (2 * 2 + 2 * 2) + 2) * 5
        self.assertEqual(flux["bornes"]["borne_haute"]["valeurs_par_passe"], haute)
        # Config injectée via CLI (JSON temporaire).
        chemin_cfg = self.dir / "config.json"
        chemin_cfg.write_text(json.dumps(config), encoding="utf-8")
        r = subprocess.run(
            [sys.executable, str(CLI), "flux", "--config-injectee", str(chemin_cfg),
             "--jetons", "5"], capture_output=True, text=True, timeout=5)
        self.assertEqual(r.returncode, 0, r.stderr)
        sortie = json.loads(r.stdout)
        self.assertEqual(sortie["bornes"]["borne_basse"]["valeurs_par_passe"], 420)
        self.assertEqual(cfg["raccords_total"], 6)


if __name__ == "__main__":
    unittest.main()
