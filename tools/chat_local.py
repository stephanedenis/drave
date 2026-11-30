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
MODELE = RACINE.parent / "modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf"
if not MODELE.exists():
    MODELE = RACINE.parent.parent / "modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf"


class Serveur:
    def __init__(self, modele, port, ctx=4096):
        self.port = port
        self.proc = subprocess.Popen(
            ["llama-server", "-m", str(modele), "--port", str(port), "-ngl", "99",
             "-c", str(ctx), "--no-webui"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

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
        return d["choices"][0]["message"].get("content") or ""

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
    args = a.parse_args()

    if not pathlib.Path(args.modele).exists():
        sys.exit(f"modèle absent : {args.modele}")
    srv = Serveur(args.modele, args.port, args.ctx)
    try:
        attente = srv.attendre()
        print(f"[chat-local] {pathlib.Path(args.modele).name} · prêt en {attente:.1f} s · "
              f"port {args.port}", file=sys.stderr, flush=True)
        messages = [{"role": "system", "content":
                     "Tu es Drave, un assistant local. Réponds en français, brièvement et exactement."}]
        if args.une_fois:
            messages.append({"role": "user", "content": args.une_fois})
            print(srv.repondre(messages, args.n_predict, args.temperature))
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
            messages.append({"role": "user", "content": invite})
            rep = srv.repondre(messages, args.n_predict, args.temperature)
            messages.append({"role": "assistant", "content": rep})
            print(f"drave> {rep}\n")
        return 0
    finally:
        srv.stop()


if __name__ == "__main__":
    sys.exit(principal())
