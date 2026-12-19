# Session deb3259c — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `deb3259c-0de3-410f-a4d9-adea66d925cb` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 02:56 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 24 |
| Appels d'outils | 35 |
| Fichiers touchés | 1 |
| Commandes | 20 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre-16sections-seed2.json` par script python ciblé. CPU uniquement.  OBJECTIF : écrire la fiche de résultat de **R21 filtre classique 16 sections, graine 20261204 (2e graine)** à partir de `repo … [2136 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2416 caractères tronqués]

*35 appels d'outils.* Actions notables :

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
- … et 10 autres

**Synthèse produite :**

⏵ Fiche R21 16 sections graine 20261204 rédigée, vérifiée et transmise au parent
1. fait — R21 filtre 16 sections graine 20261204 : filtre 83,3 % (25/30), bm25_top3 96,7 % (29/30), full 16,7 % (5/30), 20/30 tronqués ; moyenne deux graines filtre 88,3 %, bm25_top3 98,3 %, full 16,7 % stable.
2. fichiers — créé reports/rapport-r21-filtre-16sections-seed2.md ; sources reports/r21-filtre-16sections-seed2.json, work/nuit-1218/prereg-r21-filtre-16s-seed2.md, reports/rapport-r21-filtre-16sections.md, reports/rapport-r21-filtre.md.
3. mesure — python3 JSON resume vs details recalculés : {'filtre': 25, 'filtre_section': 25, 'bm25': 25, 'bm25_top3': 29, 'full': 5, 'closed_book': 0}, full tronqué 20, instrument 30/30 ; rc=0, fin 2026-12-19 02:53:54 EST.
4. contrôle négatif — closed_book 0/30, 30/30 refus, 0 code inventé ; full 21/30 codes inventés, 4/30 abstentions non comptées par refus ; filtre_section 5/30 sans code.
5. ce qui pourrait le rendre faux — troncature non étiquetée (20/30 full), date JSON codée en dur 2026-12-04, métriques sous-chaîne/regex (refus rate 4 abstentions, citation_2 deviné), filtre=bm25 identiques 30/30, 2 graines n=30.
6. limites — 32 sections OOM non mesuré, documents synthétiques, un modèle 3B bf16 greedy 64, une entité/question/lexique fixés à la main, autres graines/corpus/modèles non testés.
7. prochaine action — acter R2.1 deux graines à 16 sections ; ajouter drapeau tronque, compteur d'abstentions et étiquette de section ; séparer filtre de bm25 ; 32 sections avec budget VRAM tenant.
8. diff d'état — R2.1 filtre 16 sections graine 20261204 mesuré : filtre 83,3 %, bm25_top3 96,7 %, full 16,7 %, 20/30 tronqués ; deux graines : filtre 88,3 %, bm25_top3 98,3 %, full 16,7 % stable ; fiche reports/rapport-r21-filtre-16sections-seed2.md ; prochaine action : instrumentation tronque/abstentions et 32 sections borné.
9. commit — aucun (ni git add).
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `reports/rapport-r21-filtre-16sections-seed2.md` | 1 | 1 |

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
- **T1** Validate fiche header, metrics, and workspace state
- **T1** Final verification of counts and workspace state

## 4. Mesures et résultats marquants

- **T1** `-rwx--x--x. 1 stephane stephane  242 19 déc 00:23 lancer_n1_seed3_48k_apres_3mo.sh`
- **T1** `drwxr-xr-x. 1 stephane stephane  248 19 déc 02:29 n2-3mo`
- **T1** `1:# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées`
- **T1** `9:> **Comparaisons** : 16 sections ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) — `filtre` 93,3 % identique, `bm25_top3` 100 %, `full` 16,7 % (contre 13,3 %), troncature 3/`
- **T1** `202:6. **Une seule graine dans ce JSON** : la graine 20261204 donne `filtre` 83,3 % et `full` 6,7 %`
- **T1** `203:   (`r21-filtre-seed2.json`), soit un écart de 10 points sur `filtre`. Le 93,3 % n'est pas une`
- **T1** `2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (do`
- **T1** `1 # R2.1 — R21 filtre classique, 16 sections, graine 20261204 : filtre 83,3 %, bm25_top3 96,`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module> TypeError: '<' not supported between instances of 'NoneType' and 'int' [exit code: 1]

