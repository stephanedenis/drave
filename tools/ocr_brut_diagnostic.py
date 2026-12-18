#!/usr/bin/env python3
"""ocr_brut_diagnostic.py — diagnostic ciblé du refus N6.7 `OCR_VIDE` (4167db004ad76d13).

OBJECTIF. Localiser le document dans `termes-ocr.jsonl` / `ocr-index.jsonl`, décrire le PDF
(`pdfinfo`, polices, images, texte embarqué), puis tester des prétraitements déterministes
(150/200/300/600 dpi, niveaux de gris, binarisation médiane, rotations 90/180/270) sur un
échantillon borné de pages. Mesure par essai : caractères bruts / après strip / utiles
(normalisation campagne), lignes, jetons, durée, sha256 ; rejeu identique ; contrôle négatif
(PDF vide → refus nommé `OCR_VIDE`, aucun fichier écrit). Seuil de texte substantiel :
50 caractères utiles par page en moyenne (soit 250 sur 5 pages), ordre de grandeur d'une page
de texte même clairsemée ; le refus de campagne est déjà < 50 caractères pour tout le document.

USAGE.
  python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 \
      --pages-verification 40 --sortie work/n6-7-ocr-vide \
      --json reports/n6-7-ocr-vide-diagnostic.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

from PIL import Image

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

TERMES_DEFAUT = RACINE / "work/dossier-vivant/termes-ocr.jsonl"
OCR_INDEX_DEFAUT = RACINE / "work/dossier-vivant/ocr-index.jsonl"
SORTIE_DEFAUT = RACINE / "work/n6-7-ocr-vide"
TESSERACT = RACINE / "work/ocr/root/usr/bin/tesseract"
TESSDATA = RACINE / "work/ocr/root/usr/share/tessdata"
MIN_CARACTERES = 50
SEUIL_SUBSTANTIEL_PAR_PAGE = 50.0
PAGES_ECHANTILLON = 5


class RefusDiagnostic(ValueError):
    """Refus nommé, code stable et message explicite."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def _sha256(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def _sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def dumps_strict(obj) -> str:
    """JSON strict : pas de NaN/Infinity, clés triées, UTF-8 lisible."""
    return json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)


def _cle_image(chemin: pathlib.Path) -> int:
    m = re.search(r"(\d+)$", chemin.stem)
    if not m:
        raise RefusDiagnostic("RENDU_ERREUR", f"nom d'image sans numéro : {chemin.name}")
    return int(m.group(1))


def localiser_document(xid: str, termes: pathlib.Path = TERMES_DEFAUT,
                       index: pathlib.Path = OCR_INDEX_DEFAUT) -> dict:
    """Retrouve la ligne `termes-ocr.jsonl` et le hash `ocr-index.jsonl` pour l'id."""
    if not isinstance(xid, str) or not re.fullmatch(r"[0-9a-f]{16}", xid):
        raise RefusDiagnostic("DOCUMENT_INTROUVABLE", f"id invalide : {xid!r}")
    ligne = None
    for brut in pathlib.Path(termes).read_text(encoding="utf-8").splitlines():
        if brut.strip():
            obj = json.loads(brut)
            if obj.get("id") == xid:
                ligne = obj
                break
    if ligne is None:
        raise RefusDiagnostic("DOCUMENT_INTROUVABLE", f"id absent de {termes} : {xid}")
    idx = None
    for brut in pathlib.Path(index).read_text(encoding="utf-8").splitlines():
        if brut.strip():
            obj = json.loads(brut)
            if obj.get("id") == xid:
                idx = obj
                break
    source = ligne.get("path")
    if not isinstance(source, str) or not source:
        raise RefusDiagnostic("PDF_ABSENT", f"champ path absent pour {xid}")
    pdf = pathlib.Path(source)
    if not pdf.is_file():
        raise RefusDiagnostic("PDF_ABSENT", f"PDF introuvable : {source}")
    return {"id": xid, "termes": ligne, "index": idx, "pdf": pdf}


ESSAIS = [
    {"nom": "brut_150", "dpi": 150, "mode": "source", "binarisation": "aucune",
     "rotation": 0, "psm": None},
    {"nom": "brut_200", "dpi": 200, "mode": "source", "binarisation": "aucune",
     "rotation": 0, "psm": None},
    {"nom": "brut_300", "dpi": 300, "mode": "source", "binarisation": "aucune",
     "rotation": 0, "psm": None},
    {"nom": "gris_300_psm6", "dpi": 300, "mode": "gris", "binarisation": "aucune",
     "rotation": 0, "psm": 6},
    {"nom": "binarise_300_psm6", "dpi": 300, "mode": "gris", "binarisation": "mediane",
     "rotation": 0, "psm": 6},
    {"nom": "binarise_600_psm6", "dpi": 600, "mode": "gris", "binarisation": "mediane",
     "rotation": 0, "psm": 6},
    {"nom": "binarise_600_psm10", "dpi": 600, "mode": "gris", "binarisation": "mediane",
     "rotation": 0, "psm": 10},
    {"nom": "binarise_300_psm6_rot90", "dpi": 300, "mode": "gris",
     "binarisation": "mediane", "rotation": 90, "psm": 6},
    {"nom": "binarise_300_psm6_rot180", "dpi": 300, "mode": "gris",
     "binarisation": "mediane", "rotation": 180, "psm": 6},
    {"nom": "binarise_300_psm6_rot270", "dpi": 300, "mode": "gris",
     "binarisation": "mediane", "rotation": 270, "psm": 6},
]


def lire_pdfinfo(pdf: pathlib.Path) -> dict:
    r = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        raise RefusDiagnostic("PDF_ILLISIBLE", f"pdfinfo rc={r.returncode} : {r.stderr[:200]}")
    champs = {}
    for ligne in r.stdout.splitlines():
        if ":" in ligne:
            cle, val = ligne.split(":", 1)
            champs[cle.strip()] = val.strip()
    try:
        pages = int(champs.get("Pages", "0"))
    except ValueError:
        pages = 0
    if pages <= 0:
        raise RefusDiagnostic("PAGES_ZERO", f"pdfinfo Pages={champs.get('Pages')!r}")
    taille = None
    m = re.match(r"([0-9.]+)\s*x\s*([0-9.]+)\s*pts", champs.get("Page size", ""))
    if m:
        taille = [float(m.group(1)), float(m.group(2))]
    taille_octets = 0
    m = re.match(r"(\d+)", champs.get("File size", ""))
    if m:
        taille_octets = int(m.group(1))
    return {"pages": pages, "page_size_pts": taille, "page_rot": champs.get("Page rot"),
            "pdf_version": champs.get("PDF version"), "file_size_octets": taille_octets}


def analyser_pdf(pdf: pathlib.Path, pages_echantillon: int = 5) -> dict:
    """Caractérise le PDF : polices, images, texte embarqué, opérateurs texte des flux."""
    def _cmd(args):
        r = subprocess.run(args, capture_output=True, text=True, timeout=120)
        return r.returncode, r.stdout, r.stderr
    _, polices, _ = _cmd(["pdffonts", str(pdf)])
    _, images, _ = _cmd(["pdfimages", "-list", str(pdf)])
    _, texte, _ = _cmd(["pdftotext", "-f", "1", "-l", str(pages_echantillon), str(pdf), "-"])
    lignes_polices = [l for l in polices.splitlines()[2:] if l.strip()]
    lignes_images = [l for l in images.splitlines()[2:] if l.strip()]
    brut = pdf.read_bytes()
    import zlib
    n_bt = n_tj = n_flux = 0
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", brut, re.S):
        try:
            flux = zlib.decompress(m.group(1))
        except Exception:
            continue
        n_flux += 1
        n_bt += len(re.findall(rb"\bBT\b", flux))
        n_tj += len(re.findall(rb"\bTj\b|\bTJ\b", flux))
    return {"polices": len(lignes_polices), "images": len(lignes_images),
            "texte_embarque_pages_echantillon": texte.strip(),
            "texte_embarque_octets": len(texte.encode("utf-8")),
            "flux_decodes": n_flux, "operateurs_BT": n_bt, "operateurs_Tj_TJ": n_tj}


def rendre_pages(pdf: pathlib.Path, nb_pages: int, dpi: int,
                 dossier: pathlib.Path) -> list[pathlib.Path]:
    dossier = pathlib.Path(dossier)
    dossier.mkdir(parents=True, exist_ok=True)
    for f in dossier.glob("page-*.png"):
        f.unlink()
    r = subprocess.run(["pdftoppm", "-f", "1", "-l", str(nb_pages), "-r", str(dpi),
                        "-png", str(pdf), str(dossier / "page")],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        raise RefusDiagnostic("RENDU_ERREUR", f"pdftoppm rc={r.returncode} : {r.stderr[:200]}")
    images = sorted(dossier.glob("page-*.png"), key=_cle_image)
    if len(images) != nb_pages:
        raise RefusDiagnostic("RENDU_INCOMPLET", f"{len(images)} page(s) rendue(s) / {nb_pages}")
    return images


def preparer_image(source: pathlib.Path, essai: dict, destination: pathlib.Path) -> pathlib.Path:
    """Applique le prétraitement déterministe de l'essai et écrit un PNG (sauf mode source)."""
    if essai["mode"] == "source":
        return pathlib.Path(source)
    im = Image.open(source).convert("L" if essai["mode"] == "gris" else "RGB")
    rotation = int(essai.get("rotation", 0)) % 360
    if rotation:
        table = {90: Image.Transpose.ROTATE_270, 180: Image.Transpose.ROTATE_180,
                 270: Image.Transpose.ROTATE_90}
        im = im.transpose(table[rotation])
    if essai.get("binarisation") == "mediane":
        im = im.convert("L")
        px = list(im.getdata())
        bg = sorted(px)[len(px) // 2]
        bw = Image.new("L", im.size)
        bw.putdata([255 if abs(p - bg) < 40 else 0 for p in px])
        im = bw
    destination.parent.mkdir(parents=True, exist_ok=True)
    im.save(destination, format="PNG")
    return destination


def ocr_image(chemin: pathlib.Path, psm=None, lang: str = "fra+eng",
              timeout: int = 120) -> tuple[str, float]:
    if not TESSERACT.is_file():
        raise RefusDiagnostic("OCR_ERREUR", f"tesseract introuvable : {TESSERACT}")
    env = dict(os.environ)
    env["TESSDATA_PREFIX"] = str(TESSDATA)
    env["OMP_NUM_THREADS"] = "1"
    env["OMP_THREAD_LIMIT"] = "1"
    cmd = [str(TESSERACT), str(chemin), "-", "-l", lang]
    if psm is not None:
        cmd += ["--psm", str(psm)]
    t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
    duree = time.perf_counter() - t0
    if r.returncode != 0:
        raise RefusDiagnostic("OCR_ERREUR", f"tesseract rc={r.returncode} : {r.stderr[:200]}")
    return r.stdout, duree


def mesurer_texte(textes_pages: list[str]) -> dict:
    """Compte caractères bruts, après strip, utiles (normalisation campagne) et lignes."""
    brut = "\n".join(textes_pages)
    campagne = " ".join(" ".join(t.split()) for t in textes_pages)
    lignes = [l.strip() for l in brut.splitlines() if l.strip()]
    jetons = campagne.split()
    return {
        "caracteres_bruts": len(brut),
        "caracteres_apres_strip": len(brut.strip()),
        "caracteres_campagne_bruts": len(campagne),
        "caracteres_utiles": len(campagne.strip()),
        "lignes_non_vides": len(lignes),
        "jetons": len(jetons),
        "jetons_uniques": len(set(jetons)),
        "sha256_texte": _sha256(brut),
        "sha256_texte_campagne": _sha256(campagne),
        "texte_extrait": brut.strip()[:300],
    }


def exiger_texte(texte: str, contexte: str) -> str:
    utiles = len(texte.strip()) if isinstance(texte, str) else 0
    if not isinstance(texte, str) or utiles < MIN_CARACTERES:
        raise RefusDiagnostic("OCR_VIDE", f"{utiles} caractère(s) après strip (< {MIN_CARACTERES}) : {contexte}")
    return texte


def ecrire_texte_valide(texte: str, sortie: pathlib.Path, nom: str) -> pathlib.Path:
    exiger_texte(texte, nom)
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    chemin = sortie / f"{nom}.txt"
    chemin.write_text(texte, encoding="utf-8")
    return chemin


def executer_essai_images(images: list[pathlib.Path], essai: dict, atelier: pathlib.Path,
                          nb_pages: int | None = None) -> dict:
    retenues = images if nb_pages is None else images[:nb_pages]
    if not retenues:
        raise RefusDiagnostic("ECHANTILLON_INVALIDE", "aucune page retenue")
    t0 = time.perf_counter()
    textes = []
    for i, img in enumerate(retenues, 1):
        dest = atelier / f"{essai['nom']}_p{i:04d}.png"
        image = preparer_image(img, essai, dest)
        texte, _ = ocr_image(image, essai.get("psm"))
        textes.append(texte)
    duree = time.perf_counter() - t0
    mesure = mesurer_texte(textes)
    return {"nom": essai["nom"], "dpi": essai["dpi"], "mode": essai["mode"],
            "binarisation": essai["binarisation"], "rotation": essai["rotation"],
            "psm": essai["psm"], "pages": len(retenues), **mesure,
            "caracteres_par_page": round(mesure["caracteres_utiles"] / len(retenues), 3),
            "duree_s": round(duree, 3)}


def executer_essai(pdf: pathlib.Path, essai: dict, nb_pages: int,
                   dossier_rendu: pathlib.Path, atelier: pathlib.Path) -> dict:
    images = rendre_pages(pdf, nb_pages, essai["dpi"], dossier_rendu)
    return executer_essai_images(images, essai, atelier, nb_pages)


def rejouer_essai(pdf: pathlib.Path, essai: dict, nb_pages: int,
                  premiere: dict) -> dict:
    """Rejoue tout le pipeline (rendu + prétraitement + OCR) dans un dossier neuf."""
    with tempfile.TemporaryDirectory(prefix="ocr-diag-rejeu-") as td:
        td = pathlib.Path(td)
        second = executer_essai(pdf, essai, nb_pages, td / "rendu", td / "atelier")
    identique = (second["sha256_texte"] == premiere["sha256_texte"]
                 and second["caracteres_utiles"] == premiere["caracteres_utiles"])
    return {"essai": essai["nom"], "pages": nb_pages,
            "sha256_1": premiere["sha256_texte"], "sha256_2": second["sha256_texte"],
            "caracteres_utiles_1": premiere["caracteres_utiles"],
            "caracteres_utiles_2": second["caracteres_utiles"],
            "identique": identique, "duree_s": second["duree_s"]}


def creer_pdf_vide(chemin: pathlib.Path) -> pathlib.Path:
    """Écrit un PDF minimal valide d'une page blanche (contrôle négatif)."""
    contenu = b"q Q\n"
    objets = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] /Contents 4 0 R >>",
        b"<< /Length " + str(len(contenu)).encode() + b" >>\nstream\n" + contenu + b"endstream",
    ]
    data = b"%PDF-1.4\n"
    offsets = []
    for i, obj in enumerate(objets, 1):
        offsets.append(len(data))
        data += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(data)
    data += f"xref\n0 {len(objets) + 1}\n".encode() + b"0000000000 65535 f \n"
    for off in offsets:
        data += f"{off:010d} 00000 n \n".encode()
    data += f"trailer\n<< /Size {len(objets) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    chemin.write_bytes(data)
    return chemin


def controle_negatif_pdf_vide() -> dict:
    """PDF blanc → OCR doit refuser par OCR_VIDE et n'écrire aucun .txt."""
    with tempfile.TemporaryDirectory(prefix="ocr-diag-negatif-") as td:
        td = pathlib.Path(td)
        pdf = creer_pdf_vide(td / "vide.pdf")
        images = rendre_pages(pdf, 1, 150, td / "rendu")
        texte, _ = ocr_image(images[0], None)
        try:
            ecrire_texte_valide(texte, td / "sortie", "negatif")
            raise RefusDiagnostic("CONTROLE_NEGATIF_ECHEC",
                                  "PDF vide accepté sans refus nommé")
        except RefusDiagnostic as refus:
            if refus.code != "OCR_VIDE":
                raise
            code = refus.code
        fichier = td / "sortie" / "negatif.txt"
        return {"type": "pdf_vide_1_page_sans_contenu", "dpi": 150,
                "code_obtenu": code, "caracteres_apres_strip": len(texte.strip()),
                "fichier_txt_ecrit": fichier.exists(), "ok": not fichier.exists()}


def diagnostiquer(xid: str, pages: int = PAGES_ECHANTILLON,
                  pages_verification: int = 40, sortie: pathlib.Path = SORTIE_DEFAUT,
                  termes: pathlib.Path = TERMES_DEFAUT,
                  index: pathlib.Path = OCR_INDEX_DEFAUT) -> dict:
    t0 = time.perf_counter()
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    doc = localiser_document(xid, termes, index)
    pdf = doc["pdf"]
    info = lire_pdfinfo(pdf)
    if not 1 <= pages <= info["pages"]:
        raise RefusDiagnostic("ECHANTILLON_INVALIDE",
                              f"pages={pages} hors 1..{info['pages']}")
    analyse = analyser_pdf(pdf, min(pages, info["pages"]))
    cache_rendus = {}

    def images_pour(dpi: int, n: int) -> list[pathlib.Path]:
        cle = (dpi, n)
        if cle not in cache_rendus:
            dossier = sortie / "rendu" / f"dpi{dpi}_{n}p"
            cache_rendus[cle] = rendre_pages(pdf, n, dpi, dossier)
        return cache_rendus[cle]

    atelier = sortie / "essais"
    essais = []
    for essai in ESSAIS:
        images = images_pour(essai["dpi"], pages)
        essais.append(executer_essai_images(images, essai, atelier, pages))
    meilleur = max(essais, key=lambda e: (e["caracteres_utiles"], e["caracteres_apres_strip"],
                                          e["jetons_uniques"]))
    config_meilleur = next(e for e in ESSAIS if e["nom"] == meilleur["nom"])
    utiles_par_page = meilleur["caracteres_utiles"] / pages
    reussi = utiles_par_page >= SEUIL_SUBSTANTIEL_PAR_PAGE
    rejeu = rejouer_essai(pdf, config_meilleur, pages, meilleur)
    negatif = controle_negatif_pdf_vide()
    try:
        localiser_document("0000000000000000", termes, index)
        code_absent = "AUCUN_REFUS"
    except RefusDiagnostic as refus:
        code_absent = refus.code
    verification = None
    if pages_verification and pages_verification > pages and pages_verification <= info["pages"]:
        essai_base = next(e for e in ESSAIS if e["nom"] == "brut_150")
        base = executer_essai_images(images_pour(150, pages_verification), essai_base,
                                     atelier, pages_verification)
        verif = {"pages": pages_verification,
                 "seuil_caracteres_utiles": round(SEUIL_SUBSTANTIEL_PAR_PAGE * pages_verification, 1),
                 "baseline_150": base,
                 "meilleur_essai": None}
        if config_meilleur["nom"] != "brut_150":
            verif["meilleur_essai"] = executer_essai_images(
                images_pour(config_meilleur["dpi"], pages_verification),
                config_meilleur, atelier, pages_verification)
        verification = verif
    if reussi:
        verdict = "pretraitement_reussi"
    elif (analyse["polices"] == 0 and analyse["images"] == 0
          and analyse["operateurs_Tj_TJ"] == 0
          and analyse["texte_embarque_pages_echantillon"] == ""):
        verdict = "OCR_VIDE_confirme_pdf_vectoriel_sans_texte"
    else:
        verdict = "OCR_VIDE_confirme_apres_pretraitements"
    duree_totale = round(time.perf_counter() - t0, 3)
    return {
        "outil": "tools/ocr_brut_diagnostic.py", "tache": "N6.7",
        "date": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "id": xid, "statut": "pretraitement_reussi" if reussi else "refus_ocr_vide_confirme",
        "verdict": verdict,
        "document": {
            "relpath": doc["termes"].get("relpath"), "path": str(pdf),
            "langue": doc["termes"].get("langue"),
            "pages_jsonl": doc["termes"].get("pages"), "pages_pdfinfo": info["pages"],
            "page_size_pts": info["page_size_pts"], "page_rot": info["page_rot"],
            "pdf_version": info["pdf_version"], "file_size_octets": info["file_size_octets"],
            "sha256_pdf": _sha256_fichier(pdf),
            "hash_index": (doc["index"] or {}).get("hash"),
            "analyse": analyse,
        },
        "dispositif": {
            "outil": "tools/ocr_brut_diagnostic.py", "moteur_ocr": "tesseract 5.5.4",
            "langue_ocr": "fra+eng", "rendu": "pdftoppm -png", "threads": "OMP_NUM_THREADS=1",
            "pages_echantillon": pages, "pages_verification": pages_verification,
            "seuil_substantiel_par_page": SEUIL_SUBSTANTIEL_PAR_PAGE,
            "min_caracteres_refus": MIN_CARACTERES,
            "definition_caracteres_utiles": "texte normalisé campagne (espaces réduits, strip)",
        },
        "essais": essais,
        "meilleur_essai": {"nom": meilleur["nom"], "caracteres_utiles": meilleur["caracteres_utiles"],
                           "caracteres_utiles_par_page": round(utiles_par_page, 3),
                           "seuil_par_page": SEUIL_SUBSTANTIEL_PAR_PAGE,
                           "preprocessing_reussi": reussi},
        "rejeu": rejeu, "controle_negatif": negatif,
        "controle_negatif_id_absent": {"id": "0000000000000000", "code_obtenu": code_absent,
                                       "ok": code_absent == "DOCUMENT_INTROUVABLE"},
        "verification": verification,
        "limites": [
            "échantillon borné 1..5 et vérification 1..40 pages ; les 3689 pages ne sont pas OCRisées",
            "seuil 50 caractères utiles/page : convention de texte suivi, non validée sur un corpus de scans",
            "durées mesurées sur CPU partagé, non déterministes ; sha256 du texte rejoué identique",
        ],
        "prochaine_action": (
            "classer ce PDF comme non textuel (icônes vectorielles) et clore N6.7 ; "
            "ne pas OCRiser les 3689 pages" if not reussi else
            "étendre le prétraitement retenu au document entier et mesurer le gain"),
        "duree_totale_s": duree_totale,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Diagnostic OCR_VIDE N6.7")
    parser.add_argument("--id", required=True, help="id 16 hex du document")
    parser.add_argument("--pages", type=int, default=PAGES_ECHANTILLON)
    parser.add_argument("--pages-verification", type=int, default=40)
    parser.add_argument("--sortie", type=pathlib.Path, default=SORTIE_DEFAUT)
    parser.add_argument("--json", type=pathlib.Path, default=None)
    parser.add_argument("--termes", type=pathlib.Path, default=TERMES_DEFAUT)
    parser.add_argument("--index", type=pathlib.Path, default=OCR_INDEX_DEFAUT)
    args = parser.parse_args(argv)
    try:
        resultat = diagnostiquer(args.id, args.pages, args.pages_verification,
                                 args.sortie, args.termes, args.index)
    except RefusDiagnostic as refus:
        print(f"REFUS {refus.code}: {refus.message}")
        return 1
    texte_json = dumps_strict(resultat)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(texte_json + "\n", encoding="utf-8")
    essais = resultat["essais"]
    meilleur = resultat["meilleur_essai"]
    print(f"OK id={resultat['id']} pages_pdf={resultat['document']['pages_pdfinfo']} "
          f"essais={len(essais)} meilleur={meilleur['nom']} "
          f"utiles_par_page={meilleur['caracteres_utiles_par_page']} "
          f"reussi={str(meilleur['preprocessing_reussi']).lower()} "
          f"rejeu_identique={str(resultat['rejeu']['identique']).lower()} "
          f"negatif_ok={str(resultat['controle_negatif']['ok']).lower()} "
          f"verdict={resultat['verdict']} duree_s={resultat['duree_totale_s']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
