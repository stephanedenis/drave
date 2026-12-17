# Session c291af5e — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c291af5e-c20f-4639-914a-f93b30f455f2` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:27 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 43 |
| Appels d'outils | 61 |
| Fichiers touchés | 3 |
| Commandes | 42 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : attaquer le reste N6.7 « OCR français » (le pont dhātu × V14 sur textes OCR français), en mesurant ce qui est déjà possible et en nommant tout blocage.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/,  … [4142 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4422 caractères tronqués]

*61 appels d'outils.* Actions notables :

- bash — List OCR/V14 artifacts in reports, tools, work
- read
- bash — Inspect OCR index, rsn-ocr directory and corpus OCR
- bash — Analyze OCR index languages and locate OCR text files
- bash — Inspect signer_fr and OCR scan tool
- bash — Inspect corpus OCR directories and rsn-ocr languages
- bash — Inspect OCR measurement tool and French tokenizer
- bash — Inspect frozen table and test files
- bash — Inspect OCR raw text locations and corpus contents
- bash — Check French OCR documents and raw text availability
- bash — Inspect OCR text directories and classification outputs
- bash — Summarize French OCR index statistics
- job_output
- bash — Inspect French OCR corpora and manifests
- … et 37 autres

**Synthèse produite :**

⏵ Livraison du résultat N6.7 OCR français

**Mesuré et écrit.** Le pont dhātu × V14 tient sur l'OCR français, avec un blocage partiel nommé : le texte brut des 186 documents OCR de la campagne n'est pas conservé.

**Chiffres clés** (10 000 permutations, graine 20261203) :
- **Campagne OCR française** (`termes-ocr.jsonl`) : 186 docs `fra` = **76 contenus uniques** (110 copies), 3 798 pages, 186/186 RSN valides. Pool 186 : **11 690 observables, taux 0,4770** contre nul table 0,1529 (**p 0,0001**). Pool 76 uniques : **3 894 obs, 0,4848** contre 0,1512 (**p 0,0001**). Contrôles atomes 0,1680 / listes 0,1532 / listes échangées 0,1540 (p ≤ 0,0005). Clés sales réparées : **0,4076** (p 0,0003).
- **OCR bruts protocole exact** (par-doc dédup + train CEGEP 40k + val ; test non français exclu) : **374 obs, 0,5481** contre 0,1649 (**p 0,0001**), couverture 4,55 %. Clés réparées : 0,4635 (p 0,0001). Les 8 RSN `signer_fr` sont valides.
- **Anglais OCR** (artefact existant repris) : 1 552 obs, **0,511** contre 0,1499 (p 0,0005).

**Fichiers créés** : `tools/mesurer_pont_ocr_fr.py`, `tools/tests/test_pont_ocr_fr.py`, `reports/rapport-n6-7-ocr-fr.md`, `reports/n6-7-ocr-fr.json`, `work/n6-7-ocr-fr/run-final.log`.

**Tests** : nouveau test 4/4 (0,3 s) ; `test_n1_neural_rsn.py` 6/6 et `test_rsn_noyau.py` 5/5 verts. Aucun outil partagé ni fichier interdit modifié, aucun commit.

**Limites principales** : observables campagne = plancher top-600 (texte brut absent, seule `rsn-ocr` + `termes-ocr` disponibles) ; langue `fra` issue d'une heuristique ; clés sales de l'artefact qui baissent l'ampleur ; DECIDE échoue atome par atome (`λ`, `∆`) ; pas de cosinus 7D mesuré. Pour lever le blocage : ré-OCRer les PDF sources (`path` dans `termes-ocr.jsonl`) ou faire écrire le texte brut par `ocr_scans.py`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_fr.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_fr.py` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-fr.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List OCR/V14 artifacts in reports, tools, work
- **T1** Inspect OCR index, rsn-ocr directory and corpus OCR
- **T1** Analyze OCR index languages and locate OCR text files
- **T1** Inspect signer_fr and OCR scan tool
- **T1** Inspect corpus OCR directories and rsn-ocr languages
- **T1** Inspect OCR measurement tool and French tokenizer
- **T1** Inspect frozen table and test files
- **T1** Inspect OCR raw text locations and corpus contents
- **T1** Check French OCR documents and raw text availability
- **T1** Inspect OCR text directories and classification outputs
- **T1** Summarize French OCR index statistics
- **T1** Inspect French OCR corpora and manifests
- **T1** Find documentation of French OCR corpora provenance
- **T1** Read CEGEP OCR reports for corpus provenance
- **T1** Examine structure of French OCR corpus files
- **T1** Inspect OCR manifest, clean corpus hashes and separators
- **T1** Verify English OCR docs and existing bridge artifact
- **T1** Check if raw OCR texts exist in work/textes-contenu
- **T1** Count French OCR ids with raw text cached
- **T1** Inspect termes-ocr.jsonl for French OCR term counts
- **T1** Check OCR stopwords, restants manifest and reocr snippets
- **T1** Analyze stopword overlap and terms-ocr coverage of French lists
- **T1** Prototype campaign OCR French bridge measurement
- **T1** Prototype exact FR protocol on raw OCR documents
- **T1** Rerun exact protocol prototype on raw OCR docs
- **T1** Analyze campaign duplicates, language labels, list coverage, signer_fr validity
- **T1** Inspect test style, frozen table hash and graph availability
- **T1** Verify French rsn-ocr documents and uniqueness
- **T1** Check target paths don't exist and create work dir
- **T1** Smoke-test French OCR bridge tool
- **T1** Run full 10k-permutation OCR French bridge measurement
- **T1** Check test runner convention at end of existing tests
- **T1** Run new OCR French bridge test
- **T1** Verify existing neural and RSN tests stay green
- **T1** Check run log progress
- **T1** Summarize full JSON results for report
- **T1** Get remaining exact figures and check git status
- **T1** Quick sensitivity check with repaired lexicon keys
- **T1** Add repaired-key sensitivity to measurement tool
- **T1** Rerun full measurement with repaired-keys sensitivity
- … et 2 autres

## 4. Mesures et résultats marquants

- **T1** `work/ocr/rpm/tesseract-ocr-traineddata-fra-4.1.0%2Bgit.20240801.8741641-3.1.noarch.rpm`
- **T1** `work/ocr/rpm/tesseract-ocr-traineddata-eng-4.1.0%2Bgit.20240801.8741641-3.1.noarch.rpm`
- **T1** `work/ocr/rpm/tesseract-ocr-traineddata-osd-4.1.0%2Bgit.20240801.8741641-3.1.noarch.rpm`
- **T1** `# les mêmes conditions. Le réglage a été choisi POUR que le WER bouge (de 4,5 %`
- **T1** `# propre à 14,2 % dégradé sur A_RES_80_10-fr p2) : un contrôle qui ne bouge pas ne`
- **T1** `[still running after 60000ms; moved to background job bash-1394]`
- **T1** `reports/rapport-cloture-sessions.md:42:| `aeafe951` | **D — les données (8 `.PDF`)** | 04/11 15:33 (`3e736901`) | fiche liée, compteurs **623→624**, ligne D close « 8 `.PDF` OCRisés, 4 documents, 49 p`
- **T1** `reports/rapport-i10d-concurrence.md:77:`COMMANDE_INCONNUE`, **aucune exception**, `threads_restants = 0`, latences p50 6,875 ms · p95`
- **T1** `reports/rapport-langues-maitres.md:78:| permutation des libellés entre concepts, items forts | **12 / 275** restants (**4,4 %**) |`
- **T1** `| tronçons 8 Ko | **573** |`
- **T1** `4. **Splits** : hash salé du chemin (`graine=1`) — 5 % val, 5 % test ; les mêmes règles que les autres corpus.`
- **T1** `- **8 Ko** : `verifie_contamination.py --taille-troncon 8192` — **542** fenêtres en train, **2** en val, **2** en test, **0** duplication entre splits. Le contrôle des **lignes exactes** trouve **5 li`
- **T1** `- `reports/ocr-pdf-cegep-contamination.json` — le contrôle 8 Ko et évaluations.`
- **T1** `> intra-train (**24/26** fenêtres, une fenêtre de **8 188 o exacte**). Le contrôle **8 Ko exact est`
- **T1** `> écartés ; 8 Ko 0, 500 o 0, val/test anciens intacts.`
- **T1** `Le contrôle **8 Ko entre splits** donne **0 doublon** (train 546 tronçons ; val 4/0 ; test 2/0) —`
- **T1** `est retrouvée (**1 doublon, 25 %**). Le « 8 Ko 0 » est donc vrai… et pourtant le corpus n'est pas`
- **T1** `## 2. La fuite que le 8 Ko ne voit pas`
- **T1** `majuscule) : les deux textes diffèrent légèrement, donc aucune fenêtre de 8 Ko n'est identique —`
- **T1** `> **en-têtes de formulaires** répétés (Cisco), pas des fenêtres de 8 Ko. Ne pas le lire comme une`
- **T1** `> fuite ; l'unité du dépôt pour le texte intégral est la fenêtre de 8 Ko, et le contrôle de`
- **T1** `- **8 Ko : 0** (train 543 tronçons ; val 2/0 ; test 2/0 ; recouvrement éval vide) ;`
- **T1** `- **Contrôle négatif du 8 Ko** : fenêtre de 8 192 o de val injectée dans une copie du train →`
- **T1** `**1 doublon trouvé** (25 % des tronçons de val). Le 0 du corpus n'est pas un 0 de complaisance.`
- **T1** `> val** avec **18/20 fenêtres de 500 o** déjà dans le train (17 001 o contigus ; 8 Ko exact 0 mais`
- **T1** `649682       02:21 grep -l -m1 Dictionnaire étymologique\|Mandarin Grammar\|deeaafa809ddb293 work/n2d/portes-debut.txt work/n2d/commit-msg.txt work/n2d/portes-fin.txt work/ocr/scans-restants.txt work/`
- **T1** `"split": "hash salé du chemin : 5% val, 5% test",`
- **T1** `blocages ['aucun blocage total : la mesure est possible sur les termes OCR de la campagne (186 fra, 76 uniques) et sur les textes OCR bruts CEGEP/par-doc', 'pour un protocole strictement identique sur`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : dup 03_DOC.txt == 01_DOC.txt dup 04_Choquette c. Chagnon.txt == 02_Choquette c. Chagnon.txt dup 08_Assurance pour stagiaires.txt == 07_Assurance pour stagiaires-B2344-11403.txt [stderr] Traceback (mos

