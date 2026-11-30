#!/usr/bin/env python3
"""drave_quotidien.py — LE CLI DU QUOTIDIEN : signer, vérifier, composer, chercher, parler, servir.

L'assemblage de l'existant (la phase 0 du plan d'usage, `docs/pilotage/utilisation.md`) : ce script
ne fait rien de neuf, il **relie** ce qui est mesuré — la RSN (le codec, les deux identités, les
12 refus), les trois mondes (la composition M→F→N), le lexique français consolidé (l'artefact,
0,86 Mo), la parité Rust, le chat, le serveur DRVM.

USAGE.
  python3 tools/drave_quotidien.py sign TEXTE.txt [--langue fr|en] [-o SORTIE.rsn.json]
  python3 tools/drave_quotidien.py verify FICHIER.rsn.json [--sans-rust]
  python3 tools/drave_quotidien.py compose TEXTE.txt [--json]
  python3 tools/drave_quotidien.py search DOSSIER "requête" [--top 5] [--langue fr|en]
  python3 tools/drave_quotidien.py index-livre            # l'index BM25 des 16 300 signés
  python3 tools/drave_quotidien.py search-livre "requête" [--top 5] [--json]
  python3 tools/drave_quotidien.py etat-biblio            # l'état du dossier vivant
  python3 tools/drave_quotidien.py serve-recherche [--port 8770]   # la bibliothèque par HTTP
  python3 tools/drave_quotidien.py chat-local ["question"] [--bibliotheque]   # le 3 B, ou le RAG local
  python3 tools/drave_quotidien.py chat [options de tools/chat.py]
  python3 tools/drave_quotidien.py serve [--port 8766]
  python3 tools/drave_quotidien.py aide | version

LES LANGUES. `en` : le décomposeur Panini (les atomes, l'ordre, **les rôles**) — le corps complet.
`fr` : le lexique consolidé (les atomes, les degrés) — **les rôles manquent** (`?`), et c'est écrit :
un document français signé aujourd'hui porte `"roles": "inconnus"` dans son annotation.
"""
from __future__ import annotations

import argparse, json, pathlib, subprocess, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
GLU = "·"
TAU = 0.01  # le seuil Ł3 mesuré (flou-calibration)

ATOMES = [("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17), ("№", 19),
          ("⊕", 23), ("⊗", 29), ("λ", 31), ("⊞", 37), ("≍", 41), ("≡", 43)]
PREMIER = dict(ATOMES)


def lire(fichier: str) -> str:
    if fichier == "-":
        return sys.stdin.read()
    return pathlib.Path(fichier).read_text(encoding="utf-8")


def signer_en(texte: str, decomp=None) -> dict:
    from tools.rsn_atomes import charger_decomposeur, corps
    if decomp is None:
        decomp, _ = charger_decomposeur()
    return corps(decomp, texte)


def signer_fr(texte: str, lex=None, ybar=None, langue: str = "fra") -> dict:
    """Le corps français par le lexique consolidé : les atomes, les degrés ; les rôles manquent."""
    from tools.lexique_v14 import ATOMES as SYM, charger
    from tools.v14_francais import mots_fr
    if lex is None:
        lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    mots = [m for m in mots_fr(texte) if m]
    comptes = {s: 0 for s in SYM}
    degres = {s: 0.0 for s in SYM}
    ordre, niveaux = [], []
    inconnus = 0
    for w in mots:
        v = lex.get(w)
        niveaux.append("?")
        if not v:
            inconnus += 1
            ordre.append(GLU)
            continue
        for s, x in v.items():
            degres[s] += x
        dom = max(v, key=v.get)
        ordre.append(dom if dom in PREMIER else GLU)
        comptes[dom] += 1
    total = sum(degres.values())
    degres = {s: round(x / total, 6) if total else 0.0 for s, x in degres.items()}
    couverture = round(1.0 - inconnus / max(len(mots), 1), 4)
    inconnu = round(inconnus / max(len(mots), 1), 4)
    statut = {s: ("vrai" if x >= TAU else ("inconnu" if x > 0 or inconnu > 0 else "faux"))
              for s, x in degres.items()}
    body = {"version": 0, "atomes": {s: n for s, n in comptes.items() if n},
            "ordre": "".join(ordre), "niveaux": niveaux}
    annotation = {"degres": degres, "confiance": None, "inconnu": inconnu,
                  "couverture": couverture, "langue": langue, "roles": "inconnus",
                  "statut_l3": statut}
    produit = 1
    for s, n in comptes.items():
        if n:
            produit *= PREMIER[s] ** n
    from tools.rsn_atomes import canonique, sha
    return {"jetons": len(mots), "contenus": len(mots), "atomes_distincts": sum(1 for n in comptes.values() if n),
            "produit": str(produit), "produit_chiffres": len(str(produit)),
            "hash": sha(canonique(body)), "body": body, "annotation": annotation,
            "produit_vide": produit == 1}


def resumer(c: dict, nom: str = "") -> str:
    n = c["annotation"]["statut_l3"]
    vrai = sum(1 for s in n.values() if s == "vrai")
    inc = sum(1 for s in n.values() if s == "inconnu")
    faux = sum(1 for s in n.values() if s == "faux")
    return (f"{nom + ' : ' if nom else ''}{c['jetons']} mots · {c['atomes_distincts']} atomes · "
            f"produit {c['produit_chiffres']} chiffres · hash {c['hash'][:16]}…\n"
            f"  couverture {c['annotation']['couverture']:.2f} · inconnu {c['annotation']['inconnu']:.2f} · "
            f"statuts vrai {vrai} / inconnu {inc} / faux {faux}")


def cmd_sign(a) -> int:
    from tools.rsn_codec import encoder, verifier
    texte = lire(a.fichier)
    c = signer_fr(texte) if a.langue == "fr" else signer_en(texte)
    doc = encoder(c["body"], c["annotation"])
    refus = verifier(doc)
    if refus:
        print("  ❌ le document produit est refusé : " + ",".join(refus)); return 3
    sortie = pathlib.Path(a.sortie) if a.sortie else (pathlib.Path(a.fichier + ".rsn.json") if a.fichier != "-" else pathlib.Path("sortie.rsn.json"))
    sortie.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(resumer(c, a.fichier))
    print(f"  → {sortie}")
    return 0


def cmd_verify(a) -> int:
    from tools.rsn_codec import verifier
    doc = json.loads(lire(a.fichier))
    refus = verifier(doc)
    if refus:
        print("REFUS RSN : " + ",".join(refus)); return 3
    print("VALIDE (codec Python)")
    if not a.sans_rust:
        rust = RACINE / "drave-core/target/release/drave"
        if rust.exists():
            r = subprocess.run([str(rust), "--rsn-doc", a.fichier], capture_output=True, text=True)
            if r.returncode != 0:
                print("REFUS RSN (Rust) : " + r.stderr.strip().replace("REFUS RSN : ", "")); return 3
            print("VALIDE (codec Rust) — les deux codecs sont d'accord")
        else:
            print("  (codec Rust absent : construire drave-core)")
    return 0


def cmd_compose(a) -> int:
    from tools.compose_sens import composer
    from tools.rsn_atomes import charger_decomposeur
    decomp, _ = charger_decomposeur()
    r = composer(decomp, lire(a.fichier))
    for nom, ok in r["coherence"].items():
        print(f"  {'✅' if ok else '❌'} {nom}")
    print(resumer({"jetons": r["jetons"], "atomes_distincts": len(r["atomes_corps"]),
                    "produit": r["produit"], "produit_chiffres": r["produit_chiffres"], "hash": r["hash"],
                    "annotation": {"couverture": r["doc"]["annotation"]["couverture"],
                                    "inconnu": r["inconnu"], "statut_l3": r["statuts"]}}, a.fichier))
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(r["doc"], ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  → {a.json}")
    return 0 if r["coherent"] else 1


def vecteur(degres: dict) -> list[float]:
    return [float(degres.get(s, 0.0)) for s, _ in ATOMES]


def cosinus(u: list[float], v: list[float]) -> float:
    nu = sum(x * x for x in u) ** 0.5
    nv = sum(x * x for x in v) ** 0.5
    if not nu or not nv:
        return 0.0
    return sum(x * y for x, y in zip(u, v)) / (nu * nv)


def cmd_search(a) -> int:
    dossier = pathlib.Path(a.dossier)
    docs = sorted(dossier.glob("*.rsn.json"))
    if not docs:
        print(f"aucun *.rsn.json dans {dossier}"); return 1
    query = lire_a = a.requete
    c = signer_fr(a.requete) if a.langue == "fr" else signer_en(a.requete)
    q = vecteur(c["annotation"]["degres"])
    scores = []
    for d in docs:
        try:
            doc = json.loads(d.read_text(encoding="utf-8"))
            deg = doc.get("annotation", {}).get("degres", {})
            scores.append((cosinus(q, vecteur(deg)), d.name))
        except Exception:
            continue
    scores.sort(reverse=True)
    # les titres : si l'index du dossier vivant est à côté, on affiche le chemin, pas l'id
    titres = {}
    idx = dossier.parent / "index.jsonl"
    if idx.exists():
        for l in idx.read_text(encoding="utf-8", errors="ignore").splitlines():
            try:
                x = json.loads(l)
                titres[x["id"]] = f"{x.get('source', '?')}/{x.get('relpath', '?')}"
            except Exception:
                pass
    print(f"requête ({a.langue}) : {resumer(c).splitlines()[0]}")
    for s, nom in scores[: a.top]:
        id_ = nom.replace(".rsn.json", "")
        print(f"  {s:.3f}  {titres.get(id_, nom)}")
    return 0


def cmd_chat_local(a) -> int:
    import os
    args = [sys.executable, str(RACINE / "tools/chat_local.py")]
    if a.une_fois:
        args += ["--une-fois", a.une_fois]
    if a.bibliotheque:
        args.append("--bibliotheque")
    os.execv(sys.executable, args)


def cmd_chat(a) -> int:
    import os
    os.execv(sys.executable, [sys.executable, str(RACINE / "tools/chat.py")] + a.reste)


def cmd_serve(a) -> int:
    rust = RACINE / "drave-core/target/release/drave"
    if not rust.exists():
        print("le moteur Rust n'est pas construit : cd drave-core && cargo build --release"); return 1
    modele = a.modele or "work/n2ac/mix1024-60k.drvm"
    print(f"serveur DRVM du moteur Rust sur le port {a.port} (inspection, pas encore la génération)…")
    return subprocess.run([str(rust), "--drvm-serve", str(RACINE / modele), str(a.port)]).returncode


def cmd_index_livre(a) -> int:
    return subprocess.run([sys.executable, str(RACINE / "tools/recherche.py"),
                           "--construire"]).returncode


def cmd_search_livre(a) -> int:
    cmd = [sys.executable, str(RACINE / "tools/recherche.py"),
           "--requete", a.requete, "--top", str(a.top)]
    if a.json:
        cmd += ["--json", a.json]
    return subprocess.run(cmd).returncode


def cmd_serve_recherche(a) -> int:
    import os
    os.execv(sys.executable, [sys.executable, str(RACINE / "tools/serve_recherche.py"),
                              "--port", str(a.port)])


def cmd_etat_biblio(a) -> int:
    import collections
    vus, lignes = set(), []
    for l in open(RACINE / "work/dossier-vivant/index.jsonl", encoding="utf-8"):
        x = json.loads(l)
        if x.get("id") in vus:      # les doublons de démarrage de la première passe
            continue
        vus.add(x.get("id"))
        lignes.append(x)
    ok = [x for x in lignes if not x.get("erreur")]
    langs = collections.Counter(x.get("langue") or "?" for x in ok)
    src = collections.Counter(x.get("source") for x in lignes)
    cov = [x["couverture"] for x in ok if x.get("couverture") is not None]
    termes = RACINE / "work/dossier-vivant/termes.jsonl"
    n_termes = sum(1 for _ in open(termes, encoding="utf-8")) if termes.exists() else 0
    print(f"bibliothèque : {len(lignes)} documents · {len(ok)} signés · "
          f"{len(lignes) - len(ok)} erreurs")
    print(f"langues : {dict(langs.most_common())}")
    print(f"sources : {dict(src.most_common())}")
    if cov:
        print(f"couverture moyenne : {sum(cov) / len(cov):.4f}")
    print(f"index de termes : {n_termes} documents")
    return 0


def cmd_aide(a) -> int:
    print(__doc__)
    return 0


def cmd_version(a) -> int:
    print("drave (CLI du quotidien) — RSN v0, trois mondes N6, lexique V14 30 k, codec Rust 12/12")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="drave", description="Le CLI du quotidien : signer, vérifier, composer, chercher, parler, servir.")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("sign", help="signer un texte → un document RSN"); p.add_argument("fichier"); p.add_argument("--langue", choices=["fr", "en"], default="en"); p.add_argument("-o", "--sortie"); p.set_defaults(f=cmd_sign)
    p = sub.add_parser("verify", help="vérifier un document RSN (les deux codecs)"); p.add_argument("fichier"); p.add_argument("--sans-rust", action="store_true"); p.set_defaults(f=cmd_verify)
    p = sub.add_parser("compose", help="composer un texte (M→F→N)"); p.add_argument("fichier"); p.add_argument("--json"); p.set_defaults(f=cmd_compose)
    p = sub.add_parser("search", help="chercher par le sens dans un dossier de RSN"); p.add_argument("dossier"); p.add_argument("requete"); p.add_argument("--top", type=int, default=5); p.add_argument("--langue", choices=["fr", "en"], default="fr"); p.set_defaults(f=cmd_search)
    p = sub.add_parser("index-livre", help="construire l'index BM25 de la bibliothèque"); p.set_defaults(f=cmd_index_livre)
    p = sub.add_parser("search-livre", help="chercher par les mots dans la bibliothèque"); p.add_argument("requete"); p.add_argument("--top", type=int, default=5); p.add_argument("--json"); p.set_defaults(f=cmd_search_livre)
    p = sub.add_parser("etat-biblio", help="l'état du dossier vivant"); p.set_defaults(f=cmd_etat_biblio)
    p = sub.add_parser("serve-recherche", help="la bibliothèque par HTTP"); p.add_argument("--port", type=int, default=8770); p.set_defaults(f=cmd_serve_recherche)
    p = sub.add_parser("chat", help="parler au modèle (tools/chat.py)"); p.add_argument("reste", nargs=argparse.REMAINDER); p.set_defaults(f=cmd_chat)
    p = sub.add_parser("chat-local", help="l'assistant local 3 B (llama-server, GPU)"); p.add_argument("une_fois", nargs="?"); p.add_argument("--bibliotheque", action="store_true"); p.set_defaults(f=cmd_chat_local)
    p = sub.add_parser("serve", help="le serveur DRVM du moteur Rust"); p.add_argument("--port", type=int, default=8766); p.add_argument("--modele"); p.set_defaults(f=cmd_serve)
    p = sub.add_parser("aide", help="l'aide"); p.set_defaults(f=cmd_aide)
    p = sub.add_parser("version", help="la version"); p.set_defaults(f=cmd_version)
    a = ap.parse_args()
    if not getattr(a, "f", None):
        ap.print_help(); return 0
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
