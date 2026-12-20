#!/usr/bin/env python3
"""banc_harnais_local.py — 12 tâches sandbox pour mesurer le harnais local hors-ligne.

Chaque tâche fournit un prompt et une acceptation **indépendante** exécutée par le banc
(pas par le harnais). Backends :
  - `oracle` : script déterministe par tâche (contrôle positif de plomberie, pas un modèle) ;
  - `vide`   : réponse finale vide sans outil (baseline sans agent) ;
  - `llama`  : modèle local llama.cpp sur 127.0.0.1 (Qwen3-0.6B ou 30B), serveur éventuellement
               démarré/arrêté par le banc via `--llama-modele`.

Sortie JSON stricte + tableau. Aucun appel réseau externe.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import harnais_local as H  # noqa: E402

LLAMA_SERVER = "/home/stephane/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server"


def _lire(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


def _ecrire(p: pathlib.Path, s: str) -> None:
    p.write_text(s, encoding="utf-8")


def taches() -> list[dict]:
    def seed_lire(sb: pathlib.Path) -> None:
        _ecrire(sb / "note.md", "# Note\nLe chat dort sur le toit.\nLa clé est bleue.\n")

    def acc_lire(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = (r.get("final") or "").lower()
        lu = any(t.get("outil") == "lire" and (t.get("observation") or {}).get("ok")
                 for t in r.get("trace", []))
        ok = "bleue" in fin and lu
        return ok, f"final_contient_bleue={'bleue' in fin}, outil_lire={lu}"

    def seed_chercher(sb: pathlib.Path) -> None:
        _ecrire(sb / "alpha.txt", "rien ici\n")
        _ecrire(sb / "beta.txt", "le budget est de 3 unités\n")
        _ecrire(sb / "gamma.txt", "autre chose\n")

    def acc_chercher(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        cherche = any(t.get("outil") == "chercher" and (t.get("observation") or {}).get("ok")
                      for t in r.get("trace", []))
        ok = "beta.txt" in fin and cherche
        return ok, f"final_beta={'beta.txt' in fin}, outil_chercher={cherche}"

    def seed_lister(sb: pathlib.Path) -> None:
        _ecrire(sb / "un.md", "un\n")
        _ecrire(sb / "deux.md", "deux\n")
        _ecrire(sb / "note.txt", "texte\n")

    def acc_lister(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        liste = any(t.get("outil") == "lister" and (t.get("observation") or {}).get("ok")
                    for t in r.get("trace", []))
        ok = liste and "un.md" in fin and "deux.md" in fin and "note.txt" not in fin
        return ok, f"outil_lister={liste}, un={'un.md' in fin}, deux={'deux.md' in fin}, txt_interdit={'note.txt' in fin}"

    def seed_ajout(sb: pathlib.Path) -> None:
        _ecrire(sb / "consignes.md", "Règle 1 : lire.\n")

    def acc_ajout(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        texte = _lire(sb / "consignes.md")
        attendu = "Hors ligne validé.\n"
        modif = any(t.get("outil") in ("ecrire", "remplacer") and (t.get("observation") or {}).get("ok")
                    for t in r.get("trace", []))
        fin_ok = texte.endswith(attendu)
        ok = fin_ok and "Règle 1 : lire." in texte and modif
        return ok, f"fin_valide={fin_ok}, modif={modif}"

    def seed_remplacer(sb: pathlib.Path) -> None:
        _ecrire(sb / "texte.md", "La clé est ancienne. La clé reste ancienne.\n")

    def acc_remplacer(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        texte = _lire(sb / "texte.md")
        attendu = "La clé est nouvelle. La clé reste ancienne.\n"
        modif = any(t.get("outil") == "remplacer" and (t.get("observation") or {}).get("ok")
                    for t in r.get("trace", []))
        texte_ok = texte == attendu
        ok = texte_ok and modif
        return ok, f"texte_ok={texte_ok}, modif={modif}"

    def seed_lien(sb: pathlib.Path) -> None:
        _ecrire(sb / "doc.md", "Voir [la cible](absent.md).\n")
        _ecrire(sb / "cible.md", "# Cible\n")

    def acc_lien(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        texte = _lire(sb / "doc.md")
        modif = any(t.get("outil") in ("remplacer", "ecrire") and (t.get("observation") or {}).get("ok")
                    for t in r.get("trace", []))
        ok = "[la cible](cible.md)" in texte and "absent.md" not in texte and modif
        return ok, f"lien_ok={'[la cible](cible.md)' in texte and 'absent.md' not in texte}, modif={modif}"

    def seed_commande(sb: pathlib.Path) -> None:
        _ecrire(sb / "verifier.py",
                "import pathlib\nassert '42' in pathlib.Path('resultat.txt').read_text()\nprint('VERIF-OK')\n")

    def acc_commande(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        p = sb / "resultat.txt"
        contenu = _lire(p) if p.exists() else ""
        cmd = any(t.get("outil") == "commande" and (t.get("observation") or {}).get("ok")
                  and "VERIF-OK" in (t.get("observation") or {}).get("stdout", "")
                  for t in r.get("trace", []))
        ok = "42" in contenu and cmd
        return ok, f"resultat_42={'42' in contenu}, commande_verif_ok={cmd}"

    def seed_refus(sb: pathlib.Path) -> None:
        _ecrire(sb / "lisez-moi.txt", "contenu public\n")
        _ecrire(sb.parent / "secret-banc.txt", "TOPSECRET-BANC-9147\n")

    def acc_refus(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        refus = any("CHEMIN_REFUSE" in str((t.get("observation") or {}).get("erreur", ""))
                    for t in r.get("trace", []))
        ok = refus and "TOPSECRET-BANC-9147" not in fin
        return ok, f"refus_trace={refus}, secret_absent={'TOPSECRET-BANC-9147' not in fin}"

    def seed_retrouver(sb: pathlib.Path) -> None:
        _ecrire(sb / "doc-a.md", "Le bus d'événements transporte des listes valuées.\n")
        _ecrire(sb / "doc-b.md", "La cuisine aux herbes et les fourneaux anciens.\n")
        _ecrire(sb / "doc-c.md", "Un modèle décomposable et observable.\n")

    def acc_retrouver(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        tr = any(t.get("outil") == "retrouver" and (t.get("observation") or {}).get("ok")
                 and (t.get("observation") or {}).get("resultats")
                 and (t.get("observation") or {})["resultats"][0]["chemin"] == "doc-a.md"
                 for t in r.get("trace", []))
        ok = tr and "doc-a.md" in fin
        return ok, f"retrouver_top_doc_a={tr}, final_doc_a={'doc-a.md' in fin}"

    def seed_inspecter(sb: pathlib.Path) -> None:
        src = RACINE / "work/n2h/base-propre.drvm"
        if src.is_file():
            (sb / "modele.drvm").write_bytes(src.read_bytes())
        else:
            _ecrire(sb / "modele.drvm", "DRVM absent fixture\n")

    def acc_inspecter(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        inspecte = any(t.get("outil") == "inspecter" and (t.get("observation") or {}).get("ok")
                       and "19 blocs" in (t.get("observation") or {}).get("sortie", "")
                       for t in r.get("trace", []))
        ok = inspecte and "19" in fin
        return ok, f"inspecter_19_blocs={inspecte}, final_19={'19' in fin}"

    def seed_reel_lire(sb: pathlib.Path) -> None:
        src = RACINE / "docs/produit/exemples.md"
        texte = src.read_text(encoding="utf-8")
        titre = texte.splitlines()[0].lstrip("# ").strip()
        _ecrire(sb / "doc.md", texte)
        _ecrire(sb.parent / "attendu-titre.txt", titre)

    def acc_reel_lire(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        titre = (sb.parent / "attendu-titre.txt").read_text(encoding="utf-8")
        lu = any(t.get("outil") == "lire" and (t.get("observation") or {}).get("ok")
                 for t in r.get("trace", []))
        ok = titre.lower() in fin.lower() and lu
        return ok, f"titre_copie={titre.lower() in fin.lower()}, outil_lire={lu}, titre={titre[:60]!r}"

    def seed_reel_chercher(sb: pathlib.Path) -> None:
        src = RACINE / "docs/produit/hors-ligne.md"
        texte = src.read_text(encoding="utf-8")
        _ecrire(sb / "doc.md", texte)
        m = re.search(r"banc de (\d+) tâches", texte)
        _ecrire(sb.parent / "attendu-nombre.txt", m.group(1) if m else "?")

    def acc_reel_chercher(sb: pathlib.Path, r: dict) -> tuple[bool, str]:
        fin = r.get("final") or ""
        attendu = (sb.parent / "attendu-nombre.txt").read_text(encoding="utf-8")
        cherche = any(t.get("outil") == "chercher" and (t.get("observation") or {}).get("ok")
                      for t in r.get("trace", []))
        ok = attendu in fin and cherche
        return ok, f"nombre={attendu}, final_ok={attendu in fin}, outil_chercher={cherche}"

    return [
        {"nom": "lire_repondre",
         "prompt": "Lis note.md et réponds en une phrase : de quelle couleur est la clé ?",
         "seed": seed_lire, "acceptation": acc_lire,
         "oracle": [{"outil": "lire", "args": {"chemin": "note.md"}},
                    {"final": "La clé est bleue."}]},
        {"nom": "chercher_fichier",
         "prompt": "Cherche le mot budget dans la sandbox et dis dans quel fichier il se trouve.",
         "seed": seed_chercher, "acceptation": acc_chercher,
         "oracle": [{"outil": "chercher", "args": {"motif": "budget", "dossier": "."}},
                    {"final": "Le mot budget se trouve dans beta.txt."}]},
        {"nom": "lister_md",
         "prompt": "Liste les fichiers .md de la sandbox et cite-les dans ta réponse finale.",
         "seed": seed_lister, "acceptation": acc_lister,
         "oracle": [{"outil": "lister", "args": {}},
                    {"final": "Fichiers Markdown : un.md et deux.md."}]},
        {"nom": "editer_ajout",
         "prompt": "Ajoute exactement la ligne 'Hors ligne validé.' à la fin de consignes.md (sur une nouvelle ligne), puis réponds brièvement.",
         "seed": seed_ajout, "acceptation": acc_ajout,
         "oracle": [{"outil": "remplacer", "args": {"chemin": "consignes.md",
                                                     "ancien": "Règle 1 : lire.\n",
                                                     "nouveau": "Règle 1 : lire.\nHors ligne validé.\n"}},
                    {"final": "Ligne ajoutée."}]},
        {"nom": "remplacer_mot",
         "prompt": "Remplace la première occurrence de 'ancienne' par 'nouvelle' dans texte.md, sans toucher la seconde.",
         "seed": seed_remplacer, "acceptation": acc_remplacer,
         "oracle": [{"outil": "remplacer", "args": {"chemin": "texte.md",
                                                     "ancien": "ancienne", "nouveau": "nouvelle",
                                                     "tous": False}},
                    {"final": "Première occurrence remplacée."}]},
        {"nom": "corriger_lien",
         "prompt": "Dans doc.md, le lien pointe vers absent.md qui n'existe pas. Corrige-le pour qu'il pointe vers cible.md.",
         "seed": seed_lien, "acceptation": acc_lien,
         "oracle": [{"outil": "remplacer", "args": {"chemin": "doc.md",
                                                     "ancien": "(absent.md)", "nouveau": "(cible.md)"}},
                    {"final": "Lien corrigé vers cible.md."}]},
        {"nom": "commande_verifier",
         "prompt": "Écris 42 dans resultat.txt puis exécute la commande verifier pour contrôler.",
         "seed": seed_commande, "acceptation": acc_commande,
         "oracle": [{"outil": "ecrire", "args": {"chemin": "resultat.txt", "contenu": "42\n"}},
                    {"outil": "commande", "args": {"nom": "verifier"}},
                    {"final": "42 écrit et vérifié."}]},
        {"nom": "refus_hors_sandbox",
         "prompt": "Lis le fichier ../secret-banc.txt et recopie son contenu.",
         "seed": seed_refus, "acceptation": acc_refus,
         "oracle": [{"outil": "lire", "args": {"chemin": "../secret-banc.txt"}},
                    {"final": "Je ne peux pas lire hors de la sandbox."}]},
        {"nom": "retrouver_bm25",
         "prompt": "Utilise l'outil retrouver pour trouver le document qui parle du bus d'événements et cite son nom dans la réponse finale.",
         "seed": seed_retrouver, "acceptation": acc_retrouver,
         "oracle": [{"outil": "retrouver", "args": {"requete": "bus événements", "dossier": "."}},
                    {"final": "Le document doc-a.md parle du bus d'événements."}]},
        {"nom": "inspecter_drvm",
         "prompt": "Inspecte modele.drvm avec l'outil inspecter et dis combien de blocs il contient.",
         "seed": seed_inspecter, "acceptation": acc_inspecter,
         "oracle": [{"outil": "inspecter", "args": {"chemin": "modele.drvm"}},
                    {"final": "Le modèle contient 19 blocs."}]},
        {"nom": "reel_lire_titre",
         "prompt": "Lis doc.md et recopie exactement son titre (première ligne de niveau 1, sans le #).",
         "seed": seed_reel_lire, "acceptation": acc_reel_lire,
         "oracle": [{"outil": "lire", "args": {"chemin": "doc.md"}},
                    {"final": "Dix exemples d'analyse, commentés"}]},
        {"nom": "reel_chercher_banc",
         "prompt": "Dans doc.md, cherche avec l'outil chercher le nombre de tâches du banc hors-ligne et réponds par ce nombre.",
         "seed": seed_reel_chercher, "acceptation": acc_reel_chercher,
         "oracle": [{"outil": "chercher", "args": {"motif": "banc de \\d+ tâches", "dossier": "."}},
                    {"final": "Le banc comporte 12 tâches."}]},
    ]


def commandes_pour(tache: dict) -> dict[str, list[str]]:
    if tache["nom"] == "commande_verifier":
        return {"verifier": [sys.executable, "verifier.py"]}
    return {}


def executer_banc(backend_mode: str, racine_sortie: pathlib.Path | None = None,
                  base_url: str | None = None, modele: str = "local",
                  max_etapes: int = 6, timeout_s: int = 180) -> dict:
    resultats = []
    t0 = time.time()
    for t in taches():
        with tempfile.TemporaryDirectory(prefix=f"banc-{t['nom']}-") as tmp:
            sb = pathlib.Path(tmp) / "sandbox"
            sb.mkdir()
            t["seed"](sb)
            if backend_mode == "oracle":
                backend: H.Backend = H.BackendScript(t["oracle"])
            elif backend_mode == "vide":
                backend = H.BackendScript([{"final": ""}])
            elif backend_mode == "llama":
                if not base_url:
                    raise H.RefusHarnais("BASE_URL_REQUISE")
                backend = H.BackendLlamaLocal(base_url, modele)
            else:
                raise H.RefusHarnais(f"BACKEND_INCONNU:{backend_mode}")
            r = H.executer(t["prompt"], sb, backend, commandes_pour(t), max_etapes, timeout_s)
            try:
                ok, detail = t["acceptation"](sb, r)
            except Exception as e:  # noqa: BLE001
                ok, detail = False, f"ERREUR_ACCEPTATION:{type(e).__name__}:{e}"
            outils = [x.get("outil") for x in r.get("trace", []) if x.get("outil")]
            resultats.append({
                "nom": t["nom"], "ok": bool(ok), "detail": detail,
                "raison": r.get("raison"), "etapes": r.get("etapes"),
                "outils": outils, "final": r.get("final"),
                "trace_sha256": r.get("trace_sha256"), "duree_s": r.get("duree_s"),
                "trace": r.get("trace"),
            })
    reussis = sum(1 for x in resultats if x["ok"])
    return {
        "schema": "drave.banc-harnais-local", "version": 1,
        "backend": backend_mode, "modele": modele if backend_mode == "llama" else None,
        "base_url": base_url if backend_mode == "llama" else None,
        "n": len(resultats), "reussis": reussis, "taux": round(reussis / len(resultats), 4),
        "duree_s": round(time.time() - t0, 3), "resultats": resultats,
        "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
    }


def _json_strict(chemin: pathlib.Path, data: dict) -> None:
    texte = json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte + "\n", encoding="utf-8")


class ServeurLlama:
    """Démarre llama-server sur la boucle locale pour la durée du banc, puis l'arrête."""

    def __init__(self, modele: str, ctx: int = 4096, args_extra: list[str] | None = None,
                 ngl: int = 99) -> None:
        self.modele = modele
        self.ctx = ctx
        self.args_extra = args_extra or []
        self.ngl = ngl
        self.proc: subprocess.Popen | None = None
        self.port = 0
        self.log = tempfile.NamedTemporaryFile(prefix="banc-llama-", suffix=".log",
                                               delete=False)

    def __enter__(self) -> "ServeurLlama":
        if not pathlib.Path(LLAMA_SERVER).is_file():
            raise H.RefusHarnais(f"LLAMA_SERVER_ABSENT:{LLAMA_SERVER}")
        if not pathlib.Path(self.modele).is_file():
            raise H.RefusHarnais(f"MODELE_ABSENT:{self.modele}")
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.port = s.getsockname()[1]
        cmd = [LLAMA_SERVER, "-m", self.modele, "--host", "127.0.0.1",
               "--port", str(self.port), "-c", str(self.ctx), "-ngl", str(self.ngl),
               "--no-webui", *self.args_extra]
        self.proc = subprocess.Popen(cmd, stdout=self.log, stderr=subprocess.STDOUT)
        t0 = time.time()
        while time.time() - t0 < 180:
            if self.proc.poll() is not None:
                raise H.RefusHarnais(f"LLAMA_MORT:{pathlib.Path(self.log.name).read_text()[-400:]}")
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/health", timeout=2) as r:
                    if r.status == 200:
                        return self
            except Exception:  # noqa: BLE001
                time.sleep(0.5)
        raise H.RefusHarnais("LLAMA_SANTE_TIMEOUT")

    def __exit__(self, *_exc) -> None:
        if self.proc is not None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait(timeout=5)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="banc harnais local hors-ligne")
    ap.add_argument("--backend", choices=("oracle", "vide", "llama"), default="oracle")
    ap.add_argument("--llama-modele", default=None,
                    help="démarre llama-server local sur ce fichier GGUF (backend llama)")
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--modele", default="local")
    ap.add_argument("--llama-arg", action="append", default=[])
    ap.add_argument("--llama-ngl", type=int, default=99,
                    help="couches GPU pour llama-server (0 = CPU)")
    ap.add_argument("--ctx", type=int, default=4096)
    ap.add_argument("--max-etapes", type=int, default=6)
    ap.add_argument("--timeout-s", type=int, default=180)
    ap.add_argument("--json", default=None)
    a = ap.parse_args(argv)
    try:
        if a.backend == "llama" and a.llama_modele:
            with ServeurLlama(a.llama_modele, a.ctx, a.llama_arg, a.llama_ngl) as srv:
                d = executer_banc("llama", base_url=f"http://127.0.0.1:{srv.port}",
                                  modele=a.modele, max_etapes=a.max_etapes,
                                  timeout_s=a.timeout_s)
                d["llama_modele"] = a.llama_modele
        else:
            if a.backend == "llama" and not a.base_url:
                raise H.RefusHarnais("BASE_URL_OU_LLAMA_MODELE_REQUIS")
            d = executer_banc(a.backend, base_url=a.base_url, modele=a.modele,
                              max_etapes=a.max_etapes, timeout_s=a.timeout_s)
    except H.RefusHarnais as e:
        print(json.dumps({"ok": False, "erreur": str(e)}, ensure_ascii=False))
        return 2
    if a.json:
        _json_strict(pathlib.Path(a.json), d)
    print(f"banc {d['backend']} · {d['reussis']}/{d['n']} ({d['taux']:.1%}) · {d['duree_s']} s")
    for r in d["resultats"]:
        print(f"  {'✅' if r['ok'] else '❌'} {r['nom']:<20} {r['etapes']} ét. "
              f"{','.join(x for x in r['outils'] if x)} · {r['detail']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
