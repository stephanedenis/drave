#!/usr/bin/env python3
"""test_coherence_catalogue_diagnostic.py — A199 : cohérence croisée des vues de santé.

Compare le catalogue agrégé (`tools.interfaces.catalogue`) et le diagnostic de santé
(`tools.interactions.diagnostic`) : compteurs, registres, schémas, dictionnaire, CLI
`--porte`/`--json`, route HTTP `GET /api/v1/diagnostic` et contrôles négatifs.

Stdlib uniquement, déterministe, sans réseau externe (serveur éphémère sur 127.0.0.1:0).
"""
from __future__ import annotations

import contextlib
import copy
import http.client
import io
import json
import pathlib
import subprocess
import sys
import threading
import time
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import diagnostic as D  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import socle as S  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import catalogue as CAT  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as SERVEUR  # noqa: E402


class TestCoherenceCatalogueDiagnostic(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalogue = CAT.construire()
        cls.diagnostic = D.diagnostic()
        cls.controles = {c["controle"]: c for c in cls.diagnostic["controles"]}

    # ------------------------------------------------------------------ invariants catalogue/diagnostic

    def test_formats_coherents(self) -> None:
        ids = F.formats_ids()
        resume = self.catalogue["resume"]
        self.assertEqual(6, len(ids))
        self.assertEqual(len(ids), resume["n_formats"])
        self.assertEqual(ids, [f["id"] for f in self.catalogue["formats"]])
        noms = [c["controle"] for c in self.diagnostic["controles"]]
        routes = [n for n in noms if n.startswith("route_format:")]
        self.assertEqual(len(ids), len(routes))
        self.assertEqual({f"route_format:{fid}" for fid in ids}, set(routes))
        for fid in ids:
            controle = self.controles[f"route_format:{fid}"]
            self.assertTrue(controle["ok"], f"route_format:{fid} en échec : {controle['detail']}")
            self.assertEqual(f"format.{fid}", controle["detail"])

    def test_modules_coherents_et_manifestes_valides(self) -> None:
        ids = M.ids()
        resume = self.catalogue["resume"]
        self.assertEqual(9, len(ids))
        self.assertEqual(len(ids), resume["n_modules"])
        self.assertEqual(ids, [m["id"] for m in self.catalogue["modules"]])
        self.assertTrue(self.controles["modules_presents"]["ok"])
        for module in self.catalogue["modules"]:
            mid = module["id"]
            with self.subTest(module=mid):
                manifeste = M.manifeste(mid)
                self.assertTrue(manifeste["ok"], f"manifeste invalide : {mid}")
                self.assertEqual(mid, manifeste["module"])
                self.assertIn(module["regime"], M.REGIMES)
                self.assertEqual({"entree", "sortie"}, set(module["ports"]))
                # Le module route bien chaque format et chaque action de son domaine D.
                for fid in module["domaine"]["formats"]:
                    r = M.route({"format": fid})
                    self.assertTrue(r["ok"], f"format {fid} non routé : {r.get('refus')}")
                    self.assertEqual(mid, r["module"])
                for act in module["domaine"]["actions"]:
                    r = M.route({"action": act})
                    self.assertTrue(r["ok"], f"action {act} non routée : {r.get('refus')}")
                    self.assertEqual(mid, r["module"])
                self.assertGreater(
                    len(module["domaine"]["formats"]) + len(module["domaine"]["actions"]), 0)
        # Tout format et toute capacité du système sont couverts par un module routé.
        noms = [c["controle"] for c in self.diagnostic["controles"]]
        self.assertEqual(len(F.formats_ids()),
                         len([n for n in noms if n.startswith("route_format:")]))

    def test_capacites_coherentes(self) -> None:
        ids = A.capacites_ids()
        resume = self.catalogue["resume"]
        self.assertEqual(3, len(ids))
        self.assertEqual(len(ids), resume["n_capacites"])
        self.assertEqual(ids, [c["id"] for c in self.catalogue["capacites"]])
        noms = [c["controle"] for c in self.diagnostic["controles"]]
        routes = {n for n in noms if n.startswith("route_action:")}
        self.assertEqual({f"route_action:{cid}" for cid in ids}, routes)
        for cid in ids:
            controle = self.controles[f"route_action:{cid}"]
            self.assertTrue(controle["ok"], f"route_action:{cid} en échec : {controle['detail']}")

    def test_commandes_coherentes_et_callables(self) -> None:
        resume = self.catalogue["resume"]
        self.assertEqual(34, len(C.COMMANDES))
        self.assertEqual(len(C.COMMANDES), resume["n_commandes"])
        self.assertEqual(sorted(C.COMMANDES), self.catalogue["commandes"])
        self.assertTrue(all(callable(f) for f in C.COMMANDES.values()))
        self.assertTrue(self.controles["commandes_routeur"]["ok"])

    def test_schemas_coherents_et_presence(self) -> None:
        schemas = V.charger_schemas()
        resume = self.catalogue["resume"]
        self.assertEqual(33, len(schemas))
        self.assertEqual(len(schemas), resume["n_schemas"])
        self.assertEqual(sorted(schemas), self.catalogue["schemas"])
        for cle in ("drave.annotation@1", "drave.annotation@2", "drave.diagnostic"):
            self.assertIn(cle, self.catalogue["schemas"])
        self.assertTrue(self.controles["schemas_charges"]["ok"])
        self.assertTrue(self.controles["schemas_bien_formes"]["ok"])

    def test_versions_et_diagnostic_coherents(self) -> None:
        dico = S.charger_dictionnaire()
        version = S.version_dictionnaire(dico)
        self.assertEqual(version, self.catalogue["versions"]["dictionnaire"])
        self.assertEqual(version, S.Socle().version)
        self.assertEqual(dico["nom"], self.catalogue["versions"]["nom_dictionnaire"])
        self.assertEqual(64, len(version))

        self.assertTrue(self.diagnostic["ok"])
        self.assertEqual(self.diagnostic["n_ok"], self.diagnostic["n_total"])
        self.assertGreaterEqual(self.diagnostic["n_total"], 16)
        self.assertEqual(16, self.diagnostic["n_total"])
        self.assertTrue(self.controles["dictionnaire_valide"]["ok"])
        self.assertIn(version[:16], self.controles["dictionnaire_valide"]["detail"])
        # `CAT.verifier` rend une liste d'erreurs (vide = catalogue cohérent).
        self.assertEqual([], CAT.verifier(self.catalogue))

    # ------------------------------------------------------------------ CLI --porte / --json

    def _cli(self, module: str, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-m", module, *args],
            cwd=str(RACINE), capture_output=True, text=True, timeout=10,
        )

    def test_cli_diagnostic_porte_et_json(self) -> None:
        r = self._cli("tools.interactions.diagnostic", "--porte")
        self.assertEqual(0, r.returncode, r.stderr or r.stdout)
        self.assertIn("porte diagnostic verte", r.stdout)
        self.assertIn(f"{self.diagnostic['n_ok']}/{self.diagnostic['n_total']}", r.stdout)

        rj = self._cli("tools.interactions.diagnostic", "--json")
        self.assertEqual(0, rj.returncode, rj.stderr or rj.stdout)
        dep = json.loads(rj.stdout)
        self.assertEqual(self.diagnostic, dep)
        self.assertEqual("drave.diagnostic", dep["schema"])
        self.assertTrue(dep["ok"])
        self.assertEqual(dep["n_ok"], dep["n_total"])
        self.assertEqual(6, len([c for c in dep["controles"]
                                 if c["controle"].startswith("route_format:")]))
        self.assertEqual(3, len([c for c in dep["controles"]
                                 if c["controle"].startswith("route_action:")]))

    def test_cli_catalogue_porte_et_json(self) -> None:
        r = self._cli("tools.interfaces.catalogue", "--porte")
        self.assertEqual(0, r.returncode, r.stderr or r.stdout)
        self.assertIn("porte catalogue verte", r.stdout)
        for attendu in ("6 formats", "9 modules", "3 capacités", "34 commandes",
                        "33 schémas", self.catalogue["versions"]["dictionnaire"][:16]):
            self.assertIn(attendu, r.stdout)

        rj = self._cli("tools.interfaces.catalogue", "--json")
        self.assertEqual(0, rj.returncode, rj.stderr or rj.stdout)
        cat = json.loads(rj.stdout)
        self.assertEqual(self.catalogue, cat)
        self.assertEqual(self.catalogue["resume"], cat["resume"])
        self.assertEqual(self.catalogue["versions"], cat["versions"])
        self.assertEqual(6, cat["resume"]["n_formats"])
        self.assertEqual(9, cat["resume"]["n_modules"])
        self.assertEqual(3, cat["resume"]["n_capacites"])
        self.assertEqual(34, cat["resume"]["n_commandes"])
        self.assertEqual(33, cat["resume"]["n_schemas"])

    # ------------------------------------------------------------------ API HTTP

    def test_api_diagnostic_meme_n_ok_n_total(self) -> None:
        srv = SERVEUR.creer_serveur("127.0.0.1", 0)
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        time.sleep(0.05)
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", "/api/v1/diagnostic")
            rep_http = conn.getresponse()
            brut = rep_http.read().decode("utf-8")
            conn.close()
            self.assertEqual(200, rep_http.status, brut)
            rep = json.loads(brut)
            self.assertEqual("drave.reponse", rep["schema"])
            self.assertEqual("diagnostic", rep["commande"])
            self.assertEqual("ok", rep["statut"])
            res = rep["resultat"]
            self.assertEqual("drave.diagnostic", res["schema"])
            self.assertEqual(self.diagnostic["n_ok"], res["n_ok"])
            self.assertEqual(self.diagnostic["n_total"], res["n_total"])
            self.assertEqual(self.diagnostic["ok"], res["ok"])
            self.assertTrue(res["ok"])
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)

    # ------------------------------------------------------------------ contrôles négatifs

    def test_catalogue_modifie_detecte_format_retire(self) -> None:
        cat = copy.deepcopy(self.catalogue)
        cat["formats"] = cat["formats"][:-1]
        erreurs = CAT.verifier(cat)
        self.assertTrue(erreurs, "un format retiré doit être détecté")
        self.assertTrue(any("formats absents du catalogue" in e for e in erreurs), erreurs)

    def test_catalogue_modifie_detecte_commande_non_callable(self) -> None:
        cat = copy.deepcopy(self.catalogue)
        cat["commandes"][-1] = "zz.commande.inexistante"
        erreurs = CAT.verifier(cat)
        self.assertTrue(erreurs, "une commande non callable doit être détectée")
        self.assertTrue(any("commande absente ou non callable" in e for e in erreurs), erreurs)
        with mock.patch.dict(C.COMMANDES, {"sante": None}):
            erreurs2 = CAT.verifier(self.catalogue)
        self.assertTrue(any("commande absente ou non callable" in e for e in erreurs2), erreurs2)

    def test_catalogue_modifie_detecte_version_dictionnaire_fausse(self) -> None:
        for fausse, motif in (("0" * 64, "version différente"),
                              ("pas-un-sha", "64 hexadécimaux")):
            with self.subTest(version=fausse[:12]):
                cat = copy.deepcopy(self.catalogue)
                cat["versions"]["dictionnaire"] = fausse
                erreurs = CAT.verifier(cat)
                self.assertTrue(erreurs, "une version fausse doit être détectée")
                self.assertTrue(any("versions.dictionnaire" in e and motif in e
                                    for e in erreurs), erreurs)

    def test_catalogue_modifie_detecte_doublon(self) -> None:
        cas = []
        cat = copy.deepcopy(self.catalogue)
        cat["formats"].append(copy.deepcopy(cat["formats"][0]))
        cas.append(("formats dupliqués", cat))
        cat = copy.deepcopy(self.catalogue)
        cat["modules"].append(copy.deepcopy(cat["modules"][0]))
        cas.append(("modules dupliqués", cat))
        cat = copy.deepcopy(self.catalogue)
        cat["commandes"].append(cat["commandes"][0])
        cat["commandes"].sort()
        cas.append(("commandes dupliquées", cat))
        for motif, modifie in cas:
            with self.subTest(motif=motif):
                erreurs = CAT.verifier(modifie)
                self.assertTrue(erreurs, f"{motif} doit être détecté")
                self.assertTrue(any(motif in e for e in erreurs), erreurs)

    def test_diagnostic_controle_faux_rend_ok_false(self) -> None:
        controles: list[dict] = []
        D._controle(controles, "vrai", True, "ok")
        D._controle(controles, "faux", False, "échec volontaire")
        D._controle(controles, "coercition", 1, "valeur vraie")
        self.assertFalse(all(c["ok"] for c in controles))
        self.assertEqual(2, sum(1 for c in controles if c["ok"]))
        self.assertEqual(3, len(controles))
        self.assertIs(True, controles[2]["ok"])

        # Diagnostic de bout en bout avec un registre de formats vide : ok devient faux.
        with mock.patch.object(D.F, "formats_ids", return_value=[]):
            neg = D.diagnostic()
        self.assertFalse(neg["ok"])
        self.assertLess(neg["n_ok"], neg["n_total"])
        par_nom = {c["controle"]: c for c in neg["controles"]}
        self.assertFalse(par_nom["formats_registre"]["ok"])
        self.assertFalse(any(c["controle"].startswith("route_format:")
                             for c in neg["controles"]))

    def test_diagnostic_porte_ne_fait_pas_de_faux_vert(self) -> None:
        faux = {"schema": "drave.diagnostic", "version": 1, "ok": False,
                "controles": [{"controle": "faux", "ok": False, "detail": "panne"}],
                "n_ok": 0, "n_total": 1}
        sortie = io.StringIO()
        with mock.patch.object(D, "diagnostic", return_value=faux):
            with contextlib.redirect_stdout(sortie):
                code = D.porte()
        self.assertEqual(1, code)
        self.assertIn("❌ faux", sortie.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
