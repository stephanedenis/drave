#!/usr/bin/env python3
"""adaptateur_fuse.py — I12 : adaptateur **FUSE noyau** minimal en lecture seule.

Expose le socle sémantique comme une arborescence de fichiers/répertoires, avec
exactement la surface de :mod:`tools.interactions.adaptateur_fichiers` :

    /index.json
    /dictionnaire.json
    /objets/<sha256>/corps.json
    /objets/<sha256>/texte.txt
    /objets/<sha256>/annotation.json
    /objets/<sha256>/provenance.json

Les en-têtes `fuse3` ne sont **pas** installés dans cet environnement : le module
dialogue directement avec `libfuse3` via `ctypes`, en redéclarant localement
l'ABI minimale (`struct fuse_operations`, `struct stat` x86_64 glibc, signatures
des callbacks). Recherche portable : `DRAVE_LIBFUSE3` (chemin explicite
prioritaire et exclusif), puis `ctypes.util.find_library("fuse3")`, puis
candidats multi-chemins (`/usr/lib64`, `/usr/lib/x86_64-linux-gnu`, `/lib/...`,
`/usr/local/lib`, `libfuse3.so.4/.3`). `DRAVE_FUSERMOUNT` et `DRAVE_FUSE_DEV`
surchargent le helper de démontage et le périphérique FUSE. Le montage est fait par un sous-processus
`python3 -m tools.interactions.adaptateur_fuse --servir <export> <point>` lancé par
:func:`monter` ; le contenu servi est l'export déterministe produit par
`adaptateur_fichiers.exporter` (mêmes ids, empreintes et décodage), chargé en
mémoire et exposé en lecture seule (modes 0555/0444, mutations → `EROFS`).

Si le noyau/FUSE est indisponible, :func:`probe` le nomme `FUSE_INDISPONIBLE`
(prérequis absents) ou `FUSE_NON_SUPPORTE` (ABI/architecture/montage refusé) avec
une preuve textuelle ; :func:`monter` lève un :class:`Refus` nommé, sans jamais
laisser de processus ou de montage orphelin (`try/finally`, timeouts bornés).

Usage :
  python3 -m tools.interactions.adaptateur_fuse --probe
"""
from __future__ import annotations

import argparse
import ctypes
import ctypes.util
import errno
import json
import os
import pathlib
import platform
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.socle import Socle  # noqa: E402

SCHEMA = "drave.adaptateur.fuse"
VERSION = 1
FUSE_INDISPONIBLE = "FUSE_INDISPONIBLE"
FUSE_NON_SUPPORTE = "FUSE_NON_SUPPORTE"

#: Variables d'environnement de portabilité (priorité aux chemins explicites).
ENV_LIBFUSE3 = "DRAVE_LIBFUSE3"
ENV_FUSERMOUNT = "DRAVE_FUSERMOUNT"
ENV_FUSE_DEV = "DRAVE_FUSE_DEV"
DEV_FUSE_DEFAUT = "/dev/fuse"

#: SONAME et répertoires candidats (les en-têtes `fuse3` sont absents).
LIBFUSE_SONAMES = ("libfuse3.so.4", "libfuse3.so.3", "libfuse3.so")
LIBFUSE_REPERTOIRES = (
    "/usr/lib64",
    "/usr/lib/x86_64-linux-gnu",
    "/lib/x86_64-linux-gnu",
    "/lib64",
    "/usr/local/lib",
    "/usr/lib",
    "/lib",
)
#: Candidats de bibliothèque runtime : multi-chemins puis noms nus (ld.so).
LIBFUSE_CANDIDATS = tuple(
    f"{rep}/{nom}"
    for rep in LIBFUSE_REPERTOIRES
    for nom in LIBFUSE_SONAMES
) + LIBFUSE_SONAMES

#: Chemins d'export autorisés (mêmes que `adaptateur_fichiers`).
FICHIERS_OBJET = ("corps.json", "texte.txt", "annotation.json", "provenance.json")
FICHIERS_RACINE = ("index.json", "dictionnaire.json")

#: Codes errno Linux (négatifs attendus par FUSE).
_EPERM = errno.EPERM
_ENOENT = errno.ENOENT
_EIO = errno.EIO
_EISDIR = errno.EISDIR
_ENOTDIR = errno.ENOTDIR
_EINVAL = errno.EINVAL
_EROFS = errno.EROFS
_ENOSYS = errno.ENOSYS
_ERANGE = errno.ERANGE

_S_IFDIR = 0o040000
_S_IFREG = 0o100000
_MODE_DIR = _S_IFDIR | 0o555
_MODE_FILE = _S_IFREG | 0o444


# --------------------------------------------------------------------------- sonde

def _candidats_libfuse(explicite: str | None = None) -> tuple[list[str], str, str | None]:
    """Construit les candidats libfuse3 : explicite > env > find_library > multi-chemins.

    Rend `(candidats, source, erreur_config)`. Un chemin explicite (argument ou
    `DRAVE_LIBFUSE3`) est **prioritaire et exclusif** : s'il est invalide, on ne
    retombe pas silencieusement sur une autre bibliothèque, on refuse nommément.
    """
    if explicite is not None:
        if not str(explicite).strip():
            return [], "argument libfuse", "argument libfuse vide"
        return [str(explicite)], "argument libfuse", None
    if ENV_LIBFUSE3 in os.environ:
        val = os.environ.get(ENV_LIBFUSE3, "")
        if not val.strip():
            return [], f"env {ENV_LIBFUSE3}", f"{ENV_LIBFUSE3} vide (chemin explicite attendu)"
        return [val], f"env {ENV_LIBFUSE3}", None
    candidats: list[str] = []
    source = "candidats multi-chemins"
    try:
        trouve = ctypes.util.find_library("fuse3")
    except Exception as exc:  # pragma: no cover - find_library ne lève pas en général
        trouve = None
        source = f"find_library en échec ({exc})"
    if trouve:
        candidats.append(trouve)
        source = f"ctypes.util.find_library('fuse3')={trouve} + multi-chemins"
    for c in LIBFUSE_CANDIDATS:
        if c not in candidats:
            candidats.append(c)
    return candidats, source, None


def _chemin_libfuse(candidat: str | None = None) -> tuple[str | None, str, list[dict]]:
    """Cherche une libfuse3 chargeable ; rend (chemin, preuve, chemins testés)."""
    candidats, source, err_config = _candidats_libfuse(candidat)
    chemins_testes: list[dict] = []
    if err_config:
        return None, f"libfuse3 non chargée : {err_config}", chemins_testes
    erreurs: list[str] = []
    for c in candidats:
        entree = {"candidat": c, "ok": False, "erreur": None}
        if os.path.sep in c and not os.path.exists(c):
            entree["erreur"] = "absent"
            chemins_testes.append(entree)
            erreurs.append(f"{c}: absent")
            continue
        try:
            ctypes.CDLL(c)
        except OSError as exc:
            entree["erreur"] = str(exc)
            chemins_testes.append(entree)
            erreurs.append(f"{c}: {exc}")
            continue
        entree["ok"] = True
        chemins_testes.append(entree)
        preuve = f"libfuse3 chargée : {c} (source : {source})"
        return c, preuve, chemins_testes
    preuve = (
        "libfuse3 introuvable ou non chargeable "
        f"(source : {source} ; " + "; ".join(erreurs) + ")"
    )
    return None, preuve, chemins_testes


def _version_libfuse(chemin: str | None) -> str | None:
    """Lit la version de libfuse3 (symbole `fuse_version`, sinon nom réel)."""
    if not chemin:
        return None
    try:
        lib = ctypes.CDLL(chemin)
        fn = getattr(lib, "fuse_version", None)
        if fn is not None:
            fn.argtypes = []
            fn.restype = ctypes.c_int
            v = int(fn())
            if v > 0:
                if v >= 10000:  # FUSE_MAKE_VERSION maj*10000 + min*100 + patch
                    majeur, reste = divmod(v, 10000)
                    mineur, correctif = divmod(reste, 100)
                    return f"{majeur}.{mineur}.{correctif}"
                majeur, mineur = divmod(v, 100)  # libfuse3 : maj*100 + min
                return f"{majeur}.{mineur}"
    except Exception:
        pass
    try:
        base = os.path.basename(os.path.realpath(chemin))
        m = re.search(r"libfuse3\.so\.(\d+(?:\.\d+)*)", base)
        if m:
            return m.group(1)
    except Exception:
        pass
    return None


def _chemin_dev_fuse() -> tuple[str, str | None]:
    """Chemin de /dev/fuse (`DRAVE_FUSE_DEV` prioritaire) ; erreur de config."""
    if ENV_FUSE_DEV in os.environ:
        val = os.environ.get(ENV_FUSE_DEV, "")
        if not val.strip():
            return "", f"{ENV_FUSE_DEV} vide (chemin de périphérique attendu)"
        return val, None
    return DEV_FUSE_DEFAUT, None


def _trouver_fusermount() -> tuple[str | None, str]:
    """Trouve fusermount3/fusermount (`DRAVE_FUSERMOUNT` prioritaire) ; preuve."""
    if ENV_FUSERMOUNT in os.environ:
        val = os.environ.get(ENV_FUSERMOUNT, "")
        if not val.strip():
            return None, f"{ENV_FUSERMOUNT} vide (chemin explicite attendu)"
        if not os.path.exists(val):
            return None, f"{ENV_FUSERMOUNT}={val}: absent"
        if not os.access(val, os.X_OK):
            return None, f"{ENV_FUSERMOUNT}={val}: non exécutable"
        return val, f"{ENV_FUSERMOUNT}={val}"
    for nom in ("fusermount3", "fusermount"):
        p = shutil.which(nom)
        if p:
            return p, f"which({nom})={p}"
    return None, "fusermount3/fusermount absents du PATH"


def probe(libfuse: str | None = None) -> dict:
    """Sonde l'environnement FUSE sans monter et sans bloquer.

    Rend un dictionnaire avec `disponible`, `code` (`None`,
    `FUSE_INDISPONIBLE` ou `FUSE_NON_SUPPORTE`), `preuve`, et le diagnostic
    détaillé : `os`, `machine`, `libfuse`, `libfuse_version`, `dev_fuse`,
    `dev_fuse_chemin`, `acces_dev_fuse`, `fusermount`, `chemins_testes`.
    """
    machine = platform.machine()
    os_nom = f"{platform.system()} {platform.release()}".strip()
    lib, preuve_lib, chemins_testes = _chemin_libfuse(libfuse)
    version = _version_libfuse(lib)
    fusermount, preuve_fusermount = _trouver_fusermount()
    dev_chemin, err_dev = _chemin_dev_fuse()
    dev_fuse = bool(dev_chemin) and os.path.exists(dev_chemin)
    acces_dev = False
    if err_dev:
        preuve_dev = f"dev FUSE invalide : {err_dev}"
    elif not dev_fuse:
        preuve_dev = f"{dev_chemin} absent"
    else:
        try:
            fd = os.open(dev_chemin, os.O_RDWR | os.O_CLOEXEC)
            os.close(fd)
            acces_dev = True
            preuve_dev = f"{dev_chemin} ouvrable en O_RDWR"
        except OSError as exc:
            preuve_dev = f"{dev_chemin} non ouvrable : {exc}"

    preuves = [
        preuve_lib,
        preuve_dev,
        f"fusermount : {fusermount or 'absent'} ({preuve_fusermount})",
        f"os : {os_nom}",
        f"architecture : {machine}",
    ]
    diagnostic = {
        "schema": SCHEMA, "version": VERSION,
        "os": os_nom, "machine": machine,
        "libfuse": lib, "libfuse_version": version,
        "dev_fuse": dev_fuse, "dev_fuse_chemin": dev_chemin,
        "acces_dev_fuse": acces_dev,
        "fusermount": fusermount,
        "chemins_testes": chemins_testes,
    }
    if machine != "x86_64":
        return {
            **diagnostic, "disponible": False, "code": FUSE_NON_SUPPORTE,
            "preuve": " ; ".join(preuves + [
                f"ABI struct stat non fournie pour l'architecture {machine} "
                "(seulement Linux x86_64 glibc)"]),
        }
    if lib is None or not dev_fuse or not acces_dev or fusermount is None:
        return {
            **diagnostic, "disponible": False, "code": FUSE_INDISPONIBLE,
            "preuve": " ; ".join(preuves),
        }
    return {
        **diagnostic, "disponible": True, "code": None,
        "preuve": " ; ".join(preuves),
    }


# --------------------------------------------------------------------------- ABI ctypes

class _Timespec(ctypes.Structure):
    _fields_ = [("tv_sec", ctypes.c_long), ("tv_nsec", ctypes.c_long)]


class _Stat(ctypes.Structure):
    """`struct stat` de la glibc Linux x86_64 (144 octets)."""
    _fields_ = [
        ("st_dev", ctypes.c_ulong), ("st_ino", ctypes.c_ulong),
        ("st_nlink", ctypes.c_ulong), ("st_mode", ctypes.c_uint),
        ("st_uid", ctypes.c_uint), ("st_gid", ctypes.c_uint),
        ("__pad0", ctypes.c_int), ("st_rdev", ctypes.c_ulong),
        ("st_size", ctypes.c_long), ("st_blksize", ctypes.c_long),
        ("st_blocks", ctypes.c_long), ("st_atim", _Timespec),
        ("st_mtim", _Timespec), ("st_ctim", _Timespec),
        ("__reserved", ctypes.c_long * 3),
    ]


_CB_GETATTR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_void_p)
_CB_PATH = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p)
_CB_READLINK = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t)
_CB_PATH2 = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_char_p)
_CB_MKNOD = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint, ctypes.c_ulong)
_CB_PATH_MODE = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
_CB_RENAME = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint)
_CB_CHMOD = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint, ctypes.c_void_p)
_CB_CHOWN = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint, ctypes.c_uint, ctypes.c_void_p)
_CB_TRUNCATE = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_long, ctypes.c_void_p)
_CB_OPEN = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p)
_CB_READ = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p,
                            ctypes.c_size_t, ctypes.c_long, ctypes.c_void_p)
_CB_WRITE = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p,
                             ctypes.c_size_t, ctypes.c_long, ctypes.c_void_p)
_CB_FLUSH = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p)
_CB_FSYNC = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_void_p)
_CB_SETXATTR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_char_p,
                                ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int)
_CB_GETXATTR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_char_p,
                                ctypes.c_void_p, ctypes.c_size_t)
_CB_LISTXATTR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t)
_CB_REMOVEXATTR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_char_p)
_CB_FILLER = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_char_p,
                              ctypes.c_void_p, ctypes.c_long, ctypes.c_int)
_CB_READDIR = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_void_p,
                               ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p, ctypes.c_int)
_CB_ACCESS = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_int)
_CB_CREATE = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_char_p, ctypes.c_uint, ctypes.c_void_p)

#: Ordre ABI de `struct fuse_operations` (fuse3, jusqu'à `lseek` inclus).
_INDEX = {
    "getattr": 0, "readlink": 1, "mknod": 2, "mkdir": 3, "unlink": 4, "rmdir": 5,
    "symlink": 6, "rename": 7, "link": 8, "chmod": 9, "chown": 10, "truncate": 11,
    "open": 12, "read": 13, "write": 14, "statfs": 15, "flush": 16, "release": 17,
    "fsync": 18, "setxattr": 19, "getxattr": 20, "listxattr": 21,
    "removexattr": 22, "opendir": 23, "readdir": 24, "releasedir": 25,
    "fsyncdir": 26, "init": 27, "destroy": 28, "access": 29, "create": 30,
    "lock": 31, "utimens": 32, "bmap": 33, "ioctl": 34, "poll": 35,
    "write_buf": 36, "read_buf": 37, "flock": 38, "fallocate": 39,
    "copy_file_range": 40, "lseek": 41,
}
_NB_CHAMPS_OPS = 42


# --------------------------------------------------------------------------- arbre virtuel

def _charger_arbre(racine: pathlib.Path) -> tuple[dict[str, dict], dict[str, list[str]]]:
    """Charge l'export en mémoire : `chemin FUSE` -> entrée, et enfants triés."""
    entrees: dict[str, dict] = {}
    enfants: dict[str, list[str]] = {}

    def ajouter_dossier(chemin: str) -> None:
        if chemin not in entrees:
            entrees[chemin] = {"type": "dir", "taille": 0, "donnees": b"",
                               "ino": 2 + len(entrees)}
            enfants.setdefault(chemin, [])
            if chemin != "/":
                parent = "/" if chemin.count("/") == 1 else chemin.rsplit("/", 1)[0]
                ajouter_dossier(parent)
                nom = chemin.rsplit("/", 1)[1]
                if nom not in enfants[parent]:
                    enfants[parent].append(nom)

    def ajouter_fichier(chemin: str, donnees: bytes) -> None:
        parent = "/" if chemin.count("/") == 1 else chemin.rsplit("/", 1)[0]
        ajouter_dossier(parent)
        entrees[chemin] = {"type": "file", "taille": len(donnees), "donnees": donnees,
                           "ino": 2 + len(entrees)}
        nom = chemin.rsplit("/", 1)[1]
        if nom not in enfants[parent]:
            enfants[parent].append(nom)

    ajouter_dossier("/")
    for p in sorted(racine.rglob("*")):
        rel = p.relative_to(racine).as_posix()
        if p.is_dir():
            ajouter_dossier("/" + rel)
        elif p.is_file():
            ajouter_fichier("/" + rel, p.read_bytes())
    for noms in enfants.values():
        noms.sort()
    return entrees, enfants


class _ServeurFuse:
    """Callbacks FUSE3 en lecture seule sur un arbre chargé en mémoire."""

    def __init__(self, entrees: dict[str, dict], enfants: dict[str, list[str]]) -> None:
        self.entrees = entrees
        self.enfants = enfants
        self.uid = os.getuid()
        self.gid = os.getgid()
        self._maintenant = int(time.time())
        self._refs: list[Any] = []
        self._ops = (ctypes.c_void_p * _NB_CHAMPS_OPS)()

    # -- helpers -----------------------------------------------------------
    def _chemin(self, brut: bytes) -> str | None:
        try:
            return brut.decode("utf-8")
        except UnicodeDecodeError:
            return None

    def _remplir_stat(self, stbuf: int, entree: dict) -> None:
        if stbuf in (0, None):
            return
        ctypes.memset(stbuf, 0, ctypes.sizeof(_Stat))
        st = _Stat.from_address(stbuf)
        st.st_dev = 0
        st.st_ino = entree["ino"]
        if entree["type"] == "dir":
            st.st_mode = _MODE_DIR
            st.st_nlink = 2
            st.st_size = 4096
        else:
            st.st_mode = _MODE_FILE
            st.st_nlink = 1
            st.st_size = entree["taille"]
        st.st_uid = self.uid
        st.st_gid = self.gid
        st.st_blksize = 4096
        st.st_blocks = (st.st_size + 511) // 512
        st.st_atim.tv_sec = self._maintenant
        st.st_mtim.tv_sec = self._maintenant
        st.st_ctim.tv_sec = self._maintenant

    def _enregistrer(self, nom: str, type_cb: Any, fonction: Any) -> None:
        cb = type_cb(fonction)
        self._refs.append(cb)
        self._ops[_INDEX[nom]] = ctypes.cast(cb, ctypes.c_void_p)

    # -- callbacks ---------------------------------------------------------
    def cb_getattr(self, brut, stbuf, fi):
        try:
            chemin = self._chemin(brut)
            if chemin is None or chemin not in self.entrees:
                return -_ENOENT
            self._remplir_stat(stbuf, self.entrees[chemin])
            return 0
        except Exception:
            return -_EIO

    def cb_readlink(self, brut, buf, size):
        return -_EINVAL

    def cb_erois(self, *args):
        return -_EROFS

    def cb_open(self, brut, fi):
        try:
            chemin = self._chemin(brut)
            entree = self.entrees.get(chemin) if chemin is not None else None
            if entree is None:
                return -_ENOENT
            if entree["type"] == "dir":
                return -_EISDIR
            flags = ctypes.c_int.from_address(fi).value if fi else 0
            if flags & os.O_ACCMODE != os.O_RDONLY:
                return -_EROFS
            return 0
        except Exception:
            return -_EIO

    def cb_read(self, brut, buf, taille, decalage, fi):
        try:
            chemin = self._chemin(brut)
            entree = self.entrees.get(chemin) if chemin is not None else None
            if entree is None:
                return -_ENOENT
            if entree["type"] == "dir":
                return -_EISDIR
            if decalage < 0:
                return -_EINVAL
            donnees = entree["donnees"]
            if decalage >= len(donnees):
                return 0
            morceau = donnees[decalage:decalage + taille]
            if morceau:
                ctypes.memmove(buf, morceau, len(morceau))
            return len(morceau)
        except Exception:
            return -_EIO

    def cb_opendir(self, brut, fi):
        try:
            chemin = self._chemin(brut)
            entree = self.entrees.get(chemin) if chemin is not None else None
            if entree is None:
                return -_ENOENT
            if entree["type"] != "dir":
                return -_ENOTDIR
            return 0
        except Exception:
            return -_EIO

    def cb_readdir(self, brut, buf, filler, decalage, fi, drapeaux):
        try:
            chemin = self._chemin(brut)
            entree = self.entrees.get(chemin) if chemin is not None else None
            if entree is None:
                return -_ENOENT
            if entree["type"] != "dir":
                return -_ENOTDIR
            if decalage != 0:
                return 0
            remplir = _CB_FILLER(filler)
            noms = [".", ".."] + list(self.enfants.get(chemin, []))
            parent = "/" if chemin == "/" else (
                "/" if chemin.count("/") == 1 else chemin.rsplit("/", 1)[0])
            for nom in noms:
                if nom == ".":
                    cible = entree
                elif nom == "..":
                    cible = self.entrees.get(parent, entree)
                else:
                    sous = (chemin.rstrip("/") + "/" + nom)
                    cible = self.entrees.get(sous)
                    if cible is None:
                        continue
                st = _Stat()
                self._remplir_stat(ctypes.addressof(st), cible)
                if remplir(buf, nom.encode("utf-8"), ctypes.addressof(st), 0, 0) != 0:
                    break
            return 0
        except Exception:
            return -_EIO

    def cb_access(self, brut, mode):
        try:
            chemin = self._chemin(brut)
            if chemin is None or chemin not in self.entrees:
                return -_ENOENT
            if mode & os.W_OK:
                return -_EROFS
            return 0
        except Exception:
            return -_EIO

    def cb_statfs(self, brut, stbuf):
        return -_ENOSYS

    def cb_ok(self, *args):
        return 0

    def installer(self) -> Any:
        self._enregistrer("getattr", _CB_GETATTR, self.cb_getattr)
        self._enregistrer("readlink", _CB_READLINK, self.cb_readlink)
        self._enregistrer("mknod", _CB_MKNOD, self.cb_erois)
        self._enregistrer("mkdir", _CB_PATH_MODE, self.cb_erois)
        self._enregistrer("unlink", _CB_PATH, self.cb_erois)
        self._enregistrer("rmdir", _CB_PATH, self.cb_erois)
        self._enregistrer("symlink", _CB_PATH2, self.cb_erois)
        self._enregistrer("rename", _CB_RENAME, self.cb_erois)
        self._enregistrer("link", _CB_PATH2, self.cb_erois)
        self._enregistrer("chmod", _CB_CHMOD, self.cb_erois)
        self._enregistrer("chown", _CB_CHOWN, self.cb_erois)
        self._enregistrer("truncate", _CB_TRUNCATE, self.cb_erois)
        self._enregistrer("open", _CB_OPEN, self.cb_open)
        self._enregistrer("read", _CB_READ, self.cb_read)
        self._enregistrer("write", _CB_WRITE, self.cb_erois)
        self._enregistrer("statfs", _CB_FLUSH, self.cb_statfs)
        self._enregistrer("flush", _CB_FLUSH, self.cb_ok)
        self._enregistrer("release", _CB_FLUSH, self.cb_ok)
        self._enregistrer("fsync", _CB_FSYNC, self.cb_erois)
        self._enregistrer("setxattr", _CB_SETXATTR, self.cb_erois)
        self._enregistrer("getxattr", _CB_GETXATTR, self.cb_ok)
        self._enregistrer("listxattr", _CB_LISTXATTR, self.cb_ok)
        self._enregistrer("removexattr", _CB_REMOVEXATTR, self.cb_erois)
        self._enregistrer("opendir", _CB_OPEN, self.cb_opendir)
        self._enregistrer("readdir", _CB_READDIR, self.cb_readdir)
        self._enregistrer("releasedir", _CB_FLUSH, self.cb_ok)
        self._enregistrer("fsyncdir", _CB_FSYNC, self.cb_erois)
        self._enregistrer("access", _CB_ACCESS, self.cb_access)
        self._enregistrer("create", _CB_CREATE, self.cb_erois)
        self._enregistrer("utimens", _CB_CHMOD, self.cb_erois)
        return self._ops


# --------------------------------------------------------------------------- boucle serveur

def _servir(dossier_export: str, point_montage: str, libfuse: str | None = None) -> int:
    """Boucle FUSE (sous-processus) : sert l'export en lecture seule jusqu'au démontage."""
    sond = probe(libfuse)
    if not sond["disponible"]:
        print(f"{sond['code']}: {sond['preuve']}", file=sys.stderr, flush=True)
        return 3
    entrees, enfants = _charger_arbre(pathlib.Path(dossier_export))
    serveur = _ServeurFuse(entrees, enfants)
    ops = serveur.installer()
    try:
        lib = ctypes.CDLL(sond["libfuse"])
        fuse_main = lib.fuse_main_real
        fuse_main.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_char_p),
                              ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
        fuse_main.restype = ctypes.c_int
    except (OSError, AttributeError) as exc:
        print(f"{FUSE_NON_SUPPORTE}: libfuse3 inutilisable : {exc}", file=sys.stderr,
              flush=True)
        return 3
    argv_txt = [
        "drave-socle", "-f", "-s",
        "-o", "ro,fsname=drave-socle,subtype=drave-socle",
        point_montage,
    ]
    argv = (ctypes.c_char_p * (len(argv_txt) + 1))(
        *[a.encode("utf-8") for a in argv_txt], None)
    try:
        code = fuse_main(len(argv_txt), argv, ops, ctypes.sizeof(ops), None)
    except Exception as exc:  # pragma: no cover - garde-fou ABI
        print(f"{FUSE_NON_SUPPORTE}: fuse_main_real a échoué : {exc}", file=sys.stderr,
              flush=True)
        return 3
    return int(code)


# --------------------------------------------------------------------------- montage / démontage

def _est_monte(point: pathlib.Path) -> bool:
    """Vrai si `point` est un point de montage (mountinfo, puis ismount)."""
    cible = os.path.normpath(str(point))
    try:
        with open("/proc/self/mountinfo", "r", encoding="utf-8", errors="replace") as f:
            for ligne in f:
                champs = ligne.split()
                if len(champs) < 5:
                    continue
                mp = champs[4].replace("\\040", " ").replace("\\011", "\t")
                if os.path.normpath(mp) == cible:
                    return True
    except OSError:
        pass
    try:
        return os.path.ismount(str(point))
    except OSError:
        return False


def _lire_log(chemin: pathlib.Path) -> str:
    try:
        return chemin.read_text(encoding="utf-8", errors="replace").strip()[-2000:]
    except OSError:
        return ""


def _fusermount_un(point: pathlib.Path, timeout: float,
                   fusermount: str | None) -> list[dict]:
    """Tente un démontage propre ; rend l'historique des tentatives."""
    outils = [fusermount] if fusermount else []
    # Un chemin explicite DRAVE_FUSERMOUNT reste prioritaire et exclusif.
    if ENV_FUSERMOUNT not in os.environ:
        for nom in ("fusermount3", "fusermount"):
            p = shutil.which(nom)
            if p and p not in outils:
                outils.append(p)
    essais: list[dict] = []
    for outil in outils:
        base = os.path.basename(outil)
        commandes = [[outil, "-u", str(point)]]
        if base.startswith("fusermount"):
            commandes.append([outil, "-u", "-z", str(point)])
        for cmd in commandes:
            if not _est_monte(point):
                return essais
            try:
                r = subprocess.run(cmd, capture_output=True, text=True,
                                   timeout=max(0.5, timeout))
                essais.append({"cmd": " ".join(cmd), "rc": r.returncode,
                               "stderr": (r.stderr or "").strip()[:300]})
            except subprocess.TimeoutExpired:
                essais.append({"cmd": " ".join(cmd), "rc": None,
                               "stderr": "timeout"})
            except OSError as exc:
                essais.append({"cmd": " ".join(cmd), "rc": None, "stderr": str(exc)})
            if not _est_monte(point):
                return essais
    return essais


class Montage:
    """Handle de montage FUSE : `demonter()`/`fermer()`, contexte `with`."""

    def __init__(self, point: pathlib.Path, proc: subprocess.Popen,
                 tmp: pathlib.Path, log: pathlib.Path, infos: dict,
                 fusermount: str | None, timeout: float) -> None:
        self.point_montage = point
        self.proc = proc
        self.pid = proc.pid
        self._tmp = tmp
        self._log = log
        self.infos = dict(infos)
        self.fusermount = fusermount
        self.timeout = timeout
        self._demonte = False
        self.resultat_demontage: dict | None = None

    def demonter(self) -> dict:
        """Démonte proprement et borne le temps ; idempotent."""
        if self._demonte:
            return self.resultat_demontage or {"ok": True, "deja_demonte": True}
        essais = _fusermount_un(self.point_montage, self.timeout, self.fusermount)
        if _est_monte(self.point_montage):
            # dernier recours : envoyer SIGTERM puis SIGKILL au serveur
            pass
        try:
            self.proc.wait(timeout=max(0.5, self.timeout))
            rc: int | None = self.proc.returncode
        except subprocess.TimeoutExpired:
            try:
                self.proc.terminate()
                self.proc.wait(timeout=2.0)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                try:
                    self.proc.wait(timeout=2.0)
                except subprocess.TimeoutExpired:
                    pass
            essais = _fusermount_un(self.point_montage, self.timeout, self.fusermount)
            rc = self.proc.poll()
        residuel = _est_monte(self.point_montage)
        if residuel:
            essais += _fusermount_un(self.point_montage, self.timeout, self.fusermount)
            residuel = _est_monte(self.point_montage)
        shutil.rmtree(self._tmp, ignore_errors=True)
        self._demonte = True
        self.resultat_demontage = {
            "ok": not residuel, "point_montage": str(self.point_montage),
            "pid": self.pid, "rc_serveur": rc, "residuel": residuel,
            "essais": essais,
            "log": _lire_log(self._log) if self._log.exists() else "",
        }
        return self.resultat_demontage

    fermer = demonter

    def __enter__(self) -> "Montage":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.demonter()

    def __del__(self) -> None:  # pragma: no cover - filet de sécurité
        try:
            if not getattr(self, "_demonte", True):
                self.demonter()
        except Exception:
            pass


def monter(socle: Any, point_montage: pathlib.Path | str, *,
           timeout: float = 5.0, libfuse: str | None = None) -> Montage:
    """Monte le socle en lecture seule sur `point_montage` et rend un :class:`Montage`.

    Timeout borné pour l'attente du montage et pour le démontage. En cas d'échec,
    nettoie processus/temporaire/montage et lève :class:`Refus`
    (`FUSE_INDISPONIBLE` ou `FUSE_NON_SUPPORTE` avec preuve).
    """
    sond = probe(libfuse)
    if not sond["disponible"]:
        raise Refus(sond["code"], sond["preuve"])
    if timeout <= 0:
        raise Refus(FUSE_NON_SUPPORTE, f"timeout invalide : {timeout!r}")
    point = pathlib.Path(point_montage)
    if not point.exists() or point.is_symlink() or not point.is_dir():
        raise Refus(FUSE_NON_SUPPORTE,
                    f"point de montage absent ou non répertoire : {point}")
    if _est_monte(point):
        raise Refus(FUSE_NON_SUPPORTE, f"point déjà monté : {point}")
    if not isinstance(socle, Socle):
        raise Refus(FUSE_NON_SUPPORTE, "Socle attendu")

    from tools.interactions.adaptateur_fichiers import exporter  # import local

    tmp = pathlib.Path(tempfile.mkdtemp(prefix="drave-i12-fuse-"))
    dossier_export = tmp / "export"
    log = tmp / "fuse.log"
    proc: subprocess.Popen | None = None
    t0 = time.perf_counter()
    try:
        exp = exporter(socle, dossier_export)
        env = dict(os.environ)
        env["PYTHONPATH"] = str(RACINE) + (
            os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        cmd = [sys.executable, "-m", "tools.interactions.adaptateur_fuse",
               "--servir", str(dossier_export), str(point)]
        if libfuse:
            cmd += ["--lib", libfuse]
        with open(log, "wb") as journal:
            proc = subprocess.Popen(cmd, cwd=str(RACINE), env=env,
                                    stdout=journal, stderr=subprocess.STDOUT,
                                    start_new_session=True)
        limite = t0 + timeout
        monte = False
        while time.perf_counter() < limite:
            if _est_monte(point):
                monte = True
                break
            if proc.poll() is not None:
                break
            time.sleep(0.03)
        if not monte:
            preuve_log = _lire_log(log)
            rc = proc.poll()
            # nettoyage : tuer le serveur, démonter si nécessaire, supprimer tmp
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=1.0)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    try:
                        proc.wait(timeout=1.0)
                    except subprocess.TimeoutExpired:
                        pass
            if _est_monte(point):
                _fusermount_un(point, 0.5, sond["fusermount"])
            shutil.rmtree(tmp, ignore_errors=True)
            preuve = (f"montage FUSE non établi en {timeout}s "
                      f"(rc={rc}, monté={_est_monte(point)}) ; log={preuve_log!r}")
            raise Refus(FUSE_NON_SUPPORTE, preuve)
        temps_monte_ms = round((time.perf_counter() - t0) * 1000.0, 3)
        infos = {
            "schema": SCHEMA, "version": VERSION,
            "dossier_export": str(dossier_export),
            "nb_objets": exp["nb_objets"], "fichiers_export": exp["fichiers"],
            "octets_export": exp["octets"],
            "dictionnaire": exp["dictionnaire"],
            "temps_monte_ms": temps_monte_ms,
            "libfuse": sond["libfuse"], "fusermount": sond["fusermount"],
        }
        return Montage(point, proc, tmp, log, infos, sond["fusermount"], timeout)
    except Refus:
        raise
    except Exception as exc:
        # filet : ne jamais laisser processus/montage/temp orphelin
        if proc is not None and proc.poll() is None:
            try:
                proc.kill()
                proc.wait(timeout=1.0)
            except Exception:
                pass
        try:
            _fusermount_un(point, 0.5, sond["fusermount"])
        except Exception:
            pass
        shutil.rmtree(tmp, ignore_errors=True)
        raise Refus(FUSE_NON_SUPPORTE, f"montage FUSE impossible : {exc}") from exc


# --------------------------------------------------------------------------- mesure et CLI

def mesurer(textes: list[str] | None = None, timeout: float = 5.0) -> dict:
    """Tente le montage réel et mesure lectures/refus/démontage (borné)."""
    textes = textes or [
        "Le chat dort.", "Le chien mange la souris.", "Le dragon dort.",
        "Le chat dort à Paris.",
    ]
    socle = Socle()
    for t in textes:
        r = socle.enregistrer(t, langue="fr")
        if not r.get("ok"):
            raise Refus(FUSE_NON_SUPPORTE, f"enregistrer a échoué : {r.get('refus')}")
    sond = probe()
    if not sond["disponible"]:
        return {"schema": "drave.mesure.adaptateur_fuse", "version": 1,
                "monte": False, "code": sond["code"], "preuve": sond["preuve"]}
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="drave-i12-fuse-mesure-"))
    point = tmp / "mnt"
    point.mkdir()
    mont: Montage | None = None
    try:
        t0 = time.perf_counter()
        mont = monter(socle, point, timeout=timeout)
        t1 = time.perf_counter()
        racine = sorted(os.listdir(point))
        lus = 0
        octets = 0
        fideles = 0
        for sha in sorted(os.listdir(point / "objets")):
            for nom in FICHIERS_OBJET:
                donnees = (point / "objets" / sha / nom).read_bytes()
                lus += 1
                octets += len(donnees)
            texte = (point / "objets" / sha / "texte.txt").read_text(encoding="utf-8")
            if texte in textes:
                fideles += 1
        index = json.loads((point / "index.json").read_text(encoding="utf-8"))
        dico = json.loads((point / "dictionnaire.json").read_text(encoding="utf-8"))
        negatifs = {}
        try:
            (point / "objets" / ("0" * 64) / "texte.txt").read_text()
            negatifs["objet_inconnu"] = False
        except FileNotFoundError:
            negatifs["objet_inconnu"] = True
        except OSError as exc:
            negatifs["objet_inconnu"] = exc.errno == errno.ENOENT
        refus_ecriture = None
        try:
            (point / "nouveau.txt").write_text("x")
            refus_ecriture = "acceptee"
        except OSError as exc:
            refus_ecriture = errno.errorcode.get(exc.errno, str(exc.errno))
        negatifs["ecriture_refusee"] = refus_ecriture
        t2 = time.perf_counter()
        dem = mont.demonter()
        t3 = time.perf_counter()
        return {
            "schema": "drave.mesure.adaptateur_fuse", "version": 1,
            "monte": True, "code": None,
            "racine": racine, "nb_objets": len(index.get("objets") or []),
            "fichiers_lus": lus, "octets_lus": octets, "fideles": fideles,
            "dictionnaire": dico.get("nom"),
            "temps_montage_ms": round((t1 - t0) * 1000.0, 3),
            "temps_lecture_ms": round((t2 - t1) * 1000.0, 3),
            "temps_demontage_ms": round((t3 - t2) * 1000.0, 3),
            "negatifs": negatifs,
            "demontage": {"ok": dem["ok"], "residuel": dem["residuel"],
                          "essais": dem["essais"]},
        }
    finally:
        if mont is not None:
            try:
                mont.demonter()
            except Exception:
                pass
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--servir", nargs=2, metavar=("EXPORT", "POINT"), default=None)
    ap.add_argument("--lib", default=None)
    a = ap.parse_args(argv)
    if a.probe:
        print(json.dumps(probe(a.lib), ensure_ascii=False, indent=1))
        return 0
    if a.servir:
        return _servir(a.servir[0], a.servir[1], a.lib)
    print("usage : --probe | --servir EXPORT POINT [--lib LIB]")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
