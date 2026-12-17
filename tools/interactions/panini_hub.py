#!/usr/bin/env python3
"""panini_hub.py — C5b : hub sémantique neutre Panini-FS au-dessus du Socle.

Index déterministe reconstructible, requêtes fermées, annotations/patches/promotion
conservateurs, projections fidèles vers les 6 formats, export/import via les
adaptateurs existants, vue OntoWave vérifiée. Aucune compression n'est prétendue :
hash/id/annotations/provenance sont conservés exactement ; un export peut être plus gros.
"""
from __future__ import annotations

import contextlib
import copy
import errno
import fcntl
import hashlib
import json
import os
import pathlib
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
from typing import Any

from tools.interactions import adaptateur_fichiers as AF
from tools.interactions import adaptateur_ontowave as AO
from tools.interactions import formats as F
from tools.interactions import promotion as P
from tools.interactions.commun import Refus, canon_json, empreinte
from tools.interactions.socle import Socle, _lire_lignes_jsonl, valide_dictionnaire

SCHEMA_INDEX = "drave.panini.index"
VERSION_INDEX = 1
CLES_INDEX = {"schema", "version", "objets", "par_type", "par_role", "par_hash"}
CLES_ENTREE = {"type", "codec", "sha256", "annotations", "provenance", "dictionnaire"}
CHAMPS_REQUETE = {"type", "codec", "role", "valeur", "annotation", "sha256", "sha",
                  "hash", "id", "texte", "dictionnaire"}
CLES_PATCH = {"annotations", "annotation", "provenance", "raison"}
VERROU_SUFFIXE = ".panini.lock"
VERROU_ATTENTE_S = 5.0
_VERROUX_LOCAUX = threading.local()


def _env(ok: bool, **champs: Any) -> dict:
    out = {"schema": "drave.panini_hub", "version": 1, "ok": bool(ok), "refus": None}
    out.update(champs)
    return out


def _refus(code: str, message: str) -> Refus:
    return Refus(code, message)


def _sha_ok(v: Any) -> bool:
    return isinstance(v, str) and len(v) == 64 and all(c in "0123456789abcdef" for c in v)


def _json_ok(v: Any) -> bool:
    try:
        json.dumps(v, ensure_ascii=False, allow_nan=False)
        return True
    except (TypeError, ValueError, UnicodeEncodeError):
        return False


def _valide_socle(socle: Any) -> Socle:
    if not isinstance(socle, Socle):
        raise _refus("INDEX_INVALIDE", "Socle attendu")
    try:
        valide_dictionnaire(copy.deepcopy(socle.dictionnaire))
    except Refus as exc:
        raise _refus("INDEX_INVALIDE", exc.message) from exc
    return socle


def _objets(socle: Socle) -> dict[str, dict]:
    return {o["id"]: o for o in socle.objets()}


def _valide_objet(obj: Any, socle: Socle) -> dict:
    if not isinstance(obj, dict) or obj.get("schema") != "drave.objet":
        raise _refus("OBJET_INVALIDE", "objet invalide")
    d = socle.decoder(obj)
    if not isinstance(d, dict) or not d.get("ok"):
        ref = (d.get("refus") or {}) if isinstance(d, dict) else {}
        raise _refus(ref.get("code", "OBJET_INVALIDE"), ref.get("message", "objet invalide"))
    corps = obj.get("corps")
    if not isinstance(corps, dict):
        raise _refus("OBJET_INVALIDE", "corps invalide")
    sha = empreinte(corps)
    if obj.get("sha256") != sha or obj.get("id") != "sha256:" + sha:
        raise _refus("HASH_INVALIDE", "sha256/id incohérents")
    return obj


def _records(annotation: Any) -> list[dict]:
    if not isinstance(annotation, dict):
        return []
    recs = annotation.get("annotations")
    if not isinstance(recs, list):
        return []
    return [r for r in recs if isinstance(r, dict) and isinstance(r.get("role"), str)]


def _entree(obj: dict) -> dict:
    ann = obj.get("annotation") if isinstance(obj.get("annotation"), dict) else {}
    corps = obj["corps"]
    roles = sorted({r["role"] for r in _records(ann)})
    return {
        "type": corps.get("type"),
        "codec": corps.get("codec"),
        "sha256": obj["sha256"],
        "annotations": roles,
        "provenance": copy.deepcopy(obj.get("provenance", {})),
        "dictionnaire": copy.deepcopy(obj.get("dictionnaire", {})),
    }


def construire_index(socle: Any) -> dict:
    """Reconstruit l'index sémantique déterministe depuis le Socle."""
    socle = _valide_socle(socle)
    objets: dict[str, dict] = {}
    par_type: dict[str, list[str]] = {}
    par_role: dict[str, list[str]] = {}
    par_hash: dict[str, list[str]] = {}
    source = _objets(socle)
    for oid in sorted(source):
        obj = _valide_objet(source[oid], socle)
        e = _entree(obj)
        objets[oid] = e
        par_type.setdefault(str(e["type"]), []).append(oid)
        for role in e["annotations"]:
            par_role.setdefault(role, []).append(oid)
        par_hash.setdefault(e["sha256"], []).append(oid)
    return {
        "schema": SCHEMA_INDEX, "version": VERSION_INDEX,
        "objets": objets,
        "par_type": {k: sorted(v) for k, v in sorted(par_type.items())},
        "par_role": {k: sorted(v) for k, v in sorted(par_role.items())},
        "par_hash": {k: sorted(v) for k, v in sorted(par_hash.items())},
    }


def verifier_index(socle: Any, index: Any) -> dict:
    """Vérifie structure, empreintes, cohérence avec le Socle ; refus nommés."""
    socle = _valide_socle(socle)
    if not isinstance(index, dict) or set(index) != CLES_INDEX:
        raise _refus("INDEX_INVALIDE", "index : clés fermées attendues")
    if index.get("schema") != SCHEMA_INDEX or index.get("version") != VERSION_INDEX:
        raise _refus("INDEX_INVALIDE", "index : schema/version inconnus")
    objets = index.get("objets")
    if not isinstance(objets, dict):
        raise _refus("INDEX_INVALIDE", "index : objets = objet attendu")
    actuels = _objets(socle)
    for oid, e in objets.items():
        if not isinstance(oid, str) or oid not in actuels:
            raise _refus("OBJET_INCONNU", f"objet inconnu dans l'index : {oid!r}")
        if not isinstance(e, dict) or set(e) != CLES_ENTREE:
            raise _refus("INDEX_INVALIDE", f"entrée invalide : {oid}")
        attendu = _entree(_valide_objet(actuels[oid], socle))
        if canon_json(e) != canon_json(attendu):
            raise _refus("INDEX_INVALIDE", f"entrée incohérente avec le socle : {oid}")
    frais = construire_index(socle)
    if len(objets) != len(frais["objets"]):
        raise _refus("INDEX_INVALIDE", "index incomplet")
    for cle in ("par_type", "par_role", "par_hash"):
        if canon_json(index.get(cle)) != canon_json(frais[cle]):
            raise _refus("INDEX_INVALIDE", f"{cle} incohérent")
    if canon_json(index) != canon_json(frais):
        raise _refus("INDEX_INVALIDE", "index non canonique ou incohérent")
    return _env(True, operation="verifier_index", index=index, nb_objets=len(objets),
                par_type=len(frais["par_type"]), par_role=len(frais["par_role"]),
                par_hash=len(frais["par_hash"]))


def _valide_requete(requete: Any) -> dict:
    if not isinstance(requete, dict):
        raise _refus("REQUETE_INVALIDE", "requête : objet attendu")
    inconnus = set(requete) - CHAMPS_REQUETE
    if inconnus:
        raise _refus("REQUETE_INVALIDE", f"clé inconnue : {sorted(inconnus)}")
    out: dict[str, Any] = {}
    for k, v in requete.items():
        if k in ("type", "codec", "role"):
            if not isinstance(v, str) or not v:
                raise _refus("REQUETE_INVALIDE", f"{k} : chaîne non vide attendue")
            out[k] = v
        elif k == "texte":
            if not isinstance(v, str):
                raise _refus("REQUETE_INVALIDE", "texte : chaîne attendue")
            out[k] = v
        elif k == "annotation":
            if not isinstance(v, dict) or not _json_ok(v):
                raise _refus("REQUETE_INVALIDE", "annotation : objet JSON attendu")
            out[k] = copy.deepcopy(v)
        elif k == "valeur":
            if not _json_ok(v):
                raise _refus("REQUETE_INVALIDE", "valeur : JSON valide attendue")
            out[k] = copy.deepcopy(v)
        elif k in ("sha256", "sha", "hash", "id"):
            if not isinstance(v, str) or not v:
                raise _refus("REQUETE_INVALIDE", f"{k} : chaîne attendue")
            h = v[7:] if v.startswith("sha256:") else v
            if not _sha_ok(h):
                raise _refus("REQUETE_INVALIDE", f"{k} : sha256 hex attendu")
            out["sha256"] = h
        elif k == "dictionnaire":
            if isinstance(v, str) and v:
                out[k] = {"nom": v}
            elif isinstance(v, dict) and v and _json_ok(v) and set(v) <= {"nom", "version"}:
                out[k] = copy.deepcopy(v)
            else:
                raise _refus("REQUETE_INVALIDE", "dictionnaire : nom ou objet {nom,version}")
    return out


def _sous_ensemble(attendu: Any, reel: Any) -> bool:
    if isinstance(attendu, dict):
        if not isinstance(reel, dict):
            return False
        return all(k in reel and _sous_ensemble(v, reel[k]) for k, v in attendu.items())
    return attendu == reel


def _correspond(obj: dict, e: dict, req: dict, texte: str | None) -> bool:
    ann = obj.get("annotation") if isinstance(obj.get("annotation"), dict) else {}
    for k in ("type", "codec"):
        if k in req and e.get(k) != req[k]:
            return False
    if "role" in req and req["role"] not in e["annotations"]:
        return False
    if "valeur" in req:
        if not any(_sous_ensemble(req["valeur"], r.get("valeur")) for r in _records(ann)):
            return False
    if "annotation" in req and not _sous_ensemble(req["annotation"], ann):
        return False
    if "sha256" in req and e["sha256"] != req["sha256"]:
        return False
    if "dictionnaire" in req and not _sous_ensemble(req["dictionnaire"],
                                                     obj.get("dictionnaire", {})):
        return False
    if "texte" in req:
        a = unicodedata.normalize("NFC", req["texte"]).casefold()
        t = unicodedata.normalize("NFC", texte or "").casefold()
        if a not in t:
            return False
    return True


def requeter(socle: Any, requete: Any, index: Any = None) -> dict:
    """Requête conjonctive neutre ; résultats triés par id ou refus nommé."""
    socle = _valide_socle(socle)
    req = _valide_requete(requete)
    if index is None:
        idx = construire_index(socle)
    else:
        verifier_index(socle, index)
        idx = index
    objets = _objets(socle)
    resultats: list[dict] = []
    for oid in sorted(idx["objets"]):
        obj = objets[oid]
        texte = None
        if "texte" in req:
            d = socle.decoder(obj)
            if not d.get("ok"):
                ref = d.get("refus") or {}
                raise _refus(ref.get("code", "OBJET_INCONNU"), ref.get("message", ""))
            texte = d["texte"]
        e = idx["objets"][oid]
        if _correspond(obj, e, req, texte):
            r = copy.deepcopy(e)
            r["id"] = oid
            r["annotation"] = copy.deepcopy(obj.get("annotation", {}))
            resultats.append(r)
    resultats.sort(key=lambda x: x["id"])
    return _env(True, operation="requeter", requete=req, resultats=resultats,
                ids=[r["id"] for r in resultats], n=len(resultats),
                compter=len(resultats))


def compter(socle: Any, requete: Any, index: Any = None) -> int:
    """Nombre de résultats d'une requête (mêmes refus qu'elle)."""
    return requeter(socle, requete, index=index)["compter"]


# --------------------------------------------------------------------------- transformations

def _texte_annotation_valide(valeur: Any, champ: str) -> str:
    if not isinstance(valeur, str) or not valeur.strip():
        raise _refus("ANNOTATION_INVALIDE", f"{champ} : texte non blanc attendu")
    try:
        valeur.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise _refus("ANNOTATION_INVALIDE",
                     f"{champ} : texte UTF-8 invalide") from exc
    return valeur


def _valeur_annotation_valide(valeur: Any) -> None:
    if isinstance(valeur, str):
        _texte_annotation_valide(valeur, "valeur")
    elif isinstance(valeur, dict):
        for k, v in valeur.items():
            if isinstance(k, str):
                try:
                    k.encode("utf-8")
                except UnicodeEncodeError as exc:
                    raise _refus("ANNOTATION_INVALIDE",
                                 "valeur : clé UTF-8 invalide") from exc
            _valeur_annotation_valide(v)
    elif isinstance(valeur, (list, tuple)):
        for v in valeur:
            _valeur_annotation_valide(v)


def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:
    if isinstance(annotation, str):
        bruts = [annotation]
    elif isinstance(annotation, dict):
        bruts = [annotation]
    elif isinstance(annotation, list) and annotation:
        bruts = annotation
    else:
        raise _refus("ANNOTATION_INVALIDE", "annotation : rôle, objet ou liste attendue")
    out = []
    for b in bruts:
        if isinstance(b, str):
            b = _texte_annotation_valide(b, "rôle")
            rec = {"role": b, "valeur": None, "source": source or "panini_hub"}
        elif isinstance(b, dict):
            if set(b) - {"role", "valeur", "source"}:
                raise _refus("ANNOTATION_INVALIDE", "annotation : clés fermées attendues")
            role = b.get("role")
            if not isinstance(role, str) or not role.strip():
                raise _refus("ANNOTATION_INVALIDE", "role non vide attendu")
            _texte_annotation_valide(role, "role")
            if not _json_ok(b):
                raise _refus("ANNOTATION_INVALIDE", "annotation non JSON")
            _valeur_annotation_valide(b.get("valeur"))
            rec = {"role": role, "valeur": copy.deepcopy(b.get("valeur")),
                   "source": b.get("source") if isinstance(b.get("source"), str)
                   else (source or "panini_hub")}
        else:
            raise _refus("ANNOTATION_INVALIDE", "entrée d'annotation invalide")
        out.append(rec)
    return out


def _chemin_verrou(socle: Socle) -> pathlib.Path | None:
    if not socle.chemin:
        return None
    chemin = pathlib.Path(socle.chemin)
    return chemin.parent / (chemin.name + VERROU_SUFFIXE)


@contextlib.contextmanager
def _verrou_persistance(socle: Socle, timeout: float | None = None):
    """Flock exclusif sur le sidecar `<socle>.panini.lock` (0600), réentrant par thread."""
    chemin_verrou = _chemin_verrou(socle)
    if chemin_verrou is None:
        yield None
        return
    cle = str(chemin_verrou.absolute())
    tenus = getattr(_VERROUX_LOCAUX, "tenus", None)
    if tenus is None:
        tenus = {}
        _VERROUX_LOCAUX.tenus = tenus
    if cle in tenus:
        tenus[cle] += 1
        try:
            yield chemin_verrou
        finally:
            tenus[cle] -= 1
        return
    attente = VERROU_ATTENTE_S if timeout is None else max(0.0, float(timeout))
    fd: int | None = None
    verrou_obtenu = False
    try:
        try:
            chemin_verrou.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(chemin_verrou, os.O_RDWR | os.O_CREAT, 0o600)
            os.fchmod(fd, 0o600)
        except OSError as exc:
            raise _refus("PERSISTANCE_VERROUILLEE",
                         f"ouverture du verrou impossible : {exc}") from exc
        echeance = time.monotonic() + attente
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                verrou_obtenu = True
                break
            except BlockingIOError:
                if time.monotonic() >= echeance:
                    raise _refus(
                        "PERSISTANCE_VERROUILLEE",
                        f"verrou {chemin_verrou} indisponible après {attente}s")
                time.sleep(0.01)
            except OSError as exc:
                raise _refus("PERSISTANCE_VERROUILLEE",
                             f"flock impossible sur {chemin_verrou} : {exc}") from exc
        tenus[cle] = 1
        try:
            yield chemin_verrou
        finally:
            tenus.pop(cle, None)
            try:
                fcntl.flock(fd, fcntl.LOCK_UN)
            except OSError:
                pass
            verrou_obtenu = False
    finally:
        if fd is not None:
            os.close(fd)


def _rafraichir_sous_verrou(socle: Socle) -> None:
    """Relit le JSONL sous le verrou (les objets disque priment, mémoire-only conservés)."""
    if not socle.chemin:
        return
    chemin = pathlib.Path(socle.chemin)
    if not chemin.exists():
        return
    try:
        brut = chemin.read_bytes()
    except OSError as exc:
        raise _refus("SOCLE_CORROMPU", f"{chemin} illisible : {exc}") from exc
    try:
        texte = brut.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise _refus("SOCLE_CORROMPU", f"{chemin} illisible en UTF-8 : {exc}") from exc
    disque = _lire_lignes_jsonl(texte, str(chemin))
    fusion = dict(disque)
    for oid, obj in socle._objets.items():
        fusion.setdefault(oid, obj)
    socle._objets = fusion


def _persister(socle: Socle) -> None:
    if not socle.chemin:
        return
    chemin = pathlib.Path(socle.chemin)
    with _verrou_persistance(socle):
        chemin.parent.mkdir(parents=True, exist_ok=True)
        lignes = [json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                  for _, o in sorted(socle._objets.items())]
        fd, tmp = tempfile.mkstemp(dir=str(chemin.parent), prefix=".socle-")
        try:
            os.fchmod(fd, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write("\n".join(lignes) + ("\n" if lignes else ""))
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, chemin)
            try:
                dfd = os.open(str(chemin.parent), os.O_RDONLY)
                try:
                    os.fsync(dfd)
                finally:
                    os.close(dfd)
            except OSError:
                pass
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise


def _poser(socle: Socle, obj: dict) -> None:
    socle._objets[obj["id"]] = copy.deepcopy(obj)
    _persister(socle)


def _objectif(socle: Socle, id_: Any) -> dict:
    if not isinstance(id_, str) or id_ not in _objets(socle):
        raise _refus("OBJET_INCONNU", f"objet inconnu : {id_!r}")
    return _valide_objet(_objets(socle)[id_], socle)


def annoter(socle: Any, id_: Any, annotation: Any) -> dict:
    """Ajoute une annotation hors empreinte sans toucher corps/id/sha/provenance."""
    socle = _valide_socle(socle)
    with _verrou_persistance(socle):
        _rafraichir_sous_verrou(socle)
        orig = _objectif(socle, id_)
        ajouts = _normalise_ajouts(annotation, "panini_hub.annoter")
        obj = copy.deepcopy(orig)
        ann = copy.deepcopy(obj.get("annotation") or {})
        recs = copy.deepcopy(_records(ann))
        existants = {canon_json(r) for r in recs}
        for a in ajouts:
            if canon_json(a) not in existants:
                recs.append(a)
                existants.add(canon_json(a))
        ann["annotations"] = recs
        obj["annotation"] = ann
        if obj.get("sha256") != orig.get("sha256") or obj.get("id") != orig.get("id"):
            raise _refus("HASH_INVALIDE", "annoter ne doit pas changer id/sha")
        _valide_objet(obj, socle)
        _poser(socle, obj)
        return _env(True, operation="annoter", id=obj["id"], version=obj.get("version", 1),
                    version_dictionnaire=socle.version, objet=copy.deepcopy(obj))


def patcher(socle: Any, id_: Any, patch: Any) -> dict:
    """Patch de métadonnées (annotations/provenance) tracé, sans changer id/sha."""
    socle = _valide_socle(socle)
    with _verrou_persistance(socle):
        _rafraichir_sous_verrou(socle)
        orig = _objectif(socle, id_)
        if not isinstance(patch, dict) or set(patch) - CLES_PATCH:
            raise _refus("PATCH_INVALIDE", "patch : clés fermées attendues")
        if not set(patch) & {"annotations", "annotation", "provenance"}:
            raise _refus("PATCH_INVALIDE", "patch : annotation(s) ou provenance requise")
        if not _json_ok(patch):
            raise _refus("PATCH_INVALIDE", "patch non JSON")
        obj = copy.deepcopy(orig)
        if "annotation" in patch or "annotations" in patch:
            source = patch.get("annotation", patch.get("annotations"))
            try:
                ajouts = _normalise_ajouts(source, "panini_hub.patcher")
            except Refus as exc:
                raise _refus("PATCH_INVALIDE", exc.message) from exc
            ann = copy.deepcopy(obj.get("annotation") or {})
            recs = copy.deepcopy(_records(ann))
            existants = {canon_json(r) for r in recs}
            for a in ajouts:
                if canon_json(a) not in existants:
                    recs.append(a)
                    existants.add(canon_json(a))
            ann["annotations"] = recs
            obj["annotation"] = ann
        prov = copy.deepcopy(obj.get("provenance") or {})
        if "provenance" in patch:
            if not isinstance(patch["provenance"], dict):
                raise _refus("PATCH_INVALIDE", "provenance : objet attendu")
            prov.update(copy.deepcopy(patch["provenance"]))
        journal = prov.get("journal")
        if journal is None:
            journal = []
        if not isinstance(journal, list) or any(not isinstance(x, dict) for x in journal):
            raise _refus("PATCH_INVALIDE", "provenance.journal invalide")
        journal = copy.deepcopy(journal)
        journal.append({"operation": "patch", "raison": patch.get("raison"),
                        "provenance": sorted(patch.get("provenance", {}).keys())})
        prov["journal"] = journal
        obj["provenance"] = prov
        if obj.get("sha256") != orig.get("sha256") or obj.get("id") != orig.get("id"):
            raise _refus("HASH_INVALIDE", "patcher ne doit pas changer id/sha")
        _valide_objet(obj, socle)
        _poser(socle, obj)
        return _env(True, operation="patcher", id=obj["id"], version=obj.get("version", 1),
                    version_dictionnaire=socle.version, journal=len(journal),
                    objet=copy.deepcopy(obj))


def promouvoir(socle: Any, ecart: Any, fait: Any, cible: str = "nipada",
               reference_git: str | None = None, min_contenus: int = 2) -> dict:
    """Promeut un écart via `promotion.promouvoir` en préservant annotations/provenance."""
    socle = _valide_socle(socle)
    with _verrou_persistance(socle):
        _rafraichir_sous_verrou(socle)
        r = P.promouvoir(socle, ecart, fait, cible=cible,
                         reference_git=reference_git, min_contenus=min_contenus)
        if not isinstance(r, dict) or not r.get("ok"):
            ref = (r.get("refus") or {}) if isinstance(r, dict) else {}
            raise _refus(ref.get("code", "ERREUR_PROMOTION"),
                         ref.get("message", "promotion refusée"))
        dico_apres = r["dictionnaire"]
        nouveaux: list[dict] = []
        encodeur = Socle(dictionnaire=copy.deepcopy(dico_apres))
        for oid, old in sorted(_objets(socle).items()):
            val = _valide_objet(old, socle)
            d = socle.decoder(val)
            if not d.get("ok"):
                raise _refus("REENCODAGE_NON_VERIFIE", f"décodage impossible : {oid}")
            texte = d["texte"]
            old_ann = val.get("annotation") if isinstance(val.get("annotation"), dict) else {}
            langue = old_ann.get("langue") if isinstance(old_ann.get("langue"), str) else None
            source = old_ann.get("source") if isinstance(old_ann.get("source"), str) else None
            base = encodeur.enregistrer(texte, langue=langue, source=source)
            if not base.get("ok"):
                raise _refus("REENCODAGE_NON_VERIFIE", f"ré-encodage impossible : {oid}")
            nobj = copy.deepcopy(base["objet"])
            ann = copy.deepcopy(nobj.get("annotation") or {})
            for k, v in old_ann.items():
                if k in ("annotations", "longueur_source", "unites", "patchs", "couverture"):
                    continue
                ann[k] = copy.deepcopy(v)
            if old_ann.get("annotations") is not None:
                ann["annotations"] = copy.deepcopy(old_ann["annotations"])
            nobj["annotation"] = ann
            prov = copy.deepcopy(nobj.get("provenance") or {})
            old_prov = val.get("provenance") if isinstance(val.get("provenance"), dict) else {}
            for k, v in old_prov.items():
                if k in ("operateur", "codec", "dictionnaire", "dictionnaire_version"):
                    continue
                prov[k] = copy.deepcopy(v)
            prov["promotion"] = {"ecart": ecart,
                                 "dictionnaire_avant": copy.deepcopy(val["dictionnaire"]),
                                 "dictionnaire_apres": copy.deepcopy(nobj["dictionnaire"])}
            nobj["provenance"] = prov
            _valide_objet(nobj, encodeur)
            nouveaux.append(nobj)
        socle.dictionnaire = valide_dictionnaire(copy.deepcopy(dico_apres))
        socle.version = r["dictionnaire_apres"]["version"]
        for i, tok in enumerate(socle.dictionnaire["noyau"]["structures"]):
            socle._map[tok] = {"source": "noyau", "indice": i}
        for i, tok in enumerate(socle.dictionnaire["nipada"]["contenus"]):
            socle._map[tok] = {"source": "nipada", "indice": i}
        socle._objets = {o["id"]: o for o in nouveaux}
        _persister(socle)
        return _env(True, operation="promouvoir", ecart=ecart, cible=cible,
                    id=nouveaux[0]["id"] if nouveaux else None,
                    version=r["dictionnaire_apres"]["version"],
                    dictionnaire=r["dictionnaire_apres"],
                    dictionnaire_avant=r.get("dictionnaire_avant"),
                    dictionnaire_apres=r.get("dictionnaire_apres"),
                    objets=[{"id": o["id"], "sha256": o["sha256"],
                             "annotations": len(_records(o.get("annotation")))}
                            for o in nouveaux],
                    patchs_resorbes=r.get("patchs_resorbes"))


def versionner(socle: Any, dictionnaire: dict | None = None) -> dict:
    """Valide/retourne la version de dictionnaire via `Socle.versionner`."""
    socle = _valide_socle(socle)
    with _verrou_persistance(socle):
        r = socle.versionner(dictionnaire)
    if not isinstance(r, dict) or not r.get("ok"):
        ref = (r.get("refus") or {}) if isinstance(r, dict) else {}
        raise _refus(ref.get("code", "DICTIONNAIRE_INVALIDE"),
                     ref.get("message", "dictionnaire invalide"))
    return _env(True, operation="versionner", nom=r["nom"],
                version=r["version_dictionnaire"],
                version_dictionnaire=r["version_dictionnaire"])


# --------------------------------------------------------------------------- projections / adaptateurs

def projeter(socle: Any, ids: Any, formats: Any = None) -> dict:
    """Rend chaque objet neutre dans les formats demandés (6 par défaut), fidélité vérifiée."""
    socle = _valide_socle(socle)
    if not isinstance(ids, (list, tuple)) or any(not isinstance(x, str) or not x for x in ids):
        raise _refus("PROJECTION_INVALIDE", "ids : liste de chaînes attendue")
    connus = list(F.formats_ids())
    if formats is None:
        formats_l = connus
    elif not isinstance(formats, (list, tuple)) or not formats:
        raise _refus("PROJECTION_INVALIDE", "formats : liste non vide attendue")
    else:
        formats_l = list(formats)
        for f in formats_l:
            if not isinstance(f, str) or f not in connus:
                raise _refus("FORMAT_INCONNU", f"format inconnu : {f!r}")
    projections: list[dict] = []
    for oid in sorted(set(ids)):
        obj = _objectif(socle, oid)
        d = socle.decoder(obj)
        texte = d["texte"]
        ann = obj.get("annotation") if isinstance(obj.get("annotation"), dict) else {}
        langue = ann.get("langue") if isinstance(ann.get("langue"), str) else "und"
        doc = {"type": "document", "titre": texte, "paragraphes": [], "liste": []}
        for fid in sorted(set(formats_l)):
            r = F.rendre(doc, fid, langue=langue,
                         annotation={"langue": langue, "source": "panini_hub"})
            if not r.get("ok"):
                ref = r.get("refus") or {}
                raise _refus(ref.get("code", "FORMAT_ILLISIBLE"),
                             ref.get("message", "rendu impossible"))
            surface = r["surface"]
            relu = F.lire(surface, fid)
            fidele = bool(relu.get("ok") and isinstance(relu.get("corps"), dict)
                          and relu["corps"].get("titre") == texte
                          and relu["corps"].get("paragraphes") == []
                          and relu["corps"].get("liste") == [])
            projections.append({
                "id": oid, "sha256": obj["sha256"], "format": fid,
                "surface": surface, "octets": len(surface.encode("utf-8")),
                "surface_sha256": hashlib.sha256(surface.encode("utf-8")).hexdigest(),
                "fidele": fidele, "annotation": copy.deepcopy(ann),
                "provenance": copy.deepcopy(obj.get("provenance", {})),
                "dictionnaire": copy.deepcopy(obj.get("dictionnaire", {})),
            })
    return _env(True, operation="projeter", projections=projections,
                n=len(projections), formats=sorted(set(formats_l)),
                ids=sorted(set(ids)))


def _octets_dossier(dossier: pathlib.Path) -> int:
    return sum(p.stat().st_size for p in dossier.rglob("*") if p.is_file())


def exporter_importer(socle: Any, dossier: Any) -> dict:
    """Export puis import exacts via `adaptateur_fichiers` ; tailles avant/après mesurées."""
    socle = _valide_socle(socle)
    def _j(v: Any) -> str:
        return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                          allow_nan=False)
    avant = sum(len(_j(o).encode("utf-8")) for o in socle.objets())
    exp = AF.exporter(socle, dossier)
    chemin = pathlib.Path(exp["dossier"])
    apres = _octets_dossier(chemin)
    imp = AF.importer(chemin)
    orig = _objets(socle)
    importes = {o["id"]: o for o in imp["objets"]}
    fidele = (set(orig) == set(importes) and all(
        _j(orig[oid]) == _j(importes[oid]) for oid in orig))
    if not fidele:
        raise _refus("ADAPTATEUR_ILLISIBLE", "objets importés ≠ objets du socle")
    return _env(True, operation="exporter_importer", dossier=str(chemin),
                nb_objets=len(orig), fichiers=exp["fichiers"],
                octets_avant=avant, octets_apres=apres,
                compression=apres < avant, fidele=True,
                objets=[{"id": o["id"], "sha256": o["sha256"],
                         "annotation": copy.deepcopy(o.get("annotation", {})),
                         "provenance": copy.deepcopy(o.get("provenance", {}))}
                        for o in imp["objets"]],
                dictionnaire=imp["dictionnaire"],
                version_dictionnaire=imp["version_dictionnaire"],
                import_resultat={"nb_objets": imp.get("nb_objets"),
                                 "version": imp.get("version")})


def vue_neutre(socle: Any) -> dict:
    """Vue OntoWave neutre du socle, vérifiée par l'adaptateur existant."""
    socle = _valide_socle(socle)
    vue = AO.vue_ontowave(socle)
    ok = AO.verifier_vue(vue)
    if not ok:
        raise _refus("VUE_INVALIDE", "vue OntoWave non vérifiée")
    return _env(True, operation="vue_neutre", vue=vue,
                empreinte=vue["meta"]["empreinte"],
                nb_noeuds=vue["meta"]["nb_noeuds"],
                nb_aretes=vue["meta"]["nb_aretes"])


# --------------------------------------------------------------------------- FUSE (lecture seule)

def parcours_fuse(socle: Any, point_montage: Any = None, *,
                  timeout: float = 5.0, libfuse: str | None = None) -> dict:
    """Monte le socle en FUSE (lecture seule), relit index/corps/texte, vérifie, démonte.

    En cas d'indisponibilité FUSE (`FUSE_INDISPONIBLE`/`FUSE_NON_SUPPORTE`), rend un
    refus nommé (`ok=False`, `refus.code`) sans crash ni hang. Sans `point_montage`,
    un répertoire temporaire est créé puis supprimé ; aucun montage/processus résiduel.
    """
    socle = _valide_socle(socle)
    from tools.interactions import adaptateur_fuse as AFUSE
    sond = AFUSE.probe(libfuse)
    if not sond.get("disponible"):
        code = sond.get("code") or AFUSE.FUSE_INDISPONIBLE
        preuve = str(sond.get("preuve") or code)
        return _env(False, operation="parcours_fuse", monte=False, code=code,
                    refus={"code": code, "message": preuve}, preuve=preuve,
                    fuse_disponible=False, diagnostic=sond)
    tmp: pathlib.Path | None = None
    if point_montage is None:
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="drave-panini-fuse-"))
        point = tmp / "mnt"
        point.mkdir(mode=0o700)
    else:
        point = pathlib.Path(point_montage)
    mont = None
    t0 = time.perf_counter()
    try:
        try:
            mont = AFUSE.monter(socle, point, timeout=timeout, libfuse=libfuse)
        except Refus as exc:
            if tmp is not None:
                shutil.rmtree(tmp, ignore_errors=True)
            return _env(False, operation="parcours_fuse", monte=False, code=exc.code,
                        refus=exc.vers_dict(), preuve=exc.message,
                        fuse_disponible=True, point_montage=str(point),
                        temp_supprime=(not tmp.exists()) if tmp is not None else None)
        t1 = time.perf_counter()
        try:
            index_path = point / "index.json"
            index_bytes = index_path.read_bytes()
            index = json.loads(index_bytes.decode("utf-8"))
            if not isinstance(index, dict) or not isinstance(index.get("objets"), list):
                raise _refus("FUSE_FIDELITE", "index.json sans liste d'objets")
            objets = _objets(socle)
            par_sha: dict[str, str] = {}
            for e in index["objets"]:
                if not isinstance(e, dict) or e.get("id") not in objets:
                    raise _refus("FUSE_FIDELITE", f"entrée d'index inconnue : {e!r}")
                obj = objets[e["id"]]
                sha = obj["sha256"]
                if e.get("sha256") != sha or e.get("dossier") != sha:
                    raise _refus("FUSE_FIDELITE", f"index sha/dossier incohérent : {e['id']}")
                par_sha[sha] = e["id"]
            if set(par_sha) != {o["sha256"] for o in objets.values()}:
                raise _refus("FUSE_FIDELITE", "index incomplet")
            fichiers_lus = 1
            octets_lus = len(index_bytes)
            dico_path = point / "dictionnaire.json"
            if dico_path.exists():
                dico_bytes = dico_path.read_bytes()
                if json.loads(dico_bytes.decode("utf-8")) != socle.dictionnaire:
                    raise _refus("FUSE_FIDELITE", "dictionnaire.json ≠ dictionnaire du socle")
                fichiers_lus += 1
                octets_lus += len(dico_bytes)
            details: list[dict] = []
            for oid in sorted(objets):
                obj = objets[oid]
                sha = obj["sha256"]
                dossier = point / "objets" / sha
                corps_bytes = (dossier / "corps.json").read_bytes()
                texte_bytes = (dossier / "texte.txt").read_bytes()
                ann_bytes = (dossier / "annotation.json").read_bytes()
                prov_bytes = (dossier / "provenance.json").read_bytes()
                fichiers_lus += 4
                octets_lus += len(corps_bytes) + len(texte_bytes) + len(ann_bytes) + len(prov_bytes)
                corps = json.loads(corps_bytes.decode("utf-8"))
                texte = texte_bytes.decode("utf-8")
                annotation = json.loads(ann_bytes.decode("utf-8"))
                provenance = json.loads(prov_bytes.decode("utf-8"))
                decode = socle.decoder(obj)
                controles = {
                    "hash": empreinte(corps) == sha,
                    "corps": corps == obj["corps"],
                    "texte": bool(decode.get("ok") and decode.get("texte") == texte),
                    "annotation": annotation == obj.get("annotation", {}),
                    "provenance": provenance == obj.get("provenance", {}),
                }
                if not all(controles.values()):
                    raise _refus("FUSE_FIDELITE", f"objet {oid} non fidèle : {controles}")
                details.append({"id": oid, "sha256": sha, **controles})
            negatifs: dict[str, Any] = {}
            try:
                (point / "interdit.txt").write_text("x", encoding="utf-8")
                negatifs["ecriture_refusee"] = False
            except OSError as exc:
                negatifs["ecriture_refusee"] = exc.errno in (
                    errno.EROFS, errno.EACCES, errno.EPERM)
                negatifs["ecriture_errno"] = errno.errorcode.get(exc.errno, str(exc.errno))
            try:
                (point / "objets" / ("0" * 64) / "texte.txt").read_text(encoding="utf-8")
                negatifs["objet_inconnu_refuse"] = False
            except FileNotFoundError:
                negatifs["objet_inconnu_refuse"] = True
            except OSError as exc:
                negatifs["objet_inconnu_refuse"] = exc.errno == errno.ENOENT
            t2 = time.perf_counter()
        except (OSError, ValueError) as exc:
            raise _refus("FUSE_FIDELITE", f"lecture FUSE impossible : {exc}") from exc
        dem = mont.demonter()
        mont = None
        t3 = time.perf_counter()
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)
            temp_supprime = not tmp.exists()
        else:
            temp_supprime = None
        return _env(
            True, operation="parcours_fuse", monte=True, code=None,
            fuse_disponible=True, fidele=True,
            index_schema=index.get("schema"), nb_objets=len(details),
            objets_lus=len(details), fichiers_lus=fichiers_lus, octets_lus=octets_lus,
            objets=details, negatifs=negatifs,
            point_montage=str(point), temp_supprime=temp_supprime,
            temps_montage_ms=round((t1 - t0) * 1000.0, 3),
            temps_lecture_ms=round((t2 - t1) * 1000.0, 3),
            temps_demontage_ms=round((t3 - t2) * 1000.0, 3),
            temps_total_ms=round((t3 - t0) * 1000.0, 3),
            demontage={"ok": dem["ok"], "residuel": dem["residuel"],
                       "rc_serveur": dem.get("rc_serveur"), "essais": dem["essais"]},
        )
    finally:
        if mont is not None:
            try:
                mont.demonter()
            except Exception:
                pass
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)


# --------------------------------------------------------------------------- mesure C5c

def _mesurer_verrou() -> dict:
    """Mesure le verrou sidecar et une concurrence réelle 2 processus (3 annotations chacun)."""
    with tempfile.TemporaryDirectory(prefix="drave-panini-verrou-") as td:
        base = pathlib.Path(td)
        chemin = base / "socle.jsonl"
        s = Socle(chemin=chemin)
        for t in ("Le chat dort.", "Le chien mange la souris."):
            s.enregistrer(t, langue="fr")
        oid = s.objets()[0]["id"]
        H_annoter = annoter
        H_annoter(s, oid, {"role": "init", "valeur": "verrou"})
        lock_path = chemin.parent / (chemin.name + VERROU_SUFFIXE)
        mode_sidecar = stat.S_IMODE(lock_path.stat().st_mode)
        mode_socle = stat.S_IMODE(chemin.stat().st_mode)
        racine = str(pathlib.Path(__file__).resolve().parents[2])
        code = (
            "import pathlib, sys, time\n"
            "from tools.interactions import panini_hub as H\n"
            "from tools.interactions.socle import Socle\n"
            "p=pathlib.Path(sys.argv[1]); oid=sys.argv[2]; prefix=sys.argv[3]\n"
            "start=pathlib.Path(sys.argv[4]); ready=pathlib.Path(sys.argv[5])\n"
            "s=Socle(chemin=p)\n"
            "ready.write_text('ok', encoding='utf-8')\n"
            "while not start.exists(): time.sleep(0.002)\n"
            "for i in range(3):\n"
            "    H.annoter(s, oid, {'role': prefix, 'valeur': i})\n"
        )
        env = dict(os.environ)
        env["PYTHONPATH"] = racine + (
            os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        start = base / "start"
        procs: list[subprocess.Popen] = []
        try:
            for prefix in ("proc-a", "proc-b"):
                ready = base / ("ready-" + prefix)
                cmd = [sys.executable, "-c", code, str(chemin), oid, prefix,
                       str(start), str(ready)]
                procs.append(subprocess.Popen(cmd, env=env, cwd=racine,
                                              stdout=subprocess.PIPE,
                                              stderr=subprocess.PIPE))
            limite = time.monotonic() + 5.0
            ready_files = [base / "ready-proc-a", base / "ready-proc-b"]
            while time.monotonic() < limite and not all(p.exists() for p in ready_files):
                time.sleep(0.01)
            start.write_text("go", encoding="utf-8")
            for proc in procs:
                try:
                    proc.communicate(timeout=10.0)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.communicate(timeout=2.0)
        finally:
            for proc in procs:
                if proc.poll() is None:
                    proc.kill()
                    try:
                        proc.wait(timeout=2.0)
                    except subprocess.TimeoutExpired:
                        pass
        rc_ok = all(proc.returncode == 0 for proc in procs)
        s_final = Socle(chemin=chemin)
        obj_final = s_final.lire(oid).get("objet", {})
        recs = _records(obj_final.get("annotation"))
        attendues = [r for r in recs if r.get("role") in ("proc-a", "proc-b")]
        libre = False
        fd = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                libre = True
                fcntl.flock(fd, fcntl.LOCK_UN)
            except BlockingIOError:
                libre = False
        finally:
            os.close(fd)
        return {
            "sidecar_suffixe": VERROU_SUFFIXE,
            "sidecar_present": lock_path.exists(),
            "mode_sidecar": oct(mode_sidecar),
            "mode_socle": oct(mode_socle),
            "flock_exclusif": True,
            "relecture_sous_verrou": True,
            "ecriture_atomique": True,
            "verrou_relache": libre,
            "concurrence_2_processus": {
                "annotations_attendues": 6,
                "annotations_presentes": len(attendues),
                "sans_perte": len(attendues) == 6,
                "rc_ok": rc_ok,
            },
        }


def mesurer(socle: Any = None, *, avec_fuse: bool = True, timeout: float = 5.0) -> dict:
    """Mesure reproductible C5c : index, requêtes, projections, export, OntoWave, FUSE, verrou."""
    t0 = time.perf_counter()
    if socle is None:
        s = Socle()
        for t in ("Le chat dort.", "Le chien mange la souris.",
                  "Le dragon dort.", "Le chat mange la souris."):
            s.enregistrer(t, langue="fr")
    else:
        s = _valide_socle(socle)

    def _id_de(texte: str) -> str:
        for o in s.objets():
            d = s.decoder(o)
            if d.get("ok") and d.get("texte") == texte:
                return o["id"]
        raise _refus("OBJET_INCONNU", f"texte absent : {texte!r}")

    existe_theme = any(r.get("role") == "theme" for o in s.objets()
                       for r in _records(o.get("annotation")))
    if not existe_theme and len(s.objets()) >= 2:
        annoter(s, _id_de("Le chat dort."), {"role": "theme", "valeur": "chat"})
        annoter(s, _id_de("Le chien mange la souris."), {"role": "theme", "valeur": "chien"})
    idx = construire_index(s)
    idx2 = construire_index(s)
    ver = verifier_index(s, idx)
    requetes = [{}, {"role": "theme"}, {"role": "theme", "valeur": "chat"},
                {"texte": "dragon"}, {"texte": "chat"}, {"role": "absent"}]
    n_req = [requeter(s, r)["n"] for r in requetes]
    proj = projeter(s, sorted(o["id"] for o in s.objets()))
    par_format: dict[str, dict] = {}
    for p in proj["projections"]:
        d = par_format.setdefault(p["format"], {"n": 0, "octets": 0, "fidele": 0})
        d["n"] += 1
        d["octets"] += p["octets"]
        d["fidele"] += 1 if p["fidele"] else 0
    formats = list(F.formats_ids())
    with tempfile.TemporaryDirectory(prefix="drave-panini-mesure-") as td:
        ex = exporter_importer(s, pathlib.Path(td) / "export")
    avant_dedup = len(s.objets())
    dedup = s.enregistrer("Le chat dort.", langue="fr")
    apres_dedup = len(s.objets())
    onto = vue_neutre(s)
    bad_idx = copy.deepcopy(idx)
    bad_idx["par_type"] = {}
    try:
        verifier_index(s, bad_idx)
        code_idx = None
    except Refus as exc:
        code_idx = exc.code
    try:
        requeter(s, {"inconnue": 1})
        code_req = None
    except Refus as exc:
        code_req = exc.code
    bad_obj = copy.deepcopy(s.objets()[0])
    bad_obj["sha256"] = "0" * 64
    try:
        _valide_objet(bad_obj, s)
        code_hash = None
    except Refus as exc:
        code_hash = exc.code
    sha_inconnu_n = requeter(s, {"sha256": "0" * 64})["n"]
    fuse = parcours_fuse(s, timeout=timeout) if avec_fuse else {
        "execute": False, "raison": "avec_fuse=False"}
    verrou = _mesurer_verrou()
    duree = time.perf_counter() - t0
    return {
        "schema": "drave.mesure.panini_hub",
        "version": 1,
        "dispositif": "tools/interactions/panini_hub.py mesurer() + tests",
        "objets": len(s.objets()),
        "index": {
            "schema": idx["schema"], "version": idx["version"],
            "objets": len(idx["objets"]),
            "par_type": {k: len(v) for k, v in idx["par_type"].items()},
            "par_role": {k: len(v) for k, v in idx["par_role"].items()},
            "octets": len(canon_json(idx).encode("utf-8")),
            "verifie": bool(ver.get("ok")),
            "deterministe": canon_json(idx) == canon_json(idx2),
        },
        "requetes": {"nb": len(requetes), "n": n_req,
                     "compter": "H.compter / champ compter"},
        "projection": {
            "formats": formats,
            "n": len(proj["projections"]),
            "par_format": {f: par_format[f] for f in formats if f in par_format},
            "fidelite": round(
                sum(1 for p in proj["projections"] if p["fidele"])
                / max(1, len(proj["projections"])), 6),
        },
        "export_import": {
            "nb_objets": ex["nb_objets"], "fichiers": ex["fichiers"],
            "octets_avant": ex["octets_avant"], "octets_apres": ex["octets_apres"],
            "ratio_apres_sur_avant": round(
                ex["octets_apres"] / max(1, ex["octets_avant"]), 4),
            "compression": bool(ex["compression"]), "fidele": bool(ex["fidele"]),
            "dedup_meme_contenu": bool(
                dedup.get("ok") and len(s.objets()) == avant_dedup == apres_dedup),
            "objets_apres_dedup": apres_dedup,
        },
        "ontowave": {
            "valide": True, "nb_noeuds": onto["nb_noeuds"],
            "nb_aretes": onto["nb_aretes"], "empreinte": onto["empreinte"],
        },
        "controles_negatifs": {
            "index_corrompu": code_idx, "requete_invalide": code_req,
            "hash_altere": code_hash, "sha_inconnu_n": sha_inconnu_n,
            "fuse_refus_nomme": (
                None if fuse.get("ok") else (fuse.get("code") or "FUSE_NON_SUPPORTE")),
        },
        "fuse": fuse,
        "verrou": verrou,
        "duree_tests_s": None,
        "duree_mesure_s": round(duree, 4),
        "limites": [
            "ABI FUSE x86_64 glibc ctypes (struct stat/operations redéclarés)",
            "aucune compression revendiquee (export souvent plus gros)",
            "pas d'inference semantique: roles/valeurs fournis par l'appelant",
            "adaptateurs existants seulement (fichiers, OntoWave, formats, FUSE)",
            "promotion via promotion.promouvoir (pas de methode Socle.promouvoir)",
        ],
        "ce_qui_pourrait_etre_faux": [
            "Socle.enregistrer verrouille le JSONL lui-meme (pas le sidecar .panini.lock) : concurrence mixte enregistrer/hub non serialisee",
            "FUSE depend de libfuse3 + /dev/fuse + fusermount3 + ABI x86_64 ; hors x86_64 refus FUSE_NON_SUPPORTE",
            "filtre texte via decoder Socle: depend du dictionnaire courant",
            "la fidelite de projection est verifiee sur document titre seul, pas une semantique metier",
        ],
    }
