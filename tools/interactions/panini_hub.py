#!/usr/bin/env python3
"""panini_hub.py — C5b : hub sémantique neutre Panini-FS au-dessus du Socle.

Index déterministe reconstructible, requêtes fermées, annotations/patches/promotion
conservateurs, projections fidèles vers les 6 formats, export/import via les
adaptateurs existants, vue OntoWave vérifiée. Aucune compression n'est prétendue :
hash/id/annotations/provenance sont conservés exactement ; un export peut être plus gros.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import pathlib
import tempfile
import unicodedata
from typing import Any

from tools.interactions import adaptateur_fichiers as AF
from tools.interactions import adaptateur_ontowave as AO
from tools.interactions import formats as F
from tools.interactions import promotion as P
from tools.interactions.commun import Refus, canon_json, empreinte
from tools.interactions.socle import Socle, valide_dictionnaire

SCHEMA_INDEX = "drave.panini.index"
VERSION_INDEX = 1
CLES_INDEX = {"schema", "version", "objets", "par_type", "par_role", "par_hash"}
CLES_ENTREE = {"type", "codec", "sha256", "annotations", "provenance", "dictionnaire"}
CHAMPS_REQUETE = {"type", "codec", "role", "valeur", "annotation", "sha256", "sha",
                  "hash", "id", "texte", "dictionnaire"}
CLES_PATCH = {"annotations", "annotation", "provenance", "raison"}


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


def _persister(socle: Socle) -> None:
    if not socle.chemin:
        return
    chemin = pathlib.Path(socle.chemin)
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
