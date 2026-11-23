#!/usr/bin/env python3
"""banc.py — 5 tâches d'outils : le modèle local contre la frontière.

Ce banc ne teste pas le harnais (le prompt système complet de DSH) : il teste
la **compétence d'appel d'outils** du modèle, sur le même format OpenAI que
celui que `llama-server` expose et que DSH consomme. C'est le premier filtre :
un modèle qui ne choisit pas le bon outil ici ne pilotera pas DSH.

Usage :
  work/agent-local/banc.py                 # local seul
  work/agent-local/banc.py --api           # + les 5 mêmes prompts par l'API
  work/agent-local/banc.py --model gpt-oss-120b
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time
import unicodedata
import urllib.error
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parents[2]
SORTIE = RACINE / "work/agent-local/banc.json"

TACHES = [
    {"nom": "météo", "prompt": "Quel temps fait-il à Montréal ?",
     "outil": "get_weather", "args": {"city": "Montreal"}},
    {"nom": "lire", "prompt": "Lis le fichier README.md.",
     "outil": "read_file", "args": {"path": "README.md"}},
    {"nom": "grep", "prompt": "Cherche le mot budget dans docs/.",
     "outil": "grep_search", "args": {"pattern": "budget"}},
    {"nom": "diff", "prompt": "Montre le diff git des changements non commités.",
     "outil": "git_diff", "args": {}},
    {"nom": "calcul", "prompt": "Combien font 17 × 23 ? Réponds par le nombre.",
     "outil": None, "contenu": "391"},
]

OUTILS = [
    {"type": "function", "function": {
        "name": "get_weather", "description": "Météo d'une ville.",
        "parameters": {"type": "object", "properties": {"city": {"type": "string"}},
                       "required": ["city"]}}},
    {"type": "function", "function": {
        "name": "read_file", "description": "Lit un fichier du dépôt.",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}},
                       "required": ["path"]}}},
    {"type": "function", "function": {
        "name": "grep_search", "description": "Cherche un motif dans un dossier.",
        "parameters": {"type": "object", "properties": {
            "pattern": {"type": "string"}, "path": {"type": "string"}},
            "required": ["pattern"]}}},
    {"type": "function", "function": {
        "name": "git_diff", "description": "Diff git des changements non commités.",
        "parameters": {"type": "object", "properties": {}}}},
]
SYSTEME = ("Tu es un agent de codage. Utilise l'outil pertinent quand la demande "
           "l'exige ; sinon réponds directement, sans inventer d'appel.")


def poster(url: str, corps: dict, cle: str = "", timeout: int = 600) -> dict:
    données = json.dumps(corps, ensure_ascii=False).encode("utf-8")
    entêtes = {"Content-Type": "application/json"}
    if cle:
        entêtes["Authorization"] = f"Bearer {cle}"
    req = urllib.request.Request(url, data=données, headers=entêtes, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def modeles(url_base: str) -> list[str]:
    with urllib.request.urlopen(f"{url_base}/models", timeout=10) as r:
        d = json.loads(r.read().decode("utf-8"))
    return [m["id"] for m in d.get("data", [])]


def appels(msg: dict) -> list[tuple[str, dict]]:
    out = []
    for c in msg.get("tool_calls") or []:
        f = c.get("function", {})
        try:
            args = json.loads(f.get("arguments") or "{}")
        except json.JSONDecodeError:
            args = {}
        out.append((f.get("name", ""), args))
    return out


def _norm(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", str(s))
                   if not unicodedata.combining(c)).lower().strip().rstrip("/")


def verifier(tache: dict, msg: dict) -> tuple[bool, str]:
    appels_ = appels(msg)
    if tache["outil"]:
        for nom, args in appels_:
            if nom != tache["outil"]:
                continue
            ok = all(_norm(args.get(k, "")) == _norm(v)
                     for k, v in tache["args"].items())
            if ok:
                return True, f"{nom}({json.dumps(args, ensure_ascii=False)[:60]})"
        if appels_:
            return False, f"mauvais outil : {appels_[0][0]}({json.dumps(appels_[0][1], ensure_ascii=False)[:50]})"
        return False, (msg.get("content") or "(vide)")[:60]
    contenu = msg.get("content") or ""
    return (tache["contenu"] in contenu), contenu[:60]


def lancer(url_base: str, modele: str, cle: str, etiquette: str) -> list[dict]:
    resultats = []
    for t in TACHES:
        corps = {"model": modele, "temperature": 0, "max_tokens": 256,
                 "messages": [{"role": "system", "content": SYSTEME},
                              {"role": "user", "content": t["prompt"]}],
                 "tools": OUTILS, "tool_choice": "auto"}
        t0 = time.perf_counter()
        try:
            r = poster(f"{url_base}/chat/completions", corps, cle)
        except (urllib.error.URLError, TimeoutError) as e:
            resultats.append({"tache": t["nom"], "ok": False, "detail": f"erreur : {e}",
                              "latence_s": round(time.perf_counter() - t0, 2)})
            continue
        latence = round(time.perf_counter() - t0, 2)
        msg = r["choices"][0]["message"]
        ok, detail = verifier(t, msg)
        usage = r.get("usage") or {}
        timings = r.get("timings") or {}
        resultats.append({
            "tache": t["nom"], "ok": ok, "detail": detail, "latence_s": latence,
            "tokens_entree": usage.get("prompt_tokens"),
            "tokens_sortie": usage.get("completion_tokens"),
            "t_s": timings.get("predicted_per_second"),
        })
    print(f"\n=== {etiquette} ({modele})")
    for r in resultats:
        marque = "✅" if r["ok"] else "❌"
        print(f"  {marque} {r['tache']:7} {r['latence_s']:6.2f} s · {r['detail']}")
    n = sum(1 for r in resultats if r["ok"])
    print(f"  {n}/5")
    return resultats


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--local", default="http://127.0.0.1:8000/v1")
    ap.add_argument("--model")
    ap.add_argument("--api", action="store_true", help="compare avec deepseek-flash")
    ap.add_argument("--api-model", default="deepseek-flash")
    ap.add_argument("--cle", default="~/.config/drave/deepseek.key")
    args = ap.parse_args()

    try:
        dispo = modeles(args.local)
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"serveur local indisponible : {args.local} ({e})", file=sys.stderr)
        print("  lancer : work/agent-local/serve.sh qwen3", file=sys.stderr)
        return 2
    modele = args.model or (dispo[0] if dispo else "")
    if not modele:
        print("aucun modèle exposé par /v1/models", file=sys.stderr)
        return 2

    resultats = {"local": lancer(args.local, modele, "", "local")}
    if args.api:
        cle = ""
        p = pathlib.Path(args.cle).expanduser()
        if p.exists():
            cle = p.read_text(encoding="utf-8").splitlines()[0].strip()
        if not cle:
            print("clé API absente : --api ignoré", file=sys.stderr)
        else:
            resultats["api"] = lancer("https://api.deepseek.com", args.api_model, cle, "frontière")

    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text(json.dumps({"date": time.strftime("%Y-%m-%d %H:%M"),
                                  "modele_local": modele, "resultats": resultats},
                                 ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\n  JSON : {SORTIE.relative_to(RACINE)}")
    return 0 if all(r["ok"] for r in resultats["local"]) else 1


if __name__ == "__main__":
    sys.exit(main())
