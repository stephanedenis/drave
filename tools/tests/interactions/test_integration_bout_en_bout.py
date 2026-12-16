#!/usr/bin/env python3
"""test_integration_bout_en_bout.py — A23 : chaîne complète formats → action → module → socle → session."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import promotion as P  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402


def _req(commande, params):
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _api(port, commande, params, entetes=None):
    import http.client
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    body = json.dumps(_req(commande, params), ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json", "Content-Length": str(len(body))}
    if entetes:
        headers.update(entetes)
    conn.request("POST", "/api/v1/commande", body=body, headers=headers)
    r = conn.getresponse()
    data = json.loads(r.read())
    conn.close()
    return r.status, data


class TestIntegrationBoutEnBout(unittest.TestCase):
    def test_formats_action_module_schemas(self):
        corps = {"type": "document", "titre": "Titre intégré",
                 "paragraphes": ["Le chat dort.", "Un \\ et un | et un <html>."],
                 "liste": ["alpha", "beta"]}
        emps = []
        schemas = V.charger_schemas()
        for fid in F.formats_ids():
            r = F.rendre(corps, fid, langue="fr")
            self.assertTrue(r["ok"], (fid, r))
            self.assertTrue(V.valider_enveloppe(r, schemas)[0], fid)
            rl = F.lire(r["surface"], fid)
            self.assertTrue(rl["ok"], (fid, rl))
            self.assertEqual(rl["corps"], corps, fid)
            self.assertEqual(rl["empreinte"], F.empreinte(corps), fid)
            self.assertEqual(F.detecte(r["surface"])["format"], fid)
            emps.append(rl["empreinte"])
        self.assertEqual(len(set(emps)), 1)
        self.assertEqual(M.route({"format": "markdown"})["module"], "format.markdown")
        self.assertEqual(M.route({"action": "morpion.jouer"})["module"], "action.morpion")
        act = A.interpreter("jouer case:4", "commande-console")
        self.assertTrue(act["ok"])
        self.assertEqual(A.interpreter("jouer case:4", "requete-http")["empreinte"],
                         A.interpreter("jouer case:4", "evenement-ui")["empreinte"])
        self.assertTrue(A.interpreter("action inconnue", "commande-console")["refus"])

    def test_socle_et_promotion(self):
        soc = SOC.Socle()
        textes = ["Le dragon dort.", "Le dragon mange.", "Le dragon et le chat."]
        for t in textes:
            self.assertTrue(soc.enregistrer(t, langue="fr")["ok"])
        det = P.detecter_candidats(soc)
        self.assertIn("dragon", det["eligibles"])
        r = P.promouvoir(soc, "dragon",
                         {"porte": True, "controle_negatif": "temoin", "dispositif": "integration"},
                         reference_git="integration")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["patchs_resorbes"], 3)
        self.assertTrue(V.valider_enveloppe(r, V.charger_schemas())[0])
        soc2 = SOC.Socle(r["dictionnaire"])
        for t in textes:
            rr = soc2.enregistrer(t, langue="fr")
            self.assertTrue(rr["ok"])
            self.assertEqual(soc2.decoder(rr["objet"])["texte"], t)
        self.assertNotEqual(r["dictionnaire_avant"]["version"],
                            r["dictionnaire_apres"]["version"])

    def test_session_http(self):
        temp = tempfile.TemporaryDirectory(prefix="drave_e2e_")
        socle_path = pathlib.Path(temp.name) / "socle.jsonl"
        sess_path = pathlib.Path(temp.name) / "sessions.json"
        jeton = "e2e-token"
        C.configurer(socle_path=str(socle_path), reinitialiser_store=True)
        srv = S.creer_serveur("127.0.0.1", 0, jeton=jeton,
                              socle_path=str(socle_path), sessions_path=str(sess_path))
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        h = {"Authorization": "Bearer " + jeton}
        try:
            st, r = _api(port, "socle.enregistrer", {"texte": "Le dragon dort.", "langue": "fr"}, h)
            self.assertEqual(st, 200, r)
            self.assertEqual(r["statut"], "ok")
            # session interaction
            st, r = _api(port, "session.creer", {"genre": "interaction"}, h)
            self.assertEqual(st, 200, r)
            sid = r["resultat"]["session_id"]
            st, r = _api(port, "session.evenement",
                         {"session_id": sid, "evenement": {"type": "demande",
                          "surface": "jouer case:4", "format": "commande-console"}}, h)
            self.assertEqual(st, 200, r)
            self.assertEqual(r["resultat"]["etat"]["statut"], "settled")
            # session exécuteur
            etat = {"jeu": "morpion", "nature": "etat",
                    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
                    "annotation": {"langue": "notation", "format": "canonique",
                                   "confiance": 1.0, "ambiguites": [], "surface": ""}}
            st, r = _api(port, "session.creer",
                         {"genre": "executeur", "permissions": ["partie.jouer"],
                          "etat": etat}, h)
            self.assertEqual(st, 200, r)
            sx = r["resultat"]["session_id"]
            act = A.interpreter("jouer case:0", "commande-console")
            st, r = _api(port, "session.executer", {"session_id": sx, "action": act}, h)
            self.assertEqual(st, 200, r)
            ex_id = r["resultat"]["resultat"]["execution_id"]
            self.assertTrue(r["resultat"]["resultat"]["effets"][0]["verifie"])
            st, r = _api(port, "session.annuler",
                         {"session_id": sx, "execution_id": ex_id}, h)
            self.assertEqual(st, 200, r)
            etat_apres = r["resultat"]["etat"]
            self.assertEqual(etat_apres["corps"]["cases"], [None] * 9)
            st, r = _api(port, "session.audit", {"session_id": sx}, h)
            self.assertEqual(st, 200, r)
            self.assertTrue(r["resultat"]["resultat"]["journal"])
            # session inconnue → refus nommé
            st, r = _api(port, "session.evenement",
                         {"session_id": "sess-999", "evenement": {"type": "interruption"}}, h)
            self.assertEqual(st, 422)
            self.assertEqual(r["refus"]["code"], "SESSION_INCONNUE")
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)
            C.configurer(socle_path="", reinitialiser_store=True)
            temp.cleanup()


if __name__ == "__main__":
    unittest.main(verbosity=2)
