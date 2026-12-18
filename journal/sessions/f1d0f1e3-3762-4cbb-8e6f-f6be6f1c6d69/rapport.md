# Session f1d0f1e3 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 12:11 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 32 |
| Appels d'outils | 41 |
| Fichiers touchés | 3 |
| Commandes | 26 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON avec read. CPU uniquement.  OBJECTIF (suite N6.7) : les **75 textes OCR bruts** de la campagne sont maintenant stockés dans `work/n6-7-ocr-brut-campagne/*.t … [2606 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par … [2886 caractères tronqués]

*41 appels d'outils.* Actions notables :

- bash — Inspect OCR texts and tool functions
- bash — Read report header and find prior numbers
- bash — Read header of mesurer_pont_ocr_fr.py
- bash — Read core functions in dhatu_v14_fr.py
- bash — Read observables and mesure in pont FR
- bash — Read mesurer_ocr_brut and reference
- bash — Read constants and imports of dhatu_v14_fr.py
- bash — Read mesurer() in dhatu_v14_fr.py
- bash — Read main and lexique loading
- bash — Check OCR text sizes and reference JSON
- bash — Check existing test style and OCR FR report
- bash — Read controle_constante and manifest structure
- bash — Check test conventions for pont OCR FR
- bash — Probe lexique load and observable counts
- … et 26 autres

**Synthèse produite :**

⏵ 1. fait — 75 textes OCR bruts de campagne : 4 355 observables, 2 070 succès, taux 0,4753 (pool) ; 59/75 textes avec ≥1 observable, 16 sans, 25 tronqués à 40 000 car. ; comparaisons : −0,17 pt vs termes top-600 (0,4770), −0,95 pt vs 76 uniques (0,4848), −7,28 pts vs CEGEP brut (0,5481).
2. fichiers — tools/mesurer_pont_ocr_campagne_brut.py ; tools/tests/test_pont_ocr_campagne_brut.py ; reports/rapport-n6-7-pont-campagne-brut.md ; reports/n6-7-pont-campagne-brut.json (100 117 o) ; aucun fichier existant modifié.
3. mesure — `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → 4 355 obs, 2 070 succès, taux 0,4753, couverture 0,0364, 53,04 s ; `python3 tools/tests/test_pont_ocr_campagne_brut.py` → 3 tests, 0,15 s, OK.
4. contrôle négatif — 10 000 tirages, graine 20261203 : table permutée 0,1520 (p 0,0001), atomes mélangés 0,1676 (p 0,0001), listes mélangées 0,1553 (p 0,0001), listes échangées 0,1543 (p 0,0005), atome constant 0,1871, meilleur dhātu constant 0,2512 : tous échouent sous 0,4753.
5. ce qui pourrait le rendre faux — projection apprise (ridge), listes FRANÇAIS petites (128 mots uniques), sac de mots (le pont ne valide pas le sens), ré-OCR ≠ original sans WER, troncature 25/75 docs (47 % des caractères), 16/75 sans observable et langue `fra` héritée non revérifiée, p par document non corrigées, p conditionnel à la table déclarée.
6. limites — non testés : cosinus/vecteur global 7 dims, direction inverse, ordre/syntaxe/sens, fidélité OCR/WER, sensibilité clés normalisées sur ces 75 textes, comparaison anglaise recalculée ; refus `OCR_VIDE` id 4167db004ad76d13 (`001.0 f1556658616.pdf`, 40 p.) sans `.txt`.
7. prochaine action — intégrer 0,4753 comme référence brute N6.7, statuer sur le refus `OCR_VIDE` 4167db004ad76d13 puis clore N6.7.
8. diff d'état — en-cours : « N6.7 — Pont dhātu×V14 sur les 75 textes OCR bruts de campagne (tools/mesurer_pont_ocr_campagne_brut.py) : 4 355 observables, taux 0,4753 vs nul table 0,1520 (p 0,0001, 10 000 tirages) ; comparé à 0,4770 termes top-600 et 0,5481 CEGEP ; refus OCR_VIDE 4167db004ad76d13 nommé ; test 3/3 OK. »
9. commit — aucun (aucun git add).
10. blocage — aucun (refus nommé `OCR_VIDE`, id 4167db004ad76d13).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_campagne_brut.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_campagne_brut.py` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-pont-campagne-brut.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** Inspect OCR texts and tool functions
- **T1** Read report header and find prior numbers
- **T1** Read header of mesurer_pont_ocr_fr.py
- **T1** Read core functions in dhatu_v14_fr.py
- **T1** Read observables and mesure in pont FR
- **T1** Read mesurer_ocr_brut and reference
- **T1** Read constants and imports of dhatu_v14_fr.py
- **T1** Read mesurer() in dhatu_v14_fr.py
- **T1** Read main and lexique loading
- **T1** Check OCR text sizes and reference JSON
- **T1** Check existing test style and OCR FR report
- **T1** Read controle_constante and manifest structure
- **T1** Check test conventions for pont OCR FR
- **T1** Probe lexique load and observable counts
- **T1** Benchmark negative controls at 1000 draws
- **T1** Benchmark per-document 10k draws
- **T1** Read reference values from OCR FR JSON
- **T1** Get date and artifact metadata
- **T1** Inspect manifest refusal record fields
- **T1** Run smoke test of measurement script
- **T1** Run full measurement writing JSON
- **T1** Run light unit tests
- **T1** Summarize per-document stats from JSON
- **T1** Check git status and stray files
- **T1** Count unique FR words and remove pyc
- **T1** Validate tests, JSON strict, report and status

## 4. Mesures et résultats marquants

- **T1** `> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,9`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : 715c16c291760223.txt 332 0.34 s 0.6205 0.1499 [stderr] Traceback (most recent call last):   File "<stdin>", line 12, in <module> KeyError: 'table_permutee' [exit code: 1]

