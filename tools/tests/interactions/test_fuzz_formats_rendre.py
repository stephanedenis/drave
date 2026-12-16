#!/usr/bin/env python3
"""test_fuzz_formats_rendre.py — fuzz A282 de `formats.rendre` sur corps malformés.

Génère 150 corps malformés déterministes avec `random.Random(20261216)` et
appelle `formats.rendre(corps, fmt)` sur les six formats (`console-texte`,
`html`, `json-rsn`, `markdown`, `xml`, `csv`). Vérifie qu'aucune exception ne
s'échappe, que le retour est une enveloppe avec `ok` booléen et un refus nommé
(`code` + `message`) si `ok` est faux, et qu'aucune surface acceptée n'est
silencieusement corrompue (relecture fidèle exigée).

Contrôles : 12 corps clairement invalides doivent être refusés nommément dans
les six formats ; un corps document valide doit être rendu puis relu fidèlement
(corps, empreinte et annotation de format) dans les six formats.
"""
from __future__ import annotations

import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import formats as F  # noqa: E402

SEED = 20261216
N_CORPS = 150
FORMATS_ATTENDUS = ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"]

# Fragments textuels piégeux : vide, espaces, surrogat isolé, octet nul,
# retours, marqueurs de surface, caractères à échapper/spécialiser.
FRAGMENTS = [
    "",
    " ",
    "\ud800",
    "abc\ud800def",
    "\udfff",
    "avant\x00après",
    "ligne\r\nsuivante",
    "retour\rseul",
    "saut\nseul",
    "<balise>texte</balise>",
    "a & b",
    "# déjà un dièse",
    'guillemets "droits"',
    "virgule, et | barre",
    "TITRE: faux préfixe",
    "PARAGRAPHE: faux préfixe",
    "ITEM: faux préfixe",
    "antislash \\ et \\n littéral",
    "éàüçñ 😀",
]


def _fragment(rng: random.Random) -> str:
    return rng.choice(FRAGMENTS)


def _document(titre: str, paragraphes: list, liste: list) -> dict:
    return {"type": "document", "titre": titre, "paragraphes": paragraphes, "liste": liste}


def _familles(rng: random.Random) -> list:
    """Les quinze familles de corps malformés demandées par A282."""
    t = _fragment(rng)
    return [
        # 0 : None
        None,
        # 1 : liste
        [t],
        # 2 : chaîne
        t,
        # 3 : entier géant
        10 ** 5000 + rng.randint(0, 9),
        # 4 : dict sans `type`
        {"titre": t, "paragraphes": [t], "liste": [t]},
        # 5 : type inconnu
        _document(t, [t], [t]) | {"type": f"inconnu-{rng.randint(0, 9)}"},
        # 6 : `titre` non str
        _document(rng.choice([1, 1.5, None, [], {}, 10 ** 5000, [t]]), [t], [t]),
        # 7 : `paragraphes` non liste
        _document(t, rng.choice([t, None, 1, {"a": t}, (t,)]), [t]),
        # 8 : éléments de `paragraphes` non str
        _document(t, [t, rng.choice([1, 1.5, None, [], {}, 10 ** 5000])], [t]),
        # 9 : `liste` non liste
        _document(t, [t], rng.choice([t, None, 1, {"a": t}, (t,)])),
        # 10 : éléments de `liste` non str
        _document(t, [t], [t, rng.choice([1, 1.5, None, [], {}, 10 ** 5000])]),
        # 11 : flottants
        rng.choice([
            _document(t, [1.5], []),
            _document(t, [], [0.1]),
            _document(2.5, [], []),
            _document(t, [t, 1.25], [3.75]),
        ]),
        # 12 : chaînes avec surrogate isolé
        _document(rng.choice([t, "\ud800" + t, t + "\udfff"]),
                  [rng.choice([t, "x\ud800y"])],
                  [rng.choice([t, "\ud800"])]),
        # 13 : chaînes avec \x00, \r\n, <, &, #, ", ,
        _document(rng.choice(["a\x00b" + t, "<&>#" + t, '",' + t, "ligne\r\n" + t]),
                  rng.choice([[t], ["x\x00y"], ['<a href="x">&</a>'], ["# > - ,"]]),
                  rng.choice([[t], ["a,b"], ["c\x00d"], ["<item>&"]]))
        ,
        # 14 : clés supplémentaires
        _document(t, [t], [t]) | {rng.choice(["extra", "format", "x", "clé"]): t},
    ]


def generer_corps_malformes(seed: int = SEED, n: int = N_CORPS) -> list:
    """Génère exactement `n` corps malformés, déterministes pour `seed`."""
    rng = random.Random(seed)
    corps: list = []
    while len(corps) < n:
        familles = _familles(rng)
        for malade in familles:
            if len(corps) >= n:
                break
            corps.append(malade)
    return corps


def _refus_nomme(refus) -> bool:
    return (isinstance(refus, dict)
            and isinstance(refus.get("code"), str) and bool(refus["code"])
            and isinstance(refus.get("message"), str) and bool(refus["message"]))


def _resume(anomalies: list, limite: int = 8) -> str:
    morceaux = [f"{len(anomalies)} anomalie(s) :"]
    for a in anomalies[:limite]:
        morceaux.append(f"  - {a}")
    if len(anomalies) > limite:
        morceaux.append(f"  ... et {len(anomalies) - limite} autre(s)")
    return "\n".join(morceaux)


class TestFuzzFormatsRendre(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.formats = F.formats_ids()
        cls.corps = generer_corps_malformes()

    def test_registre_et_corpus_deterministe(self):
        self.assertEqual(self.formats, FORMATS_ATTENDUS)
        self.assertEqual(len(self.corps), N_CORPS)
        self.assertEqual(generer_corps_malformes(), self.corps)

    def test_fuzz_corps_malformes_sans_exception_ni_corruption(self):
        anomalies: list[str] = []
        for i, corps in enumerate(self.corps):
            for fid in self.formats:
                try:
                    r = F.rendre(corps, fid)
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(
                        f"corps {i} format {fid} : exception non rattrapée "
                        f"{type(exc).__name__}: {exc} (corps={corps!r})")
                    continue
                if not isinstance(r, dict):
                    anomalies.append(f"corps {i} format {fid} : retour non dict ({type(r).__name__})")
                    continue
                if not isinstance(r.get("ok"), bool):
                    anomalies.append(f"corps {i} format {fid} : ok non booléen ({r.get('ok')!r})")
                    continue
                if not r["ok"]:
                    if not _refus_nomme(r.get("refus")):
                        anomalies.append(
                            f"corps {i} format {fid} : refus non nommé ({r.get('refus')!r})")
                    continue
                # Une surface acceptée ne doit jamais être une sortie corrompue.
                surface = r.get("surface")
                if not isinstance(surface, str):
                    anomalies.append(f"corps {i} format {fid} : surface non textuelle ({surface!r})")
                    continue
                try:
                    relu = F.lire(surface, fid)
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(
                        f"corps {i} format {fid} : relecture exception "
                        f"{type(exc).__name__}: {exc}")
                    continue
                if not relu.get("ok"):
                    anomalies.append(
                        f"corps {i} format {fid} : surface acceptée illisible "
                        f"({relu.get('refus')!r}, corps={corps!r})")
                elif relu.get("corps") != corps:
                    anomalies.append(
                        f"corps {i} format {fid} : relecture infidèle "
                        f"(attendu={corps!r}, obtenu={relu.get('corps')!r})")
        self.assertEqual(anomalies, [], _resume(anomalies))

    def test_controle_negatif_douze_corps_invalides(self):
        corps_invalides = [
            None,
            [],
            "texte",
            10 ** 5000,
            {},
            {"type": "document"},
            _document("t", [], []) | {"extra": 1},
            _document("t", [], []) | {"type": "autre"},
            _document(123, [], []),
            _document("t", "pas une liste", []),
            _document("t", [1.5], []),
            _document("t", [], ["ok", 3]),
        ]
        self.assertEqual(len(corps_invalides), 12)
        anomalies: list[str] = []
        for i, corps in enumerate(corps_invalides):
            for fid in self.formats:
                try:
                    r = F.rendre(corps, fid)
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(
                        f"négatif {i} format {fid} : exception {type(exc).__name__}: {exc}")
                    continue
                if not isinstance(r, dict) or r.get("ok") is not False:
                    anomalies.append(
                        f"négatif {i} format {fid} : attendu refus, obtenu ok={r.get('ok') if isinstance(r, dict) else r!r}")
                elif not _refus_nomme(r.get("refus")):
                    anomalies.append(
                        f"négatif {i} format {fid} : refus non nommé {r.get('refus')!r}")
        self.assertEqual(anomalies, [], _resume(anomalies))

    def test_controle_positif_document_valide_rendu_relu(self):
        corps = _document(
            'Titre « été » & <balise> #1 "citée", avec virgule',
            ['Ligne avec < > & &amp; "guillemets", # dièse', "Retour\r\nligne et tab\tfin"],
            ["item, un", '<deux> & "trois"', "# pas un titre"],
        )
        attendue = F.empreinte(corps)
        anomalies: list[str] = []
        for fid in self.formats:
            r = F.rendre(corps, fid, langue="fr")
            if not r.get("ok"):
                anomalies.append(f"positif format {fid} : rendu refusé ({r.get('refus')!r})")
                continue
            surface = r.get("surface")
            if not isinstance(surface, str):
                anomalies.append(f"positif format {fid} : surface non textuelle ({surface!r})")
                continue
            rl = F.lire(surface, fid)
            if not rl.get("ok"):
                anomalies.append(f"positif format {fid} : relecture refusée ({rl.get('refus')!r})")
                continue
            if rl.get("corps") != corps:
                anomalies.append(
                    f"positif format {fid} : corps relu différent "
                    f"(attendu={corps!r}, obtenu={rl.get('corps')!r})")
            if rl.get("empreinte") != attendue:
                anomalies.append(f"positif format {fid} : empreinte relue différente")
            if rl.get("annotation", {}).get("format") != fid:
                anomalies.append(
                    f"positif format {fid} : annotation format={rl.get('annotation', {}).get('format')!r}")
        self.assertEqual(anomalies, [], _resume(anomalies))


if __name__ == "__main__":
    unittest.main(verbosity=2)
