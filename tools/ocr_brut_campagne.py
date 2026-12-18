#!/usr/bin/env python3
"""ocr_brut_campagne.py — orchestre la campagne des 76 contenus `fra` uniques (N6.7).

Sélection IDENTIQUE à `tools/ocr_brut.py --campagne` (importe `lire_jsonl`,
`charger_hashes`, `selectionner_campagne`) : lignes `fra`, dédupliquées par `hash` de
`ocr-index.jsonl`, représentant = plus petit `id`, tri par `id` ; vérifie 76 ids uniques.

Dispositif : 1..8 workers CPU (défaut 8), chacun avec son répertoire de travail isolé
sous `work/ocr-tmp/ocr-brut-campagne-*` et appelant en sous-processus
`python3 tools/ocr_brut.py --id <id> --sortie <worker_dir> --pages-max 40`. Chaque `.txt`
n'est copié vers `work/n6-7-ocr-brut-campagne/<id>.txt` qu'après confirmation rc=0,
ligne `OK`, sha256/octets/caractères recalculés identiques. Un refus ne crée jamais de
`.txt` final. Le manifeste agrégé est écrit incrémentalement dans
`work/n6-7-ocr-brut-campagne/manifeste.json` (id, sha256, octets, pages, durée, source,
ok/refus, worker, statistiques par worker).

N'ÉCRIT PAS dans `tools/ocr_brut.py` ni dans `work/n6-7-ocr-brut/` (échantillon intact).
Contrôle négatif intégré : id absent et PDF inexistant -> code non nul, aucun `.txt`.

USAGE.
  python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
  python3 tools/tests/test_ocr_brut_campagne.py
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import math
import os
import pathlib
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_brut as ob  # noqa: E402

OUTIL_OCR = RACINE / "tools/ocr_brut.py"
TERMES_DEFAUT = RACINE / "work/dossier-vivant/termes-ocr.jsonl"
OCR_INDEX_DEFAUT = RACINE / "work/dossier-vivant/ocr-index.jsonl"
SORTIE_DEFAUT = RACINE / "work/n6-7-ocr-brut-campagne"
TMP_ROOT_DEFAUT = RACINE / "work/ocr-tmp"
MAX_WORKERS = 8
PAGES_MAX_DEFAUT = 40
N_ATTENDU = 76
CRITERE = ("langue == 'fra', uniques par hash de ocr-index.jsonl, "
           "représentant = plus petit id, tri croissant par id")
OK_RE = re.compile(
    r"^OK (\S+) pages=(\d+) octets=(\d+) caracteres=(\d+) "
    r"duree_s=([0-9]+(?:\.[0-9]+)?) sha256=([0-9a-f]{64})$"
)
REFUS_ID_RE = re.compile(r"^REFUS (\S+) ([A-Z0-9_]+): (.*)$")
REFUS_RE = re.compile(r"^REFUS ([A-Z0-9_]+): (.*)$")


class RefusCampagne(ValueError):
    """Refus nommé de l'orchestrateur (code stable, message explicite)."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(message)


def id_valide(xid) -> bool:
    return (isinstance(xid, str) and bool(xid) and "/" not in xid
            and "\\" not in xid and xid not in (".", ".."))


def preparer_selection(entree: pathlib.Path = TERMES_DEFAUT,
                       index_ocr: pathlib.Path = OCR_INDEX_DEFAUT,
                       attendu: int = N_ATTENDU) -> tuple[list[dict], dict]:
    """Sélection campagne = même logique que ocr_brut.py, contrôlée (unicité, 76)."""
    lignes = ob.lire_jsonl(pathlib.Path(entree))
    hashes = ob.charger_hashes(pathlib.Path(index_ocr))
    docs = ob.selectionner_campagne(lignes, hashes)
    ids = [x.get("id") for x in docs]
    if not all(id_valide(x) for x in ids):
        raise RefusCampagne("SELECTION_INVALIDE", "id invalide dans la sélection")
    if len(ids) != len(set(ids)):
        raise RefusCampagne("SELECTION_INVALIDE", "ids dupliqués dans la sélection")
    if ids != sorted(ids):
        raise RefusCampagne("SELECTION_INVALIDE", "sélection non triée par id")
    if not all(x.get("langue") == "fra" for x in docs):
        raise RefusCampagne("SELECTION_INVALIDE", "document non fra dans la sélection")
    fra = [x for x in lignes if x.get("langue") == "fra" and id_valide(x.get("id"))]
    groupes: dict[str, list[str]] = {}
    for x in fra:
        h = hashes.get(x["id"]) or f"id:{x['id']}"
        groupes.setdefault(h, []).append(x["id"])
    attendus = sorted(min(v) for v in groupes.values())
    if ids != attendus:
        raise RefusCampagne("SELECTION_INCOHERENTE",
                            "la sélection ne correspond pas au plus petit id par hash")
    if attendu is not None and len(docs) != attendu:
        raise RefusCampagne("SELECTION_INATTENDUE",
                            f"{len(docs)} contenu(s) unique(s) au lieu de {attendu}")
    resume = {
        "critere": CRITERE,
        "entree": str(entree),
        "index_ocr": str(index_ocr),
        "n_documents_fra": len(fra),
        "n_hash_uniques": len(groupes),
        "n_selectionnes": len(docs),
        "n_attendu": attendu,
        "conforme_attendu": attendu is not None and len(docs) == attendu,
        "ids": ids,
        "pages_declarees_total": sum(
            x.get("pages") for x in docs if isinstance(x.get("pages"), int)
            and not isinstance(x.get("pages"), bool)),
    }
    return docs, resume


def ecrire_json(chemin: pathlib.Path, obj: dict) -> pathlib.Path:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tmp = chemin.with_name(
        f"{chemin.name}.tmp-{os.getpid()}-{threading.get_ident()}")
    tmp.write_text(
        json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8")
    os.replace(tmp, chemin)
    return chemin


def _texte(v) -> str:
    if v is None:
        return ""
    return v.decode("utf-8", "replace") if isinstance(v, bytes) else str(v)


def _executer_ocr(doc: dict, worker_dir: pathlib.Path,
                  entree: pathlib.Path, index_ocr: pathlib.Path,
                  pages_max: int, timeout_doc: float,
                  runner=None) -> dict:
    """Invoque le CLI ocr_brut.py --id dans un répertoire worker isolé."""
    xid = doc["id"]
    worker_dir = pathlib.Path(worker_dir)
    worker_dir.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(OUTIL_OCR), "--id", xid,
           "--entree", str(entree), "--index-ocr", str(index_ocr),
           "--sortie", str(worker_dir), "--pages-max", str(int(pages_max))]
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "1"
    env["OMP_THREAD_LIMIT"] = "1"
    t0 = time.perf_counter()
    try:
        if runner is None:
            cp = subprocess.run(cmd, capture_output=True, text=True,
                                timeout=timeout_doc, env=env, cwd=str(RACINE))
        else:
            cp = runner(cmd, timeout_doc, env)
        return {
            "rc": cp.returncode, "stdout": _texte(cp.stdout),
            "stderr": _texte(cp.stderr), "timeout": False,
            "exception": None, "duree_wall_s": round(time.perf_counter() - t0, 3),
        }
    except subprocess.TimeoutExpired as ex:
        return {
            "rc": None, "stdout": _texte(ex.stdout), "stderr": _texte(ex.stderr),
            "timeout": True, "exception": None,
            "duree_wall_s": round(time.perf_counter() - t0, 3),
        }
    except Exception as ex:  # erreur de lancement : refus nommé, pas de .txt
        return {
            "rc": None, "stdout": "", "stderr": f"{type(ex).__name__}: {ex}",
            "timeout": False, "exception": f"{type(ex).__name__}", 
            "duree_wall_s": round(time.perf_counter() - t0, 3),
        }


def _parser_refus(stderr: str, xid: str) -> tuple[str | None, str]:
    for brute in stderr.splitlines():
        ligne = brute.strip()
        m = REFUS_ID_RE.match(ligne)
        if m and m.group(1) == xid:
            return m.group(2), m.group(3)
        m = REFUS_RE.match(ligne)
        if m:
            return m.group(1), m.group(2)
    return None, ""


def _base_record(doc: dict, worker) -> dict:
    return {
        "id": doc.get("id"), "source": doc.get("path"),
        "relpath": doc.get("relpath"), "source_collection": doc.get("source"),
        "langue": doc.get("langue"), "pages_declarees": doc.get("pages"),
        "worker": worker,
    }


def _refus_record(doc: dict, worker, code: str, message: str, res: dict,
                  txt_fantome: bool, duree_s=None) -> dict:
    rec = _base_record(doc, worker)
    rec.update({
        "ok": False, "statut": "refus", "code": code, "message": message,
        "sha256": None, "octets": 0, "caracteres": 0, "pages": None,
        "fichier": None, "duree_s": duree_s,
        "rc": res.get("rc"), "duree_wall_s": res.get("duree_wall_s"),
        "txt_ecrit": False, "txt_fantome_worker": bool(txt_fantome),
    })
    return rec


def _analyser_resultat(doc: dict, worker_dir: pathlib.Path, res: dict,
                       worker=None) -> tuple[dict, bytes | None]:
    """Confirme un succès sur pièces (rc=0, ligne OK, .txt, sha256) sinon refus nommé."""
    xid = doc.get("id")
    txt = pathlib.Path(worker_dir) / f"{xid}.txt"
    if res.get("timeout"):
        rec = _refus_record(doc, worker, "TIMEOUT_CAMPAGNE",
                            f"délai dépassé ({res.get('duree_wall_s')} s)",
                            res, txt.exists())
        return rec, None
    if res.get("exception"):
        rec = _refus_record(doc, worker, "LANCEMENT_ERREUR",
                            res.get("stderr") or "erreur de lancement",
                            res, txt.exists())
        return rec, None
    rc = res.get("rc")
    if rc != 0:
        code, message = _parser_refus(res.get("stderr") or "", str(xid))
        if code is None:
            code = "OCR_ECHEC"
            message = (res.get("stderr") or res.get("stdout") or "").strip()[-300:]
            message = message or f"rc={rc}"
        rec = _refus_record(doc, worker, code, message, res, txt.exists())
        return rec, None
    ok_ligne = None
    for brute in (res.get("stdout") or "").splitlines():
        m = OK_RE.match(brute.strip())
        if m and m.group(1) == xid:
            ok_ligne = m
    if ok_ligne is None:
        code, message = _parser_refus(res.get("stderr") or "", str(xid))
        rec = _refus_record(doc, worker, code or "SORTIE_INCOHERENTE",
                            message or "rc=0 sans ligne OK", res, txt.exists())
        return rec, None
    if not txt.is_file():
        rec = _refus_record(doc, worker, "SORTIE_MANQUANTE",
                            f"rc=0 mais {txt.name} absent", res, False)
        return rec, None
    try:
        data = txt.read_bytes()
        texte = data.decode("utf-8")
    except (OSError, UnicodeDecodeError) as ex:
        rec = _refus_record(doc, worker, "SORTIE_INVALIDE",
                            f"{type(ex).__name__} : {ex}", res, True)
        return rec, None
    sha = hashlib.sha256(data).hexdigest()
    pages = int(ok_ligne.group(2))
    octets = int(ok_ligne.group(3))
    caracteres = int(ok_ligne.group(4))
    try:
        duree = float(ok_ligne.group(5))
    except ValueError:
        duree = float("nan")
    sha_annonce = ok_ligne.group(6)
    incoherent = (
        pages <= 0 or octets != len(data) or caracteres != len(texte)
        or sha != sha_annonce or not math.isfinite(duree) or duree < 0)
    if incoherent:
        detail = (f"pages={pages} octets={octets}/{len(data)} "
                  f"caracteres={caracteres}/{len(texte)} "
                  f"sha256={sha_annonce[:12]}/{sha[:12]} duree={duree!r}")
        rec = _refus_record(doc, worker, "INCOHERENCE_SORTIE", detail, res, True)
        return rec, None
    rec = _base_record(doc, worker)
    rec.update({
        "ok": True, "statut": "ok", "pages": pages, "octets": len(data),
        "caracteres": len(texte), "sha256": sha,
        "duree_s": round(duree, 3), "duree_wall_s": res.get("duree_wall_s"),
        "fichier": f"{xid}.txt",
    })
    return rec, data


def lancer_document(doc: dict, worker_dir: pathlib.Path, sortie: pathlib.Path,
                    entree: pathlib.Path = TERMES_DEFAUT,
                    index_ocr: pathlib.Path = OCR_INDEX_DEFAUT,
                    pages_max: int = PAGES_MAX_DEFAUT,
                    timeout_doc: float = 1200.0, runner=None,
                    worker=None) -> dict:
    """Ré-OCRise un document ; copie le .txt final UNIQUEMENT si succès confirmé."""
    sortie = pathlib.Path(sortie)
    res = _executer_ocr(doc, worker_dir, entree, index_ocr, pages_max,
                        timeout_doc, runner=runner)
    rec, data = _analyser_resultat(doc, worker_dir, res, worker)
    final = sortie / f"{doc['id']}.txt"
    if not rec["ok"]:
        rec["txt_final_preexistant"] = final.exists()
        return rec
    sortie.mkdir(parents=True, exist_ok=True)
    final.write_bytes(data)
    return rec


def controle_negatif(entree: pathlib.Path = TERMES_DEFAUT,
                     index_ocr: pathlib.Path = OCR_INDEX_DEFAUT,
                     tmp_root: pathlib.Path = TMP_ROOT_DEFAUT,
                     runner=None, timeout_doc: float = 60.0) -> dict:
    """Deux échecs attendus sans .txt fantôme : id absent, PDF inexistant."""
    tmp_root = pathlib.Path(tmp_root)
    tmp_root.mkdir(parents=True, exist_ok=True)
    td = pathlib.Path(tempfile.mkdtemp(prefix="ocr-brut-neg-", dir=str(tmp_root)))
    try:
        def _nb_txt(d: pathlib.Path) -> int:
            return len(list(d.rglob("*.txt"))) if d.exists() else 0

        id_absent = "absent-neg-0000000000"
        ids_connus = {x.get("id") for x in ob.lire_jsonl(pathlib.Path(entree))}
        while id_absent in ids_connus:
            id_absent += "x"
        w1, s1 = td / "w1", td / "s1"
        doc1 = {"id": id_absent, "langue": "fra", "pages": 1,
                "path": str(td / "inexistant.pdf"), "relpath": "inexistant.pdf",
                "source": "controle-negatif"}
        rec1 = lancer_document(doc1, w1, s1, entree=entree, index_ocr=index_ocr,
                               pages_max=1, timeout_doc=timeout_doc,
                               runner=runner, worker=0)
        n1 = _nb_txt(w1) + _nb_txt(s1)
        cas1 = {
            "id": id_absent, "code": rec1.get("code"), "rc": rec1.get("rc"),
            "ok_sortie": rec1.get("ok"), "txt_crees": n1,
            "conforme": (not rec1.get("ok") and rec1.get("code") == "DOCUMENT_INTROUVABLE"
                         and rec1.get("rc") not in (0, None) and n1 == 0),
        }
        id_pdf = "pdfabsent-neg-000000"
        entree_neg = td / "entree_neg.jsonl"
        entree_neg.write_text(json.dumps({
            "id": id_pdf, "langue": "fra", "pages": 1,
            "path": str(td / "vraiment_inexistant.pdf"),
            "relpath": "vraiment_inexistant.pdf", "source": "controle-negatif",
        }, ensure_ascii=False) + "\n", encoding="utf-8")
        w2, s2 = td / "w2", td / "s2"
        doc2 = {"id": id_pdf, "langue": "fra", "pages": 1,
                "path": str(td / "vraiment_inexistant.pdf"),
                "relpath": "vraiment_inexistant.pdf", "source": "controle-negatif"}
        rec2 = lancer_document(doc2, w2, s2, entree=entree_neg, index_ocr=index_ocr,
                               pages_max=1, timeout_doc=timeout_doc,
                               runner=runner, worker=0)
        n2 = _nb_txt(w2) + _nb_txt(s2)
        cas2 = {
            "id": id_pdf, "code": rec2.get("code"), "rc": rec2.get("rc"),
            "ok_sortie": rec2.get("ok"), "txt_crees": n2,
            "conforme": (not rec2.get("ok") and rec2.get("code") == "PDF_ABSENT"
                         and rec2.get("rc") not in (0, None) and n2 == 0),
        }
        return {
            "id_absent": cas1, "pdf_absent": cas2,
            "txt_crees_total": n1 + n2,
            "ok": bool(cas1["conforme"] and cas2["conforme"] and n1 + n2 == 0),
        }
    finally:
        shutil.rmtree(td, ignore_errors=True)


def rejouer_document(doc: dict, record_initial: dict,
                     worker_dir: pathlib.Path, entree: pathlib.Path,
                     index_ocr: pathlib.Path, pages_max: int,
                     timeout_doc: float, runner=None, worker=None) -> dict:
    """Rejoue un document dans un répertoire neuf et compare son sha256."""
    res = _executer_ocr(doc, worker_dir, entree, index_ocr, pages_max,
                        timeout_doc, runner=runner)
    rec, _data = _analyser_resultat(doc, worker_dir, res, worker)
    identique = bool(
        rec.get("ok")
        and rec.get("sha256") == record_initial.get("sha256")
        and rec.get("octets") == record_initial.get("octets")
        and rec.get("pages") == record_initial.get("pages")
        and rec.get("caracteres") == record_initial.get("caracteres"))
    return {
        "id": doc.get("id"), "code": rec.get("code") if not rec.get("ok") else None,
        "ok": bool(rec.get("ok")), "sha256_initial": record_initial.get("sha256"),
        "sha256_rejeu": rec.get("sha256"), "identique": identique,
        "pages_initial": record_initial.get("pages"),
        "pages_rejeu": rec.get("pages"), "duree_s": rec.get("duree_s"),
        "duree_wall_s": rec.get("duree_wall_s"), "worker": worker,
    }


def mesurer_rejeu(docs_par_id: dict[str, dict], records_par_id: dict[str, dict],
                  ids: list[str], tmp_root: pathlib.Path,
                  entree: pathlib.Path, index_ocr: pathlib.Path,
                  pages_max: int, timeout_doc: float, workers: int = 2,
                  runner=None) -> dict:
    """Rejoue quelques docs en parallèle (≤ workers) et compare sha256/pages/octets."""
    ids = [x for x in ids if x in docs_par_id and x in records_par_id]
    if not ids:
        return {"ids": [], "n": 0, "n_identiques": 0,
                "tous_identiques": True, "duree_totale_s": 0.0, "resultats": []}
    tmp_root = pathlib.Path(tmp_root)
    tmp_root.mkdir(parents=True, exist_ok=True)
    td = pathlib.Path(tempfile.mkdtemp(prefix="ocr-brut-rejeu-", dir=str(tmp_root)))
    t0 = time.perf_counter()
    try:
        with concurrent.futures.ThreadPoolExecutor(
                max_workers=max(1, min(workers, len(ids)))) as ex:
            futs = {}
            for i, xid in enumerate(ids):
                fut = ex.submit(
                    rejouer_document, docs_par_id[xid], records_par_id[xid],
                    td / f"w{i:02d}", entree, index_ocr, pages_max,
                    timeout_doc, runner, i)
                futs[fut] = xid
            par_id = {}
            for fut in concurrent.futures.as_completed(futs):
                r = fut.result()
                par_id[r["id"]] = r
        duree = round(max(0.0, time.perf_counter() - t0), 3)
    finally:
        shutil.rmtree(td, ignore_errors=True)
    resultats = [par_id[x] for x in ids]
    n_identiques = sum(1 for r in resultats if r["identique"])
    return {
        "ids": ids, "n": len(resultats), "n_identiques": n_identiques,
        "tous_identiques": n_identiques == len(resultats),
        "duree_totale_s": duree, "resultats": resultats,
    }


def executer_campagne(docs: list[dict], sortie: pathlib.Path = SORTIE_DEFAUT,
                      workers: int = MAX_WORKERS, pages_max: int = PAGES_MAX_DEFAUT,
                      entree: pathlib.Path = TERMES_DEFAUT,
                      index_ocr: pathlib.Path = OCR_INDEX_DEFAUT,
                      tmp_root: pathlib.Path = TMP_ROOT_DEFAUT,
                      timeout_doc: float = 1200.0, selection: dict | None = None,
                      controle: bool = True, rejeu: int = 0,
                      runner=None) -> dict:
    """Lance la campagne en parallèle (≤ 8 workers) et écrit le manifeste agrégé."""
    if (not isinstance(workers, int) or isinstance(workers, bool)
            or not (1 <= workers <= MAX_WORKERS)):
        raise RefusCampagne("WORKERS_INVALIDE",
                            f"workers doit être un entier 1..{MAX_WORKERS} (reçu {workers!r})")
    if (not isinstance(pages_max, int) or isinstance(pages_max, bool)
            or pages_max <= 0):
        raise RefusCampagne("PAGES_MAX_INVALIDE",
                            f"pages_max doit être un entier >= 1 (reçu {pages_max!r})")
    if (not isinstance(rejeu, int) or isinstance(rejeu, bool) or rejeu < 0):
        raise RefusCampagne("REJEU_INVALIDE",
                            f"rejeu doit être un entier >= 0 (reçu {rejeu!r})")
    docs = [dict(d) for d in docs]
    if not docs:
        raise RefusCampagne("SELECTION_VIDE", "aucun document à traiter")
    ids = [d.get("id") for d in docs]
    if len(ids) != len(set(ids)) or not all(id_valide(x) for x in ids):
        raise RefusCampagne("SELECTION_INVALIDE", "ids invalides ou dupliqués")
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    tmp_root = pathlib.Path(tmp_root)
    tmp_root.mkdir(parents=True, exist_ok=True)
    entree = pathlib.Path(entree)
    index_ocr = pathlib.Path(index_ocr)
    run_dir = pathlib.Path(tempfile.mkdtemp(
        prefix="ocr-brut-campagne-", dir=str(tmp_root)))
    n_workers = min(workers, len(docs))
    q: queue.Queue = queue.Queue()
    for idx, doc in enumerate(docs):
        q.put((idx, doc))
    lock = threading.Lock()
    ok_records: list[dict] = []
    refus_records: list[dict] = []
    workers_stats = [{
        "worker": i, "n_ok": 0, "n_refus": 0, "n_traites": 0,
        "somme_durees_documents_s": 0.0, "pages": 0, "octets": 0,
        "caracteres": 0, "debut": None, "fin": None, "ids": [],
    } for i in range(n_workers)]
    t0 = time.perf_counter()
    man_chemin = sortie / "manifeste.json"
    controle_res = None
    stabilite_res = None

    def _fabriquer(statut: str) -> dict:
        maintenant = time.perf_counter()
        ws = []
        for s in workers_stats:
            debut, fin = s["debut"], s["fin"]
            duree = ((fin if fin is not None else maintenant) - debut
                     if debut is not None else 0.0)
            ws.append({
                "worker": s["worker"], "n_ok": s["n_ok"], "n_refus": s["n_refus"],
                "n_traites": s["n_traites"],
                "duree_totale_s": round(max(0.0, duree), 3),
                "somme_durees_documents_s": round(
                    max(0.0, s["somme_durees_documents_s"]), 3),
                "pages": s["pages"], "octets": s["octets"],
                "caracteres": s["caracteres"], "ids": sorted(s["ids"]),
            })
        docs_tries = sorted(ok_records + refus_records,
                            key=lambda r: str(r.get("id")))
        refus_tries = sorted(refus_records, key=lambda r: str(r.get("id")))
        n_ok, n_refus = len(ok_records), len(refus_records)
        pages = sum(r.get("pages") or 0 for r in ok_records)
        octets = sum(r.get("octets") or 0 for r in ok_records)
        caracteres = sum(r.get("caracteres") or 0 for r in ok_records)
        duree_totale = round(max(0.0, maintenant - t0), 3)
        somme_wall = sum(float(r.get("duree_wall_s") or 0.0)
                         for r in ok_records + refus_records)
        durees_w = [w["duree_totale_s"] for w in ws]
        chiffre = {
            "documents_selection": len(docs),
            "documents_traites": n_ok + n_refus,
            "documents_ok": n_ok, "refus": n_refus,
            "taux_succes": round(n_ok / len(docs), 4),
            "pages": pages, "caracteres": caracteres, "octets": octets,
            "duree_totale_s": duree_totale,
            "somme_durees_documents_s": round(somme_wall, 3),
            "duree_moyenne_document_wall_s": round(
                somme_wall / max(1, n_ok + n_refus), 3),
            "duree_worker_min_s": min(durees_w) if durees_w else 0.0,
            "duree_worker_max_s": max(durees_w) if durees_w else 0.0,
            "debit_pages_par_s": (round(pages / duree_totale, 3)
                                  if duree_totale > 0 else 0.0),
        }
        return {
            "outil": "tools/ocr_brut_campagne.py", "version": 1,
            "date": datetime.datetime.now(
                datetime.timezone.utc).isoformat(timespec="seconds"),
            "statut": statut, "entree": str(entree), "index_ocr": str(index_ocr),
            "sortie": str(sortie), "pages_max": pages_max,
            "workers_demandes": workers, "workers_effectifs": n_workers,
            "selection": selection if selection is not None else {
                "n_selectionnes": len(docs), "ids": sorted(str(x) for x in ids)},
            "documents": docs_tries, "refus": refus_tries, "workers": ws,
            "chiffre": chiffre, "duree_totale_s": duree_totale,
            "controle_negatif": controle_res, "stabilite": stabilite_res,
        }

    def _publier(statut: str) -> dict:
        man = _fabriquer(statut)
        ecrire_json(man_chemin, man)
        return man

    final_statut = None
    try:
        if controle:
            controle_res = controle_negatif(
                entree, index_ocr, tmp_root, timeout_doc=min(timeout_doc, 60.0))
            if not controle_res.get("ok"):
                final_statut = "controle_negatif_echoue"
                with lock:
                    _publier(final_statut)
                raise RefusCampagne("CONTROLE_NEGATIF_ECHOUE",
                                    json.dumps(controle_res, ensure_ascii=False))
        t0 = time.perf_counter()

        def _boucle(i: int) -> None:
            stats = workers_stats[i]
            with lock:
                stats["debut"] = time.perf_counter()
            worker_dir = run_dir / f"worker-{i:02d}"
            while True:
                try:
                    _idx, doc = q.get_nowait()
                except queue.Empty:
                    break
                try:
                    rec = lancer_document(
                        doc, worker_dir, sortie, entree=entree,
                        index_ocr=index_ocr, pages_max=pages_max,
                        timeout_doc=timeout_doc, runner=runner, worker=i)
                except Exception as ex:
                    rec = _refus_record(
                        doc, i, "ORCHESTRATEUR_ERREUR",
                        f"{type(ex).__name__}: {ex}",
                        {"rc": None, "duree_wall_s": 0.0}, False)
                with lock:
                    stats["n_traites"] += 1
                    stats["ids"].append(rec["id"])
                    stats["somme_durees_documents_s"] += float(
                        rec.get("duree_wall_s") or 0.0)
                    if rec.get("ok"):
                        stats["n_ok"] += 1
                        stats["pages"] += rec.get("pages") or 0
                        stats["octets"] += rec.get("octets") or 0
                        stats["caracteres"] += rec.get("caracteres") or 0
                        ok_records.append(rec)
                    else:
                        stats["n_refus"] += 1
                        refus_records.append(rec)
                    _publier("en_cours")
            with lock:
                stats["fin"] = time.perf_counter()

        with lock:
            _publier("en_cours")
        with concurrent.futures.ThreadPoolExecutor(
                max_workers=n_workers) as ex:
            futs = [ex.submit(_boucle, i) for i in range(n_workers)]
            for fut in futs:
                fut.result()

        if rejeu > 0:
            docs_par_id = {d["id"]: d for d in docs}
            recs_ok = {r["id"]: r for r in ok_records}
            candidats = sorted(
                recs_ok,
                key=lambda xid: (recs_ok[xid].get("pages") or 10**9, xid))
            ids_rejeu = candidats[:rejeu]
            stabilite_res = mesurer_rejeu(
                docs_par_id, recs_ok, ids_rejeu, tmp_root, entree, index_ocr,
                pages_max, timeout_doc, workers=min(workers, max(1, len(ids_rejeu))),
                runner=runner)

        n_traites = len(ok_records) + len(refus_records)
        if n_traites == len(docs):
            final_statut = "termine" if not refus_records else "termine_avec_refus"
        else:
            final_statut = "incomplet"
        man = _publier(final_statut)
        return man
    finally:
        if final_statut is None:
            try:
                with lock:
                    _publier("interrompu")
            except Exception:
                pass
        shutil.rmtree(run_dir, ignore_errors=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Orchestre les 76 ré-OCRisations fra uniques (N6.7) en parallèle.")
    ap.add_argument("--sortie", type=pathlib.Path, default=SORTIE_DEFAUT)
    ap.add_argument("--workers", type=int, default=MAX_WORKERS,
                    help=f"workers CPU parallèles (1..{MAX_WORKERS}, défaut {MAX_WORKERS})")
    ap.add_argument("--pages-max", type=int, default=PAGES_MAX_DEFAUT)
    ap.add_argument("--entree", type=pathlib.Path, default=TERMES_DEFAUT)
    ap.add_argument("--index-ocr", type=pathlib.Path, default=OCR_INDEX_DEFAUT)
    ap.add_argument("--tmp-root", type=pathlib.Path, default=TMP_ROOT_DEFAUT)
    ap.add_argument("--attendu", type=int, default=N_ATTENDU,
                    help="nombre de contenus uniques attendu (76)")
    ap.add_argument("--timeout-doc", type=float, default=1200.0)
    ap.add_argument("--rejeu", type=int, default=0,
                    help="rejoue les N documents ok les plus courts et compare sha256")
    ap.add_argument("--controle-negatif-seul", action="store_true",
                    help="exécute seulement le contrôle négatif et affiche son JSON")
    args = ap.parse_args(argv)
    try:
        if args.controle_negatif_seul:
            res = controle_negatif(args.entree, args.index_ocr, args.tmp_root,
                                   timeout_doc=min(args.timeout_doc, 60.0))
            print(json.dumps(res, ensure_ascii=False, indent=2, allow_nan=False))
            return 0 if res.get("ok") else 1
        docs, selection = preparer_selection(
            args.entree, args.index_ocr, attendu=args.attendu)
        manifeste = executer_campagne(
            docs, sortie=args.sortie, workers=args.workers,
            pages_max=args.pages_max, entree=args.entree,
            index_ocr=args.index_ocr, tmp_root=args.tmp_root,
            timeout_doc=args.timeout_doc, selection=selection,
            controle=True, rejeu=args.rejeu)
    except RefusCampagne as ex:
        print(f"REFUS {ex.code}: {ex.message}", file=sys.stderr)
        return 1
    for r in manifeste["documents"]:
        if r.get("ok"):
            print(f"OK {r['id']} pages={r['pages']} octets={r['octets']} "
                  f"caracteres={r['caracteres']} duree_s={r['duree_s']} "
                  f"sha256={r['sha256']} worker={r['worker']}")
        else:
            print(f"REFUS {r['id']} {r.get('code')}: {r.get('message')} "
                  f"worker={r.get('worker')}")
    ch = manifeste["chiffre"]
    print(f"{manifeste['statut']}: {ch['documents_ok']} ok, {ch['refus']} refus "
          f"/ {ch['documents_selection']} ; pages={ch['pages']} "
          f"caracteres={ch['caracteres']} octets={ch['octets']} "
          f"duree_totale_s={ch['duree_totale_s']} ; sortie={args.sortie}")
    if manifeste.get("stabilite"):
        st = manifeste["stabilite"]
        print(f"rejeu: {st['n_identiques']}/{st['n']} identiques "
              f"duree_totale_s={st['duree_totale_s']}")
    return 0 if (ch["documents_ok"] == ch["documents_selection"]
                 and ch["refus"] == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())


