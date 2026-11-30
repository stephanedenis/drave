#!/usr/bin/env python3
"""recherche.py — la recherche dans la bibliothèque : les mots (BM25), le sens (les degrés), la fusion.

POURQUOI. `drave search` compare les **14 degrés** de la RSN : c'est un sac de sens, pas un index
de mots — il ne sait pas rendre « où est ce passage ? ». Ce script construit un index **BM25** à
partir de `work/dossier-vivant/termes.jsonl` (les 600 termes les plus fréquents de chaque document,
avec un extrait), répond aux requêtes avec le chemin, la langue, la couverture et le statut, et
mesure le retrieval sur un banc de requêtes étiquetées.

LE DISPOSITIF. `termes.jsonl` (l'index de termes, produit par `index_texte.py`) ; l'index inversé
compressé `bm25.npz` + `bm25-meta.json` (construction unique, chargement rapide) ; les mots vides
FR + EN ; BM25 (k1 1,5, b 0,75). Le **mode sens** relit les `annotation.degres` des RSN (14
flottants) et compare le cosinus ; la **fusion** est le RRF (somme des rangs inverses).

CE QUI N'EST PAS MESURÉ. Les termes rares (l'index garde les 600 plus fréquents par document) ;
les documents sans texte (les 285 OCR n'ont pas de texte stocké, seulement leur RSN) ; la
sémantique des requêtes sans mot-clé (le banc étiqueté est lexical).

USAGE.
  python3 tools/recherche.py --construire
  python3 tools/recherche.py --requete "apprendre Python" --top 5
  python3 tools/recherche.py --benchmark work/requetes.json --json reports/recherche-banc.json
"""

import argparse
import collections
import json
import math
import pathlib
import re
import sys

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.observateur import STOP_FR, STOP_EN  # noqa: E402
from tools.index_texte import extraire_borne  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
TERMES = VIVANT / "termes.jsonl"
TERMES_OCR = VIVANT / "termes-ocr.jsonl"
NPZ = VIVANT / "bm25.npz"
META = VIVANT / "bm25-meta.json"
NPZ_D = VIVANT / "degres.npz"
IDS_D = VIVANT / "degres-ids.json"
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇", "№", "⊕", "⊗", "λ", "⊞", "≍", "≡"]
STOP = STOP_FR | STOP_EN
MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
MOT_TITRE = re.compile(r"[a-zàâäéèêëîïôöùûüç0-9']+")
LANGS = {"c", "r", "d"}   # les langages d'une lettre : un mot du titre, pas du bruit
PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")


def plier(mot):
    """Replie les accents : l'utilisateur tape « mystere », le texte dit « mystère »."""
    return mot.translate(PLI)
K1, B = 1.5, 0.75


def tokeniser(texte):
    return [plier(m) for m in MOT.findall(texte.lower())
            if (len(m) >= 3 or m in LANGS) and m not in STOP]


def tokeniser_titre(relpath):
    """Les mots du chemin : le titre et l'auteur, qui portent le sujet du document."""
    t = relpath.lower().replace("/", " ").replace("_", " ").replace("-", " ").replace(".", " ")
    return [plier(m) for m in MOT_TITRE.findall(t) if (len(m) >= 2 or m in LANGS) and m not in STOP]


def charger_hashes(vivant):
    """id → hash (l'identité RSN) depuis les deux index ; les copies partagent le hash."""
    h = {}
    for nom in ("index.jsonl", "ocr-index.jsonl"):
        f = vivant / nom
        if not f.exists():
            continue
        for l in open(f, encoding="utf-8"):
            d = json.loads(l)
            if d.get("hash"):
                h[d["id"]] = d["hash"]
    return h


def _score_chemin(relpath):
    """Le meilleur chemin d'un texte : descriptif d'abord, hors `catalogue_OLD`, puis le plus long.

    Un nom générique (`f254410784_New_PDF_Document.pdf`) porte le texte mais pas son titre : le
    garder perd le mot qui rend le document trouvable (mesuré sur le scan Mandarin)."""
    r = (relpath or "").lower()
    base = pathlib.Path(r).name
    generique = 1 if (re.match(r"f\d+", base) or "new_pdf_document" in base
                      or "document sans titre" in base or "inconnu" in base) else 0
    vieux = 1 if "catalogue_old" in r else 0
    return (generique, vieux, -len(r))


def construire(vivant=None, dedup=True):
    """Lit termes.jsonl et écrit l'index inversé (vocab, indptr, indices, tf, longueurs).

    Dédoublonnage par le **hash** (l'identité RSN) : les copies du même texte ne sont indexées
    qu'une fois, mais leurs **titres sont fusionnés** (le bonus de titre ×3) et le **meilleur
    chemin** est gardé — sinon on perd le titre qui porte la requête (mesuré : 0,8267 → 0,7083).
    """
    vivant = pathlib.Path(vivant) if vivant else VIVANT
    termes_f = vivant / "termes.jsonl"
    termes_ocr_f = vivant / "termes-ocr.jsonl"
    npz_f = vivant / "bm25.npz"
    meta_f = vivant / "bm25-meta.json"
    hashes = charger_hashes(vivant)
    lignes = list(open(termes_f, encoding="utf-8"))
    if termes_ocr_f.exists():
        lignes += list(open(termes_ocr_f, encoding="utf-8"))

    # passe 1 : les groupes (hash) et le titre réuni de toutes les copies
    groupes, par_hash = [], {}
    for idx, l in enumerate(lignes):
        d = json.loads(l)
        if d.get("erreur"):
            continue
        h = hashes.get(d["id"])
        titre = collections.Counter(tokeniser_titre(d.get("relpath") or ""))
        if dedup and h and h in par_hash:
            g = par_hash[h]
            g["copies"] += 1
            g["titre"].update(titre)
            if _score_chemin(d.get("relpath")) < _score_chemin(
                    json.loads(lignes[g["keep"]]).get("relpath")):
                g["keep"] = idx
            continue
        g = {"keep": idx, "titre": titre, "copies": 0}
        if dedup and h:
            par_hash[h] = g
        groupes.append(g)

    # passe 2 : les documents et les postings
    docs, postings = [], collections.defaultdict(list)
    for g in groupes:
        d = json.loads(lignes[g["keep"]])
        h = hashes.get(d["id"])
        i = len(docs)
        docs.append({k: d.get(k) for k in
                     ("id", "source", "relpath", "path", "ext", "langue", "couverture",
                      "vrai", "inconnu", "faux", "atomes", "n", "extrait")} |
                    {"hash": h, "copies": g["copies"]})
        termes = collections.Counter()
        for t, tf in d["termes"].items():
            termes[plier(t)] += tf
        for t, tf in g["titre"].items():
            termes[t] = termes.get(t, 0) + 3 * tf
        for t, tf in termes.items():
            postings[t].append((i, tf))

    vocab = sorted(postings)
    vi = {t: j for j, t in enumerate(vocab)}
    indptr = np.zeros(len(vocab) + 1, dtype=np.int64)
    indices, tfs = [], []
    for t in vocab:
        for i, tf in postings[t]:
            indices.append(i)
            tfs.append(tf)
        indptr[vi[t] + 1] = len(indices)
    np.savez(npz_f,
             vocab=np.array(vocab, dtype=object),
             indptr=indptr,
             indices=np.array(indices, dtype=np.int32),
             tfs=np.array(tfs, dtype=np.uint16),
             doc_len=np.array([d["n"] or 1 for d in docs], dtype=np.int32))
    meta_f.write_text(json.dumps(docs, ensure_ascii=False), encoding="utf-8")
    df = np.diff(indptr)
    idf = np.log((len(docs) - df + 0.5) / (df + 0.5) + 1.0)
    print(f"index construit : {len(docs)} documents, {len(vocab)} termes, "
          f"{len(indices)} paires · {npz_f.stat().st_size / 1e6:.1f} Mo + "
          f"{meta_f.stat().st_size / 1e6:.1f} Mo")
    print(f"termes les plus fréquents : " +
          ", ".join(f"{vocab[i]} ({int(df[i])})" for i in np.argsort(-df)[:8]))
    return 0


def charger_degres(vivant=None):
    """La matrice (documents × 14) des degrés RSN, alignée sur les documents de l'index."""
    vivant = pathlib.Path(vivant) if vivant else VIVANT
    npz_d, ids_d = vivant / "degres.npz", vivant / "degres-ids.json"
    if npz_d.exists() and ids_d.exists():
        return np.load(npz_d)["degres"], json.loads(ids_d.read_text(encoding="utf-8"))
    import glob
    ids = [d["id"] for d in json.loads((vivant / "bm25-meta.json").read_text(encoding="utf-8"))]
    fichiers = {pathlib.Path(p).name.replace(".rsn.json", ""): p
                for p in glob.glob(str(vivant / "rsn" / "*.rsn.json"))}
    M = np.zeros((len(ids), 14), dtype=np.float32)
    for r, id_ in enumerate(ids):
        p = fichiers.get(id_)
        if not p:
            continue
        try:
            d = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
            deg = (d.get("annotation") or {}).get("degres") or {}
            for k, a in enumerate(ATOMES):
                M[r, k] = float(deg.get(a, 0.0))
        except Exception:
            pass
    np.savez(npz_d, degres=M)
    ids_d.write_text(json.dumps(ids, ensure_ascii=False), encoding="utf-8")
    return M, ids


def signer(texte, langue="fr"):
    """La signature V14 d'une requête : le lexique pour le français, le décomposeur pour l'anglais."""
    from tools.drave_quotidien import signer_fr, signer_en
    if langue == "fr":
        from tools.lexique_v14 import charger
        lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
        c = signer_fr(texte, lex, ybar, langue="fra")
    else:
        from tools.rsn_atomes import charger_decomposeur
        decomp, _ = charger_decomposeur()
        c = signer_en(texte, decomp)
    deg = (c.get("annotation") or {}).get("degres") or {}
    return np.array([float(deg.get(a, 0.0)) for a in ATOMES], dtype=np.float32)


def sens_topk(qv, M, top=10):
    nq = np.linalg.norm(qv)
    if nq == 0:
        return []
    nd = np.linalg.norm(M, axis=1)
    nd[nd == 0] = 1.0
    scores = (M @ qv) / (nd * nq)
    ordre = np.argsort(-scores)
    return [(int(i), float(scores[i])) for i in ordre[:top]]


def rrf(listes, k=60, top=10):
    """La fusion par rang réciproque : chaque liste apporte 1/(k + rang)."""
    score = collections.defaultdict(float)
    for liste in listes:
        for rang, (i, _) in enumerate(liste, 1):
            score[i] += 1.0 / (k + rang)
    ordre = sorted(score.items(), key=lambda kv: -kv[1])
    return ordre[:top]


class Index:
    def __init__(self, vivant=None):
        vivant = pathlib.Path(vivant) if vivant else VIVANT
        d = np.load(vivant / "bm25.npz", allow_pickle=True)
        self.vocab = [str(x) for x in d["vocab"]]
        self.vi = {t: j for j, t in enumerate(self.vocab)}
        self.indptr = d["indptr"]
        self.indices = d["indices"]
        self.tfs = d["tfs"].astype(np.float32)
        self.doc_len = d["doc_len"].astype(np.float32)
        self.avgdl = float(self.doc_len.mean())
        self.docs = json.loads((vivant / "bm25-meta.json").read_text(encoding="utf-8"))
        df = np.diff(self.indptr).astype(np.float32)
        self.idf = np.log((len(self.docs) - df + 0.5) / (df + 0.5) + 1.0)

    def bm25(self, tokens, top=10):
        scores = np.zeros(len(self.docs), dtype=np.float32)
        vus = set()
        for t in tokens:
            j = self.vi.get(t)
            if j is None or j in vus:
                continue
            vus.add(j)
            a, b = self.indptr[j], self.indptr[j + 1]
            docs = self.indices[a:b]
            tf = self.tfs[a:b]
            dl = self.doc_len[docs]
            contrib = self.idf[j] * (tf * (K1 + 1.0)) / (tf + K1 * (1.0 - B + B * dl / self.avgdl))
            scores[docs] += contrib
        ordre = np.argsort(-scores)
        return [(int(i), float(scores[i])) for i in ordre[:top] if scores[i] > 0]

    def par_chemin(self, chemon):
        return [i for i, d in enumerate(self.docs) if chemon.lower() in (d.get("relpath") or "").lower()]


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--construire", action="store_true")
    a.add_argument("--sans-dedup", action="store_true", help="ne pas dédoublonner par hash")
    a.add_argument("--requete", default=None)
    a.add_argument("--top", type=int, default=5)
    a.add_argument("--json", default=None)
    a.add_argument("--benchmark", default=None)
    a.add_argument("--extrait", action="store_true",
                   help="rendre le passage autour du premier mot de la requête (relit le document)")
    a.add_argument("--mode", choices=["bm25", "sens", "fusion"], default="bm25")
    a.add_argument("--langue", choices=["fr", "en"], default="fr")
    a.add_argument("--vivant", default=str(VIVANT))
    args = a.parse_args()

    if args.construire:
        return construire(args.vivant, dedup=not args.sans_dedup)

    idx = Index(args.vivant)

    def ligne(i, score):
        d = idx.docs[i]
        return {"rang": None, "score": round(score, 4), "id": d.get("id"),
                "relpath": d.get("relpath"), "path": d.get("path"),
                "langue": d.get("langue"), "couverture": d.get("couverture"),
                "vrai": d.get("vrai"), "inconnu": d.get("inconnu"), "faux": d.get("faux"),
                "extrait": (d.get("extrait") or "")[:220]}

    if args.requete:
        tokens = tokeniser(args.requete)
        res = [ligne(i, s) for i, s in idx.bm25(tokens, args.top)]
        if args.extrait:
            for r in res:
                try:
                    texte = extraire_borne(r["path"], pathlib.Path(r["path"]).suffix)
                except Exception:
                    texte = ""
                bas = texte.lower()
                pos = next((bas.find(t) for t in tokens if bas.find(t) >= 0), -1)
                if pos >= 0:
                    r["passage"] = " ".join(texte[max(0, pos - 160):pos + 240].split())
                else:
                    r["passage"] = " ".join(texte[:300].split())
        for k, r in enumerate(res, 1):
            r["rang"] = k
            print(f"{k}. [{r['score']:.3f}] {r['relpath']}")
            print(f"   {r['langue']} · couv {r['couverture']} · vrai {r['vrai']}/inconnu "
                  f"{r['inconnu']}/faux {r['faux']}")
            print(f"   {r['extrait'][:180].replace(chr(10), ' ')}")
            if args.extrait and r.get("passage"):
                print(f"   … {r['passage'][:260]}")
        if args.json:
            pathlib.Path(args.json).write_text(json.dumps(res, ensure_ascii=False, indent=1),
                                               encoding="utf-8")
        return 0

    if args.benchmark:
        import time
        queries = json.loads(pathlib.Path(args.benchmark).read_text(encoding="utf-8"))
        M, _ = charger_degres(args.vivant) if args.mode != "bm25" else (None, None)
        resultats, mrrs, p5, temps = [], [], [], []
        for q in queries:
            t0 = time.perf_counter()
            toks = tokeniser(q["requete"])
            res = idx.bm25(toks, 10)
            if args.mode != "bm25":
                qv = signer(q["requete"], args.langue)
                sens = sens_topk(qv, M, 50)
                res = sens[:10] if args.mode == "sens" else rrf([idx.bm25(toks, 50), sens], top=10)
            ms = (time.perf_counter() - t0) * 1000
            temps.append(ms)
            attendu = q["attendu"].lower()
            rangs = [i for i, _ in res]
            pos = next((k + 1 for k, i in enumerate(rangs)
                        if attendu in (idx.docs[i].get("relpath") or "").lower()), None)
            mrrs.append(1.0 / pos if pos else 0.0)
            p5.append(1.0 if pos and pos <= 5 else 0.0)
            resultats.append({"requete": q["requete"], "attendu": q["attendu"],
                              "rang": pos, "top": [idx.docs[i].get("relpath") for i, _ in res[:5]],
                              "ms": round(ms, 1)})
        n = len(queries)
        out = {"n": n, "mrr@10": round(sum(mrrs) / n, 4), "p@5": round(sum(p5) / n, 4),
               "ms_moyen": round(sum(temps) / n, 1),
               "ms_median": round(sorted(temps)[n // 2], 1),
               "requetes": resultats}
        pathlib.Path(args.json).write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                          encoding="utf-8")
        print(f"MRR@10 {out['mrr@10']} · P@5 {out['p@5']} · {out['ms_moyen']} ms "
              f"(médiane {out['ms_median']} ms) sur {n} requêtes")
        for r in resultats:
            print(f"  {'✅' if r['rang'] else '❌'} rang {r['rang'] or '—'} · {r['requete'][:60]}")
        return 0

    a.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
