#!/usr/bin/env python3
"""ocr_scans.py — la campagne OCR des scans du dossier vivant.

POURQUOI. Le run des 17 537 documents a laissé 1 232 « texte vide (scan ?) » : des PDF dont les
pages sont des images (pdfinfo rend leurs pages), et 166 PDF corrompus (pas de Pages, exclus). Ce
script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
work/ocr/root), signe le texte (la RSN : le lexique pour le français, le décomposeur pour l'anglais),
écrit un index dédié, affiche l'ETA à chaque document et reprend là où il s'est arrêté.

LE DISPOSITIF. L'index `work/dossier-vivant/index.jsonl` (les « texte vide ») ; `pdfinfo` (les
pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
`work/dossier-vivant/ocr-index.jsonl` ; `work/dossier-vivant/rsn-ocr/` ; l'ETA ; la reprise.

USAGE.
  python3 tools/ocr_scans.py --limite 2        # l'essai
  python3 tools/ocr_scans.py                   # la campagne (les 794 scans, 15–25 h)
"""
from __future__ import annotations

import argparse, glob, json, os, pathlib, subprocess, sys, time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
OCR = RACINE / "work/ocr/root/usr/bin/tesseract"
VIVANT = RACINE / "work/dossier-vivant"
INDEX = VIVANT / "index.jsonl"
OCR_INDEX = VIVANT / "ocr-index.jsonl"
RSN = VIVANT / "rsn-ocr"
# Un dossier par processus : deux campagnes concurrentes (ou un test pendant la campagne)
# se volaient les pages et pouvaient océriser les pages de l'autre — constaté le 29/11.
TMP = RACINE / "work/ocr-tmp" / f"p{os.getpid()}"
EN = {"the", "and", "of", "to", "a", "in", "is", "that", "for", "with", "as", "on", "are"}


def scans():
    vus, out = set(), []
    for l in open(INDEX, encoding="utf-8"):
        x = json.loads(l)
        if not str(x.get("erreur", "")).startswith("texte vide"):
            continue
        k = (x.get("source"), x.get("relpath"))
        if k in vus:
            continue
        vus.add(k)
        out.append(x)
    return out


def pages(pdf):
    try:
        r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, timeout=30)
        p = [y for y in r.stdout.splitlines() if y.startswith("Pages:")]
        return int(p[0].split()[1]) if p else 0
    except Exception:
        return 0


def ocr_pdf(pdf, max_pages):
    n = min(pages(pdf), max_pages)
    if n <= 0:
        return "", 0
    TMP.mkdir(parents=True, exist_ok=True)
    for f in TMP.glob("*.png"):
        f.unlink()
    subprocess.run(["pdftoppm", "-f", "1", "-l", str(n), "-r", "150", "-png", pdf, str(TMP / "page")], timeout=900)
    textes = []
    for img in sorted(TMP.glob("page-*.png")):
        r = subprocess.run([str(OCR), str(img), "-", "-l", "fra+eng"], capture_output=True, text=True, timeout=240)
        textes.append(r.stdout)
    return " ".join(" ".join(t.split()) for t in textes), n


def fmt(s):
    s = max(0, int(s))
    h, r = divmod(s, 3600)
    return f"{h} h {r // 60:02d}" if h else f"{r // 60} min"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--pages-max", type=int, default=40)
    ap.add_argument("--retenter", action="store_true",
                    help="ré-essaie les documents déjà en erreur (par défaut, la reprise les saute)")
    a = ap.parse_args()
    RSN.mkdir(parents=True, exist_ok=True)
    from tools.v14_francais import STOP
    from tools.drave_quotidien import signer_fr, signer_en
    from tools.rsn_codec import encoder, verifier
    from tools.lexique_v14 import charger
    from tools.rsn_atomes import charger_decomposeur
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    decomp, _ = charger_decomposeur()
    # La reprise saute TOUT document déjà vu, erreur comprise : sinon un relancement
    # re-tenterait des centaines d'échecs structurels (pages minuscules, vectorielles) et
    # dupliquerait leurs lignes. --retenter rend l'ancien comportement.
    traites = set()
    if OCR_INDEX.exists():
        for l in open(OCR_INDEX, encoding="utf-8"):
            try:
                x = json.loads(l)
                if a.retenter and x.get("erreur"):
                    continue
                traites.add(x["id"])
            except Exception:
                pass
    a_faire = [s for s in scans() if s.get("id") not in traites]
    if a.limite:
        a_faire = a_faire[:a.limite]
    N = len(a_faire)
    print(f"scans à OCR : {N} (déjà : {len(traites)})", flush=True)
    debut = time.time()
    ok = err = 0
    for i, x in enumerate(a_faire, 1):
        t = time.perf_counter()
        e = None
        c = None
        n = 0
        try:
            texte, n = ocr_pdf(x["path"], a.pages_max)
            if len(texte) < 50:
                raise ValueError("OCR vide")
            mots = texte[:4000].lower().split()
            fr = sum(1 for m in mots if m in STOP)
            en = sum(1 for m in mots if m in EN)
            lg = "fra" if fr >= en else "eng"
            c = signer_fr(texte[:20000], lex, ybar, langue=lg) if lg == "fra" else signer_en(texte[:20000], decomp)
            doc = encoder(c["body"], c["annotation"])
        except Exception as ex:
            e = str(ex)[:120]
        ms = round((time.perf_counter() - t) * 1000)
        if e:
            err += 1
            ligne = {"id": x["id"], "source": x["source"], "relpath": x["relpath"], "erreur": e, "ms": ms}
        else:
            ok += 1
            (RSN / (x["id"] + ".rsn.json")).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
            ligne = {"id": x["id"], "source": x["source"], "relpath": x["relpath"], "langue": lg, "pages": n,
                     "jetons": c["jetons"], "couverture": c["annotation"]["couverture"], "hash": c["hash"],
                     "ms": ms, "valide": not verifier(doc)}
        with open(OCR_INDEX, "a", encoding="utf-8") as f:
            f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
        reste = (N - i) * (time.time() - debut) / i
        print(f"[{i:04d}/{N}] {x['relpath'][:60]} · {ligne.get('langue', '?')} · {ms} ms · couv {ligne.get('couverture', '—')} · reste ~{fmt(reste)}", flush=True)
    print(f"fin : {N} scans, {ok} ok, {err} erreurs · {fmt(time.time() - debut)}", flush=True)


if __name__ == "__main__":
    main()
