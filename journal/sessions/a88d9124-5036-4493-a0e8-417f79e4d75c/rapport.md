# Session a88d9124 — Lancer une instance Drave autonome sans internet

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `a88d9124-5036-4493-a0e8-417f79e4d75c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 14:10 |
| Durée | 1.3 h |
| Tours | 2 |
| Messages | 46 |
| Appels d'outils | 86 |
| Fichiers touchés | 2 |
| Commandes | 75 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — lance une instance de drave autonome (sans internet) avec une interface chat en web

**Tour 2** — ajoute /home/stephane/Data13TB/stephane/GitHub/emails/ comme sandbox

## 2. Déroulé, étape par étape

### Tour 1 — lance une instance de drave autonome (sans internet) avec une interface chat en web

*69 appels d'outils.* Actions notables :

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
- … et 49 autres

**Synthèse produite :**

⏵ Instance Drave autonome et chat web lancés sur 127.0.0.1:8780

L'instance tourne :

- **Interface chat web** : http://127.0.0.1:8780
- **Modèle local** : `qwen3-30b-a3b-Q4_K_M.gguf` via `llama-server` sur `127.0.0.1:8000`
- **Backend autonome** : `tools/harnais_local.py` (outils sandboxés : lire, chercher, lister, écrire, remplacer, retrouver, inspecter DRVM)
- **Sandbox** : `work/chat-web/sandbox`
- **Processus** : PID `33294` (fichier `work/chat-web/launch.pid`), log `work/chat-web/server.log`

Vérifications effectuées :
- requête réelle « Lis note.md… » → `La clé est bleue.` en 1,2 s avec trace de l'outil `lire` ;
- conversation, liste de fichiers, recherche et consultation d'historique fonctionnelles ;
- test sous `unshare -rn` : réseau externe bloqué (`Network is unreachable`), 15 tests verts ;
- CSP `default-src 'self'`, aucune ressource externe, clés API et proxys retirés de l'environnement ;
- `revue_documentation.py` et `porte-tableaux.sh` verts.

Fichiers ajoutés/modifiés : `tools/chat_web.py`, `tools/tests/test_chat_web.py`, callback d'événements et port fixe dans `tools/harnais_local.py`, section « Chat web local hors-ligne » dans `docs/produit/hors-ligne.md`. Rien n'a été commité.

Pour arrêter l'instance et son modèle : `kill -TERM $(cat work/chat-web/launch.pid)`

### Tour 2 — ajoute /home/stephane/Data13TB/stephane/GitHub/emails/ comme sandbox

*17 appels d'outils.* Actions notables :

- bash — Inspect emails directory and current instance state
- bash — Check emails directory details and git status
- bash — Inspect emails repository layout and extensions
- bash — Check email file sizes, types, and docs
- bash — Inspect emails git metadata and workspace file
- bash — Inspect emails copilotage docs and helper scripts
- bash — Measure file counts and inspect inbox layout
- bash — Find scripts in emails repo and git attributes
- bash — Inspect email file sizes and LFS pointer status
- bash — Check git-lfs and total email bytes
- bash — Benchmark lister and chercher on emails directory
- bash — Benchmark retrouver on emails directory
- bash — Check tests expectations for lister/chercher/retrouver
- bash — Benchmark worst-case search with no matches
- … et 3 autres

**Synthèse produite :**

⏵ Sandbox basculée vers le dépôt emails et instance redémarrée

Fait :

- **Sandbox** : `/home/stephane/Data13TB/stephane/GitHub/emails`
- **Instance** : relancée sur http://127.0.0.1:8780 (PID `109849`, log `work/chat-web/server.log`)
- **Modèle** : toujours `qwen3-30b-a3b-Q4_K_M.gguf` sur `127.0.0.1:8000`
- **Lancement** : avec `--sans-amorcer`, donc aucun fichier d'exemple n'a été ajouté dans le dépôt emails

Vérifié : l'agent lit bien `copilotage/README.md` dans la nouvelle sandbox (`git status` du dépôt emails inchangé, hors `emails.code-workspace` préexistant).

À savoir : le dépôt contient ~166 000 fichiers `.eml` (dont beaucoup de pointeurs Git LFS) pour 9,8 Go ; les recherches globales type `retrouver` ou `lister` à la racine sont lentes. Mieux vaut cibler un sous-dossier (`Inbox`, `Achats`, `copilotage`, etc.).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `tools/chat_web.py` | 1 | 0 |
| `tools/tests/test_chat_web.py` | 1 | 0 |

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
- **T1** Read harness execution loop and CLI
- **T1** Check GPU usage, memory, llama-server version
- **T1** Inspect offline demo and port script
- **T1** Find harness usages and tests
- **T1** Inspect prior 30B harness logs and args
- **T1** Inspect harness benchmark configuration
- **T1** Inspect sandbox and unshare availability
- **T1** Check tests referencing static UI files
- **T1** Check roadmap for offline/chat web entries
- **T1** Inspect agent-local benchmark and project config
- **T1** Check DSH CLI and autonomous work launcher
- **T1** Search for DSH web usage and running processes
- **T1** Check DSH web options and profile directory
- **T1** Check running servers and candidate files
- **T1** Inspect DSH local and web profiles
- **T1** Find agent-local documentation and reports
- **T1** Inspect existing DSH web process
- **T1** Show harness lines for targeted edits
- **T1** Verify candidate ports are free
- **T1** Add optional event callback to harness and test
- **T1** Apply harness callback patch and verify tests
- **T1** Fix and run new chat web tests
- … et 35 autres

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
- **T1** `0.07.645.595 I slot print_timing: id  3 | task 0 | prompt eval time =     328.12 ms /   419 tokens (    0.78 ms per token,  1276.99 tokens per second)`
- **T1** `0.07.645.601 I slot print_timing: id  3 | task 0 |        eval time =     414.01 ms /    19 tokens (   21.79 ms per token,    45.89 tokens per second)`
- **T1** `0.07.645.603 I slot print_timing: id  3 | task 0 |       total time =     742.13 ms /   438 tokens`
- **T1** `0.08.045.180 I slot print_timing: id  3 | task 20 | prompt eval time =     105.26 ms /    57 tokens (    1.85 ms per token,   541.53 tokens per second)`
- **T1** `0.08.045.192 I slot print_timing: id  3 | task 20 |        eval time =     278.14 ms /    13 tokens (   21.40 ms per token,    46.74 tokens per second)`
- **T1** `0.08.045.227 I slot print_timing: id  3 | task 20 |       total time =     383.40 ms /    70 tokens`
- **T1** `0.08.588.393 I slot print_timing: id  3 | task 34 | prompt eval time =      76.65 ms /    23 tokens (    3.33 ms per token,   300.05 tokens per second)`
- **T1** `0.08.588.401 I slot print_timing: id  3 | task 34 |        eval time =     450.55 ms /    24 tokens (   18.77 ms per token,    53.27 tokens per second)`
- **T1** `0.08.588.403 I slot print_timing: id  3 | task 34 |       total time =     527.20 ms /    47 tokens`
- **T1** `0.09.106.210 I slot print_timing: id  3 | task 59 | prompt eval time =     109.19 ms /    57 tokens (    1.92 ms per token,   522.02 tokens per second)`
- **T1** `0.09.106.218 I slot print_timing: id  3 | task 59 |        eval time =     390.65 ms /    19 tokens (   20.56 ms per token,    48.64 tokens per second)`
- **T1** `0.06.693.746 I slot print_timing: id  3 | task 0 | prompt eval time =     122.93 ms /    14 tokens (    8.78 ms per token,   113.89 tokens per second)`
- **T1** `0.06.693.754 I slot print_timing: id  3 | task 0 |        eval time =      52.22 ms /     2 tokens (   26.11 ms per token,    38.30 tokens per second)`
- **T1** `0.06.693.756 I slot print_timing: id  3 | task 0 |       total time =     175.14 ms /    16 tokens`
- **T1** `docs/pilotage/roadmap.md:27:1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) con`
- **T1** `docs/pilotage/backlog/I10-interfaces.md:4:> **Ligne de roadmap** : I0.5 · **Résultat** : [`rapport-i10-interfaces.md`](../../../reports/rapport-i10-interfaces.md) — parité console/API 12/12, refus 4/4`
- **T1** `27:1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) conclut **non mature** pour `
- **T1** `28-2. **F — fr-RSN (nouvelle ligne 21/12)** : modèle linguistique **fr-RSN** en logique floue **CPU**, sans n-gramme : analyse de **documents complets** `fr→RSN` (structure et style universels flous +`
- **T1** `30-4. **A5.4 — reporté (décision humaine 19/12)** : acquis horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2, P2-lite/M2/M2b ; **ne pas attendre le lien 40G** (NIC/AOC/optique, intervention matéri`
- **T1** `31-5. **Qualité N/R** : N1 20× **8k 2 graines** (16/61 F1 0,5225 ; 14/61 F1 0,5165) ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), nature 48/45, externe 51/53,`
- **T1** `{"nom": "calcul", "prompt": "Combien font 17 × 23 ? Réponds par le nombre.",`
- **T1** `[still running after 60000ms; moved to background job bash-30]`
- **T1** `0.16.989.852 I slot print_timing: id  0 | task 0 | prompt eval time =    1184.72 ms /   416 tokens (    2.85 ms per token,   351.14 tokens per second)`
- **T1** `0.16.989.860 I slot print_timing: id  0 | task 0 |        eval time =     330.25 ms /    19 tokens (   17.38 ms per token,    57.53 tokens per second)`
- **T1** `0.16.989.863 I slot print_timing: id  0 | task 0 |       total time =    1514.97 ms /   435 tokens`
- **T1** `0.17.332.137 I slot print_timing: id  0 | task 20 | prompt eval time =     101.08 ms /    57 tokens (    1.77 ms per token,   563.89 tokens per second)`
- **T1** `0.17.332.153 I slot print_timing: id  0 | task 20 |        eval time =     223.37 ms /    13 tokens (   17.18 ms per token,    58.20 tokens per second)`
- **T1** `0.17.332.155 I slot print_timing: id  0 | task 20 |       total time =     324.45 ms /    70 tokens`
- **T1** `curl: (7) Failed to connect to 127.0.0.1:21053 after 0 ms: Could not connect to server`
- **T2** `8377210 /home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAALzsNhtT881OvdrvngPRiJrCgAAAEAAAAHGn4b+zMVxHrdkFbW0npqsBAAAAAA==@videotron.ca.eml`
- **T2** `8377210 /home/stephane/Data13TB/stephane/GitHub/emails/Achats/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAALzsNhtT881OvdrvngPRiJrCgAAAEAAAAHGn4b+zMVxHrdkFbW0npqsBAAAAAA==@videotron.ca.eml`
- **T2** `--- fichiers <1Mo`
- **T2** `--- fichiers <1Mo (octets)`
- **T2** `--- fichiers >=1Mo`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAADGXG3Srwb1LilQoLwWnMKgBAAAAAA==@pghavocats.com-1.eml 132`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAADGXG3Srwb1LilQoLwWnMKgBAAAAAA==@pghavocats.com-2.eml 132`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAADGXG3Srwb1LilQoLwWnMKgBAAAAAA==@pghavocats.com.eml 132`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAAJMJkZczd8VCpIRn7To49zoBAAAAAA==@pghavocats.com-1.eml 129`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAAJMJkZczd8VCpIRn7To49zoBAAAAAA==@pghavocats.com.eml 129`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAAPJGwtbQmDFJmax1UP74UsoBAAAAAA==@pghavocats.com-1.eml 129`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAEAmxyRmx2NFnzg%2frNVAIJnigAAAEAAAAPJGwtbQmDFJmax1UP74UsoBAAAAAA==@pghavocats.com.eml 129`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAGwf6198rChJgNByYFCo%2fRnCgAAAEAAAAA+l88R5AiRMspf1fNkJW5YBAAAAAA==@code6.ca.eml 129`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAHnb3Cc6Uh5LqKaC3K1Lf8PCgAAAEAAAAATnkeBS4z9Hl3VUutw22u4BAAAAAA==@adeleinc.com.eml 131`
- **T2** `/home/stephane/Data13TB/stephane/GitHub/emails/Inbox/cur/%21%26%21AAAAAAAAAAAYAAAAAAAAAHnb3Cc6Uh5LqKaC3K1Lf8PCgAAAEAAAAB3DDzGQnqxNn3u1hpwEMdcBAAAAAA==@adeleinc.com.eml 130`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ls: cannot access '/home/stephane/Data13TB/stephane/GitHub/modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf': No such file or directory -rwxr-xr-x. 1 stephane stephane 20088 25 sep 08:43 /home/stephane/Da

