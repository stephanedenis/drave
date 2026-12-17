#!/usr/bin/env python3
"""test_tls_extra.py — A306 : contexte TLS serveur mTLS/CRL (openssl, tempfile)."""
from __future__ import annotations

import socket
import ssl
import subprocess
import tempfile
import threading
import unittest
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces.tls_extra import creer_contexte_tls  # noqa: E402


def _openssl(*args: str, cwd: pathlib.Path) -> None:
    r = subprocess.run(["openssl", *args], cwd=str(cwd), capture_output=True, text=True,
                       timeout=20)
    if r.returncode != 0:
        raise RuntimeError(f"openssl {args[0]} : {r.stderr[-300:]}")


def _fabriquer(base: pathlib.Path) -> dict[str, pathlib.Path]:
    files = {k: base / k for k in (
        "ca.key", "ca.crt", "srv.key", "srv.crt", "cli.key", "cli.crt", "cli2.key", "cli2.crt",
        "crl.pem")}
    _openssl("req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", "ca.key",
             "-out", "ca.crt", "-days", "2", "-subj", "/CN=CA-Test", cwd=base)
    _openssl("req", "-newkey", "rsa:2048", "-nodes", "-keyout", "srv.key", "-out", "srv.csr",
             "-subj", "/CN=127.0.0.1", cwd=base)
    (base / "srv.ext").write_text("subjectAltName=IP:127.0.0.1\nextendedKeyUsage=serverAuth\n")
    _openssl("x509", "-req", "-in", "srv.csr", "-CA", "ca.crt", "-CAkey", "ca.key",
             "-CAcreateserial", "-out", "srv.crt", "-days", "2", "-extfile", "srv.ext", cwd=base)
    for nom in ("cli", "cli2"):
        _openssl("req", "-newkey", "rsa:2048", "-nodes", "-keyout", f"{nom}.key",
                 "-out", f"{nom}.csr", "-subj", f"/CN={nom}", cwd=base)
        (base / f"{nom}.ext").write_text("extendedKeyUsage=clientAuth\n")
        _openssl("x509", "-req", "-in", f"{nom}.csr", "-CA", "ca.crt", "-CAkey", "ca.key",
                 "-CAcreateserial", "-out", f"{nom}.crt", "-days", "2",
                 "-extfile", f"{nom}.ext", cwd=base)
    (base / "newcerts").mkdir(exist_ok=True)
    (base / "index.txt").write_text("")
    (base / "serial").write_text("1000\n")
    (base / "crlnumber").write_text("1000\n")
    (base / "ca.cnf").write_text(f"""[ ca ]
default_ca = CA_default
[ CA_default ]
dir = {base}
database = {base}/index.txt
new_certs_dir = {base}/newcerts
certificate = {base}/ca.crt
private_key = {base}/ca.key
serial = {base}/serial
crlnumber = {base}/crlnumber
default_md = sha256
default_days = 2
default_crl_days = 2
policy = policy_any
[ policy_any ]
commonName = supplied
""")
    _openssl("ca", "-config", "ca.cnf", "-revoke", "cli.crt", "-batch", cwd=base)
    _openssl("ca", "-config", "ca.cnf", "-gencrl", "-out", "crl.pem", "-batch", cwd=base)
    return files


def _handshake(ctx: ssl.SSLContext, port: int, cert: tuple[str, str] | None) -> bool:
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    port_srv = srv.getsockname()[1]
    res = {"ok": False}

    def serve():
        try:
            conn, _ = srv.accept()
            with ctx.wrap_socket(conn, server_side=True) as s:
                s.recv(4)
                s.sendall(b"ok")
                res["ok"] = True
        except Exception:  # noqa: BLE001
            res["ok"] = False
        finally:
            srv.close()

    t = threading.Thread(target=serve)
    t.start()
    cctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    cctx.check_hostname = False
    cctx.verify_mode = ssl.CERT_NONE
    if cert:
        cctx.load_cert_chain(certfile=cert[0], keyfile=cert[1])
    try:
        with socket.create_connection(("127.0.0.1", port_srv), timeout=3) as raw:
            with cctx.wrap_socket(raw, server_hostname="127.0.0.1") as s:
                s.sendall(b"x")
                return s.recv(4) == b"ok"
    except (ssl.SSLError, OSError):
        return False
    finally:
        t.join(timeout=3)


class TestTlsExtra(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory(prefix="drave_tls_extra_")
        cls.base = pathlib.Path(cls._tmp.name)
        cls.f = _fabriquer(cls.base)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_tls_simple_sans_mtls(self):
        ctx = creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"])
        self.assertTrue(_handshake(ctx, 0, None))
        self.assertEqual(ctx.minimum_version, ssl.TLSVersion.TLSv1_2)

    def test_mtls_accepte_client_valide_refuse_sans_certificat(self):
        ctx = creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"],
                                 ca_clients=self.f["ca.crt"])
        self.assertTrue(_handshake(ctx, 0, (str(self.f["cli2.crt"]), str(self.f["cli2.key"]))))
        self.assertFalse(_handshake(ctx, 0, None))

    def test_crl_refuse_client_revoque_et_accepte_autre(self):
        ctx = creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"],
                                 ca_clients=self.f["ca.crt"], crl=self.f["crl.pem"])
        self.assertFalse(_handshake(ctx, 0, (str(self.f["cli.crt"]), str(self.f["cli.key"]))))
        self.assertTrue(_handshake(ctx, 0, (str(self.f["cli2.crt"]), str(self.f["cli2.key"]))))

    def test_combinaisons_invalides(self):
        with self.assertRaises(ValueError):
            creer_contexte_tls(self.f["srv.crt"], None)
        with self.assertRaises(ValueError):
            creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"], crl=self.f["crl.pem"])
        with self.assertRaises(ValueError):
            creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"],
                               ca_clients=self.base / "absent.crt")
        with self.assertRaises(ValueError):
            creer_contexte_tls(self.f["srv.crt"], self.f["srv.key"],
                               ca_clients=self.f["ca.crt"], crl=self.base / "absent.crl")

    def test_serveur_mtls_crl_et_console(self):
        import http.client
        from tools.interfaces import console as CONS
        from tools.interfaces import serveur as S
        parseur = CONS.construire_parseur()
        a = parseur.parse_args(["serve", "--ca-clients", "ca.pem", "--crl", "crl.pem"])
        self.assertEqual(a.ca_clients, "ca.pem")
        self.assertEqual(a.crl, "crl.pem")
        with self.assertRaises(ValueError):
            S.creer_serveur("127.0.0.1", 0, ca_clients=self.f["ca.crt"])
        srv = S.creer_serveur("127.0.0.1", 0, cert=str(self.f["srv.crt"]),
                              cle=str(self.f["srv.key"]), ca_clients=str(self.f["ca.crt"]),
                              crl=str(self.f["crl.pem"]))
        port = srv.server_address[1]
        fil = threading.Thread(target=srv.serve_forever, daemon=True)
        fil.start()
        try:
            def get(cert):
                cctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
                cctx.check_hostname = False
                cctx.verify_mode = ssl.CERT_NONE
                if cert:
                    cctx.load_cert_chain(certfile=cert[0], keyfile=cert[1])
                try:
                    c = http.client.HTTPSConnection("127.0.0.1", port, context=cctx,
                                                    timeout=3)
                    c.request("GET", "/api/v1/sante")
                    r = c.getresponse()
                    r.read()
                    c.close()
                    return r.status
                except (ssl.SSLError, OSError):
                    return None
            self.assertEqual(get((str(self.f["cli2.crt"]), str(self.f["cli2.key"]))), 200)
            self.assertIsNone(get(None))
            self.assertIsNone(get((str(self.f["cli.crt"]), str(self.f["cli.key"]))))
        finally:
            srv.shutdown()
            srv.server_close()
            fil.join(timeout=5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
