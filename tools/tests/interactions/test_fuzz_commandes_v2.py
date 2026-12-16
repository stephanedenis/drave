#!/usr/bin/env python3
"""test_fuzz_commandes_v2.py — A295 : second fuzz déterministe du routeur `commandes.executer`.

Génère 300 requêtes aléatoires/malformées avec `random.Random(20261217)` (in-process,
sans serveur) : primitives et valeurs de types variés pour `commande`, `params`,
`schema` et `version` (None, listes, chaînes, entiers géants `10**5000`, dicts et
structures imbriquées), clés inconnues, commandes inconnues, et paramètres mal formés
pour les familles format, action, socle, promotion, session, executeur et validation.

Pour chaque appel, vérifie que `executer` ne lève jamais, rend un dict `drave.reponse`
valide (`schema`, `version`, `statut` dans ok/refus/indisponible/erreur, `refus` nommé
si statut != ok, types des champs), qu'aucun `ERREUR_INTERNE` ni `Traceback` n'apparaît,
qu'aucun jeton/secret ne fuit, que `validation.valider_enveloppe` accepte la réponse,
et que deux appels identiques rendent la même enveloppe canonique.

Un contrôle négatif séparé vérifie 10 requêtes hostiles → refus nommés ; un contrôle
positif vérifie `sante` et `version` → statut `ok`.

En cas de bug réel, le test échoue avec la requête exacte, l'attendu, l'obtenu et la
graine.
"""
from __future__ import annotations

import json
import os
import pathlib
import random
import re
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interactions import validation as V  # noqa: E402

SEED = 20261217
NB_REQUETES = 300
DUREE_MAX_S = 5.0

HUGE = 10 ** 5000          # entier de 5001 chiffres (> limite 4300 de Python)
LONGUE_CHAINE = "A" * 20000

# Motifs de fuite contrôlés dans toutes les chaînes de la réponse.
MOTIFS_FUITE = (
    re.compile(r"\bsk-[A-Za-z0-9_-]{8,}"),
    re.compile(r"Bearer\s+[A-Za-z0-9._-]{8,}"),
    re.compile(r"(?i)(api[_-]?key|token|secret|mot_de_passe)\s*[:=]\s*\S{8,}"),
)
VARIABLES_SECRETES = (
    "DEEPSEEK_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY",
    "DRAVE_CLE_API", "DRAVE_TOKEN",
)


def _json_imbrique(profondeur: int = 40):
    """Structure imbriquée alternant listes et dicts."""
    x: object = {"feuille": "x"}
    for i in range(profondeur):
        x = [x] if i % 2 else {"n": x}
    return x


def _valeur_variee(rng: random.Random):
    """Valeur de type varié, tirée aléatoirement (fraîche à chaque appel)."""
    choix = rng.randrange(12)
    if choix == 0:
        return None
    if choix == 1:
        return []
    if choix == 2:
        return {}
    if choix == 3:
        return 42
    if choix == 4:
        return True
    if choix == 5:
        return 3.14
    if choix == 6:
        return "x"
    if choix == 7:
        return "valeur_inconnue"
    if choix == 8:
        return [1, {"a": [None, True]}, "x"]
    if choix == 9:
        return {"k": [1, {"s": []}]}
    if choix == 10:
        return HUGE
    return _json_imbrique(30)


# commande -> (paramètres requis, paramètres optionnels)
CHAMPS_PAR_COMMANDE: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "format.lire": (("surface",), ("format", "niveau", "langue")),
    "format.rendre": (("corps", "format"), ("langue", "annotation")),
    "format.miroir": (("surface",), ("format", "langue")),
    "format.detecte": (("surface",), ()),
    "action.interpreter": (("surface", "format"), ("domaine",)),
    "module.route": ((), ("format", "action", "domaine", "regime")),
    "module.substituer": (("a", "b"), ()),
    "interaction.rejouer": (("evenements",), ("max_noeuds",)),
    "morpion.lire": (("surface",), ("niveau", "langue")),
    "morpion.coup": (("etat", "coup"), ()),
    "morpion.decision": (("etat",), ("mode", "graine")),
    "maths.calculer": (("formule",), ("variables",)),
    "maths.deriver": (("formule",), ("variable",)),
    "maths.resoudre": (("equation",), ("variable",)),
    "traduire": (("texte", "de", "vers"), ("mode",)),
    "executeur.executer": (("action",), ("etat", "permissions", "confirmation", "budget")),
    "socle.enregistrer": (("texte",), ("langue", "source")),
    "socle.decoder": (("objet",), ()),
    "socle.diff": (("a", "b"), ()),
    "socle.version": ((), ("dictionnaire",)),
    "socle.candidats": (("textes",), ()),
    "promotion.detecter": (("textes",), ("min_contenus",)),
    "promotion.promouvoir": (("textes", "ecart", "fait"),
                             ("cible", "reference_git", "min_contenus")),
    "socle.lire": (("id",), ()),
    "session.creer": ((), ("genre", "permissions", "max_noeuds", "ttl_s", "etat")),
    "session.lister": ((), ()),
    "session.evenement": (("session_id", "evenement"), ()),
    "session.executer": (("session_id", "action"), ("contexte",)),
    "session.annuler": (("session_id", "execution_id"), ()),
    "session.audit": (("session_id",), ()),
    "session.fermer": (("session_id",), ()),
}

# Commandes sans paramètre requis : un paramètre inconnu garantit le refus sans effet.
COMMANDES_SANS_REQUIS = tuple(k for k, (r, _o) in CHAMPS_PAR_COMMANDE.items() if not r)

# Commandes à effet de bord : dans le fuzz aléatoire, on garantit un refus avant mutation.
COMMANDES_A_EFFET = ("socle.enregistrer", "promotion.detecter", "promotion.promouvoir",
                     "session.creer", "socle.candidats")


def _requetes_fixes() -> list[tuple[str, object]]:
    """Requêtes hostiles déterministes couvrant toutes les familles."""
    reqs: list[tuple[str, object]] = []

    def ajouter(nom: str, req: object) -> None:
        reqs.append((nom, req))

    # primitives et enveloppes invalides
    ajouter("primitive_none", None)
    ajouter("primitive_liste", [])
    ajouter("primitive_chaine", "x")
    ajouter("primitive_entier", 42)
    ajouter("primitive_dict_vide", {})
    ajouter("primitive_huge", HUGE)
    ajouter("commande_none", {"commande": None})
    ajouter("commande_liste", {"commande": []})
    ajouter("commande_dict", {"commande": {}})
    ajouter("commande_huge", {"commande": HUGE})
    ajouter("commande_vide", {"commande": ""})
    ajouter("commande_inconnue", {"commande": "inconnue", "params": {}})
    ajouter("cle_inconnue_requete", {"x": 1})
    # schéma / version erronés ou de mauvais types
    ajouter("schema_errone", {"schema": "x", "commande": "sante", "params": {}})
    ajouter("schema_type_liste", {"schema": [], "commande": "sante", "params": {}})
    ajouter("schema_type_dict", {"schema": {"a": 1}, "commande": "sante", "params": {}})
    ajouter("schema_huge", {"schema": HUGE, "commande": "sante", "params": {}})
    ajouter("version_erronee", {"version": 9, "commande": "sante", "params": {}})
    ajouter("version_type_chaine", {"version": "1", "commande": "sante", "params": {}})
    ajouter("version_type_none", {"version": None, "commande": "sante", "params": {}})
    ajouter("version_type_dict", {"version": {"v": 1}, "commande": "sante", "params": {}})
    ajouter("version_huge", {"version": HUGE, "commande": "sante", "params": {}})
    # params non-dict
    for i, p in enumerate(([], "x", None, 42, True, 3.14, HUGE, _json_imbrique(20))):
        ajouter(f"params_non_dict_{i}", {"commande": "sante", "params": p})
    # entiers géants / chaîne longue / JSON profond dans des champs de commandes
    ajouter("huge_surface", {"commande": "format.lire",
                             "params": {"surface": HUGE, "format": "x"}})
    ajouter("huge_formule", {"commande": "maths.calculer", "params": {"formule": HUGE}})
    ajouter("huge_ttl", {"commande": "session.creer",
                         "params": {"ttl_s": HUGE, "inconnu": 1}})
    ajouter("huge_ecart", {"commande": "promotion.promouvoir",
                           "params": {"textes": [], "ecart": HUGE, "fait": {},
                                      "inconnu": 1}})
    ajouter("long_surface", {"commande": "format.lire",
                             "params": {"surface": LONGUE_CHAINE, "format": "x"}})
    ajouter("deep_surface", {"commande": "format.lire",
                             "params": {"surface": _json_imbrique(), "format": "x"}})
    # paramètres mal formés par famille de commandes
    ajouter("format_lire_manquant", {"commande": "format.lire", "params": {}})
    ajouter("format_lire_inconnu", {"commande": "format.lire",
                                    "params": {"surface": "x", "format": "inexistant"}})
    ajouter("format_rendre_types", {"commande": "format.rendre",
                                    "params": {"corps": [], "format": {}}})
    ajouter("format_miroir_cle", {"commande": "format.miroir",
                                  "params": {"surface": "x", "inconnue": 1}})
    ajouter("format_detecte_type", {"commande": "format.detecte",
                                    "params": {"surface": []}})
    ajouter("action_interpreter_types", {"commande": "action.interpreter",
                                         "params": {"surface": [], "format": {}}})
    ajouter("action_interpreter_inconnu", {"commande": "action.interpreter",
                                           "params": {"surface": "x", "format": "inconnu"}})
    ajouter("module_route_format_type", {"commande": "module.route",
                                         "params": {"format": 42}})
    ajouter("module_substituer_manquant", {"commande": "module.substituer",
                                           "params": {"a": "x"}})
    ajouter("interaction_rejouer_type", {"commande": "interaction.rejouer",
                                         "params": {"evenements": "pas-une-liste"}})
    ajouter("morpion_coup_manquant", {"commande": "morpion.coup",
                                      "params": {"etat": {}}})
    ajouter("maths_calculer_type", {"commande": "maths.calculer",
                                    "params": {"formule": None}})
    ajouter("maths_deriver_type", {"commande": "maths.deriver",
                                   "params": {"formule": []}})
    ajouter("maths_resoudre_type", {"commande": "maths.resoudre",
                                    "params": {"equation": {}}})
    ajouter("traduire_types", {"commande": "traduire",
                               "params": {"texte": 42, "de": [], "vers": {}}})
    ajouter("executeur_type", {"commande": "executeur.executer",
                               "params": {"action": 42, "inconnu": 1}})
    ajouter("executeur_manquant", {"commande": "executeur.executer", "params": {}})
    ajouter("socle_enregistrer_type", {"commande": "socle.enregistrer",
                                       "params": {"texte": 42, "inconnu": 1}})
    ajouter("socle_decoder_type", {"commande": "socle.decoder",
                                   "params": {"objet": None, "inconnu": 1}})
    ajouter("socle_diff_manquant", {"commande": "socle.diff", "params": {"a": {}}})
    ajouter("socle_version_cle", {"commande": "socle.version",
                                  "params": {"inconnue": 1}})
    ajouter("socle_candidats_type", {"commande": "socle.candidats",
                                     "params": {"textes": "pas-une-liste"}})
    ajouter("socle_lire_type", {"commande": "socle.lire",
                                "params": {"id": [], "inconnu": 1}})
    ajouter("promotion_detecter_type", {"commande": "promotion.detecter",
                                        "params": {"textes": "pas-une-liste"}})
    ajouter("promotion_promouvoir_type", {"commande": "promotion.promouvoir",
                                          "params": {"textes": "pas-une-liste",
                                                     "ecart": 42, "fait": []}})
    ajouter("promotion_promouvoir_manquant", {"commande": "promotion.promouvoir",
                                              "params": {"textes": []}})
    ajouter("session_creer_cle", {"commande": "session.creer",
                                  "params": {"genre": 42, "inconnu": 1}})
    ajouter("session_evenement_types", {"commande": "session.evenement",
                                        "params": {"session_id": 42, "evenement": "x"}})
    ajouter("session_executer_manquant", {"commande": "session.executer",
                                          "params": {"session_id": "absente"}})
    ajouter("session_annuler_manquant", {"commande": "session.annuler",
                                         "params": {"session_id": "absente"}})
    ajouter("session_audit_type", {"commande": "session.audit",
                                   "params": {"session_id": [], "inconnu": 1}})
    ajouter("session_fermer_type", {"commande": "session.fermer",
                                    "params": {"session_id": {}, "inconnu": 1}})
    return reqs


def generer_requetes() -> list[tuple[str, object]]:
    """Génère exactement 300 requêtes : fixes + aléatoires reproductibles."""
    rng = random.Random(SEED)
    reqs = _requetes_fixes()
    primitives = [None, [], "x", 42, True, 3.14, {}, HUGE, _json_imbrique(25)]
    mauvais_schemas = ["x", 42, [], {}, None, HUGE, [1, {"a": []}]]
    mauvaises_versions = [9, "1", None, [], {}, True, HUGE, [1, 2]]
    mauvais_params = [[], "x", None, 42, True, 3.14, HUGE]
    mauvaises_commandes = [None, [], {}, 42, True, 3.14, HUGE, [1], {"c": "sante"}]
    commandes_inconnues = ["commande_inconnue", "sante.x", "format", "Maths.calculer",
                           "cmd_inexistante", "session.creer.inconnue", "validation."]
    commandes_connues = list(CHAMPS_PAR_COMMANDE)
    types_incompatibles = [None, [], {}, 42, HUGE, [1, {"a": []}], _json_imbrique(20)]

    while len(reqs) < NB_REQUETES:
        idx = len(reqs)
        categorie = rng.randrange(8)
        if categorie == 0:
            nom = f"alea_primitive_{idx}"
            req: object = rng.choice(primitives)
        elif categorie == 1:
            nom = f"alea_cle_requete_{idx}"
            cle = rng.choice(["x", "inconnue", "hors_schema", "param", "version_"])
            req = {cle: _valeur_variee(rng),
                   "commande": rng.choice(["sante", "version", "inconnue"]),
                   "params": {}}
        elif categorie == 2:
            nom = f"alea_schema_version_{idx}"
            req = {"commande": rng.choice(["sante", "version", "format.lire", "inconnue"]),
                   "params": {}}
            if rng.random() < 0.5:
                req["schema"] = rng.choice(mauvais_schemas)
            else:
                req["version"] = rng.choice(mauvaises_versions)
        elif categorie == 3:
            nom = f"alea_commande_type_{idx}"
            req = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": rng.choice(mauvaises_commandes),
                   "params": {}}
        elif categorie == 4:
            nom = f"alea_params_non_dict_{idx}"
            req = {"commande": rng.choice(commandes_connues + ["sante"]),
                   "params": rng.choice(mauvais_params)}
        elif categorie == 5:
            nom = f"alea_commande_inconnue_{idx}"
            req = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": rng.choice(commandes_inconnues),
                   "params": {}}
        elif categorie == 6:
            nom = f"alea_params_cle_inconnue_{idx}"
            commande = rng.choice(commandes_connues)
            requis, _optionnels = CHAMPS_PAR_COMMANDE[commande]
            params: dict = {"cle_inconnue": _valeur_variee(rng)}
            if requis and rng.random() < 0.5:
                params[rng.choice(requis)] = _valeur_variee(rng)
            req = {"commande": commande, "params": params}
        else:
            nom = f"alea_params_malformes_{idx}"
            commande = rng.choice(commandes_connues)
            requis, optionnels = CHAMPS_PAR_COMMANDE[commande]
            if commande in COMMANDES_A_EFFET or commande in COMMANDES_SANS_REQUIS:
                # garantit un refus avant toute mutation ou tout effet de bord
                params = {rng.choice(requis + optionnels) if (requis or optionnels) else "x":
                          _valeur_variee(rng)}
                params[f"inconnu_{idx}"] = _valeur_variee(rng)
            else:
                mode = rng.randrange(3)
                if mode == 0:
                    # clé requise manquante
                    params = {k: _valeur_variee(rng)
                              for k in rng.sample(requis, k=max(0, len(requis) - 1))}
                    if rng.random() < 0.5 and optionnels:
                        params[rng.choice(optionnels)] = _valeur_variee(rng)
                elif mode == 1:
                    # valeur de type incompatible sur un requis
                    params = {k: _valeur_variee(rng)
                              for k in rng.sample(requis, k=rng.randint(1, len(requis)))}
                    params[rng.choice(requis)] = rng.choice(types_incompatibles)
                else:
                    # clé inconnue accompagnée de valeurs variées
                    params = {k: _valeur_variee(rng)
                              for k in rng.sample(requis, k=rng.randint(1, len(requis)))}
                    params[f"inconnu_{idx}"] = _valeur_variee(rng)
            req = {"commande": commande, "params": params}
        reqs.append((nom, req))
    return reqs


def _decrire(x: object, profondeur: int = 0, max_profondeur: int = 10) -> str:
    """Représentation de requête sûre (entiers géants, chaînes longues, profondeur)."""
    if x is HUGE:
        return "HUGE(10**5000)"
    if x is None or isinstance(x, (bool, float)):
        return repr(x)
    if isinstance(x, int):
        if x.bit_length() > 10000:
            return f"<entier de ~{x.bit_length()} bits>"
        return repr(x)
    if isinstance(x, str):
        if len(x) > 100:
            return repr(x[:40]) + f"...<{len(x)} caractères>"
        return repr(x)
    if profondeur >= max_profondeur:
        return "<...>"
    if isinstance(x, dict):
        morceaux = []
        for i, (k, v) in enumerate(x.items()):
            if i >= 20:
                morceaux.append("…")
                break
            morceaux.append(f"{_decrire(k, profondeur + 1, max_profondeur)}: "
                            f"{_decrire(v, profondeur + 1, max_profondeur)}")
        return "{" + ", ".join(morceaux) + "}"
    if isinstance(x, (list, tuple)):
        morceaux = [_decrire(v, profondeur + 1, max_profondeur)
                    for v in list(x)[:20]]
        if len(x) > 20:
            morceaux.append(f"…<{len(x)} éléments>")
        return "[" + ", ".join(morceaux) + "]"
    return repr(x)


def _normaliser_pour_canon(x: object):
    """Normalise un objet pour une comparaison canonique sans lever sur les géants."""
    if isinstance(x, dict):
        return {str(k): _normaliser_pour_canon(v)
                for k, v in sorted(x.items(), key=lambda kv: str(kv[0]))}
    if isinstance(x, (list, tuple)):
        return [_normaliser_pour_canon(v) for v in x]
    if x is HUGE:
        return "HUGE(10**5000)"
    if isinstance(x, int) and not isinstance(x, bool) and x.bit_length() > 10000:
        return f"<entier:{x.bit_length()}bits>"
    if isinstance(x, str):
        return x
    if x is None or isinstance(x, (bool, float)):
        return x
    return repr(x)


def _enveloppe_canonique(rep: dict) -> str:
    return json.dumps(_normaliser_pour_canon(rep), ensure_ascii=False,
                      sort_keys=True, separators=(",", ":"))


def _chaines(rep: object) -> list[str]:
    """Toutes les chaînes récursives d'une réponse."""
    trouvees: list[str] = []

    def parcourir(x: object) -> None:
        if isinstance(x, str):
            trouvees.append(x)
        elif isinstance(x, dict):
            for k, v in x.items():
                if isinstance(k, str):
                    trouvees.append(k)
                parcourir(v)
        elif isinstance(x, list):
            for v in x:
                parcourir(v)

    parcourir(rep)
    return trouvees


class TestFuzzCommandesV2(unittest.TestCase):
    def setUp(self):
        self._temp = tempfile.TemporaryDirectory(prefix="drave_fuzz_commandes_v2_")
        self.socle_path = pathlib.Path(self._temp.name) / "socle.jsonl"
        C.configurer(socle_path=str(self.socle_path), reinitialiser_store=True)
        self.schemas = V.charger_schemas()

    def tearDown(self):
        C.configurer(socle_path="", reinitialiser_store=True)
        self._temp.cleanup()

    def _verifier_reponse(self, nom: str, idx: int, req: object, rep: object,
                          issues: list[str]) -> None:
        """Contrôle le contrat complet d'une réponse ; accumule les écarts."""
        def signaler(message: str) -> None:
            issues.append(
                f"[requête #{idx} {nom}] {message}\n"
                f"  requête  : {_decrire(req)}\n"
                f"  réponse  : {_decrire(rep)}\n"
                f"  seed     : {SEED}"
            )

        if not isinstance(rep, dict):
            signaler(f"réponse non-dict : {type(rep).__name__}")
            return

        attendus = {"schema", "version", "commande", "statut", "resultat",
                    "rsn", "refus", "trace", "cout"}
        manquants = attendus - set(rep)
        if manquants:
            signaler(f"clés manquantes : {sorted(manquants)}")
        if rep.get("schema") != C.SCHEMA_REPONSE:
            signaler(f"schema attendu {C.SCHEMA_REPONSE!r}, obtenu {rep.get('schema')!r}")
        if rep.get("version") != 1:
            signaler(f"version attendue 1, obtenue {rep.get('version')!r}")
        statut = rep.get("statut")
        if statut not in C.STATUTS:
            signaler(f"statut invalide : {statut!r} (attendu {C.STATUTS})")

        commande = rep.get("commande")
        if not isinstance(commande, str):
            signaler(f"commande doit être str, obtenu {type(commande).__name__}")
        else:
            attendue = (req.get("commande")
                        if isinstance(req, dict) and isinstance(req.get("commande"), str)
                        else "")
            if commande != attendue:
                signaler(f"commande attendue {attendue!r}, obtenue {commande!r}")

        if not (rep.get("resultat") is None or isinstance(rep.get("resultat"), dict)):
            signaler(f"resultat doit être dict ou None, obtenu {type(rep.get('resultat')).__name__}")
        if not (rep.get("rsn") is None or isinstance(rep.get("rsn"), dict)):
            signaler(f"rsn doit être dict ou None, obtenu {type(rep.get('rsn')).__name__}")
        if not isinstance(rep.get("trace"), list):
            signaler(f"trace doit être list, obtenu {type(rep.get('trace')).__name__}")
        if not isinstance(rep.get("cout"), dict):
            signaler(f"cout doit être dict, obtenu {type(rep.get('cout')).__name__}")

        refus = rep.get("refus")
        if statut != "ok":
            if not isinstance(refus, dict):
                signaler(f"refus doit être un dict nommé si statut != ok, obtenu {refus!r}")
            else:
                code = refus.get("code")
                message = refus.get("message")
                if not isinstance(code, str) or not code:
                    signaler(f"refus.code doit être une str non vide, obtenu {code!r}")
                if not isinstance(message, str):
                    signaler(f"refus.message doit être str, obtenu {type(message).__name__}")
                if code == "ERREUR_INTERNE":
                    signaler("ERREUR_INTERNE sur une entrée malformée (bug candidat)")
        elif refus is not None and not isinstance(refus, dict):
            signaler(f"refus doit être dict ou None, obtenu {type(refus).__name__}")

        for texte in _chaines(rep):
            if "Traceback" in texte:
                signaler(f"Traceback présent dans une chaîne : {texte!r}")
            for motif in MOTIFS_FUITE:
                if motif.search(texte):
                    signaler(f"jeton/secret potentiellement fuité : {texte!r}")
            for var in VARIABLES_SECRETES:
                secret = os.environ.get(var)
                if secret and len(secret) >= 8 and secret in texte:
                    signaler(f"valeur de {var} fuitée dans une chaîne")

        # validation de l'enveloppe pour toutes les réponses
        try:
            ok, erreurs = V.valider_enveloppe(rep, self.schemas)
        except Exception as exc:  # noqa: BLE001
            signaler(f"validateur a levé : {type(exc).__name__}: {exc}")
            return
        if not ok:
            signaler(f"enveloppe invalide pour statut={statut!r} : {erreurs}")

    def test_fuzz_300_requetes_contrat_et_determinisme(self):
        reqs = generer_requetes()
        self.assertEqual(len(reqs), NB_REQUETES)
        issues: list[str] = []
        vus: dict[str, int] = {}
        debut = time.monotonic()
        for idx, (nom, req) in enumerate(reqs):
            try:
                rep = C.executer(req)
            except Exception as exc:  # noqa: BLE001 — le routeur ne doit jamais lever
                issues.append(
                    f"[requête #{idx} {nom}] executer a levé "
                    f"{type(exc).__name__}: {exc}\n"
                    f"  requête : {_decrire(req)}\n  seed    : {SEED}"
                )
                continue
            self._verifier_reponse(nom, idx, req, rep, issues)
            if isinstance(rep, dict):
                statut = rep.get("statut")
                if isinstance(statut, str):
                    vus[statut] = vus.get(statut, 0) + 1
                code = (rep.get("refus") or {}).get("code") if isinstance(rep.get("refus"), dict) else None
                if isinstance(code, str):
                    vus[f"refus:{code}"] = vus.get(f"refus:{code}", 0) + 1
                # déterminisme : deux appels identiques → même enveloppe canonique
                try:
                    rep2 = C.executer(req)
                except Exception as exc:  # noqa: BLE001
                    issues.append(
                        f"[requête #{idx} {nom}] 2e appel a levé "
                        f"{type(exc).__name__}: {exc}\n"
                        f"  requête : {_decrire(req)}\n  seed    : {SEED}"
                    )
                    continue
                try:
                    canon1 = _enveloppe_canonique(rep)
                    canon2 = _enveloppe_canonique(rep2)
                except Exception as exc:  # noqa: BLE001
                    issues.append(
                        f"[requête #{idx} {nom}] canonicalisation a levé "
                        f"{type(exc).__name__}: {exc}\n"
                        f"  requête : {_decrire(req)}\n  seed    : {SEED}"
                    )
                    continue
                if canon1 != canon2:
                    issues.append(
                        f"[requête #{idx} {nom}] non déterministe\n"
                        f"  requête : {_decrire(req)}\n"
                        f"  appel 1 : {canon1}\n"
                        f"  appel 2 : {canon2}\n"
                        f"  seed    : {SEED}"
                    )
        duree = time.monotonic() - debut
        self.assertLess(duree, DUREE_MAX_S,
                        f"fuzz trop lent : {duree:.2f} s >= {DUREE_MAX_S} s")
        self.assertEqual(issues, [],
                         f"{len(issues)} écart(s) sur {len(reqs)} requêtes "
                         f"(seed={SEED}) :\n" + "\n".join(issues[:15]))

    def test_controle_negatif_10_requetes_hostiles(self):
        cas = [
            ("non_objet", None, "refus", {"REQUETE_INVALIDE"}),
            ("cle_inconnue_requete", {"x": 1}, "refus", {"REQUETE_INVALIDE"}),
            ("schema_errone", {"schema": "x", "commande": "sante", "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
            ("version_erronee", {"version": 9, "commande": "sante", "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
            ("commande_inconnue", {"commande": "inconnue", "params": {}},
             "refus", {"COMMANDE_INCONNUE"}),
            ("params_non_dict", {"commande": "sante", "params": []},
             "refus", {"PARAMS_INVALIDE"}),
            ("params_cle_inconnue", {"commande": "sante", "params": {"x": 1}},
             "refus", {"PARAMS_INVALIDE"}),
            ("params_manquants", {"commande": "format.lire", "params": {}},
             "refus", {"PARAMS_INVALIDE"}),
            ("format_inconnu",
             {"commande": "format.lire",
              "params": {"surface": "x", "format": "inexistant"}},
             "refus", {"FORMAT_INCONNU"}),
            ("commande_type_geant", {"commande": HUGE, "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
        ]
        self.assertEqual(len(cas), 10)
        for nom, req, statut_attendu, codes_attendus in cas:
            with self.subTest(cas=nom):
                rep = C.executer(req)
                self.assertIsInstance(rep, dict, f"{nom} : {rep!r}")
                self.assertEqual(rep.get("statut"), statut_attendu,
                                 f"{nom} : requête={_decrire(req)} réponse={_decrire(rep)}")
                refus = rep.get("refus")
                self.assertIsInstance(refus, dict,
                                      f"{nom} : refus absent pour {_decrire(req)}")
                self.assertIn(refus.get("code"), codes_attendus,
                              f"{nom} : requête={_decrire(req)} refus={refus!r}")
                self.assertIsInstance(refus.get("message"), str,
                                      f"{nom} : message de refus non str")
                self.assertNotIn("Traceback", refus.get("message", ""),
                                 f"{nom} : Traceback dans le message")
                ok, erreurs = V.valider_enveloppe(rep, self.schemas)
                self.assertTrue(ok, f"{nom} : enveloppe invalide : {erreurs}")

    def test_controle_positif_sante_version(self):
        for nom, commande in (("sante", "sante"), ("version", "version")):
            with self.subTest(commande=commande):
                req = {"schema": C.SCHEMA_REQUETE, "version": 1,
                       "commande": commande, "params": {}}
                rep = C.executer(req)
                self.assertIsInstance(rep, dict, f"{nom} : {rep!r}")
                self.assertEqual(rep.get("schema"), C.SCHEMA_REPONSE)
                self.assertEqual(rep.get("version"), 1)
                self.assertEqual(rep.get("commande"), commande)
                self.assertEqual(rep.get("statut"), "ok",
                                 f"{nom} : requête={_decrire(req)} réponse={_decrire(rep)}")
                self.assertIsNone(rep.get("refus"),
                                  f"{nom} : refus inattendu : {rep.get('refus')!r}")
                resultat = rep.get("resultat")
                self.assertIsInstance(resultat, dict)
                self.assertIs(resultat.get("ok"), True)
                self.assertEqual(resultat.get("operation"), commande)
                if commande == "sante":
                    self.assertEqual(resultat.get("sante"), "ok")
                    for cle in ("formats", "capacites", "modules"):
                        self.assertIsInstance(resultat.get(cle), list)
                else:
                    self.assertEqual(resultat.get("version"), C.VERSION)
                    self.assertEqual(resultat.get("programme"), "I")
                ok, erreurs = V.valider_enveloppe(rep, self.schemas)
                self.assertTrue(ok, f"{nom} : enveloppe invalide : {erreurs}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
