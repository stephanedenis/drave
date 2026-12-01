#!/usr/bin/env python3
"""chat_local.py — l'assistant local 3 B, branché sur llama-server (GPU).

POURQUOI. Le banc de la Phase C a montré que **Qwen2.5-3B-Instruct** fait **23/24** à 123 tok/s
sur les 2 × RTX 5000, et que le 0,5 B (17/24) hallucine. Ce script rend le 3 B **utilisable** :
il démarre `llama-server` (CUDA), attend qu'il soit prêt, tient la **conversation** (l'historique
des messages), et rend la réponse — une fois (`--une-fois`) ou en REPL.

LE DISPOSITIF. `llama-server` (`-ngl 99`, `-c 4096`) ; l'API `/v1/chat/completions` (le gabarit
Qwen) ; l'historique des messages ; température 0,3 ; 256 jetons par réponse. Le serveur est
**arrêté** à la sortie.

CE QUI N'EST PAS MESURÉ. La vérité des réponses ; le raisonnement long ; le français soutenu. Le
banc (`tools/banc_modele.py`) mesure 23/24 sur 24 invites faciles — c'est un plancher.

USAGE.
  python3 tools/chat_local.py --une-fois "Quelle est la capitale de la France ?"
  python3 tools/chat_local.py                 # REPL (Ctrl-D ou /quitter)
  python3 tools/drave_quotidien.py chat-local --une-fois "..."
"""

import argparse
import json
import pathlib
import subprocess
import sys
import time
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.recherche import tokeniser  # noqa: E402

# Les mots de la question qui ne sont pas des sujets : la question se reformule avant le BM25.
STOP_REQUETE = set("""comment pourquoi quelle quel quelles quels qui que quoi dit disent parle
parlent livre livres bibliotheque resume explique donne trouve sait savoir peux peut quoi est-ce
quels sont sont-ils sont-elles ecrit ecrits ecrite ecrivain auteur auteurs titre titres""".split())


def mots_requete(question):
    return [t for t in tokeniser(question) if t not in STOP_REQUETE]
MODELE = RACINE.parent / "modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf"
if not MODELE.exists():
    MODELE = RACINE.parent.parent / "modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf"


class Serveur:
    def __init__(self, modele, port, ctx=4096, parallel=1):
        self.port = port
        self.proc = subprocess.Popen(
            ["llama-server", "-m", str(modele), "--port", str(port), "-ngl", "99",
             "-c", str(ctx), "--no-webui", "-t", "16", "-np", str(parallel)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def est_vivant(self):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                return r.status == 200
        except Exception:
            return False

    def attendre(self, timeout=180):
        debut = time.time()
        while time.time() - debut < timeout:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                    if r.status == 200:
                        return time.time() - debut
            except Exception:
                time.sleep(0.5)
        raise TimeoutError("le serveur ne répond pas")

    def repondre(self, messages, n_predict, temperature):
        corps = json.dumps({"messages": messages, "max_tokens": n_predict,
                             "temperature": temperature}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/v1/chat/completions", data=corps,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.loads(r.read())
        m = d["choices"][0]["message"]
        # un modèle de raisonnement met le raisonnement dans `reasoning_content`
        return ((m.get("content") or "") + "\n" + (m.get("reasoning_content") or "")).strip()

    def stop(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=15)
        except Exception:
            self.proc.kill()


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--modele", default=str(MODELE))
    a.add_argument("--port", type=int, default=8090)
    a.add_argument("--ctx", type=int, default=4096)
    a.add_argument("--n-predict", type=int, default=256)
    a.add_argument("--temperature", type=float, default=0.3)
    a.add_argument("--une-fois", default=None)
    a.add_argument("--bibliotheque", action="store_true",
                   help="répondre à partir des extraits de la bibliothèque (BM25 + citations)")
    a.add_argument("--top", type=int, default=3)
    a.add_argument("--verifier-citations", action="store_true",
                   help="signaler les noms et nombres de la réponse absents des passages")
    a.add_argument("--retrieval", choices=["bm25", "titre", "fusion"], default="fusion")
    a.add_argument("--sans-passages", action="store_true",
                   help="donner le début du document au lieu du passage autour du mot")
    args = a.parse_args()

    if not pathlib.Path(args.modele).exists():
        sys.exit(f"modèle absent : {args.modele}")
    idx = None
    titre_inv = {}
    if args.bibliotheque:
        from tools.recherche import Index, tokeniser
        idx = Index(str(RACINE / "work/dossier-vivant"))
        # l'index des titres : jeton du chemin → documents (pour la fusion BM25 + titre)
        for i, d in enumerate(idx.docs):
            for t in set(tokeniser(d.get("relpath") or "")):
                titre_inv.setdefault(t, []).append(i)
        print(f"[chat-local] bibliothèque : {len(idx.docs)} textes indexés", file=sys.stderr,
              flush=True)

    def top_titre(toks, k):
        scores = {}
        for t in toks:
            j = idx.vi.get(t)
            if j is None:
                continue
            w = float(idx.idf[j])
            for i in titre_inv.get(t, ()):
                scores[i] = scores.get(i, 0.0) + w
        return sorted(scores.items(), key=lambda x: -x[1])[:k]

    def top_fusion(toks, k, rrf_k=60):
        acc = {}
        for liste in (idx.bm25(toks, 50), top_titre(toks, 50)):
            for r, (i, _) in enumerate(liste, 1):
                acc[i] = acc.get(i, 0.0) + 1.0 / (rrf_k + r)
        return sorted(acc.items(), key=lambda x: -x[1])[:k]

    def contexte(question):
        """Les passages de la bibliothèque pour la question (BM25 + fenêtre autour du mot)."""
        toks = mots_requete(question)
        res = (top_fusion(toks, args.top) if args.retrieval == "fusion"
               else top_titre(toks, args.top) if args.retrieval == "titre"
               else idx.bm25(toks, args.top))
        morceaux = []
        for k, (i, score) in enumerate(res, 1):
            d = idx.docs[i]
            extrait = d.get("extrait") or ""
            if not args.sans_passages:
                try:
                    from tools.index_texte import extraire_borne
                    texte = extraire_borne(d.get("path"), d.get("ext") or ".pdf")
                    bas = texte.lower()
                    pos = next((bas.find(t) for t in toks if bas.find(t) >= 0), -1)
                    if pos >= 0:
                        extrait = " ".join(texte[max(0, pos - 250):pos + 750].split())
                except Exception:
                    pass
            morceaux.append(f"[{k}] {d.get('relpath')} — {extrait[:900]}")
        return "\n".join(morceaux), res

    from tools.citations import verifier as verifier_citations

    def controler(rep, ctx):
        if not args.verifier_citations:
            return
        noms, nombres = verifier_citations(rep, [ctx])
        if noms or nombres:
            print(f"[citations] ⚠ absents des extraits : "
                  f"{', '.join(noms + nombres)}", file=sys.stderr, flush=True)

    srv = Serveur(args.modele, args.port, args.ctx)
    try:
        attente = srv.attendre()
        print(f"[chat-local] {pathlib.Path(args.modele).name} · prêt en {attente:.1f} s · "
              f"port {args.port}", file=sys.stderr, flush=True)
        messages = [{"role": "system", "content":
                     "Tu es Drave, un assistant local. Réponds en français, brièvement et exactement."}]
        if args.bibliotheque:
            messages[0]["content"] = (
                "Tu es Drave. Réponds à la question en t'appuyant UNIQUEMENT sur les extraits "
                "fournis. Cite les sources par leur numéro ([1], [2]) après chaque affirmation. "
                "Si les extraits ne contiennent pas la réponse, dis-le clairement.")
        if args.une_fois:
            invite = args.une_fois
            if args.bibliotheque:
                ctx, _ = contexte(invite)
                invite = f"Extraits :\n{ctx}\n\nQuestion : {invite}"
            messages.append({"role": "user", "content": invite})
            rep = srv.repondre(messages, args.n_predict, args.temperature)
            print(rep)
            if args.bibliotheque:
                controler(rep, invite)
            return 0
        while True:
            try:
                invite = input("vous> ")
            except EOFError:
                print()
                break
            if invite.strip() in ("/quitter", "/quit", "/q"):
                break
            if not invite.strip():
                continue
            contenu = invite
            if args.bibliotheque:
                ctx, _ = contexte(invite)
                contenu = f"Extraits :\n{ctx}\n\nQuestion : {invite}"
            messages.append({"role": "user", "content": contenu})
            rep = srv.repondre(messages, args.n_predict, args.temperature)
            messages.append({"role": "assistant", "content": rep})
            print(f"drave> {rep}\n")
            if args.bibliotheque:
                controler(rep, contenu)
        return 0
    finally:
        srv.stop()


if __name__ == "__main__":
    sys.exit(principal())
