#!/usr/bin/env python3
"""test_fuzz_commandes.py — A149 : fuzz déterministe du routeur `commandes.executer`.

Génère 250 requêtes invalides/aléatoires avec `random.Random(20261216)` (in-process,
sans serveur) : primitives non-objet, clés inconnues, mauvais schéma/version/types,
`params` non-dict, clés inconnues ou valeurs de mauvais types pour dix commandes
existantes, JSON profond, chaîne très longue et entiers de plus de 4300 chiffres.

Pour chaque appel, vérifie que `executer` ne lève jamais, rend toujours une enveloppe
`drave.reponse` v1 bien formée (statut dans `STATUTS`, refus nommé avec code + message
si statut != `ok`, `commande` str, champs `resultat`/`rsn`/`trace`/`cout` présents et
typés), qu'aucun `ERREUR_INTERNE` ni `Traceback` n'apparaît, que
`validation.valider_enveloppe` accepte la réponse, et que deux appels identiques
rendent la même enveloppe canonique.

Un contrôle négatif séparé exige au moins 5 refus nommés attendus
(`REQUETE_INVALIDE`, `PARAMS_INVALIDE`, `COMMANDE_INCONNUE`, `FORMAT_INCONNU`, ...).

En cas de bug réel (exception, statut invalide, `ERREUR_INTERNE` sur une entrée
malformée), le test échoue avec la requête exacte, l'attendu, l'obtenu et la graine.
"""
from __future__ import annotations

import json
import pathlib
import random
import sys
import tempfile
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interactions import validation as V  # noqa: E402

SEED = 20261216
NB_REQUETES = 250
DUREE_MAX_S = 8.0

COMMANDES_CIBLEES = (
    "format.lire",
    "action.interpreter",
    "module.route",
    "maths.calculer",
    "traduire",
    "executeur.executer",
    "socle.enregistrer",
    "promotion.promouvoir",
    "session.creer",
    "session.evenement",
)

# commande -> (paramètres requis, paramètres optionnels)
CHAMPS_PAR_COMMANDE: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "format.lire": (("surface",), ("format", "niveau", "langue")),
    "action.interpreter": (("surface", "format"), ("domaine",)),
    "module.route": ((), ("format", "action", "domaine", "regime")),
    "maths.calculer": (("formule",), ("variables",)),
    "traduire": (("texte", "de", "vers"), ("mode",)),
    "executeur.executer": (("action",), ("etat", "permissions", "confirmation", "budget")),
    "socle.enregistrer": (("texte",), ("langue", "source")),
    "promotion.promouvoir": (("textes", "ecart", "fait"),
                             ("cible", "reference_git", "min_contenus")),
    "session.creer": ((), ("genre", "permissions", "max_noeuds", "ttl_s", "etat")),
    "session.evenement": (("session_id", "evenement"), ()),
}

HUGE = 10 ** 5000          # entier de 5001 chiffres (> limite 4300 de Python)
LONGUE_CHAINE = "A" * 20000


def _json_profond(profondeur: int = 150):
    """Objet JSON imbriqué profond (liste/dict alternés)."""
    x: object = {"feuille": "x"}
    for i in range(profondeur):
        x = [x] if i % 2 else {"n": x}
    return x


def _valeur_mauvaise(rng: random.Random):
    """Valeur de mauvais type, tirée aléatoirement (fraîche à chaque appel)."""
    choix = rng.randrange(13)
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
        return "inconnue"
    if choix == 8:
        return [1, 2, {"a": []}]
    if choix == 9:
        return {"k": [1]}
    if choix == 10:
        return HUGE
    if choix == 11:
        return LONGUE_CHAINE
    return _json_profond(30)


def _requetes_fixes() -> list[tuple[str, object]]:
    """Requêtes hostiles déterministes (toutes catégories exigées)."""
    reqs: list[tuple[str, object]] = []

    def ajouter(nom: str, req: object) -> None:
        reqs.append((nom, req))

    # primitives et enveloppes invalides
    ajouter("primitive_none", None)
    ajouter("primitive_liste", [])
    ajouter("primitive_chaine", "x")
    ajouter("primitive_entier", 42)
    ajouter("objet_vide", {})
    ajouter("commande_none", {"commande": None})
    ajouter("commande_vide", {"commande": ""})
    ajouter("commande_inconnue", {"commande": "inconnue", "params": {}})
    ajouter("cle_inconnue_requete", {"x": 1})
    # schéma / version erronés ou de mauvais type
    ajouter("schema_errone", {"schema": "x", "commande": "sante", "params": {}})
    ajouter("schema_type", {"schema": 42, "commande": "sante", "params": {}})
    ajouter("version_erronee", {"version": 9, "commande": "sante", "params": {}})
    ajouter("version_type", {"version": "1", "commande": "sante", "params": {}})
    # params non-dict
    for i, p in enumerate(([], "x", None, 42)):
        ajouter(f"params_non_dict_{i}", {"commande": "sante", "params": p})
    # entiers > 4300 chiffres dans certains champs
    ajouter("version_entier_geant",
            {"schema": C.SCHEMA_REQUETE, "version": HUGE, "commande": "sante", "params": {}})
    ajouter("huge_surface", {"commande": "format.lire",
                             "params": {"surface": HUGE, "format": "x"}})
    ajouter("huge_formule", {"commande": "maths.calculer", "params": {"formule": HUGE}})
    ajouter("huge_ttl", {"commande": "session.creer", "params": {"ttl_s": HUGE}})
    ajouter("huge_ecart", {"commande": "promotion.promouvoir",
                           "params": {"textes": [], "ecart": HUGE, "fait": {}}})
    # JSON profond / très long
    ajouter("deep_surface", {"commande": "format.lire",
                             "params": {"surface": _json_profond(), "format": "x"}})
    ajouter("long_surface", {"commande": "format.lire",
                             "params": {"surface": LONGUE_CHAINE, "format": "x"}})
    # contrôles négatifs présents dans le lot
    ajouter("format_inconnu", {"commande": "format.lire",
                               "params": {"surface": "x", "format": "inexistant"}})
    ajouter("params_manquants", {"commande": "format.lire", "params": {}})
    # valeurs de mauvais types pour des commandes existantes
    ajouter("module_route_format_type", {"commande": "module.route",
                                         "params": {"format": 42}})
    ajouter("action_interpreter_types", {"commande": "action.interpreter",
                                         "params": {"surface": [], "format": {}}})
    ajouter("maths_calculer_type", {"commande": "maths.calculer",
                                    "params": {"formule": None}})
    ajouter("traduire_types", {"commande": "traduire",
                               "params": {"texte": 42, "de": [], "vers": {}}})
    ajouter("executeur_type", {"commande": "executeur.executer",
                               "params": {"action": 42}})
    ajouter("socle_enregistrer_type", {"commande": "socle.enregistrer",
                                       "params": {"texte": 42}})
    ajouter("promotion_promouvoir_types",
            {"commande": "promotion.promouvoir",
             "params": {"textes": "pas-une-liste", "ecart": 42, "fait": []}})
    ajouter("session_creer_types",
            {"commande": "session.creer",
             "params": {"genre": 42, "permissions": "x", "max_noeuds": "x"}})
    ajouter("session_evenement_types",
            {"commande": "session.evenement",
             "params": {"session_id": 42, "evenement": "x"}})
    return reqs


def generer_requetes() -> list[tuple[str, object]]:
    """Génère exactement 250 requêtes : fixes + aléatoires reproductibles."""
    rng = random.Random(SEED)
    reqs = _requetes_fixes()
    primitives = [None, [], "x", 42, True, 3.14]
    mauvais_schemas = ["x", 42, [], {}, None, HUGE]
    mauvaises_versions = [9, "1", None, [], {}, True, HUGE]
    mauvais_params = [[], "x", None, 42, True, 3.14]
    commandes_inconnues = ["commande_inconnue", "sante.x", "format", "Maths.calculer",
                           "cmd_inexistante", "session.creer.inconnue"]

    while len(reqs) < NB_REQUETES:
        idx = len(reqs)
        categorie = rng.randrange(7)
        if categorie == 0:
            nom = f"alea_primitive_{idx}"
            req: object = rng.choice(primitives)
        elif categorie == 1:
            nom = f"alea_cle_requete_{idx}"
            cle = rng.choice(["x", "inconnue", "hors_schema", "param", "version_"])
            req = {cle: _valeur_mauvaise(rng),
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
            nom = f"alea_params_non_dict_{idx}"
            req = {"commande": rng.choice(COMMANDES_CIBLEES + ("sante",)),
                   "params": rng.choice(mauvais_params)}
        elif categorie == 4:
            nom = f"alea_commande_inconnue_{idx}"
            req = {"schema": C.SCHEMA_REQUETE, "version": 1,
                   "commande": rng.choice(commandes_inconnues),
                   "params": {}}
        elif categorie == 5:
            nom = f"alea_params_cle_inconnue_{idx}"
            commande = rng.choice(COMMANDES_CIBLEES)
            requis, _optionnels = CHAMPS_PAR_COMMANDE[commande]
            params: dict = {"cle_inconnue": _valeur_mauvaise(rng)}
            if requis and rng.random() < 0.5:
                params[rng.choice(requis)] = _valeur_mauvaise(rng)
            req = {"commande": commande, "params": params}
        else:
            nom = f"alea_params_mauvais_types_{idx}"
            commande = rng.choice(COMMANDES_CIBLEES)
            requis, optionnels = CHAMPS_PAR_COMMANDE[commande]
            tous = list(requis) + list(optionnels)
            n = min(len(tous), rng.randint(1, 3))
            cles = rng.sample(tous, k=n)
            params = {cle: _valeur_mauvaise(rng) for cle in cles}
            # garantir une malformation certaine : clé inconnue, requis manquant
            # ou type clairement incompatible sur un requis
            if requis and all(k in params for k in requis):
                mode = rng.randrange(3)
                if mode == 0:
                    params[f"inconnu_{idx}"] = _valeur_mauvaise(rng)
                elif mode == 1:
                    del params[rng.choice(list(requis))]
                else:
                    params[rng.choice(list(requis))] = rng.choice([[], {}, None, {"a": [1]}])
            elif not requis:
                params[f"inconnu_{idx}"] = _valeur_mauvaise(rng)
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


def _messages(rep: dict) -> list[str]:
    """Tous les champs `message` récursifs d'une réponse."""
    trouves: list[str] = []

    def parcourir(x: object) -> None:
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "message" and isinstance(v, str):
                    trouves.append(v)
                else:
                    parcourir(v)
        elif isinstance(x, list):
            for v in x:
                parcourir(v)

    parcourir(rep)
    return trouves


class TestFuzzCommandes(unittest.TestCase):
    def setUp(self):
        self._temp = tempfile.TemporaryDirectory(prefix="drave_fuzz_commandes_")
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

        for msg in _messages(rep):
            if "Traceback" in msg:
                signaler(f"Traceback présent dans un message : {msg!r}")

        # validation de l'enveloppe : stricte pour les réponses non ok,
        # et exigée pour toutes les réponses.
        try:
            ok, erreurs = V.valider_enveloppe(rep, self.schemas)
        except Exception as exc:  # noqa: BLE001
            signaler(f"validateur a levé : {type(exc).__name__}: {exc}")
            return
        if not ok:
            signaler(f"enveloppe invalide pour statut={statut!r} : {erreurs}")

    def test_fuzz_250_requetes_contrat_et_determinisme(self):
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

    def test_controle_negatif_refus_nommes(self):
        cas = [
            ("non_objet",
             None,
             "refus", {"REQUETE_INVALIDE"}),
            ("cle_inconnue_requete",
             {"x": 1},
             "refus", {"REQUETE_INVALIDE"}),
            ("schema_errone",
             {"schema": "x", "commande": "sante", "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
            ("version_erronee",
             {"version": 9, "commande": "sante", "params": {}},
             "refus", {"REQUETE_INVALIDE"}),
            ("commande_inconnue",
             {"commande": "inconnue", "params": {}},
             "refus", {"COMMANDE_INCONNUE"}),
            ("params_non_dict",
             {"commande": "sante", "params": []},
             "refus", {"PARAMS_INVALIDE"}),
            ("params_cle_inconnue",
             {"commande": "sante", "params": {"x": 1}},
             "refus", {"PARAMS_INVALIDE"}),
            ("params_manquants",
             {"commande": "format.lire", "params": {}},
             "refus", {"PARAMS_INVALIDE"}),
            ("format_inconnu",
             {"commande": "format.lire",
              "params": {"surface": "x", "format": "inexistant"}},
             "refus", {"FORMAT_INCONNU"}),
        ]
        self.assertGreaterEqual(len(cas), 5)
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
