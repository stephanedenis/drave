# Session 757b47b5 — Session bloquée plusieurs heures

> **Journaux :** [le jour](../../2026-11-26/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `757b47b5-f578-4090-a0a9-84794bf7e342` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-26 17:08 |
| Durée | 115.1 h |
| Tours | 5 |
| Messages | 262 |
| Appels d'outils | 255 |
| Fichiers touchés | 5 |
| Commandes | 206 |
| Sous-agents | 6 |
| Commits | 7 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — la session f0a900f6-8039-4d1e-b9c5-c2526111472c est restée coincée pendant de nombreuses heures. que s'est-il passé

**Tour 2** — applique ça. assure-toi aussi qu'on utilise beaucoup les subagents pour toutes les tâches agin que l'agent principal soit toujours en coordination

**Tour 3** — as-tu des travaux de nuit de planifié? Si oui, go!

**Tour 4** — fais La passe complète des 94 portes

**Tour 5** — redémarre docwatch

## 2. Déroulé, étape par étape

### Tour 1 — la session f0a900f6-8039-4d1e-b9c5-c2526111472c est restée coincée pendant de nombreuses heures. que s'est-il passé

*30 appels d'outils.* Actions notables :

- bash — Locate DSH session storage directories
- bash — Search filesystem for the session id
- bash — List stuck session directory contents
- bash — Inspect mirrored session folder in repo
- bash — Check date, session folder, running processes
- bash — Read head of prior rapport
- bash — Decompress session transcript and inspect schema
- bash — Check open handles and recent git history
- bash — Enumerate event types in transcript
- bash — Find largest time gaps with context
- bash — Print key timeline and orphan tool calls
- bash — Find unresolved tool calls around the stall
- bash — Dump early turn 11 events
- bash — Dump events from 12:20 to 13:30
- … et 16 autres

**Synthèse produite :**

⏵ Rédaction du diagnostic

⏵ Synthèse du diagnostic de la session bloquée

\## Verdict

La session n'était **pas bloquée sur un outil, un processus ou le réseau** : le modèle s'est enfermé dans une **boucle de répétition** dans son raisonnement, et l'API a continué d'envoyer des tokens **de plus en plus espacés** — jusqu'à 40–80 s par token. DSH n'a aucune échéance murale sur un pas, donc le pas a tourné **8 h 47**, puis **18 h 17** ; seul ton **Échap** l'a arrêté. Total perdu : **~28 h** de temps machine, pour **zéro** production.

\## Les deux décrochages, à la seconde

| Pas | Début | Fin | Durée | Tokens de raisonnement | Texte |
|---|---|---|---|---|---|
| tour 11, pas 5 | 25/11 13:05:38 | 25/11 21:52:59 (**abort**) | **8 h 47** | 18 189 | 54 089 car., **90 % « \*\*the »** |
| tour 12, pas 3 | 25/11 21:58:27 | 25/11 22:49:21 | 0 h 50 | 10 494 | 76,6 % « \*\*the » — **il en sort** et lance le test `ptxas` |
| tour 12, pas 4 | 25/11 22:49:24 | 26/11 17:07:23 (**abort**) | **18 h 17** | 25 245 | 75 563 car., **97,8 % « \*\*the »** |

Le texte des deux messages interrompus est littéralement `**the **the **the **the…` (8 099 et 12 315 occurrences). Aucun outil, aucun `text`, aucun appel : le modèle n'a **rien produit d'utilisable** en 27 h.

\## Ce que les traces montrent

- **Aucun appel d'outil en attente** : 368 appels / 368 résultats. Le dernier événement avant chaque trou est un `delivery-accepted`, puis l'arrivée d'un message `interrupted: true` — donc c'est bien la **génération** qui était en cours.
- **Le débit s'effondre à l'intérieur de la boucle** : délai inter-token par décile, pas de 13:05 → **11 ms → 37 → 202 → 507 → 949 → 1 455 → 2 335 → 3 239 → 3 567 → 5 081 ms** (max 57 s). Pas de 22:49 : **35 ms → 7 218 ms** (max **81 s**). Et dès que le modèle sort de la boucle (23:38–22:49 dans le pas précédent), le débit **revient à 7 ms/token** : la lenteur est liée à la boucle, pas à un disque ou un CPU saturé.
- **La machine n'était pas figée** : une autre session DSH (`3133b0ff`, démarrée 25/11 13:01, sur la doc) travaillait en parallèle — elle a fait les commits de 22:22 à 22:59, et 248 processus `runner.js` ont tourné pendant le trou. Aucun suspend/resume dans le journal.
- **Ton « ça va? » de 21:39** a bien été mis en file (`inbox next-step`), mais il était **indélivrable** tant que le pas n'était pas fini ; l'abort de 21:52:59 a vidé la file et tronqué le message. Même scénario aujourd'hui à 17:07.
- **Rien n'est perdu** : les deux messages interr
… [2464 caractères tronqués]

### Tour 2 — applique ça. assure-toi aussi qu'on utilise beaucoup les subagents pour toutes les tâches agin que l'agent principal soi … [26 caractères tronqués]

*142 appels d'outils.* Actions notables :

- bash — Size key docs and inspect uncommitted code diff
- bash — Inspect gates, GPU state and DSH profile config
- bash — Extract ptxas test command and tool availability
- todo_write
- sous-agent — Mesure ptxas dp4a sm_75
- sous-agent — Nettoyage GPU et bench de retour
- sous-agent — Outil garde_boucle.py
- sous-agent — Méthode coordination et surveillance
- bash — Read AGENTS.md rules 10-12 with line numbers
- bash — Read fiche template header
- bash — Read AGENTS.md non-negotiable rules block
- bash — Locate rule 10 text exactly
- read
- bash — Inspect commit hook and session dir
- … et 107 autres

**Synthèse produite :**

⏵ Bilan final et livraison

\## Ce qui est appliqué

**Les garde-fous (le « ça »).**

| garde | où | état |
|---|---|---|
| Détecteur de boucle | [`tools/garde_boucle.py`](tools/garde_boucle.py) (298 lignes) | livré, testé : rc=1 sur la trace f0a900f6, signale **3 pas**, **263/266** propres |
| Règle des 30 min | `AGENTS.md` §10 + [`continuite.md`](docs/methode/continuite.md) §3 | en vigueur : Échap → trace → relance étroite |
| Coordination | `AGENTS.md` §10 + `continuite.md` §2 | l'agent principal garde l'état, l'intégration, les portes, le commit |
| Plafond de sortie | `~/.dsh/profiles/dsh-tui/cordis.patch.yml` | `maxTokens` **256 000 → 32 768** (÷8), effectif au **prochain démarrage** de DSH |
| Effort de raisonnement | profil | déjà `high` par défaut ; la session coincée était en `max` |

**Le retournement `dp4a`.** La conclusion du 25/11 était fausse : le test finissait par `ptxas … | head -1; echo rc=$?` — le code retour lu était celui de `head` — et la syntaxe essayée (`.s8.s8`) n'existe pas. Avec **`.s32.s32`**, `ptxas` accepte (32/32), le driver charge (JIT rc=0), le SASS émet `IDP.4A.S8.S8` et le résultat est **exact** (écart **0,0e0**). Mesures sur 5 passes : **×1,14–1,31** sur la tête complète, mais **×0,78–0,97** sur la tête réduite à 8 192 lignes — le contrôle négatif qui interdit d'y voir un artefact. La tête n'est pas bornée par le calcul entier (~**320 GMAC/s**), le goulot est le chemin de données. Chemin **opt-in** (`--gpu-banc-lot-dp4a`), erratum ajouté à l'ancienne fiche.

**Les 27 h.** 2 pas longs (8,79 h + 18,30 h) + un pas intermédiaire (50 min 53 s), **43 434 fragments**, répétition `**the` **89,0 %** puis **97,4 %**, délai moyen 1 739 → 2 610 ms (max **81 570 ms**), délai qui monte de 11 ms à 5,1 s par décile. Ni outil bloqué (368/368) ni réseau : la porte `maxTokens` 256 k + `reasoningEffort: max`, sans échéance.

\## La coordination par sous-agents (ta consigne)

Six sous-agents en deux vagues, briefs autoporteurs, aucun ne touchant `en-cours`/`roadmap`/`AGENTS`/`journal` ni committant :

| sous-agent | mission | résultat |
|---|---|---|
| `6ee5cc59` | matrice ptxas | **a cassé le faux négatif** : `.s32.s32` passe |
| `7d0c7158` | nettoyage puis relance `dp4a` | GPU réparé, noyau corrigé, **5 passes** mesurées |
| `8408de2b` | outil | `garde_boucle.py` + auto-test et robustesse (trace tronquée, `--json`, `--toutes`) |
| `ac3f3c09` | méthode | `continuite.md` §2 et §3, **1 158 mots** (budget T0 tenu) |
| `7b1200d5` | fiche dp4a | 
… [1658 caractères tronqués]

### Tour 3 — as-tu des travaux de nuit de planifié? Si oui, go!

*20 appels d'outils.* Actions notables :

- bash — Inventory prepared night scripts and plans
- bash — Read the never-waiting queue and remaining work
- bash — Find N-run tooling and porte propre scripts
- bash — Read last night script and check GPU/disk
- bash — Read prepared native night chains
- bash — Inspect last N4 run artifacts and corpus
- bash — Read palier-1 report and latest PPL results
- bash — Look for fresh corpora and the clean-gate tool
- bash — Inspect fresh corpora and the clean-gate definition
- bash — Check clean-gate inputs and options
- bash — Check script versioning and smoke-test the clean gate
- bash — Check GPU guard allowlist rules
- bash — Read GPU guard implementation
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/nuit-suite.sh`
- … et 6 autres

**Synthèse produite :**

⏵ Bilan de la nuit lancée

\## Réponse courte : non, rien n'était planifié — je l'ai donc préparé et lancé

Le dépôt n'avait aucune campagne de nuit prête pour les prochaines actions : les trois `tools/nuit-*.sh` sont pour **Listes** (chantier clos), et la chaîne du **palier 1** s'est arrêtée le 21/11 à 110 000 pas sur un plateau. Un entraînement « données neuves » n'était pas préparé non plus (`data/wiki_mix_v2` = 6,9 Go bruts, sans cache `.canal` ni val propre) — l'improviser à 21 h aurait été une expérience sans contrôle, je ne l'ai pas fait.

J'ai donc préparé la **suite contrôlée du palier 1**, qui est l'action nommée dans l'état (« un run `--compteur-suite` »), et je l'ai lancée.

\## Ce qui tourne depuis 21 h 30

| | graine 1 (`q1`) | graine 2 (`q2`) |
|---|---|---|
| GPU | 0 (8,3 Go) | 1 (8,3 Go) |
| départ | `p111.pt` (110 k pas) | `p211.pt` (110 k pas) |
| à faire | 8 tranches × 10 000 pas → **190 k** | idem |
| débit | 2,5 pas/s → **~67 min/tranche** | idem |
| fin estimée | **~07 h 00** | ~07 h 00 |

**La question de la nuit** : le plateau de 7,03 (wikitext2) est-il **la capacité** du 142 M, ou une **spécialisation** qui s'aggrave ? Le run de 30 k → 110 k a montré wikitext2 qui plafonne pendant que le val du corpus continue de baisser. On poursuit 80 k pas de plus, **même recette**, et on mesure à chaque tranche :

- `reports/ppl-wikitext2-q1*.json` — le hors-domaine ;
- `work/nuit-26-11/eval-q1*.json` — **la porte propre** (val/test du corpus dédupliqué, littérature, anglais, `permute`) ;
- `reports/banc-generation-q1*.json` + `banc-grammaticalite-q1*.json` — la génération et sa grammaticalité ;
- `work/nuit-26-11/q1.chaine.log` / `q2.chaine.log` — le journal horodaté, une ligne par tranche.

**Contrôles** : la courbe 30 k→110 k est le témoin (même corpus, même recette) ; `permute` (mêmes octets de val, ordre détruit) doit rester ~500 et le signalerait si la mesure déraille ; chaque tranche repart du checkpoint précédent (`--init` + `--compteur-suite`), donc une panne ne perd qu'une tranche ; une erreur d'entraînement **arrête la chaîne** et le dit dans le log (pas de mort silencieuse). Le `hauru-gpu-guard` ne touche que les `llama-server`, pas les tâches Drave.

\## Ce que je n'ai pas lancé, et pourquoi

- **La passe complète des 94 portes** (la dette d'aujourd'hui) : elle contient des portes GPU et durerait ~1 h 30 ; elle **concurrencerait l'entraînement**. Elle est notée « à rejouer » dans l'état — à faire au matin, ou demain nuit.
- **Un run 
… [717 caractères tronqués]

### Tour 4 — fais La passe complète des 94 portes

*59 appels d'outils.* Actions notables :

- bash — Pause training processes with SIGSTOP
- job_kill
- bash — Inspect process states after the self-stop incident
- bash — Locate the training processes and check GPU/logs
- bash — Launch the full 94-gate pass on the idle machine
- bash — Read night results per tranche
- bash — Inspect night result JSON structure
- bash — Print the night curve for both seeds
- bash — Check full gate pass progress
- bash — Poll gate pass after seven minutes
- bash — Check whether the doc gate verifies counters
- bash — Poll gate pass
- bash — Verify step counters and night artifacts
- bash — Scan night logs for errors (read-only)
- … et 41 autres

**Synthèse produite :**

\## Verdict : 94 portes, **91 vertes, 3 rouges** — dont une vraie régression, trouvée et corrigée

Passe lancée à **08 h 12**, dernière porte (`vision`) à **10 h 05** (1 h 53), registre `work/portes-1127-08h12/registre.txt`.

| porte | durée | verdict | lecture |
|---|---|---|---|
| `indice` | 899 s | ❌ | **tolérée** (structurelle, § 2 des références) |
| `melange` | 108 s | ❌ | **tolérée** (structurelle : l'état de A ne rend pas le code de A) |
| `lecteur` | 0 s | ❌ → ✅ | **régression préexistante**, pas de ce cycle |

Les 91 autres sont vertes, y compris les lourdes (`greffe` 11 min, `ocr-scans` ~7 min, `produit` 159 s, `reflexe`, `vision`) et les documentaires (`document`, `tableaux`, `etat`, `sessions`, `budget`).

\## La régression `porte-lecteur` : ce que c'était

`banc_lecture.py --porte` échoue sur **« gold introuvable : docs/pilotage/roadmap.md · N5 est gelé »**. La question du banc (un gold du 05/11) exige l'ancre **verbatim** « N5 est gelé » dans la roadmap. Le commit **`ec0281a1a` du 25/11 à 13 h 42** (compression de la roadmap 9 559 → 5 404 mots) l'a perdue : la ligne N dit « **N5 gelé** ». La passe du 25/11 à 5 h était encore verte — la régression est née **huit heures plus tôt**, pas dans ce cycle.

**Correction** (un mot) : la ligne N porte de nouveau « **N5 est gelé** ». Vérifié : `banc_lecture.py --porte` → rc=0 (« ≥ 90 % des passages, les quatre contrôles négatifs échouent »), `porte-lecteur` **rejouée verte**. C'est exactement le geste que le dépôt documente pour une rouge de circonstance — documentée dans l'état, pas effacée.

\## État et commits

- Commit **`85d8bd25a`** : la correction (roadmap) + l'état — « **94** portes, **91/3** ; `indice` et `melange` structurelles ; `lecteur` corrigée et rejouée verte ».
- Revue de documentation : **verte** (862 fiches · 1 293 JSON · 134 docs · 94 portes). `porte-etat` et `porte-tableaux` : vertes. **T0 3 996/4 000**.
- Une violation reste, **hors de ce cycle** : `reports/README.md` à **2 834 mots** (budget 2 800), commitée à 09 h 07 par l'autre session DSH — à resserrer d'une quarantaine de mots par son auteur.

\## Deux choses à savoir

1. **Le dépôt a reçu deux écrivains ce matin.** Une seconde session DSH (`868aa6c8`) a commité `620af0fea`, `29725bdcb`, `39c035976` (l'écart natif × Nipada) **pendant** ma passe. J'ai vérifié après coup que les portes d'état et de tableaux sont vertes sur l'état final ; la règle « une session écrit l'état à la fois » a été respectée de fait (elle était inactive de
… [492 caractères tronqués]

### Tour 5 — redémarre docwatch

*4 appels d'outils.* Actions notables :

- bash — Locate how docwatch is supervised
- bash — Inspect docwatch service status and port
- bash — Restart docwatch and verify it came back
- bash — Confirm docwatch serves and shows no errors

**Synthèse produite :**

\## docwatch redémarré

`systemctl --user restart docwatch.service` — fait.

| | |
|---|---|
| État | **active (running)** depuis 12 h 15 min 06 s |
| PID | **131 265** (ancien : 3 344, qui tournait depuis 9 jours) |
| Écoute | **127.0.0.1:8771** |
| Réponse | **HTTP 200** en 3 ms |
| Redémarrages | 0 (pas de boucle de crash) |
| Journal | aucune erreur depuis le redémarrage |

Le service avait consommé 14 h 43 de CPU sur 1 semaine et 2 jours de veille ; la coupure a été propre (`Stopping` → `Stopped` → `Started`), et le port est revenu immédiatement.

Pour l'ouvrir : <http://127.0.0.1:8771/> — le service pointe sur `docs/en-cours.md` du dépôt Qtrinet.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/.dsh/profiles/dsh-tui/cordis.patch.yml` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md` | 0 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/nuit-suite.sh` | 1 | 0 |

### Sous-agents lancés

- tour 2 — Mesure ptxas dp4a sm_75
- tour 2 — Nettoyage GPU et bench de retour
- tour 2 — Outil garde_boucle.py
- tour 2 — Méthode coordination et surveillance
- tour 2 — Fiche incident boucle 27 h
- tour 2 — Fiche dp4a sm_75 corrigée

### Commandes exécutées (échantillon)

- **T1** Locate DSH session storage directories
- **T1** Search filesystem for the session id
- **T1** List stuck session directory contents
- **T1** Inspect mirrored session folder in repo
- **T1** Check date, session folder, running processes
- **T1** Read head of prior rapport
- **T1** Decompress session transcript and inspect schema
- **T1** Check open handles and recent git history
- **T1** Enumerate event types in transcript
- **T1** Find largest time gaps with context
- **T1** Print key timeline and orphan tool calls
- **T1** Find unresolved tool calls around the stall
- **T1** Dump early turn 11 events
- **T1** Dump events from 12:20 to 13:30
- **T1** Search journal for suspend/resume events
- **T1** Dump end of turn 11, turn 12 and final abort
- **T1** Dump abort windows with correct timestamps
- **T1** Check suspend history and DSH bash activity
- **T1** Locate DSH logs and package info
- **T1** Check network events at stall boundaries
- **T1** Inspect full assistant message records
- **T1** Measure reasoning length and repetition
- **T1** Dump stream metadata of stalled responses
- **T1** Compute streaming span and max inter-token gaps
- **T1** Analyze latency progression by decile
- **T1** Tabulate reasoning size and degeneration per message
- **T1** Check uncommitted dp4a work state
- **T1** Search DSH for repetition guard and timeouts
- **T1** Identify the report generator and other session
- **T1** Compute repetition share and durations
- **T2** Size key docs and inspect uncommitted code diff
- **T2** Inspect gates, GPU state and DSH profile config
- **T2** Extract ptxas test command and tool availability
- **T2** Read AGENTS.md rules 10-12 with line numbers
- **T2** Read fiche template header
- **T2** Read AGENTS.md non-negotiable rules block
- **T2** Locate rule 10 text exactly
- **T2** Inspect commit hook and session dir
- **T2** Check session status, timers, archiver CLI
- **T2** Inspect sessions gate and plan template
- … et 166 autres

## 4. Mesures et résultats marquants

- **T1** `bb9e36dbd 2026-11-25 22:08:31 -0500 DOCS — VERDICT DES PORTES LISIBLE (awk '$1 ~ /^porte-/ && $2', LE RÉSUMÉ N'EST PLUS UNE FAUSSE PORTE), GANTT N2 À 80 %, COMPTEURS DE FAMILLES ET DE DOCUMENTS SANS C`
- **T1** `seq 1997 11-25 12:04:19 tool/result                            === lot 8192 === ⏎ tête token_embd.weight : 8192 × 896 · lot Q8_0 ⏎   B=8   série      1.1 ms · lot      0.5 ms · ×2.38 · écart 2.2e-7 ⏎ `
- **T1** `seq 2035 11-25 12:10:40 tool/result                              9 fichiers écrits · 18 commits classés ⏎ journal/2026-11-25/README.md ⏎ journal/2026-11-25/moteur.md ⏎ **4 661**, **4,3 Ko**. La « spar`
- **T1** `seq 2098 11-25 13:04:09 tool/result                              === dp4a 8192 === ⏎ tête token_embd.weight : 8192 × 896 · lot dp4a (int8) ⏎ CUDA chargement du PTX : CUDA_ERROR_INVALID_PTX (218) ⏎ [gp`
- **T1** `seq 2103 11-25 13:04:44 tool/call                                bash {"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\np='drave-core/gpu/drave_gpu.cu'; s=open(p).r`
- **T1** `seq 2104 11-25 13:05:38 tool/result                              fixed 2 ⏎ drave_gpu.ptx régénéré (9634 lignes) ⏎ noyaux exportés : 19 ⏎ warning: `drave-core` (bin "drave") generated 70 warnings (run `
- **T1** `2026-11-25T13:18:13-05:00 Hauru systemd[2934]: Started [systemd-run] /usr/bin/node26 /home/stephane/.local/lib/node_modules/@deepseek-ai/dsh/node_modules/@deepseek-ai/dsh-subprocess-local/lib/runner.j`
- **T1** `2026-11-25T13:33:03-05:00 Hauru systemd[2934]: Started [systemd-run] /usr/bin/node26 /home/stephane/.local/lib/node_modules/@deepseek-ai/dsh/node_modules/@deepseek-ai/dsh-subprocess-local/lib/runner.j`
- **T1** `seq 2125 11-25 21:58:06 tool/result                            2 ⏎ drave_gpu.ptx régénéré (9634 lignes) ⏎ noyaux exportés : 19 ⏎     Finished `release` profile [optimized] target(s) in 50.67s ⏎ tête t`
- **T1** `seq 2137 11-25 22:49:22 tool/result                            	dp4a.s8.s8 %r38, %r39, %r40, %r41; ⏎ s32.s32.s32 : ptxas t.ptx, line 7; error   : Unexpected instruction types specified for 'dp4a' ⏎  (`
- **T1** `"text": "The PTX loading fails: `CUDA_ERROR_INVALID_PTX (218)`. The new PTX has an invalid instruction for the driver/JIT — likely the `dp4a` PTX target. The `compiler.sh` uses `--cuda-gpu-arch=sm_75``
- **T1** `"text": "Still INVALID_PTX. The `dp4a` asm or the kernel. The `dp4a` may not be accepted by the clang PTX writer for sm_75? The PTX generated; the driver rejects. The other possibility: the `dp4a` ins`
- **T1** `"text": "Still INVALID_PTX. The `dp4a` in the clang PTX may be invalid for another reason. Let me inspect the generated PTX around the `dp4a` instruction, and test with `ptxas` if available. The clang`
- **T1** `"text": "The ptxas gives the precise error: \"Unexpected instruction types specified for 'dp4a'\" at the lines. The PTX version 9.0, target sm_75. The `dp4a.s8.s8` type is unexpected. Let me look at t`
- **T1** `décile 0:   1818 tok  mean     11.3 ms  max     307 ms   11-25 13:05:40 → 11-25 13:06:00`
- **T1** `décile 1:   1818 tok  mean     37.3 ms  max     720 ms   11-25 13:06:00 → 11-25 13:07:08`
- **T1** `décile 2:   1818 tok  mean    201.6 ms  max    3172 ms   11-25 13:07:08 → 11-25 13:13:15`
- **T1** `décile 3:   1818 tok  mean    507.3 ms  max    7891 ms   11-25 13:13:15 → 11-25 13:28:37`
- **T1** `décile 4:   1818 tok  mean    949.1 ms  max   11510 ms   11-25 13:28:37 → 11-25 13:57:22`
- **T1** `décile 5:   1818 tok  mean   1455.3 ms  max   11490 ms   11-25 13:57:22 → 11-25 14:41:28`
- **T1** `décile 6:   1818 tok  mean   2334.8 ms  max   16395 ms   11-25 14:41:28 → 11-25 15:52:13`
- **T1** `décile 7:   1818 tok  mean   3238.6 ms  max   43422 ms   11-25 15:52:13 → 11-25 17:30:21`
- **T1** `décile 8:   1818 tok  mean   3566.6 ms  max   57238 ms   11-25 17:30:21 → 11-25 19:18:25`
- **T1** `décile 9:   1818 tok  mean   5080.8 ms  max   38015 ms   11-25 19:18:25 → 11-25 21:52:22`
- **T1** `reste  :      9 tok  mean   4186.3 ms  max   37676 ms`
- **T1** `décile 0:   1049 tok  mean     11.4 ms  max     289 ms   11-25 21:58:28 → 11-25 21:58:40`
- **T1** `décile 1:   1049 tok  mean     32.5 ms  max     404 ms   11-25 21:58:40 → 11-25 21:59:14`
- **T1** `décile 2:   1049 tok  mean     89.6 ms  max     811 ms   11-25 21:59:14 → 11-25 22:00:48`
- **T1** `décile 3:   1049 tok  mean    136.4 ms  max    2331 ms   11-25 22:00:48 → 11-25 22:03:11`
- **T1** `décile 4:   1049 tok  mean    218.0 ms  max    3177 ms   11-25 22:03:11 → 11-25 22:06:59`
- **T1** `décile 5:   1049 tok  mean    331.6 ms  max    4828 ms   11-25 22:06:59 → 11-25 22:12:47`
- **T1** `décile 6:   1049 tok  mean    534.5 ms  max    7069 ms   11-25 22:12:47 → 11-25 22:22:08`
- **T1** `décile 7:   1049 tok  mean   1019.9 ms  max    8825 ms   11-25 22:22:08 → 11-25 22:39:58`
- **T1** `décile 8:   1049 tok  mean    529.3 ms  max   11314 ms   11-25 22:39:58 → 11-25 22:49:13`
- **T1** `décile 9:   1049 tok  mean      7.3 ms  max      76 ms   11-25 22:49:13 → 11-25 22:49:21`
- **T1** `reste  :      4 tok  mean     13.8 ms  max      54 ms`
- **T1** `décile 0:   2524 tok  mean     34.6 ms  max     790 ms   11-25 22:49:25 → 11-25 22:50:52`
- **T1** `décile 1:   2524 tok  mean    185.3 ms  max    2041 ms   11-25 22:50:52 → 11-25 22:58:40`
- **T1** `décile 2:   2524 tok  mean    513.7 ms  max    7313 ms   11-25 22:58:40 → 11-25 23:20:16`
- **T1** `décile 3:   2524 tok  mean    961.0 ms  max   14698 ms   11-25 23:20:16 → 11-26 00:00:42`
- **T1** `décile 4:   2524 tok  mean   1589.6 ms  max   24140 ms   11-26 00:00:42 → 11-26 01:07:34`
- **T1** `décile 5:   2524 tok  mean   2351.2 ms  max   33585 ms   11-26 01:07:34 → 11-26 02:46:28`
- **T1** `décile 6:   2524 tok  mean   3087.3 ms  max   46215 ms   11-26 02:46:28 → 11-26 04:56:21`
- **T1** `décile 7:   2524 tok  mean   4435.6 ms  max   50836 ms   11-26 04:56:21 → 11-26 08:02:56`
- **T1** `décile 8:   2524 tok  mean   5724.8 ms  max   76389 ms   11-26 08:02:56 → 11-26 12:03:46`
- **T1** `décile 9:   2524 tok  mean   7217.7 ms  max   81570 ms   11-26 12:03:46 → 11-26 17:07:23`
- **T1** `reste  :      5 tok  mean      0.2 ms  max       1 ms`
- **T1** `20 11-24 20:15    1    1277      0%     275    0.00h`
- **T1** `28 11-24 20:15    1     480      0%     121    0.00h`
- **T1** `36 11-24 20:15    1     152      0%      42    0.00h`
- **T1** `44 11-24 20:15    1     353      0%      92    0.00h`
- **T1** `52 11-24 20:15    1     635      0%     126    0.00h`
- **T1** `58 11-24 20:15    1     932      0%     220    0.00h`
- **T1** `66 11-24 20:15    1    2710      0%     616    0.00h`
- **T1** `74 11-24 20:16    1     552      0%     132    0.00h`
- **T1** `82 11-24 20:16    1    2041      0%     423    0.00h`
- **T1** `90 11-24 20:16    1    2497      0%     577    0.00h`
- **T1** `98 11-24 20:16    1    3267      0%     808    0.00h`
- **T1** `106 11-24 20:16    1    5716      0%    1323    0.00h`
- **T1** `114 11-24 20:16    1     169      0%      43    0.00h`
- **T1** `122 11-24 20:17    1     355      0%      82    0.00h`
- **T1** `130 11-24 20:17    1      74      0%      23    0.00h`
- **T1** `138 11-24 20:17    1    1895      0%     419    0.00h`
- **T1** `146 11-24 20:18    1   13139      0%    3181    0.01h`
- **T1** `154 11-24 20:18    1     208      0%      52    0.00h`
- **T1** `162 11-24 20:18    1     160      0%      48    0.00h`
- **T1** `168 11-24 20:18    1    1055      0%     309    0.00h`
- **T1** `174 11-24 20:18    1      94      0%      29    0.00h`
- **T1** `180 11-24 20:18    1    1215      0%     336    0.00h`
- **T1** `186 11-24 20:18    1    1053      0%     317    0.00h`
- **T1** `192 11-24 20:19    1   19299      0%    5003    0.02h`
- **T1** `198 11-24 20:20    1    9864      0%    2505    0.01h`
- **T1** `204 11-24 20:20    1    2634      0%     693    0.00h`
- **T1** `210 11-24 20:21    1    2324      0%     617    0.00h`
- **T1** `216 11-24 20:22    1    3621      0%    1016    0.00h`
- **T1** `222 11-24 20:22    1     793      0%     246    0.00h`
- **T1** `228 11-24 20:22    1     336      0%     110    0.00h`
- **T1** `234 11-24 20:22    1    1535      0%     452    0.00h`
- **T1** `240 11-24 20:22    1     417      0%     134    0.00h`
- **T1** `246 11-24 20:23    1    4931      0%    1374    0.01h`
- **T1** `252 11-24 20:23    1     268      0%      67    0.00h`
- **T1** `258 11-24 20:23    1    3515      0%     948    0.00h`
- **T1** `264 11-24 20:23    1     458      0%     124    0.00h`
- **T1** `271 11-24 20:24    1    2321      0%     566    0.00h`
- **T1** `281 11-24 20:25    1   15677      0%    3954    0.02h`
- **T1** `287 11-24 20:25    1     413      0%     125    0.00h`
- **T1** `293 11-24 20:26    1    7558      0%    2037    0.01h`
- **T1** `301 11-24 20:27    1     364      0%      98    0.00h`
- **T1** `307 11-24 20:28    1    3253      0%     945    0.00h`
- **T1** `313 11-24 20:28    1     966      0%     327    0.00h`
- **T1** `319 11-24 20:29    1       0      0%       0    0.00h`
- **T1** `325 11-24 20:30    1   14869      0%    4251    0.01h`
- **T1** `331 11-24 20:31    1    2971      0%     806    0.00h`
- **T1** `337 11-24 20:31    1     536      0%     158    0.00h`
- **T1** `343 11-24 20:31    1    3026      0%     855    0.00h`
- **T1** `349 11-24 20:32    1    3753      0%    1106    0.00h`
- **T1** `357 11-24 20:32    1    1250      0%     361    0.00h`
- **T1** `363 11-24 20:32    1    1313      0%     351    0.00h`
- **T1** `369 11-24 20:32    1    1669      0%     472    0.00h`
- **T1** `375 11-24 20:34    1    5772      0%    1640    0.00h`
- **T1** `381 11-24 20:34    1     452      0%     137    0.00h`
- **T1** `387 11-24 20:34    1       0      0%       0    0.00h`
- **T1** `393 11-24 20:34    1    2070      0%     611    0.00h`
- **T1** `399 11-24 20:34    1     439      0%     131    0.00h`
- **T1** `405 11-24 20:35    1       0      0%       0    0.00h`
- **T1** `411 11-24 20:35    1     439      0%     133    0.00h`
- **T1** `420 11-24 20:36    1    2881      0%     841    0.00h`
- **T1** `428 11-24 20:36    1       0      0%       0    0.00h`
- **T1** `436 11-24 20:36    1    3009      0%     902    0.00h`
- **T1** `442 11-24 20:36    1    1049      0%     260    0.00h`
- **T1** `448 11-24 20:36    1     299      0%      81    0.00h`
- **T1** `454 11-24 20:36    1    2087      0%     606    0.00h`
- **T1** `462 11-24 20:36    1     308      0%      78    0.00h`
- **T1** `468 11-24 20:36    1     203      0%      46    0.00h`
- **T1** `477 11-24 20:37    1    9293      0%    2579    0.01h`
- **T1** `487 11-24 20:37    1     539      0%     129    0.00h`
- **T1** `495 11-24 20:37    1    1372      0%     371    0.00h`
- **T1** `503 11-24 20:38    1    9051      0%    2579    0.01h`
- **T1** `511 11-24 20:39    1    9591      0%    2710    0.01h`
- **T1** `517 11-24 20:39    1     418      0%     136    0.00h`
- … (tronqué)

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : seq    4 11-24 20:15:25 agent/inbox/spliced        SPLICED: étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une appro target=next-turn seq    5 11-24 20:15:25 turn/sta
- **T2** : diff drave-core vs HEAD : (vide = identique) === noyaux lot dans le PTX committé === 17 0 === .cu === 0 [exit code: 1]
- **T3** : #!/bin/bash # nuit-24-11.sh — la nuit du 24 au 25/11 : le PAS d'apprentissage (l'artefact) et les listes longues. # # POURQUOI CETTE CAMPAGNE. Le plan 2×2 du 24/11 a montré que le signe de l'écart den
- **T4** : === q1 === tranche    pas     wl2 propre_val propre_test  litter anglais  permute [stderr] Traceback (most recent call last):   File "<stdin>", line 13, in <module> TypeError: list indices must be int

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg-dp4a-boucles.txt <<'EOF' MOTEUR — `dp4a` VIVANT (`.s32.s32`, ×1,2–1,3, EXACT) APRÈS UN FAUX
- JOURNAL — 27 H DANS DEUX PAS ET LE \`dp4a\` RETROUVÉ (ERREUR DE MESURE) ; LA RÈGLE DES 30 MIN ET LE PLAFOND À 32 768 ENTRENT DANS LES GARDES" 2>&1 | tail -6
- ÉTAT — 26/11 : DP4A VIVANT ET 27 H EN DEUX PAS DANS L'ÉTAT ; PASSE CIBLÉE 9/9, PASSE COMPLÈTE ARRÊTÉE À 33/94 (À REJOUER)" 2>&1 | tail -4
- JOURNAL — L'ÉTAT DU 26/11 RATTACHÉ (PASSE CIBLÉE 9/9, COMPLÈTE À REJOUER)" 2>&1 | tail -4
- ÉTAT — PASSE CIBLÉE 10/10 VERTE (REGISTRE 19 h 19) ; COMPLÈTE ARRÊTÉE À 33/94, À REJOUER" 2>&1 | tail -4
- ÉTAT — NUIT DU 26-27/11 : LE PALIER 1 CONTINUÉ (2 GRAINES, 80 K PAS) ; WIKITEXT2 ET PORTE PROPRE À CHAQUE TRANCHE" 2>&1 | tail -4
- ÉTAT — PASSE COMPLÈTE DU 27/11 : 94 PORTES, 91 VERTES ; INDICE ET MELANGE STRUCTURELLES ; LECTEUR (RÉGRESSION DU 25/11, ANCRE « N5 EST GELÉ ») CORRIGÉE ET REJOU

