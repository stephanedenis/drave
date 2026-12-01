# Session c3ec41b7 — Tu es le **surveillant de

> **Journaux :** [le jour](../../2026-11-29/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c3ec41b7-cda6-4d5a-9026-51347547eb39` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-29 12:01 |
| Durée | 4.7 h |
| Tours | 1 |
| Messages | 69 |
| Appels d'outils | 61 |
| Fichiers touchés | 0 |
| Commandes | 29 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es le **surveillant de la campagne OCR** de Drave. Le dépôt : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`. La campagne tourne en arrière-plan et peut durer 15 à 25 heures.  ## Le run  - Commande : `python3 tools/ocr_scans.py` (reprise automatique via `work/dossier-vivant/ocr-index.jsonl`). - Journal : `work/nuit-27-11/ocr-campagne.log` — une ligne par document avec l'ETA (`reste ~X`). - I … [1972 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es le **surveillant de la campagne OCR** de Drave. Le dépôt : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`. La c … [2252 caractères tronqués]

*61 appels d'outils.* Actions notables :

- bash — Vérifier état initial de la campagne OCR
- bash — Lire début du journal et premier scan de l'index
- bash — Inspecter champs index et script OCR
- bash — Lire la gestion des erreurs du script OCR
- bash — Comprendre ocr_pdf et vérifier tesseract
- bash — Lire l'en-tête du script OCR
- bash — Suivre le rythme et vérifier les entrées source
- bash — Tester tesseract et ses langues
- bash — Tester rendu et OCR d'une page
- bash — Nettoyer test et vérifier PID du processus
- bash — Lancer le veilleur OCR en arrière-plan
- job_output
- bash — Vérification manuelle: index, log, processus, erreurs
- bash — Agréger les messages d'erreur de l'index
- … et 18 autres

**Synthèse produite :**

⏵ Campagne terminée, rapport final transmis

\## Rapport final — surveillance de la campagne OCR

**Verdict : allée au bout.** Index à **1 232/1 232**, processus terminé, **aucune relance** (un seul lancement, une seule ligne « fin »). Durée : **4 h 37** (script), ~4 h 42 de temps mural (12:00 → 16:42), bien plus court que les 15–25 h prévues.

\### Chiffres
- **Index** : 1 232 lignes, 1 232 ids uniques, 0 doublon, 0 JSON invalide.
- **Succès : 285 (23,1 %)** — 285 RSN dans `work/dossier-vivant/rsn-ocr/`, tous valides.
- **Erreurs : 947 (76,9 %)**.
- **Langues** : fra 186 (65,3 %), eng 99 (34,7 %).
- **Couverture** : moyenne **0,4584**, médiane 0,4343, min 0,000, max 0,833 (sur les succès ; 0,1061 si les échecs comptent 0).
- **Pages océrisées : 6 546** (somme des `pages` des succès, plafond 40/doc ; 23 pages/succès).
- **Temps** : 4 h 37 (script) ; somme des `ms` = 16 676 611 ms (4,63 h) ; débit 4,43 scans/min.
- **Erreurs dominantes : 947 × « OCR vide » (100 %)**, aucune autre catégorie.

\### Détail des échecs (structurel, pas un bug)
`pdf` (les `f*.pdf` de `Documents/pdf`) : 838/880 = **95,2 %** d'échec · `Biblio` : 92/286 = 32,2 % · `Bibliotheque` : 17/66 = 25,8 %. Causes vérifiées sur échantillon : pages minuscules (10,96 × 13,95 pts ≈ 23 × 29 px à 150 dpi ; 288,5 × 23,557 pts), PDF corrompus (xref, « Bad color space »), pages vectorielles sans texte (rendu non blanc, tesseract 0 caractère). Les échecs n'ont coûté que 0,22 h ; les 4,41 h restantes sont les 285 succès.

\### Journal
47 751 lignes / 2,7 Mo, dont **46 516 avertissements pdftoppm** : « une ligne par document » n'est plus vraie, les scans restent identifiables par `grep '^\['`. Ligne finale : `fin : 1232 scans, 285 ok, 947 erreurs · 4 h 37`.

\### Reprise
`ocr_scans.py` ne marque traités que les lignes **sans** `erreur` : un relancement afficherait « scans à OCR : 947 (déjà : 285) » et re-tenterait les 947 échecs (~13 min) pour le même résultat, sauf correction du pipeline (DPI plus haut pour les pages < ~50 pts, ou exclusion du tas `pdf`). **Ne pas relancer « pour finir » : c'est fini.**

\### Commandes
Toutes les ~10 min : `date '+%H:%M'` · `wc -l < work/dossier-vivant/ocr-index.jsonl` · `tail -1 work/nuit-27-11/ocr-campagne.log` · `ps -eo cmd | grep "[o]cr_scans"` — le test de vie du veilleur est ancré (`grep -qE '^python3 (-u )?tools/ocr_scans\.py'`), car la forme simple s'auto-matche dès qu'un shell contient la chaîne (3 faux positifs constatés). Relance prévue, jamais utilisée : `setsid n
… [283 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Vérifier état initial de la campagne OCR
- **T1** Lire début du journal et premier scan de l'index
- **T1** Inspecter champs index et script OCR
- **T1** Lire la gestion des erreurs du script OCR
- **T1** Comprendre ocr_pdf et vérifier tesseract
- **T1** Lire l'en-tête du script OCR
- **T1** Suivre le rythme et vérifier les entrées source
- **T1** Tester tesseract et ses langues
- **T1** Tester rendu et OCR d'une page
- **T1** Nettoyer test et vérifier PID du processus
- **T1** Lancer le veilleur OCR en arrière-plan
- **T1** Vérification manuelle: index, log, processus, erreurs
- **T1** Agréger les messages d'erreur de l'index
- **T1** Contrôle cohérence index, RSN et erreurs
- **T1** Lire la logique de reprise et traquer le processus concurrent
- **T1** Trouver le PDF en échec et l'état git
- **T1** Comparer version du script et tester un PDF en échec
- **T1** Relire ocr_pdf et dimensions de l'image test
- **T1** Échantillonner les tailles de page des échecs
- **T1** Échantillonner les tailles de page avec les bons chemins
- **T1** Vérifier si une page en échec est blanche ou non
- **T1** Analyser la page à 300 dpi et relancer tesseract
- **T1** Agrégats par source et langue
- **T1** Bilan intermédiaire: PID, ok/erreurs, pages
- **T1** Lire la dernière ligne de scan malgré les avertissements
- **T1** Vérifier l'achèvement de la campagne
- **T1** Agréger succès, erreurs, langues, couverture, pages
- **T1** Chiffres finaux: journal, relances, disque
- **T1** Couverture et débit par langue

## 4. Mesures et résultats marquants

- **T1** `[0002/1232] Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Soft · ? · 15365 ms · couv — · reste ~3 h 19`
- **T1** `[0001/1232] Dewey/000_Informatique_et_Généralités/f314172880_Application · ? · 4122 ms · couv — · reste ~1 h 24`
- **T1** `/dev/mapper/system-root   11T  9,2T  1,8T  85% /home/stephane/Data13TB`
- **T1** `[0030/1232] Divers/Biblio/My Kindle Content/MachineConsciente.pdf · fra · 19030 ms · couv 0.6515 · reste ~22 h 12`
- **T1** `[0630/1232] f213325760.pdf · fra · 1315 ms · couv 0.4062 · reste ~1 h 20`
- **T1** `[0631/1232] f213327584_CA_lA_britA_s_et_personnages_historiques_a_fi...e · fra · 2053 ms · couv 0.4392 · reste ~1 h 20`
- **T1** `/tmp/ocrtest3/hd-1.png (3300, 2550) noirs 9.19% bbox (np.int64(0), np.int64(0), np.int64(832), np.int64(3299))`
- **T1** `[0792/1232] f724858904_logo_gut_dvi.pdf · ? · 312 ms · couv — · reste ~48 min`
- **T1** `[1071/1232] catalogue_OLD_20260419/Inconnu(e)/001.0 Inconnu(e) 2013, Inc · eng · 68786 ms · couv 0.3662 · reste ~23 min`
- **T1** `[1101/1232] catalogue_OLD_20260419/Inconnu(e)/Magic with Everyday Object · eng · 47575 ms · couv 0.3831 · reste ~22 min`
- **T1** `[1102/1232] catalogue_OLD_20260419/Inconnu(e)/ECMA-4, 2nd Edition, Septe · eng · 41219 ms · couv 0.2928 · reste ~21 min`
- **T1** `[1230/1232] catalogue/Marcus Du Sautoy/Le mystere des nombres (5847)/Le  · fra · 66164 ms · couv 0.7288 · reste ~0 min`
- **T1** `[1231/1232] catalogue/A_quipe PJM/media.ashx (7201)/media.ashx - A_quipe · fra · 9559 ms · couv 0.6252 · reste ~0 min`
- **T1** `[1232/1232] catalogue/Rafael GarcAa Leiva/nescience_bubok.pdf (7419)/nes · eng · 82638 ms · couv 0.339 · reste ~0 min`
- **T1** `OK=285 ERREURS=947 (76.9%)`
- **T1** `échec pdf: 838/880 = 95.2%`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : Syntax Error (2393231): Illegal character ')' Syntax Error (83659730): Dictionary key must be a name object Syntax Error (83659732): Dictionary key must be a name object pdftoppm=0 total 0 drwxr-xr-x.
- **T1** : 12:33 30 [0030/1232] Divers/Biblio/My Kindle Content/MachineConsciente.pdf · fra · 19030 ms · couv 0.6515 · reste ~22 h 12 python3 -u tools/ocr_scans.py bash -c cd /home/stephane/Data13TB/stephane/Git
- **T1** : PDF=/home/stephane/Data13TB/stephane/Documents/pdf/f645946072.pdf page   num  type   width height color comp bpc  enc interp  object ID x-ppi y-ppi size ratio -----------------------------------------

