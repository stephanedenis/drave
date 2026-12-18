# Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`

> **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus uniques tentés en 13 min 19 s ; **75 succès, 1 refus nommé** (`OCR_VIDE`, id `4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 pages déclarées) ; **75 `.txt` stockés** dans `work/n6-7-ocr-brut-campagne/`, aucun `.txt` fantôme ; aucun contenu laissé non tenté par manque de temps.
> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,981 s** ; durée par worker (0→7) : 452,655 ; 797,695 ; 414,421 ; 431,306 ; 414,927 ; 570,435 ; 427,406 ; 441,502 s ; rejeu **3/3 identiques** (1,643 s).
> **Mesure** : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` ; `rejeu: 3/3 identiques duree_totale_s=1.643` ; vérification indépendante des 75 `.txt` (sha256/octets/caractères/pages recalculés) : **0 écart**, 75 fichiers = 75 entrées ok, aucun extra.
> **Dispositif** : [`../tools/ocr_brut_campagne.py`](../tools/ocr_brut_campagne.py) importe la sélection de `tools/ocr_brut.py` (`lire_jsonl`, `charger_hashes`, `selectionner_campagne` : 186 lignes `fra` → 76 hash uniques, représentant = plus petit id, tri par id, vérifié 76) ; 8 workers CPU max en sous-processus `python3 tools/ocr_brut.py --id <id> --sortie <worker_dir> --pages-max 40` avec répertoires isolés sous `work/ocr-tmp/ocr-brut-campagne-*` et `OMP_NUM_THREADS=1` ; un `.txt` n'est copié qu'après rc=0 + ligne `OK` + sha256/octets/caractères recalculés identiques. Manifeste agrégé : [`../work/n6-7-ocr-brut-campagne/manifeste.json`](../work/n6-7-ocr-brut-campagne/manifeste.json) ; tests : [`../tools/tests/test_ocr_brut_campagne.py`](../tools/tests/test_ocr_brut_campagne.py) (6 tests, 0,46 s, OK). `tools/ocr_brut.py` et `work/n6-7-ocr-brut/` sont restés **intacts** (sha256 vérifiés avant/après).
> **Contrôle négatif** : id absent `absent-neg-0000000000` → `DOCUMENT_INTROUVABLE`, rc 1, **0 `.txt`** ; PDF inexistant `pdfabsent-neg-000000` → `PDF_ABSENT`, rc 1, **0 `.txt`** (total 0 `.txt`, `ok=true` dans le manifeste) ; en test, un sha256 incohérent → refus `INCOHERENCE_SORTIE` et aucun `.txt` final.
> **Ce qui pourrait le rendre faux** : (1) la ré-OCRisation n'est pas le texte OCR de la campagne d'origine (non stocké) et tesseract peut dépendre de la version/des threads — le rejeu ne porte que sur 3 documents courts, pas les 75 ; (2) le refus `OCR_VIDE` de `4167db004ad76d13` (40 pages déclarées, 53 caractères bruts < 50 après `strip`) laisse **1 contenu sur 76 sans `.txt`** ; (3) `--pages-max 40` plafonne à 40 pages (les 76 déclarent 1 270 pages, les 75 ok en totalisent 1 230 : l'écart de 40 pages est le document refusé) ; (4) durées et horodatages du manifeste non déterministes, mesurés avec un CPU partagé avec d'autres agents ; (5) 8 workers changent le débit mais pas le contenu attendu.
> **Limites** : pas de comparaison au texte OCR d'origine non stocké ; un seul refus nommé (`OCR_VIDE`) sans ré-essai avec un autre prétraitement (rotation/contraste/dpi) ; rejeu limité à 3 documents d'une page ; tests unitaires sans OCR réel (runner factice) + contrôle négatif réel seulement ; aucun commit.
> **Prochaine action** : statuer sur `4167db004ad76d13` (`001.0 f1556658616.pdf`, 40 p., OCR quasi vide : refus documenté ou prétraitement dédié) et clore N6.7 ; JSON [`n6-7-ocr-brut-campagne.json`](n6-7-ocr-brut-campagne.json).

## Sélection (identique à `tools/ocr_brut.py --campagne`)

- 186 lignes `fra` dans `work/dossier-vivant/termes-ocr.jsonl` → **76 contenus uniques** par `hash` de `work/dossier-vivant/ocr-index.jsonl` (76 hash uniques, 0 id dupliqué, 0 hash manquant).
- Représentant = plus petit `id` de chaque groupe de hash, tri croissant par `id` ; sélection vérifiée égale à `ocr_brut.selectionner_campagne` (76 ids, `conforme_attendu=true`).
- Pages déclarées de la sélection : 1 270 (dont 40 pour le document refusé) ; les 75 documents stockés totalisent 1 230 pages.

## Refus nommé et ids sans `.txt`

| id | code | pages déclarées | message | rc | `.txt` final |
|---|---|---:|---|---:|---|
| `4167db004ad76d13` | `OCR_VIDE` | 40 | 53 caractère(s) OCR (< 50 après strip) : `…/001.0 Import General/001.0 f1556658616.pdf` | 1 | non (`txt_ecrit=false`, `txt_fantome_worker=false`) |

Aucun autre refus ; aucun document non tenté (76/76 traités, `ids_manquants_temporel=[]`).

## Durée par worker

| worker | traités | ok | refus | pages | durée totale (s) | somme durées doc (s) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 14 | 14 | 0 | 170 | 452,655 | 452,602 |
| 1 | 9 | 9 | 0 | 212 | 797,695 | 797,645 |
| 2 | 6 | 6 | 0 | 123 | 414,421 | 414,390 |
| 3 | 8 | 8 | 0 | 128 | 431,306 | 431,268 |
| 4 | 5 | 5 | 0 | 122 | 414,927 | 414,905 |
| 5 | 14 | 14 | 0 | 174 | 570,435 | 570,357 |
| 6 | 6 | 6 | 0 | 125 | 427,406 | 427,377 |
| 7 | 14 | 13 | 1 | 176 | 441,502 | 441,437 |

## Stabilité au rejeu

Trois documents ok les plus courts (1 page chacun) rejoués dans des répertoires neufs : `00ef43742237f5ce` (sha256 `98250e35…`, 1,233 s), `059f5a65f460e372` (`9144ec4b…`, 1,481 s), `121a73e298ec947a` (`dee45a1f…`, 0,809 s) → **3/3 identiques** (sha256, pages, octets, caractères), 1,643 s au total. Seul le `.txt` est stable ; les durées/horodatages ne le sont pas.

## Fichiers et intégrité

- Sortie : `work/n6-7-ocr-brut-campagne/<id>.txt` (75 fichiers) + `work/n6-7-ocr-brut-campagne/manifeste.json` (76 documents : 75 `ok` + 1 `refus`, workers, contrôle négatif, stabilité) ; 2,9 Mo.
- Empreintes avant/après identiques : `tools/ocr_brut.py` et les 4 fichiers de `work/n6-7-ocr-brut/` (échantillon 3 documents intact).
