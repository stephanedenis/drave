# Session DSH — relecture

- identifiant : `97c79989-7c08-4a4f-94c3-58afd1fa4677`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:36:08
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL AGENT IA qui démarre sur Drave. Tu travailles UNIQUEMENT dans le clone neuf `/tmp/drave-clone-check2` (ne lis pas /home/stephane/... ni l'arbre de travail principal). Aucune connaissance préalable. 5 à 7 minutes, lecture seule, ne modifie aucun fichier.

Fais le parcours réel :
1. Lis `AGENTS.md` en entier, `docs/methode/contexte.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md` § « Lire les identifiants », `docs/methode/resultats.md`, `docs/methode/continuite.md`.
2. Exécute `python3 tools/sessions.py --status`, `python3 tools/verifie_backlog.py`, `python3 tools/revue_documentation.py`.
3. Réponds : que dois-tu charger au démarrage ? Qui écrit `en-cours` ? Quelles sont les tâches non bloquées ? Comment écrire un résultat et committer ? Que signifient A6.2, B13, J4, palier 1, liste-h, DSH ?
4. Relève **toute** confusion ou contradiction visible, avec fichier + citation courte. S'il n'y en a pas, dis « aucune ».

Termine par une note /10 « prêt à agir sans supervision » et **un seul** point restant s'il existe. 400 mots max, français.
Your parent agent id is "3133b0ff-561f-41d4-9134-ed8afc4a55b0". Before you finish, send your result to that agent with send_message({ agent_id: "3133b0ff-561f-41d4-9134-ed8afc4a55b0", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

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

⏵ Lecture des documents d'entrée du clone /tmp/drave-clone-check2

- **bash** `{"command": "ls /tmp/drave-clone-check2 && echo \"---\" && wc -l /tmp/drave-clone-check2/AGENTS.md /tmp/drave-clone-check2/docs/methode/contexte.md /tmp/drave-clone-check2/docs/pilotage/en-cours.md /tmp/drave-clone-check2/docs/pilotage/roadmap.md /tmp/drave-clone-check2/docs/methode/resultats.md /tm … [98 caractères tronqués]`

  ```
AGENTS.md
bench
colab
docs
drave-core
journal
pyproject.toml
Qtrinet-bootstrap.md
README.md
reports
REPRISE.md
run_8bit_perfection.py
run_clusters.py
run_cpu.py
run_encoding.py
run_harness.py
run_list_mode.py
run_precision.py
run_quantify.py
run_real_clusters.py
run_sparsity.py
run_value_encoding.py
sprints
src
tools
---
  107 /tmp/drave-clone-check2/AGENTS.md
  102 /tmp/drave-clone-check2/docs/methode/contexte.md
  116 /tmp/drave-clone-check2/docs/pilotage/en-cours.md
  397 /tmp/drave-clone-check2/docs/pilotage/roadmap.md
   54 /tmp/drave-clone-check2/docs/methode/resultats.md
  141 /tmp/drave-clone-check2/docs/methode/continuite.md
  917 total
  ```

- **read** `{"file_path": "/tmp/drave-clone-check2/AGENTS.md"}`

  ```
<path>/tmp/drave-clone-check2/AGENTS.md</path>
<type>file</type>
<content>
1: # Directives de l'agent — Drave
2: 
3: > **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.
4: 
5: > **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
6: > **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
7: > (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
8: > [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).
9: 
10: ## 1. La vision (l'essentiel)
11: 
12: **Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
13: réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure o
… [9122 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de contexte, en-cours, roadmap, resultats, continuité

- **read** `{"file_path": "/tmp/drave-clone-check2/docs/methode/contexte.md"}`
- **read** `{"file_path": "/tmp/drave-clone-check2/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/tmp/drave-clone-check2/docs/methode/resultats.md"}`
- **read** `{"file_path": "/tmp/drave-clone-check2/docs/methode/continuite.md"}`

  ```
<path>/tmp/drave-clone-check2/docs/methode/contexte.md</path>
<type>file</type>
<content>
1: # Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas
2: 
3: > **Principe.** Le contexte est un **budget**, pas un espace gratuit. On charge le **minimum** qui
4: > permet de faire la tâche, et **jamais** « pour être complet ». Un document qui n'est pas nécessaire
5: > à la décision du moment est du bruit — et le bruit coûte plus cher que le manque.
6: >
7: > **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche. Tout le reste est
8: > **à la demande**, par section, jamais en entier.
9: 
10: ## Les trois niveaux
11: 
12: | niveau | ce qu'on charge | budget | exemples |
13: |---|---|---:|---|
14: | **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
15: | **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budget par document** (dans 
… [5832 caractères tronqués]
  ```


  ```
<path>/tmp/drave-clone-check2/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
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
17: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
18: >
19: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
20: 
21: ### Session `a9775987-49a7-4c03-82b1
… [10863 caractères tronqués]
  ```


  ```
<path>/tmp/drave-clone-check2/docs/methode/resultats.md</path>
<type>file</type>
<content>
1: # Ce qu'un résultat doit porter
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
4: > résultats, ou un message de commit.
5: 
6: ## Les cinq pièces d'un résultat
7: 
8: 1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
9:    [porte](../theorie/glossaire/entrees/porte.md)) ;
10: 2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
11:    mesure pas ;
12: 3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
13:    quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
14:    grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire comme **technique**), quel
… [2841 caractères tronqués]
  ```


  ```
<path>/tmp/drave-clone-check2/docs/methode/continuite.md</path>
<type>file</type>
<content>
1: # Continuité — cycles longs, sous-agents, état unique
2: 
3: > **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
4: > [`en-cours`](../pilotage/en-cours.md). Ni planning ni résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
5: >
6: > **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa
7: > **prochaine action**, et que la roadmap est à jour.
8: 
9: ## 1. Les cycles DSH
10: 
11: | réglage | valeur | pourquoi |
12: |---|---|---|
13: | `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif : on ne s'arrête pas à 20 ou 50 rounds |
14: | goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
15: | reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |
16: | fin de cycle | résultat + fiche + commit + `en-cours` + roadmap | jamais « le temps est écoulé » |
17: 
18: - **Un cycle = un sous-chantier**, pas un round : plusieurs heures et délégations possibles.
1
… [6938 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la section identifiants de la roadmap et lancement des trois outils

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"Lire les identifiants\" -A 60 docs/pilotage/roadmap.md | head -100", "description": "Show identifiers section of roadmap"}`

  ```
26:### Lire les identifiants (nouveau lecteur)
27-
28-| ce que vous lisez | ce que ça veut dire |
29-|---|---|
30-| **A, B, N, R** | les quatre **programmes** : A le moteur, B l'intelligence, N le natif, R le lecteur |
31-| **S, L, D** | les trois **lignes rattachées** : S les structures, L le bloc langue, D les données |
32-| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
33-| **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur **0,71 (F1)**, **arbitrage des désaccords** à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
34-| **W2, T132** | des **tâches de session** (tagger, pensée) ; une fiche dans le backlog ou le journal, pas un chantier |
35-| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
36-| **liste-h** | le format d'un **tenseur** rangé en listes d'adres
… [6800 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 120 python3 tools/sessions.py --status; echo \"[exit:$?]\"", "description": "Run sessions status tool"}`

  ```
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 29535 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 35402 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
    0b69f616-5c75-4c34 · terminé  · 37476 min · R0.4, R0.5, R13, R4.1–R4.3, en-cours, roadmap, backlog
      → clôture reprise par la session `22e518ee` — commit, archives, état.
    1e7ef596-93e6-45f1 · terminé  · 30042 min · docs/pilotage/` (en-cours, roadmap, chantiers, plan-travail, références), journal/` (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, tools/sessions.py, tools/ressources.py, tools/index_reports.py, tools/surveille_sessions.py, l'index git.
      → aucune — session close ; la passe du 04/11 est livrée et les runs N2 sont portés par `0733c5bb` et `N2-GPU`.
  ⏰ 1fb7c4cb-e22a-
… [3197 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 180 python3 tools/verifie_backlog.py; echo \"[exit:$?]\"", "description": "Run backlog verification tool"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
[exit:0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 180 python3 tools/revue_documentation.py; echo \"[exit:$?]\"", "description": "Run documentation review tool"}`

  ```
revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[exit:0]
  ```

### 🤖 Assistant

⏵ Vérification des budgets, liens et compteurs, puis recherche de contradictions

- **bash** `{"command": "cd /tmp/drave-clone-check2 && git status --short | head -20; echo \"--- branch/log\"; git branch --show-current; git log --oneline -3; echo \"--- remote\"; git remote -v; echo \"--- count plans\"; ls -d journal/sessions/*/ | wc -l; ls journal/sessions/*/plan.md 2>/dev/null | wc -l; echo … [97 caractères tronqués]`

  ```
--- branch/log
s/v7
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
4cd052217 DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)
8d7934a12 DOCS — R4.4 ALIGNÉE DANS EN-COURS ET LA FILE BLOQUÉE, GANTT N4 LIBRE (N2 = PLAFOND), PUBLICATION SIGNALÉE (s/v7 EN AVANCE DE 135 COMMITS)
--- remote
origin	/home/stephane/Data13TB/stephane/GitHub/Qtrinet/. (fetch)
origin	/home/stephane/Data13TB/stephane/GitHub/Qtrinet/. (push)
--- count plans
262
17
--- REPRISE
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/r
… [1943 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && python3 - <<'EOF'\nimport re\nfor f in [\"AGENTS.md\",\"docs/pilotage/en-cours.md\",\"docs/pilotage/roadmap.md\",\"docs/methode/contexte.md\",\"docs/methode/resultats.md\",\"docs/methode/continuite.md\"]:\n    t=open(f).read()\n    print(f, len(t.split()),  … [209 caractères tronqués]`

  ```
AGENTS.md 1192 mots
docs/pilotage/en-cours.md 1584 mots
docs/pilotage/roadmap.md 6135 mots
docs/methode/contexte.md 1019 mots
docs/methode/resultats.md 524 mots
docs/methode/continuite.md 1200 mots
--- budgets dans taille_documents.py
2:"""taille_documents.py — le budget de contexte et la cohésion des documents.
5:  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
11:Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
12:ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
16:elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
25:# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
26:BUDGETS: list[tuple[str, str, int]] = [
27:    ("T0", "AGENTS.md", 1200),
28:    ("T0", "docs/pilotage/en-cours.md", 2000),
83:#: pas dans le budget de contexte. Le rendu (docwatch) est ce que voit le lecteur ;
96:    for cat, motif, budget in BUDGETS:
98:            return cat, budget
107:    for cat, motif, budget in BUDGETS:
116:            lignes.append((n, t.count("\n") + 1, rel, cat, budget))
128:        
… [1162 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -rn \"JOURNAUX\" AGENTS.md docs/methode/portes.md tools/*.sh 2>/dev/null | head -15; echo \"--- refs non regression\"; cat docs/pilotage/references-non-regression.md 2>/dev/null | head -50", "description": "Check JOURNAUX var and tolerated red doors"}`

  ```
AGENTS.md:29:3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
docs/methode/portes.md:22:`work/portes-<MMJJ>-<HHhMM>/registre.txt` (variable `JOURNAUX`). **`/tmp` est effacé au reboot** :
docs/methode/portes.md:24:`JOURNAUX=work/portes/<nom>`. Chaque ligne vaut :
docs/methode/portes.md:33:JOURNAUX=work/portes/passe-1102-19h32   # le dossier affiché au lancement
docs/methode/portes.md:34:awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"
docs/methode/portes.md:72:- Le journal de chaque porte est conservé dans `$JOURNAUX/<porte>.log` : en [cas](../theorie/glossaire/entrees/cas.md) de rouge, `tail -15` sur ce fichier
tools/porte-deepseek.sh:17:T="${JOURNAUX:-/tmp}/deepseek-porte"
tools/porte-jeux.sh:24:SORTIE="${JOURNAUX:-/tmp}/jeux-mesures.json"
tools/porte-jeux.sh:25:SORTIE_L="${JOURNAUX:-/tmp}/langues-mesures.json"
tools/porte-jeux.sh:26:SORTIE_M="${JOURNAUX:-/tmp}/maitres-mesures.json"
tools/toutes-les-portes.sh:17:#   4. il garde le journal de chacune (`JOURNAUX`) et n'affiche qu'une ligne par porte ;
tools/toutes-les-portes.sh:32:JOURNAUX=${JOURNAUX:-wor
… [3214 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"jamais en attente\" -A 25 docs/pilotage/roadmap.md | head -60", "description": "Read never-waiting queue section"}`

  ```
19:- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
20-  suivante. La file d'attente n'existe pas : il y a toujours un chantier non bloqué à faire avancer.
21-- **Un seul plan, quatre programmes** : les **deux programmes de la vision** (moteur, intelligence) se découpent en
22-  **A** (moteur), **B** (intelligence), **N** (natif) et **R** (lecteur). A et B sont l'existant ; N est la ligne
23-  native ; R est la **nouvelle ligne lecteur**, qui donne une cible mesurable aux deux autres. On [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md) **un**
24-  chantier, pas le document entier.
25-
26-### Lire les identifiants (nouveau lecteur)
27-
28-| ce que vous lisez | ce que ça veut dire |
29-|---|---|
30-| **A, B, N, R** | les quatre **programmes** : A le moteur, B l'intelligence, N le natif, R le lecteur |
31-| **S, L, D** | les trois **lignes rattachées** : S les structures, L le bloc langue, D les données |
32-| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la p
… [3621 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des compteurs, budgets et de la file non bloquée

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 120 python3 tools/taille_documents.py 2>&1 | tail -25; echo \"[exit:$?]\"", "description": "Run context budget checker"}`

  ```
mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5792    398   T1   9000  docs/pilotage/roadmap.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    335   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2799    239   T1   2800  reports/README.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2111    218   T1   2500  docs/pilotage/utilisation.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1932    108   T1   2500  docs/pilotage/man
… [420 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 120 python3 tools/audit_sessions.py 2>&1 | tail -15; echo \"[exit:$?]\"; echo \"--- verifie_en_cours\"; timeout 120 python3 tools/verifie_en_cours.py 2>&1 | tail -12; echo \"[exit:$?]\"", "description": "Run session audit and state checker"}`

  ```
sessions · inventaire
  261 dossier(s) · 245 archive(s) · 16 mandat(s)
  mandat terminé : 14
  mandat ouvert : 2
  sans trace DSH : 261 — 00221850-90de-4287-90ee-324a35e504cd, 04ed1834-b0f8-42a1-aa21-75a75c19647e, 0733c5bb-f90b-4f58-9241-3364fa32e46c, 082fe8ca-3e1e-4454-b91b-12586843e880, 0b0a6a0d-05f5-4308-800c-4792ddb9cbf2, 0b2c86eb-7a8d-4eed-a3dd-fb165f1a8630, 0b69f616-5c75-4c34-b97a-ae05564812af, 0c631fa9-58cb-4d77-a7e0-fc77e5b3f93f, 0f3b6070-57ce-4642-b9ec-3b3956f75978, 11b2d312-9a7e-4a4e-814f-ed0384ed9d4d, 12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6, 13446299-79d8-497c-ba83-673c176a4637, 14114f3d-ae0d-416e-ad8e-4d4eaa04c36c, 1555bdd3-27e9-4779-b1e7-716e32399c11, 15d4e6f4-b2ba-44c7-8c0e-03c141280f9b, 15fd322f-7e9e-48c0-a970-f36335eb622a, 163d631a-6528-4324-b7b3-6487d24feeb5, 174fd5ef-1163-4983-85b5-9101752ad711, 1820cf6b-c8a4-411c-894c-31195b9ff7a8, 18b8879c-f211-43b8-9908-cf65e509b21d, 18c3f6d0-5bb1-45bb-9f94-ab0e7812218d, 18df3d65-841b-40d9-94c4-756334f516a9, 1966e052-ebc6-4f4b-b7f9-6d1c6cb4b445, 1b0cf09a-a77a-443d-82e2-68a5d6cacdf0, 1e7ef596-93e6-45f1-b7f2-2940044b6e3a, 1f9394fb-6435-4928-9a03-2b258e5a28c5, 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7, 206a4022-ab3c-497d-a5fa-0194931c7fa0
… [9973 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '345,397p' docs/pilotage/roadmap.md", "description": "Read never-waiting queue tail"}`

  ```
| **R — le lecteur** | la troncature et la sortie précoce se pilotent par l'**amplitude d'activation**, pas par la longueur des listes de poids ; le miroir entrée/sortie reste la règle |

**Les erreurs interdites** : croire qu'un réordonnancement révélera des groupes ; croire que le support porte le sens ;
lire la platitude d'un fichier quantifié comme celle du modèle ; attendre une géométrie variable par événement sur les
poids ; confondre coût d'exécution et coût de stockage.

## La file « jamais en attente »

Quand une ligne est bloquée (corpus, compte, matériel), on prend la suivante — et le travail ne s'arrête pas :

- **non bloqué, à faire** : **A6.2** (le flux) ; **N** (le palier 1, la porte propre) ;
  **N4** (consigne courte) ; **A8.3b** (mode de lot) ; **S** (les référents, la rétro-traduction) ;
  **L** (la pragmatique, r353) ;
- **gelé** : **N5** (50–100 M) — après le verdict de R11 sur le schéma ;
- **bloqué, nommé** : B1.5 (corpus d'articles), A3.4 (compte Colab), A5.4 (rig/ring), B10.3 (encodeur),
  R4.4 (vérité humaine des scans) ;
- **clos** : N2 (la fenêtre), B2.6 (le plan multi-tâches), B3 (le plan résiste), B4 (les opérateurs), B5/B6
  (les jeux), B7/B8 (langues
… [2938 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '20,60p' tools/taille_documents.py; echo ---; grep -n \"Document daté\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md | head", "description": "Read budget categories and dated markers"}`

  ```
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent

# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
BUDGETS: list[tuple[str, str, int]] = [
    ("T0", "AGENTS.md", 1200),
    ("T0", "docs/pilotage/en-cours.md", 2000),
    ("T1", "docs/methode/organisation-du-depot.md", 1800),
    ("T1", "docs/methode/modularisation.md", 1600),
    ("T1", "docs/methode/relations-humaines.md", 1400),
    ("T0", "docs/methode/*.md", 1200),
    ("T1", "docs/README.md", 1000),
    ("T1", "docs/theorie/carte.md", 1100),
    ("T1", "docs/theorie/synthese/index.md", 2000),
    ("T1", "docs/theorie/synthese/0*.md", 2000),
    ("T1", "docs/pilotage/roadmap.md", 9000),
    ("T1", "docs/theorie/glossaire.md", 1500),
    ("T1", "docs/theorie/glossaire/0*.md", 5000),
    ("T1", "docs/theorie/glossaire/1*.md", 5000),
    ("T1", "docs/theorie/glossaire/README.md", 2000),
    ("T1", "docs/schemas/README.md", 1500),
    ("CARTE", "docs/theorie/glossaire/entrees/*.md", 150),
    ("T1", "reports/README.md", 2800),
    ("T1", "README.md", 3500),
    ("T1", "REPRISE.md", 2000),
    ("T1", "docs/pilotage/utilisation.md", 2500),
    ("T1", "docs/pilot
… [693 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Derniers recoupements : champs d'état, compteurs et chemins du clone public

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"--- portes\"; ls tools/porte-*.sh | wc -l; echo \"--- work?\"; ls -d work 2>&1; echo \"--- fichiers cités\"; for f in docs/implantation/format-liste-h.md docs/pilotage/natif-plan.md docs/pilotage/backlog/dependances.md docs/theorie/parcours.md docs/p … [188 caractères tronqués]`

  ```
--- portes
94
--- work?
ls: cannot access 'work': No such file or directory
--- fichiers cités
OK docs/implantation/format-liste-h.md
OK docs/pilotage/natif-plan.md
OK docs/pilotage/backlog/dependances.md
OK docs/theorie/parcours.md
OK docs/produit/demarrage.md
--- git status
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"champs\\|CHAMPS\\|onze\" docs/methode/continuite.md tools/verifie_en_cours.py | head -20; echo \"---\"; grep -n \"sessions\\|mandats\" tools/revue_documentation.py | head -20", "description": "Check state field contract and counter check"}`

  ```
docs/methode/continuite.md:111:- **« Sessions en cours »** : une sous-section par session active, avec ses **onze champs** (Id, rôle,
tools/verifie_en_cours.py:35:CHAMPS_SESSION = (
tools/verifie_en_cours.py:100:        for champ in CHAMPS_SESSION:
---
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '1,25p' docs/pilotage/roadmap.md; echo \"=== 0,29 / palier 1\"; grep -rn \"0,29\\|palier 1\" docs/pilotage/roadmap.md docs/pilotage/natif-plan.md 2>/dev/null | head -12", "description": "Read roadmap intro and palier-1 references"}`

  ```
# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, quatre programmes et trois lignes

> **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N), le **lecteur** (R) — et les
> lignes **S** (structures), **L** (bloc langue), **D** (données).
> L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
> contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
>
> **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
> [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
> [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
> dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
> [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).

## Comment lire cette roadmap

- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infra absente.
-
… [3514 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ultime vérification du contrat d'état et du blocage du palier 1

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '30,60p' tools/verifie_en_cours.py; echo \"=== natif-plan 50-66\"; sed -n '50,66p' docs/pilotage/natif-plan.md", "description": "Read state fields and native plan blockers"}`

  ```
"Les chantiers et leurs bloquants",
    "Ce qui reste",
    "Les questions ouvertes",
    "La carte",
]
CHAMPS_SESSION = (
    "**Id**",
    "**Rôle**",
    "**Plan**",
    "**Ambition**",
    "**Stratégie**",
    "**Objectif final**",
    "**Ce qu'elle fait**",
    "**Ce que font les autres**",
    "**Prochaine action**",
    "**Bloquants**",
    "**Journal**",
)
CHANTIERS = ("**A — le moteur**", "**B — l'intelligence**", "**N — le natif**", "**R — le lecteur**")


def mots(texte: str) -> int:
    return len(re.findall(r"\S+", texte))


def corps_section(texte: str, titre: str) -> str:
    m = re.search(rf"^## {re.escape(titre)}\s*$", texte, re.M)
    if not m:
        return ""
    debut = m.end()
    suivant = re.search(r"^## ", texte[debut:], re.M)
=== natif-plan 50-66
- **Le DRVM** : l'inspection sans torch (fait) ; l'extraction des tenseurs (à faire).
- **Le juge** : notre analyseur comme évaluateur de la grammaticalité (fait).

## 5. Les risques

| risque | effet | parade |
|---|---|---|
| **le GPU est réservé** (règle 11) | le palier 2 en CPU = des semaines | le palier 1 d'abord (CPU) ; le GPU seulement pour le palier 2 |
| **la donnée** (3–6 Go propres) | le palier 1 bloqu
… [607 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && git log -1 --format='%ci %H'; date; echo \"--- en-cours line 72\"; sed -n '61,73p' docs/pilotage/en-cours.md", "description": "Check commit date and counters block"}`

  ```
2026-11-25 22:32:34 -0500 1628118ff0307d1bedfde233b50d28f27aff6fa8
mer 25 nov 2026 22:40:26 EST
--- en-cours line 72
## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **94** (dont `porte-coalescence` le 24/11) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **859** / **1242** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **134** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **240** / **15** | `python3 tools/audit_sessions.py` |
| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` — lire `awk '$1 ~ /^porte-/ && $2'` |
  ```

### 🤖 Assistant

⏵ Envoi du rapport au parent puis réponse finale

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "RAPPORT (lecture seule, /tmp/drave-clone-check2, aucun fichier modifié ; les 3 outils sortent 0).\n\nDÉMARRAGE : AGENTS.md + docs/pilotage/en-cours.md + UN document de tâche (T0 ≤ 4 000 mots ; réel 3 976 = AGENTS 1 192 + en-cours 1 584 … [2877 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Terminé : rapport rendu, aucun fichier modifié

Parcours fait en lecture seule (`git status` propre) ; les trois outils sortent 0.

**Chargement.** `AGENTS.md` + `en-cours.md` + **un** document de tâche (T0 ≤ 4 000 ; réel 3 976). La roadmap § identifiants est un extra T1 ; `continuite.md` y ajoute `REPRISE.md` (2 000 mots), au-delà du plafond.

**Qui écrit `en-cours`** : le principal seul, une session à la fois, après `sessions.py --status` ; sous-agents = diff ; hook anti-fait-sans-ligne.

**Non bloquées** : A6.2 (flux), N (palier 1, porte propre 0,29), N4, A8.3b (lot), S (référents, rétro-traduction), L (pragmatique/r353). Bloquées : A3.4, A5.4 rig/ring, B1.5, B10.3, R4.4 ; J4 = humain ; N5 gelé.

**Résultat/commit** : cinq pièces (chiffre, mesure, dispositif, contrôle négatif, fragilités) → fiche + JSON `reports/`, récit `journal/`, ligne `en-cours` + prochaine action, ligne roadmap ; commit-titre en MAJUSCULES avec chiffre + verdict, corps = dispositif + contrôles ; `git add` explicite ; revue doc + portes.

**Sigles** : A6.2 = sous-item 2 de A6 (résidence/flux) ; B13 = moteur de pensée (183 tâches internes, pas les 94 portes) ; J4 = or de rôles (2e annotateur 0,71, adjudication) ; palier 1 = natif 100–150 M, 3–6 Go, jugé au banc (50 octets, répétition ≤ 3) ; liste-h = tenseur en listes d'adresses (hubs + Huffman, valeurs quantifiées) ; DSH = DeepSeek Harness, l'agent.

**Contradictions**
1. `en-cours` « sessions/mandats **240/15** » vs audit « **261** dossiers, **16** mandats » ; la revue dit pourtant « compteurs » OK.
2. `references` : « porte-sessions n'est pas tolérée » ; `en-cours` : « 91/3 … sessions rouge de circonstance … rejouée verte » ; or sessions.py : « ⚠ mandat périmé (940 min) ».
3. roadmap, file : « non bloqué : N (le palier 1) » vs `natif-plan.md` : « la donnée (3–6 Go propres) | le palier 1 bloqué ».
4. `contexte.md` recopie « AGENTS 1 200, en-cours 2 000, tâche 1 200 » puis « Ne pas recopier les budgets ici ».
5. `en-cours` renvoie à `work/portes-1125-05h00/registre.txt`, absent du clone (`work/` inexistant) : passe invérifiable.
6. Mineur : « onze champs » annoncés, douze dans `en-cours` (« Fait » en plus).

**Note : 7/10.** Routage et règles clairs, mais compteurs faux, heartbeat périmé et registre absent empêchent de vérifier l'état seul.
**Point restant :** réconcilier `en-cours` avec l'outillage (compteurs, heartbeat, registre) avant d'ouvrir un cycle.

