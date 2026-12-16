#!/usr/bin/env python3
"""test_fuzz_socle_fichier.py — A180 : robustesse de `Socle(chemin=...)` face aux JSONL hostiles.

Teste, dans un répertoire temporaire et sans dépendance externe, la lecture et l'écriture
du socle persistant sur des fichiers JSONL corrompus ou adversariaux :

- lignes invalides : JSON cassé, entier de plus de 4 300 chiffres
  (`{"x":` + `9`*5000 + `}`), UTF-8 invalide (`b"\\xff\\xfe"`), ligne non-objet
  (`[]`, `"x"`, `42`, `null`), objet sans `id` ou avec `id` non textuel/vide, mélanges de
  lignes valides et corrompues (corrompue avant/après, UTF-8 invalide après une valide) :
  `Socle(chemin=...)` doit lever un `Refus` nommé `SOCLE_CORROMPU` (code réel documenté
  dans `socle.py` et déjà constaté par `test_socle_persistance.py` ; la mission citait
  `SOCLE_CORRUPTE` comme libellé probable) et jamais laisser fuir une exception non
  rattrapée (`ValueError`, `UnicodeDecodeError`, `json.JSONDecodeError`, etc.) ;
- lignes vides ou d'espaces : comportement réel constaté et asserté — elles sont ignorées
  silencieusement (0 objet, cohérent avec un fichier vide), sans `Refus` ni crash ;
- doublons d'id : même objet deux fois ou deux objets de même id au contenu différent —
  dernier gagnant au chargement, une seule entrée, déduplication à l'enregistrement,
  aucun crash (`decoder` rend un refus nommé `HASH_INVALIDE` si le contenu ne correspond
  plus à l'id) ;
- permissions : un fichier valide de 2 objets en 0644 reste 0644 au chargement seul
  (lecture sous verrou partagé) puis est resserré en 0600 par `enregistrer`, y compris
  lorsque l'objet est déjà présent (déduplication) ;
- fichier vide : 0 objet, pas de crash ; fichier absent : 0 objet, fichier non créé ;
- corruption survenue entre l'ouverture et `enregistrer` : enveloppe `ok: false` avec
  refus nommé `SOCLE_CORROMPU`, aucune exception, fichier strictement inchangé ;
- contrôle négatif : un fichier corrompu n'est jamais accepté silencieusement (soit
  `Refus` à la construction, soit refus nommé à l'enregistrement) ; contrôle positif :
  un fichier valide est accepté et enrichi, donc le test ne peut pas être vert par
  refus généralisé.

Un vrai bug produit (exception non rattrapée, code différent, acceptation silencieuse,
fichier modifié malgré refus) n'est pas corrigé ici : le test échoue avec le contenu exact
de l'entrée, l'attendu et l'obtenu.

Usage : `python3 -m unittest tools.tests.interactions.test_fuzz_socle_fichier -v`
"""
from __future__ import annotations

import copy
import json
import pathlib
import stat
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

CODE_ATTENDU = "SOCLE_CORROMPU"
TEXTE_1 = "Le chat dort."
TEXTE_2 = "Le dragon dort."
TEXTE_3 = "Le chien mange la souris."


def _octets_lisibles(octets: bytes, limite: int = 200) -> str:
    """Représentation exacte et compacte d'octets : plage répétée repliée sans ambiguïté."""
    if len(octets) <= limite:
        return repr(octets)
    meilleure_longueur, debut, i = 0, 0, 0
    while i < len(octets):
        j = i + 1
        while j < len(octets) and octets[j] == octets[i]:
            j += 1
        if j - i > meilleure_longueur:
            meilleure_longueur, debut = j - i, i
        i = j
    if meilleure_longueur >= 40:
        fin = debut + meilleure_longueur
        morceaux: list[str] = []
        if debut > 0:
            morceaux.append(repr(octets[:debut]))
        morceaux.append(f"{bytes([octets[debut]])!r} * {meilleure_longueur}")
        if fin < len(octets):
            morceaux.append(repr(octets[fin:]))
        return " + ".join(morceaux)
    return f"{octets[:80]!r} ... {octets[-20:]!r} (len={len(octets)})"


def _ligne(obj: dict) -> bytes:
    """Sérialise un objet en une ligne JSONL canonique, comme le produit."""
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def _objet_valide(texte: str = TEXTE_1, langue: str = "fr") -> dict:
    """Construit un objet valide en mémoire (sans fichier)."""
    return S.Socle().encoder(texte, langue=langue)


class TestFuzzSocleFichier(unittest.TestCase):
    """Robustesse de `Socle(chemin=...)` sur JSONL corrompus/adversariaux (A180)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_a180_")
        self.tmp = pathlib.Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    # -- outils -------------------------------------------------------------
    def _ecrire(self, nom: str, octets: bytes) -> pathlib.Path:
        chemin = self.tmp / f"{nom}.jsonl"
        chemin.write_bytes(octets)
        return chemin

    def _cas_corrompus(self) -> list[tuple[str, bytes]]:
        """Tous les contenus corrompus (étiquette, octets exacts), déterministes."""
        valide = _ligne(_objet_valide(TEXTE_1))
        geant = b'{"x":' + b"9" * 5000 + b"}\n"
        return [
            ("json_casse_accolade", b'{"id": "x"\n'),
            ("json_casse_texte", b"{ceci n'est pas du json\n"),
            ("entier_plus_de_4300_chiffres", geant),
            ("utf8_invalide", b"\xff\xfe\n"),
            ("ligne_non_objet_liste", b"[]\n"),
            ("ligne_non_objet_chaine", b'"x"\n'),
            ("ligne_non_objet_entier", b"42\n"),
            ("ligne_non_objet_null", b"null\n"),
            ("objet_sans_id", b'{"schema": "drave.objet"}\n'),
            ("id_non_textuel_entier", b'{"id": 42}\n'),
            ("id_non_textuel_null", b'{"id": null}\n'),
            ("id_non_textuel_booleen", b'{"id": true}\n'),
            ("id_non_textuel_liste", b'{"id": ["x"]}\n'),
            ("id_non_textuel_objet", b'{"id": {"x": 1}}\n'),
            ("id_vide", b'{"id": ""}\n'),
            ("melange_valide_puis_json_casse", valide + b"{casse\n"),
            ("melange_json_casse_puis_valide", b"{casse\n" + valide),
            ("melange_valide_puis_utf8_invalide", valide + b"\xff\xfe\n"),
            ("melange_valide_puis_geant", valide + geant),
            ("melange_valide_puis_non_objet", valide + b"[]\n"),
            ("melange_valide_puis_sans_id", valide + b'{"schema": "drave.objet"}\n'),
        ]

    # -- lignes invalides ---------------------------------------------------
    def test_fichier_corrompu_leve_refus_socle_corrompu(self) -> None:
        for nom, octets in self._cas_corrompus():
            with self.subTest(cas=nom):
                chemin = self._ecrire(nom, octets)
                avant = chemin.read_bytes()
                try:
                    socle = S.Socle(chemin=chemin)
                except Refus as exc:
                    self.assertEqual(
                        exc.code, CODE_ATTENDU,
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=Refus {CODE_ATTENDU} obtenu=Refus {exc.code} "
                        f"({exc.message})")
                    self.assertTrue(exc.message,
                                    f"cas={nom} : message de refus vide")
                except Exception as exc:  # noqa: BLE001 — on rapporte toute fuite
                    self.fail(
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=Refus {CODE_ATTENDU} "
                        f"obtenu={type(exc).__name__}: {exc}")
                else:
                    self.fail(
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=Refus {CODE_ATTENDU} "
                        f"obtenu=construction acceptée "
                        f"({len(socle.objets())} objet(s))")
                self.assertEqual(
                    chemin.read_bytes(), avant,
                    f"cas={nom} : la construction ne doit pas modifier le fichier")

    # -- lignes vides / espaces --------------------------------------------
    def test_lignes_vides_et_espaces_ignorees(self) -> None:
        # Comportement réel : `_lire_lignes_jsonl` ignore toute ligne blanche
        # (`if not ligne.strip(): continue`), comme un fichier vide ; pas de Refus.
        for nom, octets in (
            ("ligne_vide", b"\n"),
            ("espaces", b"   \n"),
            ("espaces_tabs_crlf", b" \t\r\n\n   "),
        ):
            with self.subTest(cas=nom):
                chemin = self._ecrire(nom, octets)
                try:
                    socle = S.Socle(chemin=chemin)
                except Exception as exc:  # noqa: BLE001
                    self.fail(
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=0 objet sans exception "
                        f"obtenu={type(exc).__name__}: {exc}")
                self.assertEqual(
                    socle.objets(), [],
                    f"cas={nom} contenu={_octets_lisibles(octets)} : 0 objet attendu")
                self.assertEqual(socle.candidats()["n"], 0,
                                 f"cas={nom} : aucun candidat attendu")
        # Un mélange valide + lignes blanches ne doit pas masquer l'objet valide.
        obj = _objet_valide(TEXTE_1)
        chemin = self._ecrire(
            "melange_valide_et_blanc", _ligne(obj) + b"\n   \n\t\n")
        socle = S.Socle(chemin=chemin)
        self.assertEqual(socle.objets(), [obj])

    # -- doublons -----------------------------------------------------------
    def test_doublons_id_dernier_gagnant_sans_crash(self) -> None:
        # 1) Même objet deux fois : une seule entrée, contenu intact, pas de crash.
        obj = _objet_valide(TEXTE_1)
        chemin = self._ecrire("doublon_identique", _ligne(obj) * 2)
        socle = S.Socle(chemin=chemin)
        self.assertEqual(len(socle.objets()), 1)
        self.assertEqual(socle.objets()[0], obj)
        lu = socle.lire(obj["id"])
        self.assertTrue(lu["ok"], lu)
        self.assertEqual(lu["objet"], obj)
        decode = socle.decoder(obj["id"])
        self.assertTrue(decode["ok"], decode)
        self.assertEqual(decode["texte"], TEXTE_1)
        # Enregistrer le même texte déduplique sans réécrire le fichier.
        avant = chemin.read_bytes()
        r = socle.enregistrer(TEXTE_1, langue="fr")
        self.assertTrue(r["ok"], r)
        self.assertFalse(r["cout"]["nouveau"], r)
        self.assertEqual(chemin.read_bytes(), avant)
        self.assertEqual(socle.objets(), [obj])

        # 2) Même id mais contenu différent : le dernier gagne, dédup par id.
        obj1 = _objet_valide(TEXTE_1)
        obj2 = _objet_valide(TEXTE_2)
        self.assertNotEqual(obj1["id"], obj2["id"])
        obj2_meme_id = copy.deepcopy(obj2)
        obj2_meme_id["id"] = obj1["id"]
        chemin2 = self._ecrire(
            "doublon_contenu_different",
            _ligne(obj1) + _ligne(obj2_meme_id))
        avant2 = chemin2.read_bytes()
        socle2 = S.Socle(chemin=chemin2)
        self.assertEqual(len(socle2.objets()), 1)
        self.assertEqual(socle2.objets()[0], obj2_meme_id,
                         "dernier gagnant attendu pour un id dupliqué")
        lu2 = socle2.lire(obj1["id"])
        self.assertTrue(lu2["ok"], lu2)
        self.assertEqual(lu2["objet"], obj2_meme_id)
        # Le contenu ne correspond plus à l'id/sha : refus nommé, jamais d'exception.
        decode2 = socle2.decoder(obj1["id"])
        self.assertIsInstance(decode2, dict)
        self.assertFalse(decode2["ok"], decode2)
        self.assertEqual(decode2["refus"]["code"], "HASH_INVALIDE", decode2)
        # L'enregistrement d'un id déjà présent ne réécrit rien et ne casse pas.
        r2 = socle2.enregistrer(TEXTE_1, langue="fr")
        self.assertTrue(r2["ok"], r2)
        self.assertFalse(r2["cout"]["nouveau"], r2)
        self.assertEqual(chemin2.read_bytes(), avant2)

    # -- permissions 0644 -> 0600 ------------------------------------------
    def test_fichier_2_objets_0644_resserre_en_0600_par_enregistrer(self) -> None:
        obj1 = _objet_valide(TEXTE_1)
        obj2 = _objet_valide(TEXTE_2)
        chemin = self._ecrire("permissions", _ligne(obj1) + _ligne(obj2))
        chemin.chmod(0o644)
        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o644)
        # Chargement seul (lecture sous verrou partagé) : 2 objets, mode inchangé.
        socle = S.Socle(chemin=chemin)
        self.assertEqual(len(socle.objets()), 2)
        self.assertEqual({o["id"] for o in socle.objets()},
                         {obj1["id"], obj2["id"]})
        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o644,
                         "le chargement en lecture seule ne doit pas chmod")
        # Enregistrer un nouvel objet resserre le fichier à 0600.
        r = socle.enregistrer(TEXTE_3, langue="fr")
        self.assertTrue(r["ok"], r)
        self.assertTrue(r["cout"]["nouveau"], r)
        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
        self.assertEqual(len(chemin.read_text(encoding="utf-8").splitlines()), 3)
        # Même sur un doublon (déduplication), le mode 0600 est appliqué sans écrire.
        chemin.chmod(0o644)
        contenu_avant = chemin.read_bytes()
        r2 = socle.enregistrer(TEXTE_1, langue="fr")
        self.assertTrue(r2["ok"], r2)
        self.assertFalse(r2["cout"]["nouveau"], r2)
        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
        self.assertEqual(chemin.read_bytes(), contenu_avant)
        self.assertEqual(len(S.Socle(chemin=chemin).objets()), 3)

    # -- fichier vide / absent ---------------------------------------------
    def test_fichier_vide_et_fichier_absent(self) -> None:
        vide = self._ecrire("vide", b"")
        socle_vide = S.Socle(chemin=vide)
        self.assertEqual(socle_vide.objets(), [])
        self.assertEqual(socle_vide.candidats()["n"], 0)
        self.assertTrue(vide.exists())
        self.assertEqual(vide.read_bytes(), b"")

        absent = self.tmp / "absent.jsonl"
        self.assertFalse(absent.exists())
        socle_absent = S.Socle(chemin=absent)
        self.assertEqual(socle_absent.objets(), [])
        self.assertEqual(socle_absent.candidats()["n"], 0)
        self.assertFalse(absent.exists(),
                         "la construction ne doit pas créer un fichier absent")

    # -- corruption entre l'ouverture et l'enregistrement -------------------
    def test_enregistrer_sur_fichier_corrompu_entre_temps(self) -> None:
        for nom, octets in self._cas_corrompus():
            with self.subTest(cas=nom):
                chemin = self.tmp / f"entre_{nom}.jsonl"
                socle = S.Socle(chemin=chemin)
                r0 = socle.enregistrer(TEXTE_1, langue="fr")
                self.assertTrue(r0["ok"], r0)
                self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
                with chemin.open("ab") as f:
                    f.write(octets)
                avant = chemin.read_bytes()
                objets_avant = socle.objets()
                try:
                    r = socle.enregistrer(TEXTE_3, langue="fr")
                except Exception as exc:  # noqa: BLE001 — aucune exception ne doit fuir
                    self.fail(
                        f"cas={nom} corruption={_octets_lisibles(octets)} "
                        f"attendu=enveloppe ok:false refus {CODE_ATTENDU} "
                        f"obtenu={type(exc).__name__}: {exc}")
                self.assertIsInstance(r, dict, f"cas={nom} : enveloppe dict attendue")
                self.assertIs(r.get("ok"), False,
                              f"cas={nom} corruption={_octets_lisibles(octets)} "
                              f"attendu=ok:false obtenu={r!r}")
                refus = r.get("refus")
                self.assertIsInstance(refus, dict,
                                      f"cas={nom} : refus nommé dict attendu, reçu {refus!r}")
                self.assertEqual(
                    refus.get("code"), CODE_ATTENDU,
                    f"cas={nom} corruption={_octets_lisibles(octets)} "
                    f"attendu={CODE_ATTENDU} obtenu={refus!r}")
                self.assertTrue(refus.get("message"),
                                f"cas={nom} : message de refus vide")
                self.assertEqual(
                    chemin.read_bytes(), avant,
                    f"cas={nom} : fichier modifié malgré le refus")
                self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
                self.assertEqual(socle.objets(), objets_avant,
                                 f"cas={nom} : état mémoire modifié malgré le refus")

    # -- contrôle négatif / positif -----------------------------------------
    def test_controle_negatif_aucune_acceptation_silencieuse(self) -> None:
        for nom, octets in self._cas_corrompus():
            with self.subTest(cas=nom):
                chemin = self._ecrire(f"negatif_{nom}", octets)
                avant = chemin.read_bytes()
                try:
                    socle = S.Socle(chemin=chemin)
                except Refus as exc:
                    self.assertEqual(
                        exc.code, CODE_ATTENDU,
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=Refus {CODE_ATTENDU} obtenu=Refus {exc.code}")
                except Exception as exc:  # noqa: BLE001
                    self.fail(
                        f"cas={nom} contenu={_octets_lisibles(octets)} "
                        f"attendu=Refus {CODE_ATTENDU} ou refus nommé à l'enregistrement "
                        f"obtenu={type(exc).__name__}: {exc}")
                else:
                    # Si la construction acceptait le fichier, l'enregistrement doit
                    # encore refuser nommément — jamais d'ok silencieux.
                    try:
                        r = socle.enregistrer(TEXTE_3, langue="fr")
                    except Exception as exc:  # noqa: BLE001
                        self.fail(
                            f"cas={nom} contenu={_octets_lisibles(octets)} "
                            f"attendu=refus nommé à l'enregistrement "
                            f"obtenu={type(exc).__name__}: {exc}")
                    self.assertIsInstance(r, dict,
                                          f"cas={nom} : enveloppe dict attendue")
                    self.assertIs(r.get("ok"), False,
                                  f"cas={nom} contenu={_octets_lisibles(octets)} "
                                  f"accepté silencieusement à l'enregistrement : {r!r}")
                    refus = r.get("refus")
                    self.assertIsInstance(refus, dict,
                                          f"cas={nom} : refus nommé attendu, reçu {refus!r}")
                    self.assertIsInstance(refus.get("code"), str,
                                          f"cas={nom} : code de refus textuel attendu")
                    self.assertTrue(refus["code"],
                                    f"cas={nom} : code de refus vide")
                    self.assertEqual(
                        chemin.read_bytes(), avant,
                        f"cas={nom} : fichier modifié malgré le refus")

    def test_controle_positif_fichier_valide_accepte(self) -> None:
        obj1 = _objet_valide(TEXTE_1)
        obj2 = _objet_valide(TEXTE_2)
        chemin = self._ecrire("positif", _ligne(obj1) + _ligne(obj2))
        socle = S.Socle(chemin=chemin)
        self.assertEqual(len(socle.objets()), 2)
        self.assertEqual({o["id"] for o in socle.objets()},
                         {obj1["id"], obj2["id"]})
        r = socle.enregistrer(TEXTE_3, langue="fr")
        self.assertTrue(r["ok"], r)
        self.assertTrue(r["cout"]["nouveau"], r)
        self.assertEqual(len(S.Socle(chemin=chemin).objets()), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
