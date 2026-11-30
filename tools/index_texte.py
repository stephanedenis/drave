#!/usr/bin/env python3
"""index_texte.py — l'index de termes des documents signés du dossier vivant.

POURQUOI. La recherche actuelle (`drave search`) compare les **14 degrés** de la RSN : c'est un
sac de sens, pas un index de mots — elle ne sait pas rendre « où est ce passage ? ». Ce script
extrait le texte des 16 300 documents signés (les mêmes que `observateur.py`), le tokenise et
écrit un index de termes par document, avec un extrait, pour que la recherche BM25 et l'affichage
d'un passage deviennent possibles.

LE DISPOSITIF. `work/dossier-vivant/index.jsonl` (les documents signés : id, path, langue,
couverture) ; `tools/observateur.extraire` (le même extracteur : PDF, EPUB, texte) ; `pdftotext`
borné à 40 pages ; les mots vides FR + EN ; par document : les **600 termes les plus fréquents**
(le tête de la distribution — les termes rares ne portent pas le sujet d'un livre) et un extrait
de 400 caractères. Sortie : `work/dossier-vivant/termes.jsonl` ; reprise par id ; ETA.

CE QUI N'EST PAS MESURÉ. La qualité de l'extraction (pdftotext peut rater une colonne) ; les
documents dont le texte n'est pas extractible (les scans : ils sont dans `rsn-ocr`, sans texte
stocké) ; les termes rares, écartés par la borne des 600.

USAGE.
  python3 tools/index_texte.py                     # la construction (reprise)
  python3 tools/index_texte.py --limite 200        # l'essai
  python3 tools/index_texte.py --refaire           # tout refaire
"""

import argparse
import collections
import json
import pathlib
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.observateur import extraire, nettoyer, STOP_FR, STOP_EN  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
INDEX = VIVANT / "index.jsonl"
SORTIE = VIVANT / "termes.jsonl"
STOP = STOP_FR | STOP_EN
MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
TOP = 600
EXTRAIT = 400


def fmt(s):
    s = max(0, int(s))
    h, r = divmod(s, 3600)
    return f"{h} h {r // 60:02d}" if h else f"{r // 60} min"


def documents():
    vus, out = set(), []
    for l in open(INDEX, encoding="utf-8"):
        try:
            d = json.loads(l)
        except Exception:
            continue
        if d.get("erreur") or d.get("id") in vus:
            continue
        p = d.get("path")
        if not p or not pathlib.Path(p).exists():
            continue
        vus.add(d["id"])
        out.append(d)
    return out


def extraire_borne(path, ext):
    """Le texte des 40 premières pages (PDF) ou du fichier, borné ensuite à 20 000 caractères."""
    if ext == ".pdf":
        import subprocess
        r = subprocess.run(["pdftotext", "-q", "-l", "40", "-enc", "UTF-8", path, "-"],
                           capture_output=True, timeout=300)
        return r.stdout.decode("utf-8", "ignore")
    return nettoyer(extraire(path, ext))


def traiter(doc):
    try:
        texte = extraire_borne(doc["path"], doc.get("ext") or "")
    except Exception as e:
        return {"id": doc["id"], "erreur": str(e)[:120]}
    texte = texte[:40000]
    mots = [m for m in MOT.findall(texte.lower()) if len(m) >= 3 and m not in STOP]
    if not mots:
        return {"id": doc["id"], "erreur": "texte sans mots"}
    c = collections.Counter(mots)
    termes = dict(c.most_common(TOP))
    return {
        "id": doc["id"], "source": doc.get("source"), "relpath": doc.get("relpath"),
        "path": doc.get("path"), "ext": doc.get("ext"), "langue": doc.get("langue"),
        "couverture": doc.get("couverture"), "vrai": doc.get("vrai"),
        "inconnu": doc.get("inconnu"), "faux": doc.get("faux"), "atomes": doc.get("atomes"),
        "n": len(mots), "termes": termes, "extrait": texte[:EXTRAIT],
    }


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--travailleurs", type=int, default=8)
    a.add_argument("--limite", type=int, default=0)
    a.add_argument("--refaire", action="store_true")
    a.add_argument("--sortie", default=str(SORTIE))
    args = a.parse_args()

    docs = documents()
    faits = set()
    sortie = pathlib.Path(args.sortie)
    if sortie.exists() and not args.refaire:
        for l in open(sortie, encoding="utf-8"):
            try:
                faits.add(json.loads(l).get("id"))
            except Exception:
                pass
    a_faire = [d for d in docs if d["id"] not in faits]
    if args.limite:
        a_faire = a_faire[:args.limite]
    N = len(a_faire)
    print(f"documents à indexer : {N} (déjà : {len(faits)} sur {len(docs)})", flush=True)

    verrou = threading.Lock()
    debut = time.time()
    ok = err = 0
    with open(sortie, "a", encoding="utf-8") as f, \
            ThreadPoolExecutor(max_workers=args.travailleurs) as pool:
        futurs = {pool.submit(traiter, d): d for d in a_faire}
        for i, fut in enumerate(as_completed(futurs), 1):
            r = fut.result()
            with verrou:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
            if r.get("erreur"):
                err += 1
            else:
                ok += 1
            if i % 50 == 0 or i == N:
                reste = (N - i) * (time.time() - debut) / i
                print(f"[{i:05d}/{N}] ok {ok} err {err} · reste ~{fmt(reste)}", flush=True)
    print(f"fin : {N} documents, {ok} indexés, {err} erreurs · {fmt(time.time() - debut)}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
