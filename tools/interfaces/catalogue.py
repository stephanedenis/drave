#!/usr/bin/env python3
"""catalogue.py — A61 : catalogue agrégé des contrats du programme I.

Agrège, sans aucune logique métier nouvelle, les registres existants :

- `formats` : les ids de `formats.formats_ids()` avec leurs capacités ;
- `modules` : les ids de `modules.ids()` avec domaine, régime, ports et schémas ;
- `capacites` : les ids de `actions.capacites_ids()` avec domaine, verbe et permissions ;
- `commandes` : `sorted(commandes.COMMANDES)` et son nombre ;
- `schemas` : les clés de `validation.charger_schemas()` (y compris `nom@version`) ;
- `resume` : les cinq compteurs ;
- `versions` : version du dictionnaire socle (via `socle.charger_dictionnaire()` et
  `socle.version_dictionnaire()`) et versions des registres.

Usage :
  python3 -m tools.interfaces.catalogue --json
  python3 -m tools.interfaces.catalogue --porte
  python3 -m tools.interfaces.catalogue --mesure reports/catalogue.json
"""
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import re
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import socle as S  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
SCHEMA = "drave.catalogue"
VERSION = 1
MIN_COMMANDES = 34
MIN_SCHEMAS = 15


def _version_registre(chemin: pathlib.Path) -> Any:
    """Version déclarée dans un registre JSON (agrégation seule, sans validation nouvelle)."""
    data = json.loads(chemin.read_text(encoding="utf-8"))
    return data.get("version")


def construire() -> dict:
    """Construit le catalogue `drave.catalogue` version 1 à partir des registres existants."""
    registre_formats = F.charger_registre()
    par_format = {f["id"]: f for f in registre_formats["formats"]}
    formats = [{"id": fid, "capacites": copy.deepcopy(par_format[fid]["capacites"])}
               for fid in F.formats_ids()]

    modules = []
    par_module = {m["id"]: m for m in M.charger_modules()}
    for mid in M.ids():
        m = par_module[mid]
        modules.append({
            "id": m["id"],
            "domaine": copy.deepcopy(m["domaine"]),
            "regime": m["regime"],
            "ports": copy.deepcopy(m["ports"]),
            "schemas": list(m["schemas"]),
        })

    capacites = []
    par_capacite = {c["id"]: c for c in A.charger_capacites()}
    for cid in A.capacites_ids():
        c = par_capacite[cid]
        capacites.append({
            "id": c["id"],
            "domaine": c["domaine"],
            "verbe": c["verbe"],
            "permissions": list(c["permissions"]),
        })

    commandes = sorted(C.COMMANDES)
    schemas = sorted(V.charger_schemas())
    dico = S.charger_dictionnaire()
    versions = {
        "formats": registre_formats.get("version"),
        "modules": _version_registre(M.MODULES_PATH),
        "capacites": _version_registre(A.CAPACITES_PATH),
        "dictionnaire": S.version_dictionnaire(dico),
        "nom_dictionnaire": dico["nom"],
    }
    resume = {
        "n_formats": len(formats),
        "n_modules": len(modules),
        "n_capacites": len(capacites),
        "n_commandes": len(commandes),
        "n_schemas": len(schemas),
    }
    return {
        "schema": SCHEMA,
        "version": VERSION,
        "formats": formats,
        "modules": modules,
        "capacites": capacites,
        "commandes": commandes,
        "schemas": schemas,
        "resume": resume,
        "versions": versions,
    }


def verifier(catalogue: Any) -> list[str]:
    """Vérifie un catalogue ; rend la liste des erreurs (vide si tout est cohérent)."""
    erreurs: list[str] = []
    if not isinstance(catalogue, dict):
        return ["catalogue : objet attendu"]
    if catalogue.get("schema") != SCHEMA:
        erreurs.append(f"schéma attendu : {SCHEMA!r}, reçu {catalogue.get('schema')!r}")
    if catalogue.get("version") != VERSION:
        erreurs.append(f"version attendue : {VERSION}, reçue {catalogue.get('version')!r}")

    # -- formats : non vide, sans doublon, connus ------------------------------
    formats = catalogue.get("formats")
    formats_ids: list[str] = []
    if not isinstance(formats, list) or not formats:
        erreurs.append("formats : liste non vide attendue")
    else:
        for i, f in enumerate(formats):
            if not isinstance(f, dict) or not isinstance(f.get("id"), str) or not f["id"]:
                erreurs.append(f"format {i} : id textuel non vide attendu")
                continue
            formats_ids.append(f["id"])
            if not isinstance(f.get("capacites"), dict):
                erreurs.append(f"format {f['id']} : capacités objet attendues")
        doublons = sorted({x for x in formats_ids if formats_ids.count(x) > 1})
        if doublons:
            erreurs.append(f"formats dupliqués : {doublons}")
        connus = set(F.formats_ids())
        inconnus = sorted(set(formats_ids) - connus)
        if inconnus:
            erreurs.append(f"formats inconnus : {inconnus}")
        manquants = sorted(connus - set(formats_ids))
        if manquants:
            erreurs.append(f"formats absents du catalogue : {manquants}")

    # -- capacites : ids textuels -------------------------------------------------
    capacites = catalogue.get("capacites")
    capacites_ids: list[str] = []
    if not isinstance(capacites, list) or not capacites:
        erreurs.append("capacites : liste non vide attendue")
    else:
        for i, c in enumerate(capacites):
            if not isinstance(c, dict) or not isinstance(c.get("id"), str) or not c["id"]:
                erreurs.append(f"capacité {i} : id textuel non vide attendu")
                continue
            capacites_ids.append(c["id"])
            for cle in ("domaine", "verbe"):
                if not isinstance(c.get(cle), str) or not c[cle]:
                    erreurs.append(f"capacité {c['id']} : {cle} textuel attendu")
            if not isinstance(c.get("permissions"), list):
                erreurs.append(f"capacité {c['id']} : permissions liste attendue")
        doublons = sorted({x for x in capacites_ids if capacites_ids.count(x) > 1})
        if doublons:
            erreurs.append(f"capacités dupliquées : {doublons}")

    # -- modules : couvrent tous les formats et toutes les actions -------------
    modules = catalogue.get("modules")
    formats_couverts: set[str] = set()
    actions_couvertes: set[str] = set()
    if not isinstance(modules, list) or not modules:
        erreurs.append("modules : liste non vide attendue")
    else:
        ids_modules: list[str] = []
        for i, m in enumerate(modules):
            if not isinstance(m, dict) or not isinstance(m.get("id"), str) or not m["id"]:
                erreurs.append(f"module {i} : id textuel non vide attendu")
                continue
            ids_modules.append(m["id"])
            if m.get("regime") not in M.REGIMES:
                erreurs.append(f"module {m['id']} : régime inconnu {m.get('regime')!r}")
            ports = m.get("ports")
            if not isinstance(ports, dict) or set(ports) != {"entree", "sortie"}:
                erreurs.append(f"module {m['id']} : ports fermés attendus")
            if not isinstance(m.get("schemas"), list):
                erreurs.append(f"module {m['id']} : schemas liste attendue")
            domaine = m.get("domaine")
            if not isinstance(domaine, dict):
                erreurs.append(f"module {m['id']} : domaine objet attendu")
                continue
            for cle, cible in (("formats", formats_couverts), ("actions", actions_couvertes)):
                valeurs = domaine.get(cle)
                if not isinstance(valeurs, list) or any(not isinstance(x, str) for x in valeurs):
                    erreurs.append(f"module {m['id']} : domaine.{cle} = liste de chaînes")
                    continue
                cible.update(valeurs)
        doublons = sorted({x for x in ids_modules if ids_modules.count(x) > 1})
        if doublons:
            erreurs.append(f"modules dupliqués : {doublons}")
        for fid in formats_ids:
            if fid not in formats_couverts:
                erreurs.append(f"modules ne couvrent pas le format {fid!r}")
        for cid in capacites_ids:
            if cid not in actions_couvertes:
                erreurs.append(f"modules ne couvrent pas l'action {cid!r}")
        formats_inconnus = sorted(formats_couverts - set(formats_ids))
        if formats_inconnus:
            erreurs.append(f"formats cités par les modules hors catalogue : {formats_inconnus}")
        actions_inconnues = sorted(actions_couvertes - set(capacites_ids))
        if actions_inconnues:
            erreurs.append(f"actions citées par les modules hors catalogue : {actions_inconnues}")

    # -- commandes : au moins 34, triées, toutes callables ---------------------
    commandes = catalogue.get("commandes")
    if not isinstance(commandes, list):
        erreurs.append("commandes : liste attendue")
    else:
        if len(commandes) < MIN_COMMANDES:
            erreurs.append(f"commandes : au moins {MIN_COMMANDES} attendues, "
                           f"{len(commandes)} reçues")
        if any(not isinstance(x, str) for x in commandes):
            erreurs.append("commandes : noms textuels attendus")
        else:
            if commandes != sorted(commandes):
                erreurs.append("commandes : liste triée attendue")
            doublons = sorted({x for x in commandes if commandes.count(x) > 1})
            if doublons:
                erreurs.append(f"commandes dupliquées : {doublons}")
            for nom in commandes:
                fonction = C.COMMANDES.get(nom)
                if fonction is None or not callable(fonction):
                    erreurs.append(f"commande absente ou non callable : {nom!r}")
            manquantes = sorted(set(C.COMMANDES) - set(commandes))
            if manquantes:
                erreurs.append(f"commandes absentes du catalogue : {manquantes}")

    # -- schémas : au moins 15, clés chargées (avec @version) ------------------
    schemas = catalogue.get("schemas")
    if not isinstance(schemas, list):
        erreurs.append("schemas : liste attendue")
    else:
        if len(schemas) < MIN_SCHEMAS:
            erreurs.append(f"schémas : au moins {MIN_SCHEMAS} attendus, {len(schemas)} reçus")
        if any(not isinstance(x, str) for x in schemas):
            erreurs.append("schemas : clés textuelles attendues")
        else:
            if schemas != sorted(schemas):
                erreurs.append("schemas : liste triée attendue")
            doublons = sorted({x for x in schemas if schemas.count(x) > 1})
            if doublons:
                erreurs.append(f"schémas dupliqués : {doublons}")
            if not any("@" in x for x in schemas):
                erreurs.append("schemas : clés versionnées nom@version attendues")
            vivants = V.charger_schemas()
            if len(vivants) < MIN_SCHEMAS:
                erreurs.append(f"schémas chargés : au moins {MIN_SCHEMAS} attendus, "
                               f"{len(vivants)} reçus")
            if set(schemas) != set(vivants):
                erreurs.append("schemas : clés différentes de validation.charger_schemas()")

    # -- resume : compteurs cohérents avec les listes ---------------------------
    resume = catalogue.get("resume")
    if not isinstance(resume, dict):
        erreurs.append("resume : objet attendu")
    else:
        attendus = {
            "n_formats": len(formats) if isinstance(formats, list) else 0,
            "n_modules": len(modules) if isinstance(modules, list) else 0,
            "n_capacites": len(capacites) if isinstance(capacites, list) else 0,
            "n_commandes": len(commandes) if isinstance(commandes, list) else 0,
            "n_schemas": len(schemas) if isinstance(schemas, list) else 0,
        }
        for cle, attendu in attendus.items():
            if resume.get(cle) != attendu:
                erreurs.append(f"resume.{cle} : {attendu} attendu, reçu {resume.get(cle)!r}")

    # -- versions : dictionnaire socle valide, version 64 hexadécimaux ---------
    versions = catalogue.get("versions")
    if not isinstance(versions, dict):
        erreurs.append("versions : objet attendu")
    else:
        version = versions.get("dictionnaire")
        if not isinstance(version, str) or not SHA256_RE.fullmatch(version):
            erreurs.append("versions.dictionnaire : 64 hexadécimaux attendus")
        try:
            dico = S.charger_dictionnaire()
            version_vivante = S.version_dictionnaire(dico)
        except Exception as exc:  # noqa: BLE001 — refus nommé du socle
            erreurs.append(f"dictionnaire socle invalide : {exc}")
        else:
            if version != version_vivante:
                erreurs.append("versions.dictionnaire : version différente du dictionnaire socle")
    return erreurs


def porte() -> int:
    """La porte A61 : catalogue cohérent, versé et déterministe."""
    c1 = construire()
    c2 = construire()
    erreurs = verifier(c1)
    if c1 != c2:
        erreurs.append("catalogue non déterministe : deux constructions diffèrent")
    if erreurs:
        for e in erreurs:
            print(f"  ❌ {e}")
        return 1
    r = c1["resume"]
    print(f"  ✅ porte catalogue verte : {r['n_formats']} formats, {r['n_modules']} modules, "
          f"{r['n_capacites']} capacités, {r['n_commandes']} commandes, "
          f"{r['n_schemas']} schémas, dictionnaire {c1['versions']['dictionnaire'][:16]}…")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true", help="affiche le catalogue JSON")
    ap.add_argument("--porte", action="store_true", help="vérifie le catalogue")
    ap.add_argument("--mesure", metavar="JSON", default=None,
                    help="écrit le catalogue JSON dans FICHIER")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.json:
        c = construire()
        print(json.dumps(c, ensure_ascii=False, indent=1))
        return 0
    if a.mesure:
        c = construire()
        path = pathlib.Path(a.mesure)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        r = c["resume"]
        print(f"  catalogue : {r['n_formats']} formats · {r['n_modules']} modules · "
              f"{r['n_capacites']} capacités · {r['n_commandes']} commandes · "
              f"{r['n_schemas']} schémas")
        print(f"  dictionnaire {c['versions']['dictionnaire'][:16]}…")
        print(f"  écrit : {path}")
        return 0
    print("usage : --json | --porte | --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
