# Session 3133b0ff — Clarifier le dossier docs pour efficacité

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3133b0ff-561f-41d4-9134-ed8afc4a55b0` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 13:01 |
| Durée | 10.0 h |
| Tours | 5 |
| Messages | 390 |
| Appels d'outils | 414 |
| Fichiers touchés | 2 |
| Commandes | 351 |
| Sous-agents | 12 |
| Commits | 19 |
| Compactages de contexte | 0 |

## Objectifs déclarés

- **create** — Rendre la documentation de Drave immédiatement utilisable, sans confusion, par un nouveau collaborateur humain et par un nouvel agent IA : chemins d'entrée explicites, vocabulaire et identifiants définis, état et chantiers lisibles, workflow de contribution et de commit vérifié, routing des tâches c
… [228 caractères tronqués]
- **complete** — Rendre la documentation de Drave immédiatement utilisable, sans confusion, par un nouveau collaborateur humain et par un nouvel agent IA : chemins d'entrée explicites, vocabulaire et identifiants définis, état et chantiers lisibles, workflow de contribution et de commit vérifié, routing des tâches c
… [228 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — assure-toi que tout est clair dans le dossier docs pour qu'on soit efficace

**Tour 2** — la documentation est-elle facile à comprendre ? Un nouvel utilisateur s'y retrouve-t-il rapidement et est en mesure d'apprivoiser rapidement les notions nécessaires pour comprendre les chantiers actifs?

**Tour 3** — go

**Tour 4** — continue d'améliorer la documentation. prends le temps qu'il faut pour que ce soit parfait. Oui, continue tant que c'est perfectible. Il faut être capable d'intégrer un nouveau collaborateur rapidement et qu'un nouvel agent ia s'y retrouve efficacement sans aucune confusion possible.

**Tour 5** — <goal_round> Objective: "Rendre la documentation de Drave immédiatement utilisable, sans confusion, par un nouveau collaborateur humain et par un nouvel agent IA : chemins d'entrée explicites, vocabulaire et identifiants définis, état et chantiers lisibles, workflow de contribution et de commit vérifié, routing des tâches complet, cohérence des chiffres et des dates. Chaque amélioration est vérifi … [698 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — assure-toi que tout est clair dans le dossier docs pour qu'on soit efficace

*150 appels d'outils.* Actions notables :

- bash — List repo root, docs, and tools
- bash — Show git status and recent history
- read
- bash — Find documentation review tools
- bash — Run documentation review
- bash — Check document sizes
- bash — Verify schemas and tables
- bash — Verify en-cours and journal format
- bash — Inventory docs markdown files by folder and size
- bash — Read the filing method doc
- bash — Grep for fixed counter claims
- bash — Check glossary count and stale counters
- bash — Count gate scripts and read gates doc
- bash — Read passages with stale counters
- … et 127 autres

**Synthèse produite :**

⏵ Bilan de l'audit documentaire et du commit de clôture

Audit terminé, corrections committées. Voici ce qui bloquait et ce qui est maintenant garanti.

\## Ce que l'audit a trouvé

Les vérificateurs de contenu passaient (`revue_documentation`, `porte-tableaux`, `verifier_schemas`, `verifie_en_cours`, `verifie_journal`), mais :

- **3 budgets de contexte dépassés** : `docs/README.md` 1 022 mots (max 1 000), `roadmap.md` 9 559 (max 9 000), `references-non-regression.md` 2 605 (max 2 500).
- **Des compteurs périmés un peu partout** : 49, 83, 82 portes ; 316 fiches de glossaire (il y en a 335) ; 583 fichiers ; « 1 h 34 » de passe ; SVG des portes et carte des chantiers.
- **Une roadmap devenue une chronique** : 9 559 mots, un « ordre du jour » daté du 16/11, des cellules de 500 mots (B13, N2), et des contradictions (A2.6 « bloqué » alors que clos, A6.2 « bloqué » alors que mesuré, N2 sous 2,5 alors que la question était encore ouverte).
- **Des références de non-régression fausses** : dernière passe annoncée 93/90/3 alors que le registre du 25/11 donne **94 portes, 91 vertes, 3 rouges**.
- **35 documents vivants absents de la carte**, dont 10 pages d'implantation ; 3 ancres cassées ; `docs/produit/` absent de la taxonomie.
- **Des documents datés non marqués** (`chantiers.md`, `plan-travail.md` au 02/11 ; `semaine-autonome.md` au 14/11) présentés comme courants.

\## Ce qui a été corrigé

| fichier | avant | après |
|---|---:|---:|
| `docs/README.md` | 1 022 mots, 316 fiches | **993 mots, 335 fiches**, docs manquants ajoutés, docs datés marqués |
| `docs/pilotage/roadmap.md` | 9 559 mots | **5 410 mots** ; chronique 14–16/11 archivée, ordre du 25/11, contradictions levées, ancre `#programme-r` réparée |
| `docs/pilotage/references-non-regression.md` | 2 605 mots | **604 mots** ; catalogue de 94 sorties remplacé par les invariants durables + rouges tolérées, passe 94/91/3 |

Également : compteurs périmés supprimés ou ramenés à leur source unique (`en-cours` + registre), SVG corrigés à la source (`carte_chantiers.py`), trois docs datés ajoutés à `DATE_DOCS` pour que la règle soit contrôlée, `references` sorti de la liste « ne pas charger » du pilotage.

\## Contrôles après correction

- `taille_documents.py` : **0 violation** (README 993, roadmap 5 410, références 604).
- `revue_documentation.py` : ✅ (classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation).
- `porte-tableaux.sh` : ✅ 2 026 fichiers, 5 420 liens ; `verifier_schem
… [975 caractères tronqués]

### Tour 2 — la documentation est-elle facile à comprendre ? Un nouvel utilisateur s'y retrouve-t-il rapidement et est en mesure d'ap … [82 caractères tronqués]

*71 appels d'outils.* Actions notables :

- sous-agent — Test de lecture nouvel utilisateur
- read
- bash — Read README paths and parcours
- bash — Check glossary coverage of chantier terms
- bash — Read subject map chantier definitions
- bash — Check glossary definitions of active identifiers
- bash — Read backlog index intro
- bash — Check where active identifiers are explained
- list_agents
- bash — Read frontier, A/B, gate definitions
- bash — Read liste-h format and palier usage
- bash — Check glossary family format and generator
- bash — Read glossary insertion area and generator
- bash — Add roadmap identifier legend
- … et 50 autres

**Synthèse produite :**

⏵ Le re-contrôle à froid a été interrompu ; je le signale sans rejouer le bilan

Le sous-agent de re-vérification a été arrêté avant de rendre son rapport : je n'ai donc **pas de second score à froid** après correction. Ce point reste ouvert.

Ce qui tient : les 8 frictions du premier test ont été corrigées dans le commit `6754fe20b`, et tous les vérificateurs documentaires sont verts (revue, budgets, liens, glossaire 336 fiches, état, journal). Le bilan précédent reste valable, avec la même réserve : le test complet n'a pas été rejoué.

Si tu veux fermer la boucle, je relance un contrôle court — 5 minutes, uniquement les 8 points, sans relire tout le dépôt — pour obtenir un « corrigé / partiel / non » explicite.

### Tour 3 — go

*10 appels d'outils.* Actions notables :

- sous-agent — Re-contrôle ciblé des 8 frictions
- bash — Locate B13 in subject map and en-cours line
- bash — Check B13 usage in backlog and reports
- bash — Trace B13 meanings across docs
- bash — Apply residual comprehension fixes
- bash — Run doc gates after residual fixes
- bash — Check whitespace and diff
- bash — Commit residual fixes
- bash — Post-commit review and budgets
- bash — Post-commit gates and log

**Synthèse produite :**

⏵ Re-contrôle rendu : 8/10, deux points fragiles corrigés dans la foulée

\## Résultat du re-contrôle à froid

Un lecteur sans connaissance préalable a repris les 8 frictions du premier test. Verdict :

| # | point | verdict |
|---|---|---|
| 1 | J4 / « or de rôles » | corrigé (défini dans la légende de la roadmap) |
| 2 | DSH | corrigé (« DeepSeek Harness, l'agent ») |
| 3 | « palier 1 » | **partiel** — définition et critère OK, mais `en-cours` disait encore « plafonne » et mêlait PPL et critère |
| 4 | `liste-h` | corrigé (tenseur, hubs + Huffman) |
| 5 | A6.2 / B13 / R0.7 | **partiel** — règle `x.y` implicite, et B13 appelé « moteur de pensée » ici, « chaîne sémantique » dans la carte |
| 6 | version du schéma | corrigé : README `version: 2`, CLI vérifiée `"version": 2` |
| 7 | densité d'`en-cours` | **partiel** — un renvoi vers la légende, pas une aide locale |
| 8 | homonymes A/B, porte, frontière | corrigé (légende + notes dans les définitions) |

**Note globale : 4/10 avant, 8/10 après.** Les deux points fragiles (3 et 5) ont été corrigés depuis :
- `en-cours` : « le palier 1 **butte** à **7,03-7,05 PPL wikitext2** (suivi) » — le critère reste le banc, c'est dit dans la légende ;
- roadmap : la règle **`x.y` = sous-item y du chantier x** est énoncée, et **B13 = le moteur de pensée**, dont la **chaîne sémantique M1→M8** est un sous-projet ;
- J4 précisé : second annotateur **0,71 (F1)**, **arbitrage des désaccords**.

\## Ce qui reste partiel — et pourquoi

**La densité d'`en-cours.md`** (point 7). C'est un tableau de bord de 1 599 mots, avec 10 puces de chiffres ; il renvoie à la légende, mais n'explique pas localement `GV`, `F1`, `T0–T178`, `DRVM`, `auto`. La contrainte est le budget T0 : **3 999 / 4 000 mots** (AGENTS + en-cours + un doc de tâche). Ajouter 6 lignes de sigles demanderait de déplacer du contenu, pas seulement d'ajouter. C'est un choix assumé : `en-cours` est un instrument de suivi, pas un tutoriel ; le profil 6 dit de le lire en 3 minutes, pas en entier.

\## Réponse à la question

- **S'orienter** : oui, sans difficulté. Le test à froid a trouvé la vision, les quatre programmes, le produit, la distinction `docs/` / `reports/` / `journal/` et le chemin de contribution.
- **Comprendre les chantiers actifs** : **8/10** après correction, avec un chemin explicite de **15 minutes** (`docs/README.md` → `parcours.md` Profil 6 → roadmap § « Lire les identifiants » → `en-cours`).
- **Ce qui a changé** : le vocabulaire de pilotage n'est plus un 
… [688 caractères tronqués]

### Tour 4 — continue d'améliorer la documentation. prends le temps qu'il faut pour que ce soit parfait. Oui, continue tant que c'est … [164 caractères tronqués]

*135 appels d'outils.* Actions notables :

- create_goal
- sous-agent — Test collaborateur humain
- sous-agent — Test agent IA nouveau
- read
- bash — Replace stale context budget table with source pointer
- bash — Update REPRISE checklist and journal paths
- bash — Read exact journal path text
- bash — Reapply REPRISE checklist updates
- bash — Trim REPRISE to budget
- list_agents
- bash — Read carte chantier verdicts and budget
- bash — Word counts of B10/B11/B13 rows
- bash — Fix B10/B11/B13 in subject map
- bash — Check internal references in contexte
- … et 102 autres

**Synthèse produite :**

⏵ Documentation locale prête ; le seul point restant est la publication, qui demande ton accord

\## Résultat de la passe « embarquement »

J'ai fait **trois cycles de tests à froid indépendants** (humain + agent), corrigé chaque friction, et commité au fur et à mesure.

**Scores** :
- audit humain : **7/10** → re-test **8/10** → dernier test **7/10**, mais son point restant est la **publication**, pas la documentation locale ;
- audit agent : **6/10** → re-test **7,5/10** → dernier test **7/10**, dont le point R4.4 — **corrigé depuis**.

Les deux audits finaux ne trouvent plus de **contradiction documentaire locale** ; ils trouvent un clone public en retard et un statut R4.4 qui se contredisait (réglé).

\## Ce qui a été corrigé dans cette passe

| problème | correction |
|---|---|
| **A6.2 contradictoire** (roadmap « libre », backlog « bloquée ») | statut unique **partiel, P0, sans blocage** ; fiche, index, `dependances` §2, roadmap et `en-cours` alignés |
| **Frontière incohérente** (4 / 3 / A2.6 clos) | `verifie_backlog` fait foi : **A6.2, N2, N4** ; A2.6 et N3 passés « mesurés » ; §2, §5, `en-cours` et index disent **3** |
| **`en-cours` « facultatif »** dans AGENTS | « **Sauf `en-cours` (toujours lu)** » ; cap T0 de 4 000 expliqué, budgets renvoyés à `taille_documents.py` |
| **Qui écrit l'état ?** | ligne « **une session à la fois ; `sessions.py --status` avant d'écrire ; les autres rendent un diff** » ; `a977` en pause, `1fb` actif/en clôture |
| **`liste-h` fait ET prochaine action** | la session Listes est **en clôture** ; `liste-h` est **fait**, plus aucune prochaine action ne le reprend |
| **R0.7 livré mais ligne ouverte** | la ligne ouverte du lecteur est **J4** |
| **R4.4 close / ouverte / absente** | une seule formule partout : **mesurée sur scans simulés, ouverte sur les scans réels** (programme R, roadmap, `en-cours`, file bloquée) |
| **Verdict des portes faux** | `awk '$2 != 0'` imprimait le résumé ; remplacé partout par `awk '$1 ~ /^porte-/ && $2'` |
| **Première contribution éclatée** | `demarrage.md` §2 bis : clone dev, `installe_hooks.sh`, frontière, **première tâche nommée (A6.2)**, vérifications, commit ; lien depuis le README |
| **Quickstart ambigu** | sorties explicitement étiquetées **clone public** vs **dépôt de développement** (rôle, F1, attachement) |
| **Gantt** | N2 à 80 % (porte propre ouverte), N4 **libre** (N2 = plafond, plus de dépendance dure) |
| **Compteurs périmés** | 49/83 portes, 138 tests, 2 276 lignes, 38 docume
… [1738 caractères tronqués]

### Tour 5 — <goal_round> Objective: "Rendre la documentation de Drave immédiatement utilisable, sans confusion, par un nouveau colla … [978 caractères tronqués]

*48 appels d'outils.* Actions notables :

- bash — Clone repo locally and verify committed docs
- bash — Inspect all clone review failures
- bash — Run all doc checks on fresh clone
- bash — Inspect table/link checker implementation
- bash — Read link verifier
- bash — Inspect review path checks and external links
- bash — Exempt external resources in link checkers
- bash — Read exact external link contexts
- bash — Remove dead clickable links to external resources
- bash — Commit fresh-clone link fix
- bash — Run all doc checks on new clone
- bash — Test product commands on fresh clone
- sous-agent — Test clone neuf humain
- sous-agent — Test clone neuf agent
- … et 30 autres

**Synthèse produite :**

⏵ Objectif atteint et clôturé : documentation validée sur un clone neuf par un humain et un agent

\## Objectif atteint

La documentation est maintenant **utilisable de bout en bout par un nouveau collaborateur humain et par un nouvel agent IA**, depuis un clone neuf. Les deux tests à froid finaux, indépendants, ont rendu **9/10 chacun** ; leurs deux seuls points résiduels — le compte des champs de session et l'URL publique de `docwatch` — ont été corrigés ensuite.

\## Preuve finale

Un clone neuf au HEAD `a4882b240`, sans sous-module ni `data/`, passe :

- `revue_documentation.py` : ✅ tout passe ;
- `porte-tableaux.sh` : ✅ 5 372 liens internes, 48 ressources externes ignorées ;
- `taille_documents.py` : ✅ T0 3 987 / 4 000 ;
- `verifier_schemas.py` : ✅ 69 SVG ;
- `verifie_en_cours.py` : ✅ 1 596 mots ; `verifie_backlog.py` : ✅ frontière **A6.2, N2, N4** ; `verifie_journal.py` : ✅ ;
- `python3 tools/drave.py analyser` : ✅.

Les deux tests finaux ont trouvé la première tâche (**A6.2 — le flux**), le workflow de contribution et le sens des identifiants, sans confusion majeure.

\## Ce qui a été fait

- **Entrées** : chemin « Nouveau ? » dans `docs/README`, profil 6 « nouveau lecteur des chantiers » dans `parcours.md`, `REPRISE` relié, `AGENTS` qui ne dit plus `en-cours` facultatif.
- **Vocabulaire** : légende « Lire les identifiants » (A/B/N/R, S/L/D, A6.2/B13/R0.7, J4, palier 1, `liste-h`, frontière, porte, DSH) ; entrée **Chantier** au glossaire (336 fiches) ; J4 en F1 ; `palier 1` avec son critère de banc.
- **État et chantiers** : A6.2 **partiel, P0, prenable** ; A2.6/N3 mesurés ; frontière recalculée par `verifie_backlog.py` ; N2 « campagne mesurée, porte propre ouverte » ; Liste-h **fait**, session Listes en clôture ; R0.7 livré, ligne ouverte **J4** ; R4.4 une seule formule ; Gantt N4 libre.
- **Workflow** : `demarrage.md` § 2 bis — clone public, hooks, frontière, première tâche nommée, vérifications, commit ; `porte-produit.sh` 18 contrôles/4 min et **6 rouges attendues sans le sous-module S** ; verdict des portes corrigé en `awk '$1 ~ /^porte-/ && $2'`.
- **Cohérence** : compteurs périmés supprimés ou ramenés à leur source, budgets renvoyés à `taille_documents.py`, docs datés marqués, publication signalée.
- **Clone public** : les vérificateurs ignorent désormais `data/`, `work/`, `models/`, sous-modules et dépôts externes ; les liens cliquables vers ces ressources ont été retirés. C'est ce qui fait passer la revue sur un clone neuf.

\## Points à ta mai
… [1349 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md` | 1 | 0 |

### Sous-agents lancés

- tour 2 — Test de lecture nouvel utilisateur
- tour 3 — Re-contrôle ciblé des 8 frictions
- tour 4 — Test collaborateur humain
- tour 4 — Test agent IA nouveau
- tour 4 — Re-test humain ciblé
- tour 4 — Re-test agent ciblé
- tour 4 — Re-test humain final
- tour 4 — Re-test agent final
- tour 5 — Test clone neuf humain
- tour 5 — Test clone neuf agent
- tour 5 — Validation finale clone humain
- tour 5 — Validation finale clone agent

### Commandes exécutées (échantillon)

- **T1** List repo root, docs, and tools
- **T1** Show git status and recent history
- **T1** Find documentation review tools
- **T1** Run documentation review
- **T1** Check document sizes
- **T1** Verify schemas and tables
- **T1** Verify en-cours and journal format
- **T1** Inventory docs markdown files by folder and size
- **T1** Read the filing method doc
- **T1** Grep for fixed counter claims
- **T1** Check glossary count and stale counters
- **T1** Count gate scripts and read gates doc
- **T1** Read passages with stale counters
- **T1** Inspect review tool structure
- **T1** Check last commit date and exact word counts
- **T1** Check if roadmap history is duplicated in journal
- **T1** Find roadmap anchors and chantier-count claims
- **T1** Find heaviest roadmap lines
- **T1** List roadmap section headings
- **T1** Read pilotage README
- **T1** Check headers of pilotage docs
- **T1** List dated documents and dates
- **T1** Find living docs not listed in docs/README
- **T1** List living docs by family
- **T1** List non-backlog living docs missing from map
- **T1** Inspect word budget tool
- **T1** Read budget/cohesion checks
- **T1** Read latest journal entry
- **T1** Inspect journal layout
- **T1** Read latest docs and measures journal
- **T1** Check session status
- **T1** Compare session plans and states
- **T1** Inspect active session directories
- **T1** Measure words per roadmap section
- **T1** Print full giant roadmap rows
- **T1** Check gate count discrepancy
- **T1** Check current date and working tree
- **T1** Compare gate list to last pass register
- **T1** Count actual gate verdicts in register
- **T1** Look for a register-to-markdown generator
- … et 311 autres

## 4. Mesures et résultats marquants

- **T1** `61924ddc8 GROS MODÈLES SPIKE — LE NORD 1,088B TOURNE (PPL 458, ZONES 23,6 %, 33 Ko/JETON), LE 618M FAIT 266, LE 140M 415 ; LE SPIKEGPT 216M RESTE LE MEILLEUR (201) ET LE 7B N'A PAS DE POIDS`
- **T1** `a4af2a5ee JOURNAL — SPIKEGPT-216M : 10,3 % DE SPIKES, 2 841 PAR JETON, 3 456 o DE FRAME, PPL 201 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRIX`
- **T1** `278c1b804 SPIKEGPT-216M — LE PRÉENTRAÎNÉ SPIKE TOURNE SUR CPU : 10,3 % DE SPIKES, 2 841 IMPULSIONS ET 3,5 Ko PAR JETON, PPL 201 SUR WIKITEXT2 ; LE RÉFRACTAIRE EST DANS LE MODÈLE, LA QUALITÉ EST LE PRI`
- **T1** `[ALM (Adaptive Logic Module)](entrees/alm.md) · [AVX2 · AVX-512 · SIMD](entrees/avx2-avx-512-simd.md) · [Bande passante (bandwidth)](entrees/bande-passante.md) · [CUDA · noyau (kernel) · sm75 · PTX · `
- **T1** `[Amplification chaotique](entrees/amplification-chaotique.md) · [Banc dégénéré · « un banc qui passe ne prouve pas qu'il mesure »](entrees/banc-degenere-un-banc-qui-passe-ne-prouve-pas-qu-il-mesure.md`
- **T1** `| **B17** mémoire LFU | **filtre** — LFU 9,28 % suffixe vs FIFO 5,03 % ; M8 couverture 70,75 %, lookup 100 %, généralisation 0 | [la fiche](../../reports/rapport-pipeline-memoire.md) |`
- **T1** `| **B14** M2 dans la chaîne | **rameau** — M1 100 %, M2 93,4/93,6 %, aucun étage ne consomme M2 ; M5 plateau 18,70 % vs 12,60 % | [la fiche](../../reports/rapport-pipeline-m2.md) |`
- **T1** `| **B15** M1 multilingue | **66 langues** — 528/528 ; 26/26 variantes et 15/15 interlangues invariantes ; contrôle permuté 0/90 % | [la fiche](../../reports/rapport-multilingue.md) |`
- **T1** `| **B12** les modules cerveau-langage | **premier passage** — M2 **98,6 / 93,2** (double dissociation) ; M8 **96,48 %** hors stock ; M5/M6/M7 négatifs ; M9 lésions | [les modules](modules-cerveau-lang`
- **T1** `carte, avec `OMP_NUM_THREADS=4` chacun : **18–25 %** d'utilisation GPU, **560–680 Mo** par`
- **T1** `deux bases), 65–78 % de GPU, seq 256, lot 8/rang, un fil CPU par rang.`
- **T1** `| 01:32 | `dd66d25fc` | NUIT — LES 10 000 PAS À 3 GRAINES : DENSE 1,7901 ± 0,0062 CONTRE HUBS 2,0682 ± 0,0114, ÉCART +0,2781 (21 σ) — STABLE DEPUIS 6 000 PAS ; ET LE COÛT DÉCROÎT AVEC LA TAILLE (0,278`
- **T1** ``0,210` · `0,278` · `−58 %` · `1,7901` · `0,0062` · `2,0682` · `0,0114` · `0,2781` · `0,118``
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement*`
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 **mesurés** ; **R0.4 et R0.5 closes (négatifs nommés)** ; `
- **T1** `| **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/glossaire/entrees/contrat.md), cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,00`
- **T1** `| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81`
- **T1** `| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **state store v0** + moteur + **AC-3/alpha-bêta** + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes** +`
- **T1** `| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 | **N2.h** — corpus dédupliqué (**0 %** de fuite) : la chaîne propre vaut **3,0904**, pas `
- **T1** `| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal de contrat, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues*`
- **T1** `ca135a6e2 COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CONTRE 27,5087), LES ADRESSES VOISINES COÛTENT `
- **T1** `30 % sur 5 types et **249 questions**) ; **R0.4** ([tête](../theorie/glossaire/entrees/tete.md) de survol) et **R0.5** ([routeur](../theorie/glossaire/entrees/routeur.md)) sont`
- **T1** `**100 scans simulés** : la photo passe de **55,9 %** à **6,7 %** de [WER](../theorie/glossaire/entrees/wer.md) (test **5,7 %**) et la`
- **T1** `**préservation** du lecteur atteint **90–97 %** sur **4 familles sur 5** (propre **96,7 %** ;`
- **T1** `fax **56,7 %**, la limite d'information) ; les **colonnes** tombent de **89,4 %** à **0,5 %**,`
- **T1** `les **tableaux** donnent **92,6 %** de cellules exactes, et **trois vrais scans** s'accordent à`
- **T1** `**7,10 %** et **88,4 %** de mots, l'**ordre des colonnes** prouvé (**15,3 %** contre **98,0 %**`
- **T1** `29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go l`
- **T1** `32:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024`
- **T1** `333:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go `
- **T1** `336:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-102`
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus `
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** `
- **T1** `| **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) —`
- **T1** `611 ms. La restitution depuis un document lu est **R31**.`
- **T1** `suivante, jamais l'attente. **N5 est gelé** jusqu'au verdict de R11 sur le contexte ; B10.3 attend un **z qui porte** : l'objectif mot a levé le décodeur (32,5 ; **26,7 sur JW, au-dessus du plancher 1`
- **T1** `84:| **B — l'intelligence** | le sens, la logique, les jeux, les maîtres : que sait faire le système ? | ✅ B1–B12 ; B10.3 bloqué (encodeur) ; **B13** state store v0 + DRVF + **bloc linguistique** (POS`
- **T1** `88:| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc v0** : 9 niveaux, **398 langues à 0,9687**, **gold 432 réels + `
- **T1** `90:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes`
- **T1** `38:| **N2 — le natif (session `0733c5bb`)** | entraîner et évaluer le modèle natif sur les corpus D, mesurer longueur, capacité, diversité | N2, N4, le mètre honnête | **GPU** (1 des 2), 8–16 cœurs | `
- **T1** `39:| **L/B13 — Pensée (session `e181ce02`)** | le bloc langue (contrat heuristique + neuronal), la cascade, la pragmatique ; B13 | L, B13, la couche heuristique | **CPU**, 2–8 cœurs | **166/166** (6 S`
- **T1** `docs/pilotage/chantiers.md:93:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime**`
- **T1** `[still running after 600000ms; moved to background job bash-85]`
- **T1** `| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/entrees`
- **T1** `| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4 bloqué** (FPGA) ; le 8 bits tardif est gratuit (+0,03 %) ; **le ternaire 27B est clos** ([rapport final](../../reports/rap`
- **T1** `| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées, A8.3 **échoue** (−5,9 % … +19,5 %) | **A8.3c/d** : le lot change la PPL, pas les threads ; rédu`
- **T1** `| A5.4 FPGA | l'accès au rig (4 cartes + ring 40G + Ethernet, à bringup) et le programme RTL | **P1 tranché** (GPU 29,37 G > 19,3 G projetés : le débit ne justifie pas le ring) ; **l'étude des stratég`
- **T1** `| S — la banque validée | **`/paragraphes` fini** : 9/9 paragraphes, 19/19 candidats, 11 acceptés, 8 exclus, **11 verdicts committés (`389b99f`)** ; **banque 150 verdicts / 74 des 207 phrases** (35,7 `
- **T1** `| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309`
- **T1** `**État au 15/11 (nuit).** Semaine 2 close ; tag `semaine-2-2026-11-20` sur `73edb3dd` ; [rapport](../../reports/rapport-semaine-2.md). **État au 14/11 07 h 10.** B13 : **POS 86,25 %**, **F1 0,7902**, `
- **T1** `**J7.1** sépare la **sœur** de la **famille lointaine** : sur 532 textes Panini (445 langues, 1948), le top-1 est de la même famille **66,1 %** (hasard 10,3 %) et de la même branche **26,1 %** (hasard`
- **T1** `| **B5** | la sémantique des jeux : contrat [RSN-jeu](../theorie/glossaire/entrees/rsn-jeu.md), cinq niveaux, bruit | ✅ | aucune — 112 items, **100 %** au niveau 4 |`
- **T1** `| **B6** | la logique dans la pensée : règles, recherche, cartes, invariance | ✅ | aucune — perft, **3/3** mats, dames **20/20**, cartes **79,7 %** |`
- **T1** `| **B8** | les maîtres : 17 principes, 9 sources, livre, parties | ✅ | aucune — livre **10/10**, go 9×9 **10/10** contre 3/10, cartes **44,7 %** |`
- **T1** `| **B11** | la base d'universaux typés : schéma, [parseur](../theorie/glossaire/entrees/parseur.md), codec, contexte | ✅ | **B11.10 close** (cartes, ambiguïtés refusées) ; le codec lit **100 %** |`
- **T1** `| **C3.2** | les modules par famille de langues | ✅ | aucune — **7/9 > 30 %**, moyenne **69,5 %**, contrôle **≤ 0,5 %** |`
- **T1** `**Ce qui compte pour R** : le **codec classique** lit **100 %** des surfaces ; c'est la preuve qu'un bloc`
- **T2** `qui boucle) ; **A2.6** (bande des experts 7,0 Go/s, tête Q8_0 dans la règle) ; **P1** (la dispersion GPU`
- **T2** `29,37 G év/s bat la projection FPGA de 19,3 G). Les **chiffres, les contrôles et les négatifs**`
- **T2** `— y compris le seuil de distillation 9,23–9,96 M, le meilleur écart 4,40 % (31,63 M / 610 ex.), la fenêtre 610/20 à 500 pas et le négatif 910/30 — sont dans`
- **T2** `reste **P2** (le ring tient-il 4,8 Go/s ?) et le programme RTL, quand le rig sera prêt.`
- **T2** `- **La donnée du natif** : 7,5 Go de français disponible, mais ~98 % Wikipédia ; la déduplication par ligne`
- **T2** `(≈ 600 Mo) et la **diversité** (des livres) restent à faire.`
- **T2** `2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons`
- **T2** `| **A7** la [grappe](../theorie/glossaire/entrees/grappe.md) déportée | **[fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md)** — relais 42,5477, grappe 21 %, transport 4,22× | [la road`
- **T2** `| **B5/B6** les jeux symboliques | **faits** — 112 items, 100 % au niveau 4, pensée 5/5 | [le concept](jeux-symboliques.md) · [la fiche](../../reports/rapport-jeux-symboliques.md) |`
- **T2** `| **B9** le [banc externe](../theorie/glossaire/entrees/banc-externe.md) | **mesuré** — seuil 9,23–9,96 M, 31,63 M/610 4,40 %, fenêtre, négatif 30 langues | [le concept](../implantation/llm-externe.md`
- **T2** `> **TL;DR — Porte (de décision).** Un chiffre, mesuré sur cette machine, qui décide de continuer ou d'abandonner une branche ; « une porte non franchie arrête la branche — pas de poursuite par inertie`
- **T2** `docs/pilotage/en-cours.md:78:| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la `
- **T2** `qui imposait l'inférence ternaire sur FPGA, « 100 % logique, sans DSP »`
- **T2** `langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)`
- **T2** `- **A2.6** (24/11) : bande **7,0 Go/s** ; **branchée** sous opt-in (**1,10 Go/jeton · 157 ms → VRAM**), **15/15** tests ; clusters **comptés**, **décision branchée** ; **clos** ; [fiche](../../reports`
- **T2** `(90 000). Le palier 1 reste **derrière de ~2-3 %** — dans la bande de variance (4,7 %), mais sans`
- **T2** `zéro** : les onze tranches rejouent le **même échantillon de 80 000 fenêtres** (~82 Mo), pas 900 Mo`
- **T2** `homjRDYPj8m00MMrpPZx48cBz1QLy4RFvXg1Mmv3nDN3Thl38tatjzlIkvVQhfH6OxVlfz77PPPnzQ8DugEdwcPiJpGWTcPIzMKMmdUUlPdQu69Lrh/4cyOGiFhIGJ0nHSaWSChoFass4fDGFtb0NPWN69YJzVBe0noA0aOGHgigAdABL5/RyQHxmXgCcAqndOrCCXK7`
- **T2** `Y8YboV5STGgi6i7WCfZ7ENjynY+jQKd9oApqm4p5STdw3u5FKfarswblz5sMWkwWW0AnKqAEpbyBH7bHE7gtcRRFQMVC6TS00Eo6g6fNbPMiK9C3vMiVxC35bm9x2muyynI3d+gWisKF/WyezWZbyfklxg046I//POiC/V3NjXBKtaCC4AJAxRDPEBMWQyrFUDkSq+M6`
- **T2** `≥ 85 %, perplexité à moins de 10 % — ce dernier critère **seulement au-delà de 64`
- **T2** `prédictions**, parce que sur une fenêtre de 4 jetons le même moteur diverge de 25 %`
- **T2** `et sur 63 prédictions de 6,4 % (mesuré sur V4-Flash,`
- **T2** ``:210`). Exemples : *Porte A* (une variante bat le modèle de base de ≥1 % de`
- **T2** `docs/theorie/glossaire/index.json:970:      "resume": "Dans ce dépôt, un événement est un **couple (écart d'indice, valeur)** représentant une connexion active, sur 2 octets ; c'est l'unité de débit d`
- **T2** `docs/theorie/glossaire/entrees/evenement.md:4:> **TL;DR — Événement.** Dans ce dépôt, un événement est un **couple (écart d'indice, valeur)** représentant une connexion active, sur 2 octets ; c'est l'`
- **T3** `| **M5** contexte | `source`, ordre 1, split 80/20 par partie, 160 parties test | **18,70 %** (majoritaire 6,49 %) ; surprise **2,423** vs **3,539** |`
- **T3** `| **M5** sans contexte | même split | **12,60 %** ; surprise **3,112** |`
- **T3** `| **M6** | conjonction 88 essais | **94,32 %** (base 75 %) |`
- **T3** `| **M6** | tâche sens/langue 792 essais | **94,95 %** (base 50 %), commutation 0 |`
- **T3** `| **M8** | prototypes sur les 528 épisodes (non tenus à l'écart) | champs **96,14 %**, exact **57,95 %**, 7 prototypes |`
- **T4** `| **B11** la base typée | **premier passage** — codec 100 % (79/79, 449/449) ; natif synthétique normalisé 55,7 % (invariance 37,0 %) ; codec + [contexte](../theorie/glossaire/entrees/contexte.md) 528`
- **T4** `| **C3.2e** sous-familles autres | **mesuré** — uralic 46,7→100 %, benue 88 %, austro 60,3 %, afro ouest 53,5 % | [la fiche](../../reports/rapport-sous-familles-autres.md) |`
- **T4** `| **C3.2d** sous-familles IE | **mesuré** — 54,6–100 % ; l'IE à 14,7 % est un effet de composition | [la fiche](../../reports/rapport-ie-sous-familles.md) |`
- **T4** `| **C3.2c** 9 familles | **mesuré** — 7/9 > 30 %, moyenne 69,5 %, contrôle 0 ; indo-européen 14,7 %, uralic 46,7 % | [la fiche](../../reports/rapport-familles-9.md) |`
- **T4** `| **B23** routeur M1→M2 | **partiel** — espaces 41,8 % vs 11,6 % ; typo 56,2 % < M2 68,3 % ; collision de lexique | [la fiche](../../reports/rapport-routeur-m1-m2.md) |`
- **T4** `| **B22** M2 typos | **niche robuste** — M2 62–80 % contre M1 24–45 % sur 4 types de typos | [la fiche](../../reports/rapport-m2-typo.md) |`
- **T4** `46 50 | **B11** la base typée | **premier passage** — codec 100 % (79/79, 449/449) ; n`
- **T4** `> **Vérifié le 2026-11-16** sur `s/v7` : YAML chargé par PyYAML **6.0.3**, **2 × 5 étapes`
- **T4** `tête      F1 90.29 %  (P 92.61 % / R 88.08 %)`
- **T4** `vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture`
- **T4** `BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 79.06 % · attachement 99.46 %`
- **T4** `ATTACHEMENT exact 99.58 % · couverture 99.58 % · exact sur span 100.00 % · top-k 98.74 %`
- **T4** `tête      couverture 100.00 % · top-k 99.16 %`
- **T4** `PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %`
- **T4** `FRACTION SÉMANTIQUE 54.76 %`
- **T4** `CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)`
- **T4** `docs/theorie/glossaire/07-mesure-qualite-et-methode-experimentale.md:83:donnée. Mesure clé du projet : les 10 % de neurones les plus forts portent **33,1 %**`
- **T4** `docs/theorie/glossaire/entrees/magnitude-quantile-top-10.md:4:> **TL;DR — Magnitude · quantile · « top 10 % ».** La *magnitude* est la valeur absolue d'une activation ; le *quantile* Q d'une trace est`
- **T4** `docs/theorie/glossaire/index.json:1570:      "resume": "La *magnitude* est la valeur absolue d'une activation ; le *quantile* Q d'une trace est le seuil qui retient une fraction donnée. Mesure clé du `
- **T4** `Le **KV l'applique** : à 8 k, **×1,93 / ×5,8** ([fiche](../../../reports/rapport-placement-kv-8k.md)).`
- **T4** `La **tête** a été essayée par la règle puis **revertée** : le 4 bits y coûte **+10 % de PPL** — la`
- **T4** `(bande **7,0 Go/s par lecteur**, saturation à 8 ; coût, **refus nommé**, **trace** —`
- **T4** `- forcer la tête en 4 bits : la PPL doit **dégrader** (+10 %) — c'est le refus ;`
- **T4** `2. ✅ la tête essayée (refusée : +10 % de PPL) ;`
- **T4** `3. ✅ experts : bande mesurée (7,0 Go/s), coût, refus nommé, trace, 5 tests, porte dédiée ;`
- **T4** `5. ✅ **la trace branchée** (19/11) : sous `DRAVE_PERTE_MAX`, la construction appelle la règle des experts et imprime `1.10 Go/jeton · 6.99 Go/s · 156.9 ms → VRAM` sur le 30B ;`
- **T4** `Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a`
- **T4** `refait le mètre : corpus dédupliqué (−22,2 % de texte), split par chunks, **0 % de fuite** ; la`
- **T4** `POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)`
- **T4** `SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)`
- **T4** `tête      F1 90.83 %  (P 96.11 % / R 86.10 %)`
- **T4** `vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture`
- **T4** `BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %`
- … (tronqué)

## 5. Erreurs rencontrées

11 sorties en erreur ou divergentes. Les premières :

- **T1** : 134 vivants ; 75 absents de docs/README [stderr] Traceback (most recent call last):   File "<stdin>", line 17, in <module>   File "/usr/lib64/python3.13/pathlib/_local.py", line 385, in relative_to   
- **T1** : journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/: total 3120 drwxr-xr-x. 1 stephane stephane      80 24 nov 20:16 . drwxr-xr-x. 1 stephane stephane   19240 24 nov 20:16 .. -rw-r--r--. 1 stephane
- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r
- **T2** : ok [exit code: 1]
- **T2** : (no output) [exit code: 1]
- **T4** : ok [exit code: 1]
- **T4** : ok [exit code: 1]
- **T4** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> AssertionError [exit code: 1]
- **T4** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> AssertionError [exit code: 1]
- **T4** : ok [exit code: 1]
- **T4** : ok [exit code: 1]

## 6. Commits

- DOCS — LA CARTE, LA ROADMAP ET LES RÉFÉRENCES SONT À JOUR : 3 BUDGETS TENUS (README, ROADMAP 9 559 → 5 404, RÉFÉRENCES), COMPTEURS 94 PORTES / 335 FICHES, CHRON
- git add docs/theorie/synthese/index.md && git commit --amend --no-edit 2>&1 | tail -8; echo "=== log ==="; git log -1 --oneline
- DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 
- DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000" 2>&1 | ta
- DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PR
- DOCS — VERDICT DES PORTES LISIBLE (awk '\$1 ~ /^porte-/ && \$2', LE RÉSUMÉ N'EST PLUS UNE FAUSSE PORTE), GANTT N2 À 80 %, COMPTEURS DE FAMILLES ET DE DOCUMENTS 
- DOCS — VERDICT DES PORTES LISIBLE (awk '\$1 ~ /^porte-/ && \$2', LE RÉSUMÉ N'EST PLUS UNE FAUSSE PORTE), GANTT N2 À 80 %, COMPTEURS DE FAMILLES ET DE DOCUMENTS 
- DOCS — RE-TESTS 8/10 ET 7,5/10 : DÉPENDANCES §2 ALIGNÉES (A2.6 MESURÉE, A6.2 PARTIEL), R4.4 OUVERTE SUR LES SCANS RÉELS, LISTES EN CLÔTURE (LISTE-H FAIT), PREMI
- DOCS — N2 « CAMPAGNE MESURÉE, PORTE PROPRE OUVERTE », LISTES « ACTIF ; EN CLÔTURE », R4.4 ALIGNÉE (MESURÉE SUR SCANS SIMULÉS, OUVERTE SUR LES RÉELS)" 2>&1 | tai
- DOCS — R4.4 ALIGNÉE DANS EN-COURS ET LA FILE BLOQUÉE, GANTT N4 LIBRE (N2 = PLAFOND), PUBLICATION SIGNALÉE (s/v7 EN AVANCE DE 135 COMMITS)" 2>&1 | tail -5; echo 
- DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)" 2>&1 | tail -4
- DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABL
- DOCS — QUICKSTART : LE CLONE PUBLIC PEUT ÊTRE EN RETARD SUR s/v7, DEMANDER LA BRANCHE DE DÉVELOPPEMENT" 2>&1 | tail -4
- DOCS — QUICKSTART : CLONE PUBLIC SANS SOUS-MODULES (ILS SONT OPTIONNELS ET LEURS URLS SONT LOCALES) ; LA CONTRIBUTION UTILISE LE MÊME CLONE" 2>&1 | tail -4
- DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS
- DOCS — MARGE T0 : EN-COURS 1 596 MOTS (T0 3 988 / 4 000), PUBLICATION ET REGISTRE CONCIS" 2>&1 | tail -4; echo "=== tests ===";
- DOCS — CHAMPS DE SESSION : DOUZE (ONZE + FAIT) DANS CONTINUITE, PILOTAGE ET PLAN-TRAVAIL" 2>&1 | tail -4
- DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE" 2>&1 | tail -4
- DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE" 2>&1 | tail -4

