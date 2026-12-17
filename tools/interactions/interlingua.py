"""interlingua.py — modèle interlingua neutre typé (C1b).

Un objet interlingua (`drave.interlingua.objet` v1) porte un **type sémantique** fermé,
un **corps neutre** (JSON restreint, flottants finis admis, NaN/Inf interdits), des
**annotations multiples** typées, une provenance, une version sémantique et une
référence de dictionnaire (`drave.dictionnaire_ig` v1). Aucun flottant non fini, aucune
réparation silencieuse : toute entorse donne un `Refus` nommé de `tools.interactions.commun`.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from tools.interactions.commun import (
    Refus,
    empreinte as empreinte_socle,
    valide_annotation as valide_annotation_socle,
)

SCHEMA = "drave.interlingua.objet"
SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
VERSION_DICTIONNAIRE = 1

TYPES_SEMANTIQUES = (
    "document", "requete", "action", "etape_interaction", "annotation", "etiquette",
)
ROLES_ANNOTATION = (
    "titre", "classe", "intention", "capacite", "parametre",
    "action", "etat", "note", "provenance",
)

CLES_OBJET = frozenset({
    "schema", "version", "id", "sha256", "type_semantique", "corps",
    "annotations", "provenance", "dictionnaire",
})
CLES_ANNOTATION = frozenset({"role", "valeur", "source", "confiance"})
CLES_PROVENANCE = frozenset({"source", "date"})
CLES_DICTIONNAIRE = frozenset({"schema", "version", "types", "roles"})
CLES_SOCLE = frozenset({
    "schema", "version", "id", "sha256", "corps", "annotation",
    "provenance", "dictionnaire",
})
CLES_RSB = frozenset({"type", "codec", "unites", "patchs"})
CLES_PATCH = frozenset({"position", "ecart", "raison", "contenu"})
CLES_PAYLOAD = frozenset({
    "schema", "type_semantique", "corps", "annotations",
    "provenance", "version", "dictionnaire",
})


def dictionnaire_interlingua() -> dict:
    """Le dictionnaire interlingua par défaut (types et rôles fermés)."""
    return {
        "schema": SCHEMA_DICTIONNAIRE,
        "version": VERSION_DICTIONNAIRE,
        "types": list(TYPES_SEMANTIQUES),
        "roles": list(ROLES_ANNOTATION),
    }


def _texte(valeur: Any, code: str, message: str) -> str:
    if not isinstance(valeur, str) or not valeur.strip():
        raise Refus(code, message)
    try:
        valeur.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise Refus(code, message + " (UTF-8 invalide)") from exc
    return valeur


def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
    """Canonicalise une valeur neutre : clés triées, flottants finis, JSON strict."""
    if valeur is None or isinstance(valeur, bool) or isinstance(valeur, int):
        return valeur
    if isinstance(valeur, float):
        if not math.isfinite(valeur):
            raise Refus(code, f"flottant non fini interdit dans {chemin}")
        return valeur
    if isinstance(valeur, str):
        try:
            valeur.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise Refus(code, f"chaîne non UTF-8 dans {chemin}") from exc
        return valeur
    if isinstance(valeur, (list, tuple)):
        return [_valeur_neutre(x, f"{chemin}[{i}]", code) for i, x in enumerate(valeur)]
    if isinstance(valeur, dict):
        out = {}
        for k in sorted(valeur, key=lambda x: str(x)):
            if not isinstance(k, str):
                raise Refus(code, f"clé non textuelle dans {chemin}")
            out[k] = _valeur_neutre(valeur[k], f"{chemin}.{k}", code)
        return out
    raise Refus(code, f"type non neutre dans {chemin} : {type(valeur).__name__}")


def _canon_json(valeur: Any) -> str:
    try:
        return json.dumps(valeur, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise Refus("INTERLINGUA_INVALIDE", f"valeur non sérialisable : {exc}") from exc


def _valide_dictionnaire(dico: Any) -> dict:
    if not isinstance(dico, dict) or set(dico) != CLES_DICTIONNAIRE:
        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
                    "dictionnaire : clés fermées {schema, version, types, roles}")
    if dico.get("schema") != SCHEMA_DICTIONNAIRE:
        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE", "dictionnaire : schema inconnu")
    version = dico.get("version")
    if (not isinstance(version, int) or isinstance(version, bool)
            or version != VERSION_DICTIONNAIRE):
        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE", "dictionnaire : version attendue 1")
    out = {"schema": SCHEMA_DICTIONNAIRE, "version": VERSION_DICTIONNAIRE}
    for cle, ferme in (("types", TYPES_SEMANTIQUES), ("roles", ROLES_ANNOTATION)):
        liste = dico.get(cle)
        if not isinstance(liste, list) or not liste:
            raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
                        f"dictionnaire : {cle} doit être une liste non vide")
        vus: set[str] = set()
        for item in liste:
            _texte(item, "DICTIONNAIRE_INTERLINGUA_INVALIDE",
                   f"dictionnaire : entrée {cle} non textuelle")
            if item not in ferme:
                raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
                            f"dictionnaire : {cle} inconnu {item!r}")
            if item in vus:
                raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
                            f"dictionnaire : doublon {item!r}")
            vus.add(item)
        out[cle] = sorted(vus)
    return out


def _valide_provenance(prov: Any) -> dict:
    if not isinstance(prov, dict) or set(prov) not in ({"source"}, {"source", "date"}):
        raise Refus("PROVENANCE_INVALIDE",
                    "provenance : clés {source} ou {source, date}")
    out = {"source": _texte(prov["source"], "PROVENANCE_INVALIDE",
                            "provenance : source non vide attendue")}
    if "date" in prov:
        out["date"] = _texte(prov["date"], "PROVENANCE_INVALIDE",
                             "provenance : date textuelle non vide attendue")
    return out


def _valide_annotation(annotation: Any, dico: dict) -> dict:
    if not isinstance(annotation, dict) or set(annotation) != CLES_ANNOTATION:
        raise Refus("ANNOTATION_INVALIDE",
                    "annotation : clés fermées {role, valeur, source, confiance}")
    role = annotation.get("role")
    if not isinstance(role, str) or role not in ROLES_ANNOTATION or role not in dico["roles"]:
        raise Refus("ROLE_INCONNU", f"rôle inconnu : {role!r}")
    source = _texte(annotation.get("source"), "ANNOTATION_INVALIDE",
                    "annotation : source non vide attendue")
    confiance = annotation.get("confiance")
    if (isinstance(confiance, bool) or not isinstance(confiance, (int, float))
            or not math.isfinite(float(confiance))):
        raise Refus("ANNOTATION_INVALIDE", "annotation : confiance numérique attendue")
    confiance = float(confiance)
    if confiance < 0.0 or confiance > 1.0:
        raise Refus("ANNOTATION_INVALIDE", "annotation : confiance hors [0, 1]")
    valeur = _valeur_neutre(annotation.get("valeur"), "annotation.valeur",
                            "ANNOTATION_INVALIDE")
    return {
        "role": role,
        "source": source,
        "confiance": confiance,
        "valeur": valeur,
    }


def _cle_annotation(a: dict) -> tuple:
    return (a["role"], a["source"], _canon_json(a["valeur"]), a["confiance"])


def _valide_annotations(annotations: Any, dico: dict) -> list[dict]:
    if annotations is None:
        annotations = []
    if not isinstance(annotations, (list, tuple)):
        raise Refus("ANNOTATION_INVALIDE", "annotations : liste attendue")
    vues: dict[tuple[str, str], str] = {}
    exactes: set[tuple[str, str, str]] = set()
    out: list[dict] = []
    for item in annotations:
        a = _valide_annotation(item, dico)
        cle_exacte = (a["role"], a["source"], _canon_json(a["valeur"]))
        if cle_exacte in exactes:
            raise Refus("ANNOTATION_DUPLIQUEE",
                        f"annotation dupliquée : {a['role']}/{a['source']}")
        exactes.add(cle_exacte)
        cle_rs = (a["role"], a["source"])
        if cle_rs in vues and vues[cle_rs] != cle_exacte[2]:
            raise Refus("ANNOTATION_CONFLIT",
                        f"annotations en conflit pour {a['role']}/{a['source']}")
        vues[cle_rs] = cle_exacte[2]
        out.append(a)
    out.sort(key=_cle_annotation)
    return out


def _charge_semantique(obj: dict) -> dict:
    return {
        "type_semantique": obj["type_semantique"],
        "corps": obj["corps"],
        "annotations": obj["annotations"],
        "provenance": obj["provenance"],
        "version": obj["version"],
    }


def _sha_semantique(obj: dict) -> str:
    texte = _canon_json(_charge_semantique(obj))
    try:
        return hashlib.sha256(texte.encode("utf-8")).hexdigest()
    except UnicodeEncodeError as exc:
        raise Refus("INTERLINGUA_INVALIDE", "contenu non encodable UTF-8") from exc


def _construire(type_semantique: Any, corps: Any, annotations: Any,
                provenance: Any, dictionnaire: Any, version: Any) -> dict:
    dico = _valide_dictionnaire(
        dictionnaire if dictionnaire is not None else dictionnaire_interlingua())
    if (not isinstance(type_semantique, str)
            or type_semantique not in TYPES_SEMANTIQUES
            or type_semantique not in dico["types"]):
        raise Refus("TYPE_INCONNU", f"type sémantique inconnu : {type_semantique!r}")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
        raise Refus("VERSION_INVALIDE", "version : entier >= 1 attendu")
    corps_c = _valeur_neutre(corps, "corps", "CORPS_INVALIDE")
    anns_c = _valide_annotations(annotations, dico)
    prov_c = _valide_provenance(
        provenance if provenance is not None else {"source": "interlingua"})
    base = {
        "schema": SCHEMA,
        "version": version,
        "type_semantique": type_semantique,
        "corps": corps_c,
        "annotations": anns_c,
        "provenance": prov_c,
        "dictionnaire": dico,
    }
    sha = _sha_semantique(base)
    base["sha256"] = sha
    base["id"] = "sha256:" + sha
    return _valeur_neutre(base, "objet", "INTERLINGUA_INVALIDE")


def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
                provenance: Any = None, dictionnaire: Any = None,
                version: int = 1) -> dict:
    """Crée un objet interlingua canonique avec id/sha256 calculés."""
    return _construire(type_semantique, corps, annotations, provenance,
                       dictionnaire, version)


def valider_objet(obj: Any) -> dict:
    """Valide un objet et rend sa copie canonique ; refuse tout écart nommément."""
    if not isinstance(obj, dict) or set(obj) != CLES_OBJET:
        raise Refus("INTERLINGUA_INVALIDE", "objet : clés fermées attendues")
    if obj.get("schema") != SCHEMA:
        raise Refus("INTERLINGUA_INVALIDE", "objet : schema inconnu")
    dico = _valide_dictionnaire(obj.get("dictionnaire"))
    type_semantique = obj.get("type_semantique")
    if (not isinstance(type_semantique, str)
            or type_semantique not in TYPES_SEMANTIQUES
            or type_semantique not in dico["types"]):
        raise Refus("TYPE_INCONNU", f"type sémantique inconnu : {type_semantique!r}")
    version = obj.get("version")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
        raise Refus("VERSION_INVALIDE", "version : entier >= 1 attendu")
    corps = _valeur_neutre(obj.get("corps"), "corps", "CORPS_INVALIDE")
    anns = _valide_annotations(obj.get("annotations"), dico)
    prov = _valide_provenance(obj.get("provenance"))
    base = {
        "schema": SCHEMA,
        "version": version,
        "type_semantique": type_semantique,
        "corps": corps,
        "annotations": anns,
        "provenance": prov,
        "dictionnaire": dico,
    }
    sha = _sha_semantique(base)
    if not isinstance(obj.get("sha256"), str) or obj.get("sha256") != sha:
        raise Refus("HASH_INCOHERENT", "objet : sha256 ne correspond pas au sens canonique")
    if not isinstance(obj.get("id"), str) or obj.get("id") != "sha256:" + sha:
        raise Refus("HASH_INCOHERENT", "objet : id ne correspond pas au sha256")
    base["sha256"] = sha
    base["id"] = "sha256:" + sha
    return _valeur_neutre(base, "objet", "INTERLINGUA_INVALIDE")


def canoniser(obj: Any) -> dict:
    """Valide et rend l'objet en ordre canonique stable (clés et annotations triées)."""
    return valider_objet(obj)


def empreinte_semantique(obj: Any) -> str:
    """L'empreinte SHA-256 stable du sens (type, corps, annotations, provenance, version)."""
    return valider_objet(obj)["sha256"]


def equivalents(a: Any, b: Any) -> bool:
    """Vrai si même type, corps canonique, annotations (multiensemble), provenance, version."""
    oa = valider_objet(a)
    ob = valider_objet(b)
    return _charge_semantique(oa) == _charge_semantique(ob)


def ajouter_annotation(obj: Any, annotation: Any) -> dict:
    """Retourne une copie enrichie ; refuse doublon/conflit sans perdre les annotations."""
    o = valider_objet(obj)
    dico = o["dictionnaire"]
    nouvelle = _valide_annotation(annotation, dico)
    for existante in o["annotations"]:
        if (existante["role"], existante["source"]) == (nouvelle["role"], nouvelle["source"]):
            if _canon_json(existante["valeur"]) == _canon_json(nouvelle["valeur"]):
                raise Refus("ANNOTATION_DUPLIQUEE",
                            f"annotation dupliquée : {nouvelle['role']}/{nouvelle['source']}")
            raise Refus("ANNOTATION_CONFLIT",
                        f"annotation en conflit : {nouvelle['role']}/{nouvelle['source']}")
    toutes = list(o["annotations"]) + [nouvelle]
    return _construire(o["type_semantique"], o["corps"], toutes, o["provenance"],
                       dico, o["version"])


def projeter_rsn(obj: Any) -> dict:
    """Projette le sens dans un corps RSN neutre du socle, réversible sans perte.

    Le corps est `{type: representation, codec: dictionnaire-v1, unites, patchs}` ;
    l'unique littéral porte en `ecart` le JSON canonique du payload sémantique
    (schema, type_semantique, corps, annotations, provenance, version, dictionnaire).
    """
    o = valider_objet(obj)
    payload = {
        "schema": o["schema"],
        "type_semantique": o["type_semantique"],
        "corps": o["corps"],
        "annotations": o["annotations"],
        "provenance": o["provenance"],
        "version": o["version"],
        "dictionnaire": o["dictionnaire"],
    }
    ecart = _canon_json(payload)
    corps = {
        "type": "representation",
        "codec": "dictionnaire-v1",
        "unites": [{"litteral": {"patch": 0}}],
        "patchs": [{
            "position": 0,
            "ecart": ecart,
            "raison": "interlingua",
            "contenu": {"type": "unite", "position": 0},
        }],
    }
    return _valeur_neutre(corps, "corps.rsn", "INTERLINGUA_INVALIDE")


def _extraire_payload(corps: Any) -> dict:
    if not isinstance(corps, dict) or set(corps) != CLES_RSB:
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : clés fermées attendues")
    if corps.get("type") != "representation" or corps.get("codec") != "dictionnaire-v1":
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : type/codec attendus")
    unites = corps.get("unites")
    patchs = corps.get("patchs")
    if unites != [{"litteral": {"patch": 0}}]:
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : littéral interlingua attendu")
    if not isinstance(patchs, list) or len(patchs) != 1:
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : un seul patch interlingua attendu")
    patch = patchs[0]
    if (not isinstance(patch, dict) or set(patch) != CLES_PATCH
            or patch.get("position") != 0 or patch.get("raison") != "interlingua"
            or patch.get("contenu") != {"type": "unite", "position": 0}
            or not isinstance(patch.get("ecart"), str)):
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : patch interlingua invalide")
    try:
        payload = json.loads(patch["ecart"])
    except (TypeError, ValueError) as exc:
        raise Refus("INTERLINGUA_INVALIDE", f"corps RSN : payload illisible : {exc}") from exc
    if not isinstance(payload, dict):
        raise Refus("INTERLINGUA_INVALIDE", "corps RSN : payload objet attendu")
    return payload


def _objet_depuis_payload(payload: Any) -> dict:
    if not isinstance(payload, dict) or set(payload) != CLES_PAYLOAD:
        raise Refus("INTERLINGUA_INVALIDE", "payload interlingua : clés fermées attendues")
    if payload.get("schema") != SCHEMA:
        raise Refus("INTERLINGUA_INVALIDE", "payload interlingua : schema inconnu")
    return _construire(payload["type_semantique"], payload["corps"],
                       payload["annotations"], payload["provenance"],
                       payload["dictionnaire"], payload["version"])


def deprojet_rsn(corps: Any) -> dict:
    """Inverse de `projeter_rsn` : reconstruit et valide l'objet interlingua."""
    payload = _extraire_payload(corps)
    return _objet_depuis_payload(payload)


def vers_socle(obj: Any) -> dict:
    """Adapte vers un objet `drave.objet` du socle (champs fermés du socle).

    Le corps est la projection RSN réversible ; `annotation["interlingua"]` documente
    et conserve fidèlement les annotations multiples, le type, la provenance, la version
    et le dictionnaire complets ; `id`/`sha256` restent ceux du corps socle.
    """
    o = valider_objet(obj)
    corps = projeter_rsn(o)
    sha = empreinte_socle(corps)
    annotation = valide_annotation_socle({
        "interlingua": {
            "schema": o["schema"],
            "type_semantique": o["type_semantique"],
            "annotations": o["annotations"],
            "provenance": o["provenance"],
            "version": o["version"],
            "dictionnaire": o["dictionnaire"],
            "id": o["id"],
            "sha256": o["sha256"],
        }
    })
    prov_socle = {
        "operateur": "interlingua",
        "source": o["provenance"]["source"],
        "dictionnaire": "interlingua",
        "dictionnaire_version": str(VERSION_DICTIONNAIRE),
    }
    if "date" in o["provenance"]:
        prov_socle["date"] = o["provenance"]["date"]
    socle_obj = {
        "schema": "drave.objet",
        "version": 1,
        "id": "sha256:" + sha,
        "sha256": sha,
        "corps": corps,
        "annotation": annotation,
        "provenance": prov_socle,
        "dictionnaire": {"nom": "interlingua", "version": str(VERSION_DICTIONNAIRE)},
    }
    return _valeur_neutre(socle_obj, "objet.socle", "INTERLINGUA_INVALIDE")


def depuis_socle(objet_socle: Any) -> dict:
    """Adapte un objet socle vers l'interlingua (aller-retour fidèle avec `vers_socle`).

    Si `annotation["interlingua"]` est présent, il est confronté au payload du corps ;
    sinon un corps projeté est relu ; sinon l'objet socle générique est adapté en
    `document` (type `note` pour l'annotation socle, provenance/opérateur conservée).
    """
    if not isinstance(objet_socle, dict) or set(objet_socle) != CLES_SOCLE:
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : clés fermées attendues")
    if objet_socle.get("schema") != "drave.objet" or objet_socle.get("version") != 1 \
            or isinstance(objet_socle.get("version"), bool):
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : schema/version inconnus")
    corps = _valeur_neutre(objet_socle.get("corps"), "corps.socle", "INTERLINGUA_INVALIDE")
    if not isinstance(corps, dict):
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : corps objet attendu")
    try:
        sha = empreinte_socle(corps)
    except Refus as exc:
        raise Refus("INTERLINGUA_INVALIDE", f"objet socle : corps invalide : {exc}") from exc
    if objet_socle.get("sha256") != sha or objet_socle.get("id") != "sha256:" + sha:
        raise Refus("HASH_INCOHERENT", "objet socle : sha256/id ne correspondent pas au corps")
    annotation = objet_socle.get("annotation")
    if annotation is None:
        annotation = {}
    if not isinstance(annotation, dict):
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : annotation objet attendue")
    prov_socle = objet_socle.get("provenance")
    if not isinstance(prov_socle, dict):
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : provenance objet attendue")
    dref = objet_socle.get("dictionnaire")
    if (not isinstance(dref, dict) or set(dref) != {"nom", "version"}
            or not isinstance(dref.get("nom"), str) or not isinstance(dref.get("version"), str)):
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : référence de dictionnaire invalide")
    payload_corps = None
    try:
        payload_corps = _extraire_payload(corps)
    except Refus:
        payload_corps = None
    marqueur = annotation.get("interlingua")
    if isinstance(marqueur, dict):
        if payload_corps is None:
            corps_sem = marqueur.get("corps")
            if not isinstance(corps_sem, dict):
                raise Refus("INTERLINGUA_INVALIDE",
                            "objet socle : corps sémantique absent du marqueur")
        else:
            corps_sem = payload_corps["corps"]
        payload = {
            "schema": marqueur.get("schema", SCHEMA),
            "type_semantique": marqueur.get("type_semantique"),
            "corps": corps_sem,
            "annotations": marqueur.get("annotations"),
            "provenance": marqueur.get("provenance"),
            "version": marqueur.get("version"),
            "dictionnaire": marqueur.get("dictionnaire"),
        }
        if payload_corps is not None and _canon_json(payload) != _canon_json(payload_corps):
            raise Refus("INTERLINGUA_INVALIDE",
                        "objet socle : annotation interlingua et corps divergent")
        obj = _objet_depuis_payload(payload)
        if "sha256" in marqueur and marqueur["sha256"] != obj["sha256"]:
            raise Refus("HASH_INCOHERENT", "objet socle : sha256 interlingua incohérent")
        if "id" in marqueur and marqueur["id"] != obj["id"]:
            raise Refus("HASH_INCOHERENT", "objet socle : id interlingua incohérent")
        return obj
    if payload_corps is not None:
        return _objet_depuis_payload(payload_corps)
    source = prov_socle.get("operateur")
    if not isinstance(source, str) or not source.strip():
        source = prov_socle.get("source")
    if not isinstance(source, str) or not source.strip():
        raise Refus("INTERLINGUA_INVALIDE", "objet socle : provenance sans source")
    provenance = {"source": source}
    if isinstance(prov_socle.get("date"), str) and prov_socle["date"].strip():
        provenance["date"] = prov_socle["date"]
    annotations = []
    if annotation:
        annotations.append({
            "role": "note", "valeur": annotation,
            "source": "socle", "confiance": 1.0,
        })
    return creer_objet("document", corps, annotations, provenance,
                       dictionnaire_interlingua(), 1)
