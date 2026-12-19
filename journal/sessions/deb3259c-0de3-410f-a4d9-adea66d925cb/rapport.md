# Session deb3259c — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `deb3259c-0de3-410f-a4d9-adea66d925cb` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 02:56 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 19 |
| Appels d'outils | 30 |
| Fichiers touchés | 0 |
| Commandes | 18 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre-16sections-seed2.json` par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de **R21 filtre classique 16 sections, graine 20261204 (2e graine)** à partir de `repo … [2136 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2416 caractères tronqués]

*30 appels d'outils.* Actions notables :

- bash — Check source files and line counts
- bash — Inspect JSON top-level structure
- read
- bash — Print JSON dispositif, resume, details keys
- bash — Inspect detail row schema per arm
- bash — Summarize per-arm detail fields
- bash — Compute citation counts, identities, wrong docs
- bash — Analyze truncation tokens and filtre_section errors
- bash — Compute citations and list wrong outputs
- bash — Analyze full arm correct/truncation and details vs summary
- bash — List prior R21 JSON reports and metadata
- bash — Compare outputs across seeds and section counts
- bash — Locate seed2 run logs and launcher
- bash — Check JSON mtime and git status
- … et 5 autres

**Synthèse produite :**

⏵ Vérification de la provenance de l'outil puis rédaction de la fiche seed2

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check source files and line counts
- **T1** Inspect JSON top-level structure
- **T1** Print JSON dispositif, resume, details keys
- **T1** Inspect detail row schema per arm
- **T1** Summarize per-arm detail fields
- **T1** Compute citation counts, identities, wrong docs
- **T1** Analyze truncation tokens and filtre_section errors
- **T1** Compute citations and list wrong outputs
- **T1** Analyze full arm correct/truncation and details vs summary
- **T1** List prior R21 JSON reports and metadata
- **T1** Compare outputs across seeds and section counts
- **T1** Locate seed2 run logs and launcher
- **T1** Check JSON mtime and git status
- **T1** Compute full comparison table and details
- **T1** Inspect seed1 filtre_section failure rows
- **T1** Check 12-section fiche references to seed2
- **T1** Verify detailed seed2 patterns
- **T1** Check tool git history and JSON integrity

## 4. Mesures et résultats marquants

- **T1** `-rwx--x--x. 1 stephane stephane  242 19 déc 00:23 lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `drwxr-xr-x. 1 stephane stephane  248 19 déc 02:29 n2-3mo`
- **T1** `1:# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées`
- **T1** `9:> **Comparaisons** : 16 sections ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) — `filtre` 93,3 % identique, `bm25_top3` 100 %, `full` 16,7 % (contre 13,3 %), troncature 3/`
- **T1** `202:6. **Une seule graine dans ce JSON** : la graine 20261204 donne `filtre` 83,3 % et `full` 6,7 %`
- **T1** `203:   (`r21-filtre-seed2.json`), soit un écart de 10 points sur `filtre`. Le 93,3 % n'est pas une`
- **T1** `2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (do`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module> TypeError: '<' not supported between instances of 'NoneType' and 'int' [exit code: 1]

