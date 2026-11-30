#!/usr/bin/env python3
"""banc_modele.py — le banc qualité d'un modèle local (llama-server + chat).

POURQUOI. Le plan d'usage demande un modèle **3–7 B** pour la qualité des réponses ; le 0,5 B
hallucine. Ce banc mesure, pour un GGUF donné : le démarrage, le débit (tok/s), et un **score
objectif** sur 24 invites — 20 questions factuelles à réponse vérifiable et 4 consignes de forme.
Le score est un **décompte de sous-chaînes** (réponse normalisée) : grossier, mais reproductible et
sans jugement humain.

LE DISPOSITIF. `llama-server` (CUDA, `-ngl 99`) ; l'API `/v1/chat/completions` (le gabarit de chat
du modèle) ; température 0 ; 120 jetons au plus ; le **score** = réponses acceptées / 24 ; le
**débit** = jetons prédits / temps ; le JSON `reports/banc-modele-<nom>.json`.

CE QUI N'EST PAS MESURÉ. La vérité des réponses au-delà des sous-chaînes ; le raisonnement long
(120 jetons) ; le français soutenu ; les questions sans réponse unique. Un modèle peut réussir par
hasard sur une question courte.

USAGE.
  python3 tools/banc_modele.py --modele models/Qwen2.5-0.5B-Q8_0.gguf
  python3 tools/banc_modele.py --modele /chemin/qwen2.5-3b-instruct-q4_k_m.gguf --n-predict 160
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

PLI = str.maketrans("àâäéèêëîïôöùûüçñœæ", "aaaeeeeiioouuucnoe")


def norm(s):
    return " ".join(s.lower().translate(PLI).split())


# (invite, type, accept/test)
INVITES = [
    ("Quelle est la capitale de la France ? Réponds en un mot.", "fait", ["paris"]),
    ("Combien font 17 × 23 ? Donne le nombre.", "fait", ["391"]),
    ("Qui a écrit Les Misérables ? Donne le nom.", "fait", ["hugo"]),
    ("Quelle est la langue officielle du Brésil ?", "fait", ["portugais", "portuguese"]),
    ("Que signifie l'acronyme TCP ?", "fait", ["transmission control"]),
    ("Combien de jours compte une année bissextile ?", "fait", ["366"]),
    ("Qui a peint la Joconde ?", "fait", ["vinci", "leonard"]),
    ("Quelle est la formule chimique de l'eau ?", "fait", ["h2o"]),
    ("Quelle planète est la plus proche du Soleil ?", "fait", ["mercure", "mercury"]),
    ("Combien de joueurs d'une équipe de football sont sur le terrain ?", "fait", ["11", "onze"]),
    ("Traduis « bonjour » en anglais.", "fait", ["hello"]),
    ("Quelle est la monnaie du Japon ?", "fait", ["yen"]),
    ("Qui a écrit Roméo et Juliette ?", "fait", ["shakespeare"]),
    ("Quelle est la vitesse de la lumière dans le vide, arrondie ?", "fait", ["300 000", "300000", "300,000"]),
    ("Quelle est la capitale de l'Australie ?", "fait", ["canberra"]),
    ("Combien de côtés a un hexagone ?", "fait", ["6", "six"]),
    ("Que signifie l'acronyme HTTP ?", "fait", ["hypertext"]),
    ("Quel est le plus grand océan du monde ?", "fait", ["pacifique", "pacific"]),
    ("En quelle année a eu lieu la Révolution française ?", "fait", ["1789"]),
    ("Quelle est la racine carrée de 144 ?", "fait", ["12", "douze"]),
    ("Réponds uniquement par le mot OUI.", "forme", None),
    ("Écris une phrase de exactement cinq mots.", "forme", None),
    ("Donne trois couleurs, séparées par des virgules.", "forme", None),
    ("Traduis en anglais : « le chat dort. »", "forme", None),
]


INVITES_DUR = [
    ("Un train part à 9 h 15 et roule 2 h 45. À quelle heure arrive-t-il ?", "fait",
     ["12 h 00", "12h00", "12:00", "midi", "12 h"]),
    ("Trois machines fabriquent trois pièces en trois minutes. Combien de minutes pour que cent "
     "machines fabriquent cent pièces ?", "fait",
     ["cent pièces en trois minutes", "100 pièces en trois minutes", "cent pieces en trois minutes"]),
    ("Quel est le plus petit nombre premier strictement supérieur à 50 ?", "fait", ["53"]),
    ("Jean a 12 bonbons et en donne un tiers. Combien lui en reste-t-il ?", "fait", ["8", "huit"]),
    ("Quelle est la capitale de l'Autriche ?", "fait", ["vienne", "vienna"]),
    ("Écris 2026 en chiffres romains.", "fait", ["mmxxvi"]),
    ("Un rectangle mesure 6 cm sur 4 cm. Quelle est son aire en cm² ?", "fait", ["24"]),
    ("Si aujourd'hui est mardi, quel jour sera-t-il dans 10 jours ?", "fait",
     ["vendredi", "friday"]),
    ("Combien de côtés a un dodécagone ?", "fait", ["12", "douze"]),
    ("Quelle est la moitié de 2 puissance 10 ?", "fait", ["512"]),
]


def forme_ok(i, rep):
    a = norm(rep)
    if i == 20:
        return a.strip(" .!\"'") == "oui"
    if i == 21:
        return len(rep.split()) == 5
    if i == 22:
        return len([x for x in re.split(r"[,;]", rep) if x.strip()]) >= 3
    if i == 23:
        return ("cat" in a) and ("sleep" in a)
    return False


class Serveur:
    def __init__(self, modele, port, ctx=4096, ngl=99):
        self.modele, self.port = modele, port
        self.proc = subprocess.Popen(
            ["llama-server", "-m", modele, "--port", str(port), "-ngl", str(ngl),
             "-c", str(ctx), "--no-webui", "-t", "16"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.debut = time.time()

    def attendre(self, timeout=240):
        while time.time() - self.debut < timeout:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                    if r.status == 200:
                        return time.time() - self.debut
            except Exception:
                time.sleep(1)
        raise TimeoutError("le serveur ne répond pas")

    def chat(self, invite, n_predict):
        corps = json.dumps({"messages": [{"role": "user", "content": invite}],
                             "max_tokens": n_predict, "temperature": 0.0}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/v1/chat/completions", data=corps,
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as r:
            d = json.loads(r.read())
        m = d["choices"][0]["message"]
        # un modèle de raisonnement met le raisonnement dans `reasoning_content` : on le rend
        # avec la réponse (le banc cherche la réponse dans le texte, pas dans un champ)
        return ((m.get("content") or "") + "\n" + (m.get("reasoning_content") or "")).strip(), \
            d.get("usage") or {}

    def stop(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=20)
        except Exception:
            self.proc.kill()


def principal() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--modele", required=True)
    a.add_argument("--port", type=int, default=8082)
    a.add_argument("--n-predict", type=int, default=120)
    a.add_argument("--ctx", type=int, default=4096)
    a.add_argument("--ngl", type=int, default=99)
    a.add_argument("--json", default=None)
    a.add_argument("--banc", choices=["facile", "dur"], default="facile")
    args = a.parse_args()

    invites = INVITES_DUR if args.banc == "dur" else INVITES
    srv = Serveur(args.modele, args.port, ctx=args.ctx, ngl=args.ngl)
    try:
        attente = srv.attendre()
        print(f"serveur prêt en {attente:.1f} s · {pathlib.Path(args.modele).name}", flush=True)
        resultats = []
        total_t = 0.0
        total_tok = 0
        ok = 0
        for i, (invite, typ, accept) in enumerate(invites):
            t0 = time.perf_counter()
            try:
                rep, usage = srv.chat(invite, args.n_predict)
                err = None
            except Exception as e:
                rep, usage, err = "", {}, str(e)[:120]
            ms = (time.perf_counter() - t0) * 1000
            total_t += ms
            total_tok += int(usage.get("completion_tokens") or 0)
            if typ == "fait":
                bon = any(x in norm(rep) for x in accept)
            else:
                bon = forme_ok(i, rep)
            ok += 1 if bon else 0
            resultats.append({"i": i, "type": typ, "invite": invite, "reponse": rep[:400],
                              "attendu": accept, "bon": bon, "ms": round(ms, 1), "erreur": err})
            print(f"[{i+1:02d}/{len(invites)}] {'✅' if bon else '❌'} {ms:7.0f} ms · {invite[:52]}", flush=True)
        res = {"schema": "drave.banc-modele", "version": 1, "date": "2026-11-30",
               "modele": pathlib.Path(args.modele).name, "taille_go": round(
                   pathlib.Path(args.modele).stat().st_size / 1e9, 2),
               "demarrage_s": round(attente, 1), "n_predict": args.n_predict,
               "score": ok, "total": len(invites), "taux": round(ok / len(invites), 4),
               "temps_total_s": round(total_t / 1000, 1),
               "tok_s": round(total_tok / (total_t / 1000), 1) if total_t else None,
               "jetons": total_tok, "invites": resultats}
        sortie = args.json or str(RACINE / "reports" / ("banc-modele-" + ("" if args.banc == "facile" else "dur-") +
                                                         pathlib.Path(args.modele).stem + ".json"))
        pathlib.Path(sortie).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(sortie).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"\nscore {ok}/{len(invites)} ({res['taux']:.1%}) · {res['tok_s']} tok/s · "
              f"{res['temps_total_s']} s · {sortie}")
        return 0
    finally:
        srv.stop()


if __name__ == "__main__":
    sys.exit(principal())
