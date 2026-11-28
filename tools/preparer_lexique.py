#!/usr/bin/env python3
"""preparer_lexique.py — le jeu de données du lexique V14 français, CACHÉ et empreinté.

POURQUOI. Le lexique de 30 000 paires (N6.3a) se reproduisait en ~7 min (le décomposeur sur les
cibles anglaises), et ses cibles n'étaient pas sauvegardées : chaque mesure les recalculait. Ce
script cache les paires, les **cibles** (la signature V14 anglaise), les **mots** français et les
**empreintes** — la base de la consolidation et du transfert.

SORTIE (work/lexique-v14/) :
  paires.json   les 30 000 paires {en, fr}
  cibles.npy    (30 000, 14) la signature V14 anglaise de chaque paire
  docs.json     les mots de contenu français de chaque paire
  meta.json     les comptes, les sha256, la provenance

USAGE.
  python3 tools/preparer_lexique.py --paires 30000
"""
from __future__ import annotations

import argparse, hashlib, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.v14_francais import mots_fr
from tools.sonde_atomes import charger_decomposeur, signature_v14


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--paires", type=int, default=30000)
    ap.add_argument("--sortie", default=str(RACINE / "work/lexique-v14"))
    ap.add_argument("--graine", type=int, default=0)
    a = ap.parse_args()
    out = pathlib.Path(a.sortie); out.mkdir(parents=True, exist_ok=True)
    raw = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(raw)
    paires = [p for p in raw[: a.paires] if p.get("fr") and p.get("en")]
    decomp = charger_decomposeur()
    cibles, docs = [], []
    for k, p in enumerate(paires):
        cibles.append(signature_v14(decomp, p["en"]))
        docs.append(mots_fr(p["fr"]))
        if (k + 1) % 2000 == 0:
            print(f"[cache] {k+1} paires", file=sys.stderr, flush=True)
    np.save(out / "cibles.npy", np.array(cibles, dtype=np.float32))
    (out / "paires.json").write_text(json.dumps(paires, ensure_ascii=False), encoding="utf-8")
    (out / "docs.json").write_text(json.dumps(docs, ensure_ascii=False), encoding="utf-8")
    meta = {"schema": "drave.lexique-v14-donnees", "version": 1,
             "paires": len(paires), "cibles_fichier": "cibles.npy", "docs_fichier": "docs.json",
             "source": str(pathlib.Path(a.source).relative_to(RACINE)), "graine": a.graine,
             "sha256": {f: sha(out / f) for f in ("cibles.npy", "paires.json", "docs.json")},
             "provenance": "OpenSubtitles en-fr.tmx.gz, filtre extraire_tmx.py (43,9 % gardées)"}
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(paires)} paires · cibles {np.array(cibles).shape} → {out}")


if __name__ == "__main__":
    main()
