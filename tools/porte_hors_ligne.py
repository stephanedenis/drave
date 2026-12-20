#!/usr/bin/env python3
"""porte_hors_ligne.py — preuve qu'un chemin Drave fonctionne sans Internet.

Deux contrôles complémentaires :
  1. **sockets interdites** : le CLI produit par défaut (analyse heuristique) s'exécute
     alors que toute création de socket Python lève une erreur — zéro socket, même locale ;
  2. **namespace réseau (`unshare -rn`)** : le réseau externe est injoignable, la boucle
     locale (127.0.0.1) fonctionne, le CLI produit et `drave --drvm-inspect` passent, et
     si un modèle local est fourni, `llama-server` démarre sur 127.0.0.1 et répond.

Usage :
  python3 tools/porte_hors_ligne.py --porte [--modele CHEMIN] [--sans-modele] [--json FICHIER]
  bash tools/porte-hors-ligne.sh
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent.parent
MODELES_DEFAUT = (
    "/home/stephane/FastNVMe/models/qwen3-0.6b/Qwen3-0.6B-Q8_0.gguf",
    "/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf",
)
LLAMA_SERVER = "/home/stephane/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server"


def _env_sans_cles() -> dict[str, str]:
    env = {k: v for k, v in os.environ.items()
           if k not in {"DEEPSEEK_API_KEY", "DSH_API_KEY", "DEEPSEEK_KEY_FILE",
                        "DSH_KEY_FILE"} and not k.startswith(("DEEPSEEK", "DSH_"))}
    return env


def _json_strict(chemin: pathlib.Path, data: dict) -> None:
    texte = json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(texte, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte + "\n", encoding="utf-8")


def verifier_sockets_produit() -> dict:
    """Le CLI produit par défaut ne crée aucune socket Python (ni locale ni externe)."""
    code = (
        "import contextlib, io, json, socket, sys\n"
        "class Interdit(socket.socket):\n"
        "    def __init__(self, *a, **k):\n"
        "        raise RuntimeError('socket ouverte')\n"
        "socket.socket = Interdit\n"
        "sys.path.insert(0, 'tools')\n"
        "import drave\n"
        "sortie = io.StringIO()\n"
        "with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(io.StringIO()):\n"
        "    code = drave.main(['analyser', 'Le chat dort.', '--json'])\n"
        "texte = sortie.getvalue()\n"
        "d = json.loads(texte) if texte.strip() else {}\n"
        "print(json.dumps({'code': code, 'source': d.get('source'),\n"
        "                  'deepseek': 'tools.llm.deepseek' in sys.modules,\n"
        "                  'refus': d.get('refus')}, ensure_ascii=False))\n"
    )
    r = subprocess.run([sys.executable, "-c", code], cwd=str(RACINE), capture_output=True,
                       text=True, encoding="utf-8", timeout=120, env=_env_sans_cles())
    if r.returncode != 0:
        return {"ok": False, "erreur": (r.stderr or r.stdout).strip()[-400:]}
    try:
        d = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "erreur": f"sortie illisible: {e}: {r.stdout[-300:]}"}
    ok = (d.get("code") == 0 and d.get("source") == "heuristique"
          and d.get("deepseek") is False and not d.get("refus"))
    return {"ok": ok, **d}


def _check_externe_bloque() -> tuple[bool, str]:
    try:
        s = socket.create_connection(("1.1.1.1", 80), timeout=3)
        s.close()
        return False, "connexion externe 1.1.1.1:80 a RÉUSSI dans le namespace — réseau non isolé"
    except OSError as e:
        return True, f"{type(e).__name__}: {e}"


def _check_loopback() -> tuple[bool, str]:
    try:
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.bind(("127.0.0.1", 0))
        port = srv.getsockname()[1]
        srv.listen(1)
        recu: list[bytes] = []

        def servir() -> None:
            c, _ = srv.accept()
            recu.append(c.recv(16))
            c.sendall(b"pong")
            c.close()

        th = threading.Thread(target=servir, daemon=True)
        th.start()
        c = socket.create_connection(("127.0.0.1", port), timeout=3)
        c.sendall(b"ping")
        rep = c.recv(16)
        c.close()
        th.join(timeout=3)
        srv.close()
        ok = rep == b"pong" and recu == [b"ping"]
        return ok, f"127.0.0.1:{port} {rep!r}"
    except OSError as e:
        return False, f"{type(e).__name__}: {e}"


def _check_cli_produit() -> dict:
    env = _env_sans_cles()
    r = subprocess.run([sys.executable, "tools/drave.py", "analyser", "Le chat dort.", "--json"],
                       cwd=str(RACINE), capture_output=True, text=True, encoding="utf-8",
                       timeout=120, env=env)
    if r.returncode != 0:
        return {"ok": False, "code": r.returncode, "erreur": (r.stderr or r.stdout)[-300:]}
    try:
        d = json.loads(r.stdout)
    except Exception as e:  # noqa: BLE001
        return {"ok": False, "erreur": f"JSON invalide: {e}"}
    return {"ok": d.get("source") == "heuristique" and not d.get("refus"), "source": d.get("source")}


def _check_drave_inspect() -> dict:
    binaire = RACINE / "drave-core/target/release/drave"
    modele = RACINE / "work/n2h/base-propre.drvm"
    if not binaire.exists():
        return {"ok": True, "saute": "binaire drave absent"}
    if not modele.exists():
        return {"ok": True, "saute": "modele de demonstration absent"}
    r = subprocess.run([str(binaire), "--drvm-inspect", str(modele)], cwd=str(RACINE),
                       capture_output=True, text=True, encoding="utf-8", timeout=60,
                       env=_env_sans_cles())
    ok = r.returncode == 0 and "DRVM v0" in r.stdout and "19 blocs" in r.stdout
    return {"ok": ok, "code": r.returncode, "ligne": r.stdout.splitlines()[0] if r.stdout else ""}


def _check_harnais_script() -> dict:
    """Le harnais local minimal tourne sans réseau (backend scripté, sandbox temporaire)."""
    with tempfile.TemporaryDirectory(prefix="hors-ligne-harnais-") as tmp:
        base = pathlib.Path(tmp)
        sb = base / "sandbox"
        sb.mkdir()
        (sb / "note.md").write_text("Le chat dort.\n", encoding="utf-8")
        script = base / "script.json"
        script.write_text(json.dumps({"reponses": [
            {"outil": "lire", "args": {"chemin": "note.md"}},
            {"final": "Le chat dort."},
        ]}, ensure_ascii=False), encoding="utf-8")
        journal = base / "journal.json"
        r = subprocess.run(
            [sys.executable, "tools/harnais_local.py", "--tache", "Lis note.md.",
             "--racine", str(sb), "--backend", "script", "--script", str(script),
             "--journal", str(journal)],
            cwd=str(RACINE), capture_output=True, text=True, encoding="utf-8",
            timeout=60, env=_env_sans_cles())
        if r.returncode != 0:
            return {"ok": False, "code": r.returncode, "erreur": (r.stderr or r.stdout)[-300:]}
        d = json.loads(journal.read_text(encoding="utf-8"))
        ok = (d.get("ok") is True and d.get("final") == "Le chat dort."
              and d.get("etapes") == 2 and len(d.get("trace_sha256", "")) == 64)
        return {"ok": ok, "final": d.get("final"), "etapes": d.get("etapes"),
                "trace_sha256": d.get("trace_sha256")}


def trouver_modele(demande: str | None) -> str | None:
    if demande:
        return demande if pathlib.Path(demande).is_file() else None
    for p in MODELES_DEFAUT:
        if pathlib.Path(p).is_file():
            return p
    return None


def _check_modele(modele: str) -> dict:
    if not pathlib.Path(modele).is_file():
        return {"ok": False, "erreur": f"modèle absent: {modele}"}
    if not pathlib.Path(LLAMA_SERVER).is_file():
        return {"ok": False, "erreur": f"llama-server absent: {LLAMA_SERVER}"}
    port = 0
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    log = tempfile.NamedTemporaryFile(prefix="llama-offline-", suffix=".log", delete=False)
    log.close()
    proc = subprocess.Popen(
        [LLAMA_SERVER, "-m", modele, "--host", "127.0.0.1", "--port", str(port),
         "-c", "2048", "-ngl", "0", "--no-webui"],
        stdout=open(log.name, "w"), stderr=subprocess.STDOUT, env=_env_sans_cles())
    ok = False
    detail = ""
    try:
        t0 = time.time()
        while time.time() - t0 < 60:
            if proc.poll() is not None:
                detail = "serveur arrêté prématurément"
                break
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as r:
                    if r.status == 200:
                        break
            except Exception:  # noqa: BLE001
                time.sleep(0.5)
        else:
            detail = "santé non atteinte en 60 s"
        if not detail:
            corps = json.dumps({
                "model": "local",
                "messages": [{"role": "user", "content": "Réponds exactement OK"}],
                "max_tokens": 32, "temperature": 0,
                "chat_template_kwargs": {"enable_thinking": False},
            }).encode("utf-8")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/v1/chat/completions", data=corps,
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=60) as r:
                d = json.loads(r.read().decode("utf-8"))
            contenu = d["choices"][0]["message"].get("content", "").strip()
            ok = "OK" in contenu
            detail = f"réponse={contenu[:40]!r}"
    except Exception as e:  # noqa: BLE001
        detail = f"{type(e).__name__}: {e}"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)
    return {"ok": ok, "port": port, "detail": detail, "modele": modele}


def _dans_namespace(args: argparse.Namespace) -> int:
    subprocess.run(["ip", "link", "set", "lo", "up"], capture_output=True, check=False)
    res: dict = {}
    ok_ext, detail_ext = _check_externe_bloque()
    res["externe_bloque"] = {"ok": ok_ext, "detail": detail_ext}
    ok_lo, detail_lo = _check_loopback()
    res["loopback"] = {"ok": ok_lo, "detail": detail_lo}
    if not args.sans_drave:
        res["cli_produit"] = _check_cli_produit()
        res["drave_inspect"] = _check_drave_inspect()
        res["harnais_local"] = _check_harnais_script()
    if not args.sans_modele:
        m = trouver_modele(args.modele)
        if m:
            res["modele_local"] = _check_modele(m)
        else:
            res["modele_local"] = {"ok": True, "saute": "aucun modèle local trouvé"}
    ok = all(v.get("ok") for v in res.values())
    out = {"schema": "drave.porte-hors-ligne", "version": 1, "namespace": True,
           "ok": ok, "controles": res, "date": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    print("###JSON###" + json.dumps(out, ensure_ascii=False))
    return 0 if ok else 1


def porte(modele: str | None = None, sans_modele: bool = False,
          sans_drave: bool = False) -> dict:
    res: dict = {"schema": "drave.porte-hors-ligne", "version": 1,
                 "date": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    res["sockets_produit"] = verifier_sockets_produit()
    if not shutil.which("unshare"):
        res["namespace"] = {"ok": False, "erreur": "unshare absent"}
    else:
        cmd = [sys.executable, str(pathlib.Path(__file__).resolve()),
               "--dans-namespace"]
        if sans_modele:
            cmd.append("--sans-modele")
        if sans_drave:
            cmd.append("--sans-drave")
        if modele:
            cmd += ["--modele", modele]
        r = subprocess.run(["unshare", "-rn", *cmd], cwd=str(RACINE), capture_output=True,
                           text=True, encoding="utf-8", timeout=240, env=_env_sans_cles())
        inner = None
        for ligne in r.stdout.splitlines():
            if ligne.startswith("###JSON###"):
                inner = json.loads(ligne[len("###JSON###"):])
        if inner is None:
            res["namespace"] = {"ok": False, "code": r.returncode,
                                "erreur": (r.stderr or r.stdout)[-600:]}
        else:
            res["namespace"] = inner
    controlles = [res["sockets_produit"], res["namespace"]]
    if "controles" in res["namespace"]:
        controlles += list(res["namespace"]["controles"].values())
    res["ok"] = all(c.get("ok") for c in controlles)
    return res


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="porte hors-ligne Drave")
    ap.add_argument("--porte", action="store_true", help="exécute les contrôles")
    ap.add_argument("--dans-namespace", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--modele", default=None)
    ap.add_argument("--sans-modele", action="store_true")
    ap.add_argument("--sans-drave", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args(argv)
    if a.dans_namespace:
        return _dans_namespace(a)
    if not a.porte:
        ap.print_help()
        return 5
    r = porte(a.modele, a.sans_modele, a.sans_drave)
    if a.json:
        _json_strict(pathlib.Path(a.json), r)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if r["ok"]:
        print("✅ porte hors-ligne : verte (sockets interdites, réseau externe bloqué, "
              "loopback + CLI local OK)")
        return 0
    print("❌ porte hors-ligne : ROUGE")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
