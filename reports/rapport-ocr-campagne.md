# La campagne OCR du dossier vivant — 285 textes sur 1 232 « sans texte » (fini)

> **Statut** : ✅ **finie le 2026-11-29 à 16 h 40 min 50 s** : **1 232/1 232** documents
> traités, **285 succès** (23,1 %), **947 erreurs** (76,9 %), **4 h 37** au script
> (**4 h 40 min 57 s** de temps mural, 11:59:53 → 16:40:50), **4,39 docs/min**, **0 doublon**,
> **285 RSN** dans `work/dossier-vivant/rsn-ocr/`, **285/285 valides**.
> **Verdict** : ✅ **la campagne est allée au bout — et elle corrige le chiffre de départ.** Les
> 1 232 « texte vide » ne sont **pas** 1 232 scans : **23,1 % seulement rendent un texte**. Les
> **947 échecs** sont **nommés** : **646** pages présentes mais texte < 50 caractères, **210** PDF
> sans pages (`pdfinfo`), **91** pages minuscules (< 1 pouce). Le « **794 vrais scans** » de la
> fiche du dossier vivant était un **surcompte par le nombre de pages** — l'OCR le remplace par
> une mesure de la couche de texte.
> **Dispositif** : [`../tools/ocr_scans.py`](../tools/ocr_scans.py) ; `tesseract 5.5.4` installé
> sans root ; `pdftoppm` 150 dpi ; `pdfinfo` ; l'index `work/dossier-vivant/ocr-index.jsonl` ; la
> RSN ; l'ETA à chaque document ; la reprise ; [`../tools/etat_ocr.py`](../tools/etat_ocr.py) ;
> [`../tools/verifier_ocr.py`](../tools/verifier_ocr.py). **Plafond : 40 pages par document**
> (déclaré — les livres de plus de 40 pages sont océrisés sur leurs 40 premières pages).
> **JSON** : [`ocr-campagne-etat.json`](ocr-campagne-etat.json) ·
> [`ocr-verification-19-27.json`](ocr-verification-19-27.json) ·
> [`ocr-verification-echantillon.json`](ocr-verification-echantillon.json).

## 1. Les chiffres

| mesure | valeur |
|---|---:|
| documents attendus / traités | **1 232 / 1 232** |
| succès | **285** (23,1 %) |
| erreurs | **947** (76,9 %) |
| doublons d'index | **0** (1 232 ids distincts) |
| RSN écrits / valides | **285 / 285** |
| langues (succès) | fra **186** (65,3 %) · eng **99** (34,7 %) |
| **couverture moyenne** | **0,4584** (médiane **0,4343**, min 0,000, max 0,8333) |
| pages océrisées | **6 546** (23 pages par succès en moyenne, plafond 40) |
| jetons | **402 952** |
| durée | **4 h 37** (script) · **4 h 40 min 57 s** (mural) |
| débit | **4,39 docs/min** |

**Par source** (succès / erreurs) :

| source | succès | erreurs | taux d'échec |
|---|---:|---:|---:|
| `Bibliotheque` | 49 | 17 | 25,8 % |
| `Biblio` (dont `catalogue`) | 194 | 92 | 32,2 % |
| `pdf` (les `f*.pdf`) | 42 | 838 | **95,2 %** |

## 2. Le partage mesuré des 947 échecs

Les 947 erreurs sont **toutes** « OCR vide » (tesseract rend moins de 50 caractères). La
classification par `pdfinfo` les sépare :

| classe | nombre | ce que c'est |
|---|---:|---|
| pages présentes, texte < 50 car. | **646** | pages rendues, tesseract ne lit presque rien |
| sans pages (`pdfinfo`) | **210** | PDF corrompus, à re-télécharger |
| page minuscule (< 1 pouce) | **91** | 10,96 × 13,95 pts → 23 × 29 px à 150 dpi : illisible par construction |

**Le seuil de 50 caractères est mesuré, pas supposé.** Un ré-échantillon de **20** documents
« pages présentes » donne : **18 rendent 0 caractère**, **2 rendent 13** (un titre), **aucun**
n'atteint 50. La perte du seuil est donc **marginale** (~10 % de textes de 13 caractères), pas
une masse de textes réels écartés.

**Les causes sont structurelles, pas un bug du run.** Vérifiées sur échantillon : pages
minuscules (23 × 29 px), bandes (288,5 × 23,6 pts), PDF corrompus (xref, « Illegal character »,
« Bad color space »), pages **vectorielles sans texte** (rendu non blanc, tesseract 0 caractère).
Les échecs n'ont coûté que **0,22 h** ; les **4,41 h** restantes sont les 285 succès.

## 3. Les preuves

- **La RSN est valide** : 285/285 `valide: true` dans l'index ; **10/10** fichiers relus par le
  codec indépendamment ([preuve](ocr-verification-echantillon.json)). 285 fichiers, aucun orphelin.
- **Une ligne par document** : 1 232 lignes, 1 232 ids distincts, **0 doublon** (aucune relance).
- **La reprise est vérifiée** : les documents dont le traitement a chevauché un test concurrent
  (lignes **19–27**) ont été **ré-OCRés** : **7/7 identiques**, aucun corrigé
  ([preuve](ocr-verification-19-27.json)).
- **L'OCR lit vraiment** : le Mandarin Grammar (6 pages) rend **38 030 caractères** là où
  `pdftotext` rend **0**.
- **Journal** : 47 751 lignes, dont 46 516 avertissements `pdftoppm` ; les lignes de scan
  restent identifiables par `grep '^\['` ; la ligne finale est
  `fin : 1232 scans, 285 ok, 947 erreurs · 4 h 37`.

## 4. Les leçons d'instrument

1. **Le symptôme n'est pas la classe.** « Texte vide » (pdftotext) recouvre trois choses : des
   scans à océriser, des PDF sans couche de texte et des PDF cassés. Seul l'OCR les sépare — et
   il faut le dire **après**, pas avant.
2. **L'ETA par la moyenne ment sur une file hétérogène.** L'estimation initiale (15–25 h) venait
   des premiers documents, tous des livres ; les 947 échecs sont passés en 13 min et la campagne
   a fini en **4 h 37**. La queue est faite de gros livres, la tête de fichiers minuscules.
3. **Un dossier temporaire partagé est un bug de données.** Deux OCR concurrents se volaient
   leurs pages ; le dossier est désormais **par processus**, et la fenêtre touchée a été
   ré-OCRée (7/7). Le défaut a été trouvé par un test, pas par un symptôme.
4. **La reprise doit sauter les erreurs.** `ocr_scans.py` ne marquait comme traités que les
   succès : un relancement aurait re-tenté les 947 échecs et dupliqué leurs lignes. La reprise
   saute désormais tout document déjà vu ; `--retenter` rend l'ancien comportement.
5. **Le journal d'un OCR est bavard.** 46 516 avertissements `pdftoppm` noient le journal ; les
   lignes de scan sont préfixées `[`.

## 5. Ce qui pourrait le rendre faux

1. **La qualité de l'OCR n'est pas mesurée contre une vérité humaine** : il n'y a pas de
   transcription de référence pour ces pages. La couverture (0,4584) mesure la **rencontre avec
   le lexique du décomposeur**, pas la fidélité au texte imprimé. Un WER sur 10 pages choisies
   reste à faire (R4.4).
2. **Le plafond de 40 pages** tronque les livres longs : les documents de plus de 40 pages (dont
   **34 de plus de 100 pages** dans l'échantillon de 960 de la fiche du dossier vivant) sont des
   **échantillons**, pas des lectures complètes. La couverture d'un livre n'est donc pas sa
   couverture.
3. **Le seuil de 50 caractères** écarte ~10 % de textes très courts (13 caractères mesurés) ;
   un seuil plus bas ajouterait une soixantaine de RSN de couverture quasi nulle — un choix, pas
   une vérité.
4. **La classification par `pdfinfo`** est un proxy : un PDF corrompu peut cacher des pages
   lisibles (le cas de 96 pages n'a rendu qu'une page blanche) ; et une page « minuscule » peut
   être un vignette volontaire.

**Falsification** : la campagne serait réfutée si un document classé « sans pages » rendait un
texte lisible à un DPI supérieur, ou si les 285 RSN ne se vérifiaient pas ; ils se vérifient
(285/285, 5/5 indépendants, 7/7 ré-OCR).

## 6. La suite

- **Re-télécharger** les **210** PDF sans pages (le lot des corrompus, plus large que les 166
  estimés).
- **Décider le seuil** des textes courts (10 caractères ?) et signer les ~60 documents
  concernés — ou les laisser nommés.
- **Étendre le plafond** pour les livres longs (40 pages → le livre) si la lecture complète
  compte ; le coût est linéaire.
- **Mesurer la fidélité** : 10 pages avec transcription humaine (R4.4, toujours ouvert).

**Ligne de roadmap** : **R4.4** (vision/OCR, scans réels) — l'OCR de masse fournit le texte
machine avant la vérité humaine ; **D** pour les données du dossier vivant.
