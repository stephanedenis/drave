#!/usr/bin/env python3
"""ocr_termes.py — l'index de termes des 285 textes OCR de la campagne.

POURQUOI. Les 285 documents océrisés le 29/11 ont une RSN (`rsn-ocr/`) mais **pas de texte
stocké** : ils sont absents de l'index de termes et donc de la recherche. Ce script les ré-OCRise
(dossier temporaire **privé** par appel), tokenise le texte, et écrit leurs termes dans
`work/dossier-vivant/termes-ocr.jsonl` — que `recherche.py --construire` ajoute à l'index BM25.
Après, la bibliothèque cherchable passe de 16 278 à ~16 563 documents.

LE DISPOSITIF. `work/dossier-vivant/ocr-index.jsonl` (les succès : path, pages, langue, couverture) ;
`pdftoppm` 150 dpi ; `tesseract` 5.5.4 ; la même tokenisation que `index_texte.py` (mots vides FR +
EN, 600 termes, extrait de 400 caractères) ; reprise par id ; ETA.

USAGE.
  python3 tools/ocr_termes.py --travailleurs 6
  python3 tools/ocr_termes.py --limite 5
"""

import argparse
import collections
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.observateur import STOP_FR, STOP_EN  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
OCR_INDEX = VIVANT / "ocr-index.jsonl"
SORTIE = VIVANT / "termes-ocr.jsonl"
TESSERACT = RACINE / "work/ocr/root/usr/bin/tesseract"
STOP = STOP_FR | STOP_EN
MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
TOP = 600
EXTRAIT = 400


def fmt(s):
    s = max(0, int(s))
    h, r = divmod(s, 3600)
    return f"{h} h {r // 60:02d}" if h else f"{r // 60} min"


def ocr_pdf(pdf, max_pages=40):
    """OCR isolé : un dossier temporaire par appel (pas de course entre travailleurs)."""
    r = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, timeout=30)
    p = [y for y in r.stdout.splitlines() if y.startswith("Pages:")]
    n = int(p[0].split()[1]) if p else 0
    n = min(n, max_pages)
    if n <= 0:
        return "", 0
    base = RACINE / "work/ocr-tmp"
    base.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix=f"termes-{os.getpid()}-", dir=str(base)))
    subprocess.run(["pdftoppm", "-f", "1", "-l", str(n), "-r", "150", "-png", str(pdf),
                    str(tmp / "page")], timeout=900)
    textes = []
    for img in sorted(tmp.glob("page-*.png")):
        r = subprocess.run([str(TESSERACT), str(img), "-", "-l", "fra+eng"],
                           capture_output=True, text=True, timeout=240)
        textes.append(r.stdout)
    for f in tmp.glob("*"):
        f.unlink()
    tmp.rmdir()
    return " ".join(" ".join(t.split()) for t in textes), n


def documents():
    """Les succès OCR, enrichis du chemin et de l'extension de l'index principal."""
    chemins = {}
    for l in open(VIVANT / "index.jsonl", encoding="utf-8"):
        d = json.loads(l)
        chemins.setdefault(d["id"], (d.get("path"), d.get("ext")))
    vus, out = set(), []
    for l in open(OCR_INDEX, encoding="utf-8"):
        d = json.loads(l)
        if d.get("erreur") or d.get("id") in vus:
            continue
        p, ext = chemins.get(d["id"], (None, None))
        if not p or not pathlib.Path(p).exists():
            continue
        d["path"] = p
        d["ext"] = ext or ".pdf"
        vus.add(d["id"])
        out.append(d)
    return out


def traiter(doc):
    try:
        texte, n = ocr_pdf(doc["path"])
    except Exception as e:
        return {"id": doc["id"], "erreur": str(e)[:120]}
    texte = texte[:40000]
    mots = [m for m in MOT.findall(texte.lower()) if len(m) >= 3 and m not in STOP]
    if not mots:
        return {"id": doc["id"], "erreur": "OCR sans mots"}
    return {
        "id": doc["id"], "source": doc.get("source"), "relpath": doc.get("relpath"),
        "path": doc.get("path"), "ext": doc.get("ext") or ".pdf", "langue": doc.get("langue"),
        "couverture": doc.get("couverture"), "n": len(mots),
        "termes": dict(collections.Counter(mots).most_common(TOP)),
        "extrait": texte[:EXTRAIT], "ocr": True, "pages": n,
    }


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--travailleurs", type=int, default=6)
    a.add_argument("--limite", type=int, default=0)
    args = a.parse_args()

    docs = documents()
    faits = set()
    if SORTIE.exists():
        for l in open(SORTIE, encoding="utf-8"):
            try:
                faits.add(json.loads(l).get("id"))
            except Exception:
                pass
    a_faire = [d for d in docs if d["id"] not in faits]
    if args.limite:
        a_faire = a_faire[:args.limite]
    print(f"textes OCR à indexer : {len(a_faire)} (déjà : {len(faits)} sur {len(docs)})", flush=True)

    verrou = threading.Lock()
    debut = time.time()
    ok = err = 0
    with open(SORTIE, "a", encoding="utf-8") as f, \
            ThreadPoolExecutor(max_workers=args.travailleurs) as pool:
        for i, fut in enumerate(as_completed([pool.submit(traiter, d) for d in a_faire]), 1):
            r = fut.result()
            with verrou:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
            if r.get("erreur"):
                err += 1
            else:
                ok += 1
            if i % 10 == 0 or i == len(a_faire):
                reste = (len(a_faire) - i) * (time.time() - debut) / i
                print(f"[{i:03d}/{len(a_faire)}] ok {ok} err {err} · reste ~{fmt(reste)}", flush=True)
    print(f"fin : {len(a_faire)} textes, {ok} indexés, {err} erreurs · "
          f"{fmt(time.time() - debut)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
