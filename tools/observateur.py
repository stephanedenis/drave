#!/usr/bin/env python3
"""observateur.py — le dossier vivant : lier, signer, indexer, estimer.

LE DOSSIER VIVANT. Les trois bibliothèques de l'utilisateur —
`Documents/Bibliotheque`, `Documents/pdf`, `GitHub/Biblio` — sont liées par **liens symboliques**
dans `work/dossier-vivant/liens/` (le miroir), puis chaque document est **signé** (la RSN : le corps,
l'annotation, les deux identités), l'index est écrit, et la recherche (`drave search`) et la
vérification (`drave verify`) travaillent sur le dossier.

CE QUI EST TRAITÉ. Les **PDF** (par `pdftotext`), les **EPUB** (le zip XHTML), les **MD/TXT**. Les
**AZW/AZW3/KFX** sont **nommés** (ils demandent calibre) et comptés à part.

L'ETA. À chaque document : `[i/N] chemin · langue · ms · couverture · reste ~X`. La moyenne mobile
des 200 derniers documents donne l'estimé. La reprise est automatique (l'index) ; l'état est écrit
tous les 50 documents.

USAGE.
  python3 tools/observateur.py --seulement-liens          # les 3 bibliothèques → les liens
  python3 tools/observateur.py --limite 5                 # l'essai (5 documents)
  python3 tools/observateur.py                            # tout, avec l'ETA (reprise)
"""
from __future__ import annotations

import argparse, hashlib, html, json, os, pathlib, re, subprocess, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
SOURCES = [pathlib.Path("/home/stephane/Data13TB/stephane/Documents/Bibliotheque"),
           pathlib.Path("/home/stephane/Data13TB/stephane/Documents/pdf"),
           pathlib.Path("/home/stephane/Data13TB/stephane/GitHub/Biblio")]
EXT = {".pdf", ".epub", ".md", ".txt"}
NON = {".azw", ".azw3", ".kfx", ".kfx-zip", ".mobi"}


def inventaire(sources):
    docs, non, casses, doublons, vus = [], 0, 0, 0, set()
    for src in sources:
        if not src.is_dir():
            continue
        for racine, _, fichiers in os.walk(src):
            for f in fichiers:
                p = pathlib.Path(racine) / f
                ext = p.suffix.lower()
                if ext in NON:
                    non += 1
                    continue
                if ext not in EXT:
                    continue
                try:
                    rp = str(p.resolve(strict=True))
                    taille = p.stat().st_size
                except OSError:
                    casses += 1
                    continue
                if rp in vus:      # le même fichier sous deux sources
                    doublons += 1
                    continue
                vus.add(rp)
                docs.append({"source": src.name, "relpath": str(p.relative_to(src)),
                             "path": rp, "ext": ext, "taille": taille})
    return docs, non, casses, doublons


def id_doc(doc):
    return hashlib.sha1(f"{doc['source']}:{doc['relpath']}".encode()).hexdigest()[:16]


def extraire_sur(doc):
    try:
        return nettoyer(extraire(doc["path"], doc["ext"])), None
    except Exception as e:
        return "", str(e)[:160]


def extraire(path, ext):
    if ext == ".pdf":
        r = subprocess.run(["pdftotext", "-q", "-enc", "UTF-8", path, "-"],
                           capture_output=True, timeout=300)
        return r.stdout.decode("utf-8", "ignore")
    if ext == ".epub":
        morceaux = []
        with zipfile.ZipFile(path) as z:
            for n in z.namelist():
                if n.lower().endswith((".xhtml", ".html", ".htm")):
                    morceaux.append(z.read(n).decode("utf-8", "ignore"))
        return " ".join(morceaux)
    return pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")


STOP_FR = set("le la les de des un une et est que qui dans pour avec sur pas il elle nous vous ils sont au aux ce cette ces du en y".split())
STOP_EN = set("the and of to a in is that for with as on are be by it from at or an was were".split())


def nettoyer(t):
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def langue(texte):
    mots = re.findall(r"[a-zàâäéèêëîïôöùûüç']+", texte[:4000].lower())
    fr = sum(1 for m in mots if m in STOP_FR)
    en = sum(1 for m in mots if m in STOP_EN)
    if fr + en == 0:
        return "?"
    return "fr" if fr > en else ("en" if en > fr else "?")


def fmt_reste(secondes):
    secondes = max(0, int(secondes))
    h, r = divmod(secondes, 3600)
    m = r // 60
    return f"{h} h {m:02d}" if h else f"{m} min"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vivant", default=str(RACINE / "work/dossier-vivant"))
    ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--seulement-liens", action="store_true")
    ap.add_argument("--sans-reprise", action="store_true")
    ap.add_argument("--travailleurs", type=int, default=8)
    a = ap.parse_args()
    vivant = pathlib.Path(a.vivant)
    for d in ("liens", "rsn"):
        (vivant / d).mkdir(parents=True, exist_ok=True)
    docs, non, casses, doublons = inventaire(SOURCES)
    print(f"inventaire : {len(docs)} documents · {non} AZW/KFX non supportés · {casses} liens cassés · {doublons} doublons", flush=True)
    if a.seulement_liens:
        n = 0
        for d in docs:
            cible = vivant / "liens" / d["source"] / d["relpath"]
            cible.parent.mkdir(parents=True, exist_ok=True)
            if not cible.is_symlink():
                os.symlink(d["path"], cible)
                n += 1
        print(f"{n} liens créés ({len(docs)} documents)", flush=True)
        return
    index = vivant / "index.jsonl"
    traites = set()
    if index.exists() and not a.sans_reprise:
        for l in index.read_text(encoding="utf-8").splitlines():
            try:
                x = json.loads(l)
                if not x.get("erreur"):
                    traites.add(x["id"])
            except Exception:
                pass
    a_faire = [d for d in docs if id_doc(d) not in traites]
    if a.limite:
        a_faire = a_faire[:a.limite]
    N = len(a_faire)
    print(f"à traiter : {N} (déjà : {len(traites)})", flush=True)
    from tools.drave_quotidien import signer_en, signer_fr
    from tools.rsn_atomes import charger_decomposeur
    from tools.rsn_codec import encoder, verifier
    from tools.lexique_v14 import charger
    decomp, _ = charger_decomposeur()
    lex, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    debut = time.time()
    ms_cum, erreurs, langues = [], 0, {}
    ex = ThreadPoolExecutor(max_workers=a.travailleurs)
    flux = ex.map(extraire_sur, a_faire)
    for i, (d, (texte, err)) in enumerate(zip(a_faire, flux), 1):
        t = time.perf_counter()
        c = doc = None
        if err is None and len(texte.strip()) < 50:
            err = "texte vide (scan ?)"
        if err is None:
            try:
                lg = langue(texte)
                if lg == "en":
                    c = signer_en(texte[:20000], decomp)
                    c["annotation"]["echantillon"] = 20000 if len(texte) > 20000 else None
                elif lg == "fr":
                    c = signer_fr(texte, lex, ybar, langue="fra")
                else:
                    c = signer_fr(texte, lex, ybar, langue="?")
                doc = encoder(c["body"], c["annotation"])
            except Exception as e:
                err = str(e)[:160]
        ms = round((time.perf_counter() - t) * 1000)
        if err:
            erreurs += 1
            with open(vivant / "erreurs.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps({"id": id_doc(d), **d, "erreur": err}, ensure_ascii=False) + "\n")
            ligne = {"id": id_doc(d), **d, "erreur": err, "ms": ms}
        else:
            st = c["annotation"]["statut_l3"]
            langues[c["annotation"]["langue"]] = langues.get(c["annotation"]["langue"], 0) + 1
            (vivant / "rsn" / (id_doc(d) + ".rsn.json")).write_text(
                json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
            ligne = {"id": id_doc(d), **d, "langue": c["annotation"]["langue"], "jetons": c["jetons"],
                     "atomes": c["atomes_distincts"], "couverture": c["annotation"]["couverture"],
                     "inconnu": c["annotation"]["inconnu"],
                     "vrai": sum(1 for s in st.values() if s == "vrai"),
                     "inconnu_statut": sum(1 for s in st.values() if s == "inconnu"),
                     "faux": sum(1 for s in st.values() if s == "faux"),
                     "produit_chiffres": c["produit_chiffres"], "hash": c["hash"], "ms": ms,
                     "valide": not verifier(doc)}
        with open(index, "a", encoding="utf-8") as f:
            f.write(json.dumps(ligne, ensure_ascii=False) + "\n")
        ms_cum.append(ms)
        if len(ms_cum) > 200:
            ms_cum.pop(0)
        if i == 50:            # la mise en route (chargement, premiers livres lourds) ne compte pas
            debut = time.time()
        reste = (N - i) * (time.time() - debut) / i
        couv = f" · couv {c['annotation']['couverture']:.2f}" if c else f" · ⚠️ {err}"
        print(f"[{i:05d}/{N}] {d['source']}/{d['relpath'][:70]} · {ligne.get('langue') or '?'} · {ms} ms{couv} · reste ~{fmt_reste(reste)}", flush=True)
        if i % 50 == 0 or i == N:
            etat = {"debut": debut, "maj": time.time(), "traites": len(traites) + i,
                    "documents": len(docs), "non_supportes": non, "casses": casses, "doublons": doublons, "erreurs": erreurs,
                    "langues": langues, "ms_moyen": round(sum(ms_cum) / len(ms_cum), 2),
                    "reste_s": round(reste)}
            (vivant / "etat.json").write_text(json.dumps(etat, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nfin : {N} documents, {erreurs} erreurs · {fmt_reste(time.time() - debut)}", flush=True)


if __name__ == "__main__":
    main()
