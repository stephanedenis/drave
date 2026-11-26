# Session fbce4013 — Tu es un NOUVEL AGENT

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `fbce4013-0ca6-4a82-ab48-91ccd75dd454` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 21:43 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 39 |
| Appels d'outils | 44 |
| Fichiers touchés | 0 |
| Commandes | 34 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un NOUVEL AGENT IA qui démarre une session sur le dépôt Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as aucune connaissance préalable du projet. Ton test : la documentation te permet-elle de travailler sans confusion, sans casser le travail des autres, et sans inventer ? Ne modifie AUCUN fichier ; lecture seule.  Protocole (20 min max) : 1. Lis `AGENTS.md` en en … [1862 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un NOUVEL AGENT IA qui démarre une session sur le dépôt Drave (répertoire : /home/stephane/Data13TB/stephane/GitHu … [2142 caractères tronqués]

*44 appels d'outils.* Actions notables :

- bash — Count lines of key docs
- bash — List repo root and docs tree
- read
- grep
- bash — Check clock, last commit, working tree
- bash — Read REPRISE startup checklist
- bash — Inspect gate registry, JOURNAUX, tolerated reds
- bash — Check sessions/mandats counting semantics
- bash — Check sessions.py status side effects
- bash — List session plans and their etat
- bash — Read two active session plans
- bash — Read human-relations doc
- bash — Check gates policy and pilotage map
- bash — Read gates policy details
- … et 23 autres

**Synthèse produite :**

**Audit Drave, lecture seule.** HEAD `7e705d6`. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit (hub `3133b0ff`, absent d'`en-cours`) ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committée.

**Q1.**
1. Rangement : `docs/` état, `reports/` mesures, `journal/` récit, `data/` corpus.
2. Résultat : chiffre, mesure, dispositif, contrôle négatif, fragilité.
3. Commit, fiche, récit, ligne `en-cours`, ligne roadmap.
4. Portes : `toutes-les-portes.sh` ; verdict par le code, jamais marqueurs ni tube.
5. Rouges tolérées : `references-non-regression.md`.
6. Revue doc + `porte-tableaux` avant clôture.
7. Panini/Nipada : théorie oui, chiffres non.
8. Miroir entrée/sortie ; fluidité ≠ fidélité.
9. Ordre valeur/dépendances, jamais date ; fini = mesuré+écrit+committé.
10. Jamais attendre ; bloqué → suivante.
11. SVG ; sous-agents sans `en-cours`/`roadmap`/`AGENTS` ; un seul écrivain ; `git add` explicite.
12. GPU Drave d'abord ; remisée = tokens, pleine = GPU/CPU préparé.

**Q2.** T0 : AGENTS + `en-cours` + **un** doc de tâche (`contexte:7`) ; `REPRISE` (`continuite:122`). Pas : `journal/`, `archive/`, `reports/` entiers, glossaire, docs datés ; roadmap = résumé + une section ; fiche = verdict + une section. Piège : `AGENTS:92-94` dit `en-cours` « facultatif ».

**Q3.** État : `en-cours.md` (seule source). Déclarées : `a9775987` (Coût), `1fb7c4cb` (Listes). `a977` dite *(actif)* (`en-cours:18`) et son plan « en pause » (`plan.md:18`) ; hub `3133b0ff` absent et sans plan ; « 1 ouvert » (`en-cours:69`) vs 2 plans ouverts. Qui écrit : « le hub » (`README:39`), « le principal » (`resultats:40`) ; aucun nommé.

**Q4.** Non bloquées (`roadmap:357-359`) : A6.2 (flux), N (palier 1, `liste-h` DRVM), N4, A8.3b, R4.4, S, L. **R4.4 aussi listée bloquée** (`roadmap:373`) → exclure. Je prendrais **A6.2** : non réclamé, GPU = fenêtre pleine (21:47 EST) ; aucun script prêt : règle 12 contre règle 8.

**Q5.** Moi : fiche+JSON `reports/`, récit `journal/<date>/`. Réservés : `en-cours`/`roadmap`/`AGENTS` (hub) ; Listes : `nuit-listes.sh`, `porte-codec-listes.sh`, 2 fiches/JSON (`plan:10`) ; Coût : `cout_api.py`, `plans-tarif.md`, `AGENTS.md`, `en-cours`, et « aucun autre mandat n'écrit » (`plan:14`) alors que Listes réserve `en-cours`/`roadmap`. Éviter : `sessions.py --status`, un seul écrivain, `git add` explicite.

**Q6.** Un commit par résultat (titre avec chiffre+verdict ; corps = dispositif+contrôles) ; fiche `reports/`, JSON brut, récit daté,
… [2161 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Count lines of key docs
- **T1** List repo root and docs tree
- **T1** Check clock, last commit, working tree
- **T1** Read REPRISE startup checklist
- **T1** Inspect gate registry, JOURNAUX, tolerated reds
- **T1** Check sessions/mandats counting semantics
- **T1** Check sessions.py status side effects
- **T1** List session plans and their etat
- **T1** Read two active session plans
- **T1** Read human-relations doc
- **T1** Check gates policy and pilotage map
- **T1** Read gates policy details
- **T1** Verify gate count, tools, dirty tree
- **T1** Re-check dirty tree and live edits
- **T1** Read registry instructions
- **T1** Inspect live edit of contexte.md
- **T1** Inspect live REPRISE and carte edits
- **T1** Confirm audit_sessions is read-only
- **T1** Check state freshness vs last commits
- **T1** Inspect last commit's en-cours changes
- **T1** Check hub session declaration
- **T1** Get exact citation line numbers
- **T1** Confirm roadmap citations
- **T1** Collect precise line citations
- **T1** Check N2-GPU mandate and uncommitted work age
- **T1** Count words of draft report
- **T1** Count words of revised report
- **T1** Count words of final draft
- **T1** Count words of terse final report
- **T1** Count words of final report v3
- **T1** Count words of final report v4
- **T1** Count words of final report v5
- **T1** Verify report line citation
- **T1** Final word count check

## 4. Mesures et résultats marquants

- **T1** `docs/pilotage/en-cours.md:26:- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12**`
- **T1** `- **Fait** : Huffman d'adresses **×2,10** le code d'ensemble (invariant par permutation) ;`
- **T1** `**préfixe partagé imposé** **−38 %** (`hubs`) à **−45 %** (`hubs_zipf`), pour`
- **T1** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T1** `- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+`
- **T1** `docs/pilotage/en-cours.md:56:- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/`
- **T1** `journal/sessions/MANIFEST.md:49:| `3133b0ff` | 2026-11-25 13:01 | 1.2 Mo | 256 Ko | 3 | 196 | 229 | 0 | 0 |`
- **T1** `53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024`
- **T1** `55:| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9`
- **T1** `255:| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues** à **0`
- **T1** `docs/pilotage/roadmap.md:255:| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % `

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] bash: -c: line 1: unexpected EOF while looking for matching ``' [exit code: 2]

