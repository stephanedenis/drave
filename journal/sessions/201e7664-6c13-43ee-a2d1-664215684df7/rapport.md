# Session 201e7664 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `201e7664-6c13-43ee-a2d1-664215684df7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:11 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 42 |
| Appels d'outils | 61 |
| Fichiers touchés | 3 |
| Commandes | 45 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`) ; CPU uniquement, pas de GPU.  OBJECTIF (suite campagne N6.7, `reports/rapport-n6-7-ocr-brut-campagne.md` 15 premières lignes) : le seul échec de la campagne OCR brute est l'id **`4 … [2663 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2943 caractères tronqués]

*61 appels d'outils.* Actions notables :

- bash — Lire les 15 premières lignes du rapport N6.7
- bash — Vérifier existence des fichiers de campagne
- bash — Trouver l'entrée de l'id dans les JSONL
- bash — Compter lignes outils et vérifier binaires
- bash — Repérer moteur OCR et fonctions dans ocr_brut.py
- bash — Inspecter PDF source avec pdfinfo et sha256
- bash — Lire en-tête et fonction OCR de ocr_brut.py
- bash — Trouver binaire tesseract utilisé par ocr_scans.py
- bash — Repérer structure de ocr_scans.py
- bash — Vérifier tesseract local et version
- bash — Lire ocr_pdf dans ocr_scans.py
- bash — Inspecter tailles et rotations des pages 1-45
- bash — Vérifier texte embarqué, polices et images pages 1-5
- bash — Rendre pages 1-5 à 150/300/600 dpi
- … et 44 autres

**Synthèse produite :**

⏵ 1. fait — 0/10 prétraitements réussis ; meilleur `gris_300_psm6` = 6,0 car. utiles/page (seuil 50) sur 1–5, 6,075 sur 40 pages ; PDF vectoriel 3 689 p. (27×27 pt, 0 police/image/opérateur texte), refus `OCR_VIDE` confirmé.
2. fichiers — `tools/ocr_brut_diagnostic.py` ; `tools/tests/test_ocr_brut_diagnostic.py` ; `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; `reports/n6-7-ocr-vide-diagnostic.json` ; `work/n6-7-ocr-vide/`.
3. mesure — `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true negatif_ok=true duree_s=32.388` ; 9 tests, 0,605 s, OK.
4. contrôle négatif — PDF vide 1 page → refus nommé `OCR_VIDE`, 0 caractère, 0 `.txt` écrit (`fichier_txt_ecrit=false`) ; id absent `0000000000000000` → `DOCUMENT_INTROUVABLE` ; aucun succès silencieux.
5. ce qui pourrait le rendre faux — échantillon borné 1–40/3 689 pages ; autres psm/seuils non testés ; seuil 50 car./page conventionnel ; bruit OCR et sensibilité au rééchantillonnage/version ; `pages: 40` du JSONL = plafond de campagne, pas 3 689.
6. limites — pas d'OCR des 3 689 pages (extrapolation ≈ 861 s ≈ 14 min) ; pas de test exhaustif psm/binarisation ; pas de vérification visuelle par le modèle ; pas de rejeu inter-version tesseract/poppler.
7. prochaine action — classer ce PDF comme non textuel (icônes/emoji vectoriels) hors OCR et clore N6.7 ; ne pas OCRiser les 3 689 pages.
8. diff d'état — N6.7 : refus `OCR_VIDE` de `4167db004ad76d13` confirmé — PDF vectoriel sans texte (3 689 p., 27×27 pt, 0 police/image/texte) ; 10 prétraitements ≤ 6,075 car. utiles/page (seuil 50) ; fiche `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; prochaine action : classer non textuel et clore N6.7.
9. commit — aucun.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `tools/ocr_brut_diagnostic.py` | 1 | 6 |
| `tools/tests/test_ocr_brut_diagnostic.py` | 1 | 2 |
| `reports/rapport-n6-7-ocr-vide-diagnostic.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Lire les 15 premières lignes du rapport N6.7
- **T1** Vérifier existence des fichiers de campagne
- **T1** Trouver l'entrée de l'id dans les JSONL
- **T1** Compter lignes outils et vérifier binaires
- **T1** Repérer moteur OCR et fonctions dans ocr_brut.py
- **T1** Inspecter PDF source avec pdfinfo et sha256
- **T1** Lire en-tête et fonction OCR de ocr_brut.py
- **T1** Trouver binaire tesseract utilisé par ocr_scans.py
- **T1** Repérer structure de ocr_scans.py
- **T1** Vérifier tesseract local et version
- **T1** Lire ocr_pdf dans ocr_scans.py
- **T1** Inspecter tailles et rotations des pages 1-45
- **T1** Vérifier texte embarqué, polices et images pages 1-5
- **T1** Rendre pages 1-5 à 150/300/600 dpi
- **T1** Calculer pixels non blancs des rendus
- **T1** Inspecter objet 1 et pages avec qpdf
- **T1** Lister les premiers objets PDF bruts
- **T1** Afficher contenu décompressé des flux pages 1-3
- **T1** Lire en-tête ocr_scans et trouver tessdata
- **T1** Analyser couleurs dominantes des pages 1-5
- **T1** OCR brut 600 dpi des pages 1-5
- **T1** OCR après binarisation fond/texte pages 1-5
- **T1** Chercher métadonnées et marqueurs dans le PDF
- **T1** Tester tesseract psm 10/6 sur page 3 et autres
- **T1** Lire début et tests de test_ocr_brut_campagne.py
- **T1** Vérifier format JSON existant et doc résultats
- **T1** Lire les règles de fiche résultat
- **T1** Reproduire l'OCR baseline pages 1-40 à 150 dpi
- **T1** Vérifier absence polices/images/texte sur tout le PDF
- **T1** Compter pages, polices, images et opérateurs texte dans tout le PDF
- **T1** Comparer prétraitements OCR sur pages 1-40
- **T1** Comparer prétraitements OCR sur pages 1-40
- **T1** OCR direct des 40 pages avec noms d'images d'origine
- **T1** Rejouer ocr_scans.ocr_pdf deux fois
- **T1** Compter lignes outil diagnostic
- **T1** Compiler l'outil et compter lignes
- **T1** Lancer les tests unitaires du diagnostic
- **T1** Relancer les tests du diagnostic
- **T1** Relancer tests unitaires
- **T1** Lancer diagnostic OCR complet sur échantillon borné
- … et 5 autres

## 4. Mesures et résultats marquants

- **T1** `> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,9`
- **T1** `- un chiffre sans dispositif (« 73 % ») ;`
- **T1** `4	> **Chiffre** : **0 prétraitement réussi / 10 essais** sur pages 1–5 ; meilleur `gris_300_psm6` = **30 caractères utiles** (**6,0 /page**) contre seuil **50 /page** (250 pour 5 pages) ; vérification`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 29, in <module>   File "<stdin>", line 22, in run TypeError: unsupported operand type(s) for +: 'PosixPath' and 'str' [exit code: 1]
- **T1** : [stderr] test_controle_negatif_pdf_vide (__main__.TestEssaisEtControle.test_controle_negatif_pdf_vide) ... ok test_essai_et_rejeu_identiques_ocr_factice (__main__.TestEssaisEtControle.test_essai_et_re

