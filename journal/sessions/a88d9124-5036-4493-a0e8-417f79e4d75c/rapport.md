# Session a88d9124 — Lancer une instance Drave autonome sans internet

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a88d9124-5036-4493-a0e8-417f79e4d75c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 14:10 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 10 |
| Appels d'outils | 26 |
| Fichiers touchés | 0 |
| Commandes | 18 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — lance une instance de drave autonome (sans internet) avec une interface chat en web

## 2. Déroulé, étape par étape

### Tour 1 — lance une instance de drave autonome (sans internet) avec une interface chat en web

*26 appels d'outils.* Actions notables :

- bash — List repository root and docs directory
- grep
- bash — List tools, src, product docs, work directories
- read
- bash — List interfaces, views, agent-local, models
- bash — Locate local GGUF models and llama-server binary
- bash — Inspect usage doc and local harness header
- job_kill
- bash — Check git status, recent commits, current state
- bash — Inspect current web UI files
- bash — Inspect chat CLI and local harness arguments
- bash — Check offline work directory and search chat UI references
- bash — Inspect local chat scripts
- bash — Search docs and tools for local chat references
- … et 7 autres

**Synthèse produite :**

⏵ Vérification des processus, de l'UI existante et des scripts hors-ligne disponibles

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List repository root and docs directory
- **T1** List tools, src, product docs, work directories
- **T1** List interfaces, views, agent-local, models
- **T1** Locate local GGUF models and llama-server binary
- **T1** Inspect usage doc and local harness header
- **T1** Check git status, recent commits, current state
- **T1** Inspect current web UI files
- **T1** Inspect chat CLI and local harness arguments
- **T1** Check offline work directory and search chat UI references
- **T1** Inspect local chat scripts
- **T1** Search docs and tools for local chat references
- **T1** Check running servers, ports, GPU state
- **T1** Find chat/web/UI related files outside venv
- **T1** Find HTML files and inspect structures server
- **T1** Check model, llama-server, offline work directory
- **T1** Inspect agent-local scripts and config
- **T1** Review offline reports for interface plans
- **T1** Inspect local harness internals

## 4. Mesures et résultats marquants

- **T1** `[still running after 60000ms; moved to background job bash-4]`
- **T1** `94c952a7a MODÈLE FR-RSN — LOGIQUE FLOUE CPU, DOCUMENTS COMPLETS fr→RSN→fr : RSN valide 4/4, COMPLET EXACT 4/4 (chrF 100), SANS STRUCTURE 85,93 (signature 0/4), SÉMANTIQUE 18,63 (atomes 1,000, lignes 4`
- **T1** `ee25e87eb T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en lang`
- **T1** `41c741d9c BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/72 sur 2 graines, 0 code cible, resumer 0/6) ;`
- **T1** `0113cfb9f PASSE 115 + FIX INTERLINGUA/N3-COURT — 115 portes : 111 vertes, 2 tolérées (indice 876 s, melange 108 s), 2 transitoires corrigées et rejouées vertes : interlingua (filtre blocs de code mark`
- **T1** `d45925fea R31 COPIE/LECTURE CIBLÉE — 508 exemples directs (127 docs × 4, train 1 389, 0 collision) : seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux graines, 0 code cible, resumer contenu 0/6 →`
- **T1** `2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; crit`
- **T1** `41f217729 N1 24K — plateau/négatif sur l'exact réel : reel 16/61 F1 0,5366 (vs 19/61 seed1 16k, moyenne 18,5), nature 48/300 F1 0,4673, externe 55/500 F1 0,4124 (parse 498/500), gabarits 196/192 sur 2`
- **T1** `- **Ce qu'elle fait** : **F0 ✅** RSN valide 4/4, complet exact 4/4 (chrF 100), sonde style 81,25 % (p 0,005) ; **F1b ✅** fr-rsn/1 sémantique **40,82** (nu 18,63), 4/4 exacts, hash du corps inchangé, 1`
- **T1** `- **Modèle fr-RSN (F1b) — fait 21/12** : fr-rsn/1 sémantique **40,82** (nu 18,63) ; 4/4 RSN valides, 4/4 complets exacts, 4/4 lignes, atomes 1,000, sonde style 81,25 % (p 0,005), portabilité EN ([F1b]`
- **T1** `| dernière passe complète | **21/12 04 h 10 → 06 h 16** : 115 portes, 112 vertes, 2 tolérées (`indice`, `melange`), 1 transitoire (`n3-court`, CV 25 %) corrigée/rejouée verte → 113/2 effectif | `work/`
- **T1** `| **N — le natif** | DRVM, N3, N6.6f, N6.7 clos, N4 règles couvertes ; N1 20× **8k 2 graines (16/61, 14/61) + 16k 2 graines (19/61 F1 0,5358 ; 18/61 F1 0,560 ; nature 48/45 ; externe 51/53 ; gabarits `
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R21/R22/R31 prototypes ; R4.1–R4.3 ; R31 ablation neg seule 2 graines : 8/24, 72/72, 0 code ; 112 o format 6/6 contenu 0/6 ; **+57 docs : 9/24+9/24, 0 code`
- **T1** `| **F — fr-RSN** | **F0 ✅** + **F1b ✅** fr-rsn/1 (ponctuation/morphosyntaxe fermée) : sémantique **40,82** vs nu 18,63, complet exact 4/4, sonde style 81,25 % (p 0,005), portabilité EN ; JSON 18–30× s`
- **T1** `- **N1/N2** : N1 16k répliqué 2 graines (reel 18,5/61, F1 0,548 ; nature 48/45 ; externe 51/53 ; gabarits ≥95 %) ; 24k lr5e-6 positif partiel (reel 16,5/61) ; 50 % exact loin ; N2 large 40k val 2,7087`
- **T1** `- **T — traduction RSN** : T0/T1 faits (T1 négatif : 15,87 vs 23,33, 0/30 ; allemand 1,61 préd./par, 31,45 % vides) → restent : « simple », élargissement du corpus, Qwen local, modules T2 ([roadmap T]`
- **T1** `textarea { width: 100%; font-family: ui-monospace, monospace; padding: .5rem; box-sizing: border-box; }`
- **T1** `POURQUOI. Le banc de la Phase C a montré que **Qwen2.5-3B-Instruct** fait **23/24** à 123 tok/s`
- **T1** `reports/rapport-rag-local.md:101:`chat-local --bibliotheque` (3 B, 126 tok/s) → `verify`/`compose` (la RSN). Ce qui manque n'est plus`
- **T1** `# NUMA : +47 % de décodage quand les experts sont en RAM (mesuré).`
- **T1** `- **Chiffre** : porte 3 s ; 30B unshare santé 5 s/réponse OK ; harnais+0.6B/30B unshare 2 étapes trace `a9201caa…` ; banc 30B 11/12 (21,8 s), 0.6B 4/12 (25,3 s), oracle 12/12, vide 0/12 ; N1 16k 2 gra`
- **T1** `- **Ce qui pourrait le rendre faux / limites** : le harnais utilise un **Qwen3 local** (béquille) et non le modèle natif Drave ; 12 tâches courtes (8 synthétiques, 2 Drave, 2 réelles), une graine déte`
- **T1** `- **Prochaine action** : R31 supervision de lecture + refus conditionné (codes hors gist) et curriculum/checkpoints ; N2 40k/curriculum + vérifier `test ≤ val` ; N1 lr/contrastif ou 24k pour viser 50 `
- **T1** `- **Chiffre** : 30B **11/12 (91,7 %, 21,8 s)** ; 0.6B **4/12 (33,3 %, 25,3 s CPU)** ; oracle **12/12 (0,12 s)** ; vide **0/12 (0,05 s)** ; 30B réussit les 10 tâches synthétiques sauf `editer_ajout`, e`
- **T1** `- **Ce qui pourrait le rendre faux** : 8 tâches synthétiques + 2 tâches réelles seulement, une seule graine déterministe (température 0), pas de corpus réel long ; oracle = plomberie, pas un modèle ; `

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ls: cannot access '/home/stephane/Data13TB/stephane/GitHub/modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf': No such file or directory -rwxr-xr-x. 1 stephane stephane 20088 25 sep 08:43 /home/stephane/Da

