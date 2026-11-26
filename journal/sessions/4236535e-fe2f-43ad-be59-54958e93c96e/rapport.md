# Session 4236535e — Tu es un DÉVELOPPEUR qui

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4236535e-fe2f-43ad-be59-54958e93c96e` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:16 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 17 |
| Appels d'outils | 25 |
| Fichiers touchés | 0 |
| Commandes | 24 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier contrôle, 3 à 5 minutes, lecture seule, aucun fichier modifié. Vérifie 4 points et réponds **corrigé / partiel / non** avec fichier + citation courte :  1. **A6.2** : les statuts de `docs/pilotage/roadmap.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/backlog/index.md`, `docs/pilotage/b … [1330 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier contrôle, … [1610 caractères tronqués]

*25 appels d'outils.* Actions notables :

- bash — Check git status and recent commits
- bash — Run backlog verifier
- bash — Grep A6.2 occurrences in pilotage docs
- bash — Read dependances sections 2 and 5
- bash — Grep frontier wording in en-cours and index
- bash — Read demarrage section 2 bis
- bash — Inspect hooks installer and gitmodules
- bash — Grep entry pages for A6.2 and hooks
- bash — Read backlog index intro and en-cours table
- bash — Read dependances intro and A6.2 sheet
- bash — Grep clone and contribution mentions
- bash — Check claim wording and roadmap gantt A6.2
- bash — Read REPRISE.md and sizes
- bash — Grep counts and frontier in index/roadmap/docs README
- … et 11 autres

**Synthèse produite :**

⏵ Verdict final, lecture seule, aucun fichier modifié

**1. A6.2 — corrigé.** Localement cohérent : fiche `A6.2-moe-local.md` « Statut : partiel · … · Bloqué par : aucun » ; `dependances.md` §2 « A6.2 | partiel | — | — (le MoE 18,56 Go tourne ; le flux manque) » ; `index.md` « partiel | P0 | — » ; `roadmap.md` « il manque le flux » ; `en-cours.md` « A6.2 | A3.4 (Colab) ; A5.4 | A6.2 : le flux ». Aucune occurrence locale de « bloqué par aucun MoE ».

**2. Frontière — corrigé.** `verifie_backlog.py` sort « frontière (3) : A6.2, N2, N4 ». `dependances.md` §2 : « La frontière fait 3 items » ; §5 : « Trois items » et les trois mêmes ; `en-cours.md` : « 3 à la frontière ». `backlog/index.md` ne chiffre pas la frontière, mais ses lignes concordent (A6.2 P0 ; N2/N4 P1). 37 fiches / 43 arêtes concordent aussi.

**3. Première contribution — partiel.** Les pièces existent dans l'arbre local : `demarrage.md` §2 bis, `tools/installe_hooks.sh` exécutable, « Première tâche possible aujourd'hui : A6.2 — le flux ». Mais le clone documenté ne les rend pas : HEAD public `06c912f` (22/11), branche locale `s/v7` « ahead 134 », et `git show 06c912f:docs/produit/demarrage.md` ne contient aucun « 2 bis » ; la fiche publique dit « bloquée · P3 … aucun MoE local dans 16 Go de VRAM ». De plus, `--recurse-submodules` bute sur `.gitmodules` : `url = /home/stephane/.../drave-structures`, chemin non portable.

**4. Contradiction restante — oui.** Dans `roadmap.md`, le Gantt déclare `[N4] starts at [N2]'s end`, alors que la fiche N4 dit « Dépend de : — · Plafonné par : N2 », `dependances.md` §5 « aucune arête dure ; N2 est un plafond » et `en-cours.md` « N2, N4 | aucun ». N4 est donc à la fois libre et posté après N2.

**Note : 7/10 prêt à contribuer.** Le contenu local est cohérent et la frontière exacte ; ce qui bloque, c'est la publication et le sous-module en chemin absolu.

**Seul point restant :** pousser `s/v7` (134 commits) pour que le clone public porte réellement le §2 bis et l'A6.2 « partiel » ; corriger le Gantt N4 au passage.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check git status and recent commits
- **T1** Run backlog verifier
- **T1** Grep A6.2 occurrences in pilotage docs
- **T1** Read dependances sections 2 and 5
- **T1** Grep frontier wording in en-cours and index
- **T1** Read demarrage section 2 bis
- **T1** Inspect hooks installer and gitmodules
- **T1** Grep entry pages for A6.2 and hooks
- **T1** Read backlog index intro and en-cours table
- **T1** Read dependances intro and A6.2 sheet
- **T1** Grep clone and contribution mentions
- **T1** Check claim wording and roadmap gantt A6.2
- **T1** Read REPRISE.md and sizes
- **T1** Grep counts and frontier in index/roadmap/docs README
- **T1** Compare N4 dependency claims
- **T1** Check local submodule path and public remote access
- **T1** Read README submodule and demarrage clone notes
- **T1** Check branch sync and tracked files
- **T1** Validate scripts and local submodule URL
- **T1** Grep all MoE mentions
- **T1** List branches and remote refs
- **T1** Inspect public commit contents
- **T1** Compare public entry pages for A6.2
- **T1** Confirm quotes for final answer

## 4. Mesures et résultats marquants

- **T1** `bb9e36dbd DOCS — VERDICT DES PORTES LISIBLE (awk '$1 ~ /^porte-/ && $2', LE RÉSUMÉ N'EST PLUS UNE FAUSSE PORTE), GANTT N2 À 80 %, COMPTEURS DE FAMILLES ET DE DOCUMENTS SANS CHIFFRE PÉRIMÉ`
- **T1** `docs/pilotage/roadmap.md:50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos`
- **T1** `docs/pilotage/roadmap.md:99:[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `85-> pour `evaluer` F1 **79,02 %** / attachement **99,58 %** (voir [`README.md`](README.md) § 3.1`
- **T1** `docs/produit/demarrage.md:126:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.`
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
- **T1** `[N2] lasts 4 days and is 80% complete and is colored in #b26a00`
- **T1** `[N4] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `- **sérialiser les gros lecteurs de disque** (deux lecteurs de 63 Go en parallèle : 8,6 Mo/s) ;`
- **T1** `l'Instruct et diffèrent de **1,5 à 2,5 %** de celles du base ; une différence f32 ne peut pas`
- **T1** ``--test m20` n'était pas un test — la fuite valait **×8** sur la perplexité, et trois énoncés`
- **T1** `docs/pilotage/roadmap.md:53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (`
- **T1** `docs/pilotage/roadmap.md:55:| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écr`
- **T1** `docs/pilotage/roadmap.md:111:[N2] lasts 4 days and is 80% complete and is colored in #b26a00`
- **T1** `docs/pilotage/roadmap.md:112:[N4] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `docs/pilotage/roadmap.md:206:   jeu **contaminé à 32,8 %** — voir [N2.d](../../reports/rapport-n2-budget.md)) ; **N2.h3** montre que le`
- **T1** `Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.`
- **T1** `| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ | aucune — PPL **3,465** avec [pont](../theorie/glossaire/entrees/pont.md) (**4,080** sans) ; têtes **57,6 / 61,6 / 62`
- **T1** `30:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règl`
- **T1** `285:| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/ent`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : backup/pre-scrub-20261101-133055   master   s/close * s/v7   remotes/origin/HEAD -> origin/master   remotes/origin/master   remotes/origin/s/close   remotes/origin/s/v7 --- refs publiques --- 06c912f6

