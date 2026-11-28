#!/usr/bin/env python3
"""etats_mots.py — N6.3b4 : les états PAR MOT du natif (la lecture locale, pas la moyenne).

POURQUOI. Toutes les lectures testées (moyenne, dernière, max, fin de mot moyennée) sont des
**poolings** : elles écrasent les mots. Or un atome V14 est porté par un **mot** — la moyenne dilue.
Ce script sauve, pour chaque paire, l'état du natif à la **fin de chaque mot** (le dernier octet
avant un séparateur) : une matrice `(mots, 384)` par paire, aplatie avec des offsets. C'est l'entrée
du chef par token (N6.3b4) : un mot → 14 atomes, la paire = la somme des mots.

SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),
et `etats-mots.docs.json` (les mots de chaque paire).

USAGE.
  python3 tools/etats_mots.py --paires 2000
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.v14_francais import mots_fr
from tools.sonde_atomes import charger_decomposeur, signature_v14

SEPARATEURS = b" .,;:!?\n\t-'\"()"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(RACINE / "work/nuit-27-11/paires-30k.json"))
    ap.add_argument("--paires", type=int, default=2000)
    ap.add_argument("--drvm", default=str(RACINE / "work/n2ac/mix1024-60k.drvm"))
    ap.add_argument("--sortie", default=str(RACINE / "work/nuit-27-11/etats-mots.npz"))
    ap.add_argument("--graine", type=int, default=0)
    a = ap.parse_args()
    from tools.ecart_natif_nipada import Natif
    natif = Natif(pathlib.Path(a.drvm))
    decomp = charger_decomposeur()
    raw = json.load(open(a.source, encoding="utf-8"))
    random.Random(a.graine).shuffle(raw)
    X, offsets, Y, docs = [], [0], [], []
    for p in raw:
        fr, en = p.get("fr", ""), p.get("en", "")
        if not fr or not en:
            continue
        ids = list(fr[:192].encode("utf-8"))
        x = natif.etats(ids)
        idx = [i - 1 for i in range(1, len(ids)) if ids[i] in SEPARATEURS and ids[i - 1] not in SEPARATEURS]
        if not idx:
            idx = [len(ids) - 1]
        X.append(x[idx].astype(np.float32))
        offsets.append(offsets[-1] + len(idx))
        Y.append(signature_v14(decomp, en))
        docs.append([fr])
        if len(docs) % 200 == 0:
            print(f"[mots] {len(docs)} paires, {offsets[-1]} mots", file=sys.stderr, flush=True)
        if len(docs) >= a.paires:
            break
    X = np.vstack(X); Y = np.array(Y)
    np.savez(a.sortie, X=X, offsets=np.array(offsets), Y=Y)
    pathlib.Path(a.sortie).with_suffix(".docs.json").write_text(json.dumps(docs, ensure_ascii=False), encoding="utf-8")
    print(f"{len(docs)} paires · {len(X)} mots · X{X.shape} → {a.sortie}")


if __name__ == "__main__":
    main()
