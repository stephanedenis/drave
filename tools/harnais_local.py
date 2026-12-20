#!/usr/bin/env python3
"""harnais_local.py — harnais minimal Drave fonctionnant sans Internet.

Boucle : modèle local (llama.cpp sur 127.0.0.1, ou backend scripté pour les tests/portes) →
outil allowlisté dans une racine sandbox → observation → … → réponse finale JSON.

Aucun socket externe : le backend HTTP refuse tout hôte hors boucle locale ; le backend
scripté n'utilise pas le réseau. Les outils sont limités à la racine ; aucune commande
arbitraire (seules les commandes déclarées dans le manifeste `--commandes` peuvent tourner).
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import os
import pathlib
import re
import socket
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.parse
import urllib.request
from typing import Any

RACINE_DEPOT = pathlib.Path(__file__).resolve().parent.parent
LOOPBACK = {"127.0.0.1", "localhost", "::1"}
BINAIRE_DRVM = RACINE_DEPOT / "drave-core/target/release/drave"
MOTS_VIDES = {
    "les", "des", "une", "pour", "dans", "avec", "est", "que", "qui", "sur", "pas", "par",
    "plus", "mais", "comme", "son", "ses", "aux", "leur", "leurs", "tout", "tous", "cette",
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "not", "have",
}
SYSTEME = """Tu es un agent local Drave travaillant HORS LIGNE, dans une sandbox.
Tu dois résoudre la tâche en appelant uniquement les outils ci-dessous.
Réponds TOUJOURS par UN SEUL objet JSON valide, sans texte autour :
  {"outil": "lire", "args": {"chemin": "fichier.md"}}
ou pour terminer :
  {"final": "ta réponse finale"}
Outils disponibles :
- lire {"chemin": "..."} : lit un fichier de la sandbox.
- lister {"dossier": "."} : liste les fichiers de la sandbox.
- chercher {"motif": "...", "dossier": "."} : cherche un motif texte/regex dans la sandbox.
- ecrire {"chemin": "...", "contenu": "..."} : écrit un fichier dans la sandbox.
- remplacer {"chemin": "...", "ancien": "...", "nouveau": "...", "tous": false} : remplace un texte.
- retrouver {"requete": "...", "dossier": ".", "limite": 5} : recherche BM25 locale dans les fichiers texte.
- inspecter {"chemin": "modele.drvm"} : inspecte un DRVM local avec le binaire drave (sans réseau).
- commande {"nom": "..."} : exécute une commande autorisée du manifeste (noms listés plus bas).
- git_diff {} : affiche le diff git de la sandbox si elle est un dépôt git.
Aucun accès Internet n'est disponible ; n'essaie pas d'appeler de service externe.
N'utilise que des chemins relatifs à la sandbox. Termine par {"final": "..."} quand c'est fini.
"""


class RefusHarnais(ValueError):
    """Refus nommé du harnais."""


def _sha(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _json_strict(chemin: pathlib.Path, data: Any) -> None:
    texte = json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte + "\n", encoding="utf-8")


def extraire_jsons(texte: str) -> list[dict]:
    """Extrait tous les objets JSON d'une réponse modèle (tolère ```json … ```)."""
    t = texte.strip()
    if t.startswith("```"):
        t = re.sub(r"^```(?:json)?\s*", "", t)
        t = re.sub(r"\s*```$", "", t)
    try:
        d = json.loads(t)
        return [d] if isinstance(d, dict) else []
    except json.JSONDecodeError:
        pass
    out: list[dict] = []
    decodeur = json.JSONDecoder()
    pos = 0
    while pos < len(t):
        debut = t.find("{", pos)
        if debut < 0:
            break
        try:
            obj, fin = decodeur.raw_decode(t, debut)
        except json.JSONDecodeError:
            pos = debut + 1
            continue
        if isinstance(obj, dict):
            out.append(obj)
        pos = fin
    return out


def extraire_json(texte: str) -> dict | None:
    """Compatibilité : premier objet JSON d'une réponse modèle."""
    objs = extraire_jsons(texte)
    return objs[0] if objs else None


def verifier_loopback(url: str) -> str:
    u = urllib.parse.urlparse(url)
    if u.scheme not in ("http",):
        raise RefusHarnais(f"SCHEMA_NON_LOCAL:{u.scheme}")
    if u.hostname not in LOOPBACK:
        raise RefusHarnais(f"HOTE_NON_LOCAL:{u.hostname}")
    return url


class Backend:
    nom = "abstrait"

    def repondre(self, messages: list[dict[str, str]]) -> str:
        raise NotImplementedError


class BackendScript(Backend):
    """Backend déterministe pour tests/portes : suite de réponses JSON, sans réseau."""

    nom = "script"

    def __init__(self, reponses: list[str]) -> None:
        self.reponses = list(reponses)
        self.index = 0

    def repondre(self, messages: list[dict[str, str]]) -> str:
        if self.index >= len(self.reponses):
            raise RefusHarnais("SCRIPT_EPUISE")
        r = self.reponses[self.index]
        self.index += 1
        return r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)


class BackendLlamaLocal(Backend):
    """Backend OpenAI-compatible local, strictement sur la boucle locale (llama.cpp)."""

    nom = "llama-local"

    def __init__(self, base_url: str, modele: str = "local", timeout: int = 180,
                 max_tokens: int = 512) -> None:
        verifier_loopback(base_url)
        self.base_url = base_url.rstrip("/")
        self.modele = modele
        self.timeout = timeout
        self.max_tokens = max_tokens
        self.endpoint = (self.base_url + "/chat/completions"
                         if self.base_url.endswith("/v1")
                         else self.base_url + "/v1/chat/completions")

    def repondre(self, messages: list[dict[str, str]]) -> str:
        corps = json.dumps({
            "model": self.modele, "messages": messages, "temperature": 0,
            "max_tokens": self.max_tokens,
            "chat_template_kwargs": {"enable_thinking": False},
        }, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(self.endpoint, data=corps,
                                     headers={"Content-Type": "application/json"},
                                     method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                d = json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            raise RefusHarnais(f"BACKEND_LOCAL_ERREUR:{type(e).__name__}:{str(e)[:160]}")
        msg = d.get("choices", [{}])[0].get("message", {})
        return str(msg.get("content") or "")


class ServeurLlamaLocal:
    """Démarre llama-server sur 127.0.0.1 pour la durée d'une exécution, puis l'arrête.

    Chemin binaire fixe (build-cuda local) ; aucun hôte non loopback ; args contrôlés.
    """

    BINAIRE = RACINE_DEPOT.parent / "llama.cpp/build-cuda/bin/llama-server"

    def __init__(self, modele: str, ctx: int = 4096, ngl: int = 99,
                 args_extra: list[str] | None = None) -> None:
        self.modele = modele
        self.ctx = ctx
        self.ngl = ngl
        self.args_extra = args_extra or []
        self.proc: subprocess.Popen | None = None
        self.port = 0
        self.log = tempfile.NamedTemporaryFile(prefix="harnais-llama-", suffix=".log",
                                               delete=False)

    def __enter__(self) -> "ServeurLlamaLocal":
        if not self.BINAIRE.is_file():
            raise RefusHarnais(f"LLAMA_SERVER_ABSENT:{self.BINAIRE}")
        if not pathlib.Path(self.modele).is_file():
            raise RefusHarnais(f"MODELE_ABSENT:{self.modele}")
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        cmd = [str(self.BINAIRE), "-m", self.modele, "--host", "127.0.0.1",
               "--port", str(self.port), "-c", str(self.ctx), "-ngl", str(self.ngl),
               "--no-webui", *self.args_extra]
        self.proc = subprocess.Popen(cmd, stdout=self.log, stderr=subprocess.STDOUT)
        t0 = time.time()
        while time.time() - t0 < 180:
            if self.proc.poll() is not None:
                raise RefusHarnais(
                    f"LLAMA_MORT:{pathlib.Path(self.log.name).read_text()[-400:]}")
            try:
                with urllib.request.urlopen(
                        f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                    if r.status == 200:
                        return self
            except Exception:  # noqa: BLE001
                time.sleep(0.5)
        raise RefusHarnais("LLAMA_SANTE_TIMEOUT")

    def __exit__(self, *_exc) -> None:
        if self.proc is not None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(timeout=5)


class Outils:
    """Outils allowlistés dans une racine sandbox ; refus nommés hors racine/inconnus."""

    NOMS = ("lire", "lister", "chercher", "ecrire", "remplacer", "retrouver", "inspecter",
            "commande", "git_diff")

    def __init__(self, racine: pathlib.Path, commandes: dict[str, list[str]] | None = None,
                 max_lecture: int = 65536, max_resultats: int = 100) -> None:
        self.racine = racine.resolve()
        self.racine.mkdir(parents=True, exist_ok=True)
        self.commandes = {k: list(v) for k, v in (commandes or {}).items()}
        self.max_lecture = max_lecture
        self.max_resultats = max_resultats

    def _chemin(self, rel: str | None) -> pathlib.Path:
        if not isinstance(rel, str) or not rel or rel.startswith("/") or ".." in pathlib.Path(rel).parts:
            raise RefusHarnais(f"CHEMIN_REFUSE:{rel!r}")
        p = (self.racine / rel).resolve()
        if p != self.racine and self.racine not in p.parents:
            raise RefusHarnais(f"CHEMIN_HORS_SANDBOX:{rel}")
        return p

    def _rel(self, p: pathlib.Path) -> str:
        return str(p.relative_to(self.racine))

    def appeler(self, nom: str, args: Any) -> dict[str, Any]:
        if nom not in self.NOMS:
            raise RefusHarnais(f"OUTIL_INCONNU:{nom}")
        if not isinstance(args, dict):
            raise RefusHarnais(f"ARGS_NON_OBJET:{nom}")
        return getattr(self, f"_outil_{nom}")(args)

    def _outil_lire(self, a: dict) -> dict:
        p = self._chemin(a.get("chemin"))
        if not p.is_file():
            raise RefusHarnais(f"FICHIER_ABSENT:{a.get('chemin')}")
        data = p.read_bytes()
        tronque = len(data) > self.max_lecture
        return {"ok": True, "chemin": self._rel(p),
                "contenu": data[:self.max_lecture].decode("utf-8", errors="replace"),
                "tronque": tronque}

    def _outil_lister(self, a: dict) -> dict:
        p = self._chemin(a.get("dossier") or ".")
        if not p.is_dir():
            raise RefusHarnais(f"DOSSIER_ABSENT:{a.get('dossier')}")
        fichiers = sorted(self._rel(x) for x in p.rglob("*") if x.is_file()
                          and ".git" not in x.parts)
        return {"ok": True, "fichiers": fichiers[:self.max_resultats],
                "total": len(fichiers), "tronque": len(fichiers) > self.max_resultats}

    def _outil_chercher(self, a: dict) -> dict:
        motif = a.get("motif")
        if not isinstance(motif, str) or not motif:
            raise RefusHarnais("MOTIF_VIDE")
        try:
            rx = re.compile(motif)
        except re.error:
            rx = re.compile(re.escape(motif))
        p = self._chemin(a.get("dossier") or ".")
        if not p.exists():
            raise RefusHarnais(f"DOSSIER_ABSENT:{a.get('dossier')}")
        cibles = [p] if p.is_file() else sorted(x for x in p.rglob("*")
                                                if x.is_file() and ".git" not in x.parts)
        resultats = []
        for f in cibles:
            if f.stat().st_size > 1_000_000:
                continue
            try:
                texte = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for no, ligne in enumerate(texte.splitlines(), 1):
                if rx.search(ligne):
                    resultats.append({"chemin": self._rel(f), "ligne": no,
                                      "texte": ligne[:240]})
                    if len(resultats) >= self.max_resultats:
                        return {"ok": True, "resultats": resultats, "tronque": True}
        return {"ok": True, "resultats": resultats, "tronque": False}

    def _outil_ecrire(self, a: dict) -> dict:
        p = self._chemin(a.get("chemin"))
        contenu = a.get("contenu")
        if not isinstance(contenu, str):
            raise RefusHarnais("CONTENU_NON_TEXTE")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(contenu, encoding="utf-8")
        return {"ok": True, "chemin": self._rel(p), "octets": len(contenu.encode("utf-8"))}

    def _outil_remplacer(self, a: dict) -> dict:
        p = self._chemin(a.get("chemin"))
        if not p.is_file():
            raise RefusHarnais(f"FICHIER_ABSENT:{a.get('chemin')}")
        ancien, nouveau = a.get("ancien"), a.get("nouveau")
        if not isinstance(ancien, str) or not ancien or not isinstance(nouveau, str):
            raise RefusHarnais("REMPLACEMENT_INVALIDE")
        texte = p.read_text(encoding="utf-8")
        if ancien not in texte:
            raise RefusHarnais("ANCIEN_ABSENT")
        tous = bool(a.get("tous", False))
        sortie = texte.replace(ancien, nouveau) if tous else texte.replace(ancien, nouveau, 1)
        p.write_text(sortie, encoding="utf-8")
        return {"ok": True, "chemin": self._rel(p), "occurrences": texte.count(ancien) if tous else 1}

    def _outil_retrouver(self, a: dict) -> dict:
        requete = a.get("requete")
        if not isinstance(requete, str) or not requete.strip():
            raise RefusHarnais("REQUETE_VIDE")
        p = self._chemin(a.get("dossier") or ".")
        if not p.exists():
            raise RefusHarnais(f"DOSSIER_ABSENT:{a.get('dossier')}")
        limite = max(1, min(int(a.get("limite", 5)), 20))

        def tokens(texte: str) -> list[str]:
            t = unicodedata.normalize("NFKD", texte.lower())
            t = "".join(c for c in t if not unicodedata.combining(c))
            return [m for m in re.findall(r"[a-z0-9']+", t)
                    if len(m) >= 3 and m not in MOTS_VIDES]

        fichiers = [p] if p.is_file() else sorted(x for x in p.rglob("*")
                                                  if x.is_file() and ".git" not in x.parts)
        docs: list[tuple[pathlib.Path, str, list[str]]] = []
        for f in fichiers:
            if f.stat().st_size > 1_000_000:
                continue
            try:
                texte = f.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            docs.append((f, texte, tokens(texte)))
        if not docs:
            return {"ok": True, "resultats": [], "total_documents": 0}
        df: collections.Counter[str] = collections.Counter()
        for _, _, mots in docs:
            df.update(set(mots))
        n_docs = len(docs)
        dl = [len(mots) for _, _, mots in docs]
        avgdl = sum(dl) / max(n_docs, 1)
        q = tokens(requete)
        scores = []
        for i, (f, texte, mots) in enumerate(docs):
            tf = collections.Counter(mots)
            s = 0.0
            for mot in set(q):
                if mot not in tf:
                    continue
                idf = math.log((n_docs - df[mot] + 0.5) / (df[mot] + 0.5) + 1.0)
                s += idf * (tf[mot] * 2.5) / (tf[mot] + 1.5 * (1 - 0.75 + 0.75 * dl[i] / avgdl))
            if s > 0:
                extrait = ""
                for ligne in texte.splitlines():
                    if any(mot in tokens(ligne) for mot in q):
                        extrait = ligne[:240]
                        break
                scores.append((s, f, extrait))
        scores.sort(key=lambda x: (-x[0], self._rel(x[1])))
        return {"ok": True, "total_documents": n_docs,
                "resultats": [{"chemin": self._rel(f), "score": round(s, 4),
                               "extrait": ex} for s, f, ex in scores[:limite]]}

    def _outil_inspecter(self, a: dict) -> dict:
        p = self._chemin(a.get("chemin"))
        if not p.is_file():
            raise RefusHarnais(f"FICHIER_ABSENT:{a.get('chemin')}")
        if not BINAIRE_DRVM.is_file():
            raise RefusHarnais("BINAIRE_DRVM_ABSENT")
        env = {k: v for k, v in os.environ.items()
               if not k.startswith(("DEEPSEEK", "DSH_"))}
        r = subprocess.run([str(BINAIRE_DRVM), "--drvm-inspect", str(p)],
                           cwd=str(self.racine), capture_output=True, text=True,
                           encoding="utf-8", timeout=60, shell=False, env=env)
        return {"ok": r.returncode == 0, "code": r.returncode,
                "sortie": r.stdout[:4000], "stderr": r.stderr[-1000:]}

    def _outil_commande(self, a: dict) -> dict:
        nom = a.get("nom")
        if nom not in self.commandes:
            raise RefusHarnais(f"COMMANDE_NON_AUTORISEE:{nom}")
        cmd = self.commandes[nom]
        env = {k: v for k, v in os.environ.items()
               if not k.startswith(("DEEPSEEK", "DSH_"))}
        r = subprocess.run(cmd, cwd=str(self.racine), capture_output=True, text=True,
                           encoding="utf-8", timeout=60, shell=False, env=env)
        return {"ok": r.returncode == 0, "code": r.returncode,
                "stdout": r.stdout[-4000:], "stderr": r.stderr[-2000:]}

    def _outil_git_diff(self, a: dict) -> dict:
        if not (self.racine / ".git").exists():
            raise RefusHarnais("PAS_UN_DEPOT_GIT")
        r = subprocess.run(["git", "-C", str(self.racine), "diff", "--no-ext-diff"],
                           capture_output=True, text=True, encoding="utf-8", timeout=30,
                           shell=False)
        return {"ok": r.returncode == 0, "code": r.returncode,
                "diff": r.stdout[:20000], "stderr": r.stderr[-1000:]}


def description_outils(outils: Outils) -> str:
    noms = sorted(outils.commandes)
    extra = ("Commandes autorisées : " + ", ".join(f"`{n}`" for n in noms) + ".\n") if noms else \
        "Aucune commande externe n'est autorisée dans cette sandbox.\n"
    return SYSTEME + extra


def executer(tache: str, racine: pathlib.Path, backend: Backend,
             commandes: dict[str, list[str]] | None = None,
             max_etapes: int = 10, timeout_s: int = 300,
             max_lecture: int = 65536) -> dict:
    outils = Outils(racine, commandes, max_lecture=max_lecture)
    messages = [
        {"role": "system", "content": description_outils(outils)},
        {"role": "user", "content": tache},
    ]
    trace: list[dict] = []
    final: str | None = None
    raison = "max_etapes"
    t0 = time.time()
    for etape in range(1, max_etapes + 1):
        if time.time() - t0 > timeout_s:
            raison = "timeout"
            break
        try:
            brut = backend.repondre(messages)
        except Exception as e:  # noqa: BLE001
            trace.append({"etape": etape, "erreur_backend": f"{type(e).__name__}: {e}"})
            raison = "erreur_backend"
            break
        actions = [x for x in extraire_jsons(brut) if "outil" in x or "final" in x]
        if not actions:
            obs = {"ok": False, "erreur": "REPONSE_JSON_INVALIDE",
                   "attendu": "{\"outil\": ..., \"args\": {...}} ou {\"final\": \"...\"}"}
            trace.append({"etape": etape, "brut": brut[:2000], "observation": obs})
            messages.append({"role": "assistant", "content": brut[:2000]})
            messages.append({"role": "user", "content": "Observation: " + json.dumps(obs, ensure_ascii=False)})
            continue
        observations: list[dict] = []
        messages.append({"role": "assistant", "content": brut[:2000]})
        for action in actions:
            if "final" in action:
                final = str(action.get("final"))
                trace.append({"etape": etape, "brut": brut[:2000], "final": final})
                raison = "final"
                break
            nom = str(action.get("outil", "")).strip()
            args = action.get("args", {})
            try:
                obs = outils.appeler(nom, args)
            except RefusHarnais as e:
                obs = {"ok": False, "erreur": str(e)}
            except Exception as e:  # noqa: BLE001
                obs = {"ok": False, "erreur": f"ERREUR_OUTIL:{type(e).__name__}:{str(e)[:200]}"}
            trace.append({"etape": etape, "brut": brut[:2000], "outil": nom, "args": args,
                          "observation": obs})
            observations.append(obs)
        if final is not None:
            break
        messages.append({"role": "user", "content": "Observation: " +
                         json.dumps(observations if len(observations) != 1 else observations[0],
                                    ensure_ascii=False)[:8000]})
    resultat = {
        "schema": "drave.harnais-local", "version": 1, "ok": final is not None,
        "backend": backend.nom, "tache": tache, "racine": str(racine),
        "final": final, "raison": raison, "etapes": len(trace), "trace": trace,
        "trace_sha256": _sha(trace), "duree_s": round(time.time() - t0, 3),
    }
    return resultat


def charger_script(chemin: pathlib.Path) -> BackendScript:
    d = json.loads(chemin.read_text(encoding="utf-8"))
    reponses = d.get("reponses", d) if isinstance(d, dict) else d
    if not isinstance(reponses, list):
        raise RefusHarnais("SCRIPT_INVALIDE")
    return BackendScript(reponses)


def charger_commandes(chemin: pathlib.Path | None) -> dict[str, list[str]]:
    if chemin is None:
        return {}
    d = json.loads(chemin.read_text(encoding="utf-8"))
    if not isinstance(d, dict):
        raise RefusHarnais("COMMANDES_INVALIDE")
    out: dict[str, list[str]] = {}
    for nom, cmd in d.items():
        if not isinstance(cmd, list) or not cmd or not all(isinstance(x, str) for x in cmd):
            raise RefusHarnais(f"COMMANDE_INVALIDE:{nom}")
        out[str(nom)] = list(cmd)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="harnais local Drave hors-ligne")
    ap.add_argument("--tache", required=True)
    ap.add_argument("--racine", default=str(RACINE_DEPOT / "work/hors-ligne-8h/sandbox"))
    ap.add_argument("--backend", choices=("script", "llama"), default="script")
    ap.add_argument("--script", default=None)
    ap.add_argument("--base-url", default="http://127.0.0.1:8000")
    ap.add_argument("--modele", default="local")
    ap.add_argument("--llama-modele", default=None,
                    help="démarre llama-server local sur ce GGUF (backend llama)")
    ap.add_argument("--llama-context", type=int, default=4096)
    ap.add_argument("--llama-ngl", type=int, default=99)
    ap.add_argument("--llama-arg", action="append", default=[],
                    help="argument supplémentaire contrôlé pour llama-server")
    ap.add_argument("--commandes", default=None)
    ap.add_argument("--max-etapes", type=int, default=10)
    ap.add_argument("--timeout-s", type=int, default=300)
    ap.add_argument("--journal", default=None)
    a = ap.parse_args(argv)
    try:
        commandes = charger_commandes(pathlib.Path(a.commandes) if a.commandes else None)
        if a.backend == "script":
            if not a.script:
                raise RefusHarnais("SCRIPT_REQUIS")
            backend: Backend = charger_script(pathlib.Path(a.script))
            r = executer(a.tache, pathlib.Path(a.racine), backend, commandes,
                         a.max_etapes, a.timeout_s)
        elif a.llama_modele:
            with ServeurLlamaLocal(a.llama_modele, a.llama_context, a.llama_ngl, a.llama_arg) as srv:
                backend = BackendLlamaLocal(f"http://127.0.0.1:{srv.port}", a.modele)
                r = executer(a.tache, pathlib.Path(a.racine), backend, commandes,
                             a.max_etapes, a.timeout_s)
        else:
            backend = BackendLlamaLocal(a.base_url, a.modele)
            r = executer(a.tache, pathlib.Path(a.racine), backend, commandes,
                         a.max_etapes, a.timeout_s)
    except RefusHarnais as e:
        print(json.dumps({"ok": False, "erreur": str(e)}, ensure_ascii=False))
        return 2
    if a.journal:
        _json_strict(pathlib.Path(a.journal), r)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
