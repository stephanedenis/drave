#!/usr/bin/env python3
"""comptes.py — I12 : comptes persistants, rôles, permissions et jetons hachés.

Magasin JSON **persistant et atomique** (écriture temporaire + `fsync` + `os.replace`,
mode `0600`) de comptes `{nom, role, permissions, actif, sel, empreinte_jeton, cree…}`.
Les jetons ne sont **jamais stockés en clair** : seul le dérivé PBKDF2-HMAC-SHA256
avec sel aléatoire est écrit, comparé avec `hmac.compare_digest`. Les listes et
messages de refus n'exposent ni jeton ni empreinte. Un fichier corrompu ou d'un
schéma inattendu est refusé (`COMPTES_ILLISIBLES`) et jamais réécrit.

Coût PBKDF2 configurable : `ITERATIONS` (défaut renforcé), `ComptesStore(iterations=...)`
ou environnement `DRAVE_PBKDF2_ITERATIONS` (entier > 0). Les comptes anciens
(`iterations` plus faible, ou champ absent = 10 000) restent vérifiables et sont
**mis à niveau à la rotation ou à la première authentification réussie** (nouveau sel,
nouvelle empreinte, `iterations` cible, réécriture atomique sous verrou `0600`).

Rôles prédéfinis : `admin`, `operateur`, `lecteur` ; un rôle personnalisé est
accepté avec ses permissions explicites. Refus nommés : `COMPTES_ILLISIBLES`,
`COMPTE_INCONNU`, `COMPTE_EXISTANT`, `JETON_INVALIDE`, `PARAMS_INVALIDE`,
`PERMISSION_REFUSEE`.

Contrat : [`docs/produit/interactions.md`](../../docs/produit/interactions.md) ;
fiche [`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).
"""
from __future__ import annotations

import fcntl
import hashlib
import hmac
import json
import math
import os
import pathlib
import re
import secrets
import sys
import threading
import time
from contextlib import contextmanager
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus  # noqa: E402

SCHEMA = "drave.comptes"
VERSION = 1
ALGORITHME = "pbkdf2_hmac_sha256"
# Défaut mesuré le 17/12 : 50 000 ≈ 27 ms/hachage (10 000 ≈ 5,6 ms ; 100 000 ≈ 53 ms
# mais 14,3 s pour les 3 suites comptes, trop proche de la cible de 15 s).
ITERATIONS = 50_000
ITERATIONS_HISTORIQUE = 10_000
ENV_ITERATIONS = "DRAVE_PBKDF2_ITERATIONS"
TAILLE_SEL = 16
ROLES: dict[str, tuple[str, ...]] = {
    "admin": ("admin", "lecture", "ecriture", "sessions"),
    "operateur": ("lecture", "ecriture", "sessions"),
    "lecteur": ("lecture",),
}
CODES_REFUS = frozenset({
    "COMPTES_ILLISIBLES", "COMPTE_INCONNU", "COMPTE_EXISTANT",
    "JETON_INVALIDE", "PERMISSION_REFUSEE", "PARAMS_INVALIDE",
})
RE_NOM = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


# --------------------------------------------------------------------------- hachage

def _hacher(jeton: str, sel: bytes, iterations: int) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256", jeton.encode("utf-8"), sel, int(iterations)).hex()


def _verifier_empreinte(jeton: str, sel_hex: str, empreinte_hex: str,
                        iterations: Any) -> bool:
    try:
        sel = bytes.fromhex(sel_hex)
        if not isinstance(iterations, int) or isinstance(iterations, bool):
            return False
        if iterations <= 0:
            return False
        attendu = _hacher(jeton, sel, iterations)
    except (ValueError, TypeError, OverflowError):
        return False
    return hmac.compare_digest(attendu, str(empreinte_hex))


# --------------------------------------------------------------------------- validation

def _resoudre_iterations(iterations: Any = None) -> int:
    """Priorité : argument explicite > `DRAVE_PBKDF2_ITERATIONS` > `ITERATIONS`."""
    if iterations is None:
        brut = os.environ.get(ENV_ITERATIONS)
        if brut is not None and brut.strip() != "":
            try:
                iterations = int(brut.strip())
            except ValueError as exc:
                raise Refus(
                    "PARAMS_INVALIDE",
                    f"{ENV_ITERATIONS} doit être un entier > 0") from exc
        else:
            return ITERATIONS
    if (not isinstance(iterations, int) or isinstance(iterations, bool)
            or iterations <= 0):
        raise Refus("PARAMS_INVALIDE", "iterations doit être un entier > 0")
    return iterations


def _valider_nom(nom: Any) -> str:
    if not isinstance(nom, str) or not RE_NOM.match(nom):
        raise Refus("PARAMS_INVALIDE",
                    "nom de compte invalide (1..64 caractères [A-Za-z0-9._-])")
    return nom


def _valider_role(role: Any) -> str:
    if not isinstance(role, str) or not role.strip() or len(role) > 64:
        raise Refus("PARAMS_INVALIDE", "rôle invalide")
    return role.strip()


def _normaliser_permissions(permissions: Any) -> list[str]:
    if (not isinstance(permissions, (list, tuple))
            or any(not isinstance(x, str) or not x.strip() for x in permissions)):
        raise Refus("PARAMS_INVALIDE",
                    "permissions : liste de chaînes non vides attendue")
    return sorted({x.strip() for x in permissions})


def _permissions_du_role(role: str) -> list[str]:
    return sorted(ROLES.get(role, ()))


def est_admin(identite: Any) -> bool:
    """Vrai si l'identité porte le rôle `admin` ou la permission `admin`."""
    if not isinstance(identite, dict):
        return False
    if identite.get("role") == "admin":
        return True
    perms = identite.get("permissions") or []
    return isinstance(perms, (list, tuple, set, frozenset)) and "admin" in perms


def exiger_admin(identite: Any) -> None:
    if not est_admin(identite):
        raise Refus("PERMISSION_REFUSEE", "permission administrateur requise")


def _public(rec: dict) -> dict:
    return {
        "nom": rec["nom"],
        "role": rec["role"],
        "permissions": list(rec["permissions"]),
        "actif": bool(rec["actif"]),
        "cree": rec["cree"],
        "modifie": rec["modifie"],
    }


def resultat_operation(operation: str, res: dict | None = None,
                       comptes: list | None = None) -> dict:
    """Résultat canonique d'une opération de comptes (`schema` `drave.comptes`)."""
    base: dict[str, Any] = {"schema": SCHEMA, "version": VERSION,
                            "operation": operation, "ok": True}
    if comptes is not None:
        base["comptes"] = comptes
        return base
    res = dict(res or {})
    jeton = res.pop("jeton", None)
    compte = res
    base.update(compte)
    base["compte"] = compte
    if jeton is not None:
        base["jeton"] = jeton
    return base


# --------------------------------------------------------------------------- magasin

class ComptesStore:
    """Magasin de comptes persisté en JSON atomique (mode 0600)."""

    def __init__(self, chemin: str | pathlib.Path | None = None,
                 horloge: Callable[[], float] | None = None,
                 iterations: int | None = None) -> None:
        self.chemin = pathlib.Path(chemin) if chemin else None
        self.horloge = horloge or time.time
        self.iterations = _resoudre_iterations(iterations)
        self._verrou = threading.RLock()
        self._memoire: list[dict] = []
        if self.chemin is not None and self.chemin.exists():
            # Valide le fichier dès l'ouverture (un fichier corrompu est refusé).
            self._charger()

    # -- verrou inter-processus + verrou mémoire ---------------------------
    @contextmanager
    def _verrou_fichier(self):
        if self.chemin is None:
            yield
            return
        try:
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            verrou = self.chemin.with_name(self.chemin.name + ".lock")
            fd = os.open(verrou, os.O_CREAT | os.O_RDWR, 0o600)
        except OSError as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        f"verrou des comptes impossible : {exc}") from exc
        try:
            try:
                os.fchmod(fd, 0o600)
            except OSError:
                pass
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            try:
                fcntl.flock(fd, fcntl.LOCK_UN)
            finally:
                os.close(fd)

    # -- lecture / validation du fichier -----------------------------------
    def _charger(self) -> list[dict]:
        if self.chemin is None:
            return [dict(r) for r in self._memoire]
        if not self.chemin.exists():
            return []
        try:
            data = json.loads(self.chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        f"fichier de comptes illisible : {exc}") from exc
        if (not isinstance(data, dict) or data.get("schema") != SCHEMA
                or data.get("version") != VERSION
                or not isinstance(data.get("comptes"), list)):
            raise Refus("COMPTES_ILLISIBLES", "format de comptes invalide")
        out: list[dict] = []
        vus: set[str] = set()
        try:
            for item in data["comptes"]:
                if not isinstance(item, dict):
                    raise ValueError("compte non objet")
                nom = item.get("nom")
                _valider_nom(nom)
                if nom in vus:
                    raise ValueError("nom de compte en double")
                vus.add(nom)
                role = _valider_role(item.get("role"))
                perms = item.get("permissions")
                if (not isinstance(perms, list)
                        or any(not isinstance(x, str) or not x for x in perms)):
                    raise ValueError("permissions invalides")
                actif = item.get("actif")
                if not isinstance(actif, bool):
                    raise ValueError("actif invalide")
                sel = item.get("sel")
                empreinte = item.get("empreinte_jeton")
                if not isinstance(sel, str) or not sel:
                    raise ValueError("sel invalide")
                bytes.fromhex(sel)
                if not isinstance(empreinte, str) or not empreinte:
                    raise ValueError("empreinte_jeton invalide")
                int(empreinte, 16)
                algo = item.get("algorithme", ALGORITHME)
                if algo != ALGORITHME:
                    raise ValueError("algorithme inconnu")
                # Champ absent (format historique) : ces comptes étaient hachés à 10 000.
                iterations = item.get("iterations", ITERATIONS_HISTORIQUE)
                if (not isinstance(iterations, int) or isinstance(iterations, bool)
                        or iterations <= 0):
                    raise ValueError("iterations invalides")
                cree = item.get("cree")
                modifie = item.get("modifie", cree)
                for nom_champ, valeur in (("cree", cree), ("modifie", modifie)):
                    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
                        raise ValueError(f"{nom_champ} non numérique")
                    if not math.isfinite(float(valeur)):
                        raise ValueError(f"{nom_champ} non fini")
                out.append({
                    "nom": nom, "role": role,
                    "permissions": sorted(set(perms)),
                    "actif": actif, "sel": sel,
                    "empreinte_jeton": empreinte,
                    "algorithme": algo, "iterations": iterations,
                    "cree": float(cree), "modifie": float(modifie),
                })
        except Refus as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        f"compte invalide dans le fichier : {exc.message}") from exc
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        f"compte invalide dans le fichier : {exc}") from exc
        return out

    def _sauver(self, recs: list[dict]) -> None:
        if self.chemin is None:
            self._memoire = [dict(r) for r in recs]
            return
        data = {"schema": SCHEMA, "version": VERSION,
                "comptes": sorted(recs, key=lambda r: r["nom"])}
        try:
            texte = json.dumps(data, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":"), allow_nan=False) + "\n"
        except (TypeError, ValueError, OverflowError) as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        "sérialisation des comptes impossible") from exc
        try:
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.chemin.with_name(
                self.chemin.name + f".tmp.{os.getpid()}.{threading.get_ident()}")
            fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            try:
                with os.fdopen(fd, "w", encoding="utf-8") as f:
                    f.write(texte)
                    f.flush()
                    os.fsync(f.fileno())
            except Exception:
                try:
                    os.unlink(tmp)
                except OSError:
                    pass
                raise
            os.chmod(tmp, 0o600)
            os.replace(tmp, self.chemin)
            try:
                dfd = os.open(str(self.chemin.parent), os.O_RDONLY)
                try:
                    os.fsync(dfd)
                finally:
                    os.close(dfd)
            except OSError:
                pass
        except OSError as exc:
            raise Refus("COMPTES_ILLISIBLES",
                        f"écriture des comptes impossible : {exc}") from exc

    # -- lecture publique --------------------------------------------------
    def lister(self) -> list[dict]:
        with self._verrou:
            recs = self._charger()
            return [_public(r) for r in sorted(recs, key=lambda r: r["nom"])]

    def obtenir(self, nom: str) -> dict:
        nom = _valider_nom(nom)
        with self._verrou:
            for rec in self._charger():
                if rec["nom"] == nom:
                    return _public(rec)
        raise Refus("COMPTE_INCONNU", f"compte inconnu : {nom}")

    # -- création ----------------------------------------------------------
    def creer(self, nom: str, role: str = "operateur",
              permissions: list[str] | None = None, actif: bool = True,
              jeton: str | None = None) -> dict:
        nom = _valider_nom(nom)
        role = _valider_role(role)
        if not isinstance(actif, bool):
            raise Refus("PARAMS_INVALIDE", "actif doit être un booléen")
        if permissions is None:
            perms = _permissions_du_role(role)
        else:
            perms = _normaliser_permissions(permissions)
        if jeton is not None and (not isinstance(jeton, str) or not jeton.strip()):
            raise Refus("JETON_INVALIDE", "jeton fourni invalide")
        with self._verrou, self._verrou_fichier():
            recs = self._charger()
            if any(r["nom"] == nom for r in recs):
                raise Refus("COMPTE_EXISTANT", f"compte déjà existant : {nom}")
            clair = jeton if jeton is not None else (
                "drave_" + secrets.token_urlsafe(32))
            sel = os.urandom(TAILLE_SEL)
            maintenant = float(self.horloge())
            rec = {
                "nom": nom, "role": role, "permissions": perms,
                "actif": actif,
                "sel": sel.hex(),
                "empreinte_jeton": _hacher(clair, sel, self.iterations),
                "algorithme": ALGORITHME, "iterations": self.iterations,
                "cree": maintenant, "modifie": maintenant,
            }
            recs.append(rec)
            self._sauver(recs)
            out = _public(rec)
            out["jeton"] = clair
            return out

    # -- mutation générique ------------------------------------------------
    def _modifier(self, nom: str, fn: Callable[[dict], dict | None]):
        nom = _valider_nom(nom)
        with self._verrou, self._verrou_fichier():
            recs = self._charger()
            cible = None
            for rec in recs:
                if rec["nom"] == nom:
                    cible = rec
                    break
            if cible is None:
                raise Refus("COMPTE_INCONNU", f"compte inconnu : {nom}")
            extra = fn(cible)
            cible["modifie"] = float(self.horloge())
            self._sauver(recs)
            out = _public(cible)
            if isinstance(extra, dict):
                out.update(extra)
            return out

    def revoquer(self, nom: str) -> dict:
        def _fn(rec: dict):
            rec["actif"] = False
            return None
        return self._modifier(nom, _fn)

    def reactiver(self, nom: str) -> dict:
        def _fn(rec: dict):
            rec["actif"] = True
            return None
        return self._modifier(nom, _fn)

    # -- rotation de jeton -------------------------------------------------
    def rotation(self, nom: str, jeton: str | None = None) -> dict:
        if jeton is not None and (not isinstance(jeton, str) or not jeton.strip()):
            raise Refus("JETON_INVALIDE", "jeton fourni invalide")

        def _fn(rec: dict):
            clair = jeton if jeton is not None else (
                "drave_" + secrets.token_urlsafe(32))
            sel = os.urandom(TAILLE_SEL)
            rec["sel"] = sel.hex()
            rec["empreinte_jeton"] = _hacher(clair, sel, self.iterations)
            rec["algorithme"] = ALGORITHME
            rec["iterations"] = self.iterations
            return {"jeton": clair}
        return self._modifier(nom, _fn)

    rotation_jeton = rotation
    changer_jeton = rotation

    # -- permissions / rôle ------------------------------------------------
    def permissions(self, nom: str, permissions: list[str] | None = None,
                    role: str | None = None) -> dict:
        if permissions is None and role is None:
            raise Refus("PARAMS_INVALIDE",
                        "permissions ou rôle requis pour une modification")
        role_val = _valider_role(role) if role is not None else None
        perms_val = (_normaliser_permissions(permissions)
                     if permissions is not None else None)

        def _fn(rec: dict):
            if role_val is not None:
                rec["role"] = role_val
            if perms_val is not None:
                rec["permissions"] = perms_val
            elif role_val is not None and role_val in ROLES:
                rec["permissions"] = _permissions_du_role(role_val)
            return None
        return self._modifier(nom, _fn)

    changer_permissions = permissions
    modifier_permissions = permissions

    # -- authentification --------------------------------------------------
    @staticmethod
    def _identite(rec: dict) -> dict:
        return {
            "nom": rec["nom"],
            "role": rec["role"],
            "permissions": list(rec["permissions"]),
            "actif": True,
        }

    def _mettre_a_niveau_authentifie(self, nom: str, jeton: str) -> dict:
        """Réécrit sel/empreinte/iterations d'un compte vérifié, sous verrou.

        Relit le fichier sous verrou : si le compte a été révoqué, supprimé ou son
        jeton changé entre-temps, l'authentification est refusée. Le clair n'est
        jamais écrit ; le fichier garde son mode `0600` (écriture atomique).
        """
        with self._verrou_fichier():
            recs = self._charger()
            cible = None
            for rec in recs:
                if rec["nom"] == nom:
                    cible = rec
                    break
            if cible is None:
                raise Refus("JETON_INVALIDE", "jeton inconnu")
            if not _verifier_empreinte(jeton, cible["sel"],
                                       cible["empreinte_jeton"],
                                       cible["iterations"]):
                raise Refus("JETON_INVALIDE", "jeton inconnu")
            if not cible["actif"]:
                raise Refus("JETON_INVALIDE",
                            "jeton invalide ou compte révoqué")
            if cible["iterations"] < self.iterations:
                sel = os.urandom(TAILLE_SEL)
                cible["sel"] = sel.hex()
                cible["empreinte_jeton"] = _hacher(jeton, sel, self.iterations)
                cible["algorithme"] = ALGORITHME
                cible["iterations"] = self.iterations
                cible["modifie"] = float(self.horloge())
                self._sauver(recs)
            return self._identite(cible)

    def authentifier(self, jeton: Any) -> dict:
        if not isinstance(jeton, str) or not jeton:
            raise Refus("JETON_INVALIDE", "jeton invalide")
        with self._verrou:
            recs = self._charger()
            for rec in sorted(recs, key=lambda r: r["nom"]):
                if _verifier_empreinte(jeton, rec["sel"], rec["empreinte_jeton"],
                                       rec["iterations"]):
                    if not rec["actif"]:
                        raise Refus("JETON_INVALIDE",
                                    "jeton invalide ou compte révoqué")
                    if rec["iterations"] < self.iterations:
                        return self._mettre_a_niveau_authentifie(
                            rec["nom"], jeton)
                    return self._identite(rec)
        raise Refus("JETON_INVALIDE", "jeton inconnu")

    def verifier_jeton(self, jeton: Any) -> bool:
        try:
            self.authentifier(jeton)
        except Refus as exc:
            if exc.code == "JETON_INVALIDE":
                return False
            raise
        return True


MagasinComptes = ComptesStore
