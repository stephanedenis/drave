#!/usr/bin/env python3
"""verifier_modele_local.py — vérifie les prérequis locaux du harnais hors-ligne Drave.

Contrôle le manifeste `tools/modeles_locaux.json` : présence des GGUF, taille exacte,
SHA-256 optionnel (`--sha`, long sur 18 Go), licence déclarée, binaire llama-server ;
aucun accès réseau, aucune écriture. Sortie JSON ou texte, code 0 si tout est prêt.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
MANIFESTE_DEFAUT = RACINE / "tools/modeles_locaux.json"


def sha256_fichier(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloc in iter(lambda: f.read(8 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def verifier(manifeste: pathlib.Path = MANIFESTE_DEFAUT, avec_sha: bool = False) -> dict:
    d = json.loads(manifeste.read_text(encoding="utf-8"))
    if not isinstance(d, dict) or d.get("schema") != "drave.modeles-locaux":
        raise SystemExit("manifeste invalide (schema drave.modeles-locaux attendu)")
    resultats = []
    for m in d.get("modeles", []):
        p = pathlib.Path(m.get("chemin", ""))
        r = {"nom": m.get("nom"), "chemin": str(p), "licence": m.get("licence"),
             "present": p.is_file()}
        if r["present"]:
            r["octets"] = p.stat().st_size
            r["taille_ok"] = r["octets"] == m.get("octets")
            if avec_sha and m.get("sha256"):
                r["sha_ok"] = sha256_fichier(p) == m["sha256"]
            elif avec_sha:
                r["sha_ok"] = None
            r["ok"] = bool(r["taille_ok"] and m.get("licence") and
                           (not avec_sha or r.get("sha_ok") in (True, None)))
        else:
            r["ok"] = False
        resultats.append(r)
    backend = d.get("backend", {})
    b = pathlib.Path(backend.get("llama_server", ""))
    out = {
        "schema": "drave.verification-modeles-locaux", "version": 1,
        "manifeste": str(manifeste), "backend_present": b.is_file(),
        "host": backend.get("host"),
        "modeles": resultats,
        "ok": all(x["ok"] for x in resultats) and b.is_file(),
    }
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="vérifie les modèles locaux GGUF")
    ap.add_argument("--manifeste", default=str(MANIFESTE_DEFAUT))
    ap.add_argument("--sha", action="store_true", help="recalcule les SHA-256 (long)")
    ap.add_argument("--json", default=None)
    a = ap.parse_args(argv)
    r = verifier(pathlib.Path(a.manifeste), a.sha)
    if a.json:
        pathlib.Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        texte = json.dumps(r, ensure_ascii=False, indent=1, allow_nan=False)
        json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        pathlib.Path(a.json).write_text(texte + "\n", encoding="utf-8")
    for m in r["modeles"]:
        print(f"  {'✅' if m['ok'] else '❌'} {m['nom']} · {m.get('octets', 'absent')} o · "
              f"{m.get('licence')} · {m['chemin']}")
    print(f"  {'✅' if r['backend_present'] else '❌'} backend llama-server · {r['host']}")
    print("✅ modèles locaux prêts" if r["ok"] else "❌ prérequis locaux incomplets")
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
