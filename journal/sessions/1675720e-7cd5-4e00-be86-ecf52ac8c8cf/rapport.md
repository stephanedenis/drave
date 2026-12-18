# Session 1675720e — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `1675720e-7cd5-4e00-be86-ecf52ac8c8cf` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 11:36 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 33 |
| Fichiers touchés | 4 |
| Commandes | 27 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 90 lignes (`sed -n 'a,bp'`, `grep -n`) ; n'ouvre pas les gros JSONL avec read (inspecte par python en flux). CPU uniquement, pas de GPU.  OBJECTIF : répondre à la limite nommée de N6.7 — « le texte brut des 186 documents OCR de la campagne n'est pas stock … [2547 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fi … [2827 caractères tronqués]

*33 appels d'outils.* Actions notables :

- bash — Lire les 18 premières lignes du rapport N6.7
- bash — Lire les 90 premières lignes de ocr_scans.py
- bash — Lister les fonctions de ocr_scans.py
- bash — Inspecter termes-ocr.jsonl en flux
- bash — Vérifier tesseract, pdfinfo, pdftoppm et tests existants
- bash — Lister les candidats triés par id et vérifier les PDF
- bash — Statistiques langues et pages zéro
- bash — Lire la fin de ocr_scans.py
- bash — Repérer la logique contenus uniques dans le script N6.7
- bash — Analyser les doublons parmi les 186 lignes fra
- bash — Inspecter ocr-index.jsonl en flux
- bash — Vérifier tesseract langues et les 3 PDF échantillons
- bash — Observer le style des tests existants
- bash — Lire la construction des contenus uniques dans le script N6.7
- … et 19 autres

**Synthèse produite :**

⏵ 1. fait — échantillon N6.7 ré-OCRisé et stocké : 3 docs fra (00ef43742237f5ce, 01ddd1cb88a1ef00, 045fff6a8cfbf10d), 9 pages, 13 010 car., 13 458 octets, 87,865 s, rejeu sha256 identique ; 76 contenus uniques prêts mais campagne NON lancée.
2. fichiers — tools/ocr_brut.py ; tools/tests/test_ocr_brut.py ; reports/rapport-n6-7-ocr-brut.md ; reports/n6-7-ocr-brut.json ; work/n6-7-ocr-brut/ (3 .txt + manifeste.json).
3. mesure — python3 tools/ocr_brut.py --echantillon 3 → 3 ok, 0 refus, 87,865 s ; python3 tools/tests/test_ocr_brut.py → 8 tests OK (2,9 s) ; rejeu --id 00ef43742237f5ce → sha256 identique 98250e35… (1,209 s).
4. contrôle négatif — fichier texte non-PDF ou vide → REFUS PDF_SANS_PAGES, rc 1, aucun .txt, manifeste termine_avec_refus ; refus mesurés PDF_ABSENT, LANGUE_NON_FRA, PAGES_ZERO, PDF_SANS_PAGES (OCR_VIDE en test).
5. ce qui pourrait le rendre faux — ré-OCR ≠ texte d'origine non stocké ; échantillon 3/186 non représentatif ; coût hétérogène 1,2–75,6 s ; plafond --pages-max 40 et normalisation ocr_pdf ; rejeu mesuré sur 1 doc seulement.
6. limites — non testé : campagne des 76 contenus (non lancée, 0 stocké), comparaison au texte original, rejeu multi-page/multi-processus, OCR réel au-delà d'1 page.
7. prochaine action — lancer python3 tools/ocr_brut.py --campagne (76 contenus uniques) en fenêtre CPU puis rapprocher du N6.7.
8. diff d'état — en-cours (≤60 mots) : N6.7 OCR brut : échantillon 3 docs fra (00ef…, 01dd…, 045f…) ré-OCRisés avec tools/ocr_brut.py → work/n6-7-ocr-brut/ (13 010 car., 13 458 o., 9 p., 87,9 s ; rejeu identique ; refus et contrôle négatif OK ; JSON/fiche) ; campagne 76 contenus prête via --campagne, non lancée.
9. commit — aucun.
10. blocage — aucun (campagne non lancée volontairement : coût hétérogène observé).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ocr_brut.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-brut.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-brut.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lire les 18 premières lignes du rapport N6.7
- **T1** Lire les 90 premières lignes de ocr_scans.py
- **T1** Lister les fonctions de ocr_scans.py
- **T1** Inspecter termes-ocr.jsonl en flux
- **T1** Vérifier tesseract, pdfinfo, pdftoppm et tests existants
- **T1** Lister les candidats triés par id et vérifier les PDF
- **T1** Statistiques langues et pages zéro
- **T1** Lire la fin de ocr_scans.py
- **T1** Repérer la logique contenus uniques dans le script N6.7
- **T1** Analyser les doublons parmi les 186 lignes fra
- **T1** Inspecter ocr-index.jsonl en flux
- **T1** Vérifier tesseract langues et les 3 PDF échantillons
- **T1** Observer le style des tests existants
- **T1** Lire la construction des contenus uniques dans le script N6.7
- **T1** Compter les hash OCR uniques parmi les 186 fra
- **T1** Inspecter rsn-ocr et ses clés
- **T1** Lister work et dossier-vivant
- **T1** Comparer pages déclarées et pdfinfo pour l'échantillon
- **T1** Tester ocr_pdf sur le premier document échantillon
- **T1** Vérifier date, cibles absentes et état git
- **T1** Vérifier work/ocr-tmp et tools/__init__.py
- **T1** Compiler et exécuter les tests OCR brut
- **T1** Exécuter l'échantillon déterministe de 3 documents
- **T1** Mesurer rejeu, refus nommés et contrôle négatif
- **T1** Valider JSON strict, fiche et cohérence du manifeste
- **T1** Vérifier les nouveaux fichiers et l'absence de modification interdite
- **T1** Supprimer les pyc créés et relancer les tests sans bytecode

## 4. Mesures et résultats marquants

- **T1** `(47 Mo, échantillon 256/128/128 jetons, seq 64, 60 époques, JSON en tmpdir)`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : drwxr-xr-x. 1 stephane stephane 1056  1 déc 15:15 work/ocr-tmp work/ocr-tmp/p25726/page-1.png work/ocr-tmp/p25726/page-2.png work/ocr-tmp/p25726/page-3.png work/ocr-tmp/p25726/page-4.png work/ocr-tmp/

