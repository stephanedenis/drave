#!/usr/bin/env python3
"""veille_biblio.py — le dossier qui se signe et s'indexe seul.

POURQUOI. Le dossier vivant a été construit en une passe ; pour un usage quotidien, il faut qu'un
fichier **déposé** dans un dossier soit signé (RSN), ajouté à l'index et **cherchable** sans
relancer 17 000 documents. Ce script fait cette boucle : il parcourt un ou plusieurs dossiers, ne
traite que les fichiers **nouveaux** (id absent de l'index), extrait le texte, signe, écrit la RSN,
ajoute la ligne d'index et la ligne de termes, puis reconstruit l'index BM25.

LE DISPOSITIF. `tools/observateur.extraire` (PDF, EPUB, texte) ; `signer_fr` (le lexique) et
`signer_en` (le décomposeur) ; `rsn_codec.encoder` / `verifier` ; `work/dossier-vivant/rsn/`,
`index.jsonl`, `termes.jsonl` ; `recherche.construire` (le BM25). `--vivant` permet un dossier de
test isolé.

CE QUI N'EST PAS MESURÉ. Le délai de la première passe sur un gros PDF (quelques secondes) ; la
qualité de l'extraction ; les scans (ils passent par la campagne OCR, pas par ici).

USAGE.
  python3 tools/veille_biblio.py --dossier /chemin/vers/depot --une-passe
  python3 tools/veille_biblio.py --dossier /chemin/depot --intervalle 300
  python3 tools/veille_biblio.py --dossier /tmp/essai --une-passe --vivant work/dossier-vivant-test
"""

import argparse
import hashlib
import json
import pathlib
import re
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

import collections  # noqa: E402

from tools.observateur import extraire, langue, nettoyer, STOP_FR, STOP_EN  # noqa: E402
from tools.drave_quotidien import signer_fr, signer_en  # noqa: E402
from tools.rsn_codec import encoder, verifier  # noqa: E402
from tools.lexique_v14 import charger  # noqa: E402
from tools.rsn_atomes import charger_decomposeur  # noqa: E402
from tools.recherche import construire  # noqa: E402
from tools.index_texte import TOP, EXTRAIT  # noqa: E402

MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
STOP = STOP_FR | STOP_EN


def fmt(s):
    s = max(0, int(s))
    h, r = divmod(s, 3600)
    return f"{h} h {r // 60:02d}" if h else f"{r // 60} min"


def id_doc(source, relpath):
    return hashlib.sha1(f"{source}:{relpath}".encode()).hexdigest()[:16]


class Veille:
    def __init__(self, vivant, lex, ybar, decomp, sans_bm25=False):
        self.vivant = vivant
        self.rsn = vivant / "rsn"
        self.rsn.mkdir(parents=True, exist_ok=True)
        (vivant / "liens").mkdir(parents=True, exist_ok=True)
        self.lex, self.ybar, self.decomp = lex, ybar, decomp
        self.sans_bm25 = sans_bm25
        self.index = vivant / "index.jsonl"
        self.termes = vivant / "termes.jsonl"
        self.vus = set()
        if self.index.exists():
            for l in open(self.index, encoding="utf-8"):
                try:
                    self.vus.add(json.loads(l).get("id"))
                except Exception:
                    pass

    def traiter(self, chemin, racine):
        relpath = str(chemin.relative_to(racine))
        source = racine.name
        id_ = id_doc(source, relpath)
        if id_ in self.vus:
            return None
        t = time.perf_counter()
        ext = chemin.suffix.lower()
        texte = nettoyer(extraire(str(chemin), ext))[:20000]
        if len(texte.strip()) < 20:
            return {"id": id_, "erreur": "texte vide", "source": source, "relpath": relpath}
        lg = langue(texte)
        lg = lg if lg in ("fr", "en") else "fr"
        c = signer_fr(texte, self.lex, self.ybar, langue="fra") if lg == "fr" \
            else signer_en(texte, self.decomp)
        doc = encoder(c["body"], c["annotation"])
        (self.rsn / (id_ + ".rsn.json")).write_text(
            json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
        ms = round((time.perf_counter() - t) * 1000)
        ligne = {
            "id": id_, "source": source, "relpath": relpath, "path": str(chemin),
            "ext": ext, "taille": chemin.stat().st_size, "langue": lg, "jetons": c["jetons"],
            "atomes": len(c["body"].get("atomes") or {}),
            "couverture": c["annotation"].get("couverture"),
            "inconnu": c["annotation"].get("inconnu"),
            "vrai": c["annotation"].get("vrai"), "inconnu_statut": c["annotation"].get("inconnu_statut"),
            "faux": c["annotation"].get("faux"),
            "hash": c["hash"], "ms": ms, "valide": not verifier(doc),
        }
        with open(self.index, "a", encoding="utf-8") as f:
            f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
        # l'index de termes : le texte est extrait de nouveau (borné), tokenisé, borné
        mots = [m for m in MOT.findall(texte.lower()) if len(m) >= 3 and m not in STOP]
        if mots:
            t_ligne = {"id": id_, "source": source, "relpath": relpath, "path": str(chemin),
                       "ext": ext, "langue": lg, "couverture": ligne["couverture"],
                       "vrai": ligne["vrai"], "inconnu": ligne["inconnu"], "faux": ligne["faux"],
                       "atomes": ligne["atomes"], "n": len(mots),
                       "termes": dict(collections.Counter(mots).most_common(TOP)),
                       "extrait": texte[:EXTRAIT]}
            with open(self.termes, "a", encoding="utf-8") as f:
                f.write(json.dumps(t_ligne, ensure_ascii=False) + "\n")
        self.vus.add(id_)
        print(f"[veille] {relpath[:70]} · {lg} · {ms} ms · couv {ligne['couverture']}", flush=True)
        return ligne

    def passe(self, dossiers):
        nouveaux = 0
        for racine in dossiers:
            racine = pathlib.Path(racine).resolve()
            if not racine.is_dir():
                print(f"[veille] dossier absent : {racine}", flush=True)
                continue
            fichiers = sorted(p for p in racine.rglob("*") if p.is_file()
                              and not p.name.startswith("."))
            for chemin in fichiers:
                r = self.traiter(chemin, racine)
                if r and not r.get("erreur"):
                    nouveaux += 1
        if nouveaux and not self.sans_bm25:
            print(f"[veille] {nouveaux} nouveau(x) document(s) — reconstruction du BM25…", flush=True)
            construire()
        else:
            print("[veille] rien de nouveau", flush=True)
        return nouveaux


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--dossier", action="append", required=True)
    a.add_argument("--une-passe", action="store_true")
    a.add_argument("--intervalle", type=int, default=300)
    a.add_argument("--vivant", default=str(RACINE / "work/dossier-vivant"))
    a.add_argument("--sans-bm25", action="store_true", help="ne pas reconstruire l'index (essai)")
    args = a.parse_args()

    vivant = pathlib.Path(args.vivant)
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    decomp, _ = charger_decomposeur()
    v = Veille(vivant, lex, ybar, decomp, sans_bm25=args.sans_bm25)
    while True:
        t = time.perf_counter()
        n = v.passe(args.dossier)
        print(f"[veille] passe en {time.perf_counter() - t:.1f} s", flush=True)
        if args.une_passe:
            return 0
        time.sleep(args.intervalle)


if __name__ == "__main__":
    sys.exit(main())
