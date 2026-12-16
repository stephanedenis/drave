#!/usr/bin/env python3
"""test_proprietes_core.py — A20b : tests de propriétés du noyau interactions.

Propriétés visées (contrat réel des modules, sans dépendance externe) :
- actions : surfaces valides/invalides, refus nommés sans exception, cohérence
  corps/annotation, parité d'empreinte entre surfaces et synonymes ;
- socle : déterminisme (id/sha/corps), fidélité décodage, diff(x, x) vide,
  cohérence des patchs/candidats, refus nommés de dictionnaire/version ;
- interaction : rejeu déterministe, empreinte d'état final stable, refus sans
  effet sur l'état courant (hors transitions explicites du contrat), parents et
  statuts explicites, statuts terminaux qui ne repartent pas seuls.

Tout est déterministe : une graine fixe (random.Random(20261216)) décide de
l'ordre de parcours des cas. Aucun accès réseau, aucun fichier temporaire.
"""
from __future__ import annotations

import copy
import hashlib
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
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402

GRAINE = 20261216
FORMATS_ACTION = ("commande-console", "requete-http", "evenement-ui")


def _rng() -> random.Random:
    """Une graine neuve par test : l'ordre ne dépend pas de l'ordre des tests."""
    return random.Random(GRAINE)


def _surfaces_action(action: dict) -> dict[str, str]:
    """Construit les trois surfaces publiques d'une action déclarative."""
    params = action["parametres"]
    jetons = [f"{cle}={shlex.quote(str(params[cle]))}" for cle in sorted(params)]
    console = " ".join([action["verbe"], action["cible"], *jetons])
    base = {
        "domaine": action["domaine"],
        "verbe": action["verbe"],
        "cible": action["cible"],
        "parametres": params,
    }
    http = json.dumps(base, ensure_ascii=False, sort_keys=True)
    ui = json.dumps({"evenement": "action", **base}, ensure_ascii=False, sort_keys=True)
    return {
        "commande-console": console,
        "requete-http": http,
        "evenement-ui": ui,
    }


# 8 actions déclaratives × 3 surfaces = 24 surfaces valides.
ACTIONS_VALIDES = [
    {
        "nom": "morpion_jouer_case0",
        "domaine": "morpion", "verbe": "jouer", "cible": "case:0",
        "parametres": {},
        "attendu": {"domaine": "morpion", "verbe": "jouer",
                    "cible": "case:0", "parametres": {}},
    },
    {
        "nom": "morpion_jouer_case4",
        "domaine": "morpion", "verbe": "jouer", "cible": "case:4",
        "parametres": {},
        "attendu": {"domaine": "morpion", "verbe": "jouer",
                    "cible": "case:4", "parametres": {}},
    },
    {
        "nom": "morpion_synonyme_play_case2",
        "domaine": "morpion", "verbe": "play", "cible": "case:2",
        "parametres": {},
        "attendu": {"domaine": "morpion", "verbe": "jouer",
                    "cible": "case:2", "parametres": {}},
    },
    {
        "nom": "maths_calculer_fraction",
        "domaine": "maths", "verbe": "calculer", "cible": "formule:1/3+1/6",
        "parametres": {},
        "attendu": {"domaine": "maths", "verbe": "calculer",
                    "cible": "formule:1/3+1/6", "parametres": {}},
    },
    {
        "nom": "maths_synonyme_compute_sqrt",
        "domaine": "maths", "verbe": "compute", "cible": "formule:sqrt(144)",
        "parametres": {},
        "attendu": {"domaine": "maths", "verbe": "calculer",
                    "cible": "formule:sqrt(144)", "parametres": {}},
    },
    {
        "nom": "maths_evaluer_polynome",
        "domaine": "maths", "verbe": "evaluer", "cible": "formule:x^2+3x",
        "parametres": {},
        "attendu": {"domaine": "maths", "verbe": "calculer",
                    "cible": "formule:x^2+3x", "parametres": {}},
    },
    {
        "nom": "traduction_traduire_mode_auto",
        "domaine": "traduction", "verbe": "traduire", "cible": "texte",
        "parametres": {"de": "fr", "vers": "en", "texte": "Le chat dort.",
                       "mode": "auto"},
        "attendu": {
            "domaine": "traduction", "verbe": "traduire", "cible": "texte",
            "parametres": {"de": "fr", "vers": "en", "texte": "Le chat dort.",
                           "mode": "auto"},
        },
    },
    {
        "nom": "traduction_synonyme_translate_sans_mode",
        "domaine": "traduction", "verbe": "translate", "cible": "texte",
        "parametres": {"de": "en", "vers": "fr", "texte": "The cat sleeps."},
        "attendu": {
            "domaine": "traduction", "verbe": "traduire", "cible": "texte",
            "parametres": {"de": "en", "vers": "fr", "texte": "The cat sleeps."},
        },
    },
]

# 12 surfaces invalides : chacune doit rendre un refus nommé, sans exception.
SURFACES_INVALIDES = [
    ("verbe_inconnu", "voler case:0", "commande-console", "ACTION_INCONNUE"),
    ("cible_morpion_hors_borne", "jouer case:9", "commande-console", "CIBLE_INVALIDE"),
    ("cible_maths_vide", "calculer formule:", "commande-console", "CIBLE_INVALIDE"),
    ("parametre_manquant", "traduire texte de=fr vers=en", "commande-console",
     "PARAMETRE_MANQUANT"),
    ("parametre_hors_enum",
     "traduire texte de=fr vers=en texte=x mode=magique", "commande-console",
     "PARAMETRE_INVALIDE"),
    ("parametre_inconnu", "jouer case:4 foo=1", "commande-console", "PARAMETRE_INCONNU"),
    ("format_action_inconnu", "jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
    ("json_illisible", "{", "requete-http", "FORMAT_ILLISIBLE"),
    ("http_cle_inconnue", '{"verbe":"jouer","cible":"case:4","x":1}',
     "requete-http", "FORMAT_ILLISIBLE"),
    ("ui_evenement_invalide",
     '{"evenement":"autre","verbe":"jouer","cible":"case:4"}',
     "evenement-ui", "FORMAT_ILLISIBLE"),
    ("console_jeton_sans_egal", "jouer case:4 a", "commande-console", "FORMAT_ILLISIBLE"),
    ("surface_non_textuelle", 123, "commande-console", "FORMAT_ILLISIBLE"),
]

# 25 textes déterministes variés : Unicode, ponctuation, espaces, mots inconnus.
TEXTES_SOCLE = [
    "Le chat dort.",
    "Le chien mange la souris.",
    "Le chat dort à Paris.",
    "Le dragon dort.",
    "Le dragon boit du thé.",
    "Élève, où vas-tu ?",
    "L'été, c'est déjà fini…",
    "naïve façade — garçon",
    "« Citation » (parenthèses) [crochets]",
    "你好，世界！",
    "Привет, мир!",
    "مرحبا بالعالم",
    "café\tthé\nsucre",
    "   espaces   multiples   ",
    "!!! ??? ...",
    "a-b_c/d",
    "😀 emoji et ponctuation",
    "42 + 17 = 59",
    "Le chat 🐈 dort sur le toit.",
    "x² + y² = z²",
    "e\u0301 decomposed",
    "mot-inconnu zzzz",
    "ﬁ ligature",
    "a" * 200,
    "Le chat dort.\r\n",
]

HEX64 = re.compile(r"^[0-9a-f]{64}$")


class TestProprietesActions(unittest.TestCase):
    def _surfaces_valides(self, action: dict) -> dict[str, str]:
        return _surfaces_action(action)

    def _interpreter_sans_exception(self, surface, format_id: str) -> dict:
        try:
            return A.interpreter(surface, format_id)
        except Exception as exc:  # noqa: BLE001 - la propriété est « jamais d'exception »
            self.fail(
                f"A.interpreter a levé {type(exc).__name__}: {exc} "
                f"pour surface={surface!r}, format={format_id!r}"
            )

    def test_surfaces_valides_coherentes_et_parite(self):
        rng = _rng()
        actions = list(ACTIONS_VALIDES)
        rng.shuffle(actions)
        vus = 0
        for action in actions:
            surfaces = self._surfaces_valides(action)
            empreintes = {}
            for fid in FORMATS_ACTION:
                surface = surfaces[fid]
                r = self._interpreter_sans_exception(surface, fid)
                vus += 1
                self.assertTrue(r["ok"], (action["nom"], fid, r.get("refus")))
                self.assertIsNone(r["refus"], (action["nom"], fid))
                self.assertEqual(r["schema"], "drave.action")
                self.assertEqual(r["version"], 1)
                self.assertEqual(r["operation"], "interpreter")
                self.assertEqual(r["format"], fid)
                self.assertEqual(r["surface"], surface)

                corps = r["corps"]
                self.assertIsInstance(corps, dict)
                self.assertEqual(
                    corps,
                    {"domaine": action["attendu"]["domaine"], "nature": "action",
                     "verbe": action["attendu"]["verbe"],
                     "cible": action["attendu"]["cible"],
                     "parametres": action["attendu"]["parametres"]},
                    (action["nom"], fid),
                )
                self.assertEqual(r["empreinte"], empreinte(corps), (action["nom"], fid))
                self.assertEqual(r["statut"], "hypothese")
                self.assertIsInstance(r["capacite"], str)
                self.assertTrue(r["capacite"])
                self.assertIsInstance(r["confirmation"], bool)
                self.assertIsInstance(r["idempotente"], bool)
                self.assertIsInstance(r["annulable"], bool)
                self.assertIsInstance(r["preconditions"], list)
                self.assertIsInstance(r["effets"], list)
                self.assertIsInstance(r["permissions"], list)

                annotation = r["annotation"]
                self.assertIsInstance(annotation, dict)
                self.assertEqual(annotation.get("format"), fid, (action["nom"], fid))
                self.assertEqual(annotation.get("source"), "codec-action")
                self.assertEqual(annotation.get("langue"), "und")
                self.assertEqual(annotation.get("confiance"), 1.0)
                self.assertEqual(
                    annotation.get("surface_sha256"),
                    empreinte({"surface": surface}),
                    (action["nom"], fid),
                )
                self.assertEqual(
                    r["cout"].get("octets"), len(surface.encode("utf-8")),
                    (action["nom"], fid),
                )
                self.assertTrue(r["trace"], (action["nom"], fid))
                self.assertEqual(r["trace"][0], {"etape": "codec", "format": fid})
                empreintes[fid] = r["empreinte"]

                # idempotence : réinterpréter la même surface donne le même corps/empreinte
                r2 = self._interpreter_sans_exception(surface, fid)
                self.assertTrue(r2["ok"], (action["nom"], fid))
                self.assertEqual(r2["corps"], corps, (action["nom"], fid))
                self.assertEqual(r2["empreinte"], r["empreinte"], (action["nom"], fid))

            self.assertEqual(
                len(set(empreintes.values())), 1,
                f"parité des surfaces rompue pour {action['nom']} : {empreintes}",
            )
        self.assertEqual(vus, len(ACTIONS_VALIDES) * len(FORMATS_ACTION))

    def test_synonymes_meme_empreinte_sur_trois_formats(self):
        rng = _rng()
        paires = [
            ("jouer case:4", "play case:4", "commande-console"),
            ('{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}',
             '{"domaine":"morpion","verbe":"play","cible":"case:4","parametres":{}}',
             "requete-http"),
            ('{"evenement":"action","domaine":"maths","verbe":"calculer","cible":"formule:2^3","parametres":{}}',
             '{"evenement":"action","domaine":"maths","verbe":"compute","cible":"formule:2^3","parametres":{}}',
             "evenement-ui"),
        ]
        rng.shuffle(paires)
        for surface_a, surface_b, fid in paires:
            ra = self._interpreter_sans_exception(surface_a, fid)
            rb = self._interpreter_sans_exception(surface_b, fid)
            self.assertTrue(ra["ok"], (surface_a, fid, ra.get("refus")))
            self.assertTrue(rb["ok"], (surface_b, fid, rb.get("refus")))
            self.assertEqual(ra["empreinte"], rb["empreinte"], (surface_a, surface_b))
            self.assertEqual(ra["corps"], rb["corps"], (surface_a, surface_b))

    def test_surfaces_invalides_refus_nommes_sans_exception(self):
        rng = _rng()
        cas = list(SURFACES_INVALIDES)
        rng.shuffle(cas)
        for nom, surface, fid, code in cas:
            with self.subTest(cas=nom, format=fid):
                r = self._interpreter_sans_exception(surface, fid)
                self.assertIsInstance(r, dict)
                self.assertFalse(r["ok"], (nom, surface, fid))
                self.assertEqual(r["schema"], "drave.action")
                self.assertEqual(r["version"], 1)
                self.assertEqual(r["operation"], "interpreter")
                self.assertEqual(r["format"], fid)
                self.assertIsInstance(r["refus"], dict, (nom, r))
                self.assertEqual(r["refus"].get("code"), code, (nom, r["refus"]))
                self.assertIsInstance(r["refus"].get("message"), str)
                self.assertTrue(r["refus"]["message"], (nom, r["refus"]))
                self.assertIsNone(r["corps"], (nom, r))
                self.assertIsNone(r["empreinte"], (nom, r))


class TestProprietesSocle(unittest.TestCase):
    def test_determinisme_fidelite_diff_et_patchs(self):
        self.assertEqual(len(TEXTES_SOCLE), 25)
        rng = _rng()
        textes = list(TEXTES_SOCLE)
        rng.shuffle(textes)
        socle = S.Socle()
        enregistres: dict[str, dict] = {}
        attendus_candidats: dict[str, set[str]] = {}

        for texte in textes:
            r1 = socle.enregistrer(texte, langue="fr")
            self.assertTrue(r1["ok"], (texte, r1.get("refus")))
            obj1 = r1["objet"]
            self.assertIsInstance(obj1, dict)
            # même texte, autre langue : annotation différente, id/sha/corps identiques
            r2 = socle.enregistrer(texte, langue="en")
            self.assertTrue(r2["ok"], (texte, r2.get("refus")))
            obj2 = r2["objet"]
            self.assertEqual(obj1["id"], obj2["id"], texte)
            self.assertEqual(obj1["sha256"], obj2["sha256"], texte)
            self.assertEqual(obj1["corps"], obj2["corps"], texte)

            sha = obj1["sha256"]
            self.assertRegex(sha, HEX64, texte)
            self.assertEqual(obj1["id"], "sha256:" + sha, texte)
            self.assertEqual(sha, empreinte(obj1["corps"]), texte)
            self.assertEqual(obj1["schema"], "drave.objet", texte)
            self.assertEqual(obj1["version"], 1, texte)

            annotation = obj1["annotation"]
            self.assertEqual(annotation["longueur_source"], len(texte), texte)
            self.assertEqual(annotation["unites"], len(obj1["corps"]["unites"]), texte)
            self.assertEqual(annotation["patchs"], len(obj1["corps"]["patchs"]), texte)
            self.assertGreaterEqual(annotation["couverture"], 0, texte)
            self.assertLessEqual(annotation["couverture"], 1, texte)
            self.assertEqual(obj1["dictionnaire"]["version"], socle.version, texte)
            self.assertEqual(
                obj1["provenance"]["dictionnaire_version"], socle.version, texte
            )

            # fidélité : decoder(enregistrer(t)) rend exactement t, par objet et par id
            d_objet = socle.decoder(obj1)
            self.assertTrue(d_objet["ok"], (texte, d_objet.get("refus")))
            self.assertEqual(d_objet["texte"], texte, texte)
            d_id = socle.decoder(obj1["id"])
            self.assertTrue(d_id["ok"], (texte, d_id.get("refus")))
            self.assertEqual(d_id["texte"], texte, texte)

            # diff(x, x) vide (par objet et par id)
            for a, b in ((obj1, obj1), (obj1["id"], obj1["id"])):
                d = socle.diff(a, b)
                self.assertTrue(d["ok"], (texte, d.get("refus")))
                self.assertTrue(d["identiques"], texte)
                self.assertTrue(d["corps_identiques"], texte)
                self.assertEqual(d["diff"], [], texte)

            # patchs cohérents avec le texte source et le nombre annoncé
            n_patchs = len(obj1["corps"]["patchs"])
            self.assertEqual(r1["patchs"], n_patchs, texte)
            self.assertEqual(bool(r1["candidat"]), n_patchs > 0, texte)
            positions = set()
            for patch in obj1["corps"]["patchs"]:
                self.assertIsInstance(patch, dict, texte)
                self.assertEqual(
                    set(patch), {"position", "ecart", "raison", "contenu"}, texte
                )
                self.assertIsInstance(patch["ecart"], str, texte)
                self.assertTrue(patch["ecart"], texte)
                self.assertIn(patch["ecart"], texte, (texte, patch))
                self.assertIsInstance(patch["position"], int, texte)
                self.assertNotIn(patch["position"], positions, texte)
                positions.add(patch["position"])
                self.assertEqual(
                    patch["contenu"],
                    {"type": "unite", "position": patch["position"]},
                    (texte, patch),
                )

            enregistres[obj1["id"]] = obj1
            if n_patchs > 0:
                attendus_candidats[obj1["id"]] = {
                    p["ecart"] for p in obj1["corps"]["patchs"]
                }

        # déterminisme entre deux instances indépendantes
        socle_bis = S.Socle()
        for texte in TEXTES_SOCLE[:5]:
            r_bis = socle_bis.enregistrer(texte, langue="fr")
            self.assertTrue(r_bis["ok"], texte)
            r_ref = socle.enregistrer(texte, langue="fr")
            self.assertTrue(r_ref["ok"], texte)
            self.assertEqual(r_bis["objet"]["id"], r_ref["objet"]["id"], texte)
            self.assertEqual(r_bis["objet"]["sha256"], r_ref["objet"]["sha256"], texte)
            self.assertEqual(r_bis["objet"]["corps"], r_ref["objet"]["corps"], texte)

        # candidats : exactement les objets porteurs de patchs, avec écarts triés
        c = socle.candidats()
        self.assertTrue(c["ok"], c)
        self.assertEqual(c["n"], len(c["candidats"]), c)
        self.assertEqual(
            [x["id"] for x in c["candidats"]], sorted(attendus_candidats), c
        )
        for cand in c["candidats"]:
            oid = cand["id"]
            self.assertIn(oid, enregistres)
            obj = enregistres[oid]
            self.assertEqual(cand["patchs"], len(obj["corps"]["patchs"]), oid)
            self.assertEqual(cand["ecarts"], sorted(attendus_candidats[oid]), oid)
            self.assertEqual(cand["ecarts"], sorted(set(cand["ecarts"])), oid)
            self.assertGreater(cand["patchs"], 0, oid)

    def test_refus_dictionnaire_et_version_nommes(self):
        socle = S.Socle()
        r = socle.enregistrer("Le chat dort.", langue="fr")
        self.assertTrue(r["ok"], r)
        obj = r["objet"]

        # dictionnaire invalide / inconnu : refus nommé, sans exception
        for dico_invalide in (
            {"schema": "drave.dictionnaire"},
            {"schema": "drave.dictionnaire", "version": 2},
            None,
        ):
            if dico_invalide is None:
                bad = copy.deepcopy(socle.dictionnaire)
                bad["version"] = 2
            else:
                bad = dico_invalide
            v = socle.versionner(bad)
            self.assertFalse(v["ok"], bad)
            self.assertEqual(v["refus"]["code"], "DICTIONNAIRE_INVALIDE", v["refus"])
            d = socle.decoder(obj, bad)
            self.assertFalse(d["ok"], bad)
            self.assertEqual(d["refus"]["code"], "DICTIONNAIRE_INVALIDE", d["refus"])

        # dictionnaire valide mais version différente de celle de l'objet
        alt = copy.deepcopy(socle.dictionnaire)
        alt["nom"] = "socle-v1-alt"
        alt["nipada"]["contenus"] = list(alt["nipada"]["contenus"]) + ["dragon-test"]
        version_alt = socle.versionner(alt)
        self.assertTrue(version_alt["ok"], version_alt)
        self.assertNotEqual(version_alt["version_dictionnaire"], socle.version)
        d_alt = socle.decoder(obj, alt)
        self.assertFalse(d_alt["ok"], d_alt)
        self.assertEqual(d_alt["refus"]["code"], "VERSION_DICTIONNAIRE", d_alt["refus"])

        # objet inconnu et dictionnaire dupliqué : refus nommés
        inconnu = socle.decoder("sha256:" + "0" * 64)
        self.assertFalse(inconnu["ok"], inconnu)
        self.assertEqual(inconnu["refus"]["code"], "OBJET_INCONNU", inconnu["refus"])
        dup = copy.deepcopy(socle.dictionnaire)
        dup["noyau"]["structures"] = list(dup["noyau"]["structures"]) + [
            dup["noyau"]["structures"][0]
        ]
        v_dup = socle.versionner(dup)
        self.assertFalse(v_dup["ok"], v_dup)
        self.assertEqual(v_dup["refus"]["code"], "DICTIONNAIRE_INVALIDE", v_dup["refus"])


def _demande_morpion(case: int = 4) -> dict:
    return {"type": "demande", "surface": f"jouer case:{case}",
            "format": "commande-console"}


def _demande_traduction() -> dict:
    return {
        "type": "demande",
        "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
        "format": "commande-console",
    }


def _candidats_clarification() -> list[dict]:
    ra = A.interpreter("jouer case:4", "commande-console")
    rb = A.interpreter("calculer formule:1/2+1/3", "commande-console")
    rt = A.interpreter(
        "traduire texte de=fr vers=en texte='Le chat dort.'", "commande-console"
    )
    for r in (ra, rb, rt):
        if not r["ok"]:
            raise AssertionError(f"candidat d'action invalide : {r.get('refus')}")
    return [ra, rb, rt]


class TestProprietesInteraction(unittest.TestCase):
    def _sequences(self) -> list[tuple[str, list[dict]]]:
        ra, rb, rt = _candidats_clarification()
        return [
            ("demande_settled", [_demande_morpion(4)]),
            ("demande_confirmation_acceptee",
             [_demande_traduction(), {"type": "confirmation", "confirme": True}]),
            ("demande_confirmation_refusee",
             [_demande_traduction(), {"type": "confirmation", "confirme": False}]),
            ("clarification_choix_settled",
             [{"type": "demande", "candidats": [ra, rb]},
              {"type": "choix", "choix": "c1"}]),
            ("clarification_choix_confirmation",
             [{"type": "demande", "candidats": [ra, rt]},
              {"type": "choix", "choix": "c2"},
              {"type": "confirmation", "confirme": True}]),
            ("annulation_retour_parent",
             [_demande_morpion(0), {"type": "annulation"}]),
            ("interruption_puis_refus",
             [{"type": "interruption"}, _demande_morpion(1)]),
            ("interruption_annulation",
             [{"type": "interruption"}, {"type": "annulation"}]),
            ("refus_inefficaces",
             [{"type": "manger"},
              {"type": "choix", "choix": "c1"},
              {"type": "confirmation", "confirme": True},
              {"type": "annulation"},
              {"type": "demande", "surface": "voler case:0",
               "format": "commande-console"},
              _demande_morpion(4)]),
            ("demande_http",
             [{"type": "demande",
               "surface": '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}',
               "format": "requete-http"}]),
        ]

    def test_rejeu_deterministe_et_meme_empreinte_finale(self):
        rng = _rng()
        sequences = self._sequences()
        rng.shuffle(sequences)
        for nom, seq in sequences:
            with self.subTest(sequence=nom):
                r1 = I.rejouer(seq)
                r2 = I.rejouer(seq)
                self.assertEqual(len(r1), len(seq), nom)
                self.assertEqual(r1, r2, nom)
                self.assertEqual(
                    json.dumps(r1, ensure_ascii=False, sort_keys=True),
                    json.dumps(r2, ensure_ascii=False, sort_keys=True),
                    nom,
                )
                self.assertTrue(r1, nom)
                final1, final2 = r1[-1]["etat"], r2[-1]["etat"]
                self.assertEqual(final1, final2, nom)
                self.assertRegex(final1["empreinte"], HEX64, nom)
                self.assertEqual(final1["empreinte"], final2["empreinte"], nom)
                self.assertEqual(
                    final1["empreinte"], I.empreinte_etat(final1["candidats"]), nom
                )

    def test_refus_sans_effet_sur_etat_courant(self):
        ra, rb, _ = _candidats_clarification()
        scenarios = [
            ("racine_evenement_inconnu", [], {"type": "manger"},
             "EVENEMENT_INCONNU"),
            ("racine_evenement_non_objet", [], None, "EVENEMENT_INVALIDE"),
            ("racine_evenement_sans_type", [], {}, "EVENEMENT_INVALIDE"),
            ("racine_evenement_invalide", [], {"type": "demande"},
             "EVENEMENT_INVALIDE"),
            ("racine_cle_inconnue", [],
             {"type": "demande", "surface": "jouer case:4",
              "format": "commande-console", "extra": 1},
             "EVENEMENT_INVALIDE"),
            ("racine_confirmation_sans_attente", [],
             {"type": "confirmation", "confirme": True},
             "CONFIRMATION_SANS_ATTENTE"),
            ("racine_choix_sans_attente", [], {"type": "choix", "choix": "c1"},
             "CHOIX_SANS_ATTENTE"),
            ("racine_annulation", [], {"type": "annulation"}, "RIEN_A_ANNULER"),
            ("racine_action_invalide", [],
             {"type": "demande", "surface": "voler case:0",
              "format": "commande-console"},
             "ACTION_INCONNUE"),
            ("racine_candidats_vides", [],
             {"type": "demande", "candidats": []}, "CANDIDAT_INVALIDE"),
            ("clarification_choix_inconnu",
             [{"type": "demande", "candidats": [ra, rb]}],
             {"type": "choix", "choix": "c9"}, "CHOIX_INCONNU"),
            ("confirmation_confirme_non_bool", [_demande_traduction()],
             {"type": "confirmation", "confirme": "oui"}, "EVENEMENT_INVALIDE"),
            ("confirmation_sans_attente_apres_settled", [_demande_morpion(4)],
             {"type": "confirmation", "confirme": True},
             "CONFIRMATION_SANS_ATTENTE"),
            ("choix_sans_attente_apres_settled", [_demande_morpion(4)],
             {"type": "choix", "choix": "c1"}, "CHOIX_SANS_ATTENTE"),
            ("interrompu_demande", [{"type": "interruption"}],
             _demande_morpion(1), "SESSION_ARRETEE"),
            ("interrompu_choix", [{"type": "interruption"}],
             {"type": "choix", "choix": "c1"}, "SESSION_ARRETEE"),
            ("interrompu_confirmation", [{"type": "interruption"}],
             {"type": "confirmation", "confirme": True}, "SESSION_ARRETEE"),
            ("interrompu_interruption", [{"type": "interruption"}],
             {"type": "interruption"}, "SESSION_ARRETEE"),
        ]
        rng = _rng()
        rng.shuffle(scenarios)
        for nom, preparatifs, evt, code in scenarios:
            with self.subTest(cas=nom):
                s = I.Session()
                for p in preparatifs:
                    rp = s.evenement(p)
                    self.assertTrue(rp["ok"], (nom, p, rp.get("refus")))
                avant = s.courant()
                try:
                    r = s.evenement(evt)
                except Exception as exc:  # noqa: BLE001
                    self.fail(
                        f"Session.evenement a levé {type(exc).__name__}: {exc} "
                        f"pour {evt!r}"
                    )
                self.assertFalse(r["ok"], (nom, r))
                self.assertEqual(r["refus"]["code"], code, (nom, r["refus"]))
                apres = s.courant()
                self.assertEqual(apres, avant, nom)
                self.assertEqual(r["etat"], avant, nom)

    def test_refus_transitions_explicites_du_contrat(self):
        # Le contrat transforme deux refus en transitions explicites (cf. test_interaction) :
        # CONFIRMATION_REFUSEE (nouvel état ouvert) et BUDGET_DEPASSE (nouvel état épuisé).
        s = I.Session()
        r = s.evenement(_demande_traduction())
        self.assertTrue(r["ok"], r)
        avant = s.courant()
        self.assertEqual(avant["statut"], "confirmation")
        rr = s.evenement({"type": "confirmation", "confirme": False})
        self.assertFalse(rr["ok"], rr)
        self.assertEqual(rr["refus"]["code"], "CONFIRMATION_REFUSEE", rr["refus"])
        apres = s.courant()
        self.assertNotEqual(apres["id"], avant["id"])
        self.assertEqual(apres["parent"], avant["id"])
        self.assertEqual(apres["statut"], "ouvert")
        self.assertEqual(apres["candidats"], avant["candidats"])
        self.assertEqual(rr["etat"], apres)

        sb = I.Session(max_noeuds=1)
        r1 = sb.evenement(_demande_morpion(0))
        self.assertTrue(r1["ok"], r1)
        avant_b = sb.courant()
        rb = sb.evenement(_demande_morpion(1))
        self.assertFalse(rb["ok"], rb)
        self.assertEqual(rb["refus"]["code"], "BUDGET_DEPASSE", rb["refus"])
        apres_b = sb.courant()
        self.assertEqual(apres_b["parent"], avant_b["id"])
        self.assertEqual(apres_b["statut"], "epuise")
        self.assertEqual(rb["etat"], apres_b)

    def test_etats_parents_statuts_et_empreintes(self):
        ra, rb, rt = _candidats_clarification()
        scenarios = [
            (50, [
                {"type": "demande", "candidats": [ra, rt]},
                {"type": "choix", "choix": "c2"},
                {"type": "manger"},
                {"type": "confirmation", "confirme": True},
                {"type": "interruption"},
                _demande_morpion(1),
                {"type": "annulation"},
                _demande_morpion(4),
                {"type": "annulation"},
            ]),
            (1, [_demande_morpion(0), _demande_morpion(1)]),
            (50, [_demande_traduction(), {"type": "confirmation", "confirme": False}]),
            (50, [{"type": "demande", "candidats": [ra, rb]},
                  {"type": "choix", "choix": "c1"}]),
        ]
        rng = _rng()
        scenarios = list(scenarios)
        rng.shuffle(scenarios)
        statuts_valides = set(I.STATUTS)
        for max_noeuds, events in scenarios:
            s = I.Session(max_noeuds=max_noeuds)
            racine = s.courant()
            connus: dict[str, dict] = {racine["id"]: racine}
            self.assertEqual(racine["id"], "s1")
            self.assertIsNone(racine["parent"])
            self.assertEqual(racine["statut"], "ouvert")
            self.assertEqual(racine["profondeur"], 0)
            self.assertRegex(racine["empreinte"], HEX64)
            self.assertEqual(racine["empreinte"], I.empreinte_etat([]))

            for evt in events:
                r = s.evenement(evt)
                self.assertIn("etat", r, (evt, r))
                etat = r["etat"]
                self.assertEqual(etat, s.courant(), evt)
                self.assertIsInstance(etat.get("statut"), str, etat)
                self.assertIn(etat["statut"], statuts_valides, etat)
                self.assertIsInstance(etat.get("parent"), (str, type(None)), etat)
                self.assertRegex(etat["empreinte"], HEX64, etat)
                self.assertEqual(
                    etat["empreinte"], I.empreinte_etat(etat["candidats"]), etat
                )
                self.assertIsInstance(etat.get("profondeur"), int, etat)
                self.assertGreaterEqual(etat["profondeur"], 0, etat)
                eid = etat["id"]
                if eid not in connus:
                    if eid == racine["id"]:
                        self.fail(f"la racine a été recréée : {etat}")
                    self.assertIsNotNone(etat["parent"], etat)
                    self.assertIn(etat["parent"], connus,
                                  f"parent inconnu pour {etat}")
                    connus[eid] = etat
                else:
                    self.assertEqual(connus[eid], etat, evt)
            # toute la chaîne des états observés remonte à la racine sans cycle
            for eid, etat in connus.items():
                vu = set()
                courant = etat
                while courant["parent"] is not None:
                    self.assertNotIn(courant["id"], vu, f"cycle dans {eid}")
                    vu.add(courant["id"])
                    self.assertIn(courant["parent"], connus)
                    courant = connus[courant["parent"]]
                self.assertEqual(courant["id"], racine["id"])
            self.assertEqual(len(connus), len({e["id"] for e in connus.values()}))

    def test_statuts_terminaux_ne_repartent_pas_sans_evenement_valide(self):
        # interrompu : tout événement autre qu'annulation est refusé, sans effet
        s = I.Session()
        r = s.evenement({"type": "interruption"})
        self.assertTrue(r["ok"], r)
        etat_interrompu = s.courant()
        self.assertEqual(etat_interrompu["statut"], "interrompu")
        self.assertEqual(etat_interrompu["parent"], "s1")
        for evt in (
            _demande_morpion(1),
            {"type": "choix", "choix": "c1"},
            {"type": "confirmation", "confirme": True},
            {"type": "interruption"},
        ):
            rr = s.evenement(evt)
            self.assertFalse(rr["ok"], (evt, rr))
            self.assertEqual(rr["refus"]["code"], "SESSION_ARRETEE", (evt, rr))
            self.assertEqual(s.courant(), etat_interrompu, evt)
        # l'annulation est l'événement valide qui rouvre explicitement vers le parent
        r_ann = s.evenement({"type": "annulation"})
        self.assertTrue(r_ann["ok"], r_ann)
        self.assertEqual(r_ann["etat"]["statut"], "ouvert")
        self.assertEqual(r_ann["etat"]["parent"], etat_interrompu["parent"])
        self.assertEqual(r_ann["etat"]["candidats"], [])

        # epuise : budget dépassé ; aucun retour silencieux à un état actif
        sb = I.Session(max_noeuds=1)
        self.assertTrue(sb.evenement(_demande_morpion(0))["ok"])
        rb = sb.evenement(_demande_morpion(1))
        self.assertFalse(rb["ok"], rb)
        self.assertEqual(rb["refus"]["code"], "BUDGET_DEPASSE", rb["refus"])
        etat_epuise = sb.courant()
        self.assertEqual(etat_epuise["statut"], "epuise")
        for evt in (
            _demande_morpion(2),
            {"type": "choix", "choix": "c1"},
            {"type": "confirmation", "confirme": True},
            {"type": "interruption"},
        ):
            rr = sb.evenement(evt)
            self.assertFalse(rr["ok"], (evt, rr))
            self.assertEqual(rr["refus"]["code"], "SESSION_ARRETEE", (evt, rr))
            self.assertEqual(sb.courant(), etat_epuise, evt)
        # sur epuise, même l'annulation passe par le budget : le statut reste epuise
        r_ann_b = sb.evenement({"type": "annulation"})
        self.assertFalse(r_ann_b["ok"], r_ann_b)
        self.assertEqual(r_ann_b["refus"]["code"], "BUDGET_DEPASSE", r_ann_b)
        self.assertEqual(r_ann_b["etat"]["statut"], "epuise")
        self.assertNotEqual(r_ann_b["etat"]["statut"], "ouvert")

    def test_refus_au_milieu_ne_change_pas_empreinte_finale(self):
        base = [_demande_traduction(), {"type": "confirmation", "confirme": True}]
        avec_refus = [
            _demande_traduction(),
            {"type": "manger"},
            {"type": "demande", "surface": "voler case:0",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": True},
            {"type": "choix", "choix": "c1"},
        ]
        r_base = I.rejouer(base)
        r_refus = I.rejouer(avec_refus)
        self.assertTrue(r_base[-1]["ok"], r_base[-1])
        self.assertEqual(r_base[-1]["etat"]["statut"], "settled")
        self.assertEqual(
            r_base[-1]["etat"]["empreinte"],
            r_refus[-1]["etat"]["empreinte"],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
