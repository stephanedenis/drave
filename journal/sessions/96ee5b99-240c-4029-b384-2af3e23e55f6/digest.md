# Session DSH — relecture

- identifiant : `96ee5b99-240c-4029-b384-2af3e23e55f6`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-04 00:07:24
- agent : standard


## Tour 1

### 👤 Utilisateur

au niveau de la recherche fondamentale, quel serait ton chantier préféré?

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer** en couches et grappes exécutables par du matériel divers, voire **distribué
en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejouer** des événements.


## 2. Les règles non négociables

1. **Rangement** : `docs/` = état, vision, concepts ; `reports/` =
   résultats mesurés, fiches, JSON ; `journal/` = récit daté ; `data/` = corpus. *Un résultat dans
   `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
   rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
6. **Le miroir entrée/sortie** : toute mesure d'entrée se double d'une mesure de **sortie** (restitution, boucle) ;
   la **fluidité n'est pas la fidélité**. → [`docs/methode/miroir.md`](docs/methode/miroir.md)
7. **La roadmap** ([`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md)) : chaque chantier a une **prochaine action** ; l'ordre est la **valeur** et les **dépendances**, jamais une date. Un chantier est **fini** quand il est
   mesuré, écrit et committé ; il est **marqué**, et le suivant désigné.
8. **Ne jamais bloquer, ne jamais rester en attente** : une question humaine se **consolide** dans `en-cours` et on **continue** ; si une ligne est bloquée (corpus, compte, matériel), on prend la suivante
   — la **file « jamais en attente »** de la roadmap. → [`docs/methode/ressources.md`](docs/methode/ressources.md)
9. **Les illustrations sont des SVG.** Aucun **ASCII art**. Un schéma est un **`.svg`**
   (direct ou généré par **docwatch** depuis `.mmd`/`.puml`) avec `viewBox`, `<title>`, `<desc>`, liens relatifs ; il vit dans
   `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
   → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. **L'agent principal
    coordonne, les sous-agents exécutent** : 2–4 par vague, brief autoporteur, diff et preuves, sans
    toucher `en-cours`/`roadmap`/`AGENTS`/`journal` ni committer. **Un pas de plus de 30 min sans
    résultat : Échap, `tools/garde_boucle.py`, relance étroite.** **État** : une session
    écrit `en-cours` à la fois ; aucun fait sans sa ligne (`verifie_etat_a_jour.py`). Git : `git add`
    explicite. Clôture : `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API ; **réseau local** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH** (DeepSeek Harness, l'agent) est un client API, plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** les autres. **Remisée 11:30 → 19:30** :
    les **tokens** — penser, écrire les scripts, **préparer la nuit** ; **pleine
    19:30 → 11:30** : le **GPU/CPU** (entraîner, tester, OCR, docs) par scripts préparés,
    **l'agent au minimum** (lancer, vérifier, noter). **Deux files** ; pas de tâche
    coûteuse en pleine. `tools/cout_api.py`. →
    [`plans-tarif.md`](docs/pilotage/plans-tarif.md)

## 3. Routage : lire le document de sa tâche, pas les autres

| si la tâche est… | lire |
|---|---|
| comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
| la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
| **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
| comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
| écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
| ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
| **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
| **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
| **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-humaines.md) |
| **dessiner un schéma** | [`docs/methode/illustrations.md`](docs/methode/illustrations.md) |
| lancer ou lire les portes | [`docs/methode/portes.md`](docs/methode/portes.md) |
| étudier Panini/Nipada, la généalogie | [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md) |
| concevoir un test d'entrée/sortie, corriger | [`docs/methode/miroir.md`](docs/methode/miroir.md) |
| planifier une campagne, le matériel | [`docs/methode/ressources.md`](docs/methode/ressources.md) |
| **les jeux symboliques** (surface → RSN-jeu → pensée, 71 langues, maîtres) | [`docs/theorie/jeux-symboliques.md`](docs/theorie/jeux-symboliques.md) |
| **le protocole sémantique** (rejouer, convergence, sens → texte, raisonnement gelé) | [`docs/theorie/protocole-semantique.md`](docs/theorie/protocole-semantique.md) |
| **l'état courant** (synthèse + chantiers + questions) | [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) |
| le **vocabulaire** (couche vs étage, termes du dépôt) | [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md) |
| **trouver un sujet** (un concept, un chantier, une phase) | [`docs/theorie/carte.md`](docs/theorie/carte.md) |
| la carte de la documentation | [`docs/README.md`](docs/README.md) |

> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le document de tâche suffit. Charger « pour être complet » coûte.

> **Le contexte est un budget** : `AGENTS.md` + `en-cours` + **un** document de tâche ; `tools/taille_documents.py`.

## 4. Le minimum avant de conclure

- l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
- la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
- la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
- la revue de documentation passe, et les liens résolvent.
- le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
- l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
- les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

</system-reminder>

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

### 👤 Utilisateur

<system-reminder>
A skill is a reusable set of task-specific instructions. The following skills are available in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

If the user names a skill, or the task clearly matches a skill's description, call the `skill` tool with the exact skill name before taking task actions. Load all applicable skills, then follow their full instructions. This catalog contains summaries only; do not infer or follow a skill's instructions until it has been loaded.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

### 🤖 Assistant

⏵ Reading the project state and roadmap to ground the answer

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-01, 16 h 30 HNE (N6.7 : table **gelée** (sha256 `737a72d6…`) et pont sur **7 textes OCR** — **0,511** contre 0,150, **p 0,0005** ; Phase D : RAG 60 % ; FR/DE négatif ; portes 94/96)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: >
9: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
10: > rendent un **diff** (voir [continuité](../methode/continuite.md)).
11: 
12: ## Sessions en cours
13: 
14: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pau
… [12949 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, quatre programmes et trois lignes
2: 
3: > **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N), le **lecteur** (R) — et les
4: > lignes **S** (structures), **L** (bloc langue), **D** (données).
5: > L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
6: > contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
7: >
8: > **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
9: > [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
10: > [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
11: > dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
12: > [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-
… [43665 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking how the repo frames "fundamental research" before choosing

- **grep** `{"pattern": "fondamental", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs", "include": "*.md"}`

  ```
No matches found
  ```

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/", "description": "List theory docs"}`

  ```
architecture-native.md
carte.md
contrat-bloc-langue.md
deux-entropies.md
genealogie-des-langues.md
glossaire
glossaire.md
histoire.md
jeux-symboliques.md
lecture-rapide.md
modele-natif.md
modules-cerveau-langage.md
parcours.md
pensee-iterative.md
pre-traitement-linguistique.md
protocole-semantique.md
rsn-3-niveaux.md
rsn-interface.md
semantique-universaux.md
synthese
trois-mondes.md
vision.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md</path>
<type>file</type>
<content>
1: # Les trois mondes — neuronal, flou, mathématique — et le contrat qui les compose
2: 
3: > **Ce que cette page est.** La **théorie** du programme qui fait de Drave le **meilleur des trois
4: > mondes** : le **neuronal** (apprendre, prédire, couvrir l'ouvert), le **flou** (les degrés,
5: > l'ambiguïté, l'inconnu) et le **mathématique** (l'identité exacte, la preuve, le rejeu). Elle dit
6: > **ce que chaque monde garantit**, **où il échoue**, et **comment le contrat RSN les compose** sans
7: > les confondre. Les **mesures** sont dans [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md)
8: > (l'écart mesuré), [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md) (le corps
9: > exact à deux identités) et [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md)
10: > (la sonde cross-lingue des atomes). La **ligne de roadmap** est **N6**.
11: 
12: ## 1. La demande, et ce qu'elle exige
13: 
14: La demande est : *Drave doit pouvoir devenir le meilleur des trois mondes, et le modèle natif doit
15: intégr
… [15898 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l docs/theorie/vision.md docs/theorie/deux-entropies.md reports/rapport-pont-dhatu-v14.md 2>/dev/null", "description": "Check sizes of theory and report files"}`

  ```
147 docs/theorie/vision.md
  136 docs/theorie/deux-entropies.md
  158 reports/rapport-pont-dhatu-v14.md
  441 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 — la table 14 → 7, mot par mot (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-11-29** : la table a priori des **14 atomes V14** vers les
4: > **7 dhātu** de Panini-FS tient **mot par mot** sur **3 textes anglais sur 4** — Mandarin
5: > **0,447** (nul 0,143, **p 0,0003**), *corpus_en* **0,313** (nul 0,136, **p 0,0127**),
6: > *wikitext2* **0,522** (nul 0,130, **p 0,0003**), réunis **583 observables, 0,403** contre
7: > **0,143** (**p 0,0008**). Le contrôle du **mélange des atomes** effondre le taux
8: > (**p 0,0001**) : c'est bien la liaison mot ↔ atome qui porte, pas la fréquence. La table
9: > **gelée dans un fichier** (sha256 `737a72d6…`) reproduit ces taux à l'identique, et le pont
10: > **tient sur 7 textes OCR anglais** : réunis **1 552 observables, 0,511 contre 0,150**
11: > (**p 0,0005**), cosinus **0,9018** (**p 0,0245**).
12: > **Verdict** : ✅ **le pont existe** entre les deux vocabulaires — c'est une **projection
13: > lexicale**, pas une dérivation ; le vecteur global à 7 dimensions, lui, n'est **pas** prouvé
14: > (cosinus 
… [10023 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md</path>
<type>file</type>
<content>
1: # Les deux entropies — pourquoi l'ordre des neurones n'a jamais été appris
2: 
3: > **En une ligne** : dans un modèle entraîné, l'entropie mesurée sur les **axes** (le support, les blocs, les
4: > adresses, les listes) est un **artefact** — de la symétrie de permutation, de l'initialisation, et de la base choisie
5: > par l'encodeur. L'entropie **sans coordonnées** (le spectre, le rang) est, elle, une **propriété de la fonction**,
6: > forcée par la donnée. Drave doit donc cesser de *chercher* la première, l'**imposer** quand elle en a besoin, et
7: > s'appuyer sur la seconde.
8: 
9: Ce document est la **théorie** : les chiffres qui la portent vivent dans les fiches, liées au § 9.
10: 
11: ## 1. La question
12: 
13: Sept mesures indépendantes ont trouvé la même chose sur un modèle entraîné : support quasi i.i.d., lignes gaussiennes,
14: aucune localité d'ordre, modularité faible, pas de groupes partagés, adresses presque équiprobables, ordonnancement
15: sans gain. Faut-il en conclure que la donnée est ainsi — ou que le **mode d'apprentissage** ne peut pas prod
… [8811 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Locating the memory-gap measurements before making the case

- **grep** `{"pattern": "0,992|0\\.992|\\-0,681|−0,681|\\+0,879|\\+0.879", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports"}`

  ```
Found 178 matches

reports/pas-de-pensee-corrige-14b.json
Line 16:    "effondrement": 0.9927,

reports/pas-de-pensee-corrige-3b.json
Line 16:    "effondrement": 0.992,

reports/seuil-bruit-3b.json
Line 558:    "surprisal": 10.992,

reports/universaux-mesures.json
Line 39:    "chemin_2": 0.9920424403183024

reports/rapport-pont-generatif.md
Line 111: | 32 | 6 | 0,5521 | 0,6076 | 0,4677 | 0,9924 | 0,9817 |
Line 414: | 8 | 0,4779 | 0,9926 | 0,0074 |
Line 422: **corrélation r = 0,9920 · erreur maximale 0,0047.** La relation est linéaire, et

reports/rapport-cycle-rapide.md
Line 74: | 5ᵉ centile | 0,9924 |

reports/07/p10.md
Line 259: | 6 | 0,793 | **0,992** | 0,992 |

reports/07/p8.md
Line 21: | 3 B | 0,784-0,921 | 0,797-0,927 | 0,598-0,865 | **0,933-0,992** | 0-6,7 % | 6,7-33,3 % | 0-2,2 % | 2,2-11,1 % |

reports/rapport-c8-peripherie.md
Line 65: | **`v[t]`** (le présent) | R² +0,982 | R² **+0,992** |
Line 66: | **`v[t−8]`** (la mémoire) | R² −0,611 | R² **−0,681** |
Line 69: **Le présent est parfaitement lisible (0,992) et le passé ne l'est pas du tout (−0,681)** : la
Line 87: | état du modèle, lecture **non linéaire** | −0,681 |
Line 141: | état du réseau (non linéaire) | −0,681 | —
… [14069 caractères tronqués]
  ```

- **grep** `{"pattern": "mémoire|memoire", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md"}`

  ```
Found 12 matches

docs/theorie/lecture-rapide.md
Line 17:    hiérarchique, une mémoire de travail, une restitution — et un [banc](../theorie/glossaire/entrees/banc.md) qui mesure la compréhension **par [unité](../theorie/glossaire/entrees/unite.md) de
Line 33: - **la mémoire** : garder le [gist](../theorie/glossaire/entrees/gist.md), les entités, les faits, et savoir **où** revenir ;
Line 45: | **[L1](../theorie/glossaire/entrees/l1-l2-ligne-de-cache-banque-memoire.md) — saut de calcul** | sortie précoce, [parcimonie](../theorie/glossaire/entrees/parcimonie.md), chemin court | ✅ mesuré |
Line 48: | **L4 — mémoire** | gist, entités, faits, épisodique | ❌ négatif (N5) |
Line 87: | 7 | **Relecture / [régression](../theorie/glossaire/entrees/regression.md)** | retour arrière, mémoire épisodique | ❌ N5 négatif | tampon épisodique + déclencheur |
Line 139: ### 5.4 La mémoire de travail et épisodique (L4)
Line 168: | **Prose / récit** | écrémage, relecture, mémoire des entités | 129 octets, pas d'épisodique | contexte hiérarchique + gist |
Line 196: qui répond de mémoire ; petit N ; temps mesuré à chaud. La fiche doit les nommer avant le code, comme le veut la
Line 201: attendre N5. Sinon
… [473 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-travail-n5.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-travail-n5.md</path>
<type>file</type>
<content>
1: # N5 — la mémoire de travail : le réseau ne l'APPREND pas, la structure la donne (+0,96 contre −2,77)
2: 
3: > Campagne : **cerveau** · expérience : N5 (« le modèle n'a aucune mémoire d'un signal injecté »),
4: > et la suite que la fiche du 13/10 appelait : **un entraînement**.
5: > Question : le réseau peut-il **apprendre** à retenir un scalaire injecté 8 pas plus tôt — ou
6: > faut-il une **structure** ? Et si structure il faut, laquelle est la plus efficiente ?
7: > Verdict : **la structure.** Entraîné huit époques (LoRA rang 8 sur les 24 couches, 4 séquences de
8: > 2 048 pas, objectif « retrouver `v[t−8]` »), le réseau **n'apprend pas** : R² **−1,091 → −2,773**
9: > (le contrôle à cibles mélangées est à **−2,855** : l'entraîné ne fait pas mieux que le hasard).
10: > Avec le **tampon** (`--entree-memoire 8`, le passé écrit dans un canal), le modèle **gelé** lit
11: > déjà `v[t−8]` à **+0,879** et l'entraînement le porte à **+0,964** — et le moteur, mesuré par
12: > l'outil de la campagne, rend **+0,766** (non linéaire) contre **−0,493** sans tampon. 
… [5807 caractères tronqués]
  ```

### 🤖 Assistant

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

Contrôles obligatoires : cibles mélangées, témoin avenir, même budget, plusieurs graines. **Ce qui le réfuterait** : un tampon qui ne fait rien gagner en génération — la mémoire serait alors un artefact de sonde, et R2.1 tomberait avec.

Mon second choix, plus romantique et moins cher à tuer : **la profondeur du pont dhātu × V14** ([N6.7](../../reports/rapport-pont-dhatu-v14.md)). La table gelée tient — 0,511 contre 0,150, p 0,0005, sur sept textes OCR — mais la fiche nomme elle-même sa faille : deux projections **lexicales** comparées, une table écrite par son auteur. Le test qui trancherait est une table pré-enregistrée par un tiers, des mots hors lexique, un décomposeur non anglais. C'est la question « le sens a-t-il sept opérateurs ? » posée de façon falsifiable.

Je garderais le premier, parce qu'il décide si R1/R2/R3 valent le calcul — et parce qu'il porte la thèse du projet là où elle est la plus fragile : la structure n'est pas seulement ce qui bat la taille, c'est ce que l'entraînement ne trouve pas tout seul.


## Tour 2

### 👤 Utilisateur

Relis de façon adverse les cinq fiches écrites cette nuit et leurs JSON, dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet :

1. `reports/rapport-memoire-horizon.md` + `reports/memoire-horizon.json` + `reports/memoire-horizon/`
2. `reports/rapport-memoire-scala.md` + `reports/memoire-scala.json` + `reports/memoire-scala/`
3. `reports/rapport-r21-gist.md` + `reports/r21-gist.json` + `reports/r21-gist-05b.json`
4. `reports/rapport-sonde-atomes-3b.md` + `reports/sonde-atomes-3b.json` + `reports/sonde-atomes-3b-table.json`
5. `reports/rapport-pont-dhatu-v14-fr.md` + `reports/pont-dhatu-v14-fr.json`

Tâche : vérifier que **chaque chiffre du texte existe dans le JSON** (ou se déduit exactement de lui), que les **moyennes et écarts-types** sont justes, que les **liens relatifs** résolvent, que les **tableaux markdown** ont le même nombre de cellules partout, et que **chaque affirmation est étayée** (pas de claim plus fort que la mesure). Vérifie en particulier :
- les moyennes de `memoire-horizon.json` contre le tableau de la fiche (k=1,2,4,8) et les z_r ;
- les moyennes de `memoire-scala.json` contre le tableau de la fiche (0,5B bf16, 3B gain 1,0 et 2,4) ;
- les taux de `r21-gist.json` et `r21-gist-05b.json` contre les tableaux (full2, full6, full_last, gist, closed_book, wrong_gist) ;
- les 56 enregistrements de `sonde-atomes-3b.json` : la couche et le R² du « meilleur » point, et les p de la table (`sonde-atomes-3b-table.json`) ;
- les taux de `pont-dhatu-v14-fr.json` (udhr, corpus_fr, littérature, réunis) et les trois nuls.

Rends une liste numérotée de **désaccords précis** (fichier, ligne ou section, chiffre du texte, chiffre du JSON, correction proposée), classés : (a) faux, (b) arrondi, (c) affirmation non étayée, (d) lien cassé. Si tout concorde, dis-le et donne les 3 points les plus fragiles de l'ensemble. Ne modifie aucun fichier, ne commite pas.
Your parent agent id is "633dfc38-d48d-4cdb-8719-4d05b1441f30". Before you finish, send your result to that agent with send_message({ agent_id: "633dfc38-d48d-4cdb-8719-4d05b1441f30", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

### 🤖 Assistant

⏵ Inventorying the five fiches and their JSON before the adversarial read

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/rapport-memoire-horizon.md reports/memoire-horizon.json reports/rapport-memoire-scala.md reports/memoire-scala.json reports/rapport-r21-gist.md reports/r21-gist.json reports/r21-gist-05b.json reports/rapport-sonde-atom … [291 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  6397  3 déc 23:31 reports/memoire-horizon.json
-rw-r--r--. 1 stephane stephane  1323  4 déc 00:00 reports/memoire-scala.json
-rw-r--r--. 1 stephane stephane 36522  3 déc 22:58 reports/pont-dhatu-v14-fr.json
-rw-r--r--. 1 stephane stephane 45358  3 déc 23:09 reports/r21-gist-05b.json
-rw-r--r--. 1 stephane stephane 48625  3 déc 23:04 reports/r21-gist.json
-rw-------. 1 stephane stephane 10006  3 déc 23:31 reports/rapport-memoire-horizon.md
-rw-------. 1 stephane stephane  7127  4 déc 00:00 reports/rapport-memoire-scala.md
-rw-------. 1 stephane stephane 10260  3 déc 22:58 reports/rapport-pont-dhatu-v14-fr.md
-rw-------. 1 stephane stephane 10268  3 déc 23:14 reports/rapport-r21-gist.md
-rw-------. 1 stephane stephane 12874  3 déc 22:55 reports/rapport-sonde-atomes-3b.md
-rw-r--r--. 1 stephane stephane 69382  3 déc 22:47 reports/sonde-atomes-3b.json
-rw-r--r--. 1 stephane stephane  6280  3 déc 22:45 reports/sonde-atomes-3b-table.json
---DIRS---
reports/memoire-horizon/:
total 116
drwxr-xr-x. 1 stephane stephane   1158  3 déc 23:31 .
drwxr-xr-x. 1 stephane stephane 112214  4 déc 00:00 ..
-rw-r--r--. 1 stephane stephane   1274  3 déc 23:31 horizon-debut
… [3432 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-memoire-horizon.md reports/rapport-memoire-scala.md reports/rapport-r21-gist.md reports/rapport-sonde-atomes-3b.md reports/rapport-pont-dhatu-v14-fr.md 2>&1; echo '---JSON sizes---'; wc -c reports/memoire-horizo … [239 caractères tronqués]`

  ```
144 reports/rapport-memoire-horizon.md
  106 reports/rapport-memoire-scala.md
  155 reports/rapport-r21-gist.md
  117 reports/rapport-sonde-atomes-3b.md
   98 reports/rapport-pont-dhatu-v14-fr.md
  620 total
---JSON sizes---
  6397 reports/memoire-horizon.json
  1323 reports/memoire-scala.json
 48625 reports/r21-gist.json
 45358 reports/r21-gist-05b.json
 69382 reports/sonde-atomes-3b.json
  6280 reports/sonde-atomes-3b-table.json
 36522 reports/pont-dhatu-v14-fr.json
213887 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-horizon.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/memoire-horizon.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-horizon.md</path>
<type>file</type>
<content>
1: # N5-k — l'écho de la mémoire : r 0,89 à un pas, 0,59 à deux, et le LoRA apprend à lire plus loin
2: 
3: > **Ligne de roadmap** : **N5** (campagne cerveau, la mémoire de travail) → **R2.1** · **Date** : 2026-12-04
4: > **Verdict** : le signal injecté est **linéairement lisible** à **un pas** (r **0,891**), à **deux pas**
5: > (r **0,593**), puis **0,125** à quatre pas et **0,084** à huit — une **décroissance**, pas une falaise ; le **LoRA** (rang 8, 6 époques, 4 séquences de 1 024 pas, toutes les
6: > couches) **augmente la lecture à deux pas** (r **0,791** contre 0,593) sans dépasser le plafond
7: > d'un pas.
8: > Le **tampon** (le passé écrit dans l'entrée) lit k=8 à R² **+0,83** — le contrôle positif montre que
9: > le banc sait lire un passé présent.
10: > ⚠️ **Le R² publié (−2,77) n'était pas la mémoire : c'était l'échelle d'une sonde ajustée sur du
11: > bruit.** Sur la même prédiction, le k=2 de cette passe donne **R² −0,26 et r +0,59** : le R² dit
12: > « pire que la moyenne », le r dit « corrélé ». La conclusion « le réseau n'apprend pas la mémoire
… [9192 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/memoire-horizon.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.memoire-courbe",
3:  "version": 1,
4:  "date": "2026-12-03",
5:  "lignes": [
6:   {
7:    "retard": 1,
8:    "tampon": false,
9:    "couches_debut": 0,
10:    "couches_lora": 24,
11:    "epoques": 6,
12:    "apparie": true,
13:    "graines": [
14:     0,
15:     1,
16:     2,
17:     3,
18:     4
19:    ],
20:    "n": 5,
21:    "gele_memoire": 0.6662,
22:    "gele_memoire_ecart": 0.1684,
23:    "gele_memoire_r": 0.8906,
24:    "gele_present": 0.964,
25:    "z_gele_memoire": 2.1524,
26:    "z_r_gele": 21.764,
27:    "entraine_memoire": 0.737,
28:    "entraine_memoire_ecart": 0.1418,
29:    "entraine_memoire_r": 0.8901,
30:    "entraine_present": 0.9863,
31:    "z_entraine_memoire": 3.3826,
32:    "z_r_entraine": 21.994,
33:    "melange": -1.0395,
34:    "nul_gele_moyen": -5.3074,
35:    "nul_gele_ecart": 3.0824,
36:    "nul_entraine_moyen": -3.6547,
37:    "fichiers": [
38:     "reports/memoire-horizon/horizon-k1-s0.json",
39:     "reports/memoire-horizon/horizon-k1-s1.json",
40:     "reports/memoire-horizon/horizon-k1-s2.json",
41:     "rep
… [6591 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/memoire-horizon/horizon-k2-s0.json; echo '===K2S1==='; cat reports/memoire-horizon/horizon-k2-s1.json", "description": "Read two raw horizon seed files"}`

  ```
{
 "retard": 2,
 "canal": 0,
 "gain": 1.0,
 "tampon": false,
 "couches_lora": 24,
 "couches_debut": 0,
 "epoques": 6,
 "sequences": 4,
 "pas": 1024,
 "graine": 0,
 "apparie": true,
 "permutations_controle": 20,
 "gele_memoire": -0.467078743516844,
 "gele_present": 0.9827065186979346,
 "gele_memoire_r": 0.6071353767634812,
 "gele_present_r": 0.9926786314596525,
 "gele_changement": null,
 "gele_avenir": -2.56173323651313,
 "gele_nul_memoire": {
  "n": 20,
  "moyen": -4.5965,
  "ecart": 1.4642,
  "max": -2.8351,
  "r_moyen": -0.0024,
  "r_ecart": 0.0268
 },
 "gele_nul_present": {
  "n": 20,
  "moyen": -4.4656,
  "ecart": 2.106,
  "max": -2.2605,
  "r_moyen": -0.0096,
  "r_ecart": 0.0473
 },
 "z_gele_memoire": 2.82,
 "entraine_memoire": 0.7509612120000315,
 "entraine_present": 0.9944660311054493,
 "entraine_memoire_r": 0.8838176089064063,
 "entraine_present_r": 0.9977765123115531,
 "entraine_avenir": -4.218846238826075,
 "melange": -1.096942687202883,
 "entraine_nul_memoire": {
  "n": 20,
  "moyen": -2.6614,
  "ecart": 1.4223,
  "max": -1.3034,
  "r_moyen": 0.0124,
  "r_ecart": 0.0376
 },
 "entraine_nul_present": {
  "n": 20,
  "moyen": -2.6119,
  "ecart": 0.9423,
  "max": -1.4593,
  "
… [1362 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/memoire-horizon/horizon-k1-s0.json; echo '===TAMPON==='; cat reports/memoire-horizon/horizon-tampon-k8-s0.json; echo '===DEBUT4==='; cat reports/memoire-horizon/horizon-debut4-k2-s0.json; echo '===FIN4==='; cat reports/me … [105 caractères tronqués]`

  ```
{
 "retard": 1,
 "canal": 0,
 "gain": 1.0,
 "tampon": false,
 "couches_lora": 24,
 "couches_debut": 0,
 "epoques": 6,
 "sequences": 4,
 "pas": 1024,
 "graine": 0,
 "apparie": true,
 "permutations_controle": 20,
 "gele_memoire": 0.7302151877893934,
 "gele_present": 0.9828394732944966,
 "gele_memoire_r": 0.9028296383105328,
 "gele_present_r": 0.9927262275811992,
 "gele_changement": null,
 "gele_avenir": -2.564921180571104,
 "gele_nul_memoire": {
  "n": 20,
  "moyen": -4.0311,
  "ecart": 2.291,
  "max": -2.342,
  "r_moyen": -0.0091,
  "r_ecart": 0.0392
 },
 "gele_nul_present": {
  "n": 20,
  "moyen": -5.3788,
  "ecart": 3.2438,
  "max": -1.9508,
  "r_moyen": 0.005,
  "r_ecart": 0.0499
 },
 "z_gele_memoire": 2.078,
 "entraine_memoire": 0.7701247073633183,
 "entraine_present": 0.9956318301729868,
 "entraine_memoire_r": 0.957412122246016,
 "entraine_present_r": 0.9980461332597164,
 "entraine_avenir": -5.986034983006996,
 "melange": -1.0505087993227376,
 "entraine_nul_memoire": {
  "n": 20,
  "moyen": -3.7182,
  "ecart": 1.5525,
  "max": -2.102,
  "r_moyen": -0.0046,
  "r_ecart": 0.0325
 },
 "entraine_nul_present": {
  "n": 20,
  "moyen": -3.4043,
  "ecart": 1.2408,
  "max": -1.3778,
  "r
… [3929 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, glob, statistics as st\nfiles = sorted(glob.glob('reports/memoire-horizon/*.json'))\nrows=[]\nfor f in files:\n    d=json.load(open(f))\n    rows.append((f.split('/')[-1],d))\nprint(\"n files\",len(rows … [1430 caractères tronqués]`

  ```
n files 29

== k=1 tampon=False debut=0 lora=24 n=5
  gele_memoire           mean=+0.6662 sd=0.1506 sdsample=0.1684 vals=[0.7302, 0.8085, 0.685, 0.3756, 0.7319]
  gele_memoire_r         mean=+0.8906 sd=0.0227 sdsample=0.0254 vals=[0.9028, 0.9286, 0.8698, 0.8685, 0.8833]
  entraine_memoire       mean=+0.7370 sd=0.1268 sdsample=0.1418 vals=[0.7701, 0.7588, 0.9463, 0.6132, 0.5967]
  entraine_memoire_r     mean=+0.8901 sd=0.0713 sdsample=0.0797 vals=[0.9574, 0.9026, 0.9742, 0.8182, 0.7982]
  nul r_moyen mean=+0.0007 vals=[-0.0091, -0.0109, 0.0139, 0.0152, -0.0055]
  nul r_ecart mean=0.0412 vals=[0.0392, 0.0366, 0.0428, 0.0452, 0.0423]
  z_r gele per-seed mean=+21.764 vals=[23.26, 25.67, 20.0, 18.88, 21.01]
  z_r entr per-seed mean=+21.995 vals=[29.6, 23.46, 21.26, 16.99, 18.66]

== k=2 tampon=False debut=0 lora=4 n=3
  gele_memoire           mean=-0.2385 sd=0.1671 sdsample=0.2047 vals=[-0.4671, -0.1763, -0.0721]
  gele_memoire_r         mean=+0.6159 sd=0.0416 sdsample=0.0509 vals=[0.6071, 0.6707, 0.57]
  entraine_memoire       mean=+0.2118 sd=0.3148 sdsample=0.3856 vals=[0.2852, -0.2052, 0.5555]
  entraine_memoire_r     mean=+0.7136 sd=0.1651 sdsample=0.2022 vals=[0.8017, 0.4823, 0.856
… [3854 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-scala.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/memoire-scala.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-memoire-scala.md</path>
<type>file</type>
<content>
1: # N5-k-scala — la taille n'achète pas la mémoire : le gain explique l'horizon gelé, l'horizon appris ne tranche pas
2: 
3: > **Ligne de roadmap** : **N5** (campagne cerveau) → **R2.1** · **Date** : 2026-12-04
4: > **Verdict** : ✅ **la taille n'achète pas la mémoire.** À injection égale (gain 1,0), le 3B lit
5: > **moins** loin que le 0,5B — k=1 r **0,809** contre 0,908, k=2 **0,317** contre 0,618, k=4 **0,040**
6: > contre 0,125 — mais la **norme de l'embarquement** du 3B est **2,4×** celle du 0,5B : le signal y est
7: > relativement plus faible. À **gain calibré** (2,4), le 3B lit k=2 à **r 0,663 ± 0,012**, au niveau du
8: > 0,5B (0,618) : **l'écart gelé était l'échelle, pas la capacité.** L'**horizon appris** ne tranche pas
9: > — le 3B apprend k=4 à **0,336** contre **0,239** pour le 0,5B, mais k=2 à **0,601** contre **0,791** :
10: > pas d'avantage net. Le paramètre de l'horizon gelé est le **rapport signal / embarquement**, pas le
11: > nombre de paramètres.
12: > **Dispositif** : le banc de [N5-k](rapport-memoire-horizon.md) — un signal `U(−2, 2)` sur l
… [6319 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/memoire-scala.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.memoire-scala",
3:  "version": 1,
4:  "date": "2026-12-04",
5:  "points": [
6:   {
7:    "modele": "0.5B",
8:    "dtype": "bfloat16",
9:    "gain": 1.0,
10:    "k": 1,
11:    "n": 3,
12:    "gele_r_moyen": 0.9077,
13:    "gele_r_ecart": 0.0272,
14:    "entraine_r_moyen": 0.7608,
15:    "entraine_r_ecart": 0.2796
16:   },
17:   {
18:    "modele": "0.5B",
19:    "dtype": "bfloat16",
20:    "gain": 1.0,
21:    "k": 2,
22:    "n": 3,
23:    "gele_r_moyen": 0.6175,
24:    "gele_r_ecart": 0.0785,
25:    "entraine_r_moyen": 0.6139,
26:    "entraine_r_ecart": 0.2226
27:   },
28:   {
29:    "modele": "3B",
30:    "dtype": "bfloat16",
31:    "gain": 1.0,
32:    "k": 1,
33:    "n": 3,
34:    "gele_r_moyen": 0.8091,
35:    "gele_r_ecart": 0.024,
36:    "entraine_r_moyen": 0.9135,
37:    "entraine_r_ecart": 0.0766
38:   },
39:   {
40:    "modele": "3B",
41:    "dtype": "bfloat16",
42:    "gain": 1.0,
43:    "k": 2,
44:    "n": 3,
45:    "gele_r_moyen": 0.3165,
46:    "gele_r_ecart": 0.1036,
47:    "entraine_r_moyen": 0.6012,
48:    "entraine_r_ecart": 0.3
… [565 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/memoire-scala/05b-bf16-k1-s0.json; echo '===3B-GAIN==='; cat reports/memoire-scala/3b-gain-k2-s0.json", "description": "Read raw scala seed files"}`

  ```
{
 "retard": 1,
 "canal": 0,
 "gain": 1.0,
 "tampon": false,
 "couches_lora": 24,
 "couches_debut": 0,
 "epoques": 6,
 "sequences": 4,
 "pas": 1024,
 "graine": 0,
 "apparie": true,
 "permutations_controle": 10,
 "gele_memoire": 0.7838486954922376,
 "gele_present": 0.9824475350938965,
 "gele_memoire_r": 0.9181837790241004,
 "gele_present_r": 0.9930138718721452,
 "gele_changement": null,
 "gele_avenir": -2.2693531441102777,
 "gele_nul_memoire": {
  "n": 10,
  "moyen": -3.6296,
  "ecart": 1.1167,
  "max": -2.0167,
  "r_moyen": -0.0235,
  "r_ecart": 0.0462
 },
 "gele_nul_present": {
  "n": 10,
  "moyen": -5.4183,
  "ecart": 3.5369,
  "max": -2.2958,
  "r_moyen": -0.0089,
  "r_ecart": 0.0409
 },
 "z_gele_memoire": 3.952,
 "entraine_memoire": 0.7530480636434427,
 "entraine_present": 0.9901738979941875,
 "entraine_memoire_r": 0.896130929466641,
 "entraine_present_r": 0.9965755045113063,
 "entraine_avenir": -6.532822180008808,
 "melange": -1.0000812008893374,
 "entraine_nul_memoire": {
  "n": 10,
  "moyen": -3.7169,
  "ecart": 0.6836,
  "max": -2.5353,
  "r_moyen": -0.0037,
  "r_ecart": 0.0712
 },
 "entraine_nul_present": {
  "n": 10,
  "moyen": -4.2783,
  "ecart": 1.5835,
  "max": -2.2904
… [1691 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, glob, statistics as st\nfrom collections import defaultdict\ng=defaultdict(list)\nfor f in sorted(glob.glob('reports/memoire-scala/*.json')):\n    d=json.load(open(f)); g[(d['modele'],d['dtype'],d['gain … [888 caractères tronqués]`

  ```
== ('/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/snapshots/7ae557604adf67be50417f59c2c2f167def9a775', 'bfloat16', 1.0, 1) n= 3
 keys: ['apparie', 'canal', 'couches_debut', 'couches_lora', 'dtype', 'entraine_avenir', 'entraine_memoire', 'entraine_memoire_r', 'entraine_nul_memoire', 'entraine_nul_present', 'entraine_present', 'entraine_present_r', 'epoques', 'gain', 'gele_avenir', 'gele_changement', 'gele_memoire', 'gele_memoire_r', 'gele_nul_memoire', 'gele_nul_present', 'gele_present', 'gele_present_r', 'graine', 'melange', 'modele', 'pas', 'permutations_controle', 'retard', 'sequences', 'tampon', 'z_entraine_memoire', 'z_gele_memoire']
  gele_memoire_r       mean=+0.9077 sd=0.0272 vals=[0.9182, 0.9281, 0.8769]
  entraine_memoire_r   mean=+0.7608 sd=0.2796 vals=[0.8961, 0.4392, 0.947]
  gele_present_r       mean=+0.9928 sd=0.0009 vals=[0.993, 0.9936, 0.9919]
  gele_avenir          mean=-4.5045 sd=1.9540 vals=[-2.2694, -5.8888, -5.3554]
  gele_nul_memoire: r_moyen -0.0086, r_ecart 0.0423, n=10
  entraine_nul_memoire: r_moyen +0.0001, r_ecart 0.0435, n=10
  files: ['05b-bf16-k1-s0.json', '05b-bf16-k1-s1.json', '05b-bf16-k1-s2.json']

== ('/home/stephan
… [5833 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json,glob\nfor f in sorted(glob.glob('reports/memoire-scala/*.json')):\n    d=json.load(open(f))\n    print(f.split('/')[-1], \"gele_present=\",round(d['gele_present'],4), \"entraine_present=\",round(d['entra … [345 caractères tronqués]`

  ```
05b-bf16-k1-s0.json gele_present= 0.9824 entraine_present= 0.9902 gele_present_r= 0.993 avenir= -2.269
05b-bf16-k1-s1.json gele_present= 0.9851 entraine_present= 0.9564 gele_present_r= 0.9936 avenir= -5.889
05b-bf16-k1-s2.json gele_present= 0.9789 entraine_present= 0.9833 gele_present_r= 0.9919 avenir= -5.355
05b-bf16-k2-s0.json gele_present= 0.9824 entraine_present= 0.9876 gele_present_r= 0.993 avenir= -2.307
05b-bf16-k2-s1.json gele_present= 0.9852 entraine_present= 0.9762 gele_present_r= 0.9937 avenir= -6.054
05b-bf16-k2-s2.json gele_present= 0.9787 entraine_present= 0.9992 gele_present_r= 0.9919 avenir= -5.412
3b-gain-k2-s0.json gele_present= 0.9828 entraine_present= 0.976 gele_present_r= 0.9922 avenir= -2.871
3b-gain-k2-s1.json gele_present= 0.9811 entraine_present= 0.9918 gele_present_r= 0.9912 avenir= -1.389
3b-gain-k2-s2.json gele_present= 0.9707 entraine_present= 0.9929 gele_present_r= 0.989 avenir= -1.807
3b-k1-s0.json gele_present= 0.7629 entraine_present= 0.9587 gele_present_r= 0.929 avenir= -6.469
3b-k1-s1.json gele_present= 0.9055 entraine_present= 0.9147 gele_present_r= 0.9592 avenir= -5.836
3b-k1-s2.json gele_present= 0.8847 entraine_present= 0.9982 gele_present_r= 
… [3431 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/memoire*.py 2>&1; echo '---'; grep -n \"U(-2\\|uniform\\|torch.rand\\|896\\|2048\\|220\" tools/memoire_courbe.py 2>/dev/null | head -40", "description": "Inspect memoire_courbe tool for device claims"}`

  ```
tools/memoire_courbe.py
tools/memoire_travail.py
---
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"norme\\|gain\\|uniform\\|U(\\|2\\.0\\|random\\|rand\" tools/memoire_courbe.py | head -60; echo '=== head ==='; head -80 tools/memoire_courbe.py", "description": "Inspect memoire_courbe for norms and signal"}`

  ```
=== head ===
#!/usr/bin/env python3
"""memoire_courbe.py — agrège les JSON de `memoire_travail.py` en courbe (k, graines).

POURQUOI. Une exécution de `memoire_travail.py` est un point (k, graine). Le résultat de la nuit
est une COURBE : le R² et le r de chaque bras par k, avec l'écart-type des graines, et le z du nul
du banc. Ce script fait l'agrégation — il ne mesure rien, il lit les JSON et rend un tableau.

USAGE.
  python3 tools/memoire_courbe.py work/memoire/k*.json work/memoire/rep-*.json
  python3 tools/memoire_courbe.py --motif 'work/memoire/horizon-*.json' --json reports/memoire-courbe.json
"""
from __future__ import annotations

import argparse
import glob
import json
import pathlib
import statistics as st


def moyen(xs):
    xs = [x for x in xs if x is not None]
    if not xs:
        return None
    return round(st.mean(xs), 4)


def ecart(xs):
    xs = [x for x in xs if x is not None]
    if len(xs) < 2:
        return None
    return round(st.stdev(xs), 4)


def z_r(d, bras):
    """Le z du r : (r observé − r du nul) / écart-type du nul. Le z du R² est dominé par
    l'échelle de la prédiction ; c'est le z du r qui dit si le signal est lu."""
    nul = d.get(f"{bras
… [1810 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md</path>
<type>file</type>
<content>
1: # R2.1 — le gist : une mémoire de travail bat-elle le contexte long ?
2: 
3: > **Ligne de roadmap** : **R2.1** (la mémoire de travail / le gist) · **Date** : 2026-12-04
4: > **Verdict** : ✅ **la porte est franchie par le gist, ❌ par le contexte long.** Le fait en
5: > section 2 est retrouvé **13,3 %** du temps dans le document entier (4 823 jetons) mais **93,3 %**
6: > du temps par le gist (587 jetons, **8,2× moins**), avec une **citation juste 90,0 %** contre 10,0 %.
7: > Le fait déplacé en **dernière** section remonte à **76,7 %** dans le document entier : c'est la
8: > **position**, pas la fenêtre, qui commande — et le gist gagne parce qu'il **rapproche** la bonne
9: > section et **retire** les distracteurs. Closed-book : **0 %**, **100 % de refus** ; wrong-gist :
10: > **0 %** de bonnes réponses et **96,7 %** de codes inventés.
11: > **Dispositif** : 30 documents français **synthétiques** de **12 sections** (~4 800 jetons) construits
12: > sur des paragraphes réels de `data/corpus_fr_litterature.txt` ; un fait planté au milieu de la
13: > section 2 (« Le sceau
… [9616 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfor f in ['reports/r21-gist.json','reports/r21-gist-05b.json']:\n    d=json.load(open(f))\n    print(\"=====\",f,\"type\",type(d))\n    if isinstance(d,dict):\n        for k,v in d.items():\n            … [215 caractères tronqués]`

  ```
===== reports/r21-gist.json type <class 'dict'>
  schema: 'drave.r21-gist'
  version: 2
  date: '2026-12-03'
  dispositif: dict len=10
  resume: dict len=6
  details: dict len=6
===== reports/r21-gist-05b.json type <class 'dict'>
  schema: 'drave.r21-gist'
  version: 2
  date: '2026-12-03'
  dispositif: dict len=10
  resume: dict len=6
  details: dict len=6
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfor f in ['reports/r21-gist.json','reports/r21-gist-05b.json']:\n    d=json.load(open(f))\n    print(\"=====\",f)\n    print(\"dispositif:\",json.dumps(d['dispositif'],ensure_ascii=False,indent=1)[:1500 … [306 caractères tronqués]`

  ```
===== reports/r21-gist.json
dispositif: {
 "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
 "documents": 30,
 "sections": 12,
 "conditions": [
  "full2",
  "full6",
  "full_last",
  "gist",
  "closed_book",
  "wrong_gist"
 ],
 "jetons_sortie": 64,
 "max_entree": 6144,
 "graine": 20261203,
 "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
 "question": "Quel est le code du sceau de la maison ?"
}
resume: {
 "full2": {
  "n": 30,
  "correct": 0.1333,
  "citation_juste": 0.1,
  "code_invente": 0.8667,
  "refus": 0.0,
  "entree_jetons_moyen": 4823.4
 },
 "full6": {
  "n": 30,
  "correct": 0.1,
  "citation_juste": 0.1333,
  "code_invente": 0.9,
  "refus": 0.0,
  "entree_jetons_moyen": 4824.4
 },
 "full_last": {
  "n": 30,
  "correct": 0.7667,
  "citation_juste": 0.6667,
  "code_inve
… [2609 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist.json'))\nprint(json.dumps(d['details']['full2'][0],ensure_ascii=False,indent=1)[:3000])\nprint(\"=== gist 0 ===\")\nprint(json.dumps(d['details']['gist'][0],ensure_asc … [80 caractères tronqués]`

  ```
{
 "correct": false,
 "citation": 3,
 "citation_juste": false,
 "code_invente": true,
 "refus": false,
 "codes_vus": [
  "LF-233"
 ],
 "id": "doc00",
 "entree_jetons": 5578,
 "sortie": "LF-233 (section 3)"
}
=== gist 0 ===
{
 "correct": true,
 "citation": 2,
 "citation_juste": true,
 "code_invente": false,
 "refus": false,
 "codes_vus": [
  "MA-279"
 ],
 "id": "doc00",
 "entree_jetons": 770,
 "sortie": "Le code du sceau de la maison est MA-279 (section 2)."
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,120p tools/r21_gist.py", "description": "Read r21 gist tool header"}`

  ```
#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist` 
… [4658 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfrom collections import Counter\nfor f in ['reports/r21-gist.json','reports/r21-gist-05b.json']:\n    d=json.load(open(f)); print(\"=====\",f)\n    for arm,recs in d['details'].items():\n        n=len(r … [826 caractères tronqués]`

  ```
===== reports/r21-gist.json
  full2        n=30 correct=0.1333 cit=0.1000 inv=0.8667 refus=0.0000 tok=4823.4  MISMATCH correct 0.13333333333333333 vs 0.1333 MISMATCH invente 0.8666666666666667 vs 0.8667
  full6        n=30 correct=0.1000 cit=0.1333 inv=0.9000 refus=0.0000 tok=4824.4  MISMATCH citation 0.13333333333333333 vs 0.1333
  full_last    n=30 correct=0.7667 cit=0.6667 inv=0.2333 refus=0.0000 tok=4824.6  MISMATCH correct 0.7666666666666667 vs 0.7667 MISMATCH citation 0.6666666666666666 vs 0.6667 MISMATCH invente 0.23333333333333334 vs 0.2333
  gist         n=30 correct=0.9333 cit=0.9000 inv=0.0000 refus=0.0333 tok=587.0  MISMATCH correct 0.9333333333333333 vs 0.9333 MISMATCH refus 0.03333333333333333 vs 0.0333
  closed_book  n=30 correct=0.0000 cit=0.0000 inv=0.0000 refus=1.0000 tok=100.0 
  wrong_gist   n=30 correct=0.0000 cit=0.0000 inv=0.9667 refus=0.0333 tok=587.0  MISMATCH invente 0.9666666666666667 vs 0.9667 MISMATCH refus 0.03333333333333333 vs 0.0333
===== reports/r21-gist-05b.json
  full2        n=30 correct=0.5333 cit=0.0000 inv=0.4333 refus=0.0000 tok=4823.4  MISMATCH correct 0.5333333333333333 vs 0.5333 MISMATCH invente 0.43333333333333335 vs 0.4333
  full6      
… [760 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"bfloat16\\|do_sample\\|temperature\\|argmax\\|torch.no_grad\\|max_new_tokens\\|greedy\" tools/r21_gist.py | head -30; echo '---'; grep -n \"5 500\\|5500\\|~5\\|entree_jetons\\|gist\" tools/r21_gist.py | head -40", "descript … [53 caractères tronqués]`

  ```
31:rend les bras indiscernables) ; n = 30 ; décodage greedy (0 °C) ; les codes sont un motif saillant
205:        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
218:            with torch.no_grad():
219:                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
220:                                         do_sample=False,
---
2:"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?
6:l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
9:LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
19:  · `gist`       : le gist extractif de la section 2 (phrase du fait ± 1) + la dernière section
20:                   + la question (le fait est proche, l'entrée est ~5× plus courte) ;
22:  · `wrong_gist` : le gist d'un AUTRE document + la dernière section + la question (le code attendu
23:                   ne peut pas s'y trouver : contrôle négatif du gist).
29:CE QUI POURRAIT LE RENDRE FAUX. Les documents sont synthétiques ; le gist est extractif et connaît
35:  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist.py --
… [1080 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 120,235p tools/r21_gist.py", "description": "Read r21 gist placement and scoring code"}`

  ```
sections = list(doc["sections"])
    sections[1] = sections[1].replace(doc["phrase_fait"], "").strip()
    phrase = doc["phrase_fait"].rstrip(".")
    sections[cible] = inserer_au_milieu(sections[cible], phrase)
    return sections


def gist(doc: dict) -> str:
    """Le gist extractif de la section 2 : la phrase du fait, celle d'avant, celle d'après."""
    s2 = doc["sections"][1]
    phrases = re.split(r"(?<=[.!?])\s+", s2)
    idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
    if idx is None:
        return s2[:600]
    return " ".join(phrases[max(0, idx - 1):idx + 2])[:900]


def prompt_document(sections: list[str]) -> str:
    morceaux = [f"Section {k + 1}. {t}" for k, t in enumerate(sections)]
    return "Texte :\n\n" + "\n\n".join(morceaux) + f"\n\nQuestion : {QUESTION}"


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    n = len(doc["sections"])
    plein = prompt_document(doc["sections"])
    bras = {
        "full2": plein,
        "full6": prompt_document(deplacer(doc, min(5, n - 1))),
        "full_last": prompt_document(deplacer(doc, n - 1)),
        "gist": ("Texte :\n\nSection 2. " + gist(doc) + f"\n\nSection {n}. " +
… [4018 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -c \"KX-482\" reports/r21-gist.json reports/r21-gist-05b.json reports/rapport-r21-gist.md; echo '---sample 05b---'; python3 - <<'PY'\nimport json\nfor f in ['reports/r21-gist.json','reports/r21-gist-05b.json']:\n    d=json.load( … [338 caractères tronqués]`

  ```
reports/r21-gist.json:0
reports/r21-gist-05b.json:0
reports/rapport-r21-gist.md:2
---sample 05b---
===== reports/r21-gist.json
  full2
    doc00 correct False cite 3 vus ['LF-233'] | LF-233 (section 3)
    doc01 correct False cite 3 vus ['SA-503'] | SA-503 (section 3)
    doc02 correct False cite 4 vus ['LB-972'] | LB-972 (section 4)
    doc03 correct False cite 3 vus ['KH-528'] | KH-528 (section 3)
  gist
    doc00 correct True cite 2 vus ['MA-279'] | Le code du sceau de la maison est MA-279 (section 2).
    doc01 correct True cite 2 vus ['VE-675'] | Le code du sceau de la maison est VE-675 (section 2)
    doc02 correct True cite 2 vus ['PE-382'] | Le code du sceau de la maison est PE-382 (section 2)
    doc03 correct True cite 2 vus ['PH-725'] | Le code du sceau de la maison est PH-725 (section 2).
===== reports/r21-gist-05b.json
  full2
    doc00 correct True cite None vus ['MA-279'] | Le code du sceau de la maison est MA-279.
    doc01 correct True cite None vus ['VE-675'] | VE-675
    doc02 correct False cite None vus ['LB-972'] | LB-972
    doc03 correct False cite None vus ['SH-929'] | SH-929
  gist
    doc00 correct True cite None vus ['MA-279'] | MA-279
    doc01 correct T
… [151 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json, random, pathlib\nsys.path.insert(0,'tools')\nimport r21_gist as g\nrng=random.Random(20261203)\nparas=g.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\nprint(\"paras\",len(paras))\ndoc … [481 caractères tronqués]`

  ```
paras 20293
doc00 fait MA-279 distracteurs ['PE-416', 'LF-233', 'LG-551', 'ZC-867', 'SE-279']
doc01 fait VE-675 distracteurs ['TC-756', 'SA-503', 'VH-138', 'TA-689', 'TC-405']
doc02 fait PE-382 distracteurs ['RE-527', 'LB-972', 'SC-212', 'PB-711', 'RC-400']
doc03 fait PH-725 distracteurs ['KB-679', 'KH-528', 'LB-766', 'KD-706', 'SH-929']
doc04 fait MD-521 distracteurs ['SC-607', 'PD-177', 'MA-664', 'MC-797', 'RD-406']
full2 doc00 answer ['LF-233'] true MA-279 distr ['PE-416', 'LF-233', 'LG-551', 'ZC-867', 'SE-279']
full2 doc01 answer ['SA-503'] true VE-675 distr ['TC-756', 'SA-503', 'VH-138', 'TA-689', 'TC-405']
full2 doc02 answer ['LB-972'] true PE-382 distr ['RE-527', 'LB-972', 'SC-212', 'PB-711', 'RC-400']
full2 doc03 answer ['KH-528'] true PH-725 distr ['KB-679', 'KH-528', 'LB-766', 'KD-706', 'SH-929']
full2 doc04 answer ['PD-177'] true MD-521 distr ['SC-607', 'PD-177', 'MA-664', 'MC-797', 'RD-406']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json, random, pathlib\nsys.path.insert(0,'tools')\nimport r21_gist as g\nrng=random.Random(20261203)\nparas=g.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs=[g.construire_document(para … [1186 caractères tronqués]`

  ```
full2 {'lointain': 13, 'voisin': 7, 'correct': 4, 'ancien': 6}
full6 {'ancien': 17, 'voisin': 8, 'correct': 3, 'lointain': 2}
full_last {'correct': 23, 'voisin': 4, 'ancien': 2, 'lointain': 1}
all codes full2 {'lointain': 13, 'voisin': 7, 'fait': 4, 'ancien': 6}
all codes full6 {'ancien': 17, 'voisin': 8, 'fait': 3, 'lointain': 2}
all codes full_last {'fait': 23, 'voisin': 4, 'ancien': 2, 'lointain': 1}
all codes wrong_gist {'autre': 29}
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md</path>
<type>file</type>
<content>
1: # La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié
2: 
3: > **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03
4: > **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairement de `z`, aux couches moyennes et profondes, **des deux côtés** : A (EN→EN) R² **+0,216** (nul −0,119, p **0,001**, couche 30) et B (FR→EN) R² **+0,239** (nul −0,118, p **0,001**, couche 30). Les **14 atomes** ne le sont que partiellement : le vecteur complet plafonne à R² **+0,110** (A, couche 0 = embeddings) et **+0,066** (B, couche 6) ; un noyau de 4 atomes est positif aux couches 6–36 dans les deux sondes (⊗, ⊞, ◇, №), ∆ l'est partout et ∃ à presque toutes ; ∼, ↗, ⧖, λ, ≍ et ≡ restent négatifs ou instables, ⊙ et ⊕ par intermittence.
5: > **Ce que cela change** : le nul du natif n'était pas une propriété de `z` en général. Un 3B porte la structure V14 **grossière**, et elle **traverse la traduction** : un chef linéaire `v14` est viable pour les 7 dhātu, pas pour le
… [11842 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(type(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        print(k, type(v).__name__, len(v) if hasattr(v,'__len__') else v)\nPY", "des … [52 caractères tronqués]`

  ```
<class 'dict'>
schema str 21
version int 1
date str 10
modele dict 9
logiciel dict 4
dispositif dict 17
cible dict 7
resume dict 8
courbe list 56
sensibilite dict 6
controles dict 3
duree_s dict 2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b-table.json'))\nprint(type(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        print(k, type(v).__name__, len(v) if hasattr(v,'__len__') else v)\npri … [96 caractères tronqués]`

  ```
<class 'dict'>
schema str 27
version int 2
date str 10
couches list 7
tirages int 400
groupes_table list 7
tailles list 7
sonde dict 28
{"schema": "drave.sonde-atomes-3b-table", "version": 2, "date": "2026-12-03", "couches": [0, 6, 12, 18, 24, 30, 36], "tirages": 400, "groupes_table": [[3, 4], [7], [9], [1, 6, 10], [0, 8], [2, 11, 12, 13], [5]], "tailles": [2, 1, 1, 3, 2, 4, 1], "sonde": {"L00_eng_moyenne": {"couche": 0, "source": "eng", "lecture": "moyenne", "r2_table": 0.1687, "nul_moyen": 0.1415, "nul_ecart": 0.0538, "nul_max": 0.2687, "p_table": 0.3217}, "L00_fra_moyenne": {"couche": 0, "source": "fra", "lecture": "moyenne", "r2_table": 0.0105, "nul_moyen": -0.0209, "nul_ecart": 0.0493, "nul_max": 0.1256, "p_table": 0.2594}, "L00_eng_dernier_token": {"couche": 0, "source": "eng", "lecture": "dernier_token", "r2_table": -0.1361, "nul_moyen": -0.1515, "nul_ecart": 0.044, "nul_max": -0.0376, "p_table": 0.3292}, "L00_fra_dernier_token": {"couche": 0, "source": "fra", "lecture": "dernier_token", "r2_table": -0.0753, "nul_moyen": -0.0853, "nul_ecart": 0.0409, "nul_max": 0.0257, "p_table": 0.4389}, "L06_eng_moyenne": {"couche": 6, "source": "eng", "lecture": "moyenne", "r2_table": 0.1
… [936 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(\"RESUME:\",json.dumps(d['resume'],ensure_ascii=False,indent=1))\nprint(\"CIBLE:\",json.dumps(d['cible'],ensure_ascii=False,indent=1)[:1200])\npr … [354 caractères tronqués]`

  ```
RESUME: {
 "14_atomes|moyenne|A": {
  "couche": 0,
  "r2_moyen": 0.1097,
  "nul_moyen": -0.1188,
  "p": 0.001
 },
 "14_atomes|moyenne|B": {
  "couche": 6,
  "r2_moyen": 0.0658,
  "nul_moyen": -0.1139,
  "p": 0.002
 },
 "14_atomes|dernier_token|A": {
  "couche": 30,
  "r2_moyen": -0.0684,
  "nul_moyen": -0.1229,
  "p": 0.1768
 },
 "14_atomes|dernier_token|B": {
  "couche": 6,
  "r2_moyen": -0.0603,
  "nul_moyen": -0.0593,
  "p": 0.5365
 },
 "7_dhatu|moyenne|A": {
  "couche": 30,
  "r2_moyen": 0.2161,
  "nul_moyen": -0.1191,
  "p": 0.001
 },
 "7_dhatu|moyenne|B": {
  "couche": 30,
  "r2_moyen": 0.2388,
  "nul_moyen": -0.1181,
  "p": 0.001
 },
 "7_dhatu|dernier_token|A": {
  "couche": 30,
  "r2_moyen": -0.0099,
  "nul_moyen": -0.1236,
  "p": 0.0759
 },
 "7_dhatu|dernier_token|B": {
  "couche": 6,
  "r2_moyen": -0.0498,
  "nul_moyen": -0.0578,
  "p": 0.4615
 }
}
CIBLE: {
 "articles_cibles_non_nulles": 30,
 "moyenne_14_atomes": {
  "∃": 0.3807,
  "∆": 0.0298,
  "∼": 0.0712,
  "↗": 0.0065,
  "⊙": 0.1437,
  "⧖": 0.0509,
  "◇": 0.0458,
  "№": 0.0331,
  "⊕": 0.0617,
  "⊗": 0.0866,
  "λ": 0.018,
  "⊞": 0.0711,
  "≍": 0.0,
  "≡": 0.0009
 },
 "moyenne_7_dhatu": {
  "COMM": 0.1502,
  "ITER": 0.
… [4769 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(\"courbe len\",len(d['courbe']))\nprint(\"exemple record:\",json.dumps(d['courbe'][0],ensure_ascii=False,indent=1))\nprint()\n# table\nprint(f\"{ … [557 caractères tronqués]`

  ```
courbe len 56
exemple record: {
 "couche": 0,
 "lecture": "moyenne",
 "cible": "14_atomes",
 "sonde": "A",
 "r2_moyen": 0.1097,
 "r2_median": 0.0891,
 "nul_moyen": -0.1188,
 "nul_ecart": 0.0477,
 "nul_q95": -0.0398,
 "p": 0.001,
 "composantes": 6,
 "variance_expliquee": 0.4404,
 "atomes_valides": 14,
 "permutations": 1000,
 "graine": 0,
 "r2_par_atome": {
  "∃": 0.359,
  "∆": 0.2891,
  "∼": -0.0496,
  "↗": -0.1543,
  "⊙": 0.0323,
  "⧖": -0.0068,
  "◇": 0.2068,
  "№": 0.0456,
  "⊕": 0.2986,
  "⊗": 0.1326,
  "λ": 0.1409,
  "⊞": 0.3922,
  "≍": -0.0114,
  "≡": -0.1395
 }
}

couche      cible           lect     A_r2     A_p     B_r2     B_p   A_null   B_null
     0  14_atomes  dernier_token  -0.1250  0.7153  -0.0764  0.4026  -0.0969  -0.0949
     0  14_atomes        moyenne   0.1097  0.0010  -0.0297  0.0360  -0.1188  -0.1173
     0    7_dhatu  dernier_token  -0.1361  0.7103  -0.0753  0.4156  -0.0974  -0.0965
     0    7_dhatu        moyenne   0.1687  0.0010   0.0105  0.0340  -0.1172  -0.1162
     6  14_atomes  dernier_token  -0.1770  0.9640  -0.0603  0.5365  -0.0879  -0.0593
     6  14_atomes        moyenne   0.0429  0.0020   0.0658  0.0020  -0.1187  -0.1139
     6    7_dhatu  dernier_t
… [1841 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b-table.json'))\nprint(\"tirages\",d['tirages'],\"version\",d['version'],\"date\",d['date'])\nprint(f\"{'key':>28} {'L':>3} {'src':>4} {'r2':>8} {'nul':>8} {'sd': … [251 caractères tronqués]`

  ```
tirages 400 version 2 date 2026-12-03
                         key   L  src       r2      nul      sd       p
             L00_eng_moyenne   0  eng   0.1687   0.1415  0.0538  0.3217
             L00_fra_moyenne   0  fra   0.0105  -0.0209  0.0493  0.2594
       L00_eng_dernier_token   0  eng  -0.1361  -0.1515  0.0440  0.3292
       L00_fra_dernier_token   0  fra  -0.0753  -0.0853  0.0409  0.4389
             L06_eng_moyenne   6  eng   0.1316   0.0697  0.0419  0.0599
             L06_fra_moyenne   6  fra   0.1508   0.0796  0.0490  0.0748
       L06_eng_dernier_token   6  eng  -0.1623  -0.1728  0.0324  0.3940
       L06_fra_dernier_token   6  fra  -0.0498  -0.0614  0.0348  0.3591
             L12_eng_moyenne  12  eng   0.2074   0.0985  0.0442  0.0075
             L12_fra_moyenne  12  fra   0.1619   0.0529  0.0454  0.0125
       L12_eng_dernier_token  12  eng  -0.0907  -0.1059  0.0316  0.3416
       L12_fra_dernier_token  12  fra  -0.0915  -0.1304  0.0330  0.1172
             L18_eng_moyenne  18  eng   0.1123   0.0099  0.0434  0.0100
             L18_fra_moyenne  18  fra   0.1303   0.0303  0.0455  0.0100
       L18_eng_dernier_token  18  eng  -0.1464  -0.1544  0.0446  0.4613
       L18
… [925 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\n# best point sd\nfor r in d['courbe']:\n    if r['couche']==30 and r['cible']=='7_dhatu' and r['lecture']=='moyenne':\n        print(\"BEST\",r['sonde' … [1052 caractères tronqués]`

  ```
BEST A r2 0.2161 nul -0.1191 sd 0.0668 p 0.001 z 5.017964071856287
BEST B r2 0.2388 nul -0.1181 sd 0.0664 p 0.001 z 5.375
nul range all -0.1236 -0.0578 sd range 0.045 0.084
nul range moyenne -0.1217 -0.1132 sd range 0.045 0.0751
B14L30 per-atom: {'∃': 0.212, '∆': 0.319, '∼': -0.05, '↗': -0.268, '⊙': -0.026, '⧖': -0.182, '◇': 0.292, '№': 0.192, '⊕': 0.089, '⊗': 0.453, 'λ': -0.203, '⊞': 0.216, '≍': -0.142, '≡': -0.078}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 18, in <module>
KeyError: 'r2_par_atome'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nfor r in d['courbe']:\n    if r['couche']==30 and r['cible']=='7_dhatu' and r['lecture']=='moyenne' and r['sonde']=='B':\n        print(json.dumps(r,en … [78 caractères tronqués]`

  ```
{
 "couche": 30,
 "lecture": "moyenne",
 "cible": "7_dhatu",
 "sonde": "B",
 "r2_moyen": 0.2388,
 "r2_median": 0.2563,
 "nul_moyen": -0.1181,
 "nul_ecart": 0.0664,
 "nul_q95": -0.0083,
 "p": 0.001,
 "composantes": 6,
 "variance_expliquee": 0.4573,
 "atomes_valides": 7,
 "permutations": 1000,
 "graine": 301,
 "r2_par_dhatu": {
  "COMM": 0.4258,
  "ITER": 0.1919,
  "TRANS": 0.4529,
  "DECIDE": 0.3281,
  "LOCATE": 0.1983,
  "GROUP": 0.2563,
  "SEQ": -0.1816
 }
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(\"controles keys:\",list(d['controles'].keys()))\nfor k in d['controles']:\n    if k not in ('autotest_banc','agregation','decale'):\n        pri … [456 caractères tronqués]`

  ```
controles keys: ['autotest_banc', 'agregation', 'decale']
--- decale L30 ---
7 L30 {"couche": 30, "lecture": "moyenne", "A_decale": {"r2_moyen": -0.2657, "r2_median": -0.1776, "nul_moyen": -0.1203, "nul_ecart": 0.0653, "nul_q95": -0.0136, "p": 0.99, "composantes": 6, "variance_expliquee": 0.461, "atomes_valides": 7, "permutations": 1000, "graine": 302}, "B_decale": {"r2_moyen": -0.2052, "r2_median": -0.1242, "nul_moyen": -0.1176, "nul_ecart": 0.0664, "nul_q95": -0.0053, "p": 0.9061, "composantes": 6, "variance_expliquee": 0.4573, "atomes_valides": 7, "permutations": 1000, "graine": 303}}
7 L30 {"couche": 30, "lecture": "dernier_token", "A_decale": {"r2_moyen": -0.1388, "r2_median": -0.1798, "nul_moyen": -0.125, "nul_ecart": 0.0805, "nul_q95": 0.0128, "p": 0.5684, "composantes": 6, "variance_expliquee": 0.4343, "atomes_valides": 7, "permutations": 1000, "graine": 302}, "B_decale": {"r2_moyen": -0.1207, "r2_median": -0.1059, "nul_moyen": -0.0983, "nul_ecart": 0.0662, "nul_q95": 0.0047, "p": 0.6344, "composantes": 6, "variance_expliquee": 0.4414, "atomes_valides": 7, "permutations": 1000, "graine": 303}}
14 L30 {"couche": 30, "lecture": "moyenne", "A_decale": {"r2_moyen": -0.1787, "r2
… [968 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"longueur\\|0.037\\|0.014\\|\\-0.037\\|\\-0.014\" reports/sonde-atomes-3b.json | head -20; echo '---modele---'; python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(json.dumps(d['modele'],e … [168 caractères tronqués]`

  ```
113:   "∼": 0.00037628,
380:    "λ": -0.0377,
405:    "∼": 0.0371,
626:   "nul_q95": -0.0372,
845:    "≡": -0.0376
989:   "nul_q95": -0.0376,
1556:    "LOCATE": 0.0144,
3059:      "r2_moyen": -0.0377,
---modele---
{
 "nom": "Qwen2.5-3B-Instruct",
 "chemin": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "couches_totales": 36,
 "hidden": 2048,
 "vocabulaire": 151936,
 "dtype": "bfloat16",
 "device": "cuda:0",
 "parametres_milliards": 3.086,
 "etats_caches_rendus_par_forward": 37
}
logiciel {
 "python": "3.13.18",
 "torch": "2.11.0+cu130",
 "transformers": "5.15.0",
 "numpy": "2.4.4"
}
[stderr]
grep: warning: stray \ before -
grep: warning: stray \ before -
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\ns=d['sensibilite']\nprint(\"note:\",s['note'])\nprint(f\"{'cible':>10} {'L':>3} {'sonde':>2} {'k':>2} {'lam':>5} {'r2':>8}\")\nfor r in s['resultats']: … [165 caractères tronqués]`

  ```
note: estimations ponctuelles, sans permutation ; λ de référence = 10
     cible   L sonde  k   lam       r2
 14_atomes  12  A  4   1.0   0.0302
 14_atomes  12  A  4  10.0   0.0771
 14_atomes  12  A  4 100.0   0.0510
 14_atomes  12  A  6   1.0  -0.0098
 14_atomes  12  A  6  10.0   0.0667
 14_atomes  12  A  6 100.0   0.0522
 14_atomes  12  A  8   1.0  -0.1060
 14_atomes  12  A  8  10.0   0.0177
 14_atomes  12  A  8 100.0   0.0406
 14_atomes  12  B  4   1.0  -0.0025
 14_atomes  12  B  4  10.0   0.0450
 14_atomes  12  B  4 100.0   0.0354
 14_atomes  12  B  6   1.0  -0.0468
 14_atomes  12  B  6  10.0   0.0444
 14_atomes  12  B  6 100.0   0.0448
 14_atomes  12  B  8   1.0  -0.1200
 14_atomes  12  B  8  10.0   0.0162
 14_atomes  12  B  8 100.0   0.0409
 14_atomes  30  A  4   1.0  -0.0296
 14_atomes  30  A  4  10.0   0.0276
 14_atomes  30  A  4 100.0   0.0341
 14_atomes  30  A  6   1.0  -0.0169
 14_atomes  30  A  6  10.0   0.0578
 14_atomes  30  A  6 100.0   0.0491
 14_atomes  30  A  8   1.0  -0.1061
 14_atomes  30  A  8  10.0   0.0159
 14_atomes  30  A  8 100.0   0.0395
 14_atomes  30  B  4   1.0   0.0469
 14_atomes  30  B  4  10.0   0.0912
 14_atomes  30  B  4 100.0   0.0518
 14_atomes 
… [1500 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nprint(f\"{'cible':>10} {'L':>3} {'lect':>14} {'A_r2':>8} {'A_p':>7} {'B_r2':>8} {'B_p':>7}\")\nminp12=1\nfor cible in d['controles']['decale']:\n    fo … [402 caractères tronqués]`

  ```
cible   L           lect     A_r2     A_p     B_r2     B_p
 14_atomes   0        moyenne  -0.1303  0.6014  -0.0582  0.1209
 14_atomes   6        moyenne  -0.1832  0.9191  -0.0795  0.2338
 14_atomes  12        moyenne  -0.1700  0.8691  -0.1471  0.7203
 14_atomes  18        moyenne  -0.1248  0.5524  -0.1463  0.7073
 14_atomes  24        moyenne  -0.1445  0.7013  -0.1438  0.6903
 14_atomes  30        moyenne  -0.1787  0.9131  -0.1329  0.6194
 14_atomes  36        moyenne  -0.1570  0.8042  -0.1411  0.6893
 14_atomes   0  dernier_token  -0.0846  0.4456  -0.0602  0.3047
 14_atomes   6  dernier_token  -0.0735  0.3976  -0.0250  0.2078
 14_atomes  12  dernier_token  -0.0391  0.1239  -0.0620  0.4236
 14_atomes  18  dernier_token  -0.0820  0.3966  -0.0937  0.4286
 14_atomes  24  dernier_token  -0.0878  0.4476  -0.1135  0.4356
 14_atomes  30  dernier_token  -0.1136  0.4356  -0.1053  0.5554
 14_atomes  36  dernier_token  -0.1351  0.5994  -0.2274  0.9690
   7_dhatu   0        moyenne  -0.1320  0.5844  -0.0377  0.1199
   7_dhatu   6        moyenne  -0.2121  0.9231  -0.0816  0.3157
   7_dhatu  12        moyenne  -0.2485  0.9700  -0.2355  0.9570
   7_dhatu  18        moyenne  -0.1867  0.8571  -0.20
… [682 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\nrecs=[r for r in d['courbe'] if r['cible']=='14_atomes' and r['lecture']=='moyenne']\natoms=['∃','∆','∼','↗','⊙','⧖','◇','№','⊕','⊗','λ','⊞','≍','≡']\n … [843 caractères tronqués]`

  ```
A per-atom (rows layers)
0 {'∃': 0.359, '∆': 0.289, '∼': -0.05, '↗': -0.154, '⊙': 0.032, '⧖': -0.007, '◇': 0.207, '№': 0.046, '⊕': 0.299, '⊗': 0.133, 'λ': 0.141, '⊞': 0.392, '≍': -0.011, '≡': -0.14}
6 {'∃': 0.187, '∆': 0.378, '∼': -0.076, '↗': -0.246, '⊙': 0.128, '⧖': -0.125, '◇': 0.017, '№': 0.099, '⊕': 0.035, '⊗': 0.123, 'λ': 0.022, '⊞': 0.21, '≍': -0.177, '≡': 0.027}
12 {'∃': 0.18, '∆': 0.175, '∼': 0.012, '↗': -0.223, '⊙': 0.253, '⧖': -0.195, '◇': 0.212, '№': 0.128, '⊕': 0.103, '⊗': 0.29, 'λ': -0.038, '⊞': 0.207, '≍': -0.09, '≡': -0.08}
18 {'∃': -0.096, '∆': 0.039, '∼': -0.061, '↗': -0.303, '⊙': 0.01, '⧖': -0.127, '◇': 0.077, '№': 0.143, '⊕': -0.045, '⊗': 0.343, 'λ': -0.059, '⊞': 0.21, '≍': -0.084, '≡': -0.018}
24 {'∃': 0.084, '∆': 0.177, '∼': -0.095, '↗': -0.305, '⊙': -0.197, '⧖': -0.193, '◇': 0.059, '№': 0.181, '⊕': -0.052, '⊗': 0.275, 'λ': -0.106, '⊞': 0.164, '≍': -0.135, '≡': -0.089}
30 {'∃': 0.258, '∆': 0.234, '∼': -0.054, '↗': -0.238, '⊙': -0.066, '⧖': -0.031, '◇': 0.111, '№': 0.205, '⊕': 0.089, '⊗': 0.293, 'λ': -0.079, '⊞': 0.29, '≍': -0.131, '≡': -0.07}
36 {'∃': 0.113, '∆': 0.172, '∼': -0.106, '↗': -0.193, '⊙': -0.068, '⧖': -0.072, '◇': 0.166, '№': 0.116, '⊕': 0.061, '⊗'
… [1845 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"longueur\\|log(\\|tokens\" tools/sonde_atomes_qwen.py | head -30; echo '---'; grep -n \"def .*controle\\|controles\\[\" tools/sonde_atomes_qwen.py | head -20", "description": "Check whether length control exists in tool"}`

  ```
195:        """Rend {couche: {'moyenne', 'dernier_token'}} et les longueurs (tokens, octets)."""
213:        return res, {"tokens": n, "octets": len(texte.encode("utf-8"))}
300:    longueurs = {iso: [] for iso in ("eng", "fra")}
304:            longueurs[iso].append(lon)
308:        print(f"[sonde-3b] art {art:2d} · EN {longueurs['eng'][-1]['tokens']:3d} tok · "
309:              f"FR {longueurs['fra'][-1]['tokens']:3d} tok", file=sys.stderr, flush=True)
374:            "longueurs": longueurs,
398:            "tokenisation": "texte brut, sans gabarit de conversation, add_special_tokens par défaut",
---
218:def controle_banc(permutations: int) -> dict:
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/sonde-atomes-3b.json'))\n# check that every resume best point matches courbe max\nfor key,val in d['resume'].items():\n    cible,lect,sonde=key.split('|')\n    recs=[r for r in … [424 caractères tronqués]`

  ```
14_atomes|moyenne|A resume 0 0.1097 best 0 0.1097 OK
14_atomes|moyenne|B resume 6 0.0658 best 6 0.0658 OK
14_atomes|dernier_token|A resume 30 -0.0684 best 30 -0.0684 OK
14_atomes|dernier_token|B resume 6 -0.0603 best 6 -0.0603 OK
7_dhatu|moyenne|A resume 30 0.2161 best 30 0.2161 OK
7_dhatu|moyenne|B resume 30 0.2388 best 30 0.2388 OK
7_dhatu|dernier_token|A resume 30 -0.0099 best 30 -0.0099 OK
7_dhatu|dernier_token|B resume 6 -0.0498 best 6 -0.0498 OK
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
4: > graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
5: > taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif au contrôle de table (25 obs, p 0,0838).
6: > **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
7: > [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
8: > **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `665be38d…`, deux exécutions identiques bit à bit). **Roadmap*
… [9346 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/pont-dhatu-v14-fr.json'))\nprint(type(d))\ndef walk(o,pre='',depth=0):\n    if depth>2: return\n    if isinstance(o,dict):\n        for k,v in o.items():\n            if isinst … [356 caractères tronqués]`

  ```
<class 'dict'>
outil: 'tools/dhatu_v14_fr.py'
date: '2026-12-03'
objet: "le pont dhātu × V14 mesuré sur le français par l'artefact de lexique V14"
graine: 20261203
n_perm: 10000
formule_p: 'p = (1 + #{nul >= observé}) / (1 + tirages)'
population: 'mots de contenu : jetons de longueur >= 2 hors stopwords'
tokenisation: dict len=4
  regex: '[^\\W\\d_]+'
  unicode: 'NFC'
  minuscule: True
  ponctuation: "retirée (l'élision coupe : l'homme -> l + homme)"
stopwords: dict len=4
  n: 71
  liste: list len=71
    [0]: str
  provenance: 'tools/lecteur_controleur.py (liste française) + élisions + à/y'
  note: "aucun stopword n'est observable sur l'artefact livré ; le taux est identique avec ou sans ce filtre (observables_hors_contenu = 0)"
entrees: dict len=4
  artefact: dict len=13
    meta: 'reports/lexique-v14-30k.meta.json'
    sha256_meta: '3416c8010a12173a70153c142dbaf62414ddb64b89784e8534dd7fbb19ffc53e'
    npz: 'reports/lexique-v14-30k.npz'
    sha256_npz: 'aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae'
    format: 'LEXVIE'
    version: 0
    mots: 22999
    quant: 'float16'
    provenance: 'OpenSubtitles en-fr.tmx.gz → projections parallèles (N6.3a)'
    ybar: list
… [5322 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/pont-dhatu-v14-fr.json'))\nfor name in ['udhr_fra','corpus_fr','corpus_fr_litterature','_pool']:\n    r=d['resultats'][name]\n    print(\"==\",name,\"obs\",r['observables'],\"s … [702 caractères tronqués]`

  ```
== udhr_fra obs 25 succ 10 taux 0.4 couv 0.0308 types_obs 14
  controles: {"table_permutee": {"nul": 0.1881, "p": 0.083792, "min": 0.0, "max": 0.68, "ecart_type": 0.1285, "tirages": 10000}, "atomes_melanges": {"nul": 0.1829, "p": 0.007199, "min": 0.0, "max": 0.48, "ecart_type": 0.0745, "tirages": 10000}, "listes_melangees": {"nul": 0.166, "p": 0.059194, "min": 0.0, "max": 0.72, "ecart_type": 0.1206, "tirages": 10000}, "listes_echangees": {"nul": 0.1617, "p": 0.060494, "min": 0.0, "max": 0.64, "ecart_type": 0.1206, "tirages": 10000}}
  par_dhatu: {"COMM": {"observables": 4, "succes": 1, "taux": 0.25}, "ITER": {"observables": 5, "succes": 0, "taux": 0.0}, "TRANS": {"observables": 6, "succes": 5, "taux": 0.8333}, "DECIDE": {"observables": 0, "succes": 0, "taux": null}, "LOCATE": {"observables": 3, "succes": 1, "taux": 0.3333}, "GROUP": {"observables": 5, "succes": 3, "taux": 0.6}, "SEQ": {"observables": 2, "succes": 0, "taux": 0.0}}
== corpus_fr obs 158 succ 74 taux 0.4684 couv 0.0463 types_obs 46
  controles: {"table_permutee": {"nul": 0.171, "p": 0.0026, "min": 0.0, "max": 0.538, "ecart_type": 0.0899, "tirages": 10000}, "atomes_melanges": {"nul": 0.1815, "p": 0.0001, "min": 0.0823, 
… [16742 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum reports/pont-dhatu-v14-fr.json reports/lexique-v14-30k.npz; echo '---meta---'; cat reports/lexique-v14-30k.meta.json 2>/dev/null | head -40", "description": "Compute sha256 of pont JSON and artefact"}`

  ```
665be38d1eaee330131250b3242acc9bfe6224af328186279b449700f3d25b95  reports/pont-dhatu-v14-fr.json
aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae  reports/lexique-v14-30k.npz
---meta---
{
 "format": "LEXVIE",
 "version": 0,
 "type": "lexique-v14",
 "npz": "lexique-v14-30k.npz",
 "sha256": "aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae",
 "mots": 22999,
 "atomes": 14,
 "quant": "float16",
 "provenance": "OpenSubtitles en-fr.tmx.gz → projections parallèles (N6.3a)",
 "ybar": [
  0.434549,
  0.025151,
  0.049861,
  0.003572,
  0.143049,
  0.055143,
  0.030144,
  0.018588,
  0.07613,
  0.082609,
  0.026937,
  0.037624,
  0.0002,
  0.002544
 ],
 "evaluation": {
  "note": "voir reports/rapport-lexique-consolide.md"
 }
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/pont-dhatu-v14-fr.json'))\nprint(\"absents:\",d['listes_fr']['mots_absents_de_l_artefact'])\nprint(\"multi:\",d['listes_fr']['mots_multi'])\nprint(\"niveau_type p:\",d['sensibi … [171 caractères tronqués]`

  ```
absents: ['autre', 'autres', 'catégorie', 'chaque', 'contexte', 'convertir', 'critère', 'dans', 'dire', 'dit', 'doit', 'encore', 'entre', 'faire', 'fait', 'fonctionner', 'inclure', 'lecteur', 'là', 'même', 'ou', 'où', 'peut', 'plusieurs', 'quand', 'seuil', 'si', 'situer', 'soit', 'sous', 'sur', 'toujours', 'tous', 'tout', 'toute']
multi: {'après': ['LOCATE', 'SEQ'], 'avant': ['LOCATE', 'SEQ'], 'ordre': ['GROUP', 'SEQ'], 'tout': ['ITER', 'GROUP']}
niveau_type p: {'table_permutee': {'nul': 0.1501, 'p': 0.0002, 'min': 0.0, 'max': 0.3833, 'ecart_type': 0.0592, 'tirages': 10000}}
sans_cognats p: {'table_permutee': {'nul': 0.1505, 'p': 0.0005, 'min': 0.0, 'max': 0.5186, 'ecart_type': 0.0838, 'tirages': 10000}}
  ```

