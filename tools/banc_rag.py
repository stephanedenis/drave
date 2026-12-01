#!/usr/bin/env python3
"""banc_rag.py — le banc RAG à gold : 50 questions, trois répétitions, température 0.

POURQUOI. Le premier essai RAG (5 questions) a montré la mécanique et sa variance, mais pas de
mesure : pas de gold, pas de répétition, pas de contrôle de citation. Ce banc construit **50
questions à réponse vérifiable dans la bibliothèque** :
  · 25 **auteur** — « Qui a écrit « <titre> » ? » ; le gold est le **nom de l'auteur** du chemin
    `catalogue/<Auteur>/<Titre>/…` (extrait du contexte, pas de la connaissance du modèle) ;
  · 25 **mot rare** — « Quel livre parle de « <mot> » ? » ; le mot est un terme **rare** (df ≤ 15)
    d'un document, le gold est un **fragment du titre** du document.
Chaque question est posée **3 fois** à température 0, avec les **3 premiers textes** (BM25) et le
**passage autour du mot** ; on mesure : le **retrieval** (le bon document est-il dans le top 3 ?),
la **réponse** (le gold est-il dans la réponse ?), la **citation** (le rang du bon document est-il
cité ?) et le **temps**.

LE DISPOSITIF. `work/dossier-vivant/bm25-meta.json` (les documents dédoublonnés) ;
`work/dossier-vivant/termes.jsonl` (les termes par document) ; `bm25.npz` (les df) ;
`tools/chat_local.Serveur` (le 3 B) ; `tools/recherche.Index` ; `index_texte.extraire_borne`.

CE QUI N'EST PAS MESURÉ. La qualité de la réponse au-delà du gold (le nom, le titre) ; la
pertinence rédactionnelle ; les questions à réponse longue ; la connaissance du modèle (le gold
est dans le contexte, par construction).

USAGE.
  python3 tools/banc_rag.py --n 50 --repetitions 3
  python3 tools/banc_rag.py --n 10 --repetitions 1   # l'essai
"""

import argparse
import json
import pathlib
import re
import sys
import time

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.recherche import Index, tokeniser  # noqa: E402
from tools.chat_local import Serveur, MODELE, mots_requete  # noqa: E402
from tools.index_texte import extraire_borne  # noqa: E402
from tools.citations import verifier as verifier_citations  # noqa: E402

PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")
MOT = re.compile(r"[a-zà-ÿ0-9']+")


def norm(s):
    return " ".join(s.lower().translate(PLI).split())


def fragments(relpath):
    """(auteur, titre) d'un chemin `catalogue/<Auteur>/<Titre> (id)/…` ; None si douteux."""
    m = re.match(r"^(?:catalogue_OLD_[^/]+|catalogue)/([^/]+)/([^/]+)/", relpath or "")
    if not m:
        return None
    auteur, titre = m.group(1).strip(), m.group(2).strip()
    if "inconnu" in auteur.lower() or "www." in auteur.lower():
        return None
    if "document sans titre" in auteur.lower() or "collectif" in auteur.lower():
        return None
    mots = auteur.replace(",", " ").split()
    if not (2 <= len(mots) <= 3):
        return None
    if any(not re.match(r"^[A-ZÀ-Ý][a-zà-ÿ.'-]+$|^[A-Z]\.?$", x) for x in mots):
        return None
    titre = re.sub(r"\s*\(\d+\)\s*$", "", titre)
    titre = re.sub(r"\s*-\s*[^-]{2,40}$", "", titre)   # « Titre - Auteur »
    if re.match(r"^\d", titre) or "inconnu" in titre.lower():
        return None                                    # une cote Dewey, pas un titre
    if len(titre) < 15 or len(titre.split()) < 3:
        return None
    return auteur, titre


def items(meta, termes, df, n_auteur=50, n_mot=0):
    out = []
    for d in meta:
        if len(out) >= n_auteur:
            break
        f = fragments(d.get("relpath") or "")
        if not f:
            continue
        auteur, titre = f
        gold = norm(auteur.replace(",", " ").split()[-1])
        if len(gold) < 3:
            continue
        out.append({"type": "auteur", "question": f"Qui a écrit « {titre} » ? "
                    "Réponds par le nom de l'auteur.", "gold": gold,
                    "doc_id": d["id"], "relpath": d["relpath"]})
    # les mots rares : un terme du document, df ≤ 15, assez long
    par_id = {t["id"]: t for t in termes}
    for d in meta:
        if len(out) >= n_auteur + n_mot:
            break
        t = par_id.get(d["id"])
        if not t or not t.get("termes"):
            continue
        candidats = [(mot, tf) for mot, tf in t["termes"].items()
                     if len(mot) >= 7 and tf >= 3 and df.get(mot, 10**9) <= 15]
        if not candidats:
            continue
        mot = max(candidats, key=lambda x: x[1])[0]
        base = (d.get("relpath") or "").rsplit("/", 1)[-1]
        base = re.sub(r"\.(pdf|epub|md|txt)$", "", base, flags=re.I)
        base = re.sub(r"\s*\(\d+\)\s*$", "", base)
        base = re.sub(r"\s*-\s*[^-]{2,40}$", "", base)
        if len(base) < 15 or len(base.split()) < 3 or re.match(r"^\d", base):
            continue
        gold = norm(" ".join(base.split()[:5]))
        out.append({"type": "mot", "question": f"Quel livre parle de « {mot} » ? "
                    "Donne le titre du livre.", "gold": gold,
                    "doc_id": d["id"], "relpath": d["relpath"]})
    return out


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--n", type=int, default=50)
    a.add_argument("--n-auteur", type=int, default=50)
    a.add_argument("--n-mot", type=int, default=0)
    a.add_argument("--repetitions", type=int, default=3)
    a.add_argument("--retrieval", choices=["bm25", "titre", "fusion"], default="bm25")
    a.add_argument("--top", type=int, default=3)
    a.add_argument("--n-predict", type=int, default=200)
    a.add_argument("--modele", default=str(MODELE))
    a.add_argument("--port", type=int, default=8110)
    a.add_argument("--json", default=str(RACINE / "reports/banc-rag.json"))
    args = a.parse_args()

    idx = Index(str(RACINE / "work/dossier-vivant"))
    termes = [json.loads(l) for l in open(RACINE / "work/dossier-vivant/termes.jsonl",
                                          encoding="utf-8")]
    d = np.load(RACINE / "work/dossier-vivant/bm25.npz", allow_pickle=True)
    vocab = [str(x) for x in d["vocab"]]
    df = {t: int(n) for t, n in zip(vocab, np.diff(d["indptr"]))}
    meta = idx.docs
    # le retrieval par titre : les jetons du chemin (titre + auteur), pondérés par l'IDF
    import math
    N = len(meta)
    idf = {t: math.log(1.0 + N / (1.0 + n)) for t, n in df.items()}
    titre_toks = [set(tokeniser(d.get("relpath") or "")) for d in meta]

    def top_titre(toks, k):
        scores = [(sum(idf.get(t, 0.0) for t in toks if t in titre_toks[i]), i)
                  for i in range(N)]
        scores.sort(reverse=True)
        return [(i, sc) for sc, i in scores[:k]]

    def rrf(listes, k=60):
        acc = {}
        for liste in listes:
            for r, (i, _) in enumerate(liste, 1):
                acc[i] = acc.get(i, 0.0) + 1.0 / (k + r)
        return sorted(acc.items(), key=lambda x: -x[1])[:args.top]

    tous = items(meta, termes, df, args.n_auteur, args.n_mot)
    choisis = tous[:args.n]
    print(f"{len(tous)} questions construites · {len(choisis)} retenues "
          f"({sum(1 for q in choisis if q['type']=='auteur')} auteur, "
          f"{sum(1 for q in choisis if q['type']=='mot')} mot)", flush=True)

    srv = Serveur(args.modele, args.port)
    attente = srv.attendre()
    print(f"serveur prêt en {attente:.1f} s", flush=True)
    res = []
    try:
        for k, q in enumerate(choisis, 1):
            if not srv.est_vivant():
                print(f"[banc] serveur mort à la question {k} : redémarrage", flush=True)
                srv.stop()
                srv = Serveur(args.modele, args.port)
                srv.attendre()
            toks = mots_requete(q["question"])
            if args.retrieval == "titre":
                top = top_titre(toks, args.top)
            elif args.retrieval == "fusion":
                top = rrf([idx.bm25(toks, 50), top_titre(toks, 50)])
            else:
                top = idx.bm25(toks, args.top)
            ids = [idx.docs[i]["id"] for i, _ in top]
            rangs = [r + 1 for r, (i, _) in enumerate(top) if idx.docs[i]["id"] == q["doc_id"]]
            morceaux = []
            for r, (i, score) in enumerate(top, 1):
                doc = idx.docs[i]
                ext = doc.get("extrait") or ""
                try:
                    texte = extraire_borne(doc.get("path"), doc.get("ext") or ".pdf")
                    bas = texte.lower()
                    pos = next((bas.find(t) for t in toks if bas.find(t) >= 0), -1)
                    if pos >= 0:
                        ext = " ".join(texte[max(0, pos - 250):pos + 750].split())
                except Exception:
                    pass
                morceaux.append(f"[{r}] {doc.get('relpath')} — {ext[:900]}")
            ctx = "\n".join(morceaux)
            reps = []
            for _ in range(args.repetitions):
                t0 = time.perf_counter()
                try:
                    rep = srv.repondre([
                        {"role": "system", "content":
                         "Tu es Drave. Réponds en t'appuyant UNIQUEMENT sur les extraits. "
                         "Cite [1], [2] ou [3]. Si les extraits ne répondent pas, dis-le."},
                        {"role": "user", "content":
                         f"Extraits :\n{ctx}\n\nQuestion : {q['question']}"}],
                        args.n_predict, 0.0)
                except Exception as e:
                    rep = ""
                noms, nombres = verifier_citations(rep, [ctx], q["question"])
            reps.append({"reponse": rep[:700], "ms": round((time.perf_counter() - t0) * 1000),
                         "fidelite": not noms and not nombres,
                         "noms_absents": noms, "nombres_absents": nombres})
            ok_rep = [q["gold"] in norm(r["reponse"]) for r in reps]
            cite = [any(f"[{x}]" in r["reponse"] for x in (rangs or [-1])) for r in reps]
            res.append({**q, "ctx": ctx[:2500], "retrieval": bool(rangs), "rang": rangs[0] if rangs else None,
                        "reponses_ok": ok_rep, "citees": cite, "reps": reps,
                        "ms": round(sum(r["ms"] for r in reps) / len(reps), 1)})
            print(f"[{k:02d}/{len(choisis)}] {'✅' if any(ok_rep) else '❌'} "
                  f"{'R' if rangs else '—'} · {q['type']:6s} · {q['question'][:48]}", flush=True)
    finally:
        srv.stop()

    n = len(res)
    ag = {"questions": n, "retrieval@3": round(sum(r["retrieval"] for r in res) / n, 4),
          "reponse@1": round(sum(1 for r in res if r["reponses_ok"][0]) / n, 4),
          "reponse@3rep": round(sum(1 for r in res if any(r["reponses_ok"])) / n, 4),
          "citation@1": round(sum(1 for r in res if r["citees"][0]) / n, 4),
          "fidelite@1": round(sum(1 for r in res if r["reps"][0]["fidelite"]) / n, 4),
          "fidelite@3": round(sum(1 for r in res if any(x["fidelite"] for x in r["reps"])) / n, 4),
          "ms_moyen": round(sum(r["ms"] for r in res) / n, 1)}
    sortie = {"schema": "drave.banc-rag", "version": 1, "date": "2026-11-30",
              "dispositif": {"modele": pathlib.Path(args.modele).name, "top": args.top,
                              "retrieval": args.retrieval,
                              "repetitions": args.repetitions, "temperature": 0.0,
                              "passages": True, "n_predict": args.n_predict},
              "agregat": ag, "questions": res}
    pathlib.Path(args.json).write_text(json.dumps(sortie, ensure_ascii=False, indent=1),
                                       encoding="utf-8")
    print(f"\nretrieval@3 {ag['retrieval@3']:.1%} · réponse@1 {ag['reponse@1']:.1%} · "
          f"réponse@3rep {ag['reponse@3rep']:.1%} · citation@1 {ag['citation@1']:.1%} · "
          f"fidélité@1 {ag['fidelite@1']:.1%} · "
          f"{ag['ms_moyen']} ms")
    print(f"JSON : {args.json}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
