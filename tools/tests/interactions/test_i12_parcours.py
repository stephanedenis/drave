#!/usr/bin/env python3
"""test_i12_parcours.py — A309 : parcours d'intégration I12 de bout en bout.

Un serveur éphémère `127.0.0.1:0` en mTLS + CRL + comptes persistants
(`--comptes-fichier`), sessions et socle temporaires, est exercé de bout en bout :
certificats valide/révoqué, authentification par comptes et non-élévation, socle
persistant via HTTP puis adaptateur fichiers et vue OntoWave, file d'exécution
durable, sessions persistées, arrêt propre et contrôles négatifs (aucun 500 ni
Traceback, aucun jeton en clair dans les réponses ou les fichiers).

Usage : `python3 -m unittest tools.tests.interactions.test_i12_parcours -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import ssl
import stat
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import adaptateur_fichiers as AF  # noqa: E402
from tools.interactions import adaptateur_ontowave as AOW  # noqa: E402
from tools.interactions import file_execution as FE  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import comptes as CPT  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.tests.interactions.test_tls_extra import _fabriquer  # noqa: E402


def _https(port: int, methode: str, chemin: str, corps=None,
           entetes: dict | None = None,
           cert: tuple[str, str] | None = None):
    """Requête HTTPS mTLS ; rend None si l'échec est TLS/réseau (avant réponse HTTP)."""
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    if cert is not None:
        ctx.load_cert_chain(certfile=cert[0], keyfile=cert[1])
    try:
        conn = http.client.HTTPSConnection("127.0.0.1", port, timeout=3, context=ctx)
        try:
            conn.request(methode, chemin, body=body, headers=headers)
            rep = conn.getresponse()
            brut = rep.read()
            statut = rep.status
        finally:
            conn.close()
    except (ssl.SSLError, OSError, http.client.HTTPException):
        return None
    texte = brut.decode("utf-8", "replace")
    try:
        obj = json.loads(texte)
    except json.JSONDecodeError:
        obj = None
    return statut, texte, obj


class TestI12Parcours(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp_certs = tempfile.TemporaryDirectory(prefix="drave_i12_certs_")
        cls.certs_base = pathlib.Path(cls._tmp_certs.name)
        cls.certs = _fabriquer(cls.certs_base)

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp_certs.cleanup()

    def setUp(self) -> None:
        self._ancien_socle = C._SOCLE_PATH
        self._ancien_store = C._STORE
        self.addCleanup(self._restaurer_globaux)
        self.td = tempfile.TemporaryDirectory(prefix="drave_i12_parcours_")
        self.base = pathlib.Path(self.td.name)
        self.addCleanup(self.td.cleanup)
        self.comptes_path = self.base / "comptes.json"
        self.sessions_path = self.base / "sessions.json"
        self.socle_path = self.base / "socle.jsonl"
        self.file_path = self.base / "file.json"
        self.export_dir = self.base / "export"
        self._reponses: list[tuple[str, int, str]] = []
        self.srv = None
        self.fil = None
        self._arrete = False

    def _restaurer_globaux(self) -> None:
        C.configurer(socle_path=self._ancien_socle or "", store=self._ancien_store)

    def _requete(self, methode: str, chemin: str, corps=None,
                 entetes: dict | None = None, cert: str = "valide"):
        choix = None
        if cert == "valide":
            choix = (str(self.certs["cli2.crt"]), str(self.certs["cli2.key"]))
        elif cert == "revoque":
            choix = (str(self.certs["cli.crt"]), str(self.certs["cli.key"]))
        rep = _https(self.port, methode, chemin, corps=corps,
                     entetes=entetes, cert=choix)
        if rep is not None:
            self._reponses.append((f"{methode} {chemin}", rep[0], rep[1]))
        return rep

    def _refus(self, rep, statut: int, code: str) -> None:
        self.assertIsNotNone(rep, f"réponse HTTP attendue (TLS ok), obtenu None")
        st, texte, obj = rep
        self.assertEqual(st, statut, f"HTTP {st} au lieu de {statut} : {texte[:300]!r}")
        self.assertIsInstance(obj, dict, texte[:300])
        self.assertEqual((obj.get("refus") or {}).get("code"), code, texte[:300])

    def _arreter_serveur(self) -> float:
        if self.srv is None or self._arrete:
            return 0.0
        t0 = time.perf_counter()
        try:
            self.srv.shutdown()
            self.srv.server_close()
            if self.fil is not None:
                self.fil.join(timeout=5)
        finally:
            self._arrete = True
        return time.perf_counter() - t0

    def test_parcours_integral_i12(self) -> None:
        # 1) Comptes persistants : un admin + un opérateur limité à `partie.jouer`.
        store = CPT.ComptesStore(chemin=self.comptes_path)
        admin = store.creer("alice", role="admin")
        operateur = store.creer("bob", role="operateur", permissions=["partie.jouer"])
        jeton_admin = admin["jeton"]
        jeton_op = operateur["jeton"]
        self.assertNotEqual(jeton_admin, jeton_op)

        self.srv = S.creer_serveur(
            "127.0.0.1", 0,
            cert=str(self.certs["srv.crt"]), cle=str(self.certs["srv.key"]),
            ca_clients=str(self.certs["ca.crt"]), crl=str(self.certs["crl.pem"]),
            comptes_fichier=str(self.comptes_path),
            sessions_path=str(self.sessions_path),
            socle_path=str(self.socle_path))
        self.port = self.srv.server_address[1]
        self.fil = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.fil.start()
        self.addCleanup(self._arreter_serveur)

        auth_admin = {"Authorization": "Bearer " + jeton_admin}
        auth_op = {"Authorization": "Bearer " + jeton_op}

        # 2) HTTPS mTLS + CRL + jeton opérateur.
        rep = self._requete("GET", "/api/v1/sante", entetes=auth_op)
        self.assertIsNotNone(rep)
        self.assertEqual(rep[0], 200, rep[1][:300])
        self.assertEqual(rep[2].get("statut"), "ok", rep[1][:300])

        rep = self._requete("GET", "/api/v1/diagnostic", entetes=auth_op)
        self.assertIsNotNone(rep)
        self.assertEqual(rep[0], 200, rep[1][:300])
        diag = rep[2]["resultat"]
        self.assertTrue(diag["ok"])
        self.assertEqual(diag["n_total"], 16)
        self.assertEqual(diag["n_ok"], 16)

        # Sans certificat client ou certificat révoqué : l'échec TLS est antérieur à HTTP.
        self.assertIsNone(self._requete("GET", "/api/v1/sante", cert="aucun"))
        self.assertIsNone(self._requete("GET", "/api/v1/sante", cert="revoque"))

        # Admin : liste sans secret et création d'un compte.
        rep = self._requete("GET", "/api/v1/comptes", entetes=auth_admin)
        self.assertIsNotNone(rep)
        self.assertEqual(rep[0], 200, rep[1][:300])
        liste = rep[2]["resultat"]["comptes"]
        self.assertEqual(sorted(c["nom"] for c in liste), ["alice", "bob"])
        for compte in liste:
            self.assertEqual(set(compte),
                             {"nom", "role", "permissions", "actif", "cree", "modifie"})
        self.assertNotIn(jeton_admin, rep[1])
        self.assertNotIn(jeton_op, rep[1])
        self.assertNotIn("empreinte_jeton", rep[1])

        rep = self._requete("POST", "/api/v1/comptes",
                            corps={"nom": "dave", "role": "operateur"},
                            entetes=auth_admin)
        self.assertIsNotNone(rep)
        self.assertEqual(rep[0], 200, rep[1][:300])
        jeton_dave = rep[2]["resultat"].get("jeton")
        self.assertIsInstance(jeton_dave, str)
        self.assertTrue(jeton_dave)
        rep = self._requete("GET", "/api/v1/sante",
                            entetes={"Authorization": "Bearer " + jeton_dave})
        self.assertEqual(rep[0], 200, rep[1][:300])

        # Opérateur : administration des comptes refusée (non-élévation 403).
        self._refus(self._requete("GET", "/api/v1/comptes", entetes=auth_op),
                    403, "PERMISSION_REFUSEE")
        self._refus(self._requete("POST", "/api/v1/comptes",
                                  corps={"nom": "eve", "role": "operateur"},
                                  entetes=auth_op),
                    403, "PERMISSION_REFUSEE")
        # Sans jeton / mauvais jeton / jeton invalide.
        self._refus(self._requete("GET", "/api/v1/sante"), 401, "JETON_MANQUANT")
        self._refus(self._requete("GET", "/api/v1/sante",
                                  entetes={"Authorization": "Bearer mauvais-jeton"}),
                    403, "JETON_REFUSE")

        # 3) Socle persistant par HTTP : deux textes « dragon ».
        textes = ["Le dragon dort.", "Le dragon mange."]
        ids_attendus: dict[str, str] = {}
        for texte in textes:
            rep = self._requete(
                "POST", "/api/v1/commande",
                corps={"schema": "drave.commande", "version": 1,
                       "commande": "socle.enregistrer",
                       "params": {"texte": texte, "langue": "fr"}},
                entetes=auth_op)
            self.assertIsNotNone(rep)
            self.assertEqual(rep[0], 200, rep[1][:300])
            self.assertEqual(rep[2].get("statut"), "ok", rep[1][:300])
            objet = rep[2]["resultat"]["objet"]
            ids_attendus[objet["id"]] = texte
            self.assertEqual(objet["sha256"], objet["id"].split(":", 1)[1])

        socle = SOC.Socle(chemin=self.socle_path)
        self.assertEqual(len(socle.objets()), 2)

        exp = AF.exporter(socle, self.export_dir)
        self.assertTrue(exp["ok"])
        self.assertEqual(exp["nb_objets"], 2)
        for p in sorted(self.export_dir.rglob("*")):
            if p.is_file():
                self.assertEqual(stat.S_IMODE(p.stat().st_mode), 0o600,
                                 f"mode export != 0600 : {p}")
        imp = AF.importer(self.export_dir)
        self.assertTrue(imp["ok"])
        self.assertEqual(imp["nb_objets"], 2)
        self.assertEqual({o["id"] for o in imp["objets"]}, set(ids_attendus))
        for obj in imp["objets"]:
            dec = socle.decoder(obj, imp["dictionnaire"])
            self.assertTrue(dec.get("ok"), dec)
            self.assertEqual(dec["texte"], ids_attendus[obj["id"]])
            self.assertEqual(obj["sha256"], obj["id"].split(":", 1)[1])

        vue = AOW.vue_ontowave(socle)
        self.assertTrue(AOW.verifier_vue(vue))
        self.assertEqual(vue["meta"]["nb_objets"], 2)
        self.assertEqual(vue["meta"]["nb_noeuds"], len(vue["noeuds"]))

        # 4) File d'exécution durable : soumission idempotente, traitement, reprise.
        file = FE.FileExecution(self.file_path)
        s1 = file.soumettre("socle.enregistrer",
                            {"texte": "Le chat dort.", "langue": "fr"},
                            idempotence="i12-parcours-1")
        self.assertTrue(s1["ok"], s1)
        self.assertFalse(s1["deja"])
        job_id = s1["job"]["id"]
        s2 = file.soumettre("socle.enregistrer",
                            {"texte": "Le chat dort.", "langue": "fr"},
                            idempotence="i12-parcours-1")
        self.assertTrue(s2["ok"], s2)
        self.assertTrue(s2["deja"])
        self.assertEqual(s2["job"]["id"], job_id)
        traite = file.traiter_un("worker-i12")
        self.assertTrue(traite["ok"], traite)
        self.assertEqual(traite["job"]["id"], job_id)
        self.assertEqual(traite["job"]["etat"], "termine")
        self.assertEqual(traite["reponse"]["statut"], "ok")
        file2 = FE.FileExecution(self.file_path)
        relu = file2.lister()
        self.assertTrue(relu["ok"], relu)
        self.assertEqual(relu["n"], 1)
        self.assertEqual(relu["jobs"][0]["id"], job_id)
        self.assertEqual(relu["jobs"][0]["etat"], "termine")
        self.assertGreaterEqual(file2.audit()["n"], 3)

        # Session interaction créée par HTTP, puis relue par un second magasin.
        rep = self._requete("POST", "/api/v1/sessions",
                            corps={"genre": "interaction"}, entetes=auth_op)
        self.assertIsNotNone(rep)
        self.assertEqual(rep[0], 200, rep[1][:300])
        session_id = rep[2]["resultat"]["session_id"]
        store2 = SES.SessionStore(chemin=self.sessions_path)
        lister = store2.lister()
        self.assertTrue(lister["ok"], lister)
        sids = {s["session_id"]: s for s in lister["sessions"]}
        self.assertIn(session_id, sids)
        self.assertEqual(sids[session_id]["genre"], "interaction")

        # 5) Contrôles négatifs nommés.
        self._refus(self._requete("POST", "/api/v1/sessions",
                                  corps={"genre": "interaction",
                                         "permissions": ["admin"]},
                                  entetes=auth_op),
                    403, "PERMISSION_REFUSEE")
        self._refus(self._requete(
            "POST", "/api/v1/sessions/sess-inconnue/evenement",
            corps={"evenement": {"type": "interruption"}}, entetes=auth_op),
            422, "SESSION_INCONNUE")
        self._refus(self._requete("POST", "/api/v1/comptes/ghost/jeton",
                                  entetes=auth_admin),
                    404, "COMPTE_INCONNU")
        rep = self._requete("POST", "/api/v1/comptes/ghost/jeton", entetes=auth_admin)
        self.assertIn("ghost", rep[2]["refus"]["message"])

        # Arrêt propre du serveur < 2 s.
        duree_arret = self._arreter_serveur()
        self.assertFalse(self.fil.is_alive())
        self.assertLess(duree_arret, 2.0,
                        f"arrêt du serveur trop lent : {duree_arret:.3f} s")

        # Fichiers persistants en 0600, aucun résidu .tmp.*.
        for chemin in (self.sessions_path, self.socle_path,
                       self.comptes_path, self.file_path):
            self.assertTrue(chemin.exists(), f"fichier absent : {chemin}")
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600,
                             f"mode != 0600 : {chemin}")
        for p in sorted(self.base.rglob("*")):
            self.assertNotIn(".tmp.", p.name, f"résidu temporaire : {p}")

        # Aucun jeton en clair dans les réponses (hors création) ni dans les fichiers.
        creation = 0
        for etiquette, statut, texte in self._reponses:
            self.assertNotEqual(statut, 500, f"500 sur {etiquette} : {texte[:300]}")
            self.assertNotIn("Traceback", texte, f"Traceback sur {etiquette}")
            self.assertNotIn(jeton_admin, texte, f"jeton admin exposé sur {etiquette}")
            self.assertNotIn(jeton_op, texte, f"jeton opérateur exposé sur {etiquette}")
            if jeton_dave in texte:
                creation += 1
                self.assertEqual(etiquette, "POST /api/v1/comptes",
                                 f"jeton créé exposé sur {etiquette}")
        self.assertEqual(creation, 1)
        for p in sorted(self.base.rglob("*")):
            if not p.is_file():
                continue
            brut = p.read_bytes()
            for jeton in (jeton_admin, jeton_op, jeton_dave):
                self.assertNotIn(jeton.encode("utf-8"), brut,
                                 f"jeton en clair dans le fichier {p}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
