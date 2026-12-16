#!/usr/bin/env python3
"""A270 — fuzz déterministe des surfaces de `detecte` et `interpreter`.

Génère ~300 surfaces aléatoires et adversariales (Unicode, commandes console,
JSON cassé/objets/valeurs arbitraires, guillemets cassés, `\\x00`, entiers
géants `10**5000`) et vérifie qu'aucune entrée ne produit d'exception non
rattrapée, que l'enveloppe est un dict à `ok` booléen, que tout refus est nommé,
que les réponses sont déterministes, qu'aucune variable ne fuit et que les
12 actions canoniques passent sur les 3 formats.
"""
from __future__ import annotations

import copy
import json
import pathlib
import random
import re
import shlex
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402

GRAINE = 20261216
N_SURFACES = 300
FORMATS = tuple(A.FORMATS_ACTION)
RE_CODE = re.compile(r"^[A-Z][A-Z0-9_]+$")

CLES_ENVELOPPE = {
    "schema", "version", "operation", "ok", "format", "surface", "corps",
    "annotation", "empreinte", "candidats", "refus", "trace", "cout",
    "capacite", "statut", "preconditions", "effets", "permissions",
    "confirmation", "idempotente", "annulable",
}

ACTIONS_CANONIQUES = [
    {"domaine": "morpion", "verbe": "jouer", "cible": "case:0", "parametres": {}},
    {"domaine": "morpion", "verbe": "jouer", "cible": "case:4", "parametres": {}},
    {"domaine": "morpion", "verbe": "placer", "cible": "case:8", "parametres": {}},
    {"domaine": "morpion", "verbe": "play", "cible": "case:2", "parametres": {}},
    {"domaine": "maths", "verbe": "calculer", "cible": "formule:1/3+1/6", "parametres": {}},
    {"domaine": "maths", "verbe": "calculer", "cible": "formule:2^3", "parametres": {}},
    {"domaine": "maths", "verbe": "evaluer", "cible": "formule:x^2+3x", "parametres": {}},
    {"domaine": "maths", "verbe": "compute", "cible": "formule:sqrt(144)", "parametres": {}},
    {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
     "parametres": {"de": "fr", "vers": "en", "texte": "Le chat dort."}},
    {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
     "parametres": {"de": "en", "vers": "fr", "texte": "The cat sleeps."}},
    {"domaine": "traduction", "verbe": "translate", "cible": "texte",
     "parametres": {"de": "fr", "vers": "de", "texte": "Le chat dort.", "mode": "auto"}},
    {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
     "parametres": {"de": "fr", "vers": "en", "texte": "Bonjour.", "mode": "natif"}},
]


def _surfaces_action(action: dict) -> dict[str, str]:
    """Construit les 3 surfaces (console, HTTP, UI) d'une action canonique."""
    ordre = ["texte", "de", "vers", "mode"]
    jetons = [
        f"{k}={shlex.quote(str(action['parametres'][k]))}"
        for k in ordre if k in action["parametres"]
    ]
    console = f"{action['verbe']} {action['cible']}"
    if jetons:
        console += " " + " ".join(jetons)
    http = json.dumps(
        {"domaine": action["domaine"], "verbe": action["verbe"],
         "cible": action["cible"], "parametres": action["parametres"]},
        ensure_ascii=False, sort_keys=True,
    )
    ui = json.dumps(
        {"evenement": "action", "domaine": action["domaine"],
         "verbe": action["verbe"], "cible": action["cible"],
         "parametres": action["parametres"]},
        ensure_ascii=False, sort_keys=True,
    )
    return {"commande-console": console, "requete-http": http, "evenement-ui": ui}


def _surfaces_fuzz() -> list[str]:
    """300 surfaces reproductibles avec `random.Random(20261216)`."""
    rng = random.Random(GRAINE)
    # littéral JSON exact de 10**5000 sans conversion int → str (limitée par Python)
    geant = "1" + "0" * 5000
    surfaces: list[str] = [
        "", " ", "   ", "\t\n", "\x00", "jouer\x00 case:4", "\x00\x00\x00",
        "jouer case:4", "placer case:8", "play case:0", "jouer case:9",
        "voler case:0", "calculer 1+1", "evaluer x^2+3x", "compute sqrt(144)",
        "jouer case:4 foo=1", "jouer case:4 foo", "jouer case:4 =1",
        "jouer case:4 a=1 a=2", "traduire texte de=fr vers=en texte=Le chat dort.",
        "traduire texte de=fr vers=en", "traduire texte de=fr vers=en texte=x mode=magique",
        "traduire texte de=fr vers=en texte='Bonjour le monde'",
        "traduire texte de=fr vers=en texte=\"citation interne\"",
        "traduire « texte » de=fr vers=en texte=Bonjour\u00a0!",
        "traduire texte de=fr vers=en texte=café\u0301 \U0001f600",
        "\"", "'", '"jouer case:4', "jouer 'case:4", "jouer \"case:4",
        "traduire texte de=fr vers=en texte=\"non fermé",
        "jouer \"case:4\\", "'", "''", "``", "\\", "é" * 1000,
        "{", "}", "{\"verbe\":", '{"verbe":"jouer","cible":"case:4"',
        "[1, 2, 3]", "42", "\"texte\"", "null", "true", "false",
        '{"verbe": "jouer", "cible": "case:4", }',
        '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}',
        '{"verbe":"jouer","cible":"case:4"}',
        '{"verbe":42,"cible":"case:4"}', '{"domaine":7,"verbe":"jouer","cible":"case:4"}',
        '{"verbe":"jouer","cible":"case:4","x":1}',
        '{"verbe":"jouer","cible":"case:4","parametres":[1,2]}',
        '{"verbe":"jouer","cible":"case:4","parametres":"texte"}',
        '{"verbe":"jouer","cible":"case:4","parametres":null}',
        '{"evenement":"action","domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}',
        '{"evenement":"clic","verbe":"jouer","cible":"case:4"}',
        '{"evenement":"action","verbe":"jouer","cible":"case:4","parametres":[]}',
        '{"verbe":"traduire","cible":"texte","parametres":{"de":"fr","vers":"en","texte":"x"}}',
        '{"verbe":"traduire","cible":"texte","parametres":{"de":"fr","vers":"en","texte":"x","mode":"magique"}}',
        '{"parametres":{"x":' + geant + '},"verbe":"jouer","cible":"case:4"}',
        '{"verbe":"jouer","cible":"case:4","parametres":{"x":' + geant + '}}',
        '[{"x":' + geant + '}]',
        '{"a":NaN,"b":Infinity,"c":-Infinity}',
        '{"verbe":"jouer","cible":"case:4","parametres":{"x":{"y":[1,{"z":null}]}}}',
        '{"clair":"\u00e9t\u00e9","verbe":"jouer","cible":"case:4"}',
        "jouer \ud800 case:4",
        '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{"x":"\ud800"}}',
    ]
    alphabet = (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        " .:/-_=+*^()[]{}'\"\\,;\t\n\x00éèêàçùôîïÉÀÇ«»€\u0301\u00a0"
        "\U0001f600\U0001f680"
    )
    verbes = ["jouer", "placer", "play", "calculer", "evaluer", "compute",
              "traduire", "translate", "voler", "inconnu", ""]
    cibles = ["case:0", "case:4", "case:8", "case:9", "case:x", "formule:1+1",
              "formule:x^2", "texte", "", "cible arbitraire"]
    cles = ["domaine", "verbe", "cible", "parametres", "evenement", "x",
            "surface", "in", "de", "vers", "texte", "mode"]
    vals = [
        "jouer", "morpion", "case:4", "texte", 42, -7, 3.14, True, False, None,
        "fr", "en", "magique", "\x00", "\u00e9t\u00e9", [1, 2], {"a": 1},
        geant[:200], "",
    ]

    def _valeur_aleatoire() -> object:
        tirage = rng.randrange(6)
        if tirage == 0:
            return rng.choice(vals)
        if tirage == 1:
            return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 20)))
        if tirage == 2:
            return rng.randint(-10 ** 9, 10 ** 9)
        if tirage == 3:
            return [rng.choice(vals) for _ in range(rng.randint(0, 4))]
        if tirage == 4:
            return {rng.choice(cles): rng.choice(vals) for _ in range(rng.randint(0, 4))}
        return rng.choice([True, False, None])

    while len(surfaces) < N_SURFACES:
        cat = rng.randrange(8)
        if cat == 0:
            n = rng.randint(0, 1000)
            surfaces.append("".join(rng.choice(alphabet) for _ in range(n)))
        elif cat == 1:
            v = rng.choice(verbes)
            c = rng.choice(cibles)
            jetons = []
            for _ in range(rng.randint(0, 4)):
                if rng.random() < 0.85:
                    jetons.append(f"{rng.choice(cles)}={_valeur_aleatoire()!r}"
                                  if rng.random() < 0.5
                                  else f"{rng.choice(cles)}={rng.choice(['fr', 'en', 'x', 'a b'])}")
                else:
                    jetons.append(str(_valeur_aleatoire()))
            surfaces.append(" ".join([v, c] + jetons))
        elif cat == 2:
            obj = {}
            for _ in range(rng.randint(0, 5)):
                obj[str(rng.choice(cles))] = _valeur_aleatoire()
            if rng.random() < 0.5:
                obj["verbe"] = rng.choice(verbes)
                obj["cible"] = rng.choice(cibles)
            surfaces.append(json.dumps(obj, ensure_ascii=False))
        elif cat == 3:
            obj = {"verbe": rng.choice(verbes), "cible": rng.choice(cibles),
                   "parametres": {rng.choice(cles): _valeur_aleatoire()
                                  for _ in range(rng.randint(0, 3))}}
            if rng.random() < 0.4:
                obj["domaine"] = rng.choice(["morpion", "maths", "traduction", "x", None])
            brut = json.dumps(obj, ensure_ascii=False)
            coupure = rng.randint(0, len(brut))
            surfaces.append(brut[:coupure])
        elif cat == 4:
            objet = {"evenement": rng.choice(["action", "clic", "ACTION", None, 1]),
                     "verbe": rng.choice(verbes), "cible": rng.choice(cibles)}
            if rng.random() < 0.7:
                objet["parametres"] = _valeur_aleatoire()
            surfaces.append(json.dumps(objet, ensure_ascii=False))
        elif cat == 5:
            v = rng.choice(verbes)
            c = rng.choice(cibles)
            inter = "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 30)))
            guillemet = rng.choice(["'", '"'])
            surfaces.append(f"{v} {c} texte={guillemet}{inter}")
        elif cat == 6:
            surfaces.append(json.dumps(
                {str(_valeur_aleatoire()): _valeur_aleatoire(),
                 "verbe": rng.choice(verbes), "cible": rng.choice(cibles)},
                ensure_ascii=False, default=str,
            ))
        else:
            n = rng.randint(0, 200)
            surfaces.append("".join(rng.choice(alphabet) for _ in range(n)) + geant[:5])
    return surfaces[:N_SURFACES]


def _code_refus(r: object) -> str | None:
    if not isinstance(r, dict):
        return None
    refus = r.get("refus")
    if not isinstance(refus, dict):
        return None
    code = refus.get("code")
    return code if isinstance(code, str) and RE_CODE.match(code) else None


class TestFuzzActionsDetection(unittest.TestCase):
    """Fuzz A270 : aucune exception, enveloppes saines, déterminisme, pas de fuite."""

    @classmethod
    def setUpClass(cls):
        cls.surfaces = _surfaces_fuzz()

    def _verifier_enveloppe(self, r: object, contexte: str, anomalies: list[str],
                            interpreter: bool = True) -> None:
        if not isinstance(r, dict):
            anomalies.append(f"{contexte} : enveloppe non dict ({type(r).__name__})")
            return
        if not isinstance(r.get("ok"), bool):
            anomalies.append(f"{contexte} : ok non booléen ({r.get('ok')!r})")
        cles = set(r) - CLES_ENVELOPPE
        if cles:
            anomalies.append(f"{contexte} : clés d'enveloppe fuitées/inconnues {sorted(cles)}")
        if r.get("ok") is True and not interpreter:
            if r.get("format") not in FORMATS:
                anomalies.append(f"{contexte} : format détecté hors formats {r.get('format')!r}")
            return
        if r.get("ok") is True:
            corps = r.get("corps")
            annotation = r.get("annotation")
            empreinte = r.get("empreinte")
            if not isinstance(corps, dict):
                anomalies.append(f"{contexte} : corps non dict quand ok true")
            else:
                try:
                    A.valide_corps(corps)
                    if hasattr(A, "empreinte") and A.empreinte(corps) != empreinte:
                        anomalies.append(f"{contexte} : empreinte incohérente avec le corps")
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(f"{contexte} : corps invalide ({type(exc).__name__}: {exc})")
            if not isinstance(annotation, dict):
                anomalies.append(f"{contexte} : annotation non dict quand ok true")
            else:
                try:
                    A.valide_annotation(annotation)
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(
                        f"{contexte} : annotation invalide ({type(exc).__name__}: {exc})")
            if not (isinstance(empreinte, str) and empreinte):
                anomalies.append(f"{contexte} : empreinte absente/vide quand ok true")
        else:
            if _code_refus(r) is None:
                anomalies.append(f"{contexte} : refus non nommé ({r.get('refus')!r})")

    def test_fuzz_300_surfaces(self):
        """300 surfaces × détection et interprétation (3 formats + formats invalides)."""
        surfaces = self.surfaces
        self.assertEqual(len(surfaces), N_SURFACES)
        etat_modules_avant = set(A.__dict__)
        capacites_avant = copy.deepcopy(A.charger_capacites())
        anomalies: list[str] = []

        for i, surface in enumerate(surfaces):
            etiquette = f"s#{i}({ascii(surface[:40])} len={len(surface)})"
            # --- detecte : pas d'exception, enveloppe saine, déterminisme
            try:
                d1 = A.detecte(surface)
                d2 = A.detecte(surface)
            except Exception as exc:  # noqa: BLE001
                anomalies.append(f"{etiquette} detecte EXCEPTION {type(exc).__name__}: {exc}")
                d1 = d2 = None
            if d1 is not None:
                self._verifier_enveloppe(d1, f"{etiquette} detecte", anomalies,
                                         interpreter=False)
                if d1.get("ok") is True and not (
                        isinstance(d1.get("candidats"), list) and d1["candidats"]):
                    anomalies.append(f"{etiquette} detecte : ok true sans candidats")
                if json.dumps(d1, sort_keys=True, default=str) != json.dumps(
                        d2, sort_keys=True, default=str):
                    anomalies.append(f"{etiquette} detecte : non déterministe")

            # --- interpreter : 3 formats d'action + format inconnu/dict/None
            formats_a_tester = list(FORMATS) + ["format-inconnu", {"format": 1}, None]
            for fmt in formats_a_tester:
                nom_fmt = fmt if isinstance(fmt, str) else type(fmt).__name__
                ctx = f"{etiquette} {nom_fmt}"
                try:
                    r1 = A.interpreter(surface, fmt)
                    r2 = A.interpreter(surface, fmt)
                except Exception as exc:  # noqa: BLE001
                    anomalies.append(f"{ctx} interpreter EXCEPTION {type(exc).__name__}: {exc}")
                    continue
                self._verifier_enveloppe(r1, ctx, anomalies)
                if r1.get("ok") is True and isinstance(fmt, str) and fmt in FORMATS:
                    if r1.get("format") != fmt:
                        anomalies.append(f"{ctx} : format d'enveloppe {r1.get('format')!r}")
                if not isinstance(fmt, str):
                    if r1.get("ok") is not False or _code_refus(r1) != "FORMAT_ACTION_INCONNU":
                        anomalies.append(f"{ctx} : format {nom_fmt} non refusé nommément")
                elif fmt not in FORMATS:
                    if r1.get("ok") is not False or _code_refus(r1) != "FORMAT_ACTION_INCONNU":
                        anomalies.append(f"{ctx} : format inconnu non refusé nommément")
                if json.dumps(r1, sort_keys=True, default=str) != json.dumps(
                        r2, sort_keys=True, default=str):
                    anomalies.append(f"{ctx} : non déterministe")

        # aucune fuite de variable ni mutation du registre de capacités
        if set(A.__dict__) != etat_modules_avant:
            nouveaux = sorted(set(A.__dict__) - etat_modules_avant)
            anomalies.append(f"fuite de variable dans actions : {nouveaux}")
        if A.charger_capacites() != capacites_avant:
            anomalies.append("registre de capacités muté par le fuzz")

        if anomalies:
            self.fail(
                f"{len(anomalies)} anomalie(s) sur {N_SURFACES} surfaces ; "
                f"exemples : " + " | ".join(anomalies[:8])
            )

    def test_controles_negatifs(self):
        """Format dict/None et surface non str → refus nommé, jamais d'exception."""
        for mauvais_format in ({}, None, 42, [], "inconnu", "", "COMMANDE-CONSOLE"):
            with self.subTest(format=mauvais_format):
                r = A.interpreter("jouer case:4", mauvais_format)
                self.assertIsInstance(r, dict)
                self.assertIs(r["ok"], False)
                self.assertEqual(_code_refus(r), "FORMAT_ACTION_INCONNU")

        for surface_non_texte in (None, 42, {}, [], b"jouer case:4"):
            with self.subTest(surface=surface_non_texte):
                r = A.interpreter(surface_non_texte, "commande-console")
                self.assertIsInstance(r, dict)
                self.assertIs(r["ok"], False)
                self.assertEqual(_code_refus(r), "FORMAT_ILLISIBLE")
                r2 = A.interpreter(surface_non_texte, None)
                self.assertIs(r2["ok"], False)
                self.assertEqual(_code_refus(r2), "FORMAT_ILLISIBLE")
                d = A.detecte(surface_non_texte)
                self.assertIsInstance(d, dict)
                self.assertIs(d["ok"], False)
                self.assertEqual(_code_refus(d), "FORMAT_ILLISIBLE")

    def test_controles_positifs_12_actions_canoniques(self):
        """Les 12 actions canoniques passent ok sur les 3 formats, corps/annotation valides."""
        self.assertEqual(len(ACTIONS_CANONIQUES), 12)
        for action in ACTIONS_CANONIQUES:
            surfaces = _surfaces_action(action)
            empreintes = set()
            for fmt in FORMATS:
                with self.subTest(action=action["cible"], format=fmt):
                    surface = surfaces[fmt]
                    r = A.interpreter(surface, fmt)
                    self.assertIsInstance(r, dict)
                    self.assertIs(r["ok"], True, msg=f"refus : {r.get('refus')!r}")
                    self.assertIsInstance(r.get("corps"), dict)
                    self.assertIsInstance(r.get("annotation"), dict)
                    self.assertIsInstance(r.get("empreinte"), str)
                    self.assertTrue(r["empreinte"])
                    A.valide_corps(r["corps"])
                    A.valide_annotation(r["annotation"])
                    if hasattr(A, "empreinte"):
                        self.assertEqual(r["empreinte"], A.empreinte(r["corps"]))
                    empreintes.add(r["empreinte"])
            with self.subTest(action=action["cible"], parite=True):
                self.assertEqual(len(empreintes), 1,
                                 msg=f"empreinte variable selon le format : {empreintes}")


if __name__ == "__main__":
    unittest.main()
