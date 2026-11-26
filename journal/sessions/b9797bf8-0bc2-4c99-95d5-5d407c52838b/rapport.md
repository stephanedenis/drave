# Session b9797bf8 — Tu es un DÉVELOPPEUR qui

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b9797bf8-0bc2-4c99-95d5-5d407c52838b` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:04 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 23 |
| Appels d'outils | 34 |
| Fichiers touchés | 0 |
| Commandes | 30 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premier audit avait relevé 5 frictions ; les docs ont été corrigés. Vérifie UNIQUEMENT ces 5 points, en 5 à 8 minutes, sans modifier aucun fichier.  1. **A6.2 prenable ?** Compare `docs/pilotage/roadmap.md` (A6.2, ordre du jour), `docs/pilotage/en-cours.md` (ligne A, prochaine action), `docs/p … [1627 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premier audit  … [1907 caractères tronqués]

*34 appels d'outils.* Actions notables :

- bash — List pilotage and produit directories
- bash — Count lines of key docs
- bash — Run backlog verifier
- read
- bash — Locate A6.2 mentions
- bash — Read roadmap sections around A6.2
- bash — Grep frontier and free mentions in dependances
- bash — Read dependances header and section 2
- bash — Read dependances sections 5 and 6
- bash — Read index backlog table and A2.6/N3
- bash — Read dependances table header rows
- bash — Find hooks command references
- bash — Find first contribution path mentions
- bash — Find hook install docs outside journal
- … et 18 autres

**Synthèse produite :**

⏵ Rédaction du verdict final, lecture seule respectée

**1. A6.2 prenable — corrigé.** Statut unique « partiel », sans blocage : `A6.2-moe-local.md:3` « Statut : partiel … Bloqué par : aucun » ; `backlog/index.md:86` « partiel | P0 | — » ; `en-cours.md:82` ligne ouverte A6.2, prochaine action « le flux » ; `roadmap.md:71` « 1. A — A6.2 : le flux ». Oui, A6.2 se lit comme libre. Réserve : la ligne A d'`en-cours` cite A3.4/A5.4 dans « bloquant » (autres lignes) et `dependances.md:68` garde « le blocage est la résidence mono-GPU 16 Go, relevé le 06/11 ».

**2. Frontière — corrigé (frontière) ; §2 périmée.** `verifie_backlog.py` : « fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3 » ; « frontière (3) : A6.2, N2, N4 ». Même compte que `dependances.md:48` « La frontière fait 3 items », §5 (A6.2/N2/N4) et `en-cours.md:87` « 37 fiches, 43 arêtes, 3 à la frontière ». A2.6 et N3 exclus : §5 « A2.6 et N3 sont mesurés ». Mais §2 diverge : A2.6 y est « partiel » (fiche/index : « mesurée ») et A6.2 « libre » avec la phrase 16 Go ; `--tables` imprime A2.6 « mesurée », A6.2 « partiel / — ».

**3. Quickstart — corrigé.** `demarrage.md:72` « ## 3. Les commandes (sorties d'un clone sans sous-module) » ; note :74-78 « clone public » vs « dépôt de développement » ; :118 « Clone sans tools/structures : F1 81,88 %, attachement 88,70 % ; le dépôt de développement rend F1 79,02 %, attachement 99,58 % ». Les deux jeux sont explicites (aussi :94 pour `rôle=agent`).

**4. Hooks — corrigé.** `bash tools/installe_hooks.sh` figure à `demarrage.md:61`, § 2 bis « Contribuer (dépôt de développement) », étape 1 ; `README.md:294` y renvoie. Absent de REPRISE §1, mais le point d'entrée existe.

**5. Première contribution — partiel.** Le chemin est `demarrage.md:56-70` § 2 bis : hooks → lire AGENTS/en-cours/un doc → `verifie_backlog.py` → 4 vérifications + commit (≈5 lignes). Mais README n'a qu'un lien d'une ligne (:294), pas l'encadré de 6 lignes prévu ; le chemin ne donne pas la commande du dépôt de développement (sous-modules) et ne nomme aucune première tâche (« choisir une ligne non bloquée »). Ni tout à fait unique, ni exécutable de bout en bout.

**Note : 8/10 « prêt à contribuer ».** 4/5 corrigés. Les 2 plus fragiles : **(1)** le chemin première contribution (partiel, hors README, sans clone dev ni tâche nommée) ; **(2)** `dependances.md` §2, table manuelle périmée qui réintroduit les contradictions A2.6/A6.2 que §5 et les fiches ont corrigées.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List pilotage and produit directories
- **T1** Count lines of key docs
- **T1** Run backlog verifier
- **T1** Locate A6.2 mentions
- **T1** Read roadmap sections around A6.2
- **T1** Grep frontier and free mentions in dependances
- **T1** Read dependances header and section 2
- **T1** Read dependances sections 5 and 6
- **T1** Read index backlog table and A2.6/N3
- **T1** Read dependances table header rows
- **T1** Find hooks command references
- **T1** Find first contribution path mentions
- **T1** Find hook install docs outside journal
- **T1** Grep quickstart labels and contribution path
- **T1** Read README start section
- **T1** Grep hooks in entry points
- **T1** Locate audit frictions in parent digest
- **T1** Read REPRISE entry point
- **T1** Inspect fiche metadata and verifier table logic
- **T1** Read verifier frontier and tables logic
- **T1** Read A2.6 and N3 fiche headers
- **T1** Recent commits touching corrected docs
- **T1** Print generated A table for comparison
- **T1** Inspect correction commit diff
- **T1** Inspect REPRISE and dependances corrections
- **T1** Confirm working tree untouched
- **T1** Confirm exact citations
- **T1** Check concurrent edits to state docs
- **T1** Read parent verification of corrections
- **T1** Final check for contribution path elsewhere

## 4. Mesures et résultats marquants

- **T1** `docs/pilotage/roadmap.md:50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos`
- **T1** `docs/pilotage/roadmap.md:100:[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus `
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** `
- **T1** `| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309`
- **T1** `| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81`
- **T1** `[A1–A8] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[A2.6] lasts 2 days and is 100% complete and is colored in #2e7d32`
- **T1** `[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `[B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e`
- **T1** `[B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a`
- **T1** `[R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a`
- **T1** `[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00`
- **T1** `[N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `[N2] lasts 4 days and is 100% complete and is colored in #2e7d32`
- **T1** `[N4] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `docs/produit/demarrage.md:77:> pour `evaluer` F1 **79,02 %** / attachement **99,58 %** (voir [`README.md`](README.md) § 3.1`
- **T1** `docs/produit/demarrage.md:118:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.`
- **T1** `docs/produit/demarrage.md:129:SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)`
- **T1** `docs/produit/demarrage.md:130:  tête      F1 90.83 %  (P 96.11 % / R 86.10 %)`
- **T1** `docs/produit/demarrage.md:131:  vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture`
- **T1** `docs/produit/demarrage.md:132:BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %`
- **T1** `docs/produit/demarrage.md:140:`CONTRÔLE NÉGATIF` est le garde-fou : une cible au hasard trouve **1,67 %**, l'attachement`
- **T1** `README.md:37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `README.md:38:Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T1** `README.md:206:Sur le gold de 612 phrases : POS **86,25 %**, segmentation F1 **0,79**, attachement **99,58 %**.`
- **T1** `qui boucle) ; **A2.6** (bande des experts 7,0 Go/s, tête Q8_0 dans la règle) ; **P1** (la dispersion GPU`
- **T1** `29,37 G év/s bat la projection FPGA de 19,3 G). Les **chiffres, les contrôles et les négatifs**`
- **T1** `— y compris le seuil de distillation 9,23–9,96 M, le meilleur écart 4,40 % (31,63 M / 610 ex.), la fenêtre 610/20 à 500 pas et le négatif 910/30 — sont dans`
- **T1** `835:78: | **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier `
- **T1** `2404:**État au 15/11 (nuit).** Semaine 2 close ; tag `semaine-2-2026-11-20` sur `73edb3dd` ; [rapport](../../reports/rapport-semaine-2.md). **État au 14/11 07 h 10.** B13 : **POS 86,25 %**, **F1 0,790`
- **T1** `3529:Q4. Mesuré : 94 portes, 91/3 au 25/11 (en-cours.md:68) ; A2.6 clos ; POS 86,25 % (95,75 % avec --tagger), F1 0,7902, attachement 238/239 (README.md:36-37) ; N2 2,4759/2,4373 ; 398 langues 0,9687.`
- **T1** `3535:Q7. (1) ~22 % : seuil où les listes battent le dense ; au-dessus, le dense gagne — la niche du moteur (README.md:93-96). (2) 86,25 % / 95,75 % POS, F1 0,7902, attachement 238/239 : la qualité du `
- **T1** `3614:**Q4.** **Mesuré** : 94 portes, 91/3 au 25/11 (`en-cours.md:68`) ; A2.6 clos ; POS 86,25 % (95,75 % avec `--tagger`), F1 0,7902, attachement 238/239 (`README.md:36-37`) ; N2 2,4759/2,4373 ; 398 l`
- **T1** `3620:**Q7.** (1) **~22 %** : seuil où les listes battent le dense ; au-dessus, le dense gagne — la niche du moteur (`README.md:93-96`). (2) **86,25 % / 95,75 %** POS, F1 **0,7902**, attachement **238/`
- **T1** `5156:  tête      F1 90.29 %  (P 92.61 % / R 88.08 %)`
- **T1** `5157:  vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture`
- **T1** `5158:BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 79.06 % · attachement 99.46 %`
- **T1** `5428:**Q1 — Le projet.** Drave est une vision de l'IA centrée sur les **flots de données** : les activations sont des faits regroupés en listes valuées poussées vers leurs lecteurs, pour un coût propo`
- **T1** `5443:**Q4 — Première tâche.** **N4 — consigne courte**, sous-tâche « construire le jeu tenu à l'écart + le harnais d'évaluation » avant le SFT. C'est le seul item de la frontière calculée qui ne soit `
- **T1** `5668:SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)`
- **T1** `5669:  tête      F1 90.83 %  (P 96.11 % / R 86.10 %)`
- **T1** `5670:  vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture`
- **T1** `5671:BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %`
- **T1** `61924ddc8 GROS MODÈLES SPIKE — LE NORD 1,088B TOURNE (PPL 458, ZONES 23,6 %, 33 Ko/JETON), LE 618M FAIT 266, LE 140M 415 ; LE SPIKEGPT 216M RESTE LE MEILLEUR (201) ET LE 7B N'A PAS DE POIDS`
- **T1** `a4af2a5ee JOURNAL — SPIKEGPT-216M : 10,3 % DE SPIKES, 2 841 PAR JETON, 3 456 o DE FRAME, PPL 201 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRIX`
- **T1** `278c1b804 SPIKEGPT-216M — LE PRÉENTRAÎNÉ SPIKE TOURNE SUR CPU : 10,3 % DE SPIKES, 2 841 IMPULSIONS ET 3,5 Ko PAR JETON, PPL 201 SUR WIKITEXT2 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRI`
- **T1** `7690c5f9f README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `+**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.`
- **T1** `-[N2] lasts 4 days and is 100% complete and is colored in #2e7d32`
- **T1** `+[N2] lasts 4 days and is 80% complete and is colored in #b26a00`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ./tools/tests/documents/corpus/code/continuite.md:138:Le hook `pre-commit` (`tools/installe_hooks.sh`) refuse un fait sans `en-cours` ; `--head` et `porte-etat.sh` signalent un état en retard. ./tools

