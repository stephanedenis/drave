#!/usr/bin/env python3
"""lexique_de.py — un lexique V14 allemand par transfert d'embeddings, et le banc FR↔DE.

POURQUOI. Le banc sémantique (N6.8) a montré que les 14 atomes apparient les articles français et
anglais ; la généralisation **fra/allemand** était bloquée : le fichier FR/DE de Panini ne contient
que **30 mots par atome**. Ce script construit un lexique allemand **par transfert** : chaque mot
allemand est plongé par **bge-m3** (multilingue), ses **k plus proches voisins français** dans le
lexique V14 (22 999 mots) sont trouvés, et leurs poids d'atomes sont moyennés (pondérés par le
cosinus). On obtient un mot allemand → 14 poids, on signe les articles allemands de la DUDH, et on
mesure l'appariement **FR → DE** (cosinus centré, permutations, baseline lexical).

LE DISPOSITIF. `reports/lexique-v14-30k.meta.json` (le lexique FR) ; bge-m3 en `llama-server
--embeddings` ; les 31 articles `fra`+`deu` de `data/udhr/articles.jsonl` ; k = 10 ; les mots vides
allemands ; l'artefact `reports/lexique-de.npz` + `lexique-de.meta.json` ; le banc
`reports/banc-semantique-de.json`.

CE QUI N'EST PAS MESURÉ. La qualité du transfert (un mot allemand peut avoir des voisins français
faux) ; les mots allemands hors des 31 articles ; la polysémie ; le fait que bge-m3 est un modèle
de **phrases**, pas de mots.

USAGE.
  python3 tools/lexique_de.py --construire          # le lexique DE (serveur bge-m3 sur 8120)
  python3 tools/lexique_de.py --banc --permutations 10000
"""

import argparse
import hashlib
import json
import pathlib
import random
import re
import subprocess
import sys
import time
import urllib.request

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.lexique_v14 import ATOMES, charger  # noqa: E402
from tools.rsn_atomes import charger_decomposeur  # noqa: E402
from tools.drave_quotidien import signer_fr  # noqa: E402

STOP_DE = set("""der die das und in zu von mit sich des auf für ist im dem nicht ein eine als auch
es an werden aus er hat dass sie nach wird bei einer um am sind noch wie einem über einen so zum war
haben nur oder aber vor zur bis mehr durch man sein wurde sei welche ihre ihr wir ich du alle allem
allen aller alles vom beim seit ohne unter zwischen gegen wegen während kann können muss müssen soll
sollen darf dürfen will wollen mag mögen dieser diese dieses diesen diesem""".split())
MOT_DE = re.compile(r"[a-zäöüß]+")
MOT_FR = re.compile(r"[a-zàâäéèêëîïôöùûüç']+")
BGE = RACINE.parent.parent / "modeles/gguf/bge-m3-FP16.gguf"


class ServeurBge:
    """bge-m3 en serveur d'embeddings, démarré par ce processus (le shell le tuerait)."""

    def __init__(self, modele, port, log=None):
        self.port = port
        self.log = open(log or (RACINE / "work/lexique-de-serveur.log"), "a") if log is not False else None
        self.proc = subprocess.Popen(
            ["llama-server", "-m", str(modele), "--port", str(port), "-ngl", "99",
             "-c", "512", "--embeddings", "--no-webui", "-t", "8", "-np", "1"],
            stdout=self.log or subprocess.DEVNULL, stderr=self.log or subprocess.DEVNULL)

    def attendre(self, timeout=180):
        import time
        debut = time.time()
        while time.time() - debut < timeout:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                    if r.status == 200:
                        return time.time() - debut
            except Exception:
                time.sleep(0.5)
        raise TimeoutError("le serveur bge ne répond pas")

    def stop(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=15)
        except Exception:
            self.proc.kill()
        if self.log:
            self.log.close()


def articles_de():
    arts = {}
    for l in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(l)
        if isinstance(d.get("art"), int) and d.get("iso3") == "fra" and d.get("texte"):
            arts.setdefault(d["art"], {})["fra"] = d["texte"]
        if isinstance(d.get("art"), int) and d.get("iso3") == "deu" and d.get("texte"):
            arts.setdefault(d["art"], {})["deu"] = d["texte"]
    return {a: v for a, v in sorted(arts.items()) if "fra" in v and "deu" in v}


def vocab_de(textes):
    mots = set()
    for t in textes:
        for m in MOT_DE.findall(t.lower()):
            if len(m) >= 3 and m not in STOP_DE:
                mots.add(m)
    return sorted(mots)


def lot_embeddings(morceau, url):
    corps = json.dumps({"input": morceau, "model": "bge"}).encode()
    req = urllib.request.Request(url + "/v1/embeddings", data=corps,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.loads(r.read())
    return [x["embedding"] for x in d["data"]]


def embeddings(textes, url, lot=256):
    """Les vecteurs bge-m3 des textes, par lots, dans l'ordre."""
    vecs = []
    for i in range(0, len(textes), lot):
        morceau = textes[i:i + lot]
        corps = json.dumps({"input": morceau, "model": "bge"}).encode()
        req = urllib.request.Request(url + "/v1/embeddings", data=corps,
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.loads(r.read())
        vecs.extend([x["embedding"] for x in d["data"]])
        print(f"  embeddings {min(i + lot, len(textes))}/{len(textes)}", flush=True)
    return np.array(vecs, dtype=np.float32)


def vecteur_fr(lex, mot):
    v = lex.get(mot)
    if not v:
        return None
    return np.array([float(v.get(a, 0.0)) for a in ATOMES], dtype=np.float32)


def construire(args):
    lex, _ = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    arts = articles_de()
    textes_de = [arts[a]["deu"] for a in arts]
    vde = vocab_de(textes_de)
    print(f"{len(arts)} articles fra+deu · {len(vde)} mots allemands", flush=True)
    mots_fr = [m for m in lex]
    print(f"{len(mots_fr)} mots français", flush=True)
    srv = None
    url = args.url
    if url == "auto" and not args.par_lot:
        srv = ServeurBge(args.modele_bge, args.port)
        attente = srv.attendre()
        print(f"serveur bge prêt en {attente:.1f} s", flush=True)
        url = f"http://127.0.0.1:{args.port}"
    textes = mots_fr + vde
    E = None
    if args.par_lot:
        # un serveur par lot : le serveur bge ferme la connexion après quelques centaines de tâches
        E = []
        for b, i in enumerate(range(0, len(textes), args.lot)):
            port = 8300 + (b % 50)
            s = ServeurBge(args.modele_bge, port)
            s.attendre()
            E.extend(lot_embeddings(textes[i:i + args.lot], f"http://127.0.0.1:{port}"))
            s.stop()
            time.sleep(0.5)
            if b % 20 == 0:
                print(f"  lot {b} · {min(i + args.lot, len(textes))}/{len(textes)}", flush=True)
        E = np.array(E, dtype=np.float32)
        if srv:
            srv.stop()
        srv = None
    if E is None:
        E = []
        lot = 64
        try:
            if srv:
                for i in range(0, len(textes), lot):
                    if i and (i // lot) % 20 == 0:
                        srv.stop()
                        srv = ServeurBge(args.modele_bge, args.port)
                        srv.attendre()
                    E.extend(lot_embeddings(textes[i:i + lot], url))
                    if (i // lot) % 20 == 0:
                        print(f"  embeddings {min(i + lot, len(textes))}/{len(textes)}", flush=True)
                E = np.array(E, dtype=np.float32)
            else:
                E = embeddings(textes, url)
        finally:
            if srv:
                srv.stop()
    Efr, Ede = E[:len(mots_fr)], E[len(mots_fr):]
    Efr /= np.linalg.norm(Efr, axis=1, keepdims=True) + 1e-9
    Ede /= np.linalg.norm(Ede, axis=1, keepdims=True) + 1e-9
    Wfr = np.array([vecteur_fr(lex, m) for m in mots_fr], dtype=np.float32)
    Wfr = np.nan_to_num(Wfr)
    print("kNN…", flush=True)
    de_lex = {}
    for i, mot in enumerate(vde):
        sims = Ede[i] @ Efr.T
        k = min(args.k, len(mots_fr))
        idx = np.argpartition(-sims, k)[:k]
        w = np.clip(sims[idx], 0, None)
        if w.sum() == 0:
            continue
        de_lex[mot] = (Wfr[idx] * w[:, None]).sum(0) / w.sum()
    print(f"{len(de_lex)} mots allemands projetés (k={args.k})", flush=True)
    mots = sorted(de_lex)
    M = np.array([de_lex[m] for m in mots], dtype=np.float16)
    np.savez(RACINE / "reports/lexique-de.npz", mots=np.array(mots, dtype=object), W=M)
    meta = {"format": "LEXVIE-DE", "version": 1, "type": "lexique-v14-de",
            "date": "2026-11-30", "mots": len(mots), "atomes": len(ATOMES),
            "provenance": "transfert bge-m3, k plus proches voisins du lexique FR 22 999 mots",
            "k": args.k, "articles": len(arts),
            "sha256": hashlib.sha256(M.tobytes()).hexdigest()}
    (RACINE / "reports/lexique-de.meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"artefact : reports/lexique-de.npz · {len(mots)} mots · sha256 {meta['sha256'][:12]}")
    return 0


def signer_de(texte, lex_de):
    deg = np.zeros(len(ATOMES), dtype=np.float32)
    inconnus = 0
    mots = 0
    for m in MOT_DE.findall(texte.lower()):
        if len(m) < 3 or m in STOP_DE:
            continue
        mots += 1
        v = lex_de.get(m)
        if v is None:
            inconnus += 1
            continue
        deg += v
    total = deg.sum()
    if total:
        deg = deg / total
    return deg, (round(1.0 - inconnus / max(mots, 1), 4))


def metriques(rangs):
    mrr = sum(1.0 / r for r in rangs) / len(rangs)
    p1 = sum(1 for r in rangs if r == 1) / len(rangs)
    p5 = sum(1 for r in rangs if r <= 5) / len(rangs)
    return round(mrr, 4), round(p1, 4), round(p5, 4)


def rangs_avec_exaequo(S):
    out = []
    for i in range(S.shape[0]):
        s = S[i]
        plus = int(np.sum(s > s[i] + 1e-9))
        egal = int(np.sum(np.abs(s - s[i]) <= 1e-9))
        rr = float(np.mean([1.0 / r for r in range(plus + 1, plus + egal + 1)]))
        out.append(rr)
    return out


def banc(args):
    d = np.load(RACINE / "reports/lexique-de.npz", allow_pickle=True)
    mots = [str(x) for x in d["mots"]]
    W = d["W"].astype(np.float32)
    lex_de = {m: W[i] for i, m in enumerate(mots)}
    lex_fr, ybar = charger(RACINE / "reports/lexique-v14-30k.meta.json", avec_ybar=True)
    arts = articles_de()
    ids = list(arts)
    # FR : signer_fr ; DE : le lexique transféré
    F = []
    for a in ids:
        c = signer_fr(arts[a]["fra"], lex_fr, ybar, langue="fra")
        F.append([float(c["annotation"]["degres"].get(x, 0.0)) for x in ATOMES])
    F = np.array(F, dtype=np.float32)
    D, couv = [], []
    for a in ids:
        v, c = signer_de(arts[a]["deu"], lex_de)
        D.append(v); couv.append(c)
    D = np.array(D, dtype=np.float32)
    print(f"couverture allemande moyenne : {np.mean(couv):.3f}", flush=True)

    def cos(A, B, centre=False):
        if centre:
            A = A - A.mean(0, keepdims=True)
            B = B - B.mean(0, keepdims=True)
        na = np.linalg.norm(A, axis=1); na[na == 0] = 1
        nb = np.linalg.norm(B, axis=1); nb[nb == 0] = 1
        return (A / na[:, None]) @ (B / nb[:, None]).T

    S = cos(F, D, centre=True)
    r = rangs_avec_exaequo(S)
    mrr = sum(r) / len(r)
    p1 = sum(1 for x in r if x >= 1.0 - 1e-9) / len(r)
    p5 = sum(1 for x in r if x >= 1.0 / 5) / len(r)
    print(f"FR → DE (centré) : MRR {mrr:.4f} · P@1 {p1:.4f} · P@5 {p5:.4f}")
    rng = random.Random(20261130)
    nuls = []
    for _ in range(args.permutations):
        perm = list(range(len(ids))); rng.shuffle(perm)
        rr = rangs_avec_exaequo(cos(F, D[perm], centre=True))
        nuls.append(sum(rr) / len(rr))
    p = (1 + sum(1 for x in nuls if x >= mrr)) / (1 + len(nuls))
    print(f"permutation : nul {np.mean(nuls):.4f} ± {np.std(nuls):.4f} · p {p:.4f}")
    res = {"schema": "drave.banc-semantique-de", "version": 1, "date": "2026-11-30",
           "dispositif": {"articles": len(ids), "lexique": "reports/lexique-de.npz",
                           "couverture_moyenne": round(float(np.mean(couv)), 4),
                           "permutations": args.permutations,
                           "metrique": "cosinus centré des 14 degrés, rang de l'article"},
           "fr_vers_de": {"mrr": round(mrr, 4), "p@1": round(p1, 4), "p@5": round(p5, 4),
                           "rangs": [round(x, 4) for x in r]},
           "permutation": {"nul_moyen": round(float(np.mean(nuls)), 4),
                            "nul_ecart": round(float(np.std(nuls)), 4), "p": round(p, 4)},
           "hasard": round(1.0 / len(ids), 4)}
    pathlib.Path(RACINE / "reports/banc-semantique-de.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("JSON : reports/banc-semantique-de.json")
    return 0


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--construire", action="store_true")
    a.add_argument("--banc", action="store_true")
    a.add_argument("--url", default="auto")
    a.add_argument("--port", type=int, default=8121)
    a.add_argument("--modele-bge", default=str(BGE))
    a.add_argument("--k", type=int, default=10)
    a.add_argument("--par-lot", action="store_true")
    a.add_argument("--lot", type=int, default=100)
    a.add_argument("--permutations", type=int, default=10000)
    args = a.parse_args()
    if args.construire:
        return construire(args)
    if args.banc:
        return banc(args)
    a.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(principal())
