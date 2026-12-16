#!/usr/bin/env python3
"""diagnostic.py — A26 : diagnostic de santé du système de modules du programme I.

Agrège les invariants vérifiables sans réseau ni modèle : registre des formats, modules
(chaque format/action routé), schémas JSON, commandes du routeur, dictionnaire du socle,
capacités. Rend un rapport `drave.diagnostic` avec des contrôles nommés ; un échec est
explicite (pas de vert silencieux). CLI : `--porte` (0/1) ou `--json`.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402


def _controle(controles: list[dict], nom: str, ok: bool, detail: str = "") -> None:
    controles.append({"controle": nom, "ok": bool(ok), "detail": detail})


def diagnostic() -> dict:
    controles: list[dict] = []
    try:
        formats = F.formats_ids()
        _controle(controles, "formats_registre", len(formats) > 0 and len(set(formats)) == len(formats),
                  f"{len(formats)} formats : {', '.join(formats)}")
        mods = M.ids()
        _controle(controles, "modules_presents", len(mods) > 0, f"{len(mods)} modules")
        for fid in formats:
            r = M.route({"format": fid})
            _controle(controles, f"route_format:{fid}", bool(r["ok"] and r.get("module") == f"format.{fid}"),
                      str(r.get("module") or r.get("refus")))
        for act in A.capacites_ids():
            r = M.route({"action": act})
            _controle(controles, f"route_action:{act}", bool(r["ok"] and r.get("module")),
                      str(r.get("module") or r.get("refus")))
        schemas = V.charger_schemas()
        _controle(controles, "schemas_charges", len(schemas) >= 15, f"{len(schemas)} schémas")
        schemas_ok = all(isinstance(d, dict) and d.get("type") == "object" and "required" in d
                         and "properties" in d for d in schemas.values())
        _controle(controles, "schemas_bien_formes", schemas_ok, "type object + required + properties")
        _controle(controles, "commandes_routeur", len(C.COMMANDES) >= 30
                  and all(callable(f) for f in C.COMMANDES.values()),
                  f"{len(C.COMMANDES)} commandes")
        dico = SOC.charger_dictionnaire()
        SOC.valide_dictionnaire(dico)
        v = SOC.version_dictionnaire(dico)
        _controle(controles, "dictionnaire_valide", bool(v and len(v) == 64),
                  f"{dico.get('nom')} · {v[:16]}…")
        _controle(controles, "refus_nomme_socle",
                  _refus_dictionnaire_invalide(),
                  "dictionnaire invalide → DICTIONNAIRE_INVALIDE")
    except Exception as exc:  # noqa: BLE001
        _controle(controles, "exception", False, f"{type(exc).__name__}: {exc}")
    return {"schema": "drave.diagnostic", "version": 1, "ok": all(c["ok"] for c in controles),
            "controles": controles, "n_ok": sum(1 for c in controles if c["ok"]),
            "n_total": len(controles)}


def _refus_dictionnaire_invalide() -> bool:
    try:
        SOC.valide_dictionnaire({"schema": "drave.dictionnaire", "version": 1})
        return False
    except SOC.Refus as exc:
        return exc.code == "DICTIONNAIRE_INVALIDE"


def porte() -> int:
    d = diagnostic()
    if d["ok"]:
        print(f"  ✅ porte diagnostic verte : {d['n_ok']}/{d['n_total']} contrôles")
        return 0
    for c in d["controles"]:
        if not c["ok"]:
            print(f"  ❌ {c['controle']} : {c['detail']}")
    return 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    d = diagnostic()
    print(json.dumps(d, ensure_ascii=False, indent=1))
    return 0 if d["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
