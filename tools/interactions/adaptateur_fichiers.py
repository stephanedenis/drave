#!/usr/bin/env python3
"""adaptateur_fichiers.py — I12 : adaptateur fichiers déterministe du socle.

Expose un :class:`Socle` comme une **arborescence close et relisible** :

    <dossier>/index.json
    <dossier>/dictionnaire.json
    <dossier>/objets/<sha256>/corps.json
    <dossier>/objets/<sha256>/texte.txt
    <dossier>/objets/<sha256>/annotation.json
    <dossier>/objets/<sha256>/provenance.json

Le format est une **surface** : aucune réparation, aucune données secrète, aucun
champ inventé. L'export est déterministe (JSON canonique, ordres triés, modes
0700 pour les dossiers et 0600 pour les fichiers). L'import/relecture reconstruit
les objets, vérifie `id`/`sha256`/empreinte/dictionnaire/annotation/provenance et
le décodage fidèle exact (`texte.txt`), et refuse nommément toute anomalie :
`ADAPTATEUR_ILLISIBLE`, `OBJET_INVALIDE`, `HASH_INVALIDE`,
`DICTIONNAIRE_INVALIDE`, `FICHIER_INTERDIT`, `ANNOTATION_INVALIDE`,
`VERSION_DICTIONNAIRE`, `PATCH_INCONNU`, `OBJET_INCONNU`.

Ce n'est **pas** un montage FUSE (libfuse3 runtime présent, mais sans en-têtes ni
bindings Python : le montage noyau n'est pas tenté) et ce n'est pas une seconde
source de vérité du socle.

Usage :
  python3 -m tools.interactions.adaptateur_fichiers --mesure reports/i12-fichiers.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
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

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, valide_annotation, valide_corps,
)
from tools.interactions.socle import (  # noqa: E402
    Socle, valide_dictionnaire, version_dictionnaire,
)

SCHEMA = "drave.adaptateur.fichiers"
VERSION = 1
SCHEMA_INDEX = "drave.adaptateur.fichiers.index"
CLES_INDEX = {"schema", "version", "dictionnaire", "objets"}
CLES_ENTREE = {"id", "sha256", "dossier"}
CLES_OBJET = {"schema", "version", "id", "sha256", "corps", "annotation", "provenance",
              "dictionnaire"}
FICHIERS_OBJET = {"corps.json", "texte.txt", "annotation.json", "provenance.json"}
TEXTES_MESURE = (
    "Le chat dort.",
    "Le chien mange la souris.",
    "La souris dort sur le toit.",
    "Le chat mange.",
    "Il dort.",
    "Le chien et le chat.",
    "Le chat de la maison.",
    "La maison est sur le toit.",
    "Le dragon dort.",
    "Le chat dort à Paris.",
)


# --------------------------------------------------------------------------- utilitaires

def _sha256_hex(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _est_sha_hex(valeur: Any) -> bool:
    return (isinstance(valeur, str) and len(valeur) == 64
            and all(c in "0123456789abcdef" for c in valeur))


def _ecrire_fichier(chemin: pathlib.Path, donnees: bytes) -> int:
    """Écrit un fichier en mode 0600 (OU exclusif) et rend le nombre d'octets."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(chemin.parent, 0o700)
    try:
        fd = os.open(chemin, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise Refus("FICHIER_INTERDIT", f"fichier déjà présent : {chemin}") from exc
    except OSError as exc:
        raise Refus("FICHIER_INTERDIT", f"écriture impossible : {chemin} : {exc}") from exc
    try:
        os.fchmod(fd, 0o600)
        n = os.write(fd, donnees)
        if n != len(donnees):
            raise Refus("FICHIER_INTERDIT",
                        f"écriture partielle {n}/{len(donnees)} : {chemin}")
        os.fsync(fd)
    except Refus:
        raise
    except OSError as exc:
        raise Refus("FICHIER_INTERDIT", f"écriture impossible : {chemin} : {exc}") from exc
    finally:
        os.close(fd)
    return len(donnees)


def _json_octets(valeur: Any, code: str) -> bytes:
    try:
        return (canon_json(valeur) + "\n").encode("utf-8")
    except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
        raise Refus(code, f"valeur non sérialisable JSON/UTF-8 : {exc}") from exc


def _json_octets_annotation(valeur: Any) -> bytes:
    """JSON canonique d'annotation : les flottants y sont permis (hors empreinte)."""
    try:
        texte = json.dumps(valeur, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False)
        return (texte + "\n").encode("utf-8")
    except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
        raise Refus("ANNOTATION_INVALIDE",
                    f"annotation non sérialisable JSON/UTF-8 : {exc}") from exc


def _lire_json(chemin: pathlib.Path, code: str) -> Any:
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise Refus(code, f"{chemin.name} illisible : {exc}") from exc


def _lire_texte(chemin: pathlib.Path, code: str) -> str:
    try:
        return chemin.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise Refus(code, f"{chemin.name} illisible en UTF-8 : {exc}") from exc


def _verifier_mode(chemin: pathlib.Path, attendu: int) -> None:
    try:
        st = os.lstat(chemin)
    except OSError as exc:
        raise Refus("ADAPTATEUR_ILLISIBLE", f"{chemin} introuvable : {exc}") from exc
    if stat.S_ISLNK(st.st_mode):
        raise Refus("FICHIER_INTERDIT", f"lien symbolique interdit : {chemin}")
    if stat.S_IMODE(st.st_mode) & 0o077:
        raise Refus("FICHIER_INTERDIT",
                    f"mode trop ouvert sur {chemin} : {oct(stat.S_IMODE(st.st_mode))}")


# --------------------------------------------------------------------------- export

def exporter(socle: Any, dossier: pathlib.Path | str) -> dict:
    """Exporte un Socle vers une arborescence déterministe 0700/0600.

    Refuse un dossier non vide (`FICHIER_INTERDIT`), un socle illisible ou un objet
    invalide (codes du socle propagés). Ne modifie jamais le socle.
    """
    if not isinstance(socle, Socle):
        raise Refus("ADAPTATEUR_ILLISIBLE", "Socle attendu")
    try:
        dico = valide_dictionnaire(socle.dictionnaire)
        version = version_dictionnaire(dico)
        objets = socle.objets()
    except Refus:
        raise
    except Exception as exc:  # socle factice ou corrompu
        raise Refus("ADAPTATEUR_ILLISIBLE", f"socle illisible : {exc}") from exc

    dest = pathlib.Path(dossier)
    if dest.exists():
        if not dest.is_dir() or dest.is_symlink():
            raise Refus("FICHIER_INTERDIT", f"destination non répertoire : {dest}")
        if any(dest.iterdir()):
            raise Refus("FICHIER_INTERDIT", f"destination non vide : {dest}")
        os.chmod(dest, 0o700)
    else:
        try:
            dest.mkdir(parents=True, mode=0o700)
            os.chmod(dest, 0o700)
        except OSError as exc:
            raise Refus("FICHIER_INTERDIT", f"création impossible : {dest} : {exc}") from exc

    octets = 0
    fichiers = 0
    entrees: list[dict] = []
    vus: set[str] = set()
    # contrôle complet avant toute écriture : on n'écrit rien si un objet est invalide
    prepares: list[tuple[dict, str, str]] = []
    for obj in sorted(objets, key=lambda o: o.get("id", "") if isinstance(o, dict) else ""):
        if not isinstance(obj, dict):
            raise Refus("OBJET_INVALIDE", "objet non dictionnaire")
        if set(obj) != CLES_OBJET:
            raise Refus("OBJET_INVALIDE", "objet : clés fermées attendues")
        sha = obj.get("sha256")
        if not _est_sha_hex(sha) or obj.get("id") != "sha256:" + sha:
            raise Refus("HASH_INVALIDE", "objet : sha256/id incohérents")
        if sha in vus:
            raise Refus("OBJET_INVALIDE", f"objet dupliqué : {sha}")
        if not isinstance(obj.get("corps"), dict):
            raise Refus("OBJET_INVALIDE", "objet : corps attendu")
        try:
            calcule = empreinte(obj["corps"])
        except Refus:
            raise
        except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("OBJET_INVALIDE", f"corps non sérialisable : {exc}") from exc
        if calcule != sha:
            raise Refus("HASH_INVALIDE", "objet : empreinte du corps ≠ sha256")
        annotation = obj.get("annotation")
        if not isinstance(annotation, dict):
            raise Refus("ANNOTATION_INVALIDE", "annotation non objet")
        annotation = valide_annotation(annotation)
        if not isinstance(obj.get("provenance"), dict):
            raise Refus("OBJET_INVALIDE", "provenance non objet")
        dref = obj.get("dictionnaire")
        if (not isinstance(dref, dict) or set(dref) != {"nom", "version"}
                or dref.get("nom") != dico["nom"] or dref.get("version") != version):
            raise Refus("VERSION_DICTIONNAIRE",
                        "objet : référence de dictionnaire ≠ dictionnaire du socle")
        decode = socle.decoder(obj, dico)
        if not decode.get("ok"):
            refus = decode.get("refus") or {}
            raise Refus(refus.get("code", "OBJET_INVALIDE"),
                        refus.get("message", "objet non décodable"))
        texte = decode.get("texte")
        if not isinstance(texte, str):
            raise Refus("OBJET_INVALIDE", "texte décodé non textuel")
        vus.add(sha)
        prepares.append((obj, texte, sha))
        entrees.append({"id": obj["id"], "sha256": sha, "dossier": sha})

    index = {
        "schema": SCHEMA_INDEX, "version": VERSION,
        "dictionnaire": {"nom": dico["nom"], "version": version},
        "objets": entrees,
    }
    # dictionnaire.json
    octets += _ecrire_fichier(dest / "dictionnaire.json", _json_octets(dico, "DICTIONNAIRE_INVALIDE"))
    fichiers += 1
    for obj, texte, sha in prepares:
        dossier_objet = dest / "objets" / sha
        dossier_objet.mkdir(parents=True, mode=0o700)
        os.chmod(dossier_objet, 0o700)
        for nom, donnees in (
            ("corps.json", _json_octets(obj["corps"], "OBJET_INVALIDE")),
            ("texte.txt", texte.encode("utf-8")),
            ("annotation.json", _json_octets_annotation(obj["annotation"])),
            ("provenance.json", _json_octets(obj["provenance"], "OBJET_INVALIDE")),
        ):
            octets += _ecrire_fichier(dossier_objet / nom, donnees)
            fichiers += 1
    octets += _ecrire_fichier(dest / "index.json", _json_octets(index, "ADAPTATEUR_ILLISIBLE"))
    fichiers += 1
    # dossiers objets/ en 0700
    objets_dir = dest / "objets"
    if objets_dir.exists():
        os.chmod(objets_dir, 0o700)
    os.chmod(dest, 0o700)
    return {
        "schema": SCHEMA, "version": VERSION, "ok": True,
        "dossier": str(dest), "nb_objets": len(entrees),
        "fichiers": fichiers, "octets": octets,
        "dictionnaire": {"nom": dico["nom"], "version": version},
        "objets": [e["id"] for e in entrees],
    }


# --------------------------------------------------------------------------- import / relecture

def importer(dossier: pathlib.Path | str) -> dict:
    """Relit une arborescence exportée, vérifie tout et reconstruit les objets.

    Ne répare jamais et n'écrit rien. Retourne un dictionnaire avec `dictionnaire`,
    `version_dictionnaire`, `index`, `objets` (triés par id) et `version`.
    """
    racine = pathlib.Path(dossier)
    if not racine.exists() or racine.is_symlink() or not racine.is_dir():
        raise Refus("ADAPTATEUR_ILLISIBLE", f"dossier absent ou non répertoire : {racine}")
    _verifier_mode(racine, 0o700)
    try:
        noms_racine = sorted(p.name for p in racine.iterdir())
    except OSError as exc:
        raise Refus("ADAPTATEUR_ILLISIBLE", f"dossier illisible : {racine} : {exc}") from exc
    autorises_racine = {"index.json", "dictionnaire.json", "objets"}
    for nom in noms_racine:
        if nom not in autorises_racine:
            raise Refus("FICHIER_INTERDIT", f"entrée interdite à la racine : {nom}")
    # dictionnaire
    chemin_dico = racine / "dictionnaire.json"
    if not chemin_dico.exists() or chemin_dico.is_symlink() or not chemin_dico.is_file():
        raise Refus("DICTIONNAIRE_INVALIDE", "dictionnaire.json absent")
    _verifier_mode(chemin_dico, 0o600)
    dico = _lire_json(chemin_dico, "DICTIONNAIRE_INVALIDE")
    dico = valide_dictionnaire(dico)
    version = version_dictionnaire(dico)
    # index
    chemin_index = racine / "index.json"
    if not chemin_index.exists() or chemin_index.is_symlink() or not chemin_index.is_file():
        raise Refus("ADAPTATEUR_ILLISIBLE", "index.json absent")
    _verifier_mode(chemin_index, 0o600)
    index = _lire_json(chemin_index, "ADAPTATEUR_ILLISIBLE")
    if not isinstance(index, dict) or set(index) != CLES_INDEX:
        raise Refus("ADAPTATEUR_ILLISIBLE", "index : clés fermées attendues")
    if index.get("schema") != SCHEMA_INDEX or index.get("version") != VERSION:
        raise Refus("ADAPTATEUR_ILLISIBLE", "index : schema/version inconnus")
    ref_dico = index.get("dictionnaire")
    if (not isinstance(ref_dico, dict) or set(ref_dico) != {"nom", "version"}
            or not isinstance(ref_dico.get("nom"), str)
            or not isinstance(ref_dico.get("version"), str)):
        raise Refus("ADAPTATEUR_ILLISIBLE", "index : référence de dictionnaire fermée attendue")
    if ref_dico["nom"] != dico["nom"] or ref_dico["version"] != version:
        raise Refus("DICTIONNAIRE_INVALIDE", "index : dictionnaire incohérent")
    entrees = index.get("objets")
    if not isinstance(entrees, list):
        raise Refus("ADAPTATEUR_ILLISIBLE", "index : objets = liste attendue")
    # arborescence objets/
    dossier_objets = racine / "objets"
    dossiers_presents: set[str] = set()
    if not dossier_objets.exists() or dossier_objets.is_symlink() or not dossier_objets.is_dir():
        if entrees:
            raise Refus("OBJET_INVALIDE", "objets/ absent")
    else:
        _verifier_mode(dossier_objets, 0o700)
        try:
            sous = sorted(dossier_objets.iterdir(), key=lambda p: p.name)
        except OSError as exc:
            raise Refus("ADAPTATEUR_ILLISIBLE", f"objets/ illisible : {exc}") from exc
        for p in sous:
            if p.is_symlink():
                raise Refus("FICHIER_INTERDIT", f"lien symbolique interdit : {p}")
            if not p.is_dir():
                raise Refus("FICHIER_INTERDIT", f"fichier interdit dans objets/ : {p.name}")
            dossiers_presents.add(p.name)
    ids_index: set[str] = set()
    dossiers_index: set[str] = set()
    for e in entrees:
        if not isinstance(e, dict) or set(e) != CLES_ENTREE:
            raise Refus("ADAPTATEUR_ILLISIBLE", "index : entrée d'objet fermée attendue")
        sha = e.get("sha256")
        if not _est_sha_hex(sha) or e.get("dossier") != sha:
            raise Refus("HASH_INVALIDE", "index : sha256/dossier incohérents")
        if e.get("id") != "sha256:" + sha:
            raise Refus("HASH_INVALIDE", "index : id/sha256 incohérents")
        if sha in dossiers_index:
            raise Refus("OBJET_INVALIDE", f"index : objet dupliqué {sha}")
        dossiers_index.add(sha)
        ids_index.add(e["id"])
    # objet/dossier inconnu dans l'un ou l'autre sens
    for nom in sorted(dossiers_presents):
        if nom not in dossiers_index:
            raise Refus("FICHIER_INTERDIT", f"dossier d'objet inconnu dans l'index : {nom}")
    socle_v = Socle(dictionnaire=dico)
    objets: list[dict] = []
    for e in sorted(entrees, key=lambda x: x["id"]):
        sha = e["sha256"]
        dossier_objet = dossier_objets / sha
        if not dossier_objet.is_dir() or dossier_objet.is_symlink():
            raise Refus("OBJET_INVALIDE", f"objet inconnu (dossier absent) : {e['id']}")
        _verifier_mode(dossier_objet, 0o700)
        try:
            noms = sorted(p.name for p in dossier_objet.iterdir())
        except OSError as exc:
            raise Refus("ADAPTATEUR_ILLISIBLE", f"objet illisible : {sha} : {exc}") from exc
        for nom in noms:
            if nom not in FICHIERS_OBJET:
                raise Refus("FICHIER_INTERDIT",
                            f"fichier supplémentaire dans l'objet {sha} : {nom}")
        for nom in sorted(FICHIERS_OBJET):
            p = dossier_objet / nom
            if not p.exists() or p.is_symlink() or not p.is_file():
                raise Refus("OBJET_INVALIDE", f"objet {sha} : {nom} absent")
            _verifier_mode(p, 0o600)
        corps = _lire_json(dossier_objet / "corps.json", "ADAPTATEUR_ILLISIBLE")
        if not isinstance(corps, dict):
            raise Refus("OBJET_INVALIDE", f"objet {sha} : corps non objet")
        valide_corps(corps)
        try:
            calcule = empreinte(corps)
        except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("OBJET_INVALIDE", f"objet {sha} : corps non sérialisable") from exc
        if calcule != sha:
            raise Refus("HASH_INVALIDE", f"objet {sha} : empreinte du corps ≠ sha256")
        annotation = _lire_json(dossier_objet / "annotation.json", "ADAPTATEUR_ILLISIBLE")
        if not isinstance(annotation, dict):
            raise Refus("ANNOTATION_INVALIDE", f"objet {sha} : annotation non objet")
        annotation = valide_annotation(annotation)
        provenance = _lire_json(dossier_objet / "provenance.json", "ADAPTATEUR_ILLISIBLE")
        if not isinstance(provenance, dict):
            raise Refus("OBJET_INVALIDE", f"objet {sha} : provenance non objet")
        texte_fichier = _lire_texte(dossier_objet / "texte.txt", "ADAPTATEUR_ILLISIBLE")
        obj = {
            "schema": "drave.objet", "version": 1,
            "id": e["id"], "sha256": sha,
            "corps": corps, "annotation": annotation, "provenance": provenance,
            "dictionnaire": {"nom": dico["nom"], "version": version},
        }
        if set(obj) != CLES_OBJET:
            raise Refus("OBJET_INVALIDE", f"objet {sha} : clés fermées attendues")
        decode = socle_v.decoder(obj, dico)
        if not decode.get("ok"):
            refus = decode.get("refus") or {}
            raise Refus(refus.get("code", "OBJET_INVALIDE"),
                        refus.get("message", f"objet {sha} non décodable"))
        if decode.get("texte") != texte_fichier:
            raise Refus("OBJET_INVALIDE",
                        f"objet {sha} : texte.txt ≠ décodage fidèle")
        objets.append(obj)
    if {o["id"] for o in objets} != ids_index:
        raise Refus("OBJET_INVALIDE", "index : ensemble d'objets incohérent")
    return {
        "schema": SCHEMA, "version": VERSION, "ok": True,
        "dossier": str(racine), "dictionnaire": dico,
        "version_dictionnaire": version, "index": index,
        "objets": objets, "nb_objets": len(objets),
    }


# Alias de relecture
relire = importer


# --------------------------------------------------------------------------- mesure

def mesurer() -> dict:
    """Mesure volume/octets/temps d'un aller-retour sur 10 textes (déterministe)."""
    socle = Socle()
    for texte in TEXTES_MESURE:
        r = socle.enregistrer(texte, langue="fr")
        if not r.get("ok"):
            raise Refus("ADAPTATEUR_ILLISIBLE", f"enregistrer a échoué : {r.get('refus')}")
    with tempfile.TemporaryDirectory(prefix="drave-i12-fichiers-") as tmp:
        dest = pathlib.Path(tmp) / "export"
        t0 = time.perf_counter()
        exp = exporter(socle, dest)
        t1 = time.perf_counter()
        imp = importer(dest)
        t2 = time.perf_counter()
        fideles = 0
        for obj in imp["objets"]:
            d = socle.decoder(obj, imp["dictionnaire"])
            if d.get("ok") and d.get("texte") in TEXTES_MESURE:
                fideles += 1
        # octets réellement sur disque (fichiers réguliers)
        octets_disque = 0
        fichiers_disque = 0
        for p in sorted(dest.rglob("*")):
            if p.is_file():
                fichiers_disque += 1
                octets_disque += p.stat().st_size
    return {
        "schema": "drave.mesure.adaptateur_fichiers", "version": 1,
        "n_textes": len(TEXTES_MESURE),
        "objets": exp["nb_objets"],
        "fichiers": fichiers_disque,
        "octets": octets_disque,
        "octets_ecrits": exp["octets"],
        "temps_export_ms": round((t1 - t0) * 1000.0, 3),
        "temps_import_ms": round((t2 - t1) * 1000.0, 3),
        "fideles": fideles,
        "dictionnaire": exp["dictionnaire"],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure adaptateur fichiers : {m['objets']} objets, {m['fichiers']} fichiers, "
              f"{m['octets']} octets, export {m['temps_export_ms']} ms, "
              f"import {m['temps_import_ms']} ms, fidèles {m['fideles']}/{m['n_textes']}")
        print(f"  écrit : {p}")
        return 0
    print("usage : --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
