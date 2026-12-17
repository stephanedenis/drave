#!/usr/bin/env python3
"""tls_extra.py — I12 : contexte TLS serveur avec mTLS (CA clients) et CRL optionnels.

Le module ne change pas le routeur : il construit le `ssl.SSLContext` utilisé par
`serveur.creer_serveur`. TLS ≥ 1.2, certificat serveur, vérification mutuelle optionnelle
(`ca_clients`), révocation par CRL (`crl` + drapeau `VERIFY_CRL_CHECK_LEAF`).
"""
from __future__ import annotations

import pathlib
import ssl


def creer_contexte_tls(cert: str | pathlib.Path | None,
                       cle: str | pathlib.Path | None,
                       ca_clients: str | pathlib.Path | None = None,
                       crl: str | pathlib.Path | None = None,
                       minimum_version: ssl.TLSVersion = ssl.TLSVersion.TLSv1_2) -> ssl.SSLContext:
    """Construit le contexte TLS serveur ; refuse les combinaisons incohérentes."""
    if (cert is None) != (cle is None):
        raise ValueError("cert et cle doivent être fournis ensemble")
    if cert is None or cle is None:
        raise ValueError("certificat et clé serveur requis")
    if ca_clients is None and crl is not None:
        raise ValueError("crl exige ca_clients (vérification mutuelle des clients)")
    if not isinstance(minimum_version, ssl.TLSVersion):
        raise ValueError("minimum_version : ssl.TLSVersion attendu")
    for nom, chemin in (("cert", cert), ("cle", cle), ("ca_clients", ca_clients), ("crl", crl)):
        if chemin is not None and not pathlib.Path(str(chemin)).is_file():
            raise ValueError(f"{nom} introuvable : {chemin}")
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version = minimum_version
    try:
        ctx.load_cert_chain(certfile=str(cert), keyfile=str(cle))
    except (OSError, ssl.SSLError) as exc:
        raise ValueError(f"certificat/clé TLS invalides : {exc}") from exc
    if ca_clients is not None:
        try:
            ctx.load_verify_locations(cafile=str(ca_clients))
        except (OSError, ssl.SSLError) as exc:
            raise ValueError(f"CA clients invalide : {exc}") from exc
        ctx.verify_mode = ssl.CERT_REQUIRED
        if crl is not None:
            try:
                ctx.load_verify_locations(cafile=str(crl))
            except (OSError, ssl.SSLError) as exc:
                raise ValueError(f"CRL invalide : {exc}") from exc
            ctx.verify_flags |= ssl.VERIFY_CRL_CHECK_LEAF
    return ctx
