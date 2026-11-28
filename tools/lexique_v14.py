#!/usr/bin/env python3
"""lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.

POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
n'est pas un instrument : c'est un fichier. Ce module le range :

  FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
          (format, version, sha256 du npz, provenance, évaluation).
  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
  CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.

SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.

USAGE.
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
  python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
  python3 tools/lexique_v14.py --autotest
"""
from __future__ import annotations

import argparse, base64, hashlib, json, pathlib, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
FORMAT, VERSION = "LEXVIE", 0


def sha(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def construire(lexique: dict, npz: pathlib.Path, meta: pathlib.Path, provenance: str = "", ybar=None) -> dict:
    mots = sorted(lexique)
    poids = np.array([[float(lexique[m].get(a, 0.0)) for a in ATOMES] for m in mots], dtype=np.float16)
    # les mots en un seul blob UTF-8 (un tableau de chaînes numpy pèserait 4 o par caractère)
    blob = np.frombuffer("\n".join(mots).encode("utf-8"), dtype=np.uint8)
    np.savez(npz, poids=poids, mots=blob)
    m = {"format": FORMAT, "version": VERSION, "type": "lexique-v14",
          "npz": npz.name, "sha256": sha(npz), "mots": len(mots), "atomes": len(ATOMES),
          "quant": "float16", "provenance": provenance,
          # la moyenne globale des cibles : la prédiction = Ȳ + moyenne des vecteurs du lexique
          "ybar": [round(float(x), 6) for x in (ybar if ybar is not None else [0.0] * len(ATOMES))],
          "evaluation": {"note": "voir reports/rapport-lexique-consolide.md"}}
    meta.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    return m


def verifier(meta: dict, dossier: pathlib.Path | None = None) -> list[str]:
    e = []
    if meta.get("format") != FORMAT:
        e.append("LEX_FORMAT")
    if meta.get("version") != VERSION:
        e.append("LEX_VERSION")
    if not isinstance(meta.get("mots"), int) or meta.get("mots", 0) <= 0:
        e.append("LEX_MOTS")
    npz = (dossier or pathlib.Path(".")) / meta.get("npz", "")
    if not npz.exists():
        e.append("LEX_FICHIER")
    elif sha(npz) != meta.get("sha256"):
        e.append("LEX_SHA256")
    else:
        d = np.load(npz, allow_pickle=False)
        if d["poids"].shape != (meta["mots"], len(ATOMES)):
            e.append("LEX_FORME")
        if len(bytes(d["mots"]).decode("utf-8").split("\n")) != meta["mots"]:
            e.append("LEX_FORME")
    return sorted(set(e))


def charger(meta_chemin: pathlib.Path, avec_ybar: bool = False):
    meta = json.load(open(meta_chemin, encoding="utf-8"))
    refus = verifier(meta, meta_chemin.parent)
    if refus:
        raise ValueError("refus : " + ",".join(refus))
    d = np.load(meta_chemin.parent / meta["npz"], allow_pickle=False)
    mots = bytes(d["mots"]).decode("utf-8").split("\n")
    lex = {m: {a: float(v) for a, v in zip(ATOMES, row) if v != 0.0}
           for m, row in zip(mots, d["poids"])}
    return (lex, meta.get("ybar")) if avec_ybar else lex


def autotest() -> int:
    import tempfile
    lex = {"chat": {"∃": 0.5, "⊙": 0.5}, "chien": {"∼": 1.0}}
    with tempfile.TemporaryDirectory() as t:
        t = pathlib.Path(t)
        m = construire(lex, t / "l.npz", t / "l.meta.json")
        ok = verifier(m, t) == []
        c = charger(t / "l.meta.json")
        ok = ok and abs(c["chat"]["∃"] - 0.5) < 1e-2 and set(c) == {"chat", "chien"}
        # les refus
        faux = {**m, "format": "AUTRE"}
        r1 = verifier(faux, t) == ["LEX_FORMAT"]
        faux = {**m, "sha256": "0" * 64}
        r2 = "LEX_SHA256" in verifier(faux, t)
        np.savez(t / "court.npz", poids=np.zeros((1, 14), np.float16),
                 mots=np.frombuffer(b"a", dtype=np.uint8))
        faux = {**m, "npz": "court.npz", "sha256": sha(t / "court.npz")}
        r3 = "LEX_FORME" in verifier(faux, t)
        print(f"autotest · chargement {ok} · format {r1} · sha256 {r2} · forme {r3}")
        return 0 if (ok and r1 and r2 and r3) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--construire", action="store_true")
    ap.add_argument("--cibles", default=str(RACINE / "work/lexique-v14/cibles.npy"))
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/v14-lexique-fr-30k.json"))
    ap.add_argument("--npz", default=str(RACINE / "reports/lexique-v14-30k.npz"))
    ap.add_argument("--meta", default=str(RACINE / "reports/lexique-v14-30k.meta.json"))
    ap.add_argument("--verifier", default=None)
    ap.add_argument("--autotest", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        sys.exit(autotest())
    if a.verifier:
        meta = json.load(open(a.verifier, encoding="utf-8"))
        r = verifier(meta, pathlib.Path(a.verifier).parent)
        print("VALIDE" if not r else "REFUS " + ",".join(r)); sys.exit(0 if not r else 1)
    if a.construire:
        lex = json.load(open(a.source, encoding="utf-8"))
        ybar = None
        if pathlib.Path(a.cibles).exists():
            ybar = np.load(a.cibles).mean(0)
        m = construire(lex, pathlib.Path(a.npz), pathlib.Path(a.meta),
                        provenance="OpenSubtitles en-fr.tmx.gz → projections parallèles (N6.3a)", ybar=ybar)
        print(f"{m['mots']} mots · {pathlib.Path(a.npz).stat().st_size} o · sha256 {m['sha256'][:16]}…")
        return
    print("usage : --construire | --verifier META | --autotest")


if __name__ == "__main__":
    main()
