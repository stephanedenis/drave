# Diagnostic N6.7 du refus `OCR_VIDE` — id `4167db004ad76d13` : PDF vectoriel sans texte, refus confirmé

> **Statut** : ✅ **diagnostic mesuré le 2026-12-18** — verdict `OCR_VIDE_confirme_pdf_vectoriel_sans_texte` ; `tools/ocr_brut.py`, `tools/ocr_brut_campagne.py` et `work/n6-7-ocr-brut-campagne/` intacts ; aucun commit.
> **Chiffre** : **0 prétraitement réussi / 10 essais** sur pages 1–5 ; meilleur `gris_300_psm6` = **30 caractères utiles** (**6,0 /page**) contre seuil **50 /page** (250 pour 5 pages) ; vérification sur les 40 pages de la campagne : `brut_150` reproduit **53 caractères bruts / 20 utiles** (sha campagne `fb7d8618fe3123eb`), meilleur **243 utiles / 40 pages = 6,075 /page** (seuil 2 000) ; PDF : **3 689 pages** (pas 40), 27×27 pt, **0 police, 0 image, 0 opérateur texte, 0 texte embarqué** ; rejeu **identique 1/1** (`232915b1ddd3ef51`), durée totale **32,388 s**.
> **Mesure** : `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `OK id=4167db004ad76d13 pages_pdf=3689 essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true negatif_ok=true verdict=OCR_VIDE_confirme_pdf_vectoriel_sans_texte duree_s=32.388`.
> **Dispositif** : `localiser_document` (id ligne 93 de `termes-ocr.jsonl`, ligne 957 de `ocr-index.jsonl`), `pdfinfo`/`pdffonts`/`pdfimages`/`pdftotext`, décompression des 3 738 flux (13 459 597 octets), `pdftoppm` 150/200/300/600 dpi, `tesseract 5.5.4` `fra+eng` (`OMP_NUM_THREADS=1`), 10 essais déterministes (dpi, gris, binarisation médiane, rotations 90/180/270, psm 6/10) sur pages 1–5 puis vérification bornée 1–40 ; **9 tests, 0,605 s, OK** ([`test_ocr_brut_diagnostic.py`](../tools/tests/test_ocr_brut_diagnostic.py)).
> **Contrôle négatif** : PDF vide 1 page sans contenu (150 dpi) → refus nommé **`OCR_VIDE`**, 0 caractère, **0 `.txt` écrit** (`fichier_txt_ecrit=false`) ; id absent `0000000000000000` → **`DOCUMENT_INTROUVABLE`** ; aucun succès silencieux.
> **Ce qui pourrait le rendre faux** : (1) échantillon borné 1–5 / vérification 1–40 sur 3 689 pages : un autre prétraitement (Otsu, psm 11/12, débruitage) pourrait extraire quelques caractères de plus, mais il n'y a **aucun flux texte** (0 opérateur `BT`/`Tj`/`TJ`, 0 police) et les pages sont des icônes/glyphes vectoriels isolés (`A`, `B`, `COOL`, `FREE`, `NEW`, `SOS`), pas de prose ; (2) le seuil 50 caractères utiles/page est une convention (ordre de grandeur d'une ligne de ~10 mots), non calibrée sur un corpus de scans ; (3) les caractères du meilleur essai incluent du bruit OCR répété (`4 à = À`) : 91 jetons dont 46 uniques sur 40 pages ; (4) OCR sensible au rééchantillonnage/version (le rejeu identique porte sur le même pipeline, pas sur une autre version de tesseract/poppler) ; (5) le champ `pages: 40` du JSONL est le plafond de campagne, pas le nombre réel de pages (3 689) ; (6) durées sur CPU partagé non déterministes.
> **Limites** : pas d'OCR des 3 689 pages (extrapolation indicative ≈ 861 s ≈ 14 min à 300 dpi psm6, sans gain textuel attendu) ; pas de test exhaustif des psm/seuils de binarisation ; pas de vérification visuelle par le modèle (preuves structurelles + OCR des glyphes) ; aucun commit ni `git add`.
> **Prochaine action** : classer ce PDF comme **non textuel** (planche d'icônes/emoji vectorielles) hors OCR et **clore N6.7** ; ne pas lancer l'OCR des 3 689 pages.
> **JSON** : [`n6-7-ocr-vide-diagnostic.json`](n6-7-ocr-vide-diagnostic.json) ; sortie de travail : `work/n6-7-ocr-vide/` (rendus et essais bornés).

## Diagnostic du document

- **Chemin exact** : `termes-ocr.jsonl` ligne 93, `ocr-index.jsonl` ligne 957 ; relpath `collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf` ; chemin complet `/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf` ; sha256 PDF `fbe7ca6cd6f1d334792b652d31f6b00f9fa0e90254862335548892bf6bfa18c7` (6 929 935 octets) ; hash index `3b6cdfd0a1937487ad9d5160ac82f0b77635217fe1fd8c46da913eb7c6446479`.
- **Nature** : PDF 1.5 **vectoriel sans texte** — `pdfinfo` : **Pages 3689**, `Page size 27 x 27 pts`, `Page rot 0` ; `pdffonts` : 0 police ; `pdfimages` : 0 image ; `pdftotext` pages 1–5 : 5 octets = 5 sauts de page `\f`, **0 caractère** ; 3 738 flux décompressés (13 459 597 octets) : **0 `BT`, 0 `Tj`/`TJ`**. Les pages sont des icônes carrées 27×27 pt (ex. page 3 : « A » blanc sur fond rouge ; page 4 : « B »), avec des libellés isolés (`COOL`, `FREE`, `NEW`, `SOS`, `UP!`, `OK`, `VS`) — **pas un scan de texte**.
- **Écart JSONL / réel** : `termes-ocr.jsonl` et `ocr-index.jsonl` déclarent `pages: 40` (plafond `--pages-max 40` de la campagne), alors que le PDF en compte **3 689** ; le refus `OCR_VIDE` de campagne portait donc sur les 40 premières pages seulement.

## Essais sur pages 1–5 (seuil 50 caractères utiles/page = 250)

| Essai | dpi / mode / psm / rot | bruts | après strip | utiles | /page | lignes | jetons | durée s | sha256 texte (16) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `brut_150` | 150 source — | 4 | 0 | 0 | 0,0 | 0 | 0 | 0,999 | `545c38b0922de197` |
| `brut_200` | 200 source — | 4 | 0 | 0 | 0,0 | 0 | 0 | 1,013 | `545c38b0922de197` |
| `brut_300` | 300 source — | 4 | 0 | 0 | 0,0 | 0 | 0 | 1,072 | `545c38b0922de197` |
| `gris_300_psm6` | 300 gris psm6 | 35 | 33 | 30 | **6,0** | 8 | 14 | 1,186 | `232915b1ddd3ef51` |
| `binarise_300_psm6` | 300 médiane psm6 | 18 | 16 | 13 | 2,6 | 5 | 5 | 1,168 | `a49bc17127d857fc` |
| `binarise_600_psm6` | 600 médiane psm6 | 34 | 33 | 29 | 5,8 | 9 | 12 | 1,294 | `a67a3f68f64f69ac` |
| `binarise_600_psm10` | 600 médiane psm10 | 17 | 16 | 12 | 2,4 | 5 | 5 | 1,191 | `9901016d9fa31239` |
| `…_rot90` | 300 médiane psm6 rot90 | 17 | 16 | 12 | 2,4 | 5 | 5 | 1,076 | `54159806e1e7afaa` |
| `…_rot180` | 300 médiane psm6 rot180 | 19 | 18 | 14 | 2,8 | 5 | 5 | 1,036 | `325401c2415e3017` |
| `…_rot270` | 300 médiane psm6 rot270 | 18 | 17 | 13 | 2,6 | 5 | 5 | 1,162 | `e11b9e4183f1ae94` |

Aucun essai n'atteint 250 caractères utiles ; les rotations n'améliorent rien (pages carrées, `Page rot 0`). `caracteres_utiles` = texte normalisé campagne (espaces réduits, `strip`), seuil de refus campagne = 50 caractères.

## Vérification bornée sur les 40 pages de la campagne (seuil 50/page = 2 000)

| Essai | bruts | après strip | campagne bruts | utiles | /page | lignes | jetons (uniques) | durée s | sha256 campagne (16) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `brut_150` | 57 | 23 | **53** | **20** | 0,5 | 4 | 4 (4) | 8,221 | `fb7d8618fe3123eb` (= campagne) |
| `gris_300_psm6` | 282 | 279 | 245 | **243** | **6,075** | 72 | 91 (46) | 9,334 | `4bec5ebdcd5cf895` |

Le meilleur essai récupère 6,075 caractères utiles/page, soit **12,2 % du seuil** ; son texte est un mélange de libellés d'icônes (`COOL`, `FREE`, `NEW`, `SOS`, `UP!`, `OK`, `VS`) et de bruit OCR répété (`4 à = À`, `_d`) — aucune phrase suivie.

## Rejeu et contrôle négatif

- **Rejeu** : `gris_300_psm6` pages 1–5, pipeline complet re-rendu et ré-OCRisé dans un dossier neuf → sha256 `232915b1ddd3ef511a293ebc9018e24eedcd98f96723dd864eb3e51611af2c51` identique aux deux passes (30 caractères utiles, 1,187 s) ; `identique=true`.
- **Contrôle négatif** : PDF minimal vide 1 page, 150 dpi, même chaîne `pdftoppm`/`tesseract`/`ecrire_texte_valide` → refus nommé `OCR_VIDE` (0 caractère après strip), `fichier_txt_ecrit=false`, `ok=true` ; id absent `0000000000000000` → `DOCUMENT_INTROUVABLE`, `ok=true`.

## Conclusion honnête

Le refus `OCR_VIDE` de la campagne est **confirmé et diagnostiqué** : `4167db004ad76d13` n'est pas un scan de texte mais un PDF vectoriel de 3 689 pages carrées 27×27 pt contenant des icônes/glyphes isolés (0 police, 0 image, 0 opérateur texte). Les prétraitements testés (200/300/600 dpi, gris, binarisation, rotations 90/180/270, psm 6/10) ne dépassent pas **6,075 caractères utiles/page** sur 40 pages (seuil 50/page), avec surtout du bruit OCR. La prochaine action est de **classer ce document comme non textuel hors OCR** et de **clore N6.7**, sans OCRiser les 3 689 pages.
