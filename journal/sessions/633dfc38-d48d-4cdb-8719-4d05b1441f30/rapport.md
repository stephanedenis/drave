# Session 633dfc38 — Chantier préféré en recherche fondamentale

> **Journaux :** [le jour](../../2026-12-03/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `633dfc38-d48d-4cdb-8719-4d05b1441f30` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-03 22:25 |
| Durée | 16.5 h |
| Tours | 4 |
| Messages | 809 |
| Appels d'outils | 782 |
| Fichiers touchés | 19 |
| Commandes | 623 |
| Sous-agents | 4 |
| Commits | 35 |
| Compactages de contexte | 0 |

## Objectifs déclarés

- **create** — Pousser la ligne mémoire/usage (N5 → R2.1) et le pont dhātu × V14 (N6.7) jusqu'à des résultats mesurés, écrits (fiches + JSON), committés et intégrés dans en-cours/roadmap avant le 04/12 08:00, en utilisant d'abord les ressources locales (2× RTX 5000), avec contrôles négatifs à chaque mesure.
- **complete** — Pousser la ligne mémoire/usage (N5 → R2.1) et le pont dhātu × V14 (N6.7) jusqu'à des résultats mesurés, écrits (fiches + JSON), committés et intégrés dans en-cours/roadmap avant le 04/12 08:00, en utilisant d'abord les ressources locales (2× RTX 5000), avec contrôles négatifs à chaque mesure.
- **create** — Poursuivre jusqu'au 04/12 17:00 le programme Drave : (1) le filtre d'entités de R2.1 — un filtre classique qui désambiguïse sans oracle, mesuré sur le banc des quasi-appariements ; (2) le chef v14 à 7 dhātu sur les états du 3B, avec transfert tenu à l'écart ; (3) si le temps, la mémoire de contenu a
… [185 caractères tronqués]
- **complete** — Poursuivre jusqu'au 04/12 17:00 le programme Drave : (1) le filtre d'entités de R2.1 — un filtre classique qui désambiguïse sans oracle, mesuré sur le banc des quasi-appariements ; (2) le chef v14 à 7 dhātu sur les états du 3B, avec transfert tenu à l'écart ; (3) si le temps, la mémoire de contenu a
… [185 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — au niveau de la recherche fondamentale, quel serait ton chantier préféré?

**Tour 2** — vas-y librement jusqu'à demain 8h00. Tu as un budget boosté, donc ne tient pas compte des limitations de tarif, même si tu dois utiliser les ressources locales autant que possible dan tes expérimentations, tu peux être très créatif si c'est dan la vision Drave.

**Tour 3** — vas-y librement jusqu'à 17h00.

**Tour 4** — <goal_round> Objective: "Poursuivre jusqu'au 04/12 17:00 le programme Drave : (1) le filtre d'entités de R2.1 — un filtre classique qui désambiguïse sans oracle, mesuré sur le banc des quasi-appariements ; (2) le chef v14 à 7 dhātu sur les états du 3B, avec transfert tenu à l'écart ; (3) si le temps, la mémoire de contenu avec des mots réels ou le 3B à gain calibré. Chaque résultat mesuré, écrit ( … [655 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — au niveau de la recherche fondamentale, quel serait ton chantier préféré?

*11 appels d'outils.* Actions notables :

- read
- grep
- bash — List theory docs
- bash — Check sizes of theory and report files

**Synthèse produite :**

⏵ Answering with the one line I would open, and why

Si je devais choisir un seul chantier de recherche fondamentale, ce serait **la mémoire de travail — R2.1, et la question qu'elle cache : pourquoi un réseau n'apprend-il pas ce qu'il sait lire ?**

C'est le seul endroit du dépôt où un négatif et un positif tiennent dans le même tableau 2×2, et où le négatif est total ([fiche](../../reports/rapport-memoire-travail-n5.md)) :

| | sans tampon | avec tampon |
|---|---:|---:|
| gelé (sonde seule) | −1,091 | **+0,879** |
| entraîné (LoRA rang 8) | −2,773 | **+0,964** |
| contrôle : cibles mélangées | −2,855 | −0,887 |

Le présent reste lisible partout (+0,99) : le protocole ne fuit pas. Le passé, lui, n'est lisible que si on l'**écrit dans l'entrée** ; et l'entraînement du réseau ne fait pas mieux que le contrôle à cibles mélangées. Le tampon lu directement vaut **1,000 pour zéro paire**. La formule de la fiche est exacte : le réseau apprend à **lire** une mémoire, il n'apprend pas à **être** une mémoire.

Pourquoi c'est de la recherche fondamentale et pas du réglage : ce n'est ni « il manque des paramètres » ni « il manque des données ». C'est une question sur ce que la descente de gradient **sélectionne** — elle prend la feature prédictive la moins chère (le présent) et n'a aucune raison d'aller chercher un signal à huit pas, même quand ce signal est linéairement décodable. C'est la version mesurable du *shortcut learning*, et c'est le même mécanisme qui explique trois autres négatifs : R0.4 (survol), R0.5 (routeur), B12.10 (M4 seul = 0). S'il n'y a qu'un mécanisme, on ne le paie pas trois fois.

Et il est presque gratuit : le tampon et l'outil existent (`tools/memoire_travail.py`), pas de GPU, pas de corpus. Le programme que j'ouvrirais, dans cet ordre :

1. **la courbe en k** (1, 2, 4, 8, 16) — si k=2 s'apprend et k=8 non, la thèse passe de « la mémoire est une structure » à « l'horizon est court » ; ce n'est pas la même théorie, et la fiche le réclame déjà (§4) ;
2. **un LoRA sur les dernières couches seulement** — si la mémoire s'apprend là, l'échec est une profondeur d'optimisation, pas une architecture ;
3. **le test en génération**, pas seulement en R² de sonde — le miroir entrée/sortie : est-ce que le tampon change une réponse, ou seulement une lecture ?

Contrôles obligatoires : cibles mélangées, témoin avenir, même budget, plusieurs graines. **Ce qui le réfuterait** : un tampon qui ne fait rien gagner en génération — la mémoire serait alors un arte
… [836 caractères tronqués]

### Tour 2 — vas-y librement jusqu'à demain 8h00. Tu as un budget boosté, donc ne tient pas compte des limitations de tarif, même si  … [141 caractères tronqués]

*584 appels d'outils.* Actions notables :

- bash — Check time, git status and last commits
- bash — Check session status and GPU availability
- read
- create_goal
- bash — Inspect memory and bridge tools
- bash — List local HF Qwen models
- bash — Read atom probe report header
- bash — Read French V14 lexicon report and artifacts
- bash — Check sessions CLI, plan template, resumption file
- bash — Smoke-test memory tool on GPU0
- bash — Generate session id and list recent sessions
- job_output
- bash — Find virtualenv with torch
- bash — Probe python interpreters for torch
- … et 479 autres

**Synthèse produite :**

⏵ Writing the night's report

La nuit est faite — et elle a produit plus que prévu. Voici ce que j'ai mesuré, écrit et committé entre 22 h 30 et 3 h 30, en local (2 × RTX 5000), avec un contrôle négatif à chaque mesure.

\## 1. La mémoire : l'écho, pas la mémoire

Le chantier que j'avais choisi. Sur Qwen2.5-0.5B, le signal injecté est lisible à **r 0,891** à un pas, **0,593** à deux, **0,125** à quatre, **0,084** à huit — une décroissance, pas une falaise. Le LoRA **rachète le prix d'un pas** (k=2 : **0,791**), surtout dans les premières couches (0,714 contre 0,634 pour les dernières). Le **tampon** lit k=8 à **r 0,945** pour zéro paramètre : la structure, pas l'entraînement.

Et un **erratum** : le R² publié (−2,77) n'était pas la mémoire, c'était l'**échelle** d'une sonde ajustée sur du bruit. Sur la même prédiction, k=2 donne R² −0,26 et r +0,59. La conclusion N5 « le réseau n'apprend pas » valait pour k=8 ; elle ne valait pas pour k=2. → [fiche](reports/rapport-memoire-horizon.md)

\## 2. La taille n'achète pas la mémoire

À injection égale, le 3B lit **moins** loin que le 0,5B (k=2 : 0,317 contre 0,618). Mais sa norme d'embarquement est 2,4× : à gain calibré (1,6 puis 2,4), il lit **0,595** puis **0,663** — la parité. Le paramètre est le **rapport signal/embarquement**, pas le nombre de paramètres. → [fiche](reports/rapport-memoire-scala.md)

\## 3. La mémoire d'un jeton se perd plus vite que celle d'un scalaire

Un contenu (16 classes) se lit à **0,725** à k=1 (hasard 0,0625), tombe à **0,156** à k=2 et au hasard à k=4 : **3,5× plus vite** que le scalaire. Le tampon remonte à **0,392** seulement, contre 0,945 pour une amplitude : un identifiant ne se copie pas comme un scalaire. Retenir **qui** est plus dur que retenir **combien**. → [fiche](reports/rapport-memoire-contenu.md)

\## 4. R2.1 — le gist n'est pas un résumé, c'est un filtre

Le fait en section 2 est retrouvé **13,3 %** du temps dans le document de 4 823 jetons, **93,3 %** avec le gist de 587 (citation 90 % contre 10 %). Mais l'isolation (3 graines, 90 documents) montre que **ce ne sont pas les distances, ce sont les entités** : fait **proche sans distracteurs 94,4 %**, **proche avec deux quasi-appariements 4,4 %**, **loin sans 83,4 %**. La distance coûte 11 points, les distracteurs 90. Le gist gagne parce qu'il **retire les entités concurrentes**. Inversion de plus : le **0,5B est moins trompé** que le 3B (0,533 contre 0,044). → [fiche](reports/rapport-r21-gist.md)

\## 5. N6.2 — les 7 dhātu s
… [1983 caractères tronqués]

### Tour 3 — vas-y librement jusqu'à 17h00.

*183 appels d'outils.* Actions notables :

- create_goal
- bash — Check time, state, sessions and GPU
- bash — Read state header and session plan
- bash — Refresh the session plan for the day
- bash — Update the state header for the day
- bash — Read the remaining items to trim
- bash — Remove the stale night line
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14_3b.py`
- bash — Run the v14 head transfer
- bash — Fix the transfer standardization and rerun
- bash — Add the shuffled-pairing control and rerun
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-chef-v14-3b.md`
- bash — Read the current results lines
- bash — Add the N6.3 line and trim the state
- … et 138 autres

**Synthèse produite :**

⏵ Clôture : état final, portes et bilan du jour

La journée est faite, mesurée et vérifiée. Voici ce qui s'est ajouté depuis ce matin — et cette fois, la revue adverse a trouvé de vraies erreurs, dont une qui invalidait une colonne entière.

\## 1. N6.3 — le chef `v14` transfère

Le pas suivant de N6.2. Un modèle linéaire entraîné sur les états **anglais** d'un 3B prédit la signature V14 **depuis les états français** : **R² +0,390** (7 dhātu, ACP 16), **+0,357** (14 atomes), **p 0,005**. Surtout, le **contrôle d'appariement** — les états français contre une cible mélangée — tombe à **−0,116** : le chef rend la cible **de l'article**, pas un thème moyen. Le port `v14` n'est plus une sonde, c'est un lecteur de contenu.

*(Le premier passage donnait −17 : la standardisation du test était apprise sur le test. Corrigée, elle vient de l'entraînement.)* → [fiche](reports/rapport-chef-v14-3b.md)

\## 2. R2.1 — le filtre d'entités

Le résultat qui clôt la question de la nuit. Le modèle **résout** quand les concurrents sont **adjacents** (98,3 %) ou **absents** (94,4 %), et **échoue** quand du texte les **sépare** (4,4 %). Un filtre classique — 22 modificateurs, **sans oracle** — retrouve **30/30** la phrase exacte et rend **88,3 %** (3B, 60 documents) et **1,000** (0,5B) à **118 jetons**, contre **10 %** au document entier.

Et le **contrôle d'ordre** que la revue a rendu nécessaire : le fait déplacé **derrière** les quasi-appariements, le filtre le retrouve **30/30**, la première mention **0/30**, `bm25` **3/30**. Ce contrôle a trouvé un **bug** : l'élision « L'ancien » (un seul jeton pour la regex) passait pour exacte — corrigée, le filtre est invariant à l'ordre. **Le levier de R2.1 est la sélection, pas la mémoire.** → [fiche](reports/rapport-r21-gist.md)

\## 3. N5-contenu — la taille et la représentation portent le contenu

À 0,5B, le contenu se perd vite (0,725 → 0,156 → 0,075). Mais le **3B** lit **0,977 / 0,281**, et le tampon **0,510** : la taille porte le contenu, là où elle ne portait pas le scalaire (l'écart de N5-k-scala était le gain). Et les **mots réels** sont **plus** lisibles que les ids (0,818 / 0,193 contre 0,725 / 0,156) : la représentation compte. → [fiche](reports/rapport-memoire-contenu.md)

\## 4. La théorie

[`docs/theorie/memoire-de-travail.md`](docs/theorie/memoire-de-travail.md) : **l'écho** (r 0,89 → 0,08, une fuite), **la structure** (le tampon, 0,945), **le filtre** (la désambiguïsation, 88–93 % à 118 jetons). Trois régimes distincts — 
… [1455 caractères tronqués]

### Tour 4 — <goal_round> Objective: "Poursuivre jusqu'au 04/12 17:00 le programme Drave : (1) le filtre d'entités de R2.1 — un filtr … [935 caractères tronqués]

*4 appels d'outils.* Actions notables :

- bash — Gather evidence: commits, fiches and JSONs
- bash — Final evidence: state, roadmap, gates, reviews
- get_goal
- update_goal

**Synthèse produite :**

**Objectif atteint.** Les trois sous-programmes sont mesurés, écrits, committés et vérifiés — et j'ai clôturé le goal à 15 h 00, avec deux heures d'avance sur l'échéance.

\## Ce qui a été livré

**1. Le filtre d'entités de R2.1** (le levier du lecteur)
Un filtre classique — 22 modificateurs, **sans oracle** — retrouve **30/30** la phrase de l'entité exacte et rend **88,3 %** (3B, 60 documents, 2 graines) et **1,000** (0,5B) à **118 jetons**, contre **10,0 %** au document entier (4 823). L'isolation montre pourquoi : le modèle résout quand les concurrents sont **adjacents** (98,3 %) ou **absents** (94,4 %), pas quand du texte les **sépare** (4,4 %). Le **contrôle d'ordre** — fait déplacé derrière les quasi-appariements — donne filtre **30/30**, première mention 0/30, `bm25` 3/30 : c'est la règle, pas l'ordre. Ce contrôle a trouvé un **bug** (l'élision « L'ancien » passait pour exacte), corrigé.

**2. Le chef `v14` à 7 dhātu** (N6.3)
Entraîné sur les états **anglais** d'un 3B, il prédit la signature V14 depuis les états **français** : **+0,390** (7 dhātu, ACP 16), **+0,357** (14 atomes), **p 0,005**. L'**appariement mélangé** tombe à **−0,116** : c'est l'article, pas le thème. Le premier passage donnait −17 — la standardisation du test était apprise sur le test.

**3. La mémoire de contenu** (N5-contenu)
Le 3B lit **0,977 / 0,281** contre **0,725 / 0,156** pour le 0,5B ; le tampon 3B **0,510** (3 graines) ; les **mots réels** sont plus lisibles que les ids arbitraires (**0,818 / 0,193**). La taille porte le contenu, là où elle ne portait pas le scalaire.

**4. La théorie** : [`docs/theorie/memoire-de-travail.md`](docs/theorie/memoire-de-travail.md) — écho, structure, filtre, et ce que chaque régime impose à R2.1.

\## Comment c'est vérifié

- **10 commits** (`6d9f2375a` → `a410f88a2`), aucune modification en attente.
- **Passe complète des 97 portes** : **95 vertes, 2 rouges tolérées** (`indice` 865 s, `melange` 109 s) ; `sessions` rouge de circonstance **rejouée verte** après heartbeat ; `vision` verte (582 s). Registre : `work/portes/jour-full/registre.txt`.
- `revue_documentation.py`, `verifie_en_cours.py` (1 995 mots), `verifie_journal.py` : tous verts.
- **Revue adverse** des quatre documents du jour : **24 points, dont 11 réels**, tous corrigés (la colonne de citation du filtre mesurait un « section 2 » inventé, les n étaient mélangés, `bm25` et `filtre` étaient identiques 30/30).

\## Ce qu'il faut regarder en priorité

1. **Le banc du filtre est synthé
… [853 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 10 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/memoire_travail.py` | 0 | 12 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py` | 3 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/table_14_7_controle.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/memoire_courbe.py` | 1 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md` | 1 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-horizon.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-scala.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_analyse.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/memoire_contenu.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-contenu.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14_3b.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-chef-v14-3b.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_filtre.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/memoire-de-travail.md` | 1 | 0 |

### Sous-agents lancés

- tour 2 — Pont dhātu V14 en français
- tour 2 — Sonde atomes sur Qwen 3B
- tour 2 — Revue adverse des cinq fiches
- tour 3 — Revue adverse des fiches du jour

### Commandes exécutées (échantillon)

- **T1** List theory docs
- **T1** Check sizes of theory and report files
- **T2** Check time, git status and last commits
- **T2** Check session status and GPU availability
- **T2** Inspect memory and bridge tools
- **T2** List local HF Qwen models
- **T2** Read atom probe report header
- **T2** Read French V14 lexicon report and artifacts
- **T2** Check sessions CLI, plan template, resumption file
- **T2** Smoke-test memory tool on GPU0
- **T2** Generate session id and list recent sessions
- **T2** Find virtualenv with torch
- **T2** Probe python interpreters for torch
- **T2** Find torch install location
- **T2** Find uv virtualenvs
- **T2** Test gpu-env python with torch
- **T2** Baseline memory run to time and reproduce
- **T2** Read atom probe tool header and args
- **T2** Check GPU usage during baseline
- **T2** Inspect dhatu bridge tool
- **T2** Read dhātu word lists in bridge tool
- **T2** Find 3B snapshot path and lexicon loader API
- **T2** Sanity-check layer-range option
- **T2** Run the full memory matrix on GPU0
- **T2** Check numpy and French corpora availability
- **T2** Summarize memory JSONs produced so far
- **T2** Validate gist document construction
- **T2** Compare French corpora styles
- **T2** Generalize gist tool to 8 sections and validate
- **T2** Check matrix progress and GPU load
- **T2** Inspect memory work directory and logs
- **T2** Smoke-test gist benchmark with 0.5B
- **T2** Inspect chat template return type
- **T2** Re-test gist benchmark with fixed chat template
- **T2** Test the 12-section gist bench on 0.5B
- **T2** Check matrix progress and GPU state
- **T2** Aggregate memory results so far
- **T2** Aggregate memory results with graceful keys
- **T2** Check subagent output files
- **T2** Peek at 3B probe results
- … et 583 autres

## 4. Mesures et résultats marquants

- **T2** `b91813adc A5.4 — les 4 cartes deviennent programmables et le 40G arrive sur Hauru : priorités (bus matériel, M1, S4, noyaux V14), limites (licence Quartus, QSFP+ sans exemple, DDR3 9,7 Go/s) ; stratég`
- **T2** `0, Quadro RTX 5000, 1 MiB, 16384 MiB, 0 %`
- **T2** `1, Quadro RTX 5000, 1 MiB, 16384 MiB, 0 %`
- **T2** `* **référence haute** : le **tampon** (`--entree-memoire`, canaux suivants) donne R² 1,000 pour`
- **T2** `| **A — `z(EN) → v14(EN)`** | **−0,0446** | −0,1149 | **0,067** | 6 (62 %) | 14 |`
- **T2** `| **B — `z(FR) → v14(EN)`** | **−0,0987** | −0,1186 | **0,334** | 6 (64 %) | 14 |`
- **T2** `> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000`
- **T2** `> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un`
- **T2** `| taille | **856 713 o** (contre 6,0 Mo en JSON) |`
- **T2** `(`cibles.npy`, 30 000 × 14), les **mots** français (`docs.json`), et `meta.json` avec les **sha256**`
- **T2** `0, 5922 MiB, 98 %`
- **T2** `1, 1 MiB, 0 %`
- **T2** `entraîné: mémoire R² -1.337 · présent R² +0.889 · avenir (témoin) -0.885 · cibles mélangées -1.792`
- **T2** `0, 14 MiB, 0 %`
- **T2** `Loading weights:   0%|          | 0/290 [00:00<?, ?it/s]`
- **T2** `Loading weights:  26%|██▌       | 74/290 [00:00<00:00, 733.74it/s]`
- **T2** `Loading weights:  52%|█████▏    | 151/290 [00:00<00:00, 754.02it/s]`
- **T2** `Loading weights:  79%|███████▉  | 230/290 [00:00<00:00, 766.77it/s]`
- **T2** `Loading weights: 100%|██████████| 290/290 [00:00<00:00, 768.51it/s]`
- **T2** `Loading weights:  28%|██▊       | 81/290 [00:00<00:00, 806.13it/s]`
- **T2** `Loading weights:  56%|█████▌    | 162/290 [00:00<00:00, 795.77it/s]`
- **T2** `Loading weights:  83%|████████▎ | 242/290 [00:00<00:00, 790.88it/s]`
- **T2** `Loading weights: 100%|██████████| 290/290 [00:00<00:00, 795.82it/s]`
- **T2** `Loading weights:  33%|███▎      | 96/290 [00:00<00:00, 949.42it/s]`
- **T2** `Loading weights:  66%|██████▌   | 191/290 [00:00<00:00, 877.35it/s]`
- **T2** `Loading weights:  97%|█████████▋| 280/290 [00:00<00:00, 801.11it/s]`
- **T2** `Loading weights: 100%|██████████| 290/290 [00:00<00:00, 839.03it/s]`
- **T2** `0, 5872 MiB, 97 %`
- **T2** `"ligne": "autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅",`
- **T2** `[still running after 60000ms; moved to background job bash-84]`
- **T2** `eng_moyenne · table R² +0.2161 · regroupements aléatoires +0.0934 ± 0.0458 (max +0.2214) · p_table 0.0040`
- **T2** `fra_moyenne · table R² +0.2388 · regroupements aléatoires +0.1024 ± 0.0566 (max +0.2780) · p_table 0.0160`
- **T2** `eng_dernier_token · table R² -0.0099 · regroupements aléatoires -0.0498 ± 0.0351 (max +0.0425) · p_table 0.1437`
- **T2** `fra_dernier_token · table R² -0.1031 · regroupements aléatoires -0.1116 ± 0.0273 (max -0.0431) · p_table 0.4311`
- **T2** `[still running after 60000ms; moved to background job bash-102]`
- **T2** `0, 5922 MiB, 99 %`
- **T2** `1, 6124 MiB, 0 %`
- **T2** `entraîné: mémoire R² -0.515 (r +0.273) · présent R² +0.953 (r +0.990) · avenir (témoin) -2.316 · cibles mélangées -0.763`
- **T2** `0, 1 MiB, 0 %`
- **T2** `Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]`
- **T2** `Loading weights:   3%|▎         | 15/434 [00:00<00:02, 147.70it/s]`
- **T2** `Loading weights:   9%|▉         | 40/434 [00:00<00:01, 198.72it/s]`
- **T2** `Loading weights:  17%|█▋        | 75/434 [00:00<00:01, 245.72it/s]`
- **T2** `Loading weights:  25%|██▍       | 108/434 [00:00<00:01, 262.49it/s]`
- **T2** `Loading weights:  32%|███▏      | 137/434 [00:00<00:01, 265.75it/s]`
- **T2** `Loading weights:  38%|███▊      | 166/434 [00:00<00:01, 266.53it/s]`
- **T2** `Loading weights:  45%|████▌     | 196/434 [00:00<00:00, 269.67it/s]`
- **T2** `Loading weights:  53%|█████▎    | 228/434 [00:00<00:00, 284.59it/s]`
- **T2** `Loading weights:  59%|█████▉    | 257/434 [00:00<00:00, 268.49it/s]`
- **T2** `Loading weights:  66%|██████▌   | 285/434 [00:01<00:00, 270.61it/s]`
- **T2** `Loading weights:  72%|███████▏  | 314/434 [00:01<00:00, 247.69it/s]`
- **T2** `Loading weights:  81%|████████  | 350/434 [00:01<00:00, 261.27it/s]`
- **T2** `Loading weights:  88%|████████▊ | 380/434 [00:01<00:00, 265.39it/s]`
- **T2** `Loading weights:  97%|█████████▋| 419/434 [00:01<00:00, 281.88it/s]`
- **T2** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 270.93it/s]`
- **T2** `0, 5872 MiB, 0 %`
- **T2** `1, 15160 MiB, 36 %`
- **T2** `0, 1 MiB, 55 %`
- **T2** `1, 15160 MiB, 100 %`
- **T2** `201:| **N6** | **les trois mondes** : le corps RSN à deux identités, les ports `v14`/`niveaux`/`langue`, le bloc `preuve`, le banc à trois colonnes ([théorie](../theorie/trois-mondes.md)) | 🔬 **N6.1 m`
- **T2** `1, 11994 MiB, 100 %`
- **T2** `3:**Mis à jour : 2026-12-01, 16 h 30 HNE (N6.7 : table **gelée** (sha256 `737a72d6…`) et pont sur **7 textes OCR** — **0,511** contre 0,150, **p 0,0005** ; Phase D : RAG 60 % ; FR/DE négatif ; portes `
- **T2** `**Mis à jour : 2026-12-01, 16 h 30 HNE (N6.7 : table **gelée** (sha256 `737a72d6…`) et pont sur **7 textes OCR** — **0,511** contre 0,150, **p 0,0005** ; Phase D : RAG 60 % ; FR/DE négatif ; portes 94`
- **T2** `> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par`
- **T2** `| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — le format RSN v0 : **12/12** refus, 8/8 documents, corps **2,5×** le texte, encodeur **0,036 ms** ; le sidecar, pas encore la porte |`
- **T2** `0, 5868 MiB, 98 %`
- **T2** `1, 12010 MiB, 100 %`
- **T2** `0, 5866 MiB, 80 %`
- **T2** `1, 12014 MiB, 100 %`
- **T2** `horizon-k4-s0.json gelé R² -2.394 r +0.160 (z +4.2) | entr R² -1.242 r +0.376 (z +7.4)`
- **T2** `Loading weights:  41%|████▏     | 120/290 [00:00<00:00, 1198.85it/s]`
- **T2** `Loading weights:  83%|████████▎ | 242/290 [00:00<00:00, 1201.96it/s]`
- **T2** `Loading weights: 100%|██████████| 290/290 [00:00<00:00, 1218.02it/s]`
- **T2** `[still running after 60000ms; moved to background job bash-227]`
- **T2** `d3e7fc4bb N6.2 — les 7 dhātu sont dans z d'un 3B (R² +0,239, p 0,001, couche 30, FR→EN) et la table 14→7 bat 500 regroupements au hasard dès L12 ; les 14 atomes restent partiels (+0,110)`
- **T2** `- **Closed-book** : **0 % de bonnes réponses, 100 % de refus** (« inconnu ») — sans le texte, le`
- **T2** `- **Wrong-gist** : **0 % de bonnes réponses et 96,7 % de codes inventés** — le modèle répond avec le`
- **T2** `- **Citation** : **90,0 %** dans le gist, **10,0 %** dans le document entier (fait en § 2), **66,7 %**`
- **T2** `- **Coût** : `gist` ≈ **12,2 %** des jetons de `full2` — la comparaison est à budget, pas seulement à`
- **T2** `horizon-k8-s0.json gelé R² -2.519 r +0.109 | entr R² -0.810 r +0.099`
- **T2** `horizon-k8-s1.json gelé R² -2.569 r +0.092 | entr R² -3.559 r +0.044`
- **T2** `horizon-k8-s2.json gelé R² -1.980 r +0.074 | entr R² -13.898 r +0.050`
- **T2** `5:> (r **0,64**), et {{K4K8}} ; le **LoRA** (rang 8, 6 époques, 4 séquences de 1 024 pas, toutes les`
- **T2** `> (r **0,593**), puis **0,125** à quatre pas et **0,084** à huit — une **décroissance**, pas une falaise ; le **LoRA** (rang 8, 6 époques, 4 séquences de 1 024 pas, toutes les`
- **T2** `horizon-tampon-k8-s0.json gelé R² +0.831 r +0.952 | entr R² +0.915 r +0.960 | présent +0.921`
- **T2** `1d10ccf81 R2.1 — le gist retrouve le fait en section 2 à 93,3 % (citation 90,0 %) avec 587 jetons, contre 13,3 % (citation 10,0 %) pour le document entier (4 823 jetons) ; le fait en dernière section `
- **T2** `| [rapport-map-fold-afferent.md](rapport-map-fold-afferent.md) | Map-fold afférent — la consolidation est direction-agnostique (même frame à 0,18 % près) ; le mode est un choix de working set : pull q`
- **T2** `| [rapport-matvec-f32-parallele.md](rapport-matvec-f32-parallele.md) | Rapport — Le produit matrice-vecteur f32 de V4.1 : ×9,34 sur l'attention, sans changer un bit |`
- **T2** `[still running after 60000ms; moved to background job bash-268]`
- **T2** `3:**Mis à jour : 2026-12-03, 23 h 50 HNE (nuit mémoire & pont : **N5-k** r 0,89 → 0,08 et le tampon à 0,95 ; **N6.2** 3B +0,239 ; **N6.7** FR 0,4671 ; **R2.1** gist 93,3 % contre 13,3 % ; 903 fiches, `
- **T2** `0, 13114 MiB, 100 %`
- **T2** `0, 13118 MiB, 97 %`
- **T2** `# mesure a nommé la cause : l'état de sortie porte le signal **courant** (R² 0,992) mais pas celui`
- **T2** `#      de la qualité — 3 664 octets et +7,8 % de perplexité à 448 fibres. C'est`
- **T2** `3b-k1-s0.json k=1 | gelé R² +0.487 r +0.801 | entr R² +0.839 r +0.929`
- **T2** `4. coût        : ×2.32 de temps pour ×4 cellules (4.41 ms / 150 cellules)`
- **T2** `- coût non linéaire : ×2.32 pour ×4`
- **T2** `| **auteur** (« Qui a écrit <titre> ? ») | 50 | **100 %** | **86 %** | 60 % | 100 % | **304** |`
- **T2** `| **contenu** (ce banc) | 25 | **100 %** | **84 %** | **84 %** | **96 %** | **602** |`
- **T2** `**Lecture.** La réponse est **à 2 points** de la famille auteur (84 % contre 86 %) : à n = 25, une`
- **T2** `05b-bf16-k1-s0.json k=1 | gelé R² +0.784 r +0.918 | entr R² +0.753 r +0.896`
- **T2** `0, 13118 MiB, 100 %`
- **T2** `1, 1134 MiB, 18 %`
- **T2** `Loading weights:  43%|████▎     | 125/290 [00:00<00:00, 1246.80it/s]`
- **T2** `Loading weights:  86%|████████▌ | 250/290 [00:00<00:00, 1121.29it/s]`
- **T2** `Loading weights: 100%|██████████| 290/290 [00:00<00:00, 1161.78it/s]`
- **T2** `Loading weights:  11%|█         | 47/434 [00:00<00:00, 467.03it/s]`
- **T2** `Loading weights:  22%|██▏       | 94/434 [00:00<00:00, 433.77it/s]`
- **T2** `Loading weights:  34%|███▍      | 147/434 [00:00<00:00, 453.47it/s]`
- **T2** `Loading weights:  45%|████▌     | 197/434 [00:00<00:00, 435.19it/s]`
- **T2** `Loading weights:  56%|█████▌    | 244/434 [00:00<00:00, 445.17it/s]`
- **T2** `Loading weights:  67%|██████▋   | 289/434 [00:00<00:00, 397.52it/s]`
- **T2** `Loading weights:  76%|███████▌  | 330/434 [00:00<00:00, 388.45it/s]`
- **T2** `Loading weights:  88%|████████▊ | 381/434 [00:00<00:00, 421.37it/s]`
- **T2** `Loading weights:  98%|█████████▊| 424/434 [00:01<00:00, 396.44it/s]`
- **T2** `Loading weights: 100%|██████████| 434/434 [00:01<00:00, 420.90it/s]`
- **T2** `**Mis à jour : 2026-12-04, 00 h 15 HNE (nuit mémoire & pont : **N5-k** r 0,89 → 0,08, tampon 0,95 ; **N6.2** 3B +0,239 ; **N6.7** FR 0,4671 ; **R2.1** gist 93,3 % contre 13,3 % ; 904 fiches / 1 377 JS`
- **T2** `3:**Mis à jour : 2026-12-04, 00 h 15 HNE (nuit : **N5-k** r 0,89 → 0,08, tampon 0,95 ; **N6.2** 3B +0,239 ; **N6.7** 0,4671 ; **R2.1** 93,3 % contre 13,3 % ; 904 f. / 1 377 JSON)**`
- **T2** `[still running after 60000ms; moved to background job bash-369]`
- **T2** `**R2.1 — le gist bat le contexte long (04/12).** Fait en section 2 : **13,3 %** (citation 10,0 %) dans le document de 4 823 jetons, **93,3 %** (citation 90,0 %) avec le gist de 587 ; en dernière secti`
- … (tronqué)

## 5. Erreurs rencontrées

17 sorties en erreur ou divergentes. Les premières :

- **T2** : total 28 drwxr-xr-x. 1 stephane stephane  184 22:37 . drwxr-xr-x. 1 stephane stephane 7244 22:33 .. -rw-r--r--. 1 stephane stephane  318 22:34 base-k8.json -rwxr-xr-x. 1 stephane stephane 1227 22:35 m
- **T2** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> KeyError: 'graine' [exit code: 1]
- **T2** : (no output) [exit code: 2]
- **T2** : 22:45 24 [exit code: 1]
- **T2** : 22:46 27 [exit code: 1]
- **T2** : 22:56:02   10/30 documents 5 [exit code: 2]
- **T2** : 23:00:38   20/30 documents [exit code: 2]
- **T2** : 23:01   20/30 documents   25/30 documents [exit code: 2]
- **T2** : 23:02   20/30 documents   25/30 documents [exit code: 2]
- **T2** : 23:02   15/30 documents   20/30 documents   25/30 documents [exit code: 2]
- **T2** : 23:03   10/30 documents   15/30 documents   20/30 documents   25/30 documents [exit code: 2]
- **T2** : ok 0 [exit code: 1]
- **T2** : ok 6:> **Contrôle de la table** : la table 14 → 7 bat 400 regroupements aléatoires de même taille à partir de la couche 12 (p 0,0025–0,055), pas à la couche 0 (p 0,26–0,32) — la structure est **constr
- **T2** : revue de documentation · 904 fiche(s) · 1382 JSON · 136 doc(s) · 97 porte(s) · 8 chapitre(s)   ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigatio
- **T3** : 12:14 [exit code: 2]

## 6. Commits

- N6.2 — les 7 dhātu sont dans z d'un 3B (R² +0,239, p 0,001, couche 30, FR→EN) et la table 14→7 bat 500 regroupements au hasard dès L12 ; les 14 atomes restent p
- N6.7 — le pont dhātu × V14 tient en français sans décomposeur anglais : 0,4671 contre 0,1557 (p 0,0012, 319 observables) ; clés réparées 0,3539 (p 0,0175)" -m "
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep -E "session_report|journal_auto|archive_sessions|git commit" | grep -v grep | awk '{print $1
- R2.1 — le gist retrouve le fait en section 2 à 93,3 % (citation 90,0 %) avec 587 jetons, contre 13,3 % (citation 10,0 %) pour le document entier (4 823 jetons) 
- N5-k — l'écho de la mémoire vaut r 0,891 (k=1), 0,593 (k=2), 0,125 (k=4), 0,084 (k=8) et le LoRA rachète un pas (k=2 : 0,791 contre 0,593) ; le R² publié (−2,77
- N5-k-scala — la taille n'achète pas la mémoire : à gain 1,0 le 3B lit k=2 à 0,317 contre 0,618 pour le 0,5B, mais à gain calibré (2,4) il lit 0,663 ; l'écart ét
- docs — le tableau « famille auteur » avait 7 cellules d'en-tête pour 6 séparateurs : la porte tableaux refusait le tableau entier (rapport-banc-rag-contenu.md)"
- ps aux | grep -E "session_report|git commit" | grep -v grep | awk '{print $11, $12, $13}' | head -3; date +%H:%M:%S
- R2.1 — où le lecteur se trompe : les échecs de full2 sont 7 voisins, 6 anciens et 13 lointains ; à §6, 92,6 % prennent le quasi-appariement le plus proche — c'e
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep -E "session_report|journal_auto|git commit" | grep -v grep | awk '{print $11, $12}'; date +%
- Revue adverse — les cinq fiches corrigées : scala (deux échelles de gain, point 1,6 à 0,595), sonde (400 tirages, p 0,0025–0,055), r21 (~4 800 jetons, 8×, codes
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep -E "session_report|journal_auto|git commit" | grep -v grep | awk '{print $11, $12}'; date +%
- Revue adverse (suite) — la scala porte les deux échelles de gain dans son § 4 (1,6 → 0,595 ; 2,4 → 0,663) et non le seul point 2,4" 2>&1 | tail -2; echo "EXIT $
- N5-k-scala (suite) — le verdict et le § 4 portent les deux gains calibrés (1,6 → 0,595 ; 2,4 → 0,663) ; la roadmap passe à 400 regroupements (p 0,0025–0,055)" -
- Portes — la passe complète du 04/12 (2 h 07) : 95 vertes, 2 rouges tolérées (indice 850 s, melange 107 s) ; tableaux, document, vision, sessions et bloc-tableau
- R2.1 — le gist gagne en retirant les entités concurrentes : fait proche sans distracteurs 96,7 %, avec deux quasi-appariements 10,0 %, loin sans 86,7 % — la dis
- R2.1 (réplication) — deux graines, 60 documents : proche sans distracteurs 95,0 %, avec deux quasi-appariements 6,7 %, loin sans 86,7 % ; la distance coûte 8 po
- R2.1 (0,5B) — le petit modèle est moins trompé par les quasi-appariements : 0,533 contre 0,067 pour le 3B ; le gist gagne sur les deux (0,967 / 0,933)" -m "Le 0
- R2.1 (trois graines) — 90 documents : proche sans distracteurs 94,4 %, avec deux quasi-appariements 4,4 %, loin sans 83,4 % ; la distance coûte 11 points, les d
- Théorie — le premier pas de N6.3 n'est plus « construire la cible » mais « choisir le grain » : la sonde est positive au grain des 7 dhātu sur un 3B (R² 0,239, 
- N5-contenu — la mémoire d'un jeton se perd plus vite que celle d'un scalaire : 0,725 (k=1), 0,156 (k=2), 0,075 (k=4) sur 16 classes (hasard 0,0625) ; le tampon 
- Sonde 3B — la réserve note le premier passage à 500 tirages (rejoué à 400, le chiffre du JSON et de la commande de reproduction)" 2>&1 | tail -2; echo "EXIT $?"
- Sonde 3B — la réserve note le premier passage à 500 tirages (rejoué à 400, le chiffre du JSON et de la commande de reproduction)" 2>&1 | tail -2; echo "EXIT $?"
- N6.3 — le chef v14 à 7 dhātu transfère : entraîné sur les états anglais d'un 3B, il prédit la signature V14 depuis les états français (R² +0,390, p 0,005 ; 14 a
- ps aux | grep -E "session_report|journal_auto|git commit|archive_sessions" | grep -v grep | awk '{print $11, $12, $13}' | head -4; date +%H:%M
- R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 
- R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines" -m "Graine 202612
- N5-contenu (3B) — la taille porte le contenu : 0,977 (k=1) et 0,281 (k=2) contre 0,725 et 0,156 pour le 0,5B ; le tampon 0,535 contre 0,392" -m "Même banc, inje
- ps aux | grep -E "session_report|journal_auto|git commit" | grep -v grep | awk '{print $11, $12}' | head -3; date +%H:%M
- R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 contre 0,100) ; le t
- Théorie — la mémoire de travail en trois régimes (écho, structure, filtre) ; et les mots réels sont plus lisibles que les ids : 0,818 / 0,193 contre 0,725 / 0,1
- Roadmap — N6.3 mesuré : le chef v14 transfère (EN→FR +0,390, p 0,005 ; appariement mélangé −0,116) ; le banc de contenu gagne --dtype et --mots" 2>&1 | tail -2;
- Revue adverse (jour) — citation des bras du filtre retirée (non mesurable sans étiquette de section), n homogénéisés (2 et 3 graines), 14 modificateurs avant, b
- R2.1 — le filtre est invariant à l'ordre : fait déplacé en dernière section, il le retrouve 30/30 (première mention 0/30, bm25 3/30) ; l'élision « L'ancien » co
- Portes — la passe complète du 04/12 (14 h 52) : 95 vertes, 2 rouges tolérées (indice 865 s, melange 109 s) ; sessions rejouée verte (heartbeat), vision verte (5

