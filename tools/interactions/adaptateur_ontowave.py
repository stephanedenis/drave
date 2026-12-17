#!/usr/bin/env python3
"""adaptateur_ontowave.py — I12 : vue neutre OntoWave du socle (cible absente).

**C'est une vue, pas un remplacement ni un format de stockage.** OntoWave (cible
d'affichage, D9) est absent : ce module produit seulement un graphe JSON neutre,
déterministe et vérifiable, qui expose les objets du socle sans logique métier,
sans exécution et sans format dans le corps. Aucune règle de décodage n'y est
réimplémentée : les objets sont validés par le socle puis projetés en nœuds et
arêtes triés.

Contrat de sortie :

    {
      "schema": "drave.vue_ontowave",
      "version": 1,
      "noeuds": [ {"id": ..., "type": "objet|dictionnaire|annotation|token",
                   "attributs": {...}}, ... ],        # triés par id
      "aretes": [ {"type": ..., "de": ..., "vers": ...}, ... ],  # triées
      "meta": {"source": "socle", "cible_ontowave": "absente",
               "dictionnaire": {"nom": ..., "version": ...},
               "nb_objets": ..., "nb_noeuds": ..., "nb_aretes": ...,
               "empreinte": "<sha256 de la vue sans empreinte>"}
    }

Refus nommés : `VUE_INVALIDE` (vue/socle incohérent, empreinte fausse, entrée
invalide), `DICTIONNAIRE_INVALIDE`, `OBJET_INVALIDE`, `HASH_INVALIDE`,
`ANNOTATION_INVALIDE`, et les codes du socle propagés par le décodage de contrôle.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, empreinte, valide_annotation, valide_corps,
)
from tools.interactions.socle import (  # noqa: E402
    Socle, valide_dictionnaire, version_dictionnaire,
)

SCHEMA = "drave.vue_ontowave"
VERSION = 1
CLES_VUE = {"schema", "version", "noeuds", "aretes", "meta"}
CLES_NOEUD = {"id", "type", "attributs"}
CLES_ARETE = {"type", "de", "vers"}
TYPES_NOEUD = {"objet", "dictionnaire", "annotation", "token"}
TYPES_ARETE = {"reference", "annote", "definit", "utilise", "ecart"}


def _canon_json_annotation(valeur: Any) -> str:
    """JSON canonique tolérant aux flottants (ceux de l'annotation uniquement)."""
    try:
        return json.dumps(valeur, ensure_ascii=False, sort_keys=True,
                          separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError, OverflowError, UnicodeEncodeError) as exc:
        raise Refus("ANNOTATION_INVALIDE", f"annotation non sérialisable : {exc}") from exc


def _empreinte_vue(schema: str, version: int, noeuds: list, aretes: list,
                   meta: dict) -> str:
    """Empreinte vérifiable : SHA-256 du JSON canonique de la vue sans `empreinte`."""
    corps = {
        "schema": schema, "version": version,
        "noeuds": noeuds, "aretes": aretes,
        "meta": {k: v for k, v in meta.items() if k != "empreinte"},
    }
    try:
        texte = _canon_json_annotation(corps)
    except Refus as exc:
        raise Refus("VUE_INVALIDE", exc.message) from exc
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def vue_ontowave(socle: Any) -> dict:
    """Rend la vue neutre, déterministe et vérifiable d'un Socle.

    Toute entrée invalide (socle factice, dictionnaire, objet, hash, annotation,
    unité/patch) est refusée nommément ; rien n'est réparé.
    """
    if not isinstance(socle, Socle):
        raise Refus("VUE_INVALIDE", "Socle attendu")
    try:
        dico = valide_dictionnaire(socle.dictionnaire)
        version = version_dictionnaire(dico)
        objets = socle.objets()
    except Refus:
        raise
    except Exception as exc:
        raise Refus("VUE_INVALIDE", f"socle illisible : {exc}") from exc
    if not isinstance(objets, list):
        raise Refus("VUE_INVALIDE", "objets du socle = liste attendue")
    structures = dico["noyau"]["structures"]
    contenus = dico["nipada"]["contenus"]

    noeuds: dict[str, dict] = {}
    aretes: list[dict] = []

    def ajouter_noeud(noeud_id: str, type_: str, attributs: dict) -> None:
        if noeud_id in noeuds:
            return
        noeuds[noeud_id] = {"id": noeud_id, "type": type_, "attributs": attributs}

    def ajouter_arete(type_: str, de: str, vers: str, position: int | None = None) -> None:
        a = {"type": type_, "de": de, "vers": vers}
        if position is not None:
            a["position"] = position
        aretes.append(a)

    id_dico = "dictionnaire"
    ajouter_noeud(id_dico, "dictionnaire",
                  {"nom": dico["nom"], "version": version})
    for source, table in (("noyau", structures), ("nipada", contenus)):
        for indice, token in enumerate(table):
            if not isinstance(token, str):
                raise Refus("DICTIONNAIRE_INVALIDE",
                            f"token non textuel : {source}[{indice}]")
            nid = f"token:{source}:{indice}"
            ajouter_noeud(nid, "token",
                          {"source": source, "indice": indice, "valeur": token})
            ajouter_arete("definit", id_dico, nid)

    ids_objets: set[str] = set()
    for obj in sorted(objets, key=lambda o: o.get("id", "") if isinstance(o, dict) else ""):
        if not isinstance(obj, dict):
            raise Refus("OBJET_INVALIDE", "objet non dictionnaire")
        if set(obj) != {"schema", "version", "id", "sha256", "corps", "annotation",
                        "provenance", "dictionnaire"}:
            raise Refus("OBJET_INVALIDE", "objet : clés fermées attendues")
        if obj.get("schema") != "drave.objet" or obj.get("version") != 1:
            raise Refus("OBJET_INVALIDE", "objet : schema/version inconnus")
        sha = obj.get("sha256")
        if (not isinstance(sha, str) or len(sha) != 64
                or any(c not in "0123456789abcdef" for c in sha)
                or obj.get("id") != "sha256:" + sha):
            raise Refus("HASH_INVALIDE", "objet : sha256/id incohérents")
        oid = obj["id"]
        if oid in ids_objets:
            raise Refus("OBJET_INVALIDE", f"objet dupliqué : {oid}")
        corps = obj.get("corps")
        if not isinstance(corps, dict):
            raise Refus("OBJET_INVALIDE", f"objet {oid} : corps attendu")
        valide_corps(corps)
        try:
            calcule = empreinte(corps)
        except (UnicodeEncodeError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("OBJET_INVALIDE", f"objet {oid} : corps non sérialisable") from exc
        if calcule != sha:
            raise Refus("HASH_INVALIDE", f"objet {oid} : empreinte du corps ≠ sha256")
        annotation = obj.get("annotation")
        if not isinstance(annotation, dict):
            raise Refus("ANNOTATION_INVALIDE", f"objet {oid} : annotation non objet")
        annotation = valide_annotation(annotation)
        _canon_json_annotation(annotation)
        dref = obj.get("dictionnaire")
        if (not isinstance(dref, dict) or set(dref) != {"nom", "version"}
                or dref.get("nom") != dico["nom"] or dref.get("version") != version):
            raise Refus("OBJET_INVALIDE",
                        f"objet {oid} : référence de dictionnaire incohérente")
        # contrôle complet (unités, patchs, décodage) par le socle, sans réimplémentation
        decode = socle.decoder(obj, dico)
        if not decode.get("ok"):
            refus = decode.get("refus") or {}
            raise Refus(refus.get("code", "OBJET_INVALIDE"),
                        refus.get("message", f"objet {oid} invalidé par le socle"))
        ids_objets.add(oid)
        unites = corps.get("unites")
        patchs = corps.get("patchs")
        if not isinstance(unites, list) or not isinstance(patchs, list):
            raise Refus("OBJET_INVALIDE", f"objet {oid} : unites/patchs = listes attendues")
        ajouter_noeud(oid, "objet",
                      {"sha256": sha, "nb_unites": len(unites), "nb_patchs": len(patchs)})
        ajouter_arete("reference", oid, id_dico)
        aid = "annotation:" + oid
        ajouter_noeud(aid, "annotation",
                      {"objet": oid, "champs": annotation})
        ajouter_arete("annote", oid, aid)
        for i, u in enumerate(unites):
            if not isinstance(u, dict):
                raise Refus("OBJET_INVALIDE", f"objet {oid} : unité {i} non objet")
            if set(u) == {"source", "indice"}:
                source = u["source"]
                indice = u["indice"]
                if (source not in ("noyau", "nipada")
                        or not isinstance(indice, int) or isinstance(indice, bool)
                        or not (0 <= indice < len(structures if source == "noyau" else contenus))):
                    raise Refus("OBJET_INVALIDE", f"objet {oid} : unité {i} invalide")
                ajouter_arete("utilise", oid, f"token:{source}:{indice}", i)
            elif set(u) == {"litteral"}:
                v = u["litteral"]
                if (not isinstance(v, dict) or set(v) != {"patch"}
                        or not isinstance(v.get("patch"), int) or isinstance(v.get("patch"), bool)):
                    raise Refus("PATCH_INCONNU", f"objet {oid} : unité {i} sans patch valide")
                idx = v["patch"]
                if idx < 0 or idx >= len(patchs) or not isinstance(patchs[idx], dict):
                    raise Refus("PATCH_INCONNU", f"objet {oid} : patch {idx} inconnu")
                ecart = patchs[idx].get("ecart")
                if not isinstance(ecart, str):
                    raise Refus("PATCH_INCONNU", f"objet {oid} : patch {idx} sans écart")
                nid = f"token:patch:{oid}:{idx}"
                ajouter_noeud(nid, "token",
                              {"source": "patch", "indice": idx, "valeur": ecart})
                ajouter_arete("ecart", oid, nid, i)
            else:
                raise Refus("OBJET_INVALIDE", f"objet {oid} : unité {i} inconnue")

    liste_noeuds = [noeuds[k] for k in sorted(noeuds)]
    liste_aretes = sorted(
        aretes,
        key=lambda a: (a["type"], a["de"], a["vers"],
                       -1 if "position" not in a else a["position"]),
    )
    meta = {
        "source": "socle",
        "cible_ontowave": "absente",
        "dictionnaire": {"nom": dico["nom"], "version": version},
        "nb_objets": len(ids_objets),
        "nb_noeuds": len(liste_noeuds),
        "nb_aretes": len(liste_aretes),
    }
    meta["empreinte"] = _empreinte_vue(SCHEMA, VERSION, liste_noeuds, liste_aretes, meta)
    return {
        "schema": SCHEMA, "version": VERSION,
        "noeuds": liste_noeuds, "aretes": liste_aretes, "meta": meta,
    }


def verifier_vue(vue: Any) -> bool:
    """Vérifie la structure et l'empreinte d'une vue ; refuse nommément sinon."""
    if not isinstance(vue, dict) or set(vue) != CLES_VUE:
        raise Refus("VUE_INVALIDE", "vue : clés fermées attendues")
    if vue.get("schema") != SCHEMA or vue.get("version") != VERSION:
        raise Refus("VUE_INVALIDE", "vue : schema/version inconnus")
    noeuds, aretes, meta = vue.get("noeuds"), vue.get("aretes"), vue.get("meta")
    if not isinstance(noeuds, list) or not isinstance(aretes, list) or not isinstance(meta, dict):
        raise Refus("VUE_INVALIDE", "vue : noeuds/aretes = listes et meta = objet attendus")
    if not isinstance(meta.get("empreinte"), str):
        raise Refus("VUE_INVALIDE", "vue : empreinte absente")
    ids: set[str] = set()
    precedents: str | None = None
    for n in noeuds:
        if not isinstance(n, dict) or set(n) != CLES_NOEUD:
            raise Refus("VUE_INVALIDE", "vue : nœud fermé attendu")
        if not isinstance(n.get("id"), str) or not n["id"]:
            raise Refus("VUE_INVALIDE", "vue : nœud sans id")
        if n.get("type") not in TYPES_NOEUD:
            raise Refus("VUE_INVALIDE", f"vue : type de nœud inconnu : {n.get('type')!r}")
        if not isinstance(n.get("attributs"), dict):
            raise Refus("VUE_INVALIDE", f"vue : attributs non objet pour {n['id']}")
        if n["id"] in ids:
            raise Refus("VUE_INVALIDE", f"vue : nœud dupliqué : {n['id']}")
        if precedents is not None and n["id"] < precedents:
            raise Refus("VUE_INVALIDE", "vue : nœuds non triés par id")
        precedents = n["id"]
        ids.add(n["id"])
    cle_prec: tuple | None = None
    for a in aretes:
        if not isinstance(a, dict) or not CLES_ARETE.issubset(set(a)):
            raise Refus("VUE_INVALIDE", "vue : arête fermée attendue")
        if set(a) - {"position"} != CLES_ARETE:
            raise Refus("VUE_INVALIDE", "vue : arête avec clés inconnues")
        if a.get("type") not in TYPES_ARETE:
            raise Refus("VUE_INVALIDE", f"vue : type d'arête inconnu : {a.get('type')!r}")
        if a.get("de") not in ids or a.get("vers") not in ids:
            raise Refus("VUE_INVALIDE", "vue : arête vers un nœud inconnu")
        pos = a.get("position")
        if pos is not None and (not isinstance(pos, int) or isinstance(pos, bool) or pos < 0):
            raise Refus("VUE_INVALIDE", "vue : position d'arête invalide")
        cle = (a["type"], a["de"], a["vers"], -1 if pos is None else pos)
        if cle_prec is not None and cle < cle_prec:
            raise Refus("VUE_INVALIDE", "vue : arêtes non triées")
        cle_prec = cle
    attendue = _empreinte_vue(SCHEMA, VERSION, noeuds, aretes, meta)
    if meta["empreinte"] != attendue:
        raise Refus("VUE_INVALIDE", "vue : empreinte incohérente")
    if meta.get("nb_noeuds") != len(noeuds) or meta.get("nb_aretes") != len(aretes):
        raise Refus("VUE_INVALIDE", "vue : compteurs incohérents")
    return True


def main(argv: list[str] | None = None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args(argv)
    if a.demo:
        socle = Socle()
        socle.enregistrer("Le chat dort.", langue="fr")
        vue = vue_ontowave(socle)
        verifier_vue(vue)
        print(json.dumps({"noeuds": len(vue["noeuds"]), "aretes": len(vue["aretes"]),
                          "empreinte": vue["meta"]["empreinte"]}, ensure_ascii=False))
        return 0
    print("usage : --demo")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
