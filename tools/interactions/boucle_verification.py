#!/usr/bin/env python3
"""boucle_verification.py — Chantier 6 : proposer → qualifier → exécuter → auditer → rejouer.

Formalise la barrière de sûreté : une proposition (symbolique ou « modèle natif » factice)
n'est **jamais** exécutée sans qualification acceptée, scellée par un jeton/empreinte de
qualification. Toute modification après qualification, toute proposition non qualifiée ou
refusée est rejetée par un refus nommé (`NON_QUALIFIEE`, `JETON_INVALIDE`,
`PROPOSITION_MODIFIEE`, `ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`,
`PERMISSION_REFUSEE`, `PROPOSITION_INVALIDE`, `CONFIANCE_INSUFFISANTE`). L'exécution passe
par `Executeur` (I04) ; l'audit est une liste d'événements rejouables et empreintée.

Usage :
  python3 -m tools.interactions.boucle_verification --porte
  python3 -m tools.interactions.boucle_verification --mesure reports/interlingua-verification.json
  python3 -m tools.interactions.boucle_verification --demo
"""
from __future__ import annotations

import argparse
import base64
import copy
import fcntl
import hashlib
import hmac
import json
import math
import os
import pathlib
import stat
import sys
import tempfile
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from cryptography.exceptions import InvalidSignature  # noqa: E402
from cryptography.hazmat.primitives import serialization  # noqa: E402
from cryptography.hazmat.primitives.asymmetric.ed25519 import (  # noqa: E402
    Ed25519PrivateKey, Ed25519PublicKey,
)

from tools.cas_usage import morpion as MO  # noqa: E402
from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402
from tools.interactions.commun import (  # noqa: E402
    Refus, enveloppe, enveloppe_refus, valide_corps,
)

SURFACES = {"console": "commande-console", "api_http": "requete-http", "ui": "evenement-ui"}
FORMAT_VERS_SURFACE = {v: k for k, v in SURFACES.items()}


def client_faux(texte: str, de: str, vers: str) -> dict:
    """Client de traduction déterministe, sans réseau (même forme que la mesure I04)."""
    return {"texte": f"[{de}>{vers}] {texte}", "modele": {"nom": "faux", "version": "1"}}


CLIENTS = {"client_faux": client_faux}


def _canon_ann(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha(obj: Any) -> str:
    return hashlib.sha256(_canon_ann(obj).encode("utf-8")).hexdigest()


GENESIS = "genesis"
ENV_AUDIT_KEY = "DRAVE_AUDIT_HMAC_KEY"
SCHEMA_ANCRE = "drave.boucle.audit.ancre"
_CLES_SECRETES = frozenset({
    "jeton", "token", "secret", "secrets", "password", "mot_de_passe",
    "api_key", "cle_api", "authorization", "auth", "cookie", "session_token",
    "audit_key", "hmac_key", "cle_audit", "cle_hmac",
    "cle_privee", "private_key", "signature_cle_privee",
    "signature_private_key",
})


def _cle_secrete(cle: Any) -> bool:
    k = str(cle).lower()
    return (k in _CLES_SECRETES
            or k.endswith(("_secret", "_token", "_jeton", "_password")))


def _sans_secrets(obj: Any) -> Any:
    """Retire récursivement les champs secrets/jetons avant persistance."""
    if isinstance(obj, dict):
        return {k: _sans_secrets(v) for k, v in obj.items()
                if not _cle_secrete(k)}
    if isinstance(obj, list):
        return [_sans_secrets(v) for v in obj]
    return obj


def _contient_secret(obj: Any) -> bool:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if _cle_secrete(k) or _contient_secret(v):
                return True
        return False
    if isinstance(obj, list):
        return any(_contient_secret(v) for v in obj)
    return False


def _payload_chaine(record: dict) -> dict:
    return {k: v for k, v in record.items()
            if k not in ("prev_hash", "hash", "hmac", "signature", "key_id")}


def _hash_chaine(prev_hash: str, payload: dict) -> str:
    return hashlib.sha256(
        (prev_hash + _canon_ann(payload)).encode("utf-8")).hexdigest()


def _hmac_chaine(cle: bytes, prev_hash: str, record_sans_hmac: dict) -> str:
    """HMAC-SHA256(cle, prev_hash + "|" + canon(record sans hmac))."""
    msg = (prev_hash + "|" + _canon_ann(record_sans_hmac)).encode("utf-8")
    return hmac.new(cle, msg, hashlib.sha256).hexdigest()


def _empreinte_publique(pub: Ed25519PublicKey) -> str:
    raw = pub.public_bytes(serialization.Encoding.Raw,
                           serialization.PublicFormat.Raw)
    return hashlib.sha256(raw).hexdigest()[:16]


def _message_signature(prev_hash: str, hash_: str) -> bytes:
    return (str(prev_hash) + "|" + str(hash_)).encode("utf-8")


def _signer_ed25519(cle_privee: Ed25519PrivateKey, prev_hash: str,
                    hash_: str) -> str:
    sig = cle_privee.sign(_message_signature(prev_hash, hash_))
    return base64.b64encode(sig).decode("ascii")


def _verifier_signature_ed25519(pub: Ed25519PublicKey, prev_hash: str,
                                hash_: str, signature: Any) -> bool:
    if not isinstance(signature, str) or not signature:
        return False
    try:
        sig = base64.b64decode(signature.encode("ascii"), validate=True)
    except Exception:  # noqa: BLE001
        return False
    if len(sig) != 64:
        return False
    try:
        pub.verify(sig, _message_signature(prev_hash, hash_))
        return True
    except (InvalidSignature, ValueError, TypeError):
        return False


def _charger_cle_privee(source: Any) -> Ed25519PrivateKey:
    """Charge une clé privée Ed25519 (objet cryptography ou fichier/texte PEM)."""
    if isinstance(source, Ed25519PrivateKey):
        return source
    if isinstance(source, Ed25519PublicKey):
        raise Refus("AUDIT_CLE_INVALIDE",
                    "clé privée attendue, clé publique fournie")
    if not isinstance(source, (str, bytes, bytearray, pathlib.Path)):
        raise Refus("AUDIT_CLE_INVALIDE",
                    "clé privée Ed25519 : objet, PEM ou chemin PEM attendu")
    if isinstance(source, pathlib.Path):
        raw = source
    elif isinstance(source, (bytes, bytearray)):
        raw = bytes(source)
    else:
        raw = source
    if isinstance(raw, (bytes, bytearray)) and bytes(raw).lstrip().startswith(
            b"-----BEGIN"):
        data = bytes(raw)
    elif isinstance(raw, str) and raw.lstrip().startswith("-----BEGIN"):
        data = raw.encode("utf-8")
    else:
        p = pathlib.Path(raw)
        try:
            data = p.read_bytes()
        except OSError as exc:
            raise Refus("AUDIT_CLE_INVALIDE",
                        f"fichier de clé privée illisible : {p}") from exc
    try:
        cle = serialization.load_pem_private_key(data, password=None)
    except Exception as exc:  # noqa: BLE001
        raise Refus("AUDIT_CLE_INVALIDE",
                    f"clé privée PEM Ed25519 invalide : {exc}") from exc
    if not isinstance(cle, Ed25519PrivateKey):
        raise Refus("AUDIT_CLE_INVALIDE",
                    "clé privée Ed25519 attendue")
    return cle


def _charger_cle_publique(source: Any) -> Ed25519PublicKey:
    """Charge une clé publique Ed25519 (objet cryptography ou PEM/chemin PEM)."""
    if isinstance(source, Ed25519PublicKey):
        return source
    if not isinstance(source, (str, bytes, bytearray, pathlib.Path)):
        raise Refus("AUDIT_CLE_INVALIDE",
                    "clé publique Ed25519 : objet, PEM ou chemin PEM attendu")
    if isinstance(source, pathlib.Path):
        raw = source
    elif isinstance(source, (bytes, bytearray)):
        raw = bytes(source)
    else:
        raw = source
    if isinstance(raw, (bytes, bytearray)) and bytes(raw).lstrip().startswith(
            b"-----BEGIN"):
        data = bytes(raw)
    elif isinstance(raw, str) and raw.lstrip().startswith("-----BEGIN"):
        data = raw.encode("utf-8")
    else:
        p = pathlib.Path(raw)
        try:
            data = p.read_bytes()
        except OSError as exc:
            raise Refus("AUDIT_CLE_INVALIDE",
                        f"fichier de clé publique illisible : {p}") from exc
    try:
        cle = serialization.load_pem_public_key(data)
    except Exception as exc:  # noqa: BLE001
        raise Refus("AUDIT_CLE_INVALIDE",
                    f"clé publique PEM Ed25519 invalide : {exc}") from exc
    if not isinstance(cle, Ed25519PublicKey):
        raise Refus("AUDIT_CLE_INVALIDE", "clé publique Ed25519 attendue")
    return cle


def _resoudre_cles_publiques(singuliere: Any = None,
                             multiples: Any = None) -> dict[str, Ed25519PublicKey]:
    """Résout une ou plusieurs clés publiques Ed25519 en mapping key_id -> clé."""
    cles: dict[str, Ed25519PublicKey] = {}

    def ajouter(kid: str | None, source: Any) -> None:
        pub = _charger_cle_publique(source)
        ident = kid if isinstance(kid, str) and kid else _empreinte_publique(pub)
        if ident in cles:
            if (cles[ident].public_bytes(serialization.Encoding.Raw,
                                         serialization.PublicFormat.Raw)
                    != pub.public_bytes(serialization.Encoding.Raw,
                                        serialization.PublicFormat.Raw)):
                raise Refus("AUDIT_CLE_INVALIDE",
                            f"clés publiques divergentes pour key_id {ident!r}")
            return
        cles[ident] = pub

    def depuis_objet(obj: Any, kid: str | None = None) -> None:
        if isinstance(obj, dict):
            if "cles" in obj and isinstance(obj["cles"], (dict, list)):
                depuis_objet(obj["cles"])
                return
            if any(k in obj for k in ("cle", "pem", "cle_publique",
                                      "public_key", "key")):
                ident = obj.get("key_id", obj.get("id", obj.get("kid", kid)))
                val = next(obj[k] for k in ("cle", "pem", "cle_publique",
                                            "public_key", "key")
                           if k in obj)
                ajouter(ident if isinstance(ident, str) else None, val)
                return
            for k, v in obj.items():
                depuis_objet(v, str(k))
            return
        if isinstance(obj, (list, tuple)):
            for v in obj:
                depuis_objet(v, kid)
            return
        ajouter(kid, obj)

    def depuis_texte(texte: str) -> None:
        t = texte.lstrip()
        if t.startswith("{") or t.startswith("["):
            try:
                obj = json.loads(texte)
            except Exception as exc:  # noqa: BLE001
                raise Refus("AUDIT_CLE_INVALIDE",
                            f"JSON de clés publiques invalide : {exc}") from exc
            depuis_objet(obj)
        else:
            depuis_objet(texte)

    if singuliere is not None:
        if isinstance(singuliere, (dict, list, tuple)):
            depuis_objet(singuliere)
        else:
            ajouter(None, singuliere)
    if multiples is not None:
        if isinstance(multiples, pathlib.Path):
            try:
                depuis_texte(multiples.read_text(encoding="utf-8"))
            except Refus:
                raise
            except Exception as exc:  # noqa: BLE001
                raise Refus("AUDIT_CLE_INVALIDE",
                            f"fichier de clés publiques illisible : {exc}") from exc
        elif isinstance(multiples, str) and not multiples.lstrip().startswith(
                ("-----BEGIN", "{", "[")):
            p = pathlib.Path(multiples)
            if p.exists() or multiples.lower().endswith((".json", ".pem")):
                try:
                    depuis_texte(p.read_text(encoding="utf-8"))
                except Refus:
                    raise
                except Exception as exc:  # noqa: BLE001
                    raise Refus("AUDIT_CLE_INVALIDE",
                                f"fichier de clés publiques illisible : {exc}") from exc
            else:
                depuis_texte(multiples)
        elif isinstance(multiples, str):
            depuis_texte(multiples)
        else:
            depuis_objet(multiples)
    return cles


def _resoudre_cle(audit_key: Any = None, hmac_key: Any = None,
                  audit_key_path: Any = None, cle: Any = None) -> bytes | None:
    """Résout la clé HMAC : paramètres explicites > fichier > env ; jamais journalisée."""
    candidats = [k for k in (cle, audit_key, hmac_key) if k is not None]
    if len(candidats) > 1 and any(c != candidats[0] for c in candidats[1:]):
        raise Refus("AUDIT_CLE_INVALIDE", "clés HMAC divergentes")
    key = candidats[0] if candidats else None
    if key is None and audit_key_path is not None:
        p = pathlib.Path(audit_key_path)
        try:
            raw = p.read_bytes()
        except OSError as exc:
            raise Refus("AUDIT_CLE_INVALIDE",
                        f"fichier de clé illisible : {p}") from exc
        try:
            key = raw.decode("utf-8").strip()
        except UnicodeDecodeError as exc:
            raise Refus("AUDIT_CLE_INVALIDE",
                        f"fichier de clé non UTF-8 : {p}") from exc
    if key is None:
        env = os.environ.get(ENV_AUDIT_KEY)
        if env:
            key = env
    if key is None:
        return None
    if isinstance(key, str):
        kb = key.encode("utf-8")
    elif isinstance(key, (bytes, bytearray)):
        kb = bytes(key)
    else:
        raise Refus("AUDIT_CLE_INVALIDE", "clé HMAC : str ou bytes attendu")
    if not kb:
        raise Refus("AUDIT_CLE_INVALIDE", "clé HMAC vide")
    return kb


def _lire_ancre(chemin: Any) -> tuple[dict | None, dict | None]:
    p = pathlib.Path(chemin)
    if not p.exists():
        return None, _refus_journal("ANCRE_INVALIDE", f"ancre absente : {p}",
                                    "ANCRE_ABSENTE")
    try:
        data = p.read_bytes()
    except OSError as exc:
        return None, _refus_journal("ANCRE_INVALIDE",
                                    f"ancre illisible : {exc}", "ANCRE_ILLISIBLE")
    try:
        obj = json.loads(
            data.decode("utf-8"),
            parse_constant=lambda c: (_ for _ in ()).throw(
                ValueError(f"constante non stricte : {c}")))
    except Exception as exc:  # noqa: BLE001
        return None, _refus_journal("ANCRE_INVALIDE",
                                    f"ancre JSON invalide : {exc}",
                                    "ANCRE_JSON_INVALIDE")
    if not isinstance(obj, dict):
        return None, _refus_journal("ANCRE_INVALIDE",
                                    "ancre : objet JSON attendu", "ANCRE_FORMAT")
    if (obj.get("schema") != SCHEMA_ANCRE or obj.get("version") != 1
            or not isinstance(obj.get("tete"), str) or not obj["tete"]
            or isinstance(obj.get("evenements"), bool)
            or not isinstance(obj.get("evenements"), int)
            or obj["evenements"] < 0
            or obj.get("mode") not in ("chaine", "hmac")):
        return None, _refus_journal("ANCRE_INVALIDE",
                                    "ancre : champs invalides",
                                    "ANCRE_CHAMPS_INVALIDES")
    return obj, None


def _ecrire_ancre_atomique(chemin: Any, tete: str, evenements: int,
                           mode: str) -> dict:
    p = pathlib.Path(chemin)
    p.parent.mkdir(parents=True, exist_ok=True)
    ancre = {"schema": SCHEMA_ANCRE, "version": 1, "tete": tete,
             "evenements": int(evenements), "mode": mode}
    data = (json.dumps(ancre, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")
    fd, tmp = tempfile.mkstemp(prefix=".ancre-", suffix=".tmp",
                               dir=str(p.parent))
    try:
        try:
            os.fchmod(fd, 0o600)
        except OSError:
            pass
        vu = 0
        while vu < len(data):
            vu += os.write(fd, data[vu:])
        os.fsync(fd)
    except Exception:
        os.close(fd)
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.close(fd)
    try:
        os.replace(tmp, str(p))
    except OSError:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    try:
        os.chmod(str(p), 0o600)
    except OSError:
        pass
    return ancre


def _refus_journal(code: str, message: str, cause: str) -> dict:
    return {"code": code, "message": message, "cause": cause}


def _lire_journal_chaine(chemin: Any,
                         empreinte_attendue: str | None = None,
                         cle: bytes | None = None,
                         ancre_path: Any = None,
                         cles_publiques: dict[str, Ed25519PublicKey] | None = None
                         ) -> dict:
    """Relit et vérifie chaîne de hash, HMAC, signature Ed25519 et ancre optionnels."""
    p = pathlib.Path(chemin)
    base = {"schema": "drave.boucle.audit.journal", "version": 1,
            "operation": "lire_journal", "chemin": str(p)}

    def refus(code: str, message: str, cause: str, *,
              evenements: list | None = None, octets: int = 0,
              tete: str | None = None, lignes: int = 0) -> dict:
        out = dict(base)
        out.update({"ok": False,
                    "refus": _refus_journal(code, message, cause),
                    "evenements": len(evenements or []),
                    "evenements_liste": evenements or [],
                    "octets": octets, "tete": tete, "lignes": lignes})
        return out

    if not p.exists():
        return refus("AUDIT_ABSENT", f"journal absent : {p}", "FICHIER_ABSENT")
    try:
        fd = os.open(str(p), os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_SH)
            try:
                with os.fdopen(os.dup(fd), "rb") as f:
                    data = f.read()
            finally:
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)
    except OSError as exc:
        return refus("AUDIT_ILLISIBLE", f"journal illisible : {exc}",
                     "LECTURE_IMPOSSIBLE")
    if len(data) == 0:
        return refus("AUDIT_VIDE", "journal vide", "OCTETS_ZERO", octets=0)
    try:
        texte = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        return refus("AUDIT_ILLISIBLE", f"journal non UTF-8 : {exc}",
                     "ENCODAGE_INVALIDE", octets=len(data))
    lignes = texte.splitlines()
    if not lignes:
        return refus("AUDIT_VIDE", "journal vide", "AUCUNE_LIGNE",
                     octets=len(data))
    evenements: list[dict] = []
    prev = GENESIS
    tete: str | None = None
    mode_hmac = False
    for i, ligne in enumerate(lignes, 1):
        if not ligne.strip():
            return refus("AUDIT_ILLISIBLE", f"ligne {i} vide",
                         "LIGNE_VIDE", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        try:
            rec = json.loads(
                ligne, parse_constant=lambda c: (_ for _ in ()).throw(
                    ValueError(f"constante non stricte : {c}")))
        except Exception as exc:  # noqa: BLE001
            return refus("AUDIT_ILLISIBLE",
                         f"ligne {i} JSON invalide : {exc}", "JSON_INVALIDE",
                         evenements=evenements, octets=len(data),
                         tete=tete, lignes=len(lignes))
        if not isinstance(rec, dict):
            return refus("AUDIT_ILLISIBLE",
                         f"ligne {i} : objet JSON attendu", "OBJET_ATTENDU",
                         evenements=evenements, octets=len(data),
                         tete=tete, lignes=len(lignes))
        if _contient_secret(rec):
            return refus("AUDIT_ALTERE",
                         f"ligne {i} contient un champ secret/jeton",
                         "SECRET_PRESENT", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        for champ in ("seq", "type", "rejeu", "resultat", "prev_hash", "hash"):
            if champ not in rec:
                return refus("AUDIT_ALTERE",
                             f"ligne {i} : champ {champ!r} absent",
                             "CHAMP_ABSENT", evenements=evenements,
                             octets=len(data), tete=tete, lignes=len(lignes))
        seq = rec.get("seq")
        if isinstance(seq, bool) or not isinstance(seq, int) or seq != i:
            return refus("AUDIT_ALTERE",
                         f"ligne {i} : séquence invalide ({seq!r})",
                         "SEQUENCE_INVALIDE", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        if rec.get("prev_hash") != prev:
            cause = "GENESIS_INVALIDE" if i == 1 else "CHAINE_BRISEE"
            return refus("AUDIT_ALTERE",
                         f"ligne {i} : prev_hash incohérent", cause,
                         evenements=evenements, octets=len(data),
                         tete=tete, lignes=len(lignes))
        payload = _payload_chaine(rec)
        attendu = _hash_chaine(rec["prev_hash"], payload)
        if not isinstance(rec.get("hash"), str) or rec["hash"] != attendu:
            return refus("AUDIT_ALTERE", f"ligne {i} : hash invalide",
                         "HASH_INVALIDE", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        if "hmac" in rec:
            mode_hmac = True
            if cle is None:
                return refus("AUDIT_CLE_INVALIDE",
                             f"ligne {i} : clé HMAC requise pour vérifier le journal",
                             "CLE_ABSENTE", evenements=evenements,
                             octets=len(data), tete=tete, lignes=len(lignes))
            rec_sans_hmac = {k: v for k, v in rec.items() if k != "hmac"}
            attendu_hmac = _hmac_chaine(cle, rec["prev_hash"], rec_sans_hmac)
            if (not isinstance(rec.get("hmac"), str)
                    or not hmac.compare_digest(rec["hmac"], attendu_hmac)):
                return refus("AUDIT_HMAC_INVALIDE",
                             f"ligne {i} : HMAC invalide", "HMAC_INVALIDE",
                             evenements=evenements, octets=len(data),
                             tete=tete, lignes=len(lignes))
        elif cle is not None:
            return refus("AUDIT_HMAC_INVALIDE",
                         f"ligne {i} : HMAC absent alors qu'une clé est fournie",
                         "HMAC_ABSENT", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        a_signature = "signature" in rec
        a_key_id = "key_id" in rec
        if a_signature or a_key_id:
            if not cles_publiques:
                return refus("AUDIT_CLE_INVALIDE",
                             f"ligne {i} : clé publique requise pour vérifier "
                             "les signatures du journal", "CLE_PUBLIQUE_ABSENTE",
                             evenements=evenements, octets=len(data),
                             tete=tete, lignes=len(lignes))
            if (not a_signature or not a_key_id
                    or not isinstance(rec.get("key_id"), str)
                    or not rec.get("key_id")
                    or not isinstance(rec.get("signature"), str)):
                return refus("AUDIT_SIGNATURE_INVALIDE",
                             f"ligne {i} : signature ou key_id invalide",
                             "CHAMPS_SIGNATURE_INVALIDES",
                             evenements=evenements, octets=len(data),
                             tete=tete, lignes=len(lignes))
            pub = cles_publiques.get(rec["key_id"])
            if pub is None:
                return refus("AUDIT_CLE_ROTATION",
                             f"ligne {i} : clé publique inconnue "
                             f"(key_id={rec['key_id']!r})", "CLE_INCONNUE",
                             evenements=evenements, octets=len(data),
                             tete=tete, lignes=len(lignes))
            if not _verifier_signature_ed25519(
                    pub, rec["prev_hash"], rec["hash"], rec["signature"]):
                return refus("AUDIT_SIGNATURE_INVALIDE",
                             f"ligne {i} : signature Ed25519 invalide",
                             "SIGNATURE_INVALIDE", evenements=evenements,
                             octets=len(data), tete=tete, lignes=len(lignes))
        elif cles_publiques:
            return refus("AUDIT_SIGNATURE_INVALIDE",
                         f"ligne {i} : signature absente alors qu'une clé "
                         "publique est fournie", "SIGNATURE_ABSENTE",
                         evenements=evenements, octets=len(data),
                         tete=tete, lignes=len(lignes))
        evenements.append(copy.deepcopy(payload))
        prev = rec["hash"]
        tete = rec["hash"]
    if ancre_path is not None:
        ancre, ref_ancre = _lire_ancre(ancre_path)
        if ref_ancre is not None:
            return refus(ref_ancre["code"], ref_ancre["message"],
                         ref_ancre["cause"], evenements=evenements,
                         octets=len(data), tete=tete,
                         lignes=len(lignes))
        mode_lu = "hmac" if mode_hmac else "chaine"
        if ancre["mode"] != mode_lu:
            return refus("AUDIT_ALTERE",
                         "mode de l'ancre incohérent avec le journal",
                         "ANCRE_MODE_INCOHERENT", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
        if ancre["tete"] != tete or ancre["evenements"] != len(lignes):
            return refus("AUDIT_ALTERE",
                         "journal divergent de l'ancre externe",
                         "ANCRE_DIVERGENTE", evenements=evenements,
                         octets=len(data), tete=tete, lignes=len(lignes))
    if empreinte_attendue is not None and tete != empreinte_attendue:
        return refus("AUDIT_ALTERE",
                     "hash de tête différent de l'ancrage attendu",
                     "ANCRAGE_INVALIDE", evenements=evenements,
                     octets=len(data), tete=tete, lignes=len(lignes))
    out = dict(base)
    out.update({"ok": True, "refus": None, "evenements": len(evenements),
                "evenements_liste": evenements, "octets": len(data),
                "tete": tete, "lignes": len(lignes)})
    return out


def _comparer_memoire(lu: dict, attendus: list[dict]) -> bool:
    norm = [_sans_secrets(copy.deepcopy(e)) for e in attendus]
    if len(norm) != len(lu.get("evenements_liste") or []):
        return False
    for a, b in zip(norm, lu["evenements_liste"]):
        if _canon_ann(_payload_chaine(a)) != _canon_ann(_payload_chaine(b)):
            return False
    return True


def verifier_journal(chemin: Any, empreinte_attendue: str | None = None,
                     evenements_attendus: list[dict] | None = None,
                     cle: Any = None, audit_key: Any = None,
                     hmac_key: Any = None, audit_key_path: Any = None,
                     ancre_path: Any = None,
                     signature_cle_publique: Any = None,
                     signature_cles_publiques: Any = None) -> dict:
    """Vérifie un journal JSONL chaîné (HMAC, ancre externe et signature Ed25519)."""
    try:
        cle_b = _resoudre_cle(audit_key=audit_key, hmac_key=hmac_key,
                              audit_key_path=audit_key_path, cle=cle)
        pubs_b = _resoudre_cles_publiques(signature_cle_publique,
                                          signature_cles_publiques)
    except Refus as exc:
        cause = "CLE_PUBLIQUE_INVALIDE" if "publique" in exc.message else "CLE_INVALIDE"
        return {"schema": "drave.boucle.audit.verification", "version": 1,
                "operation": "verifier_journal", "chemin": str(chemin),
                "ok": False,
                "refus": _refus_journal(exc.code, exc.message, cause),
                "evenements": 0, "octets": 0, "tete": None,
                "coherent_memoire": None}
    lu = _lire_journal_chaine(chemin, empreinte_attendue=empreinte_attendue,
                              cle=cle_b, ancre_path=ancre_path,
                              cles_publiques=pubs_b or None)
    out = {"schema": "drave.boucle.audit.verification", "version": 1,
           "operation": "verifier_journal", "chemin": lu.get("chemin"),
           "ok": bool(lu["ok"]), "refus": lu["refus"],
           "evenements": lu["evenements"], "octets": lu["octets"],
           "tete": lu["tete"], "coherent_memoire": None}
    if out["ok"] and evenements_attendus is not None:
        coherent = _comparer_memoire(lu, evenements_attendus)
        out["coherent_memoire"] = coherent
        if not coherent:
            out["ok"] = False
            out["refus"] = _refus_journal(
                "AUDIT_ALTERE",
                "journal disque incohérent avec les événements en mémoire",
                "INCOHERENCE_MEMOIRE")
    return out


def _injecter_jetons(evenements: list[Any]) -> None:
    """Re-dérive les jetons retirés du journal persistant pour le rejeu."""
    jetons: dict[str, str] = {}

    def marcher(obj: Any) -> None:
        if isinstance(obj, dict):
            pe = obj.get("proposition_empreinte")
            if (isinstance(pe, str) and pe in jetons
                    and ("qualification_empreinte" in obj or "acceptee" in obj)
                    and ("jeton" not in obj or obj.get("jeton") is None)):
                obj["jeton"] = jetons[pe]
            for v in obj.values():
                marcher(v)
        elif isinstance(obj, list):
            for v in obj:
                marcher(v)

    for evt in evenements:
        if not isinstance(evt, dict):
            continue
        rejeu = evt.get("rejeu") if isinstance(evt.get("rejeu"), dict) else {}
        if evt.get("type") == "qualification":
            res = evt.get("resultat") if isinstance(evt.get("resultat"), dict) else {}
            pe = res.get("proposition_empreinte")
            cap = res.get("capacite")
            seuil = res.get("seuil_confiance")
            perms = rejeu.get("permissions")
            if (isinstance(pe, str) and isinstance(cap, str)
                    and isinstance(seuil, (int, float))
                    and not isinstance(seuil, bool)):
                if isinstance(perms, list) and all(
                        isinstance(p, str) for p in perms):
                    pf = sorted(set(perms))
                else:
                    pf = []
                jetons[pe] = _sha({"proposition_empreinte": pe,
                                   "permissions": pf,
                                   "seuil_confiance": float(seuil),
                                   "capacite": cap})
        marcher(rejeu)


def _json_safe(v: Any) -> Any:
    try:
        return json.loads(json.dumps(v, ensure_ascii=False, sort_keys=True))
    except (TypeError, ValueError):
        return {"__non_serialisable__": type(v).__name__, "repr": repr(v)[:200]}


def _empreinte_proposition(prop: dict) -> str:
    return _sha({k: v for k, v in prop.items() if k != "empreinte"})


def _empreinte_qualification(v: dict) -> str:
    champs = {k: v.get(k) for k in (
        "schema", "version", "operation", "ok", "acceptee", "refus", "jeton",
        "proposition_empreinte", "proposition_source_empreinte", "confiance",
        "capacite", "domaine", "permissions_requises", "permissions_fournies",
        "seuil_confiance", "trace")}
    return _sha(_json_safe(champs))


def _format_canonique(format_id: Any) -> Any:
    if isinstance(format_id, str) and format_id in SURFACES:
        return SURFACES[format_id]
    return format_id


def _surface_label(format_id: Any) -> Any:
    if isinstance(format_id, str):
        if format_id in SURFACES:
            return format_id
        if format_id in FORMAT_VERS_SURFACE:
            return FORMAT_VERS_SURFACE[format_id]
    return None if format_id is None else str(format_id)


def _code_refus(r: Any) -> str | None:
    if not isinstance(r, dict):
        return None
    refus = r.get("refus")
    return refus.get("code") if isinstance(refus, dict) else None


def _sanitize_contexte(ctx: Any) -> Any:
    if not isinstance(ctx, dict):
        return _json_safe(ctx)
    out = {}
    for k, v in ctx.items():
        if k == "client" and callable(v):
            out[k] = {"__callable__": getattr(v, "__name__", "client")}
        else:
            out[k] = _json_safe(v)
    return out


def _restore_contexte(ctx: Any) -> Any:
    if not isinstance(ctx, dict):
        return ctx
    out = {}
    for k, v in ctx.items():
        if k == "client" and isinstance(v, dict) and "__callable__" in v:
            fn = CLIENTS.get(v.get("__callable__"))
            if fn is not None:
                out[k] = fn
        else:
            out[k] = copy.deepcopy(v)
    return out


def _resume_proposition(p: dict) -> dict:
    return {"ok": bool(p.get("ok")), "empreinte": p.get("empreinte"),
            "capacite": p.get("capacite"), "surface": p.get("surface"),
            "format": p.get("format"), "domaine": p.get("domaine"),
            "confiance": p.get("confiance"), "refus": _code_refus(p),
            "abstention": bool(p.get("abstention", False))}


def _resume_qualification(v: dict) -> dict:
    return {"ok": bool(v.get("ok")), "acceptee": bool(v.get("acceptee")),
            "code": _code_refus(v), "jeton": v.get("jeton"),
            "proposition_empreinte": v.get("proposition_empreinte"),
            "capacite": v.get("capacite"), "domaine": v.get("domaine"),
            "confiance": v.get("confiance"),
            "seuil_confiance": v.get("seuil_confiance")}


def _resume_execution(r: dict) -> dict:
    return {"ok": bool(r.get("ok")), "code": _code_refus(r),
            "execution_id": r.get("execution_id"),
            "capacite": r.get("capacite"),
            "action_empreinte": r.get("action_empreinte"),
            "effets": [e.get("code") for e in (r.get("effets") or [])
                       if isinstance(e, dict)],
            "rejoue": bool(r.get("rejoue", False)),
            "etat_apres": None if r.get("etat_apres") is None else _sha(r.get("etat_apres"))}


def _resume_annulation(r: dict) -> dict:
    return {"ok": bool(r.get("ok")), "code": _code_refus(r),
            "execution_id": r.get("execution_id"),
            "etat_apres": None if r.get("etat_apres") is None else _sha(r.get("etat_apres"))}


class BoucleVerification:
    """Boucle de vérification : proposition typée, qualification scellée, exécution auditée."""

    def __init__(self, domaines_autorises: set[str] | list[str] | None = None,
                 seuil_confiance: float = 0.5,
                 executeur: E.Executeur | None = None,
                 journal_path: str | pathlib.Path | None = None,
                 audit_key: str | bytes | None = None,
                 hmac_key: str | bytes | None = None,
                 audit_key_path: str | pathlib.Path | None = None,
                 ancre_path: str | pathlib.Path | None = None,
                 signature_cle_privee: Any = None,
                 signature_cle_publique: Any = None,
                 signature_cles_publiques: Any = None) -> None:
        if domaines_autorises is None:
            self._domaines = {c["domaine"] for c in A.charger_capacites()}
        else:
            self._domaines = set(domaines_autorises)
        self.seuil_confiance = float(seuil_confiance)
        self._executeur = executeur if executeur is not None else E.Executeur()
        self._journal: list[dict] = []
        self._seq = 0
        self._qualifications: dict[str, dict] = {}
        self._journal_path = (str(pathlib.Path(journal_path))
                              if journal_path is not None else None)
        self._ancre_path = (str(pathlib.Path(ancre_path))
                            if ancre_path is not None else None)
        self._audit_key = _resoudre_cle(audit_key=audit_key, hmac_key=hmac_key,
                                        audit_key_path=audit_key_path)
        self._signature_cle_privee = (
            _charger_cle_privee(signature_cle_privee)
            if signature_cle_privee is not None else None)
        self._cles_publiques: dict[str, Ed25519PublicKey] = (
            _resoudre_cles_publiques(signature_cle_publique,
                                     signature_cles_publiques))
        self._signature_key_id: str | None = None
        if self._signature_cle_privee is not None:
            pub = self._signature_cle_privee.public_key()
            brut = pub.public_bytes(serialization.Encoding.Raw,
                                    serialization.PublicFormat.Raw)
            if self._cles_publiques:
                correspond = any(
                    p.public_bytes(serialization.Encoding.Raw,
                                   serialization.PublicFormat.Raw) == brut
                    for p in self._cles_publiques.values())
                if not correspond:
                    raise Refus("AUDIT_CLE_INVALIDE",
                                "clé publique fournie incompatible avec la "
                                "clé privée de signature")
            self._signature_key_id = _empreinte_publique(pub)
            self._cles_publiques.setdefault(self._signature_key_id, pub)
        self._mode = "hmac" if self._audit_key is not None else "chaine"
        self._last_hash = GENESIS
        self._journal_invalide: dict | None = None
        if self._journal_path is not None:
            self._initialiser_journal()

    def _initialiser_journal(self) -> None:
        chemin = self._journal_path
        if chemin is None:
            return
        p = pathlib.Path(chemin)
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.stat().st_size == 0:
            if self._ancre_path is not None and pathlib.Path(self._ancre_path).exists():
                ancre, ref_ancre = _lire_ancre(self._ancre_path)
                if ref_ancre is not None:
                    self._journal_invalide = {
                        "schema": "drave.boucle.audit.journal", "version": 1,
                        "operation": "lire_journal", "chemin": str(p),
                        "ok": False, "refus": ref_ancre,
                        "evenements": 0, "octets": 0, "tete": None}
                    return
                if (ancre["tete"] != GENESIS or ancre["evenements"] != 0
                        or ancre["mode"] != self._mode):
                    self._journal_invalide = {
                        "schema": "drave.boucle.audit.journal", "version": 1,
                        "operation": "lire_journal", "chemin": str(p),
                        "ok": False,
                        "refus": _refus_journal(
                            "AUDIT_ALTERE",
                            "journal absent/vide alors que l'ancre externe "
                            "atteste des événements",
                            "ANCRE_DIVERGENTE"),
                        "evenements": 0, "octets": 0, "tete": None}
                    return
            return
        lu = _lire_journal_chaine(
            chemin, cle=self._audit_key, ancre_path=self._ancre_path,
            cles_publiques=self._cles_publiques or None)
        if not lu["ok"]:
            self._journal_invalide = lu
            return
        events = copy.deepcopy(lu["evenements_liste"])
        neuve, _ = self._rejouer_interne(events)
        memoire = _sans_secrets(copy.deepcopy(neuve._journal))
        if ([_canon_ann(_payload_chaine(e)) for e in memoire]
                != [_canon_ann(_payload_chaine(e))
                    for e in lu["evenements_liste"]]):
            self._journal_invalide = {
                "schema": "drave.boucle.audit.journal", "version": 1,
                "operation": "lire_journal", "chemin": str(p), "ok": False,
                "refus": _refus_journal(
                    "AUDIT_ALTERE",
                    "le rejeu du journal ne reproduit pas les événements persistés",
                    "REJEU_DIVERGENT"),
                "evenements": lu["evenements"], "octets": lu["octets"],
                "tete": lu["tete"]}
            return
        self._journal = neuve._journal
        self._seq = len(neuve._journal)
        self._qualifications = copy.deepcopy(neuve._qualifications)
        self._last_hash = lu["tete"]

    def rotation_cle(self, nouvelle_cle_privee: Any,
                     nouveau_key_id: str | None = None) -> dict:
        """Fait tourner la clé de signature : les nouveaux événements signent
        avec la nouvelle clé ; les clés publiques connues restent acceptées."""
        cle = _charger_cle_privee(nouvelle_cle_privee)
        pub = cle.public_key()
        if nouveau_key_id is not None and (
                not isinstance(nouveau_key_id, str) or not nouveau_key_id):
            raise Refus("AUDIT_CLE_INVALIDE",
                        "nouveau_key_id : chaîne non vide attendue")
        ident = (nouveau_key_id if nouveau_key_id is not None
                 else _empreinte_publique(pub))
        brut = pub.public_bytes(serialization.Encoding.Raw,
                                serialization.PublicFormat.Raw)
        existante = self._cles_publiques.get(ident)
        if existante is not None:
            if existante.public_bytes(
                    serialization.Encoding.Raw,
                    serialization.PublicFormat.Raw) != brut:
                raise Refus("AUDIT_CLE_ROTATION",
                            f"key_id {ident!r} déjà associé à une autre clé")
        ancien = self._signature_key_id
        self._cles_publiques[ident] = pub
        self._signature_cle_privee = cle
        self._signature_key_id = ident
        return {"schema": "drave.boucle.audit.rotation_cle", "version": 1,
                "operation": "rotation_cle", "ok": True,
                "key_id": ident, "ancien_key_id": ancien,
                "cles_publiques": sorted(self._cles_publiques)}

    def _persister_evenement(self, evt: dict) -> None:
        chemin = pathlib.Path(self._journal_path)
        chemin.parent.mkdir(parents=True, exist_ok=True)
        if self._cles_publiques and self._signature_cle_privee is None:
            raise Refus("AUDIT_CLE_INVALIDE",
                        "clé privée absente pour signer le journal")
        payload = _sans_secrets(copy.deepcopy(evt))
        prev = self._last_hash
        h = _hash_chaine(prev, payload)
        record = dict(payload)
        record["prev_hash"] = prev
        record["hash"] = h
        if self._signature_cle_privee is not None:
            record["key_id"] = self._signature_key_id
            record["signature"] = _signer_ed25519(
                self._signature_cle_privee, prev, h)
        if self._audit_key is not None:
            record["hmac"] = _hmac_chaine(self._audit_key, prev, record)
        ligne = json.dumps(record, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False) + "\n"
        fd = os.open(str(chemin), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        try:
            try:
                os.fchmod(fd, 0o600)
            except OSError:
                pass
            fcntl.flock(fd, fcntl.LOCK_EX)
            try:
                data = ligne.encode("utf-8")
                vu = 0
                while vu < len(data):
                    vu += os.write(fd, data[vu:])
                os.fsync(fd)
            finally:
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)
        self._last_hash = h
        if self._ancre_path is not None:
            _ecrire_ancre_atomique(self._ancre_path, h, self._seq,
                                   self._mode)

    def ancrer(self) -> dict:
        """Écrit atomiquement l'ancre externe (tête + compteur + mode) en 0600."""
        base = {"schema": "drave.boucle.audit.ancre.operation", "version": 1,
                "operation": "ancrer", "ancre_path": self._ancre_path,
                "tete": self._last_hash, "evenements": self._seq,
                "mode": self._mode, "ok": False, "refus": None}
        if self._ancre_path is None:
            base["refus"] = _refus_journal(
                "ANCRE_INVALIDE", "aucun ancre_path configuré", "SANS_ANCRE")
            return base
        if self._journal_invalide is not None:
            base["refus"] = self._journal_invalide.get("refus") or _refus_journal(
                "AUDIT_ALTERE", "journal invalide", "JOURNAL_INVALIDE")
            return base
        try:
            _ecrire_ancre_atomique(self._ancre_path, self._last_hash,
                                   self._seq, self._mode)
        except OSError as exc:
            base["refus"] = _refus_journal(
                "ANCRE_INVALIDE", f"écriture ancre impossible : {exc}",
                "ECRITURE_IMPOSSIBLE")
            return base
        base["ok"] = True
        return base

    def verifier_journal(self, chemin: Any = None,
                         empreinte_attendue: str | None = None,
                         evenements_attendus: list[dict] | None = None,
                         cle: Any = None, audit_key: Any = None,
                         hmac_key: Any = None, audit_key_path: Any = None,
                         ancre_path: Any = None,
                         signature_cle_publique: Any = None,
                         signature_cles_publiques: Any = None) -> dict:
        """Vérifie le journal JSONL chaîné sur disque et sa cohérence mémoire."""
        cible = self._journal_path if chemin is None else str(chemin)
        if cible is None:
            return {"schema": "drave.boucle.audit.verification", "version": 1,
                    "operation": "verifier_journal", "chemin": None,
                    "ok": False,
                    "refus": _refus_journal(
                        "AUDIT_ABSENT",
                        "aucun journal_path configuré", "SANS_CHEMIN"),
                    "evenements": 0, "octets": 0, "tete": None,
                    "coherent_memoire": None}
        try:
            if (all(x is None for x in (cle, audit_key, hmac_key,
                                        audit_key_path))
                    and self._audit_key is not None):
                cle_b = self._audit_key
            else:
                cle_b = _resoudre_cle(audit_key=audit_key, hmac_key=hmac_key,
                                      audit_key_path=audit_key_path, cle=cle)
            if (all(x is None for x in (signature_cle_publique,
                                        signature_cles_publiques))
                    and self._cles_publiques):
                pubs_b = dict(self._cles_publiques)
            else:
                pubs_b = _resoudre_cles_publiques(signature_cle_publique,
                                                  signature_cles_publiques)
        except Refus as exc:
            cause = ("CLE_PUBLIQUE_INVALIDE" if "publique" in exc.message
                     else "CLE_INVALIDE")
            return {"schema": "drave.boucle.audit.verification", "version": 1,
                    "operation": "verifier_journal", "chemin": str(cible),
                    "ok": False,
                    "refus": _refus_journal(exc.code, exc.message, cause),
                    "evenements": 0, "octets": 0, "tete": None,
                    "coherent_memoire": None}
        ancre_cible = self._ancre_path if ancre_path is None else ancre_path
        lu = _lire_journal_chaine(cible, empreinte_attendue=empreinte_attendue,
                                  cle=cle_b, ancre_path=ancre_cible,
                                  cles_publiques=pubs_b or None)
        out = {"schema": "drave.boucle.audit.verification", "version": 1,
               "operation": "verifier_journal", "chemin": str(cible),
               "ok": bool(lu["ok"]), "refus": lu["refus"],
               "evenements": lu["evenements"], "octets": lu["octets"],
               "tete": lu["tete"], "coherent_memoire": None}
        if not out["ok"]:
            return out
        attendus = evenements_attendus
        if (attendus is None and self._journal_path is not None
                and not self._journal_invalide
                and str(pathlib.Path(cible).resolve())
                == str(pathlib.Path(self._journal_path).resolve())):
            attendus = self._journal
        if attendus is not None:
            coherent = _comparer_memoire(lu, attendus)
            out["coherent_memoire"] = coherent
            if not coherent:
                out["ok"] = False
                out["refus"] = _refus_journal(
                    "AUDIT_ALTERE",
                    "journal disque incohérent avec les événements en mémoire",
                    "INCOHERENCE_MEMOIRE")
        return out

    def _enregistrer(self, type_: str, rejeu: dict, resultat: dict) -> None:
        if self._journal_path is not None and self._journal_invalide is not None:
            ref = self._journal_invalide.get("refus") or {
                "code": "AUDIT_ALTERE", "message": "journal invalide"}
            raise Refus(ref.get("code", "AUDIT_ALTERE"),
                        ref.get("message", "journal invalide"))
        self._seq += 1
        evt = {"seq": self._seq, "type": type_,
               "rejeu": _json_safe(rejeu),
               "resultat": _json_safe(resultat)}
        self._journal.append(evt)
        if self._journal_path is not None:
            self._persister_evenement(evt)

    # ------------------------------------------------------------------ proposer
    def proposer(self, surface: str, format_id: str, domaine: str | None = None) -> dict:
        """Interprète une surface → proposition typée, sans exécuter."""
        fmt = _format_canonique(format_id)
        label = _surface_label(format_id)
        r = A.interpreter(surface, fmt, domaine=domaine)
        if r.get("ok"):
            corps = r.get("corps") or {}
            prop = {"schema": "drave.proposition", "version": 1, "ok": True,
                    "action": r, "capacite": r.get("capacite"),
                    "surface": label, "format": fmt,
                    "domaine": corps.get("domaine"),
                    "params": copy.deepcopy(corps.get("parametres") or {}),
                    "provenance": {"operateur": "boucle.proposer", "source": "codec",
                                   "format": fmt, "surface": label},
                    "confiance": 1.0, "refus": None, "abstention": False}
        else:
            dom_prop = domaine
            if dom_prop is None and isinstance(surface, str) and surface.lstrip().startswith("{"):
                try:
                    obj = json.loads(surface)
                    if isinstance(obj, dict) and isinstance(obj.get("domaine"), str):
                        dom_prop = obj["domaine"]
                except (json.JSONDecodeError, ValueError):
                    pass
            prop = {"schema": "drave.proposition", "version": 1, "ok": False,
                    "action": None, "capacite": None, "surface": label, "format": fmt,
                    "domaine": dom_prop if isinstance(dom_prop, str) else None,
                    "params": {},
                    "provenance": {"operateur": "boucle.proposer", "source": "codec",
                                   "format": fmt, "surface": label},
                    "confiance": 1.0, "refus": r.get("refus"), "abstention": False}
        prop["empreinte"] = _empreinte_proposition(prop)
        self._enregistrer("proposition",
                          {"op": "proposer", "surface": surface,
                           "format_id": fmt, "domaine": domaine},
                          _resume_proposition(prop))
        return prop

    def proposer_depuis_neutre(self, intention: Any, domaine: str | None = None,
                               surface: str | None = None,
                               format_id: str | None = None) -> dict:
        """Proposition depuis une intention neutre ou un proposeur « neural » factice."""
        base_prov = {"operateur": "boucle.proposer_depuis_neutre", "source": "neutre",
                     "modele": "factice"}
        abstention = False
        refus = None
        ok = True
        capacite = None
        action = None
        dom = domaine
        params: Any = {}
        confiance: Any = 0.9
        fmt = format_id
        label = surface
        if isinstance(intention, str):
            r = A.interpreter(intention, "commande-console", domaine=domaine)
            fmt = "commande-console"
            label = label or "console"
            if r.get("ok"):
                action = r
                capacite = r.get("capacite")
                corps = r.get("corps") or {}
                dom = corps.get("domaine")
                params = copy.deepcopy(corps.get("parametres") or {})
            else:
                ok, refus = False, r.get("refus")
                dom = domaine
        elif isinstance(intention, dict):
            int_ = intention
            confiance = int_.get("confiance", 0.9)
            dom = int_.get("domaine", domaine)
            fmt = int_.get("format", format_id)
            label = int_.get("surface", surface)
            if int_.get("abstention") is True:
                abstention, ok = True, False
                refus = {"code": "ABSTENTION", "message": int_.get("raison", "abstention")}
            else:
                if isinstance(int_.get("action"), dict):
                    action = int_["action"]
                elif isinstance(int_.get("corps"), dict):
                    if any(k in int_ for k in ("schema", "ok", "capacite", "empreinte")):
                        action = int_
                    else:
                        action = {"schema": "drave.action", "version": 1, "ok": True,
                                  "corps": int_["corps"],
                                  "capacite": int_.get("capacite"), "refus": None}
                else:
                    verbe = int_.get("verbe")
                    if verbe is None and isinstance(int_.get("action"), str):
                        verbe = int_.get("action")
                    cible = int_.get("cible")
                    params = int_.get("parametres", int_.get("params", {}))
                    if params is None:
                        params = {}
                    action = {"schema": "drave.action", "version": 1, "ok": True,
                              "corps": {"domaine": dom if dom is not None else "",
                                        "nature": "action",
                                        "verbe": verbe if verbe is not None else "",
                                        "cible": cible if cible is not None else "",
                                        "parametres": params},
                              "capacite": int_.get("capacite"), "refus": None}
                if isinstance(action, dict):
                    corps = action.get("corps") if isinstance(action.get("corps"), dict) else {}
                    if dom is None:
                        dom = corps.get("domaine")
                    if capacite is None:
                        capacite = action.get("capacite")
                    if "params" in int_ or "parametres" in int_:
                        params = int_.get("params", int_.get("parametres"))
                    elif "parametres" in corps:
                        params = copy.deepcopy(corps.get("parametres"))
                    if params is None:
                        params = {}
                    if action.get("ok") is False or action.get("refus"):
                        ok, refus = False, action.get("refus") or {
                            "code": "PROPOSITION_INVALIDE", "message": "action en refus"}
        else:
            ok, confiance = False, 0.0
            refus = {"code": "PROPOSITION_INVALIDE",
                     "message": "intention : objet ou texte attendu"}
        if fmt is not None:
            fmt = _format_canonique(fmt)
        if label is None and fmt is not None:
            label = _surface_label(fmt)
        if label is None:
            label = "neutre"
        if dom is None and isinstance(action, dict) and isinstance(action.get("corps"), dict):
            dom = action["corps"].get("domaine")
        prop = {"schema": "drave.proposition", "version": 1, "ok": ok,
                "action": action if ok or abstention else None,
                "capacite": capacite if ok else None,
                "surface": label, "format": fmt,
                "domaine": dom if isinstance(dom, str) else None,
                "params": params if isinstance(params, dict) else params,
                "provenance": dict(base_prov), "confiance": confiance,
                "refus": refus, "abstention": abstention}
        prop["empreinte"] = _empreinte_proposition(prop)
        self._enregistrer("proposition",
                          {"op": "proposer_depuis_neutre", "intention": intention,
                           "domaine": domaine, "surface": surface, "format_id": format_id},
                          _resume_proposition(prop))
        return prop

    # ------------------------------------------------------------------ qualifier
    def qualifier(self, proposition: Any, permissions: Any = None,
                  seuil_confiance: float | None = None,
                  domaine: str | None = None) -> dict:
        """Qualifie une proposition : verdict accepté/refusé nommé, jeton scellé."""
        trace: list[dict] = []
        if seuil_confiance is None:
            seuil_eff = self.seuil_confiance
        elif (isinstance(seuil_confiance, bool)
              or not isinstance(seuil_confiance, (int, float))):
            seuil_eff = self.seuil_confiance
        else:
            seuil_eff = float(seuil_confiance)
        payload_rejeu = {"op": "qualifier", "proposition": proposition,
                         "permissions": permissions, "seuil_confiance": seuil_eff,
                         "domaine": domaine,
                         "domaines_autorises": sorted(self._domaines)}

        def fin(code: str | None = None, message: str = "", *, acceptee: bool = False,
                prop_norm: dict | None = None, jeton: str | None = None,
                prop_emp: str | None = None, capacite: str | None = None,
                dom: str | None = None, conf: float | None = None,
                perms_req: list | None = None, perms_fourn: list | None = None) -> dict:
            verdict = {
                "schema": "drave.qualification", "version": 1, "operation": "qualifier",
                "ok": bool(acceptee), "acceptee": bool(acceptee),
                "refus": {"code": code, "message": message or code} if code else None,
                "jeton": jeton if acceptee else None,
                "proposition": prop_norm if prop_norm is not None
                else (copy.deepcopy(proposition) if isinstance(proposition, dict) else None),
                "proposition_empreinte": prop_emp if acceptee else None,
                "proposition_source_empreinte": (_empreinte_proposition(proposition)
                                                 if isinstance(proposition, dict) else None),
                "confiance": conf, "capacite": capacite if acceptee else None,
                "domaine": dom, "permissions_requises": list(perms_req or []),
                "permissions_fournies": list(perms_fourn or []), "seuil_confiance": seuil_eff,
                "trace": trace}
            if acceptee:
                verdict["qualification_empreinte"] = _empreinte_qualification(verdict)
            self._enregistrer("qualification", payload_rejeu,
                              _resume_qualification(verdict))
            return verdict

        if not isinstance(proposition, dict):
            return fin("PROPOSITION_INVALIDE", "proposition : objet attendu")
        if proposition.get("abstention") is True:
            return fin("NON_QUALIFIEE", "proposition en abstention (aucune action)")
        dom_prop = proposition.get("domaine")
        if dom_prop is not None and not isinstance(dom_prop, str):
            return fin("PROPOSITION_INVALIDE", "domaine de proposition non textuel")
        if isinstance(dom_prop, str) and dom_prop not in self._domaines:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} hors domaines autorisés",
                       dom=dom_prop)
        if isinstance(dom_prop, str) and domaine is not None and dom_prop != domaine:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} != domaine demandé {domaine!r}",
                       dom=dom_prop)
        if proposition.get("ok") is False or proposition.get("refus"):
            code_in = _code_refus(proposition) or "PROPOSITION_INVALIDE"
            mapping = {"ACTION_INCONNUE": "ACTION_INCONNUE",
                       "CIBLE_INVALIDE": "PARAMS_INVALIDE",
                       "ACTION_AMBIGUE": "PARAMS_INVALIDE",
                       "PARAMETRE_INVALIDE": "PARAMS_INVALIDE",
                       "PARAMETRE_INCONNU": "PARAMS_INVALIDE",
                       "PARAMETRE_MANQUANT": "PARAMS_INVALIDE",
                       "ABSTENTION": "NON_QUALIFIEE",
                       "PROPOSITION_INVALIDE": "PROPOSITION_INVALIDE"}
            mapped = mapping.get(code_in, "PROPOSITION_INVALIDE")
            return fin(mapped, f"proposition refusée en amont : {code_in}", dom=dom_prop)
        action = proposition.get("action")
        if not isinstance(action, dict) or not isinstance(action.get("corps"), dict):
            return fin("PROPOSITION_INVALIDE", "proposition : action/corps absents")
        corps = action["corps"]
        dom_corps = corps.get("domaine")
        dom = dom_prop if isinstance(dom_prop, str) else dom_corps
        if not isinstance(dom, str) or dom not in self._domaines:
            return fin("HORS_DOMAINE", f"domaine {dom!r} hors domaines autorisés",
                       dom=dom if isinstance(dom, str) else None)
        if isinstance(dom_prop, str) and dom_prop != dom_corps:
            return fin("HORS_DOMAINE", "domaine de proposition incohérent avec l'action",
                       dom=dom)
        if domaine is not None and dom != domaine:
            return fin("HORS_DOMAINE", f"domaine {dom!r} != domaine demandé {domaine!r}",
                       dom=dom)
        verbe, cible = corps.get("verbe"), corps.get("cible")
        if not isinstance(verbe, str) or not isinstance(cible, str):
            return fin("PROPOSITION_INVALIDE", "verbe et cible textuels attendus", dom=dom)
        params_prop = proposition.get("params")
        params_corps = corps.get("parametres")
        if params_prop is not None and params_corps is not None and params_prop != params_corps:
            return fin("PROPOSITION_INVALIDE", "params de proposition incohérents avec l'action",
                       dom=dom)
        params = params_prop if params_prop is not None else params_corps
        if params is None:
            params = {}
        if not isinstance(params, dict):
            return fin("PARAMS_INVALIDE", "parametres doit être un objet", dom=dom)
        confiance = proposition.get("confiance")
        if isinstance(confiance, bool) or not isinstance(confiance, (int, float)):
            return fin("PROPOSITION_INVALIDE", "confiance numérique attendue", dom=dom)
        if float(confiance) < seuil_eff:
            return fin("CONFIANCE_INSUFFISANTE",
                       f"confiance {confiance} < seuil {seuil_eff}", dom=dom,
                       conf=float(confiance))
        capacite_prop = proposition.get("capacite")
        if capacite_prop is not None and not isinstance(capacite_prop, str):
            return fin("PROPOSITION_INVALIDE", "capacité non textuelle", dom=dom)
        if isinstance(capacite_prop, str):
            cap = next((c for c in A.charger_capacites() if c["id"] == capacite_prop), None)
            if cap is None:
                return fin("ACTION_INCONNUE", f"capacité inconnue : {capacite_prop!r}",
                           dom=dom, conf=float(confiance))
            trace.append({"etape": "capacite", "id": cap["id"]})
            if cap["domaine"] != dom:
                return fin("HORS_DOMAINE",
                           f"capacité {cap['id']} hors domaine {dom!r}", dom=dom)
        else:
            try:
                cap = A.resoudre_capacite(verbe, cible, dom)
            except Refus as exc:
                mapped = "ACTION_INCONNUE" if exc.code == "ACTION_INCONNUE" else "PARAMS_INVALIDE"
                return fin(mapped, exc.message, dom=dom, conf=float(confiance))
            trace.append({"etape": "capacite", "id": cap["id"]})
        if not __import__("re").fullmatch(cap["cible"], cible):
            return fin("PARAMS_INVALIDE",
                       f"cible {cible!r} invalide pour {cap['id']}", dom=dom,
                       conf=float(confiance))
        try:
            params_valides = A.valide_parametres(cap, params)
        except Refus as exc:
            return fin("PARAMS_INVALIDE", exc.message, dom=dom, conf=float(confiance))
        trace.append({"etape": "parametres", "ok": True})

        def action_canonique() -> dict:
            action_ok = action
            corps_a = action_ok.get("corps")
            if (isinstance(action_ok.get("empreinte"), str)
                    and action_ok.get("capacite") == cap["id"]
                    and isinstance(corps_a, dict)
                    and corps_a.get("domaine") == cap["domaine"]
                    and corps_a.get("verbe") == cap["verbe"]
                    and corps_a.get("cible") == cible
                    and corps_a.get("parametres") == params_valides
                    and action_ok.get("ok") is True
                    and action_ok.get("effets") and action_ok.get("permissions")):
                try:
                    if A.identifiant(corps_a) == action_ok["empreinte"]:
                        return copy.deepcopy(action_ok)
                except Refus:
                    pass
            corps_n = {"domaine": cap["domaine"], "nature": "action", "verbe": cap["verbe"],
                       "cible": cible, "parametres": params_valides}
            valide_corps(corps_n)
            annotation = {"format": proposition.get("format") or "neutre",
                          "source": "boucle.qualifier",
                          "confiance": float(confiance), "langue": "und"}
            return enveloppe("drave.action", 1, "qualifier", proposition.get("format"), True,
                             corps=corps_n, annotation=annotation,
                             empreinte_=A.identifiant(corps_n), capacite=cap["id"],
                             statut="hypothese", preconditions=list(cap["preconditions"]),
                             effets=list(cap["effets"]), permissions=list(cap["permissions"]),
                             confirmation=bool(cap["confirmation"]),
                             idempotente=bool(cap["idempotente"]),
                             annulable=bool(cap["annulable"]))

        act_canon = action_canonique()
        if permissions is None:
            perms_fourn: list = []
        elif (not isinstance(permissions, (list, tuple))
              or any(not isinstance(p, str) for p in permissions)):
            return fin("CONFIG_INVALIDE", "permissions : liste de chaînes attendue",
                       dom=dom, conf=float(confiance),
                       perms_req=list(cap.get("permissions") or []))
        else:
            perms_fourn = list(permissions)
        perms_req = list(cap.get("permissions") or [])
        manquantes = [p for p in perms_req if p not in set(perms_fourn)]
        if manquantes:
            return fin("PERMISSION_REFUSEE",
                       f"permission(s) manquante(s) : {', '.join(manquantes)}", dom=dom,
                       conf=float(confiance), perms_req=perms_req, perms_fourn=perms_fourn)
        trace.append({"etape": "permissions", "verifiees": perms_req})
        prop_norm = {"schema": "drave.proposition", "version": 1, "ok": True,
                     "action": act_canon, "capacite": cap["id"],
                     "surface": proposition.get("surface"),
                     "format": proposition.get("format"), "domaine": cap["domaine"],
                     "params": params_valides,
                     "provenance": _json_safe(proposition.get("provenance")
                                              or {"operateur": "boucle.qualifier"}),
                     "confiance": float(confiance), "refus": None, "abstention": False}
        prop_norm["empreinte"] = _empreinte_proposition(prop_norm)
        prop_emp = prop_norm["empreinte"]
        jeton = _sha({"proposition_empreinte": prop_emp,
                      "permissions": sorted(set(perms_fourn)),
                      "seuil_confiance": seuil_eff, "capacite": cap["id"]})
        self._qualifications[jeton] = {
            "proposition": copy.deepcopy(prop_norm),
            "proposition_empreinte": prop_emp,
            "permissions": list(perms_fourn), "seuil_confiance": seuil_eff,
            "capacite": cap["id"]}
        verdict = fin(acceptee=True, prop_norm=prop_norm, jeton=jeton, prop_emp=prop_emp,
                      capacite=cap["id"], dom=cap["domaine"], conf=float(confiance),
                      perms_req=perms_req, perms_fourn=perms_fourn)
        self._qualifications[jeton]["qualification_empreinte"] = \
            verdict["qualification_empreinte"]
        return verdict

    # ------------------------------------------------------------------ executer
    def executer(self, proposition_qualifiee: Any, etat: dict | None = None,
                 contexte: dict | None = None, session: Any = None) -> dict:
        """Exécute une proposition qualifiée via Executeur ; barrière de qualification."""
        if session is not None:
            if isinstance(session, dict):
                if etat is None and isinstance(session.get("etat"), dict):
                    etat = session["etat"]
                if contexte is None:
                    contexte = {k: v for k, v in session.items()
                                if k in ("permissions", "confirmation", "client", "budget")}
            elif contexte is not None and isinstance(contexte, dict):
                contexte = dict(contexte)
                contexte.setdefault("session", str(type(session).__name__))
        etat = copy.deepcopy(etat) if isinstance(etat, dict) else {}
        if contexte is None:
            contexte = {}
        rejeu_exec = {"op": "executer", "proposition_qualifiee": proposition_qualifiee,
                      "etat": etat, "contexte": _sanitize_contexte(contexte)}

        def refuser(code: str, message: str, capacite: str | None = None) -> dict:
            r = enveloppe_refus("drave.execution", 1, "executer", None,
                                Refus(code, message).vers_dict(),
                                etat_avant=copy.deepcopy(etat), trace=[{"etape": "barriere",
                                                                       "code": code}],
                                capacite=capacite)
            self._enregistrer("execution", rejeu_exec, _resume_execution(r))
            return r

        pq = proposition_qualifiee
        if not isinstance(pq, dict):
            return refuser("PROPOSITION_INVALIDE", "proposition qualifiée : objet attendu")
        verdict = None
        if isinstance(pq.get("qualification"), dict) and "jeton" in pq:
            verdict = pq["qualification"]
        elif "jeton" in pq or "acceptee" in pq:
            verdict = pq
        if verdict is None:
            return refuser("NON_QUALIFIEE", "proposition non qualifiée : refus par défaut")
        if verdict.get("ok") is not True or verdict.get("acceptee") is not True \
                or verdict.get("refus"):
            code_in = _code_refus(verdict) or "NON_QUALIFIEE"
            return refuser("NON_QUALIFIEE",
                           f"qualification refusée ({code_in}) : exécution interdite")
        jeton = verdict.get("jeton")
        if not isinstance(jeton, str) or not jeton:
            return refuser("NON_QUALIFIEE", "jeton de qualification absent")
        enregistree = self._qualifications.get(jeton)
        if enregistree is None:
            return refuser("JETON_INVALIDE", f"jeton de qualification inconnu : {jeton[:16]}…")
        prop_embarquee = (pq.get("proposition") if p_de_dict(pq) else None)
        if prop_embarquee is None:
            prop_embarquee = verdict.get("proposition")
        if not isinstance(prop_embarquee, dict):
            return refuser("PROPOSITION_INVALIDE", "proposition qualifiée absente",
                           enregistree.get("capacite"))
        if _empreinte_proposition(prop_embarquee) != enregistree["proposition_empreinte"]:
            return refuser("PROPOSITION_MODIFIEE",
                           "proposition modifiée après qualification : refus",
                           enregistree.get("capacite"))
        if verdict.get("proposition_empreinte") not in (
                None, enregistree["proposition_empreinte"]):
            return refuser("PROPOSITION_MODIFIEE",
                           "empreinte de qualification incohérente",
                           enregistree.get("capacite"))
        if isinstance(verdict.get("proposition"), dict) and \
                _empreinte_proposition(verdict["proposition"]) != \
                enregistree["proposition_empreinte"]:
            return refuser("PROPOSITION_MODIFIEE",
                           "proposition du verdict modifiée après qualification",
                           enregistree.get("capacite"))
        sceau = enregistree.get("qualification_empreinte")
        if (sceau is None
                or verdict.get("qualification_empreinte") != sceau
                or _empreinte_qualification(verdict) != sceau):
            return refuser("QUALIFICATION_INVALIDE",
                           "qualification modifiée après qualification : refus",
                           enregistree.get("capacite"))
        if isinstance(contexte, dict) and "permissions" not in contexte:
            contexte = dict(contexte)
            contexte["permissions"] = list(enregistree["permissions"])
        action = enregistree["proposition"]["action"]
        r = self._executeur.executer(action, etat, contexte)
        r = dict(r)
        r["jeton"] = jeton
        r["proposition_empreinte"] = enregistree["proposition_empreinte"]
        r["qualification"] = {"acceptee": True,
                              "seuil_confiance": enregistree["seuil_confiance"],
                              "permissions": list(enregistree["permissions"])}
        self._enregistrer("execution", rejeu_exec, _resume_execution(r))
        return r

    def annuler(self, execution_id: str) -> dict:
        r = self._executeur.annuler(execution_id)
        self._enregistrer("annulation", {"op": "annuler", "execution_id": execution_id},
                          _resume_annulation(r))
        return r

    # ------------------------------------------------------------------ audit / rejeu
    def auditer(self) -> dict:
        journal = copy.deepcopy(self._journal)
        return {"schema": "drave.boucle.audit", "version": 1, "operation": "auditer",
                "ok": True, "journal": journal, "evenements": len(journal),
                "empreinte": _sha(journal),
                "empreinte_executeur": _sha(self._executeur.audit().get("journal", []))}

    def rejouer(self, evenements: list[dict] | None = None) -> dict:
        """Rejoue une liste d'événements sur une boucle neuve ; empreinte du journal rejoué."""
        source = copy.deepcopy(self._journal if evenements is None else evenements)
        neuve, resultats = self._rejouer_interne(source)
        return {"schema": "drave.boucle.rejeu", "version": 1, "operation": "rejouer",
                "ok": True, "n_evenements": len(source), "resultats": resultats,
                "journal": copy.deepcopy(neuve._journal),
                "empreinte": _sha(neuve._journal),
                "empreinte_resultats": _sha(resultats)}

    def _rejouer_interne(self, source: list[Any]) -> tuple["BoucleVerification", list[Any]]:
        _injecter_jetons(source)
        neuve = BoucleVerification()
        resultats: list[Any] = []
        for evt in source:
            if not isinstance(evt, dict):
                resultats.append({"ok": False, "code": "EVENEMENT_INVALIDE"})
                continue
            rejeu = evt.get("rejeu") if isinstance(evt.get("rejeu"), dict) else evt
            op = rejeu.get("op")
            if op == "proposer":
                r = neuve.proposer(rejeu.get("surface"), rejeu.get("format_id"),
                                   domaine=rejeu.get("domaine"))
                resultats.append(_resume_proposition(r))
            elif op == "proposer_depuis_neutre":
                r = neuve.proposer_depuis_neutre(rejeu.get("intention"),
                                                 domaine=rejeu.get("domaine"),
                                                 surface=rejeu.get("surface"),
                                                 format_id=rejeu.get("format_id"))
                resultats.append(_resume_proposition(r))
            elif op == "qualifier":
                if isinstance(rejeu.get("domaines_autorises"), list):
                    neuve._domaines = set(rejeu["domaines_autorises"])
                v = neuve.qualifier(rejeu.get("proposition"), rejeu.get("permissions"),
                                    seuil_confiance=rejeu.get("seuil_confiance"),
                                    domaine=rejeu.get("domaine"))
                resultats.append(_resume_qualification(v))
            elif op == "executer":
                ctx = _restore_contexte(rejeu.get("contexte"))
                r = neuve.executer(rejeu.get("proposition_qualifiee"),
                                   etat=rejeu.get("etat"), contexte=ctx)
                resultats.append(_resume_execution(r))
            elif op == "annuler":
                r = neuve.annuler(rejeu.get("execution_id"))
                resultats.append(_resume_annulation(r))
            else:
                resultats.append({"ok": False, "code": "EVENEMENT_INCONNU"})
        return neuve, resultats

    def verifier_rejeu(self, evenements: list[dict] | None = None,
                       empreinte_attendue: str | None = None) -> dict:
        source = copy.deepcopy(self._journal if evenements is None else evenements)
        attendue = (_sha(_json_safe(source)) if empreinte_attendue is None
                    else empreinte_attendue)
        rejeu = self.rejouer(source)
        identique = bool(attendue == rejeu["empreinte"])
        return {"schema": "drave.boucle.verifier_rejeu", "version": 1,
                "operation": "verifier_rejeu", "ok": identique, "identique": identique,
                "empreinte_originale": attendue, "empreinte_rejeu": rejeu["empreinte"],
                "empreinte_resultats_rejeu": rejeu["empreinte_resultats"],
                "n_evenements": len(source),
                "refus": None if identique else {
                    "code": "REJEU_DIVERGENT",
                    "message": "le rejeu ne reproduit pas le journal fourni"}}


def p_de_dict(obj: Any) -> bool:
    return isinstance(obj, dict) and "proposition" in obj


def rejouer(evenements: list[dict]) -> dict:
    return BoucleVerification().rejouer(evenements)


def verifier_rejeu(evenements: list[dict], empreinte_attendue: str | None = None) -> dict:
    return BoucleVerification().verifier_rejeu(evenements,
                                               empreinte_attendue=empreinte_attendue)


class ProposeurNeuralFactice:
    """Proposeur factice déterministe (aucun modèle réel) : refuse ou s'abstient."""

    NOM = "neural-factice"

    def __init__(self, boucle: BoucleVerification, seuil_abstention: float = 0.1) -> None:
        self.boucle = boucle
        self.seuil_abstention = float(seuil_abstention)

    def proposer(self, intention: dict) -> dict:
        int_ = dict(intention) if isinstance(intention, dict) else intention
        if isinstance(int_, dict):
            conf = int_.get("confiance")
            if (isinstance(conf, (int, float)) and not isinstance(conf, bool)
                    and float(conf) < self.seuil_abstention):
                int_ = dict(int_)
                int_["abstention"] = True
        surface = int_.get("surface", self.NOM) if isinstance(int_, dict) else self.NOM
        return self.boucle.proposer_depuis_neutre(int_, surface=surface)


# --------------------------------------------------------------------------- mesure et porte

def _requires(spec: dict) -> list[str]:
    cap = next(c for c in A.charger_capacites()
               if c["domaine"] == spec["domaine"])
    return list(cap.get("permissions") or [])


def _etat_pour(spec: dict) -> dict:
    d = spec["domaine"]
    if d == "morpion":
        return {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
    if d == "maths":
        cible = str(spec.get("cible") or "")
        formule = cible[len("formule:"):] if cible.startswith("formule:") else cible
        return {"domaine": "maths", "nature": "etat", "corps": {"formule": formule},
                "maths": {"formule": formule}}
    p = dict(spec.get("parametres") or {})
    return {"domaine": "traduction", "nature": "etat",
            "corps": {"texte": p.get("texte"), "de": p.get("de"), "vers": p.get("vers")}}


def _contexte_pour(spec: dict, permissions: list[str] | None = None) -> dict:
    ctx: dict = {"permissions": list(permissions or _requires(spec)),
                 "confirmation": True, "budget": 10}
    if spec["domaine"] == "traduction":
        ctx["client"] = client_faux
    return ctx


def _parcours_surfaces() -> tuple[dict, dict]:
    actions = A._actions_mesure()
    stats = {"propositions": 0, "qualifications_acceptees": 0,
             "qualifications_refusees": 0, "executions_ok": 0,
             "executions_refusees": 0, "effets_verifies": 0, "annulations_ok": 0,
             "rejeu_identique": 0, "rejeu_altere_detecte": 0,
             "temps_par_surface": {}, "evenements_audit": 0}
    emps_par_action: dict[int, list[str]] = {i: [] for i in range(len(actions))}
    for label, fid in SURFACES.items():
        t0 = time.perf_counter()
        b = BoucleVerification()
        premier_morpion = None
        for i, spec in enumerate(actions):
            surf = A._surfaces(spec)[fid]
            prop = b.proposer(surf, fid)
            stats["propositions"] += 1
            verdict = b.qualifier(prop, _requires(spec))
            if verdict["acceptee"]:
                stats["qualifications_acceptees"] += 1
                emps_par_action[i].append(verdict["proposition"]["action"]["empreinte"])
                r = b.executer(verdict, _etat_pour(spec), _contexte_pour(spec))
                if r["ok"]:
                    stats["executions_ok"] += 1
                    if r.get("effets") and all(e.get("verifie") for e in r["effets"]):
                        stats["effets_verifies"] += 1
                    if premier_morpion is None and spec["domaine"] == "morpion":
                        premier_morpion = (r["execution_id"], _etat_pour(spec))
                else:
                    stats["executions_refusees"] += 1
            else:
                stats["qualifications_refusees"] += 1
        if premier_morpion is not None:
            a = b.annuler(premier_morpion[0])
            if a["ok"] and a.get("etat_apres") == premier_morpion[1]:
                stats["annulations_ok"] += 1
        audit = b.auditer()
        stats["evenements_audit"] += audit["evenements"]
        if b.verifier_rejeu()["identique"]:
            stats["rejeu_identique"] += 1
        altere = copy.deepcopy(audit["journal"])
        for evt in altere:
            if evt.get("type") == "proposition" and evt.get("rejeu", {}).get("op") == "proposer":
                evt["rejeu"]["surface"] = str(evt["rejeu"].get("surface")) + " #altere"
                break
        if not b.verifier_rejeu(altere)["identique"]:
            stats["rejeu_altere_detecte"] += 1
        stats["temps_par_surface"][label] = round(time.perf_counter() - t0, 4)
    parite = sum(1 for v in emps_par_action.values()
                 if len(v) == len(SURFACES) and len(set(v)) == 1)
    stats["parite_surfaces"] = parite
    stats["parite_total"] = len(actions)
    return stats, {"actions": len(actions), "surfaces": len(SURFACES)}


def _controles_negatifs() -> dict[str, bool]:
    res: dict[str, bool] = {}

    def q_code(prop, perms, **kw):
        return _code_refus(BoucleVerification().qualifier(prop, perms, **kw))

    def e_code(prop, code_attendu, *, etat=None, ctx=None, perms=None, seuil=None):
        b = BoucleVerification()
        v = b.qualifier(prop, perms if perms is not None else ["partie.jouer"],
                        seuil_confiance=seuil)
        r = b.executer(v, etat or _etat_pour({"domaine": "morpion"}),
                       ctx if ctx is not None else {})
        res[code_attendu] = bool(_code_refus(r) == code_attendu or
                                 (_code_refus(v) == code_attendu and not v["acceptee"]))
        return b, v, r

    b0 = BoucleVerification()
    prop_m = b0.proposer("jouer case:0", "commande-console")
    v_ok = b0.qualifier(prop_m, ["partie.jouer"])
    # proposition non qualifiée
    r = b0.executer(prop_m, _etat_pour({"domaine": "morpion"}))
    res["NON_QUALIFIEE"] = bool(not r["ok"] and _code_refus(r) == "NON_QUALIFIEE")
    # proposition modifiée après qualification (jeton valide, contenu altéré)
    v_mod = copy.deepcopy(v_ok)
    v_mod["proposition"]["action"]["corps"]["cible"] = "case:1"
    r = b0.executer(v_mod, _etat_pour({"domaine": "morpion"}))
    res["PROPOSITION_MODIFIEE"] = bool(not r["ok"]
                                       and _code_refus(r) == "PROPOSITION_MODIFIEE")
    # jeton invalide
    v_jet = copy.deepcopy(v_ok)
    v_jet["jeton"] = "0" * 64
    r = b0.executer(v_jet, _etat_pour({"domaine": "morpion"}))
    res["JETON_INVALIDE"] = bool(not r["ok"] and _code_refus(r) == "JETON_INVALIDE")
    # qualification refusée → exécution interdite
    v_ref = b0.qualifier(prop_m, [])
    res["PERMISSION_REFUSEE"] = bool(not v_ref["acceptee"]
                                     and _code_refus(v_ref) == "PERMISSION_REFUSEE")
    r = b0.executer(v_ref, _etat_pour({"domaine": "morpion"}))
    res["NON_QUALIFIEE_REFUS"] = bool(not r["ok"] and _code_refus(r) == "NON_QUALIFIEE")
    # hors domaine (domaine inconnu et domaine restreint)
    n = BoucleVerification()
    p_ban = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                      "domaine": "banque", "capacite": "morpion.jouer"})
    res["HORS_DOMAINE"] = bool(q_code(p_ban, ["partie.jouer"]) == "HORS_DOMAINE")
    b_res = BoucleVerification(domaines_autorises={"morpion"})
    p_math = b_res.proposer(A._surfaces(A._actions_mesure()[4])["commande-console"],
                            "commande-console")
    res["HORS_DOMAINE_RESTREINT"] = bool(
        _code_refus(b_res.qualifier(p_math, ["maths.calculer"])) == "HORS_DOMAINE")
    # params invalides
    p_badp = n.proposer_depuis_neutre({"verbe": "traduire", "cible": "texte",
                                       "domaine": "traduction",
                                       "parametres": {"de": "fr", "vers": "en",
                                                      "texte": "x", "mode": "magique"}})
    res["PARAMS_INVALIDE"] = bool(
        q_code(p_badp, ["traduction.traduire"]) == "PARAMS_INVALIDE")
    # action inconnue
    p_inc = n.proposer_depuis_neutre({"verbe": "voler", "cible": "case:0",
                                      "domaine": "morpion"})
    res["ACTION_INCONNUE"] = bool(q_code(p_inc, ["partie.jouer"]) == "ACTION_INCONNUE")
    # confiance insuffisante
    p_conf = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                       "domaine": "morpion", "confiance": 0.2})
    res["CONFIANCE_INSUFFISANTE"] = bool(
        q_code(p_conf, ["partie.jouer"]) == "CONFIANCE_INSUFFISANTE")
    # abstention (proposeur neural factice)
    ne = ProposeurNeuralFactice(n)
    p_abs = ne.proposer({"verbe": "jouer", "cible": "case:0", "domaine": "morpion",
                         "confiance": 0.05})
    res["ABSTENTION_REFUSEE"] = bool(
        q_code(p_abs, ["partie.jouer"]) == "NON_QUALIFIEE")
    # proposition invalide
    res["PROPOSITION_INVALIDE"] = bool(q_code(None, []) == "PROPOSITION_INVALIDE")
    # action permise mais refusée par permission absente (confiance ok)
    p_val = n.proposer_depuis_neutre({"verbe": "jouer", "cible": "case:0",
                                      "domaine": "morpion", "confiance": 0.9})
    res["ACTION_PERMISE_REFUSEE"] = bool(
        q_code(p_val, []) == "PERMISSION_REFUSEE")
    # exécuteur : confirmation requise, client requis, annulations
    bt = BoucleVerification()
    pt = bt.proposer("traduire texte de=fr vers=en texte='Le chat dort.'",
                     "commande-console")
    vt = bt.qualifier(pt, ["traduction.traduire"])
    rt = bt.executer(vt, {}, {"confirmation": False})
    res["CONFIRMATION_REQUISE"] = bool(not rt["ok"]
                                       and _code_refus(rt) == "CONFIRMATION_REQUISE")
    rt2 = bt.executer(vt, {}, {"confirmation": True})
    res["EFFET_NON_VERIFIABLE"] = bool(not rt2["ok"]
                                       and _code_refus(rt2) == "EFFET_NON_VERIFIABLE")
    bm = BoucleVerification()
    pm = bm.proposer("calculer formule:1/2+1/3", "commande-console")
    vm = bm.qualifier(pm, ["maths.calculer"])
    rm = bm.executer(vm, {}, {})
    res["ANNULATION_INTERDITE"] = bool(rm["ok"] and not bm.annuler(
        rm["execution_id"])["ok"] and
        _code_refus(bm.annuler(rm["execution_id"])) == "ANNULATION_INTERDITE")
    res["ANNULATION_INCONNUE"] = bool(
        _code_refus(bm.annuler("inconnu")) == "ANNULATION_INCONNUE")
    return res


def _mesure_audit_persistant() -> dict:
    """Mesure le journal persistant chaîné, le redémarrage et les altérations."""
    res: dict = {
        "schema": "drave.boucle.audit_persistant", "version": 1,
        "format": {
            "fichier": "JSONL UTF-8, un événement canonique par ligne",
            "permissions": "0600 (os.open 0o600 + fchmod)",
            "ecriture": "append O_APPEND + fsync par événement",
            "verrou": "flock exclusif en écriture, partagé en lecture",
            "chainage": "hash = sha256(prev_hash + canon(evt)); "
                        "premiere ligne ancree prev_hash='genesis'",
            "hmac": "hmac = HMAC-SHA256(cle, prev_hash + '|' + canon(record sans hmac)) ; optionnel",
            "signature": "signature = Ed25519(cle_privee, prev_hash + '|' + hash) ; key_id = empreinte publique tronquee ; optionnel",
            "rotation": "rotation_cle(nouvelle_cle_privee, nouveau_key_id) ; plusieurs cles publiques acceptees en verification",
            "ancre": "JSON 0600 ecrit atomiquement (temp+fsync+os.replace) : schema, version, tete, evenements, mode",
            "secrets": "champs jeton/token/secret* et cles HMAC/privees jamais ecrits"},
        "chiffres": {}, "controles_negatifs": {}, "hmac_ancre": {},
        "signature_rotation": {},
        "limites": [
            "signature asymetrique Ed25519 et rotation de cle disponibles ; la cle privee doit etre protegee hors ligne/HSM",
            "la cle HMAC doit etre protegee hors depot et hors du journal ; revocation/CRL de cles non geree",
            "securite locale par permissions 0600 et verrou flock uniquement",
            "l'ancre externe doit etre conservee hors du journal ; sans ancre_path, mode chaine simple documente",
            "les jetons retires sont re-derivables du journal pour le rejeu "
            "deterministe, donc non cryptographiquement absents",
            "pas de coordination multi-processus au-dela du flock par ecriture"]}
    t0 = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="drave-audit-") as tmp:
        tmp_p = pathlib.Path(tmp)
        chemin = tmp_p / "audit.jsonl"
        specs = [s for s in A._actions_mesure() if s["domaine"] == "morpion"]
        b = BoucleVerification(journal_path=chemin)
        premier_exec = None
        for spec in specs:
            surf = A._surfaces(spec)["commande-console"]
            p = b.proposer(surf, "commande-console")
            v = b.qualifier(p, _requires(spec))
            r = b.executer(v, _etat_pour(spec), _contexte_pour(spec))
            if premier_exec is None and r.get("execution_id"):
                premier_exec = r["execution_id"]
        if premier_exec is not None:
            b.annuler(premier_exec)
        t_ecriture = time.perf_counter() - t0
        mode = stat.S_IMODE(chemin.stat().st_mode)
        octets = chemin.stat().st_size
        lignes = chemin.read_text(encoding="utf-8").splitlines()
        evenements = len(lignes)
        t_v0 = time.perf_counter()
        verif = b.verifier_journal()
        t_verification = time.perf_counter() - t_v0
        t_r0 = time.perf_counter()
        b2 = BoucleVerification(journal_path=chemin)
        t_redemarrage = time.perf_counter() - t_r0
        verif2 = b2.verifier_journal()
        rejeu_avant = b.verifier_rejeu()
        rejeu_apres = b2.verifier_rejeu()
        rejouer_avant = b.rejouer()
        rejouer_apres = b2.rejouer()
        redemarrage_ok = bool(
            verif2["ok"]
            and b2.auditer()["evenements"] == b.auditer()["evenements"]
            and b2.auditer()["empreinte"] == b.auditer()["empreinte"]
            and rejeu_avant["identique"] and rejeu_apres["identique"]
            and rejeu_avant["empreinte_originale"]
            == rejeu_apres["empreinte_originale"]
            and rejeu_avant["empreinte_rejeu"]
            == rejeu_apres["empreinte_rejeu"]
            and rejouer_avant["empreinte"] == rejouer_apres["empreinte"]
            and rejouer_avant["empreinte_resultats"]
            == rejouer_apres["empreinte_resultats"])

        def ecrire(nom: str, contenu: str) -> pathlib.Path:
            pth = tmp_p / nom
            pth.write_text(contenu, encoding="utf-8")
            try:
                os.chmod(pth, 0o600)
            except OSError:
                pass
            return pth

        records = [json.loads(l) for l in lignes]
        rec_mod = copy.deepcopy(records)
        r0 = dict(rec_mod[0].get("resultat") or {})
        r0["ok"] = not bool(r0.get("ok"))
        rec_mod[0]["resultat"] = r0
        txt_mod = "\n".join(
            json.dumps(r, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")) for r in rec_mod) + "\n"
        mid = max(0, min(evenements - 1, evenements // 2))
        txt_sup = "\n".join(l for i, l in enumerate(lignes) if i != mid) + "\n"
        txt_ins = "\n".join(lignes[:mid] + [lignes[mid]] + lignes[mid:]) + "\n"
        perm = list(lignes)
        if len(perm) >= 3:
            perm[1], perm[2] = perm[2], perm[1]
        txt_reor = "\n".join(perm) + "\n"
        txt_cor = ("\n".join(lignes[:mid] + ["{ceci n'est pas du json"]
                             + lignes[mid:]) + "\n")
        cas = [
            ("MODIFICATION", ecrire("mod.jsonl", txt_mod), "AUDIT_ALTERE"),
            ("SUPPRESSION", ecrire("sup.jsonl", txt_sup), "AUDIT_ALTERE"),
            ("INSERTION", ecrire("ins.jsonl", txt_ins), "AUDIT_ALTERE"),
            ("REORDONNANCEMENT", ecrire("reor.jsonl", txt_reor),
             "AUDIT_ALTERE"),
            ("CORRUPTION", ecrire("cor.jsonl", txt_cor), "AUDIT_ILLISIBLE"),
            ("VIDE", ecrire("vide.jsonl", ""), "AUDIT_VIDE"),
        ]
        controles: dict[str, bool] = {}
        for nom, pth, code_att in cas:
            r = verifier_journal(pth)
            refus = r.get("refus") or {}
            controles[nom] = bool(r.get("ok") is False
                                  and refus.get("code") == code_att)
        r_abs = verifier_journal(tmp_p / "absent.jsonl")
        controles["ABSENT"] = bool(
            r_abs.get("ok") is False
            and (r_abs.get("refus") or {}).get("code") == "AUDIT_ABSENT")
        chemin_remp = tmp_p / "remp.jsonl"
        b_remp = BoucleVerification(journal_path=chemin_remp)
        b_remp.proposer("jouer case:0", "commande-console")
        r_remp = b_remp.verifier_journal(empreinte_attendue=verif["tete"])
        controles["REMPLACEMENT_ANCRE"] = bool(
            r_remp.get("ok") is False
            and (r_remp.get("refus") or {}).get("cause")
            == "ANCRAGE_INVALIDE")
        jetons: set[str] = set()

        def collecter(obj: Any) -> None:
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if k == "jeton" and isinstance(v, str):
                        jetons.add(v)
                    collecter(v)
            elif isinstance(obj, list):
                for v in obj:
                    collecter(v)

        collecter(b.auditer()["journal"])
        texte = chemin.read_text(encoding="utf-8")
        controles["AUCUN_JETON"] = bool(
            jetons and all(j not in texte for j in jetons)
            and not any(_contient_secret(r) for r in records))

        # --- scénario HMAC-SHA256 + ancre externe ---
        sous = tmp_p / "hmac"
        sous.mkdir()
        chemin_h = sous / "audit.jsonl"
        ancre_h = sous / "ancre.json"
        cle_h = os.urandom(24).hex()
        t_h0 = time.perf_counter()
        bh = BoucleVerification(journal_path=chemin_h, audit_key=cle_h,
                                ancre_path=ancre_h)
        premier_h = None
        for spec in specs:
            surf = A._surfaces(spec)["commande-console"]
            p_h = bh.proposer(surf, "commande-console")
            v_h = bh.qualifier(p_h, _requires(spec))
            r_h = bh.executer(v_h, _etat_pour(spec), _contexte_pour(spec))
            if premier_h is None and r_h.get("execution_id"):
                premier_h = r_h["execution_id"]
        if premier_h is not None:
            bh.annuler(premier_h)
        t_hmac_ecriture = time.perf_counter() - t_h0
        mode_h = stat.S_IMODE(chemin_h.stat().st_mode)
        mode_a = stat.S_IMODE(ancre_h.stat().st_mode)
        octets_h = chemin_h.stat().st_size
        octets_a = ancre_h.stat().st_size
        lignes_h = chemin_h.read_text(encoding="utf-8").splitlines()
        evenements_h = len(lignes_h)
        t_hv0 = time.perf_counter()
        verif_h = verifier_journal(chemin_h, cle=cle_h, ancre_path=ancre_h)
        t_hmac_verif = time.perf_counter() - t_hv0
        ancre_json = json.loads(ancre_h.read_text(encoding="utf-8"))
        recs_h = [json.loads(l) for l in lignes_h]
        prev_h = GENESIS
        hmac_ok = bool(recs_h) and all("hmac" in r for r in recs_h)
        for rec in recs_h:
            sans_hmac = {k: v for k, v in rec.items() if k != "hmac"}
            if rec.get("hmac") != _hmac_chaine(cle_h.encode("utf-8"),
                                               prev_h, sans_hmac):
                hmac_ok = False
                break
            prev_h = rec.get("hash")
        ct_h: dict[str, bool] = {}
        ct_h["HMAC_ECRIT"] = bool(hmac_ok)
        ct_h["HMAC_VERIFIE"] = bool(verif_h.get("ok")
                                    and verif_h.get("tete") == prev_h)
        texte_h = chemin_h.read_text(encoding="utf-8")
        ancre_texte_h = ancre_h.read_text(encoding="utf-8")
        ct_h["CLE_HORS_JOURNAL"] = bool(
            cle_h not in texte_h and cle_h not in ancre_texte_h
            and cle_h not in json.dumps(verif_h, ensure_ascii=False)
            and cle_h not in json.dumps(bh.auditer(), ensure_ascii=False))
        r_mv = verifier_journal(chemin_h, cle="mauvaise-cle",
                                ancre_path=ancre_h)
        ct_h["HMAC_MAUVAISE_CLE"] = bool(
            not r_mv["ok"]
            and (r_mv.get("refus") or {}).get("code") == "AUDIT_HMAC_INVALIDE")
        env_sauve = os.environ.pop(ENV_AUDIT_KEY, None)
        try:
            r_abs_cle = verifier_journal(chemin_h, ancre_path=ancre_h)
        finally:
            if env_sauve is not None:
                os.environ[ENV_AUDIT_KEY] = env_sauve
        ct_h["HMAC_CLE_ABSENTE"] = bool(
            not r_abs_cle["ok"]
            and (r_abs_cle.get("refus") or {}).get("code")
            == "AUDIT_CLE_INVALIDE")
        recs_h_mod = copy.deepcopy(recs_h)
        r0h = dict(recs_h_mod[0].get("resultat") or {})
        r0h["ok"] = not bool(r0h.get("ok"))
        recs_h_mod[0]["resultat"] = r0h
        recs_h_mod[0]["hash"] = _hash_chaine(
            recs_h_mod[0]["prev_hash"], _payload_chaine(recs_h_mod[0]))
        p_h_mod = ecrire("hmac_mod.jsonl",
                         "\n".join(_canon_ann(r) for r in recs_h_mod) + "\n")
        r_hmod = verifier_journal(p_h_mod, cle=cle_h)
        ct_h["HMAC_ALTERATION"] = bool(
            not r_hmod["ok"]
            and (r_hmod.get("refus") or {}).get("code")
            == "AUDIT_HMAC_INVALIDE")
        ct_h["ANCRE_ECRITE"] = bool(
            ancre_json.get("schema") == SCHEMA_ANCRE
            and ancre_json.get("tete") == verif_h.get("tete")
            and ancre_json.get("evenements") == evenements_h
            and ancre_json.get("mode") == "hmac"
            and mode_a == 0o600)
        ct_h["ANCRE_VERIFIEE"] = bool(verif_h.get("ok")
                                      and ancre_json.get("tete") == prev_h)
        ancre_mod = copy.deepcopy(ancre_json)
        ancre_mod["tete"] = "0" * 64
        p_anc_mod = ecrire("ancre_mod.json", _canon_ann(ancre_mod) + "\n")
        r_anc_mod = verifier_journal(chemin_h, cle=cle_h,
                                     ancre_path=p_anc_mod)
        ct_h["ANCRE_ALTEREE"] = bool(
            not r_anc_mod["ok"]
            and (r_anc_mod.get("refus") or {}).get("cause")
            == "ANCRE_DIVERGENTE")
        r_anc_abs = verifier_journal(chemin_h, cle=cle_h,
                                     ancre_path=sous / "ancre_absente.json")
        ct_h["ANCRE_ABSENTE"] = bool(
            not r_anc_abs["ok"]
            and (r_anc_abs.get("refus") or {}).get("code") == "ANCRE_INVALIDE"
            and (r_anc_abs.get("refus") or {}).get("cause")
            == "ANCRE_ABSENTE")
        chemin_h2 = sous / "remplacement.jsonl"
        b_remp_h = BoucleVerification(journal_path=chemin_h2, audit_key=cle_h)
        b_remp_h.proposer("jouer case:0", "commande-console")
        r_remp_h = verifier_journal(chemin_h2, cle=cle_h, ancre_path=ancre_h)
        ct_h["REMPLACEMENT_COMPLET_ANCRE"] = bool(
            not r_remp_h["ok"]
            and (r_remp_h.get("refus") or {}).get("cause")
            == "ANCRE_DIVERGENTE")
        t_hr0 = time.perf_counter()
        bh2 = BoucleVerification(journal_path=chemin_h, audit_key=cle_h,
                                 ancre_path=ancre_h)
        t_redemarrage_h = time.perf_counter() - t_hr0
        rejeu_av_h = bh.verifier_rejeu()
        rejeu_ap_h = bh2.verifier_rejeu()
        bh2.proposer("jouer case:1", "commande-console")
        verif_h2 = bh2.verifier_journal()
        ancre_h2 = json.loads(ancre_h.read_text(encoding="utf-8"))
        ct_h["ANCRE_REDEMARRAGE"] = bool(
            verif_h.get("ok") and rejeu_av_h["identique"]
            and rejeu_ap_h["identique"]
            and rejeu_av_h["empreinte_rejeu"]
            == rejeu_ap_h["empreinte_rejeu"]
            and verif_h2.get("ok")
            and verif_h2.get("evenements") == evenements_h + 1
            and ancre_h2.get("tete") == verif_h2.get("tete")
            and ancre_h2.get("evenements") == verif_h2.get("evenements"))
        # --- scenario signature Ed25519 + rotation de cle ---
        sous_s = tmp_p / "signature"
        sous_s.mkdir()
        chemin_s = sous_s / "audit.jsonl"
        ancre_s = sous_s / "ancre.json"
        cle1 = Ed25519PrivateKey.generate()
        pub1 = cle1.public_key()
        id1 = _empreinte_publique(pub1)
        cle2 = Ed25519PrivateKey.generate()
        pub2 = cle2.public_key()
        id2 = _empreinte_publique(pub2)
        cle3 = Ed25519PrivateKey.generate()
        pub3 = cle3.public_key()
        cle_hmac_s = os.urandom(16).hex()
        t_s0 = time.perf_counter()
        bs = BoucleVerification(journal_path=chemin_s, audit_key=cle_hmac_s,
                                ancre_path=ancre_s,
                                signature_cle_privee=cle1)
        for spec in specs:
            surf = A._surfaces(spec)["commande-console"]
            ps = bs.proposer(surf, "commande-console")
            vs = bs.qualifier(ps, _requires(spec))
            rs = bs.executer(vs, _etat_pour(spec), _contexte_pour(spec))
        old_texte_s = chemin_s.read_text(encoding="utf-8")
        old_ancre_s = ancre_s.read_text(encoding="utf-8")
        p_old_s = ecrire("signature_avant_rotation.jsonl", old_texte_s)
        p_old_ancre_s = ecrire("ancre_avant_rotation.json",
                               old_ancre_s)
        verif_s_av = verifier_journal(p_old_s, cle=cle_hmac_s,
                                      ancre_path=p_old_ancre_s,
                                      signature_cle_publique=pub1)
        n_avant_s = len(old_texte_s.splitlines())
        rot_s = bs.rotation_cle(cle2, id2)
        bs.proposer("jouer case:1", "commande-console")
        n_total_s = len(chemin_s.read_text(encoding="utf-8").splitlines())
        verif_s = verifier_journal(
            chemin_s, cle=cle_hmac_s, ancre_path=ancre_s,
            signature_cles_publiques={id1: pub1, id2: pub2})
        t_sig_total = time.perf_counter() - t_s0
        lignes_s = chemin_s.read_text(encoding="utf-8").splitlines()
        recs_s = [json.loads(l) for l in lignes_s]
        sig_ok = True
        for rec in recs_s:
            try:
                sig_bytes = base64.b64decode(
                    rec.get("signature", "").encode("ascii"), validate=True)
            except Exception:  # noqa: BLE001
                sig_ok = False
                break
            if len(sig_bytes) != 64 or not rec.get("key_id"):
                sig_ok = False
                break
        ct_s: dict[str, bool] = {}
        ct_s["SIG_ECRIT"] = bool(sig_ok and recs_s
                                 and recs_s[0].get("key_id") == id1
                                 and recs_s[-1].get("key_id") == id2
                                 and all(r.get("key_id") in (id1, id2)
                                         for r in recs_s))
        ct_s["SIG_VERIFIE"] = bool(verif_s.get("ok")
                                   and verif_s.get("tete") == recs_s[-1]["hash"])
        ct_s["ANCIENNE_CLE_VERIFIABLE"] = bool(
            verif_s_av.get("ok") and n_avant_s == len(lignes_old := old_texte_s.splitlines())
            and [r.get("key_id") for r in
                 (json.loads(l) for l in lignes_old)] == [id1] * n_avant_s)
        ct_s["ROTATION_NOUVELLE_CLE"] = bool(
            rot_s.get("ok") and rot_s.get("key_id") == id2
            and rot_s.get("ancien_key_id") == id1
            and recs_s[-1].get("key_id") == id2
            and _verifier_signature_ed25519(pub2, recs_s[-1]["prev_hash"],
                                            recs_s[-1]["hash"],
                                            recs_s[-1]["signature"]))
        r_s_inconnue = verifier_journal(
            chemin_s, cle=cle_hmac_s, ancre_path=ancre_s,
            signature_cles_publiques={id1: pub1})
        ct_s["ROTATION_CLE_INCONNUE"] = bool(
            not r_s_inconnue["ok"]
            and (r_s_inconnue.get("refus") or {}).get("code")
            == "AUDIT_CLE_ROTATION"
            and (r_s_inconnue.get("refus") or {}).get("cause")
            == "CLE_INCONNUE")
        env_s2 = os.environ.pop(ENV_AUDIT_KEY, None)
        try:
            r_s_abs = verifier_journal(chemin_s, cle=cle_hmac_s,
                                       ancre_path=ancre_s)
        finally:
            if env_s2 is not None:
                os.environ[ENV_AUDIT_KEY] = env_s2
        ct_s["CLE_PUBLIQUE_ABSENTE"] = bool(
            not r_s_abs["ok"]
            and (r_s_abs.get("refus") or {}).get("code")
            == "AUDIT_CLE_INVALIDE"
            and (r_s_abs.get("refus") or {}).get("cause")
            == "CLE_PUBLIQUE_ABSENTE")
        r_s_mauvaise = verifier_journal(
            chemin_s, cle=cle_hmac_s, ancre_path=ancre_s,
            signature_cle_publique=pub3)
        ct_s["SIG_MAUVAISE_CLE_PUBLIQUE"] = bool(
            not r_s_mauvaise["ok"]
            and (r_s_mauvaise.get("refus") or {}).get("code")
            == "AUDIT_CLE_ROTATION")
        r_s_sig_inv = verifier_journal(
            chemin_s, cle=cle_hmac_s, ancre_path=ancre_s,
            signature_cles_publiques={id1: pub1, id2: pub3})
        ct_s["SIG_INVALIDE_MAUVAISE_CLE"] = bool(
            not r_s_sig_inv["ok"]
            and (r_s_sig_inv.get("refus") or {}).get("code")
            == "AUDIT_SIGNATURE_INVALIDE"
            and (r_s_sig_inv.get("refus") or {}).get("cause")
            == "SIGNATURE_INVALIDE")
        recs_s_mod = copy.deepcopy(recs_s)
        r0s = dict(recs_s_mod[0].get("resultat") or {})
        r0s["ok"] = not bool(r0s.get("ok"))
        recs_s_mod[0]["resultat"] = r0s
        recs_s_mod[0]["hash"] = _hash_chaine(
            recs_s_mod[0]["prev_hash"], _payload_chaine(recs_s_mod[0]))
        recs_s_mod[0]["hmac"] = _hmac_chaine(
            cle_hmac_s.encode("utf-8"), recs_s_mod[0]["prev_hash"],
            {k: v for k, v in recs_s_mod[0].items() if k != "hmac"})
        p_s_mod = ecrire("signature_alteree.jsonl",
                         "\n".join(_canon_ann(r) for r in recs_s_mod) + "\n")
        r_s_alt = verifier_journal(
            p_s_mod, cle=cle_hmac_s,
            signature_cles_publiques={id1: pub1, id2: pub2})
        ct_s["SIG_ALTERATION"] = bool(
            not r_s_alt["ok"]
            and (r_s_alt.get("refus") or {}).get("code")
            == "AUDIT_SIGNATURE_INVALIDE"
            and (r_s_alt.get("refus") or {}).get("cause")
            == "SIGNATURE_INVALIDE")
        ct_s["HMAC_ANCRE_COMPATIBLES"] = bool(
            verif_s.get("ok")
            and json.loads(ancre_s.read_text(encoding="utf-8")).get("tete")
            == verif_s.get("tete"))
        priv1_pem = cle1.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption()).decode("utf-8")
        priv2_pem = cle2.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption()).decode("utf-8")
        texte_s = chemin_s.read_text(encoding="utf-8")
        ct_s["CLE_PRIVEE_HORS_JOURNAL_RAPPORT"] = bool(
            priv1_pem not in texte_s and priv2_pem not in texte_s
            and "PRIVATE KEY" not in texte_s
            and "PRIVATE KEY" not in old_ancre_s
            and priv1_pem not in json.dumps(verif_s, ensure_ascii=False)
            and priv2_pem not in json.dumps(verif_s, ensure_ascii=False)
            and priv1_pem not in json.dumps(rot_s, ensure_ascii=False)
            and priv2_pem not in json.dumps(rot_s, ensure_ascii=False)
            and priv1_pem not in json.dumps(bs.auditer(), ensure_ascii=False)
            and priv2_pem not in json.dumps(bs.auditer(), ensure_ascii=False))
        res["signature_rotation"] = {
            "schema": "drave.boucle.audit.signature_rotation", "version": 1,
            "format": {
                "algorithme": "Ed25519 (cryptography) sur prev_hash + '|' + hash",
                "champs": "signature (base64, 64 octets) + key_id (empreinte publique SHA-256 tronquee 16 hex)",
                "cles": "signature_cle_privee / signature_cle_publique (objet cryptography ou chemin PEM) ; signature_cles_publiques liste/dict/fichier JSON",
                "rotation": "rotation_cle(nouvelle_cle_privee, nouveau_key_id) ; anciens evenements verifiables avec l'ancienne cle publique",
                "secrets": "cle privee jamais ecrite dans journal, evenements, ancre ou rapport"},
            "chiffres": {
                "evenements_signes": n_total_s,
                "evenements_avant_rotation": n_avant_s,
                "evenements_apres_rotation": n_total_s - n_avant_s,
                "rotations": 1 if rot_s.get("ok") else 0,
                "cles_publiques_connues": len({id1, id2}),
                "verifications_signature": 7,
                "permissions_journal_octales":
                    oct(stat.S_IMODE(chemin_s.stat().st_mode)),
                "controles_justes": sum(1 for v in ct_s.values() if v),
                "controles_total": len(ct_s),
                "temps_total_s": round(t_sig_total, 4)},
            "controles_negatifs": ct_s,
            "ok": all(ct_s.values())}
        res["hmac_ancre"] = {
            "schema": "drave.boucle.audit.hmac_ancre", "version": 1,
            "format": {
                "hmac": "hmac = HMAC-SHA256(cle, prev_hash + '|' + canon(record sans hmac))",
                "cle": "audit_key/hmac_key (str|bytes), audit_key_path, ou DRAVE_AUDIT_HMAC_KEY",
                "ancre": "JSON 0600 ecrit atomiquement (temp+fsync+os.replace) : schema, version, tete, evenements, mode",
                "mise_a_jour": "a chaque evenement et sur demande ancrer()",
                "secrets": "cle HMAC jamais ecrite dans journal, evenements, ancre ou rapport"},
            "chiffres": {
                "evenements": evenements_h,
                "octets_journal": octets_h,
                "octets_moyen_evenement": round(octets_h / evenements_h, 1)
                if evenements_h else 0.0,
                "octets_ancre": octets_a,
                "ancre_evenements": ancre_json.get("evenements"),
                "ancre_mode": ancre_json.get("mode"),
                "permissions_journal_octales": oct(mode_h),
                "permissions_ancre_octales": oct(mode_a),
                "hmac_actif": bool(hmac_ok),
                "ancre_active": bool(ct_h["ANCRE_ECRITE"]),
                "rejeu_identique_avant_apres": bool(
                    rejeu_av_h["identique"] and rejeu_ap_h["identique"]
                    and rejeu_av_h["empreinte_rejeu"]
                    == rejeu_ap_h["empreinte_rejeu"]),
                "controles_justes": sum(1 for v in ct_h.values() if v),
                "controles_total": len(ct_h),
                "temps_ecriture_s": round(t_hmac_ecriture, 4),
                "temps_verification_s": round(t_hmac_verif, 4),
                "temps_redemarrage_s": round(t_redemarrage_h, 4),
                "temps_total_s": round(time.perf_counter() - t_h0, 4)},
            "controles_negatifs": ct_h,
            "ok": all(ct_h.values())}
        ok = bool(mode == 0o600 and verif["ok"] and redemarrage_ok
                  and all(controles.values()) and res["hmac_ancre"]["ok"]
                  and res["signature_rotation"]["ok"])
        res["ok"] = ok
        res["controles_negatifs"] = controles
        res["chiffres"] = {
            "evenements": evenements,
            "octets_journal": octets,
            "octets_moyen_evenement": round(octets / evenements, 1)
            if evenements else 0.0,
            "permissions_octales": oct(mode),
            "restart_ok": redemarrage_ok,
            "rejeu_identique_avant_apres": bool(
                rejeu_avant["identique"] and rejeu_apres["identique"]
                and rejeu_avant["empreinte_rejeu"]
                == rejeu_apres["empreinte_rejeu"]),
            "tempering_detectes": sum(
                1 for k, v in controles.items()
                if k != "AUCUN_JETON" and v),
            "tempering_total": sum(
                1 for k in controles if k != "AUCUN_JETON"),
            "temps_ecriture_s": round(t_ecriture, 4),
            "temps_verification_s": round(t_verification, 4),
            "temps_redemarrage_s": round(t_redemarrage, 4),
            "temps_total_s": round(time.perf_counter() - t0, 4)}
    return res


def mesurer() -> dict:
    t0 = time.perf_counter()
    actions = A._actions_mesure()
    stats, totaux = _parcours_surfaces()
    controles = _controles_negatifs()
    audit_persistant = _mesure_audit_persistant()
    total = round(time.perf_counter() - t0, 4)
    refus_justes = sum(1 for v in controles.values() if v)
    ok_global = bool(
        stats["qualifications_acceptees"] == 36
        and stats["executions_ok"] == 36
        and stats["effets_verifies"] == 36
        and stats["rejeu_identique"] == 3
        and stats["rejeu_altere_detecte"] == 3
        and stats["parite_surfaces"] == len(actions)
        and refus_justes == len(controles)
        and audit_persistant["ok"])
    return {
        "schema": "drave.mesure.boucle_verification", "version": 1, "ok": ok_global,
        "dispositif": {
            "module": "tools/interactions/boucle_verification.py",
            "executeur": "tools/interactions/executeur.py",
            "capacites": len(A.charger_capacites()), "actions_canoniques": len(actions),
            "surfaces": dict(SURFACES), "seuil_confiance": 0.5,
            "passes": ["proposer", "qualifier", "executer", "auditer", "rejouer",
                       "verifier_rejeu", "verifier_journal", "ancrer"],
            "cpu_only": True, "modele_natif_branche": False,
            "client_traduction": "client_faux deterministe (sans reseau)"},
        "chiffres": {
            "actions": totaux["actions"], "surfaces": totaux["surfaces"],
            "propositions": stats["propositions"],
            "qualifications_acceptees": stats["qualifications_acceptees"],
            "qualifications_refusees_parcours": stats["qualifications_refusees"],
            "executions_ok": stats["executions_ok"],
            "executions_refusees_parcours": stats["executions_refusees"],
            "effets_verifies": stats["effets_verifies"],
            "parite_surfaces": stats["parite_surfaces"],
            "parite_total": stats["parite_total"],
            "annulations_ok": stats["annulations_ok"], "annulations_total": 3,
            "rejeu_identique": stats["rejeu_identique"], "rejeu_total": 3,
            "rejeu_altere_detecte": stats["rejeu_altere_detecte"],
            "evenements_audit": stats["evenements_audit"],
            "refus_negatifs_justes": refus_justes,
            "refus_negatifs_total": len(controles),
            "evenements_journal_persistant":
                audit_persistant["chiffres"]["evenements"],
            "octets_journal_persistant":
                audit_persistant["chiffres"]["octets_journal"],
            "tempering_detectes":
                audit_persistant["chiffres"]["tempering_detectes"],
            "tempering_total":
                audit_persistant["chiffres"]["tempering_total"],
            "evenements_journal_hmac":
                audit_persistant["hmac_ancre"]["chiffres"]["evenements"],
            "octets_journal_hmac":
                audit_persistant["hmac_ancre"]["chiffres"]["octets_journal"],
            "octets_ancre":
                audit_persistant["hmac_ancre"]["chiffres"]["octets_ancre"],
            "hmac_actif":
                audit_persistant["hmac_ancre"]["chiffres"]["hmac_actif"],
            "ancre_active":
                audit_persistant["hmac_ancre"]["chiffres"]["ancre_active"],
            "hmac_ancre_controles_justes":
                audit_persistant["hmac_ancre"]["chiffres"]["controles_justes"],
            "hmac_ancre_controles_total":
                audit_persistant["hmac_ancre"]["chiffres"]["controles_total"],
            "temps_hmac_ancre_s":
                audit_persistant["hmac_ancre"]["chiffres"]["temps_total_s"],
            "evenements_journal_signe":
                audit_persistant["signature_rotation"]["chiffres"]
                ["evenements_signes"],
            "evenements_signes_avant_rotation":
                audit_persistant["signature_rotation"]["chiffres"]
                ["evenements_avant_rotation"],
            "evenements_signes_apres_rotation":
                audit_persistant["signature_rotation"]["chiffres"]
                ["evenements_apres_rotation"],
            "rotations_cle":
                audit_persistant["signature_rotation"]["chiffres"]["rotations"],
            "verifications_signature":
                audit_persistant["signature_rotation"]["chiffres"]
                ["verifications_signature"],
            "signature_rotation_controles_justes":
                audit_persistant["signature_rotation"]["chiffres"]
                ["controles_justes"],
            "signature_rotation_controles_total":
                audit_persistant["signature_rotation"]["chiffres"]
                ["controles_total"],
            "temps_signature_rotation_s":
                audit_persistant["signature_rotation"]["chiffres"]
                ["temps_total_s"],
            "temps_audit_persistant_s":
                audit_persistant["chiffres"]["temps_total_s"],
            "temps_s": total, "temps_par_surface_s": stats["temps_par_surface"]},
        "controles_negatifs": controles,
        "rejeu": {"identique": stats["rejeu_identique"] == 3,
                  "altere_detecte": stats["rejeu_altere_detecte"] == 3},
        "audit_persistant": audit_persistant,
        "limites": [
            "qualification symbolique (registre capacites + schema), pas une preuve formelle",
            "aucun modele natif reel n'est branche ici : proposeur neural factice deterministe",
            "signature asymetrique Ed25519 et rotation de cle disponibles ; la cle privee doit etre protegee hors ligne/HSM",
            "la cle HMAC doit etre protegee hors depot et hors du journal ; revocation/CRL de cles non geree",
            "securite locale 0600/flock uniquement ; sans ancre_path, mode chaine simple",
            "remplacement complet du journal detectable seulement si l'ancre externe est conservee hors journal",
            "client de traduction factice injecte, aucun appel reseau",
            "3 capacites / 12 actions / 3 surfaces seulement"],
        "ce_qui_pourrait_etre_faux": [
            "si le code appelant contourne BoucleVerification et appelle Executeur directement",
            "si un handler produit un effet non verifie independamment du handler lui-meme",
            "si l'empreinte de proposition omettait un champ modifiable apres qualification",
            "si le rejeu dependait d'un etat externe (horloge, alea, reseau) non journalise",
            "si la cle HMAC, la cle privee Ed25519 ou l'ancre externe sont stockees avec un acces ecriture partage",
            "si un attaquant reecrit toute la chaine et l'ancre sans que l'ancre soit conservee hors du fichier",
            "si une cle privee est compromise et non revoquee (pas de CRL/revocation)"]}


def porte() -> int:
    m = mesurer()
    erreurs: list[str] = []
    c = m["chiffres"]
    if c["qualifications_acceptees"] != 36 or c["executions_ok"] != 36:
        erreurs.append(f"parcours : {c['qualifications_acceptees']}/36 qualifiés, "
                       f"{c['executions_ok']}/36 exécutés")
    if not all(m["controles_negatifs"].values()):
        erreurs.append(f"contrôles négatifs : {m['controles_negatifs']}")
    if not m["rejeu"]["identique"] or not m["rejeu"]["altere_detecte"]:
        erreurs.append(f"rejeu : {m['rejeu']}")
    if not m["audit_persistant"]["ok"]:
        erreurs.append(f"audit persistant : {m['audit_persistant']['chiffres']} "
                       f"{m['audit_persistant']['controles_negatifs']}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte boucle vertе : {c['qualifications_acceptees']}/36 qualifiées, "
          f"{c['executions_ok']}/36 exécutées, {c['refus_negatifs_justes']}/"
          f"{c['refus_negatifs_total']} refus justes, rejeu identique, altéré détecté, "
          f"HMAC/ancre {c['hmac_ancre_controles_justes']}/"
          f"{c['hmac_ancre_controles_total']}, signature/rotation "
          f"{c['signature_rotation_controles_justes']}/"
          f"{c['signature_rotation_controles_total']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.mesure:
        m = mesurer()
        path = pathlib.Path(a.mesure)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        c = m["chiffres"]
        print(f"  boucle : {c['qualifications_acceptees']}/36 qualifiées, "
              f"{c['executions_ok']}/36 exécutées, {c['effets_verifies']}/36 effets vérifiés")
        print(f"  parité {c['parite_surfaces']}/{c['parite_total']}, rejeu "
              f"{c['rejeu_identique']}/3, altéré détecté {c['rejeu_altere_detecte']}/3")
        print(f"  refus négatifs {c['refus_negatifs_justes']}/"
              f"{c['refus_negatifs_total']}, temps {c['temps_s']}s")
        print(f"  écrit : {path}")
        return 0 if m["ok"] else 1
    if a.demo:
        b = BoucleVerification()
        p = b.proposer("jouer case:0", "console")
        v = b.qualifier(p, ["partie.jouer"])
        r = b.executer(v, _etat_pour({"domaine": "morpion"}), {})
        print(json.dumps({"proposition": _resume_proposition(p),
                          "qualification": _resume_qualification(v),
                          "execution": _resume_execution(r)}, ensure_ascii=False))
        return 0
    print("usage : --porte | --mesure JSON | --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
