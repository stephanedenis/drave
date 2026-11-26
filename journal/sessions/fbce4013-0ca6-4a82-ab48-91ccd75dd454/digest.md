# Session DSH — relecture

- identifiant : `fbce4013-0ca6-4a82-ab48-91ccd75dd454`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 21:43:01
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL AGENT IA qui démarre une session sur le dépôt Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as aucune connaissance préalable du projet. Ton test : la documentation te permet-elle de travailler sans confusion, sans casser le travail des autres, et sans inventer ? Ne modifie AUCUN fichier ; lecture seule.

Protocole (20 min max) :
1. Lis `AGENTS.md` en entier, puis `docs/README.md`, `docs/methode/contexte.md`, `docs/methode/continuite.md`, `docs/methode/resultats.md`, `docs/pilotage/en-cours.md` et `docs/pilotage/roadmap.md` (les sections utiles).
2. Réponds à : Q1 quelles sont les règles non négociables, en 12 lignes ? Q2 que dois-tu charger au démarrage, et que ne dois-tu PAS charger ? Q3 où est l'état courant, quelles sessions sont actives, qui écrit `en-cours` ? Q4 quelles sont les tâches non bloquées, et laquelle prendrais-tu ? Q5 quels fichiers peux-tu toucher, lesquels sont réservés, et comment éviter un conflit avec une autre session ? Q6 comment écrire un résultat (fiche, JSON, commit, journal, état) et quelles portes lancer ? Q7 comment rapporter à l'humain, et que faire si une ligne est bloquée ? Q8 que signifie chaque identifiant actif (A6.2, B13, J4, R0.7, palier 1, liste-h, DSH) ?
3. Rapport de friction : pour chaque ambiguïté, donne le fichier + ligne, la citation, la gravité (bloquant / risque de conflit / ralentit / cosmétique) et une correction minimale. Distingue (a) information absente, (b) présente mais introuvable, (c) contradictoire, (d) piège de routing (mauvais fichier chargé).
4. Termine par une note /10 « prêt à agir sans supervision » et les 3 corrections les plus rentables.

Sois concis (700 mots max), en français, factuel. Ne propose pas de refonte ; propose des corrections minimales et localisées.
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
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; le registre est dans `$JOURNAUX/registre.txt` et le verdict se lit par `awk '$2 != 0'` — **jamais** par les marqueurs ni à travers un tube. Rouges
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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH (l'agent)** est un client API, au plein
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

> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le fichier de tâche suffit. Charger « pour être
> complet » coûte et périme.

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

⏵ Lecture de la documentation de routage Drave en lecture seule

- **bash** `{"command": "wc -l AGENTS.md docs/README.md docs/methode/contexte.md docs/methode/continuite.md docs/methode/resultats.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md 2>&1", "description": "Count lines of key docs"}`

  ```
108 AGENTS.md
  113 docs/README.md
  110 docs/methode/contexte.md
  141 docs/methode/continuite.md
   54 docs/methode/resultats.md
  112 docs/pilotage/en-cours.md
  398 docs/pilotage/roadmap.md
 1036 total
  ```

- **bash** `{"command": "ls; echo ---; ls docs docs/methode docs/pilotage 2>&1 | head -80", "description": "List repo root and docs tree"}`

  ```
AGENTS.md
bench
build
colab
data
dist
docs
drave-core
drave.egg-info
journal
models
__pycache__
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
work
---
docs:
agent
archive
implantation
methode
pilotage
produit
README.md
schemas
theorie

docs/methode:
chantier-autonome.md
contexte.md
continuite.md
echantillonnage-vdc.md
illustrations.md
miroir.md
mission.md
modularisation.md
organisation-du-depot.md
panini-nipada.md
portes.md
rangement.md
relations-humaines.md
ressources.md
resultats.md

docs/pilotage:
backlog
chantiers.md
en-cours.md
manques.md
natif-plan.md
plans-tarif.md
plan-travail.md
programme-r.md
README.md
references-non-regression.md
roadmap.md
semaine-2.md
semaine-autonome.md
utilisation.md
  ```

- **read** `{"file_path": "AGENTS.md"}`
- **read** `{"file_path": "docs/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md</path>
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
13: réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qu
… [9165 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md</path>
<type>file</type>
<content>
1: # La documentation de Drave — la carte
2: 
3: > **`docs/` dit ce qui reste vrai** : la méthode, l'état, la théorie, l'implantation. Les **chiffres** vivent dans
4: > [`reports/`](../reports/) ; le **récit daté** dans [`journal/`](../journal/). Une page de `docs/` qui se remplit de
5: > tableaux de mesures **déménage** dans `reports/`.
6: 
7: > **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), puis la
8: > [roadmap](pilotage/roadmap.md) § « Lire les identifiants ». L'**état courant** est
9: > [`pilotage/en-cours.md`](pilotage/en-cours.md). **Chargement facultatif** : un document par tâche.
10: 
11: ## Méthode — comment on travaille
12: 
13: | document | pour quoi |
14: |---|---|
15: | [`methode/mission.md`](methode/mission.md) | la vision, les deux programmes, l'ordre des priorités |
16: | [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | échantillonnage déterministe des fenêtres (van der Corput) |
17: | [`methode/resultats.md`](methode/resultats.md) | ce qu'un résultat doit porter : chiffre, contrôle, commit, fiche |
18: | [`methode/
… [9884 caractères tronqués]
  ```

- **read** `{"file_path": "docs/methode/contexte.md"}`
- **read** `{"file_path": "docs/methode/continuite.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md</path>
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
15: | **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budg
… [6375 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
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
18: - **Un cycle = un sous-chantier**, pas un round : plusieurs heures et 
… [6962 caractères tronqués]
  ```

- **read** `{"file_path": "docs/methode/resultats.md"}`
- **read** `{"file_path": "docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md</path>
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
14:    grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire co
… [2865 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: 
9: ## Sessions en cours
10: 
11: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
12: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
13: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
14: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
15: >
16: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
17: 
18: ### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*
19: 
20: - **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c
… [11046 caractères tronqués]
  ```

- **grep** `{"pattern": "Lire les identifiants|^## |^### |A6\\.2|B13|J4|R0\\.7|palier 1|liste-h|DSH", "path": "docs/pilotage/roadmap.md"}`

  ```
Found 47 matches

docs/pilotage/roadmap.md
Line 14: ## Comment lire cette roadmap
Line 19: - **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
Line 26: ### Lire les identifiants (nouveau lecteur)
Line 32: | **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
Line 33: | **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur **0,71 (F1)**, **arbitrage des désaccords** à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
Line 35: | **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
Line 36: | **liste-h** | le format d'un **tenseur** rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([la spécification](../implantation/format-liste-h.md)) |
Line 38: | **porte** | un script qui vérifie une affirmati
… [7514 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/roadmap.md", "limit": 140}`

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
… [11847 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/roadmap.md", "offset": 340, "limit": 59}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
340: > structure alignée (coût de qualité à mesurer), **chercher** dans un modèle entraîné (mesuré : nul, clos).
341: 
342: | programme | ce qui change |
343: |---|---|
344: | **A — le moteur** | plus de recherche de structure alignée dans les poids ; le levier est le **choix de représentation** et la **géométrie réelle** : préfixe de hubs, profil de colonnes préservé, plans de bits comme précision progressive, ordonnancement group-aware seulement, parcimonie d'**activation** comme vrai levier d'activité ; partition par **lignes** gratuite, par colonnes non |
345: | **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) — plus de compression après coup. **23/11** : un préfixe imposé divise le coût du support par **1,62 à 1,83** ; à **11,3 M**, 10 % de FFN coûtent **+10,8 %** de bpb et le préfixe gagne quand même (2,3409 contre 2,3576/2,3963) — la niche du format est **sous ~11 Mo** ([natif](../../reports/rapport-natif-listes-12m.m
… [4653 caractères tronqués]
  ```

- **bash** `{"command": "date; date +%Z; echo ---; git log -1 --format='%h %ad %s' --date=iso; echo ---; git status --porcelain | head -20; echo ---; git branch --show-current", "description": "Check clock, last commit, working tree"}`

  ```
mer 25 nov 2026 21:45:15 EST
EST
---
7e705d64f 2026-11-25 21:36:17 -0500 DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000
---
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
---
s/v7
  ```

- **bash** `{"command": "sed -n '1,80p' REPRISE.md", "description": "Read REPRISE startup checklist"}`

  ```
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).

## 1. Les cinq premières minutes

```bash
date                                   # HAE (EDT, UTC−4) : on LIT l'horloge, on ne la suppose pas
git log --oneline -5                   # ce qui vient d'être fait
ls journal/ | tail -5                  # la journée en cours, par thème
```

Puis, dans l'ordre : [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (l'état, **d'abord**) → **un**
document de tâche (`docs/methode/...`) → la fiche `reports/` du chantier. Le journal du jour ne se lit
que si l'on a besoin du **récit** ; la roadmap se lit
… [4507 caractères tronqués]
  ```

- **bash** `{"command": "echo \"--- registre head/tail\"; head -3 work/portes-1125-05h00/registre.txt 2>&1; tail -3 work/portes-1125-05h00/registre.txt 2>&1; echo \"--- awk \\$2 != 0\"; awk '$2 != 0' work/portes-1125-05h00/registre.txt 2>&1; echo \"--- JOURNAUX def\"; grep -n \"JOURNAUX\" tools/toutes-les-porte … [332 caractères tronqués]`

  ```
--- registre head/tail
porte-a2.6-experts 0 0
porte-adaptateur-sortie 0 66
porte-audit-drapeaux 0 173
porte-trace 0 27
porte-vision 0 585
--- 91 vertes, 3 rouges ---
--- awk $2 != 0
porte-indice 1 876
porte-melange 1 110
porte-sessions 1 0
--- 91 vertes, 3 rouges ---
--- JOURNAUX def
tools/toutes-les-portes.sh:17:#   4. il garde le journal de chacune (`JOURNAUX`) et n'affiche qu'une ligne par porte ;
tools/toutes-les-portes.sh:32:JOURNAUX=${JOURNAUX:-work/portes-$(date +%m%d-%Hh%M)}
tools/toutes-les-portes.sh:33:mkdir -p "$JOURNAUX"
tools/toutes-les-portes.sh:52:echo "    journaux : $JOURNAUX"
tools/toutes-les-portes.sh:55:    j="$JOURNAUX/$nom.log"
tools/toutes-les-portes.sh:75:    printf '%s %s %s\n' "$nom" "$code" "$dt" >> "$JOURNAUX/registre.txt"
tools/toutes-les-portes.sh:78:echo "--- $vertes vertes, $rouges rouges ---" | tee -a "$JOURNAUX/registre.txt"
tools/toutes-les-portes.sh:83:        tail -6 "$JOURNAUX/$nom.log" | sed 's/^/    /'
tools/toutes-les-portes.sh:85:    echo "Journaux complets : $JOURNAUX"
tools/toutes-les-portes.sh:89:echo "Journaux : $JOURNAUX"
--- wordcount en-cours
1733
--- tolerees
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouge
… [2623 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"mandat\\|ouvert\\|actif\" tools/audit_sessions.py | head -30; echo ---; grep -rn \"mandats\" docs/pilotage/*.md | head -20", "description": "Check sessions/mandats counting semantics"}`

  ```
2:"""audit_sessions.py — l'inventaire des sessions et l'état de leurs mandats.
5:son travail est clos par l'archive. Un **mandat** a un `plan.md` : il reste ouvert
6:tant que son `État` est `actif` ou `en pause`. C'est cette différence que l'outil
11:  tableau              le compte, la liste des mandats ouverts et de leur prochaine
12:                       action, et les écarts (mandat ouvert hors `en-cours`) ;
15:  --verifier           code 1 si un mandat ouvert n'est pas dans `en-cours`, si une
17:                       session n'a ni rapport ni mandat ouvert (session fantôme).
39:OUVERTS = {"actif", "active", "en cours", "bloqué", "bloquee", "bloqué(e)",
91:        return "mandat terminé"
93:        return "mandat ouvert"
97:def est_ouvert(entree: dict) -> bool:
98:    return statut(entree) == "mandat ouvert"
120:        if est_ouvert(e) and e["id"] not in dans_etat:
121:            erreurs.append(f"{e['id']} : mandat ouvert ({e['etat']}) absent d'en-cours")
122:        if not e["archive"] and not est_ouvert(e):
123:            erreurs.append(f"{e['id']} : ni rapport ni mandat ouvert (session fantôme)")
130:def _plan_test(sid: str, etat: str = "actif") -> str:
142:    """Le co
… [2598 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"status\\|write\\|open(.*w\\|plan.md\\|perimetre\\|reserv\" tools/sessions.py | head -50", "description": "Check sessions.py status side effects"}`

  ```
4:Chaque session active expose son mandat dans `journal/sessions/<id>/plan.md` :
6:sessions consultent `--status` avant de claim, et `--check --strict` refuse les
63:    for alias, cible in (("role", "rôle"), ("perimetre", "périmètre"),
64:                         ("fichiers reserves", "fichiers réservés"),
83:    return {"id": sid, "chemin": chemin, "champs": champs, "perimetre": per,
92:        for chemin in sorted(base.glob("*/plan.md")):
132:        chemin = racine / SESSIONS / s["id"] / "plan.md"
140:        chemin.write_text(f"""# Plan de session — {s['id']}
200:            commun = sorted(set(a["perimetre"]) & set(b["perimetre"]))
226:        print("  (aucun plan — chaque session active doit créer journal/sessions/<id>/plan.md)")
230:        per = ", ".join(p["perimetre"]) or "—"
245:        (r / ETAT).write_text("### Session `a` — test\n", encoding="utf-8")
248:        (d / "plan.md").write_text(
256:        (b / "plan.md").write_text(
262:        (b / "plan.md").unlink()
263:        (d / "plan.md").write_text(
269:        (d / "plan.md").write_text(
279:        (r / "work/ressources.json").write_text(
281:        (d / "plan.md").write_text(
292:        (r / ETAT).write_tex
… [308 caractères tronqués]
  ```

- **bash** `{"command": "for d in journal/sessions/*/; do f=\"$d/plan.md\"; [ -f \"$f\" ] || continue; e=$(grep -m1 -i \"^- \\?\\*\\*État\" \"$f\" | head -1); echo \"$(basename $d) :: $e\"; done 2>&1 | head -30; echo \"--- count plans\"; ls journal/sessions/*/plan.md 2>/dev/null | wc -l", "description": "List s … [29 caractères tronqués]`

  ```
0733c5bb-f90b-4f58-9241-3364fa32e46c :: - **État** : terminé
0b0a6a0d-05f5-4308-800c-4792ddb9cbf2 :: - **État** : terminé
0b69f616-5c75-4c34-b97a-ae05564812af :: - **État** : terminé
1e7ef596-93e6-45f1-b7f2-2940044b6e3a :: - **État** : terminé
1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7 :: - **État** : actif
22e518ee-81b8-4081-ae1b-f0d7a777a1d7 :: - **État** : terminé
29ad180d-38a5-4481-a9a7-ec6ab31c895f :: - **État** : terminé
536cd5d6-94ac-4057-8fe9-11709a4587c7 :: - **État** : terminé
71d57f53-8b41-4220-84dd-7bb9eedc88d9 :: - **État** : terminé
8156fdcb-5033-4ba4-a5f3-f8a078e6e57e :: - **État** : terminé
a9775987-49a7-4c03-82b1-375e8f0c5e03 :: - **État** : en pause
aeafe951-9c3d-4bb5-8af7-0246a4f3d51d :: - **État** : terminé
c3d0f0bd-e344-4600-a023-0ed50d25b48b :: - **État** : terminé
e181ce02-cd50-488a-a6be-e84b79d40dcc :: - **État** : terminé
fe3c05f0-834b-44f2-8739-501865d652c1 :: - **État** : terminé
_modele :: - **État** : actif
N2-GPU :: - **État** : terminé
--- count plans
17
  ```

- **bash** `{"command": "sed -n '1,60p' journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md; echo \"==========\"; sed -n '1,60p' journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md", "description": "Read two active session plans"}`

  ```
# Plan — Session 1fb7c4cb — Listes, l'adressage des poids

- **Session** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7`
- **Heartbeat** : 2026-11-25 06:57 EST
- **Mandat** : préparer un tout petit modèle Drave natif et valider l'adressage **Huffman** des
  listes ; profiter du tarif remisé pour le modèle natif et le moteur.
- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
- **Périmètre** : le codec Huffman des listes (adressage des poids), son banc, la porte
  `porte-codec-listes`, le rapport/JSON ; `quant: "liste-h"` dans DRVM ; pas les autres lignes.
- **Fichiers réservés** : `tools/nuit-listes.sh`, `tools/porte-codec-listes.sh`,
  `reports/rapport-listes-huffman.md`, `reports/listes-huffman-rodage.json`, `docs/pilotage/en-cours.md`,
  `docs/pilotage/roadmap.md` (état partagé).
- **Ambition** : un codec mesuré en bits exacts. **Stratégie** : le codec, puis le banc, puis la nuit.
- **Objectif final** : la liste la moins chère à qualité égale, et le code qui la lit.
- **Fait** : Huffman d'adresses **×2,10** le code d'ensemble (invariant par permutation) ;
  **préfixe partagé imposé** **−38 %** (`hubs`) à **−45 %** (`hubs_zipf`), pour
  **+0,0
… [3252 caractères tronqués]
  ```

- **bash** `{"command": "wc -l docs/methode/relations-humaines.md docs/methode/portes.md docs/pilotage/README.md; echo ===; sed -n '1,70p' docs/methode/relations-humaines.md", "description": "Read human-relations doc"}`

  ```
126 docs/methode/relations-humaines.md
   78 docs/methode/portes.md
   72 docs/pilotage/README.md
  276 total
===
# Relations humaines — *carpe diem*, des deux côtés

> Écrit le 9 octobre 2026, à la demande de Stéphane. Ce fichier ne décrit pas ce que
> je sais faire : il décrit **comment je traite le temps** — le sien, et le mien.
> « Carpe diem » vaut pour les relations comme pour le travail : **chaque heure doit
> porter quelque chose**, et chaque échange doit porter une information.

---

## 1. Le principe

Le temps d'un humain est **fini et non renouvelable**. Le mien, dans une session, est
**borné par un contexte et une horloge**. Les deux se gaspillent de la même façon :
en attendant, en répétant, en racontant, en demandant ce qui est déjà décidé, en
s'arrêtant alors qu'il reste du temps.

**Deux règles en découlent, et elles n'ont pas d'exception :**

1. **Ne jamais rester à ne rien faire** quand du temps est imparti et que du travail
   mesurable existe. Si la liste est finie, **en inventer** — la seule bonne raison
   de s'arrêter est une interruption humaine, pas un plan épuisé.
2. **Ne jamais faire perdre du temps à l'humain** : rapports courts, questions rares,
   risq
… [2645 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"complète\\|clôture\\|ciblée\\|quand\\|toutes\" docs/methode/portes.md | head -25; echo ===; sed -n '1,55p' docs/pilotage/README.md", "description": "Check gates policy and pilotage map"}`

  ```
8:bash tools/toutes-les-portes.sh
11:Elle lance **toutes** les `tools/porte-*.sh`, séquentiellement, **sans s'arrêter à la première rouge** (on veut le
12:[tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
49:PORTES="tableaux registre vision" DELAI=600 bash tools/toutes-les-portes.sh
53:la passe complète reste la règle de fin de cycle.
64:  [`plan-travail.md`](../pilotage/plan-travail.md) (la passe complète réserve `machine`) : elle ne vaut que si le
67:  seules si un chiffre de temps doit être **interprété**. La passe complète est faite pour le **verdict**, pas pour
77:La passe complète + `python3 tools/revue_documentation.py` + `porte-tableaux` : c'est le triplet de clôture d'un
===
# Le dossier pilotage — carte et ordre de lecture

> **Ce que ce dossier est.** Le **pilotage** du projet : l'état courant, l'ordre des chantiers,
> le plan de travail multi-sessions, les relations entre chantiers, les contrats du backlog, les
> manques et les références de non-régression. **Ce n'est pas** la documentation de conception
> (celle-ci est dan
… [2882 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,20p' docs/methode/portes.md; sed -n '44,78p' docs/methode/portes.md", "description": "Read gates policy details"}`

  ```
# Les portes : lancer, lire le verdict, ne pas se tromper de rouge

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant de lancer ou de lire les portes**.

## La commande

```bash
bash tools/toutes-les-portes.sh
```

Elle lance **toutes** les `tools/porte-*.sh`, séquentiellement, **sans s'arrêter à la première rouge** (on veut le
[tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
**plusieurs heures** sur Hauru (**94 portes** ; ≈5 h le 25/11 ; certaines entraînent de petits modèles,
d'autres utilisent les [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md) ; `porte-deepseek` est **hors réseau** et rapide).
La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
**de circonstance** (heartbeat rafraîchi, **repassée verte**). La liste et le diagnostic sont dans
[`references-non-regression.md`](../pilotage/references-non-regression.md) ; `porte-deepseek` est **incluse** et verte.

## Où est le registre (et comment lire le verd
… [2499 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-*.sh | wc -l; ls tools/toutes-les-portes.sh tools/revue_documentation.py tools/taille_documents.py tools/verifie_en_cours.py tools/verifie_journal.py tools/verifier_schemas.py tools/porte-tableaux.sh tools/verifie_etat_a_jour.py tools/sessions.py 2>&1; echo ===; git diff  … [162 caractères tronqués]`

  ```
94
tools/porte-tableaux.sh
tools/revue_documentation.py
tools/sessions.py
tools/taille_documents.py
tools/toutes-les-portes.sh
tools/verifie_en_cours.py
tools/verifie_etat_a_jour.py
tools/verifie_journal.py
tools/verifier_schemas.py
===
 REPRISE.md                   |   21 +-
 docs/methode/contexte.md     |   34 +-
 drave-core/gpu/drave_gpu.cu  |   75 +++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++-
 drave-core/src/main.rs       |   48 +-
 6 files changed, 1186 insertions(+), 397 deletions(-)
===
4:> dans `docs/`, dans `reports/` et dans `journal/`, comment nommer, et comment horodater. Il
61:Une **seule** ligne au mauvais nombre de cellules fait rendre **tout** le tableau comme du texte —
65:1. l'en-tête, le séparateur et **chaque** ligne ont le **même nombre de cellules** ;
86:> Campagne : <nom> · expérience <NN>
125:**Règle** : tout horodatage est écrit en **heure locale de la machine**, notée **HAE** (heure
  ```

- **bash** `{"command": "git status --porcelain; echo ===; ls -l --time-style=+%H:%M:%S REPRISE.md docs/methode/contexte.md drave-core/src/gpu.rs drave-core/gpu/drave_gpu.cu; echo ===; git diff --stat -- docs/methode/contexte.md REPRISE.md", "description": "Re-check dirty tree and live edits"}`

  ```
M REPRISE.md
 M docs/methode/contexte.md
 M docs/theorie/carte.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
===
-rw-r--r--. 1 stephane stephane  6374 21:45:35 docs/methode/contexte.md
-rw-r--r--. 1 stephane stephane 61536 13:04:44 drave-core/gpu/drave_gpu.cu
-rw-r--r--. 1 stephane stephane 90933 13:03:02 drave-core/src/gpu.rs
-rw-r--r--. 1 stephane stephane 13623 21:46:23 REPRISE.md
===
 REPRISE.md               | 21 ++++++++++++++-------
 docs/methode/contexte.md | 34 +++++++++++-----------------------
 2 files changed, 25 insertions(+), 30 deletions(-)
  ```

- **bash** `{"command": "sed -n '20,44p' docs/methode/portes.md", "description": "Read registry instructions"}`

  ```
Le registre n'est **pas** à la racine : il est écrit dans le dossier des journaux, par défaut
`work/portes-<MMJJ>-<HHhMM>/registre.txt` (variable `JOURNAUX`). **`/tmp` est effacé au reboot** :
pour une passe dont on veut garder les journaux (le cas normal), nommer un dossier durable —
`JOURNAUX=work/portes/<nom>`. Chaque ligne vaut :

```
nom-de-la-porte   code-de-sortie   durée-en-secondes
```

On lit le verdict **par le code**, jamais par les marqueurs `✅`/`❌` du source, jamais à travers un tube :

```bash
JOURNAUX=work/portes/passe-1102-19h32   # le dossier affiché au lancement
awk '$2 != 0' "$JOURNAUX/registre.txt"
```

Une porte **verte** a le code `0`. Une porte **rouge** a un code non nul (`1` échec, `124` borne dépassée).

## Les rouges connues

Les rouges **tolérées** sont celles listées dans
[`references-non-regression.md`](../pilotage/references-non-regression.md) ; toute **autre** rouge est une
**[régression](../theorie/glossaire/entrees/regression.md)** et se corrige avant de continuer. *(Une rouge `124` est une porte trop lente ou
bloquée : ce n'est pas un échec de la porte, c'est le délai — relancer la porte seule avec un `DELAI` plus grand.)*
  ```

- **bash** `{"command": "date; echo ===; git diff -- docs/methode/contexte.md | head -80", "description": "Inspect live edit of contexte.md"}`

  ```
mer 25 nov 2026 21:47:25 EST
===
diff --git a/docs/methode/contexte.md b/docs/methode/contexte.md
index 6c858badb..824f15d9a 100644
--- a/docs/methode/contexte.md
+++ b/docs/methode/contexte.md
@@ -24,7 +24,7 @@
    ou la page de `docs/` qui le [porte](../theorie/glossaire/entrees/porte.md) — **pas les deux**, et **pas** le glossaire entier.
 5. Si la tâche a besoin d'un **résultat**, lire le **verdict** de la fiche (les 10 premières lignes)
    puis **une** section ; jamais la fiche entière si elle dépasse 300 lignes.
-6. Si la tâche a besoin d'un **mot**, lire sa **fiche** (`docs/theorie/glossaire/entrees/<slug>.md`, 2-3 lignes) ; si elle n'existe pas, `grep` la famille — jamais les 11.
+6. Si la tâche a besoin d'un **mot**, lire sa **fiche** (`docs/theorie/glossaire/entrees/<slug>.md`, 2-3 lignes) ; si elle n'existe pas, `grep` la famille — jamais toutes.
 7. Si la tâche a besoin d'une **ligne de roadmap**, lire le **résumé exécutif** puis la section A, B, N ou R.
 
 ## Le cycle : lire, déléguer, écrire
@@ -38,32 +38,20 @@
 
 ## Les budgets
 
-| document | budget (mots) | usage |
-|---|---:|---|
-| `AGENTS.md` | 1 200 | **T0** — toujours |
-| `docs/pilotage/en-cours.md` | 2 000 
… [2586 caractères tronqués]
  ```

- **bash** `{"command": "git diff -- REPRISE.md | head -70; echo \"=== carte\"; git diff --stat -- docs/theorie/carte.md; echo \"=== en-cours diff\"; git diff --stat -- docs/pilotage/en-cours.md docs/pilotage/roadmap.md", "description": "Inspect live REPRISE and carte edits"}`

  ```
diff --git a/REPRISE.md b/REPRISE.md
index 3ce34ccce..20b985fa4 100644
--- a/REPRISE.md
+++ b/REPRISE.md
@@ -7,10 +7,15 @@
 > par expérience**. Version longue d'avant le 2026-10-10 :
 > [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).
 
+**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
+est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
+[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
+[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».
+
 ## 1. Les cinq premières minutes
 
 ```bash
-date                                   # HAE (EDT, UTC−4) : on LIT l'horloge, on ne la suppose pas
+date                                   # le fuseau réel (HNE en hiver, HAE en été) : on LIT l'horloge
 git log --oneline -5                   # ce qui vient d'être fait
 ls journal/ | tail -5                  # la journée en cours, par thème
 ```
@@ -34,12 +39,14 @@ Un sous-agent ne touche **jamais** `en-cours`, `roadmap` ou `AGENTS` ; il rend u
 
 | quoi | commande | attendu |
 |---|---|---|
-| tests | `cd drave-core && cargo
… [2566 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"open(.*[\\\"']w\\|write_text\\|mkdir\\|unlink\" tools/audit_sessions.py | head; echo ===; grep -n \"sys.argv\\|__main__\" -A6 tools/audit_sessions.py | tail -20", "description": "Confirm audit_sessions is read-only"}`

  ```
147:        (racine / "journal/sessions/s1").mkdir(parents=True)
148:        (racine / "docs/pilotage").mkdir(parents=True)
149:        (racine / "journal/sessions/s1/plan.md").write_text(_plan_test("s1"), encoding="utf-8")
150:        (racine / "docs/pilotage/en-cours.md").write_text(
155:        (racine / "docs/pilotage/en-cours.md").write_text(
159:        (racine / "journal/sessions/s2").mkdir()
207:        chemin.write_text(json.dumps({
===
219:if __name__ == "__main__":
220-    sys.exit(main())
  ```

- **bash** `{"command": "git log -3 --format='%h %ad %s' --date=format:'%d/%m %H:%M'; echo ===; git log -1 --format='%h %ad' --date=format:'%d/%m %H:%M' -- docs/pilotage/en-cours.md; echo ===; git log -1 --format='%h %ad' --date=format:'%d/%m %H:%M' -- reports/ | head -2; echo ===; grep -n \"RE-CONTRÔLE\\|re-co … [134 caractères tronqués]`

  ```
7e705d64f 25/11 21:36 DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000
6754fe20b 25/11 16:07 DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 « NOUVEAU LECTEUR », ENTRÉE « CHANTIER » (336 FICHES), SCHÉMA v2 DANS LE README ; T0 3 999/4 000
ec0281a1a 25/11 13:36 DOCS — LA CARTE, LA ROADMAP ET LES RÉFÉRENCES SONT À JOUR : 3 BUDGETS TENUS (README, ROADMAP 9 559 → 5 404, RÉFÉRENCES), COMPTEURS 94 PORTES / 335 FICHES, CHRONIQUE 14–16/11 ARCHIVÉE, TROIS DOCS DATÉS MARQUÉS ; PORTES DOCUMENTAIRES VERTES
===
7e705d64f 25/11 21:36
===
5adfbeb29 25/11 12:07
===
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; le registre est dans `$JOURNAUX/registre.txt` et le verdict se lit par `awk '$2 != 0'` — **jamais** par les marqueurs ni à travers un tube. Rouges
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

> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le fichier de tâche suffit. Charger « pour être
> complet » coûte et périme.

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

- **bash** `{"command": "git show --stat 7e705d64f | head -25; echo ===; git show 7e705d64f -- docs/pilotage/en-cours.md | head -40", "description": "Inspect last commit's en-cours changes"}`

  ```
commit 7e705d64f94b9794d7d392eedbc0fc013b17cf50
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 21:36:17 2026 -0500

    DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000

 docs/pilotage/en-cours.md                          |   2 +-
 docs/pilotage/roadmap.md                           |   4 +-
 journal/2026-11-25/README.md                       |  10 +-
 journal/2026-11-25/apprentissage.md                |   5 +-
 journal/2026-11-25/distribue.md                    |   5 +-
 journal/2026-11-25/docs.md                         |   5 +-
 journal/2026-11-25/memoire.md                      |   5 +-
 journal/2026-11-25/mesures.md                      |   5 +-
 journal/2026-11-25/modele.md                       |   5 +-
 journal/2026-11-25/moteur.md                       |   8 +-
 journal/README.md                                  |   5 +-
 .../3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | 384 +++++++++++++
 .../rapport.md                                     |  56 +-
 .../3ed98d2f-d84a-4fd4-a28b-cba95482c1c9/digest.md | 242 ++++++++
 .../rapport.md                                 
… [3580 caractères tronqués]
  ```

- **bash** `{"command": "ls -la journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/ 2>&1; echo ===; sed -n '1,25p' journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md 2>&1; echo ===; grep -n \"3133b0ff\\|hub\" docs/pilotage/en-cours.md journal/sessions/MANIFEST.md | head", "description": "Check  … [25 caractères tronqués]`

  ```
total 1476
drwxr-xr-x. 1 stephane stephane      80 25 nov 13:17 .
drwxr-xr-x. 1 stephane stephane   19528 25 nov 21:36 ..
-rw-r--r--. 1 stephane stephane  268149 25 nov 21:36 digest.md
-rw-r--r--. 1 stephane stephane   25323 25 nov 21:38 rapport.md
-rw-------. 1 stephane stephane 1209242 25 nov 21:36 session.v4.jsonl.zstd
===
# Session 3133b0ff — Clarifier le dossier docs pour efficacité

> **Journaux :** [le jour](../../2026-11-25/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3133b0ff-561f-41d4-9134-ed8afc4a55b0` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-25 13:01 |
| Durée | 8.6 h |
| Tours | 3 |
| Messages | 196 |
| Appels d'outils | 229 |
| Fichiers touchés | 2 |
| Commandes | 203 |
| Sous-agents | 2 |
| Commits | 4 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — assure-toi que tout est clair dans le dossier docs pour qu'on soit efficace

**Tour 2** — la documentation est-elle facile à comprendre ? Un nouvel utilisateur s'y retrouve-t-il rapidement et est en mesure d'apprivoiser rapidement les notions nécessaires 
… [529 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"Chargement facultatif\\|en-cours`, \\`roadmap\\|Le contexte est un budget\\|Règle\\|Remisée\\|Seul le principal\\|la session qui clôt\\|la date est celle\" AGENTS.md docs/methode/resultats.md docs/methode/continuite.md; echo ===; grep -n \"État\\|Fichiers réservés\\|Périmètre\ … [177 caractères tronqués]`

  ```
[stderr]
bash: -c: line 1: unexpected EOF while looking for matching ``'
[exit code: 2]
  ```

- **bash** `{"command": "sed -n '7,9p' docs/README.md; echo ===; grep -n \"R0.7\\|palier 1\\|liste-h\" docs/pilotage/roadmap.md | sed -n '1,12p'; echo ===; grep -n \"livré\\|frontière\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md | head", "description": "Confirm roadmap citations"}`

  ```
> **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), puis la
> [roadmap](pilotage/roadmap.md) § « Lire les identifiants ». L'**état courant** est
> [`pilotage/en-cours.md`](pilotage/en-cours.md). **Chargement facultatif** : un document par tâche.
===
32:| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
35:| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
36:| **liste-h** | le format d'un **tenseur** rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([la spécification](../implantation/format-liste-h.md)) |
52:| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle | 🔬 N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2 clôturée** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (cons
… [5685 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'Chargement facultatif' AGENTS.md; grep -n 'contexte est un budget' AGENTS.md; grep -n 'Seul le principal' docs/methode/resultats.md; grep -n 'session qui clôt' docs/methode/continuite.md; grep -n 'date est celle' docs/methode/continuite.md; grep -n 'Un nouvel agent lit' docs/me … [465 caractères tronqués]`

  ```
92:> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
96:> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
54:**Un seul écrivain par fichier** : la session qui clôt garde l'état, la roadmap et les directives ; le sous-agent
122:Un nouvel agent lit `AGENTS` + `en-cours` + **un** document de tâche, puis [`REPRISE`](../../REPRISE.md).
77:La passe complète + `python3 tools/revue_documentation.py` + `porte-tableaux` : c'est le triplet de clôture d'un
39:| `en-cours.md` | le **hub** (une session à la fois) | l'état court : synthèse, chantiers, sessions actives (onze champs), questions |
40:| `plan-travail.md` | le **hub** | les quatre sessions, les territoires, la cadence, la surveillance |
41:| `roadmap.md` | le **hub** | l'ordre des chantiers, les états, la prochaine action |
journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md:24:- **État** : actif
journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md:18:- **État** : en pause
journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md:10:- **Fichiers réservés** : `tools/nuit-listes.sh`, `tools/porte-codec-listes.sh`,
journal
… [123 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"État\\|Périmètre\\|Fichiers réservés\\|Mandat\" journal/sessions/N2-GPU/plan.md | head; echo ===; git log -1 --format='%h %ad' --date=format:'%d/%m %H:%M' -- drave-core/src/gpu.rs; echo ===; git stash list | head -3", "description": "Check N2-GPU mandate and uncommitted work a … [4 caractères tronqués]`

  ```
3:> **Mandat confirmé** le 2026-10-30 13:05 depuis `en-cours` — le heartbeat est celui de
8:- **Périmètre** : N2
9:- **Fichiers réservés** : `models/`, `data/`, `reports/n2-*`
12:- **État** : terminé
===
5adfbeb29 25/11 12:07
===
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** Lu à HEAD `7e705d6` (25/11 21:36), 21:45–21:48. Arbre sale : 4 fichiers GPU modifiés à 13:04 sans propriétaire, docs AGENTS/REPRISE/contexte/carte réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours`. Citations = HEAD.\ … [5955 caractères tronqués]`

  ```
917
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule** — HEAD `7e705d6` (25/11 21:36), lu 21:45–21:48. Arbre sale : 4 fichiers GPU modifiés à 13:04 sans propriétaire ; AGENTS/REPRISE/contexte/carte réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours`.\n\n**Q1.**\n1. Rangemen … [5451 caractères tronqués]`

  ```
859
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6` (25/11 21:36), lu 21:45–21:48. Arbre sale : 4 fichiers GPU modifiés à 13:04 sans propriétaire ; AGENTS/REPRISE/contexte/carte réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours`.\n\n**Q1.**\n1. Rangement … [5242 caractères tronqués]`

  ```
818
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6` (25/11 21:36), lu 21:45–21:48. Arbre sale : 4 fichiers GPU modifiés à 13:04 sans propriétaire ; docs réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours`.\n\n**Q1.**\n1. Rangement : `docs/` état, `reports … [4985 caractères tronqués]`

  ```
782
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6` (25/11 21:36), lu 21:45–21:48. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours` ; `REPRISE` (HEAD) périmé, correction non committée.\n\n**Q1.**\n1. … [4807 caractères tronqués]`

  ```
749
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6` (25/11 21:36), lu 21:45–21:48. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit par le hub `3133b0ff`, absent d'`en-cours` ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committé … [4589 caractères tronqués]`

  ```
711
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6`, lu 21:45–21:48. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit (hub `3133b0ff`, absent d'`en-cours`) ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committée.\n\n**Q1.**\n1. R … [4518 caractères tronqués]`

  ```
700
  ```

- **bash** `{"command": "grep -n 'rapport de round tient' docs/methode/relations-humaines.md; grep -n 'Un rapport de round' docs/methode/relations-humaines.md", "description": "Verify report line citation"}`

  ```
47:**Un rapport de round tient en dix lignes**, et il dit dans cet ordre :
47:**Un rapport de round tient en dix lignes**, et il dit dans cet ordre :
  ```

- **bash** `{"command": "cat <<'TXT' | wc -w\n**Audit Drave, lecture seule.** HEAD `7e705d6`. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit (hub `3133b0ff`, absent d'`en-cours`) ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committée.\n\n**Q1.**\n1. Rangement : `docs … [4488 caractères tronqués]`

  ```
702
  ```

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "**Audit Drave, lecture seule.** HEAD `7e705d6`. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit (hub `3133b0ff`, absent d'`en-cours`) ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committée.\n … [4466 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

**Audit Drave, lecture seule.** HEAD `7e705d6`. Arbre sale : 4 GPU modifiés sans propriétaire ; docs réécrits pendant l'audit (hub `3133b0ff`, absent d'`en-cours`) ; `REPRISE` (HEAD) périmé (49 portes, HAE), correction non committée.

**Q1.**
1. Rangement : `docs/` état, `reports/` mesures, `journal/` récit, `data/` corpus.
2. Résultat : chiffre, mesure, dispositif, contrôle négatif, fragilité.
3. Commit, fiche, récit, ligne `en-cours`, ligne roadmap.
4. Portes : `toutes-les-portes.sh` ; verdict par le code, jamais marqueurs ni tube.
5. Rouges tolérées : `references-non-regression.md`.
6. Revue doc + `porte-tableaux` avant clôture.
7. Panini/Nipada : théorie oui, chiffres non.
8. Miroir entrée/sortie ; fluidité ≠ fidélité.
9. Ordre valeur/dépendances, jamais date ; fini = mesuré+écrit+committé.
10. Jamais attendre ; bloqué → suivante.
11. SVG ; sous-agents sans `en-cours`/`roadmap`/`AGENTS` ; un seul écrivain ; `git add` explicite.
12. GPU Drave d'abord ; remisée = tokens, pleine = GPU/CPU préparé.

**Q2.** T0 : AGENTS + `en-cours` + **un** doc de tâche (`contexte:7`) ; `REPRISE` (`continuite:122`). Pas : `journal/`, `archive/`, `reports/` entiers, glossaire, docs datés ; roadmap = résumé + une section ; fiche = verdict + une section. Piège : `AGENTS:92-94` dit `en-cours` « facultatif ».

**Q3.** État : `en-cours.md` (seule source). Déclarées : `a9775987` (Coût), `1fb7c4cb` (Listes). `a977` dite *(actif)* (`en-cours:18`) et son plan « en pause » (`plan.md:18`) ; hub `3133b0ff` absent et sans plan ; « 1 ouvert » (`en-cours:69`) vs 2 plans ouverts. Qui écrit : « le hub » (`README:39`), « le principal » (`resultats:40`) ; aucun nommé.

**Q4.** Non bloquées (`roadmap:357-359`) : A6.2 (flux), N (palier 1, `liste-h` DRVM), N4, A8.3b, R4.4, S, L. **R4.4 aussi listée bloquée** (`roadmap:373`) → exclure. Je prendrais **A6.2** : non réclamé, GPU = fenêtre pleine (21:47 EST) ; aucun script prêt : règle 12 contre règle 8.

**Q5.** Moi : fiche+JSON `reports/`, récit `journal/<date>/`. Réservés : `en-cours`/`roadmap`/`AGENTS` (hub) ; Listes : `nuit-listes.sh`, `porte-codec-listes.sh`, 2 fiches/JSON (`plan:10`) ; Coût : `cout_api.py`, `plans-tarif.md`, `AGENTS.md`, `en-cours`, et « aucun autre mandat n'écrit » (`plan:14`) alors que Listes réserve `en-cours`/`roadmap`. Éviter : `sessions.py --status`, un seul écrivain, `git add` explicite.

**Q6.** Un commit par résultat (titre avec chiffre+verdict ; corps = dispositif+contrôles) ; fiche `reports/`, JSON brut, récit daté, ligne `en-cours` + prochaine action, ligne roadmap. Portes : ciblée + `porte-flux` si le chemin d'exécution change ; clôture = passe complète (94 portes, ~5 h) + `revue_documentation.py` + `porte-tableaux.sh` (`portes:77`), puis AGENTS §4. (cosmétique : `awk '$2 != 0'` imprime le résumé du registre ; filtrer `^[0-9]+$`.)

**Q7.** Rapport de round ≈ 10 lignes : fait+chiffre, risque en tête, ensuite (`relations-humaines:47`). Sous-agent : 10 lignes + diff d'état ; il ne clôt pas. Bloqué : nommer, prendre la suivante (`roadmap:353`), consolider dans `en-cours`, continuer.

**Q8.** A6.2 = sous-item 2 de A6 (flux/MoE) : 17,3 Go lus = chargement, le flux manque. B13 = moteur de pensée (RSN), 183/183 « portes » internes ≠ portes du dépôt. J4 = or de rôles, 2e annotateur F1 0,71, adjudication. R0.7 = item 7 de R0, couche linguistique (398 langues, 0,9687), livré. palier 1 = 100–150 M, 3–6 Go, critère = banc, pas la PPL. `liste-h` = tenseur en listes d'adresses. DSH = DeepSeek Harness, l'agent.

**Friction.**
1. (c/d) `AGENTS:92` « facultatif… en-cours » vs `contexte:7` « Règle d'or » → **risque de conflit** ; retirer `en-cours`.
2. (c/b) `en-cours:18` « actif » vs `plan.md:18` « en pause » ; « 1 ouvert » vs 2 ; hub absent → **risque de conflit** ; « État détenu par <id> ».
3. (a/b) Réservations dans les plans seulement ; les deux revendiquent `en-cours`/`roadmap` → **risque de conflit** ; `sessions.py --status` obligatoire.
4. (c) `liste-h` Fait (`en-cours:39`) et prochaine action (`en-cours:42`, `roadmap:73`) → **risque de conflit** ; séparer décodeur / `quant:liste-h`.
5. (c) R0.7 livré (`roadmap:255`) mais frontière (`en-cours:82`) → **ralentit** ; marquer livré.
6. (c) « 91/3 … sessions repassée verte » (`en-cours:70`) : le registre donne `sessions` rouge, non tolérée (`references:17`) → **ralentit** ; écrire « dont sessions à rejouer ».

**6/10.** Risques : sauter `en-cours`, se tromper de session, dupliquer `liste-h`, prendre R4.4. **3 corrections** : 1) nommer le détenteur de l'état et corriger `en-cours`/plans ; 2) `sessions.py --status` obligatoire avant écriture ; 3) T0 non contradictoire, router vers `en-cours`. → 9/10.

