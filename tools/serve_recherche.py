#!/usr/bin/env python3
"""serve_recherche.py — la bibliothèque par HTTP (lecture seule).

POURQUOI. Le CLI suffit à l'auteur ; un autre programme (un éditeur, un agent, un script) a besoin
d'un **point d'entrée** : ce serveur expose la recherche BM25 et l'état de la bibliothèque en JSON,
sans dépendance (la bibliothèque standard). L'index est chargé **une fois** en mémoire : chaque
requête coûte ~0,4 ms.

LE DISPOSITIF. `tools/recherche.Index` (le BM25, 16 k documents) ; `http.server` ; deux routes :
  GET /cherche?q=...&top=5   → [{rang, score, relpath, path, langue, couverture, extrait}]
  GET /etat                  → {documents, signes, erreurs, langues, index_documents}
  GET /                      → l'aide (JSON).
Écoute sur 127.0.0.1 par défaut (pas d'exposition réseau) ; `--hote 0.0.0.0` pour le réseau local.

USAGE.
  python3 tools/serve_recherche.py --port 8770
  curl 'http://127.0.0.1:8770/cherche?q=apprendre%20Python&top=3'
"""

import argparse
import json
import pathlib
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.recherche import Index, tokeniser  # noqa: E402


class Etat:
    def __init__(self, vivant):
        self.idx = Index(str(vivant))
        vus, lignes = set(), []
        for l in open(pathlib.Path(vivant) / "index.jsonl", encoding="utf-8"):
            d = json.loads(l)
            if d.get("id") in vus:
                continue
            vus.add(d["id"])
            lignes.append(d)
        ok = [x for x in lignes if not x.get("erreur")]
        import collections
        self.etat = {
            "documents": len(lignes), "signes": len(ok),
            "erreurs": len(lignes) - len(ok),
            "langues": dict(collections.Counter(x.get("langue") or "?" for x in ok).most_common()),
            "index_documents": len(self.idx.docs),
        }


PAGE = """<!doctype html><html lang="fr"><meta charset="utf-8">
<title>Drave — la bibliothèque</title>
<style>
 body{font:15px/1.5 system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem;color:#222}
 input[type=search]{width:70%;padding:.5rem;font-size:1rem}
 button{padding:.5rem 1rem;font-size:1rem}
 .r{border-top:1px solid #ddd;padding:.6rem 0}
 .m{color:#666;font-size:.85rem}
 .e{color:#444;font-size:.9rem;margin-top:.2rem}
 code{background:#f4f4f4;padding:0 .2rem}
</style>
<h1>Drave — la bibliothèque</h1>
<form onsubmit="cherche(event)">
 <input id="q" type="search" placeholder="apprendre Python, Kant raison pure, TCP/IP…" autofocus>
 <button>Chercher</button>
</form>
<p class="m" id="etat"></p><div id="res"></div>
<script>
async function cherche(e){
 e.preventDefault(); const q=document.getElementById('q').value.trim(); if(!q) return;
 const r=await fetch('/cherche?top=8&q='+encodeURIComponent(q)); const d=await r.json();
 document.getElementById('res').innerHTML=d.resultats.map(x=>
  `<div class="r"><b>${x.rang}. ${x.relpath}</b>
   <div class="m">${x.langue} · couverture ${x.couverture} · score ${x.score}</div>
   <div class="e">${(x.extrait||'').replace(/</g,'&lt;')}</div></div>`).join('')
  || '<p>Aucun résultat.</p>';
}
fetch('/etat').then(r=>r.json()).then(e=>{document.getElementById('etat').textContent=
 `${e.index_documents} textes indexés · ${e.signes} documents signés · ${e.erreurs} erreurs`;});
</script></html>"""


class Handler(BaseHTTPRequestHandler):
    etat: Etat = None

    def _json(self, obj, code=200):
        corps = json.dumps(obj, ensure_ascii=False, indent=1).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        if u.path == "/cherche":
            texte = (q.get("q") or [""])[0]
            top = int((q.get("top") or ["5"])[0])
            res = []
            for rang, (i, score) in enumerate(self.etat.idx.bm25(tokeniser(texte), top), 1):
                d = self.etat.idx.docs[i]
                res.append({"rang": rang, "score": round(score, 4),
                            "relpath": d.get("relpath"), "path": d.get("path"),
                            "langue": d.get("langue"), "couverture": d.get("couverture"),
                            "extrait": (d.get("extrait") or "")[:300]})
            return self._json({"requete": texte, "resultats": res})
        if u.path == "/etat":
            return self._json(self.etat.etat)
        if u.path == "/":
            corps = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
            return
        return self._json({"routes": ["/", "/cherche?q=...&top=5", "/etat"],
                           "usage": "curl 'http://127.0.0.1:8770/cherche?q=Python&top=3'"})

    def log_message(self, fmt, *args):
        print(f"[serve] {self.address_string()} {fmt % args}", flush=True)


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--port", type=int, default=8770)
    a.add_argument("--hote", default="127.0.0.1")
    a.add_argument("--vivant", default=str(RACINE / "work/dossier-vivant"))
    args = a.parse_args()
    Handler.etat = Etat(args.vivant)
    print(f"bibliothèque : {Handler.etat.etat['index_documents']} documents indexés · "
          f"http://{args.hote}:{args.port}/cherche?q=...", flush=True)
    ThreadingHTTPServer((args.hote, args.port), Handler).serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main())
