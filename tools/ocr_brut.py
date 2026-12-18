#!/usr/bin/env python3
"""ocr_brut.py — ré-OCRise les PDF de la campagne OCR N6.7 en texte brut stocké.

LIMITE N6.7 VISÉE. Le rapport N6.7 signale que « le texte brut des 186 documents OCR de la
campagne n'est pas stocké ». Cet outil ré-OCRise un PDF avec le même chemin que
`tools/ocr_scans.py` (`ocr_pdf`, tesseract 5.5.4, pdftoppm 150 dpi) et écrit le texte brut
dans `work/n6-7-ocr-brut/<id>.txt` avec un manifeste JSON (sha256, octets, pages, durée,
source). Il n'importe et ne modifie aucun autre fichier du dépôt ; le dossier temporaire de
`ocr_scans.ocr_pdf` est redirigé vers un `TemporaryDirectory` nettoyé après chaque document.

SÉLECTION DÉTERMINISTE.
  * `--echantillon N` : parmi les lignes `langue == "fra"` de `termes-ocr.jsonl` avec
    `1 <= pages <= 5`, uniques par `id`, triées par `id` croissant, on prend les N premières.
  * `--campagne` : lignes `fra` dédupliquées par le champ `hash` de
    `work/dossier-vivant/ocr-index.jsonl` (76 contenus uniques attendus sur les 186 documents),
    représentant = plus petit `id` de chaque groupe, puis tri par `id`. Prêt, NON lancé.
  * `--id ID` : traite une ligne précise (rejeu, contrôle des refus).

REFUS NOMMÉS. `PDF_ABSENT`, `LANGUE_NON_FRA`, `PAGES_ZERO`, `PDF_SANS_PAGES` (dont fichier
non-PDF), `OCR_VIDE` (< 50 caractères comme `ocr_scans.py`), `SOURCE_ABSENTE`,
`ECHANTILLON_INSUFFISANT`, `DOCUMENT_INTROUVABLE`, `OCR_ERREUR`. Aucun `.txt` n'est écrit
pour un refus ; le manifeste le consigne et le code de sortie est non nul.

USAGE.
  python3 tools/ocr_brut.py --echantillon 3
  python3 tools/ocr_brut.py --campagne
  python3 tools/ocr_brut.py --id <id> --sortie /tmp/essai
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import pathlib
import sys
import tempfile
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import ocr_scans  # noqa: E402

TERMES_DEFAUT = RACINE / "work/dossier-vivant/termes-ocr.jsonl"
OCR_INDEX_DEFAUT = RACINE / "work/dossier-vivant/ocr-index.jsonl"
SORTIE_DEFAUT = RACINE / "work/n6-7-ocr-brut"
MIN_CARACTERES = 50
PAGES_MAX_ECHANTILLON = 5


class RefusOCR(ValueError):
    """Refus nommé : le code est stable, le message explique le cas."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(message)


def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
    chemin = pathlib.Path(chemin)
    if not chemin.is_file():
        raise RefusOCR("SOURCE_ABSENTE", f"fichier introuvable : {chemin}")
    lignes: list[dict] = []
    with chemin.open(encoding="utf-8") as f:
        for i, ligne in enumerate(f, 1):
            if not ligne.strip():
                continue
            try:
                obj = json.loads(ligne)
            except json.JSONDecodeError as ex:
                raise RefusOCR("LIGNE_INVALIDE", f"{chemin}:{i} : {ex}") from ex
            if not isinstance(obj, dict):
                raise RefusOCR("LIGNE_INVALIDE", f"{chemin}:{i} : objet JSON attendu")
            lignes.append(obj)
    return lignes


def _id_valide(xid) -> bool:
    return (isinstance(xid, str) and bool(xid) and "/" not in xid
            and "\\" not in xid and xid not in (".", ".."))


def selectionner_echantillon(lignes: list[dict], n: int,
                             pages_max: int = PAGES_MAX_ECHANTILLON) -> list[dict]:
    """N documents fra uniques (par id), 1..pages_max pages, triés par id croissant."""
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise RefusOCR("ECHANTILLON_INVALIDE", f"n doit être un entier >= 1 (reçu {n!r})")
    vus: set[str] = set()
    selection: list[dict] = []
    for x in sorted(lignes, key=lambda o: str(o.get("id", ""))):
        if x.get("langue") != "fra":
            continue
        pg = x.get("pages")
        if not isinstance(pg, int) or isinstance(pg, bool) or not (1 <= pg <= pages_max):
            continue
        xid = x.get("id")
        if not _id_valide(xid) or xid in vus:
            continue
        vus.add(xid)
        selection.append(x)
        if len(selection) >= n:
            break
    if len(selection) < n:
        raise RefusOCR("ECHANTILLON_INSUFFISANT",
                       f"{len(selection)} document(s) éligible(s) pour --echantillon {n} "
                       f"(fra, 1..{pages_max} pages)")
    return selection


def charger_hashes(chemin: pathlib.Path = OCR_INDEX_DEFAUT) -> dict[str, str]:
    """Lit en flux `ocr-index.jsonl` et retourne id -> hash OCR."""
    chemin = pathlib.Path(chemin)
    if not chemin.is_file():
        raise RefusOCR("INDEX_OCR_ABSENT", f"index OCR introuvable : {chemin}")
    hashes: dict[str, str] = {}
    with chemin.open(encoding="utf-8") as f:
        for ligne in f:
            if not ligne.strip():
                continue
            try:
                x = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            if not isinstance(x, dict):
                continue
            xid, h = x.get("id"), x.get("hash")
            if _id_valide(xid) and isinstance(h, str) and h:
                hashes[xid] = h
    return hashes


def selectionner_campagne(lignes: list[dict],
                          hashes: dict[str, str] | None = None) -> list[dict]:
    """Un représentant (plus petit id) par contenu unique `hash`, lignes fra, tri par id."""
    if hashes is None:
        hashes = charger_hashes(OCR_INDEX_DEFAUT)
    groupes: dict[str, dict] = {}
    for x in lignes:
        if x.get("langue") != "fra":
            continue
        xid = x.get("id")
        if not _id_valide(xid):
            continue
        h = hashes.get(xid) or f"id:{xid}"
        repr_ = groupes.get(h)
        if repr_ is None or xid < repr_["id"]:
            groupes[h] = x
    return sorted(groupes.values(), key=lambda o: o["id"])


def ocr_defaut(pdf: pathlib.Path, max_pages: int) -> tuple[str, int]:
    """Réutilise `ocr_scans.ocr_pdf` avec un TMP privé, nettoyé après l'appel."""
    with tempfile.TemporaryDirectory(prefix="ocr-brut-") as td:
        ancien = ocr_scans.TMP
        ocr_scans.TMP = pathlib.Path(td)
        try:
            return ocr_scans.ocr_pdf(str(pdf), max_pages)
        finally:
            ocr_scans.TMP = ancien


def traiter_document(ligne: dict, sortie: pathlib.Path, max_pages: int = 40,
                     ocr_fn=None, tmp_parent=None) -> tuple[dict, str]:
    """Valide une ligne, OCRise, écrit <id>.txt et retourne (entrée manifeste, texte)."""
    xid = ligne.get("id")
    if not _id_valide(xid):
        raise RefusOCR("ID_INVALIDE", f"id invalide : {xid!r}")
    langue = ligne.get("langue")
    if langue != "fra":
        raise RefusOCR("LANGUE_NON_FRA", f"langue={langue!r} (fra attendu)")
    pg = ligne.get("pages")
    if not isinstance(pg, int) or isinstance(pg, bool) or pg <= 0:
        raise RefusOCR("PAGES_ZERO", f"pages={pg!r} (entier > 0 attendu)")
    source = ligne.get("path")
    if not isinstance(source, str) or not source:
        raise RefusOCR("PDF_ABSENT", "champ path absent ou vide")
    pdf = pathlib.Path(source)
    if not pdf.is_file():
        raise RefusOCR("PDF_ABSENT", f"PDF introuvable : {source}")

    if ocr_fn is None:
        if tmp_parent is None:
            ocr_fn = ocr_defaut
        else:
            def ocr_fn(p, mp):
                with tempfile.TemporaryDirectory(prefix="ocr-brut-", dir=str(tmp_parent)) as td:
                    ancien = ocr_scans.TMP
                    ocr_scans.TMP = pathlib.Path(td)
                    try:
                        return ocr_scans.ocr_pdf(str(p), mp)
                    finally:
                        ocr_scans.TMP = ancien

    t0 = time.perf_counter()
    try:
        texte, n = ocr_fn(pdf, max_pages)
    except RefusOCR:
        raise
    except Exception as ex:
        raise RefusOCR("OCR_ERREUR", f"{type(ex).__name__} : {ex}") from ex
    duree = time.perf_counter() - t0

    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise RefusOCR("PDF_SANS_PAGES", f"0 page lisible par pdfinfo/ocr_pdf : {source}")
    if not isinstance(texte, str) or len(texte.strip()) < MIN_CARACTERES:
        raise RefusOCR("OCR_VIDE",
                       f"{len(texte) if isinstance(texte, str) else 0} caractère(s) OCR "
                       f"(< {MIN_CARACTERES}) : {source}")

    data = texte.encode("utf-8")
    sha = hashlib.sha256(data).hexdigest()
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    txt = sortie / f"{xid}.txt"
    txt.write_bytes(data)
    entree = {
        "id": xid,
        "source": source,
        "relpath": ligne.get("relpath"),
        "source_collection": ligne.get("source"),
        "langue": langue,
        "pages": n,
        "pages_declarees": pg,
        "octets": len(data),
        "caracteres": len(texte),
        "sha256": sha,
        "duree_s": round(duree, 3),
        "fichier": txt.name,
    }
    if not math.isfinite(entree["duree_s"]) or entree["duree_s"] < 0:
        raise RefusOCR("MESURE_INVALIDE", f"durée invalide : {entree['duree_s']!r}")
    return entree, texte


def ecrire_manifeste(sortie: pathlib.Path, manifeste: dict) -> pathlib.Path:
    chemin = pathlib.Path(sortie) / "manifeste.json"
    chemin.write_text(
        json.dumps(manifeste, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return chemin


def executer(mode: str, nombre: int | None = None, entree: pathlib.Path = TERMES_DEFAUT,
             sortie: pathlib.Path = SORTIE_DEFAUT, id_cible: str | None = None,
             index_ocr: pathlib.Path = OCR_INDEX_DEFAUT, max_pages: int = 40,
             ocr_fn=None, tmp_parent=None) -> dict:
    if mode not in {"echantillon", "campagne", "id"}:
        raise RefusOCR("MODE_INVALIDE", f"mode inconnu : {mode!r}")
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    lignes = lire_jsonl(entree)

    if mode == "echantillon":
        docs = selectionner_echantillon(lignes, int(nombre), PAGES_MAX_ECHANTILLON)
        selection = {
            "critere": "langue == 'fra', 1 <= pages <= 5, uniques par id, "
                       "tri croissant par id, N premiers",
            "n_demandes": int(nombre),
            "n_selectionnes": len(docs),
            "pages_max_selection": PAGES_MAX_ECHANTILLON,
            "ids": [x["id"] for x in docs],
            "sources": [x.get("path") for x in docs],
        }
    elif mode == "campagne":
        hashes = charger_hashes(index_ocr)
        docs = selectionner_campagne(lignes, hashes)
        fra = [x for x in lignes if x.get("langue") == "fra" and _id_valide(x.get("id"))]
        selection = {
            "critere": "langue == 'fra', uniques par hash de ocr-index.jsonl, "
                       "représentant = plus petit id, tri croissant par id",
            "index_ocr": str(index_ocr),
            "n_documents_fra": len(fra),
            "n_hash_uniques": len({hashes.get(x["id"]) or f"id:{x['id']}" for x in fra}),
            "n_selectionnes": len(docs),
            "ids": [x["id"] for x in docs],
        }
    else:
        if not _id_valide(id_cible):
            raise RefusOCR("ID_INVALIDE", f"id invalide : {id_cible!r}")
        docs = [x for x in lignes if x.get("id") == id_cible]
        if not docs:
            raise RefusOCR("DOCUMENT_INTROUVABLE", f"id absent de {entree} : {id_cible}")
        docs = docs[:1]
        selection = {"critere": "id explicite", "n_selectionnes": 1, "ids": [id_cible]}

    manifeste = {
        "outil": "tools/ocr_brut.py",
        "version": 1,
        "mode": mode,
        "cree_le": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "entree": str(entree),
        "index_ocr": str(index_ocr),
        "sortie": str(sortie),
        "pages_max": max_pages,
        "min_caracteres": MIN_CARACTERES,
        "selection": selection,
        "documents": [],
        "refus": [],
        "duree_totale_s": 0.0,
        "statut": "en_cours",
    }
    ecrire_manifeste(sortie, manifeste)
    t0 = time.perf_counter()
    for ligne in docs:
        xid = ligne.get("id")
        try:
            entree_doc, _texte = traiter_document(
                ligne, sortie, max_pages=max_pages, ocr_fn=ocr_fn, tmp_parent=tmp_parent)
            manifeste["documents"].append(entree_doc)
        except RefusOCR as ex:
            manifeste["refus"].append({
                "id": xid,
                "code": ex.code,
                "message": ex.message,
                "source": ligne.get("path"),
            })
            print(f"REFUS {xid} {ex.code}: {ex.message}", file=sys.stderr)
        manifeste["duree_totale_s"] = round(time.perf_counter() - t0, 3)
        ecrire_manifeste(sortie, manifeste)
    manifeste["statut"] = "termine" if not manifeste["refus"] else "termine_avec_refus"
    ecrire_manifeste(sortie, manifeste)
    return manifeste


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Ré-OCRise les PDF OCR N6.7 en texte brut.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--echantillon", type=int, metavar="N",
                   help="N documents fra uniques <= 5 pages, triés par id")
    g.add_argument("--campagne", action="store_true",
                   help="76 contenus uniques fra (via hash ocr-index), NON lancé ici")
    g.add_argument("--id", dest="id_cible", help="traite une ligne précise (rejeu/refus)")
    ap.add_argument("--entree", type=pathlib.Path, default=TERMES_DEFAUT)
    ap.add_argument("--index-ocr", type=pathlib.Path, default=OCR_INDEX_DEFAUT)
    ap.add_argument("--sortie", type=pathlib.Path, default=SORTIE_DEFAUT)
    ap.add_argument("--pages-max", type=int, default=40)
    args = ap.parse_args(argv)

    if args.pages_max <= 0:
        print("REFUS PAGES_MAX_INVALIDE: --pages-max doit être >= 1", file=sys.stderr)
        return 2
    mode = "echantillon" if args.echantillon is not None else (
        "campagne" if args.campagne else "id")
    try:
        manifeste = executer(
            mode,
            nombre=args.echantillon,
            entree=args.entree,
            sortie=args.sortie,
            id_cible=args.id_cible,
            index_ocr=args.index_ocr,
            max_pages=args.pages_max,
        )
    except RefusOCR as ex:
        print(f"REFUS {ex.code}: {ex.message}", file=sys.stderr)
        return 1
    for doc in manifeste["documents"]:
        print(f"OK {doc['id']} pages={doc['pages']} octets={doc['octets']} "
              f"caracteres={doc['caracteres']} duree_s={doc['duree_s']} sha256={doc['sha256']}")
    print(f"{manifeste['statut']}: {len(manifeste['documents'])} ok, "
          f"{len(manifeste['refus'])} refus, duree_totale_s={manifeste['duree_totale_s']} "
          f"· sortie={args.sortie}")
    return 0 if not manifeste["refus"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
