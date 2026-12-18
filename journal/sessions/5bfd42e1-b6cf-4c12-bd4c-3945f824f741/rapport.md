# Session 5bfd42e1 — Avancement des travaux sans FPGA

> **Journaux :** [le jour](../../2026-12-14/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-14 17:27 |
| Durée | 87.9 h |
| Tours | 11 |
| Messages | 1164 |
| Appels d'outils | 1273 |
| Fichiers touchés | 21 |
| Commandes | 1038 |
| Sous-agents | 20 |
| Commits | 51 |
| Compactages de contexte | 3 |

## Objectifs déclarés

- **create** — Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).
- **complete** — Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).
- **create** — Exécuter le plan du 15/12 hors FPGA : N2 contrôles 142 M (aléatoire, lr 2e-4), N4.9 arrêt (jeton de fin), critère palier 1 v3 pré-enregistré et mesuré, N6.6f suite (manifeste rsn + moteur Rust), A8.3c/d lot, D 4 traductions, puis passe des portes, état et commit/push.
- **complete** — Exécuter le plan du 15/12 hors FPGA : N2 contrôles 142 M (aléatoire, lr 2e-4), N4.9 arrêt (jeton de fin), critère palier 1 v3 pré-enregistré et mesuré, N6.6f suite (manifeste rsn + moteur Rust), A8.3c/d lot, D 4 traductions, puis passe des portes, état et commit/push.
- **create** — Construire, mesurer, écrire, committer et pousser un modèle natif à 3 niveaux fonctionnels (N1 surface ↔ RSN, N2 RSN à trois niveaux noyau/faits/affirmations, N3 pensée sur RSN) avec contrôles négatifs et porte, en autonomie jusqu'à 19 h le 15/12/2026.
- **complete** — Construire, mesurer, écrire, committer et pousser un modèle natif à 3 niveaux fonctionnels (N1 surface ↔ RSN, N2 RSN à trois niveaux noyau/faits/affirmations, N3 pensée sur RSN) avec contrôles négatifs et porte, en autonomie jusqu'à 19 h le 15/12/2026.
- **create** — Continuer le travail natif jusqu'au 16/12/2026 08 h : préparer puis exécuter la campagne de nuit (N1 neural q28 surface→RSN, validation élargie du modèle à trois niveaux), mesurer, écrire, committer et pousser avant 8 h.
- **complete** — Continuer le travail natif jusqu'au 16/12/2026 08 h : préparer puis exécuter la campagne de nuit (N1 neural q28 surface→RSN, validation élargie du modèle à trois niveaux), mesurer, écrire, committer et pousser avant 8 h.
- **create** — Continuer en autonomie jusqu'au 16/12/2026 17 h : construire un corpus français naturel étiqueté RSN par le N1 classique, entraîner et mesurer le N1 neural q28 sur texte naturel (test disjoint des 61 phrases réelles), intégrer si pertinent, écrire, committer et pousser avant 17 h.
- **complete** — Continuer en autonomie jusqu'au 16/12/2026 17 h : construire un corpus français naturel étiqueté RSN par le N1 classique, entraîner et mesurer le N1 neural q28 sur texte naturel (test disjoint des 61 phrases réelles), intégrer si pertinent, écrire, committer et pousser avant 17 h.
- **create** — Exécuter en autonomie jusqu'au 17/12/2026 17 h (point à 17 h) l'ensemble des cibles restantes : N1 neural naturel (corpus 10× divers, cibles nettoyées, décodage structuré, test élargi, intégration avec repli), N2/palier 1 et re-pin porte-n2, N4.9/N4.10, N6.6f/N6.7, miroir N1 réel/fuite, dette des bu
… [238 caractères tronqués]
- **complete** — Exécuter en autonomie jusqu'au 17/12/2026 17 h (point à 17 h) l'ensemble des cibles restantes : N1 neural naturel (corpus 10× divers, cibles nettoyées, décodage structuré, test élargi, intégration avec repli), N2/palier 1 et re-pin porte-n2, N4.9/N4.10, N6.6f/N6.7, miroir N1 réel/fuite, dette des bu
… [238 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — avance sur les travaux ne nécessitant pas de FPGA

**Tour 2** — commit, push et plsnifie la journée de demain pour les plus gros chantiers hors fpga

**Tour 3** — go

**Tour 4** — que manque-t-il pour pouvoir commencer à l'utiliser au quotidien

**Tour 5** — concentre-toi d'abord sur le natif. On doit avoir un modèle à 3 niveaux fonctionnels continue jusqu'à 19h en autonomie

**Tour 6** — continue jusqu'à demain 8h

**Tour 7** — ensuite?

**Tour 8** — continue en autonomie jusqu'à 17h

**Tour 9** — que reste-t-il a faire

**Tour 10** — fais tout ça en autonomie. utilise toujours des subagents quand c'est possible. On fait le point à 17h, donc continue sans t'arrêter et donne toi suffisament de rounds pour atteindre toutes les cibles

**Tour 11** — est-on prêt à clore cette session?

## 2. Déroulé, étape par étape

### Tour 1 — avance sur les travaux ne nécessitant pas de FPGA

*298 appels d'outils.* Actions notables :

- bash — Check git status and recent commits
- read
- bash — Check active sessions and recent journal
- bash — Inspect working tree and branch state
- bash — Inspect modified session files
- bash — Read session plan and manifest diff
- bash — Read today's journal entries
- bash — Check time, GPU and running jobs
- bash — Read dependency graph
- bash — Read backlog index
- bash — Check active sessions and continuity rules
- bash — Read N2 and N4 backlog fiches
- bash — List recent reports and search porte propre
- bash — List gates and read REPRISE
- … et 249 autres

**Synthèse produite :**

⏵ Bilan des travaux non-FPGA livrés

Quatre résultats mesurés, écrits, committés — tous hors FPGA.

\## 1. N6.6f — le moteur exécute les blocs `identite` et `flou` (`4b6242b09`)
- `tools/drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` produit un document RSN **valide**, **identique au codec** (`4cfe5c19…` sur l’article 1) et trace son identité.
- **11/11 contrôles** : déterminisme, mélange (même produit / hash différent), kind inconnu et bloc manquant → `RSN_BLOC` code 3, document corrompu → `RSN_HASH` code 3.
- `porte-rsn` passe de 6 à **8 cas** (8 s) ; les 5 portes moteur liées (`drvm-listes`, `n3-court`, `n3-moteurs`, `n3-route`, `n3-variante`) restent vertes.
- Fiche : `reports/rapport-rsn-blocs.md` · JSON : `reports/rsn-blocs.json`.

\## 2. Critère palier 1 v2 — pré-enregistré puis mesuré (`3dd10e161`, `ae2998116`, `a644bc0ca`)
- Critère réécrit dans `docs/pilotage/natif-plan.md` § 6 bis : top-40/T=0,5, 3 prompts × 200 octets, UTF-8 strict, V14 ≥ 0,50, aucune boucle, ≥ 2/3 GV + ciment ≥ 0,40.
- Graine pré-enregistrée 1 234 : **q28 142 M refusé d’une seule règle** (boucle de 8 o, ` au rang au rang`, 1/3 sorties), **73 M refusé de deux**, **34 M de trois** ; contrôles aléatoire/unigramme refusés.
- Robustesse exploratoire 3 graines : **q28 passe 2/3**, le 73 M **1/3**.
- Fiche : `reports/rapport-palier1-critere.md` · JSON : `reports/palier1-critere.json`, `reports/palier1-critere-seeds.json`.

\## 3. N4.9 — consignes courtes sur le 142 M q28 (`f562e40ca`, corrigé `faa5df791`)
- Sur 10 mots tenus à l’écart : **35/40** au 142 M q28 (préfixe, protocole N4.8), **27–31/40** au 34 M pré-entraîné (`mix1024-60k`, lr 1e-4/2e-4), 0/40 avant SFT, 0 overlap.
- Le 0/40 de N4.8 venait de son init (`/tmp/drave-n0-prof20k-5.pt`), **absente et non rejouée**.
- **Exact 0/40** : l’arrêt n’est pas appris (pas de jeton de fin) — prochaine action nommée.
- Fiche : `reports/rapport-n4-consignes-142m.md` · JSON : `reports/n4-consignes-142m.json`.

\## 4. N2 — porte propre : nouveau meilleur au 142 M q28 (`4fc9a7466`)
- **2,6835** en validation (**test 2,7368**), soit **−0,1021** sous le chiffre publié 2,7856 (36 % de l’écart comblé) ; il reste **0,1835** avant le seuil 2,5.
- Contrôles : 34 M lr 1e-4 **2,7551** ; 73 M aléatoire **2,8533** ; 73 M init palier 1 **2,9303** ; déterministes, permutation sensible (724–2 113), test > val.
- Fiche : `reports/rapport-n2-porte-propre-142m.md` · JSON : `reports/n2-porte-propre-142m.json`.

\## État et vérifications
- `en-c
… [463 caractères tronqués]

### Tour 2 — commit, push et plsnifie la journée de demain pour les plus gros chantiers hors fpga

*15 appels d'outils.* Actions notables :

- bash — Inspect working tree, submodule and branch state
- bash — Look for daily planning conventions
- bash — Inspect pending journal and submodule diffs
- bash — Check planning conventions and journal notes block
- bash — Inspect submodule changes and remote
- bash — Check submodule branch and remote
- bash — Check whether deepseek-flash commit exists in submodule history
- bash — Commit and push submodule deepseek-flash change
- bash — Read human relations method for reporting and plans
- bash — Commit journal regeneration and submodule pointer
- job_output
- bash — Write tomorrow plan in session plan and state next action
- bash — Fix heartbeat, commit tomorrow plan
- bash — Push branch s/v7 to origin

**Synthèse produite :**

⏵ Commit, push et plan du 15/12 livrés

**Commit & push**
- Branche `s/v7` poussée sur `origin` (`github.com:stephanedenis/drave.git`) : `f80a173b4..1925f6f58`.
- Derniers commits : `4b6242b09` (N6.6f), `ae2998116`/`a644bc0ca` (critère palier 1 v2 + robustesse), `f562e40ca`/`faa5df791` (N4.9), `4fc9a7466` (N2 porte propre 2,6835), `5fc0c91d5` (journal + sous-module), `1925f6f58` (plan du 15/12).
- Sous-module `tools/structures` : changement `deepseek-flash` committé (`cf99d0b`) et poussé vers `drave-structures` ; pointeur mis à jour dans Qtrinet.
- Arbre de travail propre, `s/v7` à jour avec `origin/s/v7`.

**Plan du mardi 2026-12-15 (hors FPGA)** — écrit dans `journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md`, rappelé dans `en-cours` :

| prio | chantier | journée |
|---|---|---|
| **P0** | **N2 — porte propre** (2,6835 ; reste 0,1835) | GPU : `142m_random` (séparer taille/pré-entraînement) + `142m_lr2` (lr 2e-4) ; si ≤ 2,65 : 12 k pas ; sinon nommer le levier « corpus plus large » ; décider du ré-épinglage de `porte-n2.sh` |
| **P0** | **N4.9 — l’arrêt** (exact 0/40) | jeton de fin (newline/EOS) dans `sft_natif.py`, réentraîner q28 + 34 M, évaluer **exact** sur tenus/vus, puis consigne inédite ; fiche + JSON |
| **P1** | **Palier 1 — critère v3** | pré-enregistrer avant mesure : 5 prompts, 3 graines, boucle ≥ 12 o / segment ≥ 16 o ×≥ 3 ; mesurer q28/73 M/34 M + contrôles |
| **P1** | **N6.6f suite** | section `rsn` du manifeste DRVM (Python **et** Rust) + exécution `identite`/`flou` par le moteur Rust ; `porte-rsn` étendue aux deux moteurs |
| **P2** | **A8.3c/d** | isoler la non-équivalence du lot (1,90 %) : lot 1/2/4 × lot/dense ; réduire ou expliquer par chemin |
| **P2** | **D — 4 traductions** | Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE (bases Panini, Gutenberg-DE, Wikisource) avec contrôles langue/UTF-8/sha/ratio |
| **P2** | **S / L / B13** | S : alignement rétro-traduction ; vérifier les lignes L/B13 périmées ; préparer les décisions humaines (J4, gold de pensée, Panini) sans les trancher |
| **Clôture** | **Portes** | passe complète `tools/toutes-les-portes.sh` après les runs GPU ; corriger les rouges hors tolérées ; revue doc, état, backlog, sessions, commit + push |

**Fenêtres** : 08:00–11:30 local (GPU0 : N4.9 puis `142m_random` ; GPU1 : critère v3 puis `142m_lr2` ; CPU : D et préparation N6.6f) ; 11:30–19:30 remisée (dépouillement, fiches, sous-agents N6.6f et A8.3, état/roadmap, scripts de la nuit) ; 19:30→ runs
… [75 caractères tronqués]

### Tour 3 — go

*143 appels d'outils.* Actions notables :

- bash — Check time, GPUs and current chain script
- create_goal
- bash — Extend N2 chain with 142M controls and launcher
- bash — Launch 142M random and lr 2e-4 N2 controls
- read
- bash — Add terminator option to SFT and exact metrics to eval
- bash — Prepare N4 terminator chain and smoke test
- bash — Create pre-registered criterion v3 bench script
- bash — Pre-register criterion v3 and commit with SFT terminator
- bash — Check N2 controls started correctly
- job_output
- bash — Check progress of 142M controls
- bash — Check progress at ~09:57
- bash — Check progress at ~10:07
- … et 98 autres

**Synthèse produite :**

⏵ Journée du 15/12 terminée : résultats mesurés, portes passées, commité et poussé

**Push** : `s/v7` poussée sur `origin` (`1925f6f58..62f7f5cce`), arbre propre. Commits `61b8a2c44` → `62f7f5cce`.

**Résultats du jour**

| chantier | résultat | suite nommée |
|---|---|---|
| **N2 — porte propre** | meilleur **2,6835** (142 M q28, lr 1e-4) ; contrôles : **142 M aléatoire 2,9612**, **lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M palier 1 2,9303. Le **prior q28 + lr 1e-4** porte le gain, pas la taille. Reste **0,1835** ; règle d’arrêt ≤ 2,65 non déclenchée | corpus propre plus large |
| **N4.9 — arrêt** | terminateur `\n` : **exact 35/40** au 142 M (0/40 sans), **28/40** au 34 M, 40/40 vus, rejeu identique ; règles inédites **0/20** | split par règle |
| **N4.10 — split par règle** | 2 règles vues : **20/20** et **98/98 exacts** ; 2 règles tenues : **0/20** et **0/98** (zéro-shot) — aucun transfert de règle | exemples par règle ou architecture qui factorise règle/donnée |
| **Palier 1 — critère v3** | pré-enregistré (`61b8a2c44`) : **q28 PASSE 2/3 graines** (1234, 7 ; 42 : 1 boucle) ; 73 M et 34 M **refusés 0/3** ; contrôles refusés | élargir graines/prompts pour confirmer |
| **N6.6f suite** | section `rsn` du manifeste lue/validée **Python et Rust** ; Rust `--rsn-entree` = document Python **octet pour octet** (3 articles, **16/16**), `porte-rsn` **11 cas**, `cargo test` **167 verts** | chef `v14`, bloc `preuve`, sidecar `--rsn` |
| **A8.3e — lot** | non-équivalence **corrigée** (deux causes de chemin) : lots 1/2/4/8 = **61,9920** (Q8_0), **47,3769** (Q4_0), écart **0,00 %** ; `porte-flux` références **unifiées** | décider le défaut ou garder opt-in |
| **D — livres parallèles** | **3/4** traductions restantes vérifiées (Métamorphose DE, Orgueil DE, Frankenstein DE) ; **Dracula FR bloquée** (aucune source libre trouvée) | propriétaire : intégrer les 3 candidats DE dans `data/` ; chercher Dracula FR |

**Portes** : passe complète **98 portes, 95 vertes, 3 rouges** — `indice` (850 s) et `melange` (103 s) **tolérées** ; `porte-tableaux` rouge de circonstance (tableau de la fiche D à 7 séparateurs pour 6 cellules), **corrigé et rejoué vert**. `references-non-regression.md` mis à jour ; `revue_documentation`, `en-cours` (1 977 mots), `backlog`, `sessions`, `journal`, `tableaux` verts.

**Fiches** : `rapport-n2-porte-propre-142m.md` · `rapport-n4-9-terminateur.md` · `rapport-n4-10-split-regles.md` · `rapport-palier1-critere-v3.md` · `rapport-
… [220 caractères tronqués]

### Tour 4 — que manque-t-il pour pouvoir commencer à l'utiliser au quotidien

*11 appels d'outils.* Actions notables :

- bash — Read utilisation plan and current state
- bash — Read product getting-started doc
- bash — Inspect daily CLI and related tools
- bash — Inspect entry points and daily services
- bash — Inspect chat, native server, local agent and model files
- bash — Read RAG and library search reports
- bash — Check daily-install dependencies and local models
- bash — Check agent-local server and chat_local wiring
- bash — Check dossier vivant and packaging/license gaps
- bash — Check incremental indexing, auth and chat features
- bash — Check product README and Windows status

**Synthèse produite :**

⏵ Synthèse des manques pour un usage quotidien de Drave

**Réponse courte** : le **produit de base** et le **poste bibliothèque + RAG local** fonctionnent déjà sur cette machine, mais il manque surtout **l’empaquetage, l’ingestion continue, la fiabilité de la recherche naturelle et le service local** — le natif Drave (RSN/q28) reste un chantier de recherche, pas le chemin quotidien.

\## Ce qui marche déjà

- **CLI produit** : `drave analyser / evaluer / rejouer / restituer` — CPU, hors ligne, déterministe.
- **RSN** : `drave_quotidien.py sign / verify / compose` — 12 refus nommés, deux codecs Python/Rust, manifeste `rsn` lu et validé, 11 cas de porte.
- **Bibliothèque** : **7 335 textes distincts** signés/indexés (16 563 fichiers après dédoublonnage), BM25 **MRR@10 0,8917**, **0,3 ms** par requête ; `search-livre` et `serve-recherche` (HTTP + page web) marchent.
- **RAG local** : `chat_local --bibliotheque` (Qwen2.5-3B-Instruct + `llama-server` GPU) — sur 50 questions « Qui a écrit X ? », **retrieval@3 100 %**, **réponse@1 86 %**, **fidélité 100 %**, ~300 ms avec la fusion BM25+titre ; les 5 questions réelles donnaient 2–3 réponses sourcées, **0 hallucination observée**.

\## Ce qui manque, par ordre de blocage

1. **Un point d’entrée et une installation uniques** — le `drave` installé par `pip` n’expose **pas** les commandes du quotidien (`sign`, `verify`, `compose`, `search-livre`, `chat-local`, `serve-recherche` sont dans `tools/drave_quotidien.py`). Les données et modèles du quotidien vivent hors dépôt suivi : `work/dossier-vivant` (~183 Mo), `../modeles/gguf/qwen2.5-3b-instruct-q4_k_m.gguf` (2 Go), `llama-server` compilé localement, `data/`. Un clone neuf ne rejoue donc que le produit de base. **Manque : commande `drave quotidien`, configuration des chemins, téléchargement/vérification du modèle, script de démarrage.**
2. **L’ingestion continue** — l’observateur est un batch (`observateur.py`, avec reprise), l’index BM25 a été construit le 29/11 ; **rien ne surveille un dossier** ni ne signe/indexe les nouveaux documents automatiquement. Il reste aussi **166 PDF corrompus** à reprendre et **947 scans sans texte** ; l’OCR a rendu 285 textes. **Manque : watcher + mise à jour incrémentale de l’index + file d’erreurs.**
3. **La recherche sur questions naturelles** — la fusion BM25+titre est excellente quand la question **nomme un titre ou un auteur**, mais échoue quand le mot-clé manque (« TCP et réseaux »), la **fusion mot+sens est négative** (cosinus 0),
… [2703 caractères tronqués]

### Tour 5 — concentre-toi d'abord sur le natif. On doit avoir un modèle à 3 niveaux fonctionnels continue jusqu'à 19h en autonomie

*235 appels d'outils.* Actions notables :

- bash — Search for three functional levels concept
- bash — Search functional/levels wording in theory and pilotage
- bash — Check native plan levels and related docs
- bash — Read native model three-level contract
- bash — Read roadmap N and native plan
- bash — Read native model diagnostic and fiche
- bash — Read RSN three levels doc and list native gates/manques
- bash — Search reports on three-level implementation
- bash — Inspect native model architecture heads for levels
- bash — Read middle and gates of three-level native model doc
- bash — Search reports on level leak, surface/RSN tests
- bash — Inspect existing N3 gates and contracts
- bash — Search implementation of N1/N2/N3 level tests
- bash — Read full native model implementation
- … et 193 autres

**Synthèse produite :**

⏵ Objectif atteint : modèle natif à trois niveaux fonctionnel, mesuré, porté, committé et poussé

**Résultat** : le **modèle natif à trois niveaux fonctionne de bout en bout** — N1 surface → N2 RSN → N3 pensée — sur un banc de **12 phrases / 36 faits / 29 requêtes RSN / 24 questions naturelles**, avec **22/22 critères** et sa porte dédiée `porte-trois-niveaux` (**99ᵉ porte**, verte). Travail committé et poussé sur `s/v7` jusqu’à `496c33ead` ; arbre propre.

\## Ce qui est fonctionnel

| niveau | ce qui marche | chiffres |
|---|---|---|
| **N1 — surface** | encodeur `Heuristique` → prédications RSN **neutres** (`role/forme/cible`, sans langue/span/texte) ; décodeur → notation canonique `RSN-PREDICATIONS v1` ; `requete_texte` (4 gabarits) | prédications **12/12**, corps neutres **36/36**, variantes **25/25**, questions **24/24** (**72/72** variantes, **6/6** refus), miroir canonique **12/12** + **20/20** synthétiques, refus **4/4** + **3/3** ; sur **64 phrases réelles** : corps neutre **61/64** (3 refus), miroir canonique **61/61**, déterminisme **61/61** |
| **N2 — RSN à trois niveaux** | **noyau formel** (`Noyau`/`RSNFormel` : tri-état `prouve`/`refute`/`inconnu`, égalité, ordre, différence, implication, modus ponens, **preuves vérifiées**, `degre=None`) ; **faits flous** (degrés, falsificateur `ce_qui_le_refuterait`, composition Zadeh min/max **jamais promue**) ; **affirmations** (contexte `{texte, span, langue, version, source_id}` validé, provenance, id = sha256 du corps seul) | **5/5** adaptateurs conformes, noyau **18/18** (4 preuves invalides refusées), flou **0,40 ET / 0,55 OU**, **36/36** falsificateurs, **36 occurrences / 34 ids** |
| **N3 — pensée** | `N3Pensee` + `MoteurRSN` sur `VueSansSurface` (texte/langue retirés) ; requêtes RSN rôle+filtres ; **multi-saut** `profondeur: N` (chaîne toit→maison→colline, degré = min des pas) ; refus `inconnu` | **29/29** requêtes dont **4 chaînes multi-sauts**, **24/24** questions naturelles bout en bout, **20/20 + 3/3 chaînes hors gold**, **34/34** contextes sans surface, **29/29** identiques contextes masqués, déterminisme `8a9239d99e0463a5`, table vide **29/29** `inconnu`, permutation **3/29**, sans prédicats **18/29**, boucle fixpoint 54 pas |

**Contrôles négatifs** : preuves invalides / règles inconnues / prémisses non prouvées → `refuse` ; span hors bornes → `RSN_CONTEXTE` ; flottant dans le corps → refus ; texte vide / notation malformée → `RefusSurface` ; rôles permutés → effondrement. Le manifeste déc
… [2554 caractères tronqués]

### Tour 6 — continue jusqu'à demain 8h

*216 appels d'outils.* Actions notables :

- bash — Check time, GPU and native checkpoints
- create_goal
- bash — Read SFT native tool
- bash — Inspect N4 logs and native generation tool
- bash — Check GPU processes and available checkpoints
- bash — Probe clean parsing rates for synthetic RSN corpus templates
- bash — Create N1 neural module and generate synthetic RSN corpus
- bash — Inspect generated corpus sizes and lengths
- bash — Fix lexical corpus generation and regenerate
- bash — Add batched eval and CPU smoke test
- bash — Run CPU smoke test of SFT/eval with torch env
- bash — Capitalize corpus surfaces and regenerate
- bash — Clean module and add pure-Python test
- bash — Generate larger N1 neural corpus
- … et 177 autres

**Synthèse produite :**

⏵ Campagne de nuit terminée à 08 h : N1 neural q28, passe complète verte, tout est committé et poussé

**Nuit 15 → 16/12 : model natif à trois niveaux — le neural est branché en N1.** Tout est mesuré, écrit, committé et poussé sur `s/v7` jusqu’à `f650c7164` ; arbre propre, `origin/s/v7` à jour.

\## Résultat principal — N1 neural q28 (surface française → `RSN1`)

SFT de `drave-n0` q28 142 M sur un corpus synthétique de phrases simples (4 puis 5 gabarits, cible RSN neutre du bloc classique) :

| run | aléatoire | lexical (mots tenus) | F1 faits |
|---|---:|---:|---:|
| **q28 lr 5e-5 · 16k pas (grand)** | **1000/1000 · 100 %** | **1382/1392 · 99,28 %** | 1,0 / 0,9975 |
| q28 graine 2 · lr 5e-5 · 16k | 400/400 · 100 % | 397/400 · 99,25 % | 1,0 / 0,9974 |
| q28 lr 1e-4 · 8k (grand) | 992/1000 · 99,2 % | 1342/1392 · 96,4 % | 0,9962 / 0,9845 |
| 34 M lr 1e-4 · 4k (grand) | 987/1000 · 98,7 % | 1291/1392 · 92,74 % | 0,9953 / 0,9705 |
| q28 lr 1e-4 · 8k (petit) | 397/400 · 99,25 % | 370/400 · 92,5 % | 0,9964 / 0,9655 |
| q28 lr 2e-4 · 8k (grand) | 389/400 · 97,25 % | 325/400 · 81,25 % | 0,9891 / 0,9082 |
| q28 lr 1e-4 · 32k seed 3 | 994/1000 · 99,4 % | 884/1000 · 88,4 % | 0,9978 / 0,9451 |

- **Bout en bout N1 neural → N2 → N3** : **400/400 (100 %)** réponses exactes (meilleur modèle) ; 34 M / lr 1e-4 : 397/400 (99,25 %) et 95,75 % sur le lexical complet ; **5ᵉ gabarit `trans_lieu` (4 faits)** : 99,4 % aléatoire, **250/250 bout en bout**.
- **Gabarit tenu** (`est_lieu` jamais vu à l’entraînement) : **83,5 %** exact, parse 100 %, F1 0,915.
- **Contrôles négatifs** : q28/34 M sans SFT **0/50** exact et 0 parse ; QA sans SFT **0/100** ; `lr 2e-4` et 32k dégradent le lexical (81,25 % / 88,4 %) ; lexical complet à 99,28 % (pas 100 %).
- **Négatif naturel nommé** : sur les **61 phrases réelles** riches, le meilleur modèle N1 neural ne fait que **2/61 exact** (parse 85,25 %, F1 0,075). Un **corpus riche** (adjectifs, passé composé, relatives, pluriel, négation, adverbes) atteint **99,17 % (476/480)** en gabarit mais reste **1–3/61** exact hors gabarits (parse 88–95 %, F1 0,086–0,096) : enrichir les gabarits ne remplace pas un corpus naturel.
- **N3 neural direct (question → réponse)** : ~**15 %** (q28 14,6–16,45 %, 34 M 14,8 %) contre **100 %** pour le N3 symbolique → **garder N2/N3 symboliques** et brancher le neural en N1.

\## Validation finale

- **Passe complète du 16/12 (00 h 32 → 02 h 27)** : **99 portes, 96 vertes, 3 rouges** — `porte-indice` (851 s) et `porte-melan
… [1474 caractères tronqués]

### Tour 7 — ensuite?

**Synthèse produite :**

⏵ Proposition de la suite : N1 neural sur texte naturel, puis intégration et N2

**La priorité évidente** : le N1 neural est très bon **dans les gabarits** (100 % aléatoire, 99,28 % lexical) mais faible **hors gabarits** (2/61 phrases réelles). Donc la suite utile n’est pas un énième réglage de lr/seeds, c’est un **corpus naturel**.

\## 1. N1 neural sur texte naturel (le chantier principal)

- **Constituer un corpus français naturel** à partir des données déjà présentes (`data/udhr/…`, textes disponibles) ; le passer dans le **N1 classique** pour obtenir les cibles RSN neutres ; dédupliquer, garder les phrases encodables, viser **2 000–5 000 phrases**.
- **Découper par document** (pas par phrase) et garder les **61 phrases réelles** comme test hors gabarits, strictement disjointes.
- Mélanger un peu de corpus synthétique pour ne pas oublier les gabarits ; SFT q28 `lr=5e-5`, 16k pas, + contrôle 34 M et q28 sans SFT.
- **Mesurer** : exact/parse/F1 sur les 61 phrases réelles, sur le test aléatoire naturel, sur le lexical et sur les gabarits ; bout en bout N1 neural → N2 → N3.
- **Critère de succès à fixer avant le run** : par exemple exact réel ≥ 50 %, parse ≥ 95 %, F1 ≥ 0,5, sans perte sur le banc à trois niveaux. Si ça reste bas, faire l’analyse des erreurs (relatives, possessifs, pronoms, coordination) avant d’entraîner davantage.

\## 2. Intégration propre dans le modèle à trois niveaux

- Ajouter un `N1Neural` chargeable (checkpoint q28) et une option `--n1-neural` dans `ModeleNatif3Niveaux`, avec **repli sur le N1 classique** si la sortie est malformée.
- Vérifier le contrat : N3 toujours sans surface, N2/N3 inchangés, déterminisme, refus `inconnu` ; ajouter le contrôle à `porte-trois-niveaux` et une fiche/JSON.
- Garder le N1 classique comme **défaut** tant que le neural naturel n’a pas prouvé sa supériorité.

\## 3. Ensuite seulement : N2 neuronal

- Plongement des faits/affirmations ou sonde sur les états cachés de q28, entraînée sur les paires RSN déjà mesurées ; comparer au noyau symbolique sans le remplacer.
- Préalable : le N1 neural naturel doit être stable et mesuré.

\## 4. File d’attente / hygiène

- Nettoyer les dépassements de budget de contexte (`reports/README.md` 4 708 mots, T0 4 407/4 000, `AGENTS.md` 1 212/1 200) — sans toucher au contenu utile.
- Décisions humaines en attente : J4 (adjudication des rôles), 26 signatures V14 Panini, gold de pensée B13, scans R4.4, re-pin `porte-n2.sh` (2,7856 vs 2,6835).

**Ma recommandation** : enchaîner
… [250 caractères tronqués]

### Tour 8 — continue en autonomie jusqu'à 17h

*106 appels d'outils.* Actions notables :

- create_goal
- bash — Inventory natural French data sources
- bash — Probe natural French corpus format and N1 encoding rate
- bash — Inspect literature and UDHR text sources
- bash — Inspect literature corpus and probe N1 natural labels
- bash — Add natural corpus generator and generate natural splits
- bash — Launch natural N1 neural SFT runs on both GPUs
- bash — Check natural run startup and controls
- bash — Wait and check natural SFT start
- bash — Inspect base natural controls and SFT launch
- bash — Check natural SFT progress
- bash — Check natural SFT and eval progress
- bash — Check first natural/mix results
- bash — Check natural eval outcome
- … et 79 autres

**Synthèse produite :**

⏵ 17 h : N1 neural naturel mesuré, critère non atteint, décision et travail committés/poussés

**Bilan de la journée autonome (08 h → 17 h)** : le N1 neural a été confronté au **texte naturel**, avec critère pré-enregistré et contrôle négatif. Le verdict est clair : **le format est appris, la généralisation naturelle non** — **critère non atteint**, le N1 classique reste le défaut, pas d’intégration.

\## Ce qui a été construit

- **Corpus naturel littéraire** (`corpus-naturel`, depuis `data/corpus_litt_propre/{train,val,test}.txt`, cibles = sorties du N1 classique, phrases 30–140 car., `Q+R ≤ 256` octets, **61 phrases réelles exclues**) : 4 000 / 16 000 train, 300/500 val, 300/500 test.
- **Corpus réel** (`corpus-reel`) : **556 phrases uniques** de `gold_reel`, `gold_gele`, `gold.json`, hors 61 phrases d’évaluation (14 exclues), cibles N1 classique ; mélanges avec littérature et synthétique.
- Outil `tools/n1_neural_rsn.py` étendu (`corpus-naturel`, `corpus-reel`), test `test_n1_neural_rsn.py` **6/6** ; `porte-trois-niveaux` verte.
- **31 checkpoints, 109 évaluations** dans `work/n1-neural/` (local, non versionné).

\## Résultats clés

| modèle | littérature exact / F1 | 61 réelles exact / F1 | gabarits random / lexical |
|---|---:|---:|---:|
| q28 sans SFT (contrôle) | 0/100 · 0 | 0/61 · 0 | — |
| N1 gabarits (avant) | — | 2/61 · 0,075 | 100 % / 99,3 % |
| nat_grand_mix (litt. 16k + synth., base) | 5,2 % · 0,245 | 8,2 % · 0,387 | 96,5 % / 98,5 % |
| **nat_grand_continue_mix** (init gabarits + mix) | 4,4 % · 0,247 | **14,75 % (9/61) · 0,431** | **97,5 % / 97,5 %** |
| nat_grand_mix lr 1e-4 | 5,2 % · 0,252 | 9,84 % · **0,4375** | 94,5 % / 94,5 % |
| golds réels seuls | 0 % · 0,053 | 9,84 % · 0,303 | 13,5 % / 10 % (oubli) |

- **Effet données** (4k → 16k, litt. seule) : F1 littérature **0,172 → 0,295**, F1 réel61 **0,228 → 0,395**, exact naturel **1,33 → 5,2 %** : pente positive mais **très loin** du seuil de **50 % exact / F1 0,5** (parse, lui, passe à 95–99,6 %).
- **Oubli catastrophique** sans mélange synthétique (gabarits à 10–13,5 %) ; avec mélange, **97,5 / 97,5 %** conservés.
- **Golds réels seuls** : exact 9,84 % sur les 61 réelles mais littérature effondrée (F1 0,053) — gain de domaine, pas compétence générale.
- **Décision** : **N1 classique reste le N1 par défaut**, pas d’intégration du neural naturel ; le meilleur compromis `q28_nat_grand_continue_mix_16000` est conservé comme **candidat**. Suite : corpus naturel **10× plus divers** et **décodage 
… [1368 caractères tronqués]

### Tour 9 — que reste-t-il a faire

**Synthèse produite :**

⏵ Inventaire de ce qui reste à faire, par priorité

**Notre périmètre N1 est clos et poussé** (critère naturel non atteint, N1 classique reste le défaut). Ce qui reste :

\## 1. Suite directe du N1 neural naturel (priorité n° 1)

- **Corpus naturel 10× plus grand et plus divers** : wiki, presse, UDHR, littérature, plusieurs sources/documents, découpage par document ; aujourd’hui 16 000 phrases issues de la seule littérature + 556 golds réels.
- **Nettoyer/normaliser les cibles du N1 classique** (`qualité`/`qualite`, rôles aberrants, cibles partielles) ou changer de cible ; mesurer l’effet sur l’exact.
- **Décodage structuré par rôles** (étiquetage jeton par jeton, contraintes de format, beam/search) au lieu de la ligne `RSN1` complète, qui rend l’exact stricte très fragile.
- **Élargir le test hors gabarits** au-delà des 61 phrases réelles (nouveau gold tenu à l’écart) et évaluer aussi le bout en bout **N1 neural → N2 → N3** sur le naturel.
- **Intégration `N1Neural` avec repli N1 classique** seulement si le seuil est tenu : aujourd’hui le meilleur compromis est **9/61 exact (14,75 %)**, **F1 0,431**, gabarits **97,5/97,5 %** ; le seuil est **50 % exact / F1 0,5**.
- **N2 neuronal / plongement** : à n’ouvrir qu’après stabilisation du N1 naturel (le N1 classique reste la référence).
- **N3 neural direct** : laissé comme négatif documenté (~15 % vs 100 % pour le N3 symbolique) — ne pas y investir.

\## 2. Reste du chantier natif N

- **N2 / palier 1** : porte propre **2,6835** contre **2,5** — reste **0,1835** (corpus plus large) ; **réécrire le critère du palier 1** (v3 mesuré : q28 passe 2/3 graines, 73 M/34 M 0/3) et **re-pin `porte-n2.sh`** (2,7856 vs 2,6835).
- **N4.9** : arrêt **35/40 exact**, mais **règles inédites 0/20** ; **N4.10** : split par règle **0/20, 0/98** en zéro-shot.
- **N6.6f** : 11 cas / 16/16 numpy+Rust ; reste `v14`, `preuve`.
- **N6.7** : reste déclaration par un **tiers** et OCR **français** (décomposeur anglais).
- **N1 surface réelle** : miroir texte **28/64**, fuite du format RSN v1 (négatif documenté).
- **N5** : gelé par choix.

\## 3. Hygiène et dette

- **Budgets de contexte dépassés** : `reports/README.md` (~4 708 / 2 800), T0 (~4 407 / 4 000), `AGENTS.md` (1 212 / 1 200), `docs/README.md` (1 107 / 1 000), `docs/theorie/carte.md` (1 117 / 1 100) — nettoyage sans perte d’information.
- **Rouges tolérées structurelles** : `porte-indice` (~851 s) et `porte-melange` (~104 s) — à documenter comme telles, pas à corriger sauf besoin.

… [1006 caractères tronqués]

### Tour 10 — fais tout ça en autonomie. utilise toujours des subagents quand c'est possible. On fait le point à 17h, donc continue sa … [80 caractères tronqués]

*237 appels d'outils.* Actions notables :

- bash — Check current time, repo state, active sessions
- create_goal
- bash — Inspect remaining targets and artifacts
- bash — Inspect data sources, N2 reports, N4 scripts
- sous-agent — Corpus naturel 10x divers
- sous-agent — Décodage structuré RSN1
- sous-agent — Adaptateur N1Neural + repli
- sous-agent — N2 porte re-pin et critère
- bash — Inspect N4/N6/N1 surface targets and human questions
- bash — Inspect N4 rule data, N1 surface report, N6.6f tools
- bash — Inspect D translations, instructions data, OCR and decision dossiers
- bash — Inspect D destination and document budgets
- bash — Check D layout, decisions docs, context budget tool
- list_agents
- … et 191 autres

**Synthèse produite :**

⏵ Point de 17 h : toutes les cibles mesurées, écrites, committées et poussées

\## Point du 17/12 à 17 h — bilan autonome

Toutes les cibles restantes ont été exécutées avec **15 sous-agents** en vagues parallèles (2–4 par vague), avec mesures, contrôles négatifs, fiches, JSON, état/roadmap/journal et commits. Synthèse : [`reports/rapport-journee-17-12-autonomie.md`](reports/rapport-journee-17-12-autonomie.md).

\### Résultats par cible

- **N1 neural naturel 10×** — corpus 45 000 paires multi-sources, 1 000 val/test, **500 externes**, mélange 44k (40k nat + 4k synthétique) :
  - base 16k : réel **12/61 (19,67 %)**, F1 **0,474**, gabarits 98/97 % ;
  - continue 24k : réel **13/61 (21,31 %)**, F1 0,474, littérature 5,33 %/F1 0,323, externe 4,6 %/F1 0,294, gabarits 96/97 % ;
  - **32k (lr 2e-5)** : réel 11/61 (18,03 %), **F1 0,5046** (seuil F1 franchi), littérature **32/300 (10,67 %), F1 0,380**, externe **33/500 (6,6 %), F1 0,354**, gabarits **99/96,5 %** ;
  - littérature élargie 1 000 (24k) : **62/1000 (6,2 %)**, parse 99,7 %, F1 0,307.
  - ⚠️ **Critère 50 % exact / F1 0,5 NON atteint** (le F1 seul passe à 32k, l'exact reste 18–21 %). **N1 classique reste le défaut.** Fiche : [`rapport-n1-neural-naturel-10x.md`](reports/rapport-n1-neural-naturel-10x.md).
- **Cibles nettoyées** — normalisation documentée (12,37 % rôles, 14,82 % faits) ; variante 8k → 16k : réel 4 → **9/61**, F1 0,375 → **0,425** ; test F1 0,187 → 0,266 ; externe 0,138 → 0,244. Apprenable mais **reste sous le brut à budget comparable**, non retenue.
- **Décodage structuré RSN1** — grammaire + greedy masqué/beam : parse 100 %, **8/61 exact** (F1 0,373/0,378) contre 9/61 standard (F1 0,431) → **négatif nommé**, ne bat pas le greedy standard ; 9/9 chaînes malformées refusées. Fiche : [`rapport-n1-neural-decode.md`](reports/rapport-n1-neural-decode.md).
- **Intégration avec repli** — `N1Neural` + repli classique : **8/8 tests**, défaut strictement inchangé (22/22, holdout 20/20 + 3/3) ; meilleur checkpoint : 61/61 neural, 0 repli, **13/61 exact, F1 0,4742** ; naturel 30/30 neural, F1 0,347. Fiche : [`rapport-n1-neural-adapter.md`](reports/rapport-n1-neural-adapter.md).
- **N1 surface fuite/miroir** — corps neutres : langue/spans/faits de surface **2 438 → 0**, 171/171 prédications conservées, texte source 0/64 ; **miroir sémantique 28/64 inchangé** ; annotation assistée 64/64 mais non sémantique. Fiche : [`rapport-n1-surface-v2.md`](reports/rapport-n1-surface-v2.md).
- **N4.9 / N4.10** — analogue
… [4879 caractères tronqués]

### Tour 11 — est-on prêt à clore cette session?

*12 appels d'outils.* Actions notables :

- bash — Check session closure readiness
- bash — Inspect session closure conventions and tools
- bash — Inspect session termination rules and current state block
- bash — Inspect closure file format and session block
- bash — Read en-cours header/counts and plan header before closure
- bash — Close session formally and validate
- bash — Validate and commit session closure
- bash — Inspect concurrent closure commit and remaining changes
- bash — Final closure validation checks
- bash — Commit closure journal and verify clean state
- bash — Final git state check after concurrent closure
- bash — Commit and push final journal cleanup

**Synthèse produite :**

⏵ Clôture vérifiée : session prête et formalisée

Oui — **la session est prête à être close, et la clôture est déjà formalisée et poussée**.

\### Ce qui a été fait pour clore
- `journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md` : **`État : terminé`**, prochaine action « clôturée 18/12 — aucune » + section de clôture.
- `journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/cloture.md` créé (bilan complet, commits, limites, vérifications).
- `docs/pilotage/en-cours.md` : session marquée **« clôturée 18/12 »**, 1 851 mots.
- Journaux auto synchronisés et arbre nettoyé.

\### État final vérifié
- `sessions.py --check` et `porte-sessions` : **✅ plans cohérents**, plus aucun mandat périmé.
- `verifie_en_cours` : ✅ — `revue_documentation` : ✅ (**1 143 fiches, 1 620 JSON, 158 docs, 113 portes**).
- Budgets : **T0 3 976 / 4 000 mots** ✅ ; `porte-tableaux`, `porte-document`, `verifie_journal`, `verifier_schemas`, `verifie_etat_a_jour` : ✅.
- Git : **arbre propre**, `HEAD = origin/s/v7 = ce89e8c64` ; commits de clôture `519d48f6e` et `ce89e8c64`.
- Bilan de la session : [`reports/rapport-journee-17-12-autonomie.md`](../../../reports/rapport-journee-17-12-autonomie.md) (toutes les cibles du 17/12 mesurées, fiches/JSON, synthèse et limites).

\### Ce qui reste ouvert — hors session, déjà tracé
N1 seuil 50 % exact / F1 0,5, N2 < 2,5 (manque 0,1835), palier 1 v4, v14, N4.10 0/20, texte brut OCR, Dracula FR, décisions humaines (J4, B13, Panini, R4.4, Windows) et validation/commit du diff Panini par son propriétaire. Tout figure dans `en-cours`, la roadmap et les fiches : **rien ne bloque la clôture de cette session**.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `tools/rsn_atomes.py` | 0 | 2 |
| `tools/rsn_blocs.py` | 1 | 9 |
| `tools/compose_sens.py` | 0 | 1 |
| `tools/drvm_infere.py` | 0 | 1 |
| `tools/porte-rsn.sh` | 0 | 1 |
| `docs/implantation/format-rsn.md` | 0 | 4 |
| `reports/rapport-rsn-blocs.md` | 1 | 0 |
| `reports/README.md` | 0 | 1 |
| `tools/banc_palier1_critere.py` | 1 | 0 |
| `docs/pilotage/natif-plan.md` | 0 | 3 |
| `reports/rapport-palier1-critere.md` | 1 | 0 |
| `reports/rapport-n4-consignes-142m.md` | 2 | 0 |
| `docs/pilotage/backlog/A5.4-fpga.md` | 0 | 1 |
| `reports/rapport-n2-porte-propre-142m.md` | 2 | 0 |
| `reports/rapport-n4-9-terminateur.md` | 1 | 0 |
| `reports/rapport-palier1-critere-v3.md` | 1 | 0 |
| `reports/rapport-n4-10-split-regles.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/integrer_traductions_de.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 1 | 0 |

### Sous-agents lancés

- tour 3 — N6.6f suite manifeste + Rust
- tour 3 — A8.3 non-équivalence du lot
- tour 3 — D 4 traductions manquantes
- tour 5 — RSN trois niveaux fonctionnels
- tour 5 — N1 surface encodeur décodeur miroir
- tour 10 — Corpus naturel 10x divers
- tour 10 — Décodage structuré RSN1
- tour 10 — Adaptateur N1Neural + repli
- tour 10 — N2 porte re-pin et critère
- tour 10 — N4 règles analogues et N4.10
- tour 10 — N1 surface fuite et miroir
- tour 10 — N6.6f preuve moteur et v14
- tour 10 — Budgets documentaires
- tour 10 — N6.7 OCR français
- tour 10 — N2 plongement neuronal
- tour 10 — Confirmation critère palier 1 v4
- tour 10 — N6.6f preuve Rust CIC
- tour 10 — N2 plongement probe
- tour 10 — Inventaire Panini V14 et R4.4
- tour 10 — Docs guide et format RSN

### Commandes exécutées (échantillon)

- **T1** Check git status and recent commits
- **T1** Check active sessions and recent journal
- **T1** Inspect working tree and branch state
- **T1** Inspect modified session files
- **T1** Read session plan and manifest diff
- **T1** Read today's journal entries
- **T1** Check time, GPU and running jobs
- **T1** Read dependency graph
- **T1** Read backlog index
- **T1** Check active sessions and continuity rules
- **T1** Read N2 and N4 backlog fiches
- **T1** List recent reports and search porte propre
- **T1** List gates and read REPRISE
- **T1** Read native plan
- **T1** Read N2 gate and state reports
- **T1** Read pinned corpus report and palier 1 references
- **T1** Search N6.6f references
- **T1** Read palier 1 bench and night reports
- **T1** Read 150m night report and locate q28
- **T1** Locate native training tools and window replay report
- **T1** Review mission and next actions
- **T1** Read Rust parity and RSN gate reports
- **T1** Read composition report and RSN gate script
- **T1** Inspect drave-core crate
- **T1** Inspect corpora and N2 checkpoints
- **T1** Read N2 clean gate report
- **T1** Read three-worlds theory doc
- **T1** Extract roadmap rows for N6, B13, L, S, D
- **T1** Search N6.6f and read three-worlds bench report
- **T1** Check session status and plan
- **T1** Locate B13 documentation
- **T1** Read end of previous session digest
- **T1** Search git history for N6.6f commits
- **T1** Search RSN block specs in docs
- **T1** Read RSN format spec
- **T1** Inspect composition tool and sizes
- **T1** Read DRVM inference engine
- **T1** Read RSN atoms block
- **T1** Read RSN codec and fuzzy calibration
- **T1** Inspect N4 SFT artefacts and script
- … et 998 autres

## 4. Mesures et résultats marquants

- **T1** `2384166c6 A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 %`
- **T1** `[still running after 60000ms; moved to background job bash-382]`
- **T1** `- **T1** `# A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas``
- **T1** `- **T1** `> **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**``
- **T1** `- **T1** `97:| **flux d'activations** | 16,59 Mo / 128 jetons ; 691 337 o par couche ; 99,95 % dense | `TraceFlux::nouveau` `model.rs:2542`, `ecrire` `:2584`, compteur `:2664`, résumé `main.rs:8756` ;`
- **T1** `- **T1** `149:1. **Un chronomètre par couche** dans `forward` (4 postes × 48 couches) : le seul moyen de``
- **T1** `- **T1** `0ea516c VEILLE DES DIAGRAMMES — DÉCOUVERTE TOUTES LES 60 S, SOURCES SUIVIES PAR STAT ; CPU 1,2 % → 0,12 %``
- **T1** `- **T1** `[still running after 60000ms; moved to background job bash-54]``
- **T1** `- **T1** `c09aca423 Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes``
- **T1** `- **T1** `- **Fait** : le **pont FR** (0,4671 contre 0,1557, p 0,0012 ; 319 observables) et la **sonde 3B** (7 dhātu R² +0,239, p 0,001 ; la table bat les regroupements au hasard dès L12) — fiches en `
- **T1** `- Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes" 2>&1 | tail -15`
- **T1** `- A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton)" 2>&1 | tail -8`
- **T1** `- A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache" 2>&1 | tail -8`
- **T1** `- A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids" 2>&1 | tail -6`
- **T1** `- A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %)" 2>&1 | tail -6`
- **T1** `- A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu" 2>&1 | tail -6`
- **T1** `- A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL" 2>&1 | tail -6`
- **T1** `- A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4)" 2>&1 | tail -6`
- **T1** `- A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton)" 2>&1 | tail -6`
- **T1** `- A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 %" 2>&1 | tail -6`
- **T1** `| `session-` | 2026-11-16 03:01 | 0.7 Mo | 162 Ko | 1 | 128 | 173 | 6 | 0 |`
- **T1** `| `session-` | 2026-11-07 10:46 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 01:31 | 1.0 Mo | 229 Ko | 1 | 189 | 214 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 05:21 | 0.7 Mo | 145 Ko | 1 | 149 | 162 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-16 03:27 | 0.9 Mo | 201 Ko | 1 | 190 | 244 | 5 | 0 |`
- **T1** `| `session-` | 2026-11-15 09:44 | 0.7 Mo | 140 Ko | 1 | 141 | 156 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 00:41 | 0.6 Mo | 138 Ko | 1 | 99 | 126 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 11:05 | 1.1 Mo | 226 Ko | 1 | 186 | 230 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 05:43 | 0.7 Mo | 147 Ko | 1 | 121 | 138 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:40 | 0.7 Mo | 113 Ko | 1 | 97 | 102 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 22:35 | 1.0 Mo | 179 Ko | 1 | 148 | 177 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 23:43 | 1.0 Mo | 248 Ko | 1 | 257 | 287 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-23 11:34 | 0.0 Mo | 13 Ko | 1 | 6 | 1 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-14 03:46 | 0.7 Mo | 134 Ko | 1 | 81 | 114 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 03:18 | 0.7 Mo | 162 Ko | 1 | 131 | 155 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-15 02:15 | 0.7 Mo | 160 Ko | 1 | 92 | 156 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-07 12:41 | 1.0 Mo | 250 Ko | 1 | 214 | 245 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:27 | 0.7 Mo | 132 Ko | 1 | 111 | 120 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-16 04:11 | 0.2 Mo | 53 Ko | 1 | 35 | 44 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 04:35 | 0.7 Mo | 138 Ko | 1 | 136 | 155 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 07:43 | 0.3 Mo | 70 Ko | 1 | 44 | 57 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-13 22:59 | 0.7 Mo | 116 Ko | 1 | 98 | 115 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-14 00:58 | 0.7 Mo | 191 Ko | 1 | 153 | 192 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 14:13 | 0.6 Mo | 117 Ko | 1 | 111 | 123 | 2 | 0 |`
- **T1** `| `session-` | 2026-11-14 01:48 | 0.7 Mo | 148 Ko | 1 | 128 | 154 | 3 | 0 |`
- **T1** `| `session-` | 2026-11-07 10:48 | 0.0 Mo | 12 Ko | 1 | 5 | 0 | 0 | 0 |`
- **T1** `| `session-` | 2026-11-15 12:05 | 0.7 Mo | 153 Ko | 1 | 115 | 136 | 1 | 0 |`
- **T1** `| `session-` | 2026-11-15 23:16 | 0.5 Mo | 129 Ko | 1 | 103 | 121 | 0 | 0 |`
- **T1** `Total : 477.1 Mo de traces brutes.`
- **T1** `| `c4796573` | 2026-11-05 13:16 | 0.9 Mo | 139 Ko | 1 | 106 | 129 | 1 | 0 |`
- **T1** `| `c51298dc` | 2026-12-01 15:03 | 0.6 Mo | 115 Ko | 1 | 75 | 101 | 1 | 0 |`
- **T1** `| `c5910cba` | 2026-11-05 21:12 | 0.8 Mo | 132 Ko | 1 | 97 | 105 | 0 | 0 |`
- **T1** `-| `c6ec667f` | 2026-12-13 21:40 | 2.2 Mo | 436 Ko | 6 | 443 | 487 | 1 | 0 |`
- **T1** `+| `c6ec667f` | 2026-12-13 21:40 | 2.3 Mo | 439 Ko | 6 | 445 | 488 | 1 | 0 |`
- **T1** `| `c776b71f` | 2026-09-30 18:36 | 0.7 Mo | 82 Ko | 1 | 35 | 54 | 0 | 0 |`
- **T1** `| `c7e46dba` | 2026-11-18 08:58 | 0.6 Mo | 136 Ko | 1 | 73 | 102 | 0 | 0 |`
- **T1** `| `caaf3018` | 2026-11-02 16:16 | 3.0 Mo | 599 Ko | 34 | 635 | 624 | 4 | 0 |`
- **T1** `| 00:22 | `4fddf1822` | A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids | `en-cours.md`, `roadmap.md`, `README.md` (+9) |`
- **T1** `| 02:30 | `27ccfb438` | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu | `en-cours.md`, `roadmap.md`, `README.md` (+9) |`
- **T1** `| 02:43 | `b648a89da` | A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL | `en-cours.md`, `roadmap.md`, `README.md` (+8) |`
- **T1** ``−0,03 %` · `×1,64` · `÷4,4` · `0,247 Go` · `0,247` · `2,12 %` · `3,12 %` · `−32,0 %` · `+0,12 %` · `+0,4 %` · `× 4``
- **T1** `| 10:34 | `2384166c6` | A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 % | `en-cours.md`, `README.md`, `distribue.md` (+9) |`
- **T1** ``1,90 %` · `0,01 %``
- **T1** `| 02:25 | `d26cfbf56` | A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %) | `en-cours.md`, `README.md`, `distribue.md` (+9) |`
- **T1** `| 02:49 | `591b0816e` | A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4) | `en-cours.md`, `README.md`, `distribue.md` (+10) |`
- **T1** ``+2,45 %` · `× 4` · `2 %` · `84,6 %` · `61,4 %``
- **T1** `| 00:10 | `b9897a50e` | A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton) | `en-cours.md`, `roadmap.md`, `main.rs` (+11) |`
- **T1** `| 00:17 | `3c9f1c845` | A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache | `en-cours.md`, `roadmap.md`, `main.rs` (+11) |`
- **T1** `| 10:31 | `8ccd0643a` | A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton) | `en-cours.md`, `README.md`, `distribue.md` (+9) |`
- **T1** ``85,1 %` · `20 %` · `26,5 ms` · `32 jetons` · `4 jetons` · `−29,5 %` · `1,097 Go` · `1,097` · `0,773` · `2 %` · `84,6 %` · `232 ms``
- **T1** `| 00:10 | `b9897a50e` | A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton) |`
- **T1** `| 00:17 | `3c9f1c845` | A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache |`
- **T1** `| 00:22 | `4fddf1822` | A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids |`
- **T1** `| 02:25 | `d26cfbf56` | A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %) |`
- **T1** `| 02:30 | `27ccfb438` | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu |`
- **T1** `| 02:43 | `b648a89da` | A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL |`
- **T1** `| 02:49 | `591b0816e` | A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4) |`
- **T1** `0, Quadro RTX 5000, 1434 MiB, 16384 MiB, 10 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %`
- **T1** `fragment répété (`**the` : **90 %** puis **98 %** des mots), un **délai inter-token** qui monte`
- **T1** `(11 ms → 81 s).`
- **T1** `Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a`
- **T1** `refait le mètre : corpus dédupliqué (−22,2 % de texte), split par chunks, **0 % de fuite** ; la`
- **T1** `Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.`
- **T1** `≥ 80 % des instructions tenues sur des **consignes courtes non vues, sans document** ; refus explicite ; pas de fuite.`
- **T1** `| 1 | **le FFN des vrais natifs en listes** | le codec + les checkpoints | 1 min | **0,571 b/poids** à 10 % (×3,5 le ternaire dense), **0 hub** | ✅ [mesuré](../../reports/rapport-listes-modele-natif.m`
- **T1** `| 2 | **le 11,3 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 67 min GPU | bpb contre dense à pas égaux | ✅ [fait](../../reports/rapport-natif-listes-12m.md) : **+10,8 %** à 10 %, le préfix`
- **T1** `| 4 | **quantifier le dense non-FFN** | un quantificateur 8 bits + la PPL | 1 nuit CPU | le fichier : ×4,4 → ×15 | ⏳ |`
- **T1** `| 6 | **le noyau creux** (2:4, tuilage) | un banc GEMV contre BLAS | 1 jour | le temps : aujourd'hui **×0,5** (les listes perdent) | ⏳ |`
- **T1** `- **le gain des listes est un gain d'octets, pas de temps** : à 10 % de densité, un GEMV`
- **T1** `qu'un noyau dédié pourrait gagner ×3 — c'est un chantier de **noyau**, pas de format ;`
- **T1** `- **le fichier ne gagne que ×4,4** tant que le reste est en f32 : sans la ligne 4, on`
- **T1** `| **`propre512-8k.pt`** | **34 301 224** | **rope** | `data/corpus_propre/train.txt` (3,24 Mo) | **2,7856** | **le checkpoint de la porte** |`
- **T1** `| recette | 8 000 pas × 8 × 512, lr 3e-4, graine 1, init `work/n2j/base-wiki-45m.pt` |`
- **T1** `| val, exécution 1 | **2,7856** | 8 lots × 16 fenêtres, canal fourni |`
- **T1** `| permuté, graine 0, **même canal** | **1 636,1104** | contrôle négatif : la PPL monte de ×587 |`
- **T1** `| `work/n2d/`, `work/n2i/` | 633 Mo, 316 Mo | les premières bases et le corpus élargi |`
- **T1** `| N2.ac, production 1 Go | `work/n2ac/mix-60k.pt` | 02/11 13:23 | 130,89 | 34,30 M | 60 k × 128 | 3,3556 |`
- **T1** `| 200 000 pas | `work/n2ac/mix-200k.pt` | 02/11 19:33 | 130,89 | 34,30 M | 200 k × 128 | 2,9801 |`
- **T1** `| fenêtre 512 (61,4 Mo) | `work/n2ac/mix512-15k.pt` | 02/11 20:54 | 130,89 | 34,30 M | 15 k × 512 | 2,7312 |`
- **T1** `| fenêtre 1 024 (61,4 Mo) | `work/n2ac/mix1024-7.5k.pt` | 02/11 21:50 | 130,89 | 34,30 M | 7,5 k × 1 024 | 2,6579 |`
- **T1** `| production 1 024, 30 k | `work/n2ac/mix1024-30k.pt` | 03/11 02:45 | 130,89 | 34,30 M | 30 k × 1 024 | 2,4828 |`
- **T1** `| production 1 024, 60 k | `work/n2ac/mix1024-60k.pt` | 03/11 17:22 | 130,89 | 34,30 M | 60 k × 1 024 | 2,4038 |`
- **T1** `| **porte propre — val** | **`work/n2ac/propre512-8k.pt`** | **03/11 02:01** | **130,89** | **34,30 M** | **8 k × 512, init wiki** | **3,3639** |`
- **T1** `| porte — bras court | `work/n2ac/propre128-32k.pt` | 03/11 02:33 | 130,89 | 34,30 M | 32 k × 128, init wiki | 3,4500 |`
- **T1** `| capacité 11,47 M | `work/n2ac/propre-1147m-512z.pt` | 03/11 13:49 | 45,12 | 11,82 M | 8 k × 512, aléatoire | 3,3650 |`
- **T1** `| capacité 21,65 M | `work/n2ac/propre-2165m-512z.pt` | 03/11 14:10 | 82,62 | 21,65 M | 8 k × 512, aléatoire | 3,4394 |`
- **T1** `| capacité 34,30 M | `work/n2ac/propre-3430m-512z.pt` | 03/11 14:35 | 130,89 | 34,30 M | 8 k × 512, aléatoire | 3,4682 |`
- **T1** `| **le plus récent** | **`work/n2ac/rope2048-20k.pt`** | **04/11 21:09** | **130,89** | **34,30 M** | **20 k × 2 048, init 10 k** | **2,4953** |`
- **T1** `8 000 pas × 8 × 512, lr 3e-4, graine 1, perte finale 0,8525, **26 min** de GPU. Le plus récent`
- **T1** `(`rope2048-20k.pt`) est un modèle du **grand corpus** (`data/wiki_fr/propre/train.txt`, 186 Mo),`
- **T1** `(831 Mo, pas vs texte, mélange, 200 k), `r11`, `fenetre`, `fenetre-r1`, `r12-2048`,`
- **T1** `reports/README.md:52:| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — le banc à trois colonnes : N (PPL 2,40, `mots` 0,0190), F (τ 0,01, couverture 90,4 %), M (sac 8/8, or`
- **T1** `(90 000). Le palier 1 reste **derrière de ~2-3 %** — dans la bande de variance (4,7 %), mais sans`
- **T1** `zéro** : les onze tranches rejouent le **même échantillon de 80 000 fenêtres** (~82 Mo), pas 900 Mo`
- **T1** `train du palier 1 (~20 %) : les deux corpus viennent de la même base, avec des découpages`
- **T1** `4. **Le val littérature** (11 livres Wikisource, 8,76 Mo, `work/vals/litterature_val_1m.txt`) donne`
- **T1** `| nb11 | `wiki_big` (831 Mo) | 110k | **6,8349** | 4,0443 | **2,7227** (`wiki_big`) |`
- **T1** `résumés tenu à l'écart — `wiki_big` (831 Mo) comme le palier 1 (3,69 Go). **4,4 fois plus de`
- **T1** `> **3,038** : **v1 est 6,4 % meilleur sur la PPL**, mais **v2 gagne le top-20 final** (0,948 contre`
- … (tronqué)

## 5. Erreurs rencontrées

48 sorties en erreur ou divergentes. Les premières :

- **T1** : digest.md rapport.md session.v4.jsonl.zstd ---  journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md | 2 +-  tools/structures                                                 | 0  9 files c
- **T1** : tools/porte-drvm-listes.sh tools/porte-n3-court.sh tools/porte-n3-moteurs.sh tools/porte-n3-route.sh tools/porte-n3-variante.sh tools/porte-rsn.sh --- [exit code: 1]
- **T3** : 2026-12-15 10:36:20 pas   5750 · perte 0.8962 · PPL val 3.581 · 3853 s pas   6800 · perte 0.8712 · PPL val 3.573 · 3853 s [exit code: 2]
- **T3** : 1937538       03:16  3.2 python3 work/livres_paralleles/collecter_traductions_restantes.py --- D files --- total 108 drwxr-xr-x. 1 stephane stephane    56 15 déc 11:11 cache_pgde drwxr-xr-x. 1 stephan
- **T3** : 2026-12-15 11:19:10 -rw-------. 1 stephane stephane 8350 15 déc 11:18 reports/rapport-a83e-lot.md [exit code: 2]
- **T5** : jeux-langues-mesures.json jeux-maitres-mesures.json jeux-mesures.json rapport-jeux-symboliques.md === rapport jeux === reports/rapport-jeux-symboliques.md [exit code: 1]
- **T5** : 2026-12-15 14:53:31  M journal/README.md  M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md  M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md  M journal/sessions/MANI
- **T5** : 2026-12-15 14:56:10 ?? tools/tests/trois_niveaux/ [exit code: 2]
- **T5** : 2026-12-15 14:56:48 -rw-r--r--. 1 stephane stephane 8988 21 nov 20:57 tools/rsn_interface.py ?? tools/n1_surface.py ?? tools/tests/trois_niveaux/ [exit code: 2]
- **T5** : --- tests --- [exit code: 2]
- **T5** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", line 675, in <module>     main()     ~~~~^^   File "/home/stephane/
- **T5** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", line 676, in <module>     main()     ~~~~^^   File "/home/stephane/
- **T5** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", line 679, in <module>     main()     ~~~~^^   File "/home/stephane/
- **T5** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", line 684, in <module>     main()     ~~~~^^   File "/home/stephane/
- **T5** : === Modèle natif à 3 niveaux === N1 prédications exactes : {'n': 5, 'total': 5} N1 corps neutres        : {'n': 15, 'total': 15} N1 variantes            : {'n': 11, 'total': 11} N1 miroir naturel     

## 6. Commits

- N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas" 2>&1 | tail -15
- N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête" 2>&1 | tail -4
- N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé" 2>&1 | tail -3
- N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés" 2>&1 | tail -4
- N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris)" 2>&1 | tail -3
- N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40" 2>&1 | tail -3
- N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un accident de tirage" 2>&1 | tail -3
- N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,930
- journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés" 2>&1 | tail -3
- politique — modèle deepseek-flash (README, llm.py, retro_traduction.py)" 2>&1 | tail -2 && git push origin master 2>&1 | tail -2
- journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash" 2>&1 | tail -3; git status --short | head
- plan — journée du 2026-12-15 hors FPGA : N2 contrôles 142 M, N4 arrêt, critère v3, N6.6f manifeste/Rust, A8.3, D" 2>&1 | tail -3
- N — critère palier 1 v3 pré-enregistré (5 prompts, 3 graines, boucle 12 o) ; N4.9 --terminateur dans sft_natif" 2>&1 | tail -3
- N — matin 15/12 : critère palier 1 v3 (q28 PASSE 2/3 graines), N4.9 arrêt (exact 35/40), N2 contrôles (aléatoire 2,9612, lr 2e-4 2,8170 ; 2,6835 reste le meille
- N4.10 — split par règle : 20/20 et 98/98 sur les règles vues, 0/20 et 0/98 sur les règles tenues (zéro-shot)" 2>&1 | tail -3
- N/A/D — 15/12 : N6.6f suite (manifeste rsn + Rust, 16/16, porte-rsn 11 cas), A8.3e (lot aligné 0,00 %, porte-flux unifié 61,9920), D (3/4 traductions DE vérifié
- Portes — passe complète 15/12 : 98 portes, 95 vertes, 3 rouges (indice/melange tolérées ; tableaux corrigé et rejoué vert) ; références et lignes L/B13 rafraîch
- N — modèle natif à trois niveaux fonctionnels (N1 surface, N2 RSN noyau/faits/affirmations, N3 pensée) : 16/16 critères, porte-trois-niveaux verte (99e porte) ;
- N — modèle 3 niveaux, extension : questions naturelles surface→RSN 12/12 (36/36 variantes, 6/6 refus), bout en bout N1→N2→N3 12/12 ; banc 20/20 critères" 2>&1 |
- N — modèle 3 niveaux étendu : 10 phrases / 30 faits / 24 requêtes / 24 questions naturelles, N1 neutre réel 61/64, 21/21 critères ; porte verte" 2>&1 | tail -3
- Portes — passe complète soir 15/12 : 99 portes, 96 vertes, 3 rouges (indice/melange tolérées ; porte-lecteur corrigée et rejouée verte) ; porte-trois-niveaux ve
- N — guide d'utilisation du modèle natif à trois niveaux (contrat, API, commandes, mesures, limites)" 2>&1 | tail -3
- N — validation hors gold du modèle 3 niveaux : 5 phrases / 10 questions nouvelles → 10/10, test dans porte-trois-niveaux" 2>&1 | tail -3
- N — validation hors gold du modèle 3 niveaux : 5 phrases / 10 questions nouvelles → 10/10, test dans porte-trois-niveaux" 2>&1 | tail -3
- N — pensée multi-saut : chaîne toit→maison→colline (profondeur 2/3/5, degré min), 29 requêtes, 22/22 critères ; hors gold 10/10" 2>&1 | tail -3
- N — validation hors gold étendue : 10 phrases, 20 questions, 3 chaînes → 20/20 + 3/3 ; fiche, guide et porte à jour" 2>&1 | tail -3
- N — banc à trois niveaux robuste sans le sous-module tools/structures (corpus réel optionnel)" 2>&1 | tail -3
- N — prérequis tools/structures documenté (rôles), erreur claire de composition sans le sous-module" 2>&1 | tail -3
- N — manifeste déclaratif du modèle 3 niveaux (N1 surface → N2 RSN → N3 pensée) + porte et guide à jour" 2>&1 | tail -3
- N1 neural — préparation : corpus synthétique surface→RSN1, SFT q28/34M, évaluations (exact, lexical, gabarit, bout en bout, QA)" 2>&1 | tail -3
- N — N1 neural q28 : surface→RSN1 100 % (1000/1000) aléatoire, 99,28 % (1382/1392) lexical à lr 5e-5 16k ; 5ᵉ gabarit 99,4 % ; gabarit tenu 83,5 % ; bout en bout
- N1 neural — hors gabarits réels 2/61 (négatif nommé) et réplication graine 2 (400/400 aléatoire, 397/400 lexical) ; fiche, JSON et docs à jour" 2>&1 | tail -3
- N1 neural — corpus riche (adjectifs, passé composé, relatives, pluriel, négation, adverbes) : 99,17 % en gabarit, mais 1–3/61 exact hors gabarits (parse 88–95 %
- État — budget 2 000 mots après le résultat N1 neural" 2>&1 | tail -2 && git push origin s/v7 2>&1 | tail -1; ps -p $(cat work/portes/lancer_passe_nuit.pid) -o p
- N1 neural — test du générateur riche (4/4 tests sans torch) dans la porte 99" 2>&1 | tail -3; git push origin s/v7 2>&1 | tail -2; git status --short | head -10
- Portes — passe complète 16/12 : 99 portes, 96 vertes, 2 rouges tolérées (indice 851 s, melange 104 s) ; porte-tableaux corrigée au 16/12 et rejouée verte ; port
- Clôture nuit 15→16/12 — journal auto, heartbeat et état à 07 h 30 ; N1 neural q28 : 100 % (1000/1000) aléatoire, 99,28 % (1382/1392) lexical, bout en bout 400/4
- test" $PATHS 2>&1 | head -25; echo "--- staged other ---"; git diff --cached --name-only | wc -l
- dry" $PATHS 2>&1 | head -30; echo "--- staged total ---"; git diff --cached --name-only | wc -l
- N — N1 neural sur texte naturel : F1 0,295 (littérature 500) / 0,395 (61 réelles), exact 5,2–9,8 %, parse 95–99,6 % ; gabarits 96,5/98,5 % avec mélange, oubli 1
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 /tmp/refresh_hb.py; python3 - <<'PY' from pathlib import Path import re p=Path('journal/sessions/5bf
- N — N1 neural naturel, variantes finales : init gabarits + mélange = 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 % ; lr 1e-4 mix base : F1 0,4375, exact 
- Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel : critère non atteint, meilleur compromis 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 
- 17/12 — N1 neural naturel 10× 13/61 (F1 0,474), N4.9 analogues 9/20, N6.6f preuve Python+Rust 42/42, N2 2,6835 / v4 non validé, N6.7 OCR FR, N2 plongement, D 3/
- 17/12 — passe complète 112 portes : 109 vertes, 2 rouges tolérées (indice, melange), porte-sessions rouge de circonstance corrigée et rejouée verte ; porte-rsn 
- 17/12 — norm16 9/61 F1 0,425 + littérature 1000 6,2 %/F1 0,307 ; adaptateur meilleur checkpoint 13/61 F1 0,474 ; synthèse journée 17/12 ; T0 3 994, budgets vert
- 17/12 — N1 naturel 10× : variante 32k réel 11/61 F1 0,505, littérature 32/300 10,67 % F1 0,380, externe 33/500 6,6 % F1 0,354 ; F1 seul franchi, critère 50 % no
- 17/12 — sous-ensemble final rsn n2 n3 24/24 vertes après commits concurrents A6.2/I12 ; références + plan" > /tmp/commit_final.log 2>&1; echo "commit=$?"; tail 
- Clôture session 5bfd42e1 (non-FPGA/N6.6f) — bilan 17/12, cloture.md, état clôturé 18/12 ; T0 3976, revue/sessions/état verts" > /tmp/commit_cloture.log 2>&1; ec
- 18/12 — journal de clôture session 5bfd42e1 (digests, rapports, thèmes) ; état et sessions verts" > /tmp/commit_journal.log 2>&1; echo "commit=$?"; tail -4 /tmp
- 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre" > /tmp/commit_journal2.log 2>&1; echo "commit=$?"; tail -4 /tmp/commit_journal2.log; if git 

