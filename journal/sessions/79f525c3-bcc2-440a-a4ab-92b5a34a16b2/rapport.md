# Session 79f525c3 — Session bloquée par PID périmé

> **Journaux :** [le jour](../../2026-12-22/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `79f525c3-bcc2-440a-a4ab-92b5a34a16b2` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-22 19:01 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 40 |
| Appels d'outils | 99 |
| Fichiers touchés | 0 |
| Commandes | 98 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — une session est bloquée par un pid périmé (avant redémarrage)

## 2. Déroulé, étape par étape

### Tour 1 — une session est bloquée par un pid périmé (avant redémarrage)

*99 appels d'outils.* Actions notables :

- bash — List workspace root files
- bash — Find session, pid, or lock files
- bash — List DSH sessions and storages
- bash — Read sessions tool
- bash — Search current state for lock/pid info
- bash — Find pid and lock files in repo and home
- bash — Search tooling for pid-based locking
- bash — Read reprise and session lock report
- bash — Inspect Qtrinet DSH sessions and portes pid files
- bash — Read session gate and pid usage in scripts
- bash — Check running processes and boot time
- bash — Search tooling for process liveness checks
- bash — Inspect recent DSH session files and timestamps
- bash — Search journal and state for stale pid blockers
- … et 85 autres

**Synthèse produite :**

⏵ Session débloquée, vérification terminée

C'est corrigé. La session bloquée était `e1eabf79-aa01-49c7-9ae4-45ca1596b28a`, enregistrée comme montée par le PID `5578` dans `~/.dsh-tui/session-mounts.json` (l'ancien TUI, planté à 18:54 juste avant le redémarrage).

Après le reboot, le PID `5578` a été réutilisé par un thread du renderer Chrome (`Tgid 5410`), donc le test de vivacité `kill(pid, 0)` le croyait encore vivant et le TUI affichait « occupée par pid 5578 ».

J'ai retiré proprement cette entrée périmée du registre (sous le verrou du TUI, en conservant l'entrée du TUI courant PID `5727`), puis vérifié :

- `e1eabf79-…` → `free`
- `79f525c3-…` (session courante) → toujours détenue par `5727`
- le heartbeat suivant n'a pas réintroduit l'entrée.

Tu peux maintenant reprendre la session via `/resume` dans le TUI (ou `dsh --profile dsh-tui --resume e1eabf79-aa01-49c7-9ae4-45ca1596b28a`). Aucun processus n'a été tué. C'est le comportement connu de `dsh-tui` en cas de réutilisation de PID après redémarrage — si ça se reproduit, il suffit de retirer l'entrée morte de `session-mounts.json`.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List workspace root files
- **T1** Find session, pid, or lock files
- **T1** List DSH sessions and storages
- **T1** Read sessions tool
- **T1** Search current state for lock/pid info
- **T1** Find pid and lock files in repo and home
- **T1** Search tooling for pid-based locking
- **T1** Read reprise and session lock report
- **T1** Inspect Qtrinet DSH sessions and portes pid files
- **T1** Read session gate and pid usage in scripts
- **T1** Check running processes and boot time
- **T1** Search tooling for process liveness checks
- **T1** Inspect recent DSH session files and timestamps
- **T1** Search journal and state for stale pid blockers
- **T1** Inspect dsh launcher
- **T1** Inspect DSH workspace storage for locks
- **T1** Read current state and recent session plans
- **T1** Search DSH app code for session lock and pid
- **T1** Inspect DSH workspace storage structure
- **T1** Check lock file sizes and recent temp files
- **T1** Search repo for stale pid references
- **T1** Find pid usage in interactions and web chat
- **T1** Inspect chat-web and recently modified JSON files
- **T1** Inspect chat-web pid and server log
- **T1** Find tools dealing with stale locks or sessions
- **T1** Locate DSH profile packages
- **T1** Search DSH runtime for session locking logic
- **T1** Inspect DSH logs
- **T1** List DSH plugin packages
- **T1** Find session.lock implementation in DSH
- **T1** Inspect current DSH session metadata
- **T1** List loop, session, and server tools
- **T1** Read loop guard and pid references in Python tools
- **T1** Check continuity docs and chat web server
- **T1** Search DSH session controller for lock messages
- **T1** Search DSH packages for stale pid handling
- **T1** Read DSH session lease implementation
- **T1** Inspect all session plan states
- **T1** Read session monitor and report tools
- **T1** Search docs and reports for stale pid mentions
- … et 58 autres

## 4. Mesures et résultats marquants

- **T1** `tools/lora_pidgin_bbc.py:4:POURQUOI ✓✓. La mesure 92 a amélioré l'écriture (+1,2) avec un mélange **50 % pidgin / 25 % traduction / 25 %`
- **T1** `tools/lora_pidgin_mixte.py:5:traduction (oubli catastrophique) ✗✗. On mélange : **50 % de pidgin** (1 840 articles BBC + 39 pages de contes),`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md:1801:**Ce qui reste** : 10,4 Go/s utilisés sur les 28,7 Go/s mesurés → **2,8× avant d'être borné par la mémoire**. Et un renversement à`
- **T1** `journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:15896:**Ce qui reste** : 10,4 Go/s utilisés sur les 28,7 Go/s mesurés → **2,8× avant d'être borné par la mémoire**. Et un renversement à`
- **T1** `journal/sessions/8b6d46ab-6ad0-4648-92a8-0bec40a02526/digest.md:3333:À retenir du §7 : aucun design ne ferme 200 MHz ; les résultats de simulation « PASS » sont **déclarés** sans log (Questa bloqué pa`
- **T1** `journal/sessions/3d5618a0-4e3a-45bb-943d-a72c753fb7da/digest.md:2280:- `reports/bilan-multi-materiel.md:96` — « il est **8 % plus rapide** que le dense (15,8 contre 14,7 tok/s) » — contredit `reports/`
- **T1** `journal/sessions/fba448b3-e237-4eb3-b77d-fcbf7da1c93d/digest.md:780:- **send_message** `{"agent_id": "3d5618a0-4e3a-45bb-943d-a72c753fb7da", "message": "INVENTAIRE — partie 3/3 (sections C et D).\n\n#`
- **T1** `journal/sessions/d629d7d7-e122-4596-8757-f4264a2b15cf/digest.md:19412:Blocked: "Couverture bloquée à 19/20 : l'écriture du pidgin nigérian exige un corpus parallèle narratif moderne non religieux, épu`
- **T1** `journal/sessions/d629d7d7-e122-4596-8757-f4264a2b15cf/digest.md:20319:Blocked: "Couverture bloquée à 19/20 : l'écriture du pidgin nigérian exige un corpus d'HISTOIRES POUR ENFANTS pidgin-anglais, et l`
- **T1** `journal/sessions/fe3c05f0-834b-44f2-8739-501865d652c1/digest.md:19092:J'ai interrogé le processus des documents (`/proc/<pid>/io`) : il a lu **1,58 To** (`rchar`), écrit 2,3 Go, fait **113 millions d'`
- **T1** `journal/sessions/fe3c05f0-834b-44f2-8739-501865d652c1/rapport.md:2342:J'ai interrogé le processus des documents (`/proc/<pid>/io`) : il a lu **1,58 To** (`rchar`), écrit 2,3 Go, fait **113 millions d'`
- **T1** `**Mis à jour : 2026-12-21, 17 h 35 HNE (F9-ter : cache tables v2 invalidation code, total à chaud 4,11 s, ×22,3 ; 1 270 fiches / 1 760 JSON)**`
- **T1** `- **Ce qu'elle fait** : **T0/T1 faits** (T1 négatif 15,87 vs 23,33, 0/30) ; **T2 partiel fr/en via fr-RSN** : test T0 10 460 par., RSN 100 %, complet 100 %, sémantique FR 44,09 / EN 49,14 vs nu 17,52 `
- **T1** `- **Ce qu'elle fait** : **F0→F9-ter, F7-ter ✅** : structure **6 golds 100 %** (280/280, gold6 34/34) ; style 78,57 %/100 % ; sémantique FR **41,31** / EN 49,82 ; T2 fr/en 10 460 par. : FR **69,48 %**,`
- **T1** `- **Priorité T — traduction RSN/Gutenberg** : **T0 ✅**, **T1 ✅ négatif** (15,87 vs 23,33, 0/30) ; **T2 partiel fr/en via fr-RSN** : 10 460 par. test, RSN 100 %, FR couverture 67,74 %, sémantique FR 44`
- **T1** `- **Modèle fr-RSN (F8) — fait 21/12** : fermés exclus ; F1b **41,31** ; T2 FR **67,74 %**, sémantique 44,09, nu 17,52 ; codec **647 100 o** ; EN inchangé ([F8](../../reports/rapport-fr-rsn-fermes-fr.m`
- **T1** `./reports/bilan-multi-materiel.md:96:| « Le mode liste coûte 8 % face au dense » | **Périmée**, mais la correction qui suit l'était aussi : le « 8 % plus rapide que le dense (15,8 contre 14,7 tok/s) »`
- **T1** `[still running after 60000ms; moved to background job bash-21]`
- **T1** `produire : le modèle répétait « **the **the **the … » (90 % puis 98 % des mots)`
- **T1** `et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ;`
- **T1** `répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / mots du`
- **T1** `Signalement (⚠) si durée > 300 s OU répétition > 0,30 OU délai moyen > 2 000 ms.`
- **T1** `traceback. 100 % hors-ligne.`
- **T1** `f"rép. > {pct(seuils[1])} · délai moyen > 2 000 ms")`
- **T1** `reports/bilan-multi-materiel.md:96:| « Le mode liste coûte 8 % face au dense » | **Périmée**, mais la correction qui suit l'était aussi : le « 8 % plus rapide que le dense (15,8 contre 14,7 tok/s) » v`
- **T1** `reports/banc-rag-contenu.json:1601:     "passage": "En 2000, la durée de vie de la dette française était estimée à sept ans : c’est dire que l’amortissement total pourrait être accompli rapidement si `
- **T1** `reports/banc-rag-contenu.json:1616:   "ctx": "[1] catalogue/Thomas Flichy de la Neuville/L'endettement ou le crepuscule des peuples (5467)/L'endettement ou le crepuscule des peuples - Thomas Flichy de`
- **T1** `journal/2026-10-24/README.md:35:| 08:13 | `3c9665f1` | A1.5 — LA DECISION PAR COUCHE : la table (densites 20,1 a 56,3 %, croisement 22 %) et la verification — PPL identique (28,4015) entre le push et `
- **T1** `journal/2026-10-24/distribue.md:11:| 08:13 | `3c9665f1` | A1.5 — LA DECISION PAR COUCHE : la table (densites 20,1 a 56,3 %, croisement 22 %) et la verification — PPL identique (28,4015) entre le push `
- **T1** `| **A — le moteur** | bus, DRVM/DRVF, trace/rejeu, ordonnanceur opt-in, A1–A8 mesurés ; P0 DRVM/bloc fonctionnel + `Bloc`/garde + **profils `matriciel` et `natif` Rust** + **porte shell P1–P6** + **in`
- **T1** `| **N — le natif** | DRVM N0, `drave-n0` 11,47 M, N3 couvert, N1 classique défaut, **N1 neural 20× 16/61 F1 0,5225**, N6.6f preuve 42/42, N6.7 clos, N4 règles couvertes | **N1** second seed/16k ; **N2`
- **T1** `| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R1.2-1024 2,6256 ; R4.1–R4.3 ; R21/R22/R31 prototypes synthétiques ; R31 diagnostic fait | **R31** éval `max_octets` 112/variante gelée, ≥ 80 %/contrôles ;`
- **T1** `| **F — fr-RSN** | **F0 fait 21/12** : modèle fr→RSN→fr documentaire en logique floue CPU (structure/style universels + pack français, RSN v0 étendue en annotation, réalisation 4 modes, table hors ban`
- **T1** `1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) conclut **non mature** pour la `
- **T1** `2. **F — fr-RSN (nouvelle ligne 21/12)** : modèle linguistique **fr-RSN** en logique floue **CPU**, sans n-gramme : analyse de **documents complets** `fr→RSN` (structure et style universels flous + co`
- **T1** `4. **A5.4 — reporté (décision humaine 19/12)** : acquis horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2, P2-lite/M2/M2b ; **ne pas attendre le lien 40G** (NIC/AOC/optique, intervention matériell`
- **T1** `5. **Qualité N/R** : N1 20× **8k 2 graines** (16/61 F1 0,5225 ; 14/61 F1 0,5165) ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), nature 48/45, externe 51/53, ga`
- **T1** `docs/pilotage/roadmap.md:27:1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) con`
- **T1** `cb4e27694 FR-RSN F9-ter — CACHE TABLES V2 FIABLE : INVALIDATION AUTOMATIQUE PAR SHA-256 DU CODE, ÉCRITURE ATOMIQUE, TOTAL À CHAUD 4,11 s POUR 10 460 PARAGRAPHES (×22,3 vs 91,6 s FROID), ÉGALITÉ STRICT`
- **T1** `d69c85d5b FR-RSN F7-ter — MORPHOLOGIE FRANÇAISE ACTIVÉE DANS T2 FR SEULEMENT : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 ET T2 EN INCHANGÉS ; 2 TESTS ; 1 269 FI`
- **T1** `9a5eb655e FR-RSN F9-bis — CACHE DISQUE DES TABLES : 3,1–4,2 Ko, LECTURE < 1 ms, TABLES ÉQUIVALENTES ; TOTAL À CHAUD 4,12 s POUR 10 460 PARAGRAPHES (×22,5 vs 92,8 s SÉQUENTIEL FROID, ×7,9 vs 32,4 s PAR`
- **T1** `9c513dc27 FR-RSN F9 — RENDEMENT T2 PARALLÈLE : ÉVALUATION ×11,64–15,40 FR / ×12,06–15,45 EN SUR 40 THREADS (16–32 JOBS), ÉGALITÉ STRICTE DES MÉTRIQUES T2, TABLES 28,03 s RESTANTES (TOTAL À FROID 92,8 `
- **T1** `a29b2f5c7 FR-RSN F7-bis — MORPHOLOGIE FRANÇAISE RE-MESURÉE APRÈS F8 : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 → 41,21 ET HASH UDHR 1/4 → 0/4 → OPT-IN MAINTENU`
- **T1** `eadbda59a FR-RSN F8 — MOTS FERMÉS EXCLUS DU CONTENU FRANÇAIS : F1b SÉMANTIQUE 40,82 → 41,31, COUVERTURE UDHR 71,85 → 75,13 %, T2 FR COUVERTURE 57,28 → 67,74 %, NU 17,52, CODEC 647 100 o ; EN INCHANGÉ `
- **T1** `d365e079a FR-RSN F7 — MORPHOLOGIE FRANÇAISE OPT-IN : T2 FR COUVERTURE 57,28 → 58,68 %, SÉMANTIQUE 44,09 → 44,14 ; F1b SÉMANTIQUE 40,82 → 40,67 ET HASH UDHR PERDU (1/4 → 0/4) → NON ACTIVÉE PAR DÉFAUT ;`
- **T1** `7942ebb6e FR-RSN F5 — GOLD DE STYLE ÉLARGI MULTI-LABELS : 28 EXTRAITS, 7 DIMENSIONS, STRICT 78,57 %, ACCEPTABLE 100 %, TOP-2 100 %, p 0,001 ; 6 ERREURS STRICTES = CO-ACTIVATIONS ; MODÈLE INCHANGÉ ; 28`
- **T1** `21ab62471 FR-RSN F6 — DÉRIVATION MORPHOLOGIQUE ANGLAISE POS-GATÉE : F2 COUVERTURE 46,84 → 47,99 %, SÉMANTIQUE 49,73 → 49,82, NU 26,24, HASH 3/3 ; T2 EN COUVERTURE 43,14 → 43,58 %, SÉMANTIQUE 49,11 → 4`
- **T1** `1ab89b319 FR-RSN F1a-quater — TITRES/COUVERTURES/NUMÉRAUX : 6 GOLDS À 100 % (280/280 BLOCS), GOLD6 AVEUGLE 34/34, MACRO F1 1,000, p 0,001 ; STYLE 93,75 % ; BANCS SÉMANTIQUES/HASH/T2 INCHANGÉS, CODEC 6`
- **T1** `73145bbed FR-RSN F3/T2 — MODULES LANGUE T2 fr/en SUR LE TEST T0 : 10 460 PARAGRAPHES, RSN VALIDES 100 %, COMPLET EXACT 100 %, SÉMANTIQUE FR 44,09 / EN 49,11 vs NU 18,02 / 21,64 (+26,07 / +27,47), MIRO`
- **T1** `75bfa45d5 FR-RSN F4-bis — MORPHOLOGIE ANGLAISE PAR DÉFAUT : F2 SÉMANTIQUE 48,75 → 49,73 (+0,98), NU 25,03 → 26,11, COUVERTURE 38,76 → 46,84 %, HASH 3/3, TABLE 174 ENTRÉES ; RIDGE NON RETENU ; 24 TESTS`
- **T1** `route "GLM-5.3 : sigmoïde ×2,5" "$M/GLM-5.3-UD-IQ1_S/GLM-5.3-UD-IQ1_S-00001-of-00006.gguf" "sigmoïde"`
- **T1** `route "Kimi-K2.7 : sigmoïde ×2,827" "$M/Kimi-K2.7-Code-UD-IQ1_M/Kimi-K2.7-Code-UD-IQ1_M-00001-of-00008.gguf" "sigmoïde"`
- **T1** `# passée du RoPE simple (régime retardé du moteur) à YaRN ×16 sans mscale,`
- **T1** `# débit tombant de 11 ms à 81 s par token). 32 768 borne le pire cas sans`
- **T1** `/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/trajectory/motion.js:48:/** Ticks per half-breath of the `alive` verb (~600 ms in, 600 ms out). */`
- **T1** `/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/components/sidePanel/btw/BtwThreadScene.js:130:    return (_jsxs(Box, { flexDirection: "column", width: column`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : #!/usr/bin/env python3 """surveille_sessions.py — les fichiers qui bougent, rangés par session.  POURQUOI CET OUTIL. Tout le monde travaille sur le **même arbre** : deux sessions qui écrivent le même 
- **T1** : #!/bin/bash # Les portes du dépôt, en une commande. # # Un chiffre de référence qui dérive sans qu'on s'en aperçoive ne vaut rien : # chaque porte est comparée à la valeur ATTENDUE, et le script sort 
- **T1** : PID    PPID                  STARTED STAT CMD rc=1 -rw-------. 1 stephane stephane 322 22 déc 19:07 /home/stephane/.dsh-tui/session-mounts.json [exit code: 1]

