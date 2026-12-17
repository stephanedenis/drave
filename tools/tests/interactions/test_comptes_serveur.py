#!/usr/bin/env python3
"""test_comptes_serveur.py — I12 : serveur HTTP avec comptes persistants.

Serveur éphémère `127.0.0.1:0` configuré par `comptes_fichier` : authentification
Bearer par compte (admin/opérateur/lecteur), non-élévation 403, mauvais jeton 403,
sans jeton 401, routes d'administration `/api/v1/comptes` (liste sans secrets,
création, révocation, rotation, réactivation, permissions) avec refus nommés
401/403/404/422, quota par identité, persistance après redémarrage, aucun jeton
en clair dans les réponses (hors création/rotation) ni dans le fichier, exclusivité
avec `--jeton`/`--jetons-fichier`, et une vérification TLS par comptes.

Usage : `python3 -m unittest tools.tests.interactions.test_comptes_serveur -v`
"""
from __future__ import annotations

import http.client
import json
import pathlib
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import comptes as CPT  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402


def _requete(port: int, methode: str, chemin: str, corps=None,
             entetes: dict | None = None, tls: bool = False):
    headers = dict(entetes or {})
    body = None
    if corps is not None:
        body = json.dumps(corps, ensure_ascii=False).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    ctx = None
    if tls:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        conn = http.client.HTTPSConnection("127.0.0.1", port, timeout=5,
                                           context=ctx)
    else:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        conn.request(methode, chemin, body=body, headers=headers)
        rep = conn.getresponse()
        brut = rep.read()
        statut = rep.status
        entetes_rep = {k.lower(): v for k, v in rep.getheaders()}
    finally:
        conn.close()
    texte = brut.decode("utf-8", "replace")
    try:
        obj = json.loads(texte)
    except json.JSONDecodeError:
        obj = None
    contexte = (f"{methode} {chemin} entetes={headers} corps={corps!r} -> "
                f"HTTP {statut} {texte[:300]!r}")
    return statut, texte, obj, entetes_rep, contexte


class TestComptesServeur(unittest.TestCase):
    def setUp(self) -> None:
        self.td = tempfile.TemporaryDirectory(prefix="drave_comptes_srv_")
        self.dossier = pathlib.Path(self.td.name)
        self.fichier = self.dossier / "comptes.json"
        self.serveurs: list = []
        self.fils: list[threading.Thread] = []
        self.addCleanup(self._nettoyer)

    def _nettoyer(self) -> None:
        for srv in self.serveurs:
            srv.shutdown()
            srv.server_close()
        for fil in self.fils:
            fil.join(timeout=5)
        self.td.cleanup()

    def _comptes_initiaux(self) -> dict:
        st = CPT.ComptesStore(chemin=self.fichier)
        admin = st.creer("alice", role="admin")
        op = st.creer("bob", role="operateur")
        lect = st.creer("claire", role="lecteur")
        return {"admin": admin, "operateur": op, "lecteur": lect,
                "store": st}

    def _demarrer(self, **kwargs):
        srv = S.creer_serveur("127.0.0.1", 0,
                              comptes_fichier=str(self.fichier), **kwargs)
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        self.serveurs.append(srv)
        self.fils.append(fil)
        return srv, srv.server_address[1]

    @staticmethod
    def _auth(jeton: str) -> dict:
        return {"Authorization": "Bearer " + jeton}

    def _refus(self, rep, statut: int, code: str) -> None:
        st, _texte, obj, _entetes, contexte = rep
        self.assertEqual(st, statut, f"{contexte} — attendu HTTP {statut}")
        self.assertIsInstance(obj, dict, contexte)
        refus = (obj or {}).get("refus") or {}
        self.assertEqual(refus.get("code"), code, contexte)

    # -- 1) auth serveur par comptes + non-élévation -----------------------
    def test_01_auth_comptes_roles_et_non_elevation(self) -> None:
        c = self._comptes_initiaux()
        _srv, port = self._demarrer()

        rep = _requete(port, "GET", "/api/v1/sante")
        self._refus(rep, 401, "JETON_MANQUANT")
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth("mauvais-jeton"))
        self._refus(rep, 403, "JETON_REFUSE")

        for role in ("admin", "operateur", "lecteur"):
            rep = _requete(port, "GET", "/api/v1/sante",
                           entetes=self._auth(c[role]["jeton"]))
            self.assertEqual(rep[0], 200, rep[4])
            self.assertEqual(rep[2].get("statut"), "ok", rep[4])

        # Opérateur : hérite de son rôle, ne peut pas demander admin.
        rep = _requete(port, "POST", "/api/v1/sessions",
                       corps={"genre": "executeur"},
                       entetes=self._auth(c["operateur"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])
        self.assertEqual(rep[2]["resultat"]["permissions"],
                         ["ecriture", "lecture", "sessions"], rep[4])
        rep = _requete(port, "POST", "/api/v1/sessions",
                       corps={"genre": "executeur", "permissions": ["admin"]},
                       entetes=self._auth(c["operateur"]["jeton"]))
        self._refus(rep, 403, "PERMISSION_REFUSEE")

        # Lecteur : lecture seule, écriture refusée.
        rep = _requete(port, "POST", "/api/v1/sessions",
                       corps={"genre": "executeur", "permissions": ["ecriture"]},
                       entetes=self._auth(c["lecteur"]["jeton"]))
        self._refus(rep, 403, "PERMISSION_REFUSEE")
        rep = _requete(port, "POST", "/api/v1/sessions",
                       corps={"genre": "executeur"},
                       entetes=self._auth(c["lecteur"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])
        self.assertEqual(rep[2]["resultat"]["permissions"], ["lecture"], rep[4])

        # Révocation : le jeton est refusé 403 ; réactivation : 200 de nouveau.
        st = c["store"]
        st.revoquer("bob")
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(c["operateur"]["jeton"]))
        self._refus(rep, 403, "JETON_REFUSE")
        st.reactiver("bob")
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(c["operateur"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])

    # -- 2) routes d'administration HTTP -----------------------------------
    def test_02_admin_http_et_refus_nommes(self) -> None:
        c = self._comptes_initiaux()
        _srv, port = self._demarrer()
        admin = self._auth(c["admin"]["jeton"])
        op = self._auth(c["operateur"]["jeton"])

        # Sans jeton / mauvais jeton / non-admin sur les routes admin.
        rep = _requete(port, "GET", "/api/v1/comptes")
        self._refus(rep, 401, "JETON_MANQUANT")
        rep = _requete(port, "GET", "/api/v1/comptes",
                       entetes=self._auth("inconnu"))
        self._refus(rep, 403, "JETON_REFUSE")
        rep = _requete(port, "GET", "/api/v1/comptes", entetes=op)
        self._refus(rep, 403, "PERMISSION_REFUSEE")
        rep = _requete(port, "POST", "/api/v1/comptes",
                       corps={"nom": "x", "role": "lecteur"}, entetes=op)
        self._refus(rep, 403, "PERMISSION_REFUSEE")
        rep = _requete(port, "DELETE", "/api/v1/comptes/bob", entetes=op)
        self._refus(rep, 403, "PERMISSION_REFUSEE")

        # Liste admin sans secrets.
        rep = _requete(port, "GET", "/api/v1/comptes", entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        self.assertEqual(rep[2].get("schema"), "drave.reponse", rep[4])
        self.assertEqual(rep[2].get("commande"), "comptes.lister", rep[4])
        resultat = rep[2]["resultat"]
        self.assertEqual(resultat.get("schema"), "drave.comptes", rep[4])
        noms = [x["nom"] for x in resultat["comptes"]]
        self.assertEqual(noms, ["alice", "bob", "claire"], rep[4])
        texte_liste = rep[1]
        for role in ("admin", "operateur", "lecteur"):
            self.assertNotIn(c[role]["jeton"], texte_liste, rep[4])
        self.assertNotIn("empreinte_jeton", texte_liste, rep[4])
        self.assertNotIn("sel", texte_liste, rep[4])

        # Création admin : jeton rendu une fois ; doublon 422 ; invalide 422.
        rep = _requete(port, "POST", "/api/v1/comptes",
                       corps={"nom": "dave", "role": "lecteur"}, entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        jeton_dave = rep[2]["resultat"]["jeton"]
        self.assertTrue(jeton_dave)
        rep = _requete(port, "POST", "/api/v1/comptes",
                       corps={"nom": "dave", "role": "lecteur"}, entetes=admin)
        self._refus(rep, 422, "COMPTE_EXISTANT")
        rep = _requete(port, "POST", "/api/v1/comptes",
                       corps={"nom": "nom invalide"}, entetes=admin)
        self._refus(rep, 422, "PARAMS_INVALIDE")

        # Rotation : nouveau jeton accepté, ancien refusé.
        rep = _requete(port, "POST", "/api/v1/comptes/dave/jeton",
                       entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        nouveau = rep[2]["resultat"]["jeton"]
        self.assertNotEqual(nouveau, jeton_dave)
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(jeton_dave))
        self._refus(rep, 403, "JETON_REFUSE")
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(nouveau))
        self.assertEqual(rep[0], 200, rep[4])

        # Permissions et rôle via HTTP.
        rep = _requete(port, "POST", "/api/v1/comptes/dave/permissions",
                       corps={"permissions": ["lecture", "rapport"]},
                       entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        self.assertEqual(rep[2]["resultat"]["compte"]["permissions"],
                         ["lecture", "rapport"], rep[4])
        rep = _requete(port, "POST", "/api/v1/comptes/dave/permissions",
                       corps={}, entetes=admin)
        self._refus(rep, 422, "PARAMS_INVALIDE")

        # Révocation / réactivation / 404.
        rep = _requete(port, "DELETE", "/api/v1/comptes/dave", entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        self.assertFalse(rep[2]["resultat"]["compte"]["actif"], rep[4])
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(nouveau))
        self._refus(rep, 403, "JETON_REFUSE")
        rep = _requete(port, "POST", "/api/v1/comptes/dave/reactiver",
                       entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        self.assertTrue(rep[2]["resultat"]["compte"]["actif"], rep[4])
        rep = _requete(port, "GET", "/api/v1/sante",
                       entetes=self._auth(nouveau))
        self.assertEqual(rep[0], 200, rep[4])
        rep = _requete(port, "DELETE", "/api/v1/comptes/inconnu", entetes=admin)
        self._refus(rep, 404, "COMPTE_INCONNU")
        rep = _requete(port, "POST", "/api/v1/comptes/inconnu/jeton",
                       entetes=admin)
        self._refus(rep, 404, "COMPTE_INCONNU")

        # Aucun jeton en clair dans le fichier.
        brut = self.fichier.read_text(encoding="utf-8")
        for jeton in (c["admin"]["jeton"], c["operateur"]["jeton"],
                      c["lecteur"]["jeton"], jeton_dave, nouveau):
            self.assertNotIn(jeton, brut)

    # -- 3) quota par identité ---------------------------------------------
    def test_03_quota_par_identite(self) -> None:
        c = self._comptes_initiaux()
        _srv, port = self._demarrer(limite_requetes=2, fenetre_s=60.0)
        alice = self._auth(c["admin"]["jeton"])
        bob = self._auth(c["operateur"]["jeton"])
        for i in range(2):
            rep = _requete(port, "GET", "/api/v1/sante", entetes=alice)
            self.assertEqual(rep[0], 200, f"requête {i + 1}: {rep[4]}")
        rep = _requete(port, "GET", "/api/v1/sante", entetes=alice)
        self._refus(rep, 429, "QUOTA_DEPASSE")
        self.assertIsNotNone(rep[3].get("retry-after"), rep[4])
        # Une autre identité n'est pas affectée par le quota d'Alice.
        rep = _requete(port, "GET", "/api/v1/sante", entetes=bob)
        self.assertEqual(rep[0], 200, rep[4])

    # -- 4) persistance après redémarrage ----------------------------------
    def test_04_persistance_apres_redemarrage(self) -> None:
        c = self._comptes_initiaux()
        srv1, port1 = self._demarrer()
        admin = self._auth(c["admin"]["jeton"])
        rep = _requete(port1, "POST", "/api/v1/comptes",
                       corps={"nom": "dave", "role": "operateur"},
                       entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        jeton_dave = rep[2]["resultat"]["jeton"]
        rep = _requete(port1, "DELETE", "/api/v1/comptes/claire",
                       entetes=admin)
        self.assertEqual(rep[0], 200, rep[4])
        srv1.shutdown()
        srv1.server_close()
        self.serveurs.remove(srv1)
        fil = self.fils.pop()
        fil.join(timeout=5)

        srv2, port2 = self._demarrer()
        # Le compte créé et le jeton survivent au redémarrage.
        rep = _requete(port2, "GET", "/api/v1/sante",
                       entetes=self._auth(jeton_dave))
        self.assertEqual(rep[0], 200, rep[4])
        # La révocation survit aussi.
        rep = _requete(port2, "GET", "/api/v1/sante",
                       entetes=self._auth(c["lecteur"]["jeton"]))
        self._refus(rep, 403, "JETON_REFUSE")
        rep = _requete(port2, "GET", "/api/v1/comptes",
                       entetes=self._auth(c["admin"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])
        self.assertEqual([x["nom"] for x in rep[2]["resultat"]["comptes"]],
                         ["alice", "bob", "claire", "dave"], rep[4])
        self.assertIsNotNone(srv2)

    # -- 5) exclusivité et fichier corrompu au démarrage -------------------
    def test_05_exclusivite_et_fichier_corrompu(self) -> None:
        with self.assertRaises(ValueError):
            S.creer_serveur("127.0.0.1", 0, jeton="x",
                            comptes_fichier=str(self.fichier))
        with self.assertRaises(ValueError):
            S.creer_serveur("127.0.0.1", 0,
                            jetons={"x": {"nom": "a"}},
                            comptes_fichier=str(self.fichier))
        corrompu = self.dossier / "corrompu.json"
        corrompu.write_text("{illisible", encoding="utf-8")
        with self.assertRaises(CPT.Refus) as ctx:
            S.creer_serveur("127.0.0.1", 0, comptes_fichier=str(corrompu))
        self.assertEqual(ctx.exception.code, "COMPTES_ILLISIBLES")

    # -- 6) HTTPS/mTLS : auth par comptes ----------------------------------
    def test_06_tls_comptes(self) -> None:
        cert = self.dossier / "cert.pem"
        cle = self.dossier / "key.pem"
        r = subprocess.run(
            ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes",
             "-keyout", str(cle), "-out", str(cert), "-days", "1",
             "-subj", "/CN=localhost"],
            capture_output=True, text=True, timeout=30)
        if r.returncode != 0:
            self.skipTest(f"openssl indisponible : {r.stderr!r}")
        c = self._comptes_initiaux()
        srv = S.creer_serveur(
            "127.0.0.1", 0, comptes_fichier=str(self.fichier),
            cert=str(cert), cle=str(cle))
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        self.serveurs.append(srv)
        self.fils.append(fil)
        port = srv.server_address[1]
        rep = _requete(port, "GET", "/api/v1/sante", tls=True)
        self._refus(rep, 401, "JETON_MANQUANT")
        rep = _requete(port, "GET", "/api/v1/sante", tls=True,
                       entetes=self._auth(c["operateur"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])
        rep = _requete(port, "GET", "/api/v1/comptes", tls=True,
                       entetes=self._auth(c["admin"]["jeton"]))
        self.assertEqual(rep[0], 200, rep[4])
        rep = _requete(port, "GET", "/api/v1/comptes", tls=True,
                       entetes=self._auth(c["operateur"]["jeton"]))
        self._refus(rep, 403, "PERMISSION_REFUSEE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
