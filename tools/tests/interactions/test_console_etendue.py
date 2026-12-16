#!/usr/bin/env python3
"""test_console_etendue.py — A13 : sous-commandes typées de la console pragmatique.

Vérifie la parité de réponse (`statut`, `resultat`, `refus`) entre chaque sous-commande
typée ajoutée (`executeur`, `socle`, `promotion`, `session`) et le routeur unique
`commandes.executer` (ou `exec --requete`), sur des cas ok et des refus, ainsi que les
codes de sortie de la console (0 ok, 3 refus métier, 4 dépendance, 5 usage).
Les sessions sont exercées dans le même processus via `console.main([...])`.
"""
from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import sessions as SES  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import console  # noqa: E402


def _requete(commande: str, params: dict) -> dict:
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


class TestConsoleEtendue(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="drave_a13_")
        self._n = 0
        self._horloge = {"t": 1000.0}
        C.configurer(socle_path="", reinitialiser_store=True)

    def tearDown(self):
        C.configurer(socle_path="", reinitialiser_store=True)
        self._tmp.cleanup()

    # -- helpers -----------------------------------------------------------
    def _appeler_console(self, args: list[str]) -> tuple[int, dict | None, str, str]:
        buf, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
            try:
                code = console.main(args)
            except SystemExit as exc:
                code = exc.code if isinstance(exc.code, int) else 1
        out = buf.getvalue()
        try:
            rep = json.loads(out) if out.strip() else None
        except json.JSONDecodeError:
            rep = None
        return code, rep, out, err.getvalue()

    def _socle_frais(self, textes: tuple[str, ...] = ()) -> None:
        self._n += 1
        chemin = pathlib.Path(self._tmp.name) / f"socle-{self._n}.jsonl"
        C.configurer(socle_path=str(chemin), reinitialiser_store=True)
        for t in textes:
            C.executer(_requete("socle.enregistrer", {"texte": t, "langue": "fr"}))

    def _store_fixe(self) -> SES.SessionStore:
        store = SES.SessionStore(horloge=lambda: self._horloge["t"])
        C.configurer(socle_path="", store=store)
        return store

    def _action_etat(self) -> tuple[dict, dict]:
        action = C.executer(_requete("action.interpreter",
                                     {"surface": "jouer case:4",
                                      "format": "commande-console"}))["resultat"]
        etat = C.executer(_requete("morpion.lire",
                                   {"surface": ".../.../..."}))["resultat"]["etat"]
        return action, etat

    def _parite(self, args: list[str], commande: str, params: dict,
                preparer, cas: str) -> tuple[dict, int]:
        preparer()
        code_c, rep_c, out_c, err_c = self._appeler_console(args)
        preparer()
        rep_r = C.executer(_requete(commande, params))
        self.assertIsNotNone(rep_c, f"{cas} : console sans réponse JSON ({out_c!r} {err_c!r})")
        for cle in ("statut", "resultat", "refus"):
            self.assertEqual(rep_c.get(cle), rep_r.get(cle), f"{cas} : {cle}")
        self.assertEqual(code_c, C.code_console(rep_r), f"{cas} : code de sortie")
        return rep_c, code_c

    def _creer_session(self, request: dict) -> None:
        C.executer(_requete("session.creer", request))

    # -- executeur ---------------------------------------------------------
    def test_parite_executeur(self):
        action, etat = self._action_etat()
        a_json = json.dumps(action, ensure_ascii=False)
        e_json = json.dumps(etat, ensure_ascii=False)
        prep = lambda: C.configurer(socle_path="", reinitialiser_store=True)  # noqa: E731
        rep, code = self._parite(
            ["--json", "executeur", "executer", "--action", a_json, "--etat", e_json,
             "--permission", "partie.jouer", "--budget", "2"],
            "executeur.executer",
            {"action": action, "etat": etat, "permissions": ["partie.jouer"],
             "confirmation": False, "budget": 2},
            prep, "executeur ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)
        rep, code = self._parite(
            ["--json", "executeur", "executer", "--action", a_json, "--etat", e_json],
            "executeur.executer",
            {"action": action, "etat": etat, "permissions": [], "confirmation": False},
            prep, "executeur refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(rep["refus"]["code"], "PERMISSION_REFUSEE")
        self.assertEqual(code, 3)

    # -- socle -------------------------------------------------------------
    def test_parite_socle(self):
        # enregistrer
        rep, code = self._parite(
            ["--json", "socle", "enregistrer", "Le dragon dort.",
             "--langue", "fr", "--source", "test"],
            "socle.enregistrer",
            {"texte": "Le dragon dort.", "langue": "fr", "source": "test"},
            lambda: self._socle_frais(), "socle.enregistrer ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)
        obj = rep["resultat"]["objet"]
        oid = obj["id"]
        obj_json = json.dumps(obj, ensure_ascii=False)
        # lire : ok et refus
        rep, code = self._parite(
            ["--json", "socle", "lire", oid], "socle.lire", {"id": oid},
            lambda: self._socle_frais(("Le dragon dort.",)), "socle.lire ok")
        self.assertEqual(rep["statut"], "ok")
        rep, code = self._parite(
            ["--json", "socle", "lire", "inconnu"], "socle.lire", {"id": "inconnu"},
            lambda: self._socle_frais(), "socle.lire refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)
        # decoder : objet, id et refus
        rep, code = self._parite(
            ["--json", "socle", "decoder", "--objet", obj_json],
            "socle.decoder", {"objet": obj}, lambda: self._socle_frais(),
            "socle.decoder objet ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["resultat"]["texte"], "Le dragon dort.")
        rep, code = self._parite(
            ["--json", "socle", "decoder", "--id", oid],
            "socle.decoder", {"objet": oid},
            lambda: self._socle_frais(("Le dragon dort.",)), "socle.decoder id ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["resultat"]["texte"], "Le dragon dort.")
        rep, code = self._parite(
            ["--json", "socle", "decoder", "--objet", '{"x": 1}'],
            "socle.decoder", {"objet": {"x": 1}}, lambda: self._socle_frais(),
            "socle.decoder refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)
        # diff
        obj2 = C.executer(_requete("socle.enregistrer",
                                   {"texte": "Le chat mange.", "langue": "fr"}))["resultat"]["objet"]
        rep, code = self._parite(
            ["--json", "socle", "diff", "--a", obj_json,
             "--b", json.dumps(obj2, ensure_ascii=False)],
            "socle.diff", {"a": obj, "b": obj2}, lambda: self._socle_frais(),
            "socle.diff ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertFalse(rep["resultat"]["identiques"])
        # version : ok et refus
        rep, code = self._parite(
            ["--json", "socle", "version"], "socle.version", {},
            lambda: self._socle_frais(), "socle.version ok")
        self.assertEqual(rep["statut"], "ok")
        rep, code = self._parite(
            ["--json", "socle", "version", "--dictionnaire", '{"schema": "drave.dictionnaire"}'],
            "socle.version", {"dictionnaire": {"schema": "drave.dictionnaire"}},
            lambda: self._socle_frais(), "socle.version refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)
        # candidats : --texte et --textes
        textes = ["Le dragon dort.", "Le dragon mange."]
        rep, code = self._parite(
            ["--json", "socle", "candidats", "--texte", *textes],
            "socle.candidats", {"textes": textes}, lambda: self._socle_frais(),
            "socle.candidats texte ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["resultat"]["n"], 2)
        rep, code = self._parite(
            ["--json", "socle", "candidats", "--textes",
             json.dumps(["Le dragon dort."], ensure_ascii=False)],
            "socle.candidats", {"textes": ["Le dragon dort."]}, lambda: self._socle_frais(),
            "socle.candidats textes ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["resultat"]["n"], 1)

    # -- promotion ---------------------------------------------------------
    def test_parite_promotion(self):
        textes = ["Le dragon dort.", "Le dragon mange."]
        rep, code = self._parite(
            ["--json", "promotion", "detecter", "--texte", *textes],
            "promotion.detecter", {"textes": textes}, lambda: self._socle_frais(),
            "promotion.detecter ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertIn("dragon", rep["resultat"]["eligibles"])
        rep, code = self._parite(
            ["--json", "promotion", "detecter", "--textes",
             json.dumps(textes, ensure_ascii=False), "--min-contenus", "3"],
            "promotion.detecter", {"textes": textes, "min_contenus": 3},
            lambda: self._socle_frais(), "promotion.detecter textes/seuil ok")
        self.assertEqual(rep["statut"], "ok")
        rep, code = self._parite(
            ["--json", "promotion", "detecter", "--texte", *textes, "--min-contenus", "0"],
            "promotion.detecter", {"textes": textes, "min_contenus": 0},
            lambda: self._socle_frais(), "promotion.detecter refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)
        fait = {"porte": True, "controle_negatif": "temoin"}
        rep, code = self._parite(
            ["--json", "promotion", "promouvoir", "--texte", *textes,
             "--ecart", "dragon", "--fait", json.dumps(fait, ensure_ascii=False),
             "--cible", "noyau", "--reference-git", "ref-test"],
            "promotion.promouvoir",
            {"textes": textes, "ecart": "dragon", "fait": fait,
             "cible": "noyau", "reference_git": "ref-test"},
            lambda: self._socle_frais(), "promotion.promouvoir ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)
        rep, code = self._parite(
            ["--json", "promotion", "promouvoir", "--texte", *textes,
             "--ecart", "dragon", "--fait", json.dumps(fait, ensure_ascii=False),
             "--min-contenus", "3"],
            "promotion.promouvoir",
            {"textes": textes, "ecart": "dragon", "fait": fait, "min_contenus": 3},
            lambda: self._socle_frais(), "promotion.promouvoir seuil refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)
        rep, code = self._parite(
            ["--json", "promotion", "promouvoir", "--texte", *textes,
             "--ecart", "dragon", "--fait", '{"porte": true}'],
            "promotion.promouvoir",
            {"textes": textes, "ecart": "dragon", "fait": {"porte": True}},
            lambda: self._socle_frais(), "promotion.promouvoir refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(code, 3)

    # -- session -----------------------------------------------------------
    def test_parite_session(self):
        etat_json = json.dumps({"x": 1})
        rep, code = self._parite(
            ["--json", "session", "creer", "--genre", "executeur",
             "--permission", "partie.jouer", "maths.calculer",
             "--max-noeuds", "5", "--ttl", "60", "--etat", etat_json],
            "session.creer",
            {"genre": "executeur", "permissions": ["partie.jouer", "maths.calculer"],
             "max_noeuds": 5, "ttl_s": 60.0, "etat": {"x": 1}},
            self._store_fixe, "session.creer executeur ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)
        self.assertEqual(rep["resultat"]["genre"], "executeur")
        rep, code = self._parite(
            ["--json", "session", "creer"], "session.creer",
            {"genre": "interaction", "permissions": [], "max_noeuds": 50},
            self._store_fixe, "session.creer interaction ok")
        self.assertEqual(rep["statut"], "ok")

        # lister
        def prep_lister():
            self._store_fixe()
            self._creer_session({"genre": "interaction", "permissions": [],
                                 "max_noeuds": 50})

        rep, code = self._parite(
            ["--json", "session", "lister"], "session.lister", {},
            prep_lister, "session.lister ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(rep["resultat"]["n"], 1)

        # evenement : ok et refus
        evt = {"type": "demande", "surface": "jouer case:4", "format": "commande-console"}

        def prep_evenement():
            self._store_fixe()
            self._creer_session({"genre": "interaction", "permissions": [],
                                 "max_noeuds": 50})

        rep, code = self._parite(
            ["--json", "session", "evenement", "--session-id", "sess-1",
             "--evenement", json.dumps(evt, ensure_ascii=False)],
            "session.evenement", {"session_id": "sess-1", "evenement": evt},
            prep_evenement, "session.evenement ok")
        self.assertEqual(rep["statut"], "ok")
        rep, code = self._parite(
            ["--json", "session", "evenement", "--session-id", "sess-999",
             "--evenement", '{"type": "interruption"}'],
            "session.evenement",
            {"session_id": "sess-999", "evenement": {"type": "interruption"}},
            self._store_fixe, "session.evenement refus")
        self.assertEqual(rep["statut"], "refus")
        self.assertEqual(rep["refus"]["code"], "SESSION_INCONNUE")
        self.assertEqual(code, 3)

        # executeur : action et etat d'une session
        action, etat = self._action_etat()
        action_json = json.dumps(action, ensure_ascii=False)
        contexte = {"confirmation": False}

        def prep_execution():
            self._store_fixe()
            self._creer_session({"genre": "executeur",
                                 "permissions": ["partie.jouer"],
                                 "max_noeuds": 50, "etat": etat})

        rep, code = self._parite(
            ["--json", "session", "executer", "--session-id", "sess-1",
             "--action", action_json,
             "--contexte", json.dumps(contexte)],
            "session.executer",
            {"session_id": "sess-1", "action": action, "contexte": contexte},
            prep_execution, "session.executer ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)

        def prep_annuler():
            prep_execution()
            C.executer(_requete("session.executer",
                                {"session_id": "sess-1", "action": action}))

        # On calcule l'execution_id sur un magasin neuf, puis on le rejoue identiquement
        # dans chaque préparation de `_parite`.
        prep_annuler()
        execution_id = C.executer(_requete(
            "session.audit", {"session_id": "sess-1"}))["resultat"]["resultat"]["journal"][-1]["execution_id"]
        rep, code = self._parite(
            ["--json", "session", "annuler", "--session-id", "sess-1",
             "--execution-id", execution_id],
            "session.annuler",
            {"session_id": "sess-1", "execution_id": execution_id},
            prep_annuler, "session.annuler ok")
        self.assertEqual(rep["statut"], "ok")

        def prep_audit():
            prep_annuler()

        rep, code = self._parite(
            ["--json", "session", "audit", "--session-id", "sess-1"],
            "session.audit", {"session_id": "sess-1"}, prep_audit, "session.audit ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertTrue(rep["resultat"]["resultat"]["journal"])

        def prep_fermer():
            self._store_fixe()
            self._creer_session({"genre": "interaction", "permissions": [],
                                 "max_noeuds": 50})

        rep, code = self._parite(
            ["--json", "session", "fermer", "--session-id", "sess-1"],
            "session.fermer", {"session_id": "sess-1"}, prep_fermer,
            "session.fermer ok")
        self.assertEqual(rep["statut"], "ok")
        self.assertEqual(code, 0)

    # -- codes de sortie ---------------------------------------------------
    def test_codes_sortie(self):
        # 0 : succès
        code, rep, _, _ = self._appeler_console(["--json", "socle", "version"])
        self.assertEqual(code, 0)
        self.assertEqual(rep["statut"], "ok")
        # 3 : refus métier
        code, rep, _, _ = self._appeler_console(
            ["--json", "promotion", "detecter", "--texte",
             "Le dragon dort.", "Le dragon mange.", "--min-contenus", "0"])
        self.assertEqual(code, 3)
        self.assertEqual(rep["statut"], "refus")
        # 4 : dépendance indisponible (traduction sans client)
        code, rep, _, _ = self._appeler_console(
            ["--json", "traduire", "Le chat dort.", "--de", "fr", "--vers", "en",
             "--mode", "professeur"])
        self.assertEqual(code, 4)
        self.assertEqual(rep["statut"], "indisponible")
        # 5 : usage (sous-commande incomplète)
        code, rep, _, _ = self._appeler_console(["--json", "socle", "decoder"])
        self.assertEqual(code, 5)
        self.assertIsNone(rep)
        # 5 : usage (JSON illisible)
        code, rep, _, err = self._appeler_console(
            ["--json", "executeur", "executer", "--action", "{x"])
        self.assertEqual(code, 5)
        self.assertIsNone(rep)
        self.assertIn("action JSON illisible", err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
