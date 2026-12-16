#!/usr/bin/env python3
"""A227r : fuzzing HTTP déterministe (~80 requêtes), serveur éphémère sans jeton.
Vérifie <5 s, sans 500/Traceback, code accepté/non 5xx, santé, arrêt <2 s, zéro thread résiduel.
Usage : python3 -m unittest tools.tests.interactions.test_fuzz_http_methodes -v
"""
from __future__ import annotations
import http.client, pathlib, sys, tempfile, threading, time, unittest  # noqa: E401
from collections import Counter

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402

METHODES = ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS")
ROUTES = ("/", "/api/v1/sante", "/api/v1/commande", "/api/v1/sessions/inconnu/audit", "/inconnu")
CODES_OK = frozenset({200, 400, 401, 403, 404, 405, 413, 422, 429, 501})
INTERDITS = ("Traceback", "Internal Server Error")


def _requete(port, methode, chemin, entetes=None, corps=None):
    t0 = time.monotonic()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=4.0)
    try:
        conn.putrequest(methode, chemin, skip_host=True, skip_accept_encoding=True)
        h = {"Host": f"127.0.0.1:{port}"}
        if corps is not None:
            h.update({"Content-Type": "application/json", "Content-Length": str(len(corps))})
        for k, v in (entetes or {}).items():
            h.pop(k, None) if v is None else h.__setitem__(k, v)
        for k, v in h.items():
            conn.putheader(k, v)
        conn.endheaders(corps)
        r = conn.getresponse()
        data = r.read()
        return r.status, str(r.reason) + " " + data.decode("utf-8", "replace"), time.monotonic() - t0
    except Exception as exc:  # noqa: BLE001
        return None, repr(exc), time.monotonic() - t0
    finally:
        conn.close()


class TestFuzzHttpMethodes(unittest.TestCase):
    """A227r : robustesse méthodes/chemins/en-têtes/corps."""

    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="drave_a227r_")
        cls.socle = pathlib.Path(cls.temp.name) / "socle.jsonl"
        cls.sessions = pathlib.Path(cls.temp.name) / "sessions.json"
        C.configurer(socle_path=str(cls.socle), sessions_path=str(cls.sessions), reinitialiser_store=True)
        cls.srv = S.creer_serveur("127.0.0.1", 0, socle_path=str(cls.socle), sessions_path=str(cls.sessions))
        cls.port = cls.srv.server_address[1]
        cls.avant = set(threading.enumerate())
        cls.fil = threading.Thread(target=cls.srv.serve_forever, daemon=True, name="serveur-a227r")
        cls.fil.start()
        time.sleep(0.05)

    @classmethod
    def tearDownClass(cls):
        t0 = time.monotonic()
        cls.srv.shutdown()
        cls.srv.server_close()
        duree = time.monotonic() - t0
        cls.fil.join(timeout=2.0)
        residuels = [t.name for t in threading.enumerate() if t not in cls.avant and t.is_alive()]
        try:
            C.configurer(socle_path="", sessions_path="", reinitialiser_store=True)
        finally:
            cls.temp.cleanup()
        assert not cls.fil.is_alive(), "thread serveur actif après arrêt"
        assert duree < 2.0, f"arrêt serveur trop lent : {duree:.2f} s"
        assert not residuels, f"threads résiduels : {résiduels}"

    def test_fuzz_methodes_chemins(self):
        p = self.port
        reqs = [(m, r, None, None) for m in METHODES for r in ROUTES]  # 35
        speciaux = ("/api/v1/../etc/passwd", "/api/v1/%2e%2e/etc/passwd",
                    "/api/v1/sante?x=1&y=2", "/api/v1/sante?" + "a" * 2000,
                    "/" + "a" * 2000, "/api/v1/sante//../inconnu")
        reqs += [(m, ch, None, None) for ch in speciaux for m in ("GET", "POST", "PUT")]  # 18
        corps_json = (b"null", b"[]", b"{", b"{}", b'{"invalide":1}')
        reqs += [(m, "/api/v1/commande", None, b) for b in corps_json for m in ("POST", "PUT", "PATCH")]  # 15
        entetes = (
            ({"Host": None}, b"{}"), ({"Host": "evil.example"}, b"{}"), ({"Host": ""}, b"{}"),
            ({"Host": "127.0.0.1:port"}, b"{}"), ({"Origin": "https://evil.example"}, b"{}"),
            ({"Origin": "null"}, b"{}"), ({"Origin": "http://127.0.0.1:1"}, b"{}"),
            ({"Content-Type": "text/plain"}, b"{}"), ({"Content-Type": "application/xml"}, b"{}"),
            ({"Content-Type": None}, b"{}"), ({"Content-Type": "foo/bar; charset="}, b"{"),
            ({"Content-Length": "-1"}, b""),
        )
        reqs += [("POST", "/api/v1/commande", e, b) for e, b in entetes]  # 12 -> 80
        self.assertEqual(len(reqs), 80)
        codes = Counter()
        for methode, chemin, entetes_r, corps in reqs:
            status, texte, duree = _requete(p, methode, chemin, entetes_r, corps)
            ctx = f"{methode} {chemin!r} entetes={entetes_r}"
            self.assertIsNotNone(status, f"pas de réponse : {ctx} ({texte})")
            self.assertLess(duree, 5.0, f"réponse lente ({duree:.2f}s) : {ctx}")
            for mot in INTERDITS:
                self.assertNotIn(mot, texte, f"{mot} détecté : {ctx}")
            self.assertTrue(status in CODES_OK or status < 500, f"statut interdit {status} : {ctx}")
            codes[status] += 1
        status, texte, _ = _requete(p, "GET", "/api/v1/sante")
        self.assertEqual(status, 200, f"santé après série : {status} {texte}")
        # Contrôles négatifs : méthode inconnue -> 501/405, JSON invalide -> 400, jamais 500.
        st1, tx1, _ = _requete(p, "FROBNICATE", "/api/v1/sante")
        self.assertTrue(st1 is not None and (st1 < 500 or st1 == 501), f"méthode inconnue -> {st1} {tx1}")
        st2, tx2, _ = _requete(p, "POST", "/api/v1/commande", None, b"{")
        self.assertTrue(st2 is not None and st2 < 500, f"JSON invalide -> {st2} {tx2}")
        st3, tx3, _ = _requete(p, "GET", "/api/v1/sante")
        self.assertEqual(st3, 200, f"santé après contrôles : {st3} {tx3}")
        codes.update({st1: 1, st2: 1})
        print(f"\n[A227r] requetes={sum(codes.values())} distribution={dict(sorted(codes.items()))}")


if __name__ == "__main__":
    unittest.main()
