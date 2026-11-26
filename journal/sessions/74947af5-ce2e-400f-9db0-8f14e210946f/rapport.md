# Session 74947af5 — Tu es un DÉVELOPPEUR qui

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `74947af5-ce2e-400f-9db0-8f14e210946f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 22:36 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 31 |
| Appels d'outils | 42 |
| Fichiers touchés | 0 |
| Commandes | 32 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone neuf `/tmp/drave-clone-check2` (ne lis pas /home/stephane/... ni l'arbre de travail principal). Aucune connaissance préalable. 5 à 7 minutes, lecture seule (tu peux exécuter les commandes produit et les vérificateurs), ne modifie aucun fichier.  Fais le parcours réel : 1. Lis `README.md` puis `docs/produit/demarrage.md` … [1217 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone neuf `/tmp/drave-clone-check2` (ne lis pa … [1497 caractères tronqués]

*42 appels d'outils.* Actions notables :

- bash — Check clone directory structure
- bash — Count lines of target docs
- read
- bash — Run analyser command
- bash — Run evaluer command
- bash — Run documentation review
- bash — Run tables gate
- bash — Run backlog verifier
- bash — Check git state and submodules
- bash — Inspect tools, hooks installation
- bash — Read tolerated regressions references
- bash — Count gates, read hook and backlog dir
- bash — Search backlog for N2 and A6.2
- bash — Read N2 and A6.2 fiches headers
- … et 21 autres

**Synthèse produite :**

⏵ Rapport final du parcours dans le clone

**Où en est le projet (25/11, nuit close)** : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec `tools/structures`), natif en cours (N2), 94 portes, 91 vertes (2 rouges tolérées, `sessions` de circonstance). Sur ce clone : `revue_documentation.py`, `porte-tableaux.sh` (2028 fichiers, 5372 liens), `verifie_backlog.py`, `analyser` et `evaluer` sortent 0.

**Première tâche non bloquée** : **A6.2 — le flux** (P0, partiel, non réclamée, fiche `A6.2-moe-local.md`, « Bloqué par : aucun »). `verifie_backlog.py` : « frontière (3) : A6.2, N2, N4 » ; la roadmap la met en tête.

**Contribuer** : `bash tools/installe_hooks.sh` (pre-commit versionné : un fait sans ligne d'état est refusé, journal archivé), lire `AGENTS.md` + `en-cours` + un doc de tâche, vérifier avec `revue_documentation.py`, `porte-tableaux.sh`, `taille_documents.py`, `verifie_en_cours.py`, puis `git add` explicite fichier par fichier ; `en-cours` ≤ 2 000 mots, roadmap à jour.

**Sans sous-module** : les 5 commandes passent (code 0), mais le produit se dégrade (`rôle=objet` au lieu de `rôle=agent` ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, `porte-produit.sh` échoue : **6 contrôles rouges sur 18** (tests `rôle=agent`, `alternative`, exemples de doc).

**Contradictions** :
1. N2 : roadmap « **clos** : N2 (la fenêtre) » vs `backlog/index.md` « N2 … en cours » et frontière N2.
2. README : « porte-produit.sh (10 contrôles, ~2 min) » ; le script en exécute **18**, prend ~4-5 min et sort rouge ici.
3. README : « toutes les portes (~1 h) » vs `REPRISE.md` « la passe dure des heures (≈5 h) ».
4. `demarrage.md` §1 : commande `git clone --recurse-submodules` puis « Le clone ne télécharge **pas** les sous-modules » ; et « leurs URLs sont locales » alors que `.gitmodules` donne docwatch en https GitHub.
5. `en-cours.md` « Mis à jour : 2026-11-25, 13 h 15 » vs dernier commit 22 h 32 ; « le clone public ne porte pas les docs du 25/11 » contredit le commit de tête « UN CLONE PUBLIC PASSE LA REVUE ».
6. README « attachement 238/239 (couverture 99,58 %) » vs exécution sans structures « exact 88.70 % · couverture 93.72 % » (écart expliqué seulement au §3 du quickstart).

**Note : 7/10.** Point restant : documenter le mode sans sous-module de `porte-produit.sh` (6 rouges attendues, 18 contrôles, ~4 min) — sinon le premier contributeur croit le dépôt cassé.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Check clone directory structure
- **T1** Count lines of target docs
- **T1** Run analyser command
- **T1** Run evaluer command
- **T1** Run documentation review
- **T1** Run tables gate
- **T1** Run backlog verifier
- **T1** Check git state and submodules
- **T1** Inspect tools, hooks installation
- **T1** Read tolerated regressions references
- **T1** Count gates, read hook and backlog dir
- **T1** Search backlog for N2 and A6.2
- **T1** Read N2 and A6.2 fiches headers
- **T1** Check hook tools and JOURNAUX variable
- **T1** Inspect product gate
- **T1** Count controls in product gate
- **T1** Run product gate
- **T1** Read continuity method
- **T1** Read REPRISE checklist
- **T1** Run hook and size verifiers
- **T1** Check sessions tool and work dir
- **T1** Check control count and README sections
- **T1** Inspect git remote and branch state
- **T1** Read product README section 3.3
- **T1** Inspect last commit contents
- **T1** Check product gate progress
- **T1** Read journal note on public clone
- **T1** Check if quickstart was modified and committed
- **T1** Inspect failing product logs
- **T1** Count words in draft report
- **T1** Confirm failure count and clean tree
- **T1** Count final report words

## 4. Mesures et résultats marquants

- **T1** `langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)`
- **T1** `POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)`
- **T1** `SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)`
- **T1** `tête      F1 90.83 %  (P 96.11 % / R 86.10 %)`
- **T1** `vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture`
- **T1** `BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %`
- **T1** `ATTACHEMENT exact 88.70 % · couverture 93.72 % · exact sur span 94.64 % · top-k 89.54 %`
- **T1** `tête      couverture 100.00 % · top-k 95.54 %`
- **T1** `PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %`
- **T1** `FRACTION SÉMANTIQUE 54.76 %`
- **T1** `CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)`
- **T1** `Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a`
- **T1** `refait le mètre : corpus dédupliqué (−22,2 % de texte), split par chunks, **0 % de fuite** ; la`
- **T1** `- **sérialiser les gros lecteurs de disque** (deux lecteurs de 63 Go en parallèle : 8,6 Mo/s) ;`
- **T1** `SYNTAGMES   F1 79.02 %  (P 78.60 % / R 79.44 %)`
- **T1** `tête      F1 90.29 %  (P 92.61 % / R 88.08 %)`
- **T1** `vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture`
- **T1** `ATTACHEMENT exact 99.58 % · couverture 99.58 % · exact sur span 100.00 % · top-k 98.74 %`
- **T1** `tête      couverture 100.00 % · top-k 99.16 %`
- **T1** `**Lecture.** `exact 99.58 %` est le **rendement** (238/239 cibles) ; `exact sur span 100.00 %` est`
- **T1** ``--gold` mesure le gold gelé 602 (F1 78,82 %, POS 86,25 %). La commande sort **0** : elle ne`
- **T1** `POS 94.51 % (fermé 98.30 %, ouvert 90.54 %) · SYNTAGMES F1 86.56 % (tête 95.27 %)`
- **T1** `ATTACHEMENT exact 98.86 % · couverture 98.86 % · top-k 98.86 % · PRAGMATIQUE acte 99.52 %`
- **T1** `CONTRÔLE NÉGATIF cible exacte tirée au hasard 2.27 % (graine 0, 88 cibles)`
- **T1** `POS 81.59 % (fermé 90.92 %, ouvert 73.25 %) · SYNTAGMES F1 74.75 % (tête 87.33 %)`
- **T1** `ATTACHEMENT exact 100.00 % · couverture 100.00 % · top-k 98.68 % · PRAGMATIQUE acte 99.75 %`
- **T1** `CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.99 % (graine 0, 151 cibles)`
- **T1** `POS (94,51 % contre 81,59 %) et en syntagmes (F1 86,56 % contre 74,75 %) ; l'attachement est`
- **T1** `POS         exactitude 86.25 %  (fermé 93.73 %, ou`

