# Session DSH — relecture

- identifiant : `74947af5-ce2e-400f-9db0-8f14e210946f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:36:08
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone neuf `/tmp/drave-clone-check2` (ne lis pas /home/stephane/... ni l'arbre de travail principal). Aucune connaissance préalable. 5 à 7 minutes, lecture seule (tu peux exécuter les commandes produit et les vérificateurs), ne modifie aucun fichier.

Fais le parcours réel :
1. Lis `README.md` puis `docs/produit/demarrage.md` §2 bis, `docs/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md` § « Lire les identifiants ».
2. Exécute : `python3 tools/drave.py analyser "Le chat dort."`, `python3 tools/drave.py evaluer`, `python3 tools/revue_documentation.py`, `bash tools/porte-tableaux.sh`, `python3 tools/verifie_backlog.py`.
3. Réponds : peux-tu dire **où en est le projet**, **quelle est la première tâche non bloquée**, **comment contribuer** (hooks, vérifications, commit) ? Les commandes marchent-elles sans sous-module ?
4. Relève **toute** confusion ou contradiction visible, avec fichier + citation courte. S'il n'y en a pas, dis « aucune ».

Termine par une note /10 « prêt à contribuer » et **un seul** point restant s'il existe. 400 mots max, français.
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

⏵ Je démarre l'exploration du clone /tmp/drave-clone-check2

Je commence par vérifier que le clone existe et par lire les fichiers demandés. Je lance en parallèle la découverte de la structure et les premières lectures.

- **bash** `{"command": "ls -la /tmp/drave-clone-check2 2>&1 | head -40; echo \"---\"; ls /tmp/drave-clone-check2/docs 2>&1", "description": "Check clone directory structure"}`

  ```
total 212
drwxr-xr-x.  13 stephane stephane   620 25 nov 22:35 .
drwxrwxrwt. 207 root     root      7740 25 nov 22:36 ..
-rw-r--r--.   1 stephane stephane 10013 25 nov 22:35 AGENTS.md
drwxr-xr-x.   2 stephane stephane   180 25 nov 22:35 bench
drwxr-xr-x.   2 stephane stephane    80 25 nov 22:35 colab
drwxr-xr-x.   9 stephane stephane   200 25 nov 22:35 docs
drwxr-xr-x.   5 stephane stephane   160 25 nov 22:35 drave-core
drwxr-xr-x.   7 stephane stephane   240 25 nov 22:35 .git
drwxr-xr-x.   4 stephane stephane    80 25 nov 22:35 .github
-rw-r--r--.   1 stephane stephane   653 25 nov 22:35 .gitignore
-rw-r--r--.   1 stephane stephane   225 25 nov 22:35 .gitmodules
drwxr-xr-x.  60 stephane stephane  1240 25 nov 22:35 journal
-rw-r--r--.   1 stephane stephane  1272 25 nov 22:35 pyproject.toml
-rw-r--r--.   1 stephane stephane  4992 25 nov 22:35 Qtrinet-bootstrap.md
-rw-r--r--.   1 stephane stephane 22551 25 nov 22:35 README.md
drwxr-xr-x.   6 stephane stephane 42180 25 nov 22:35 reports
-rw-r--r--.   1 stephane stephane 13623 25 nov 22:35 REPRISE.md
-rw-r--r--.   1 stephane stephane  8566 25 nov 22:35 run_8bit_perfection.py
-rw-r--r--.   1 stephane stephane 10507 25 nov 22:35 run_clus
… [888 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 2>/dev/null && wc -l README.md docs/produit/demarrage.md docs/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md 2>&1", "description": "Count lines of target docs"}`

  ```
334 README.md
   323 docs/produit/demarrage.md
   113 docs/README.md
   116 docs/pilotage/en-cours.md
   397 docs/pilotage/roadmap.md
   107 AGENTS.md
  1390 total
  ```

### 🤖 Assistant

⏵ Lecture des documents d'entrée du clone

- **read** `{"file_path": "/tmp/drave-clone-check2/README.md"}`
- **read** `{"file_path": "/tmp/drave-clone-check2/docs/produit/demarrage.md"}`

  ```
<path>/tmp/drave-clone-check2/README.md</path>
<type>file</type>
<content>
1: # Drave
2: 
3: > **Ce que ce document est.** La vitrine publique de Drave : la vision, les cinq axes, les deux
4: > étages, six résultats et l'état du dépôt. Les chiffres sont cités comme état ; les fiches sont
5: > dans [`reports/`](reports/). **Chargement :** T1 — ce résumé, puis la section utile.
6: 
7: **Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Un moteur qui traite les
8: activations d'un réseau de neurones comme des **faits** — « le neurone 2 539 de la couche 23 a valu 27,8 » — et non
9: comme des cases dans une matrice. Le coût du calcul devient proportionnel à l'**activité**, pas à la taille du
10: modèle ; le modèle devient **décomposable**, **répartissable** sur du matériel divers, et **observable** — on peut le
11: tracer, le rejouer, le comparer.
12: 
13: *« Stream of logs » : le flux des listes. Et « la drave » — ces billots qu'on confiait à la rivière au printemps,
14: qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que fait le moteur : il ne lit pas des matrices, il
15: conduit un flux.*
16: 
17: ## Essayez — le premier produit
18
… [22404 caractères tronqués]
  ```


  ```
<path>/tmp/drave-clone-check2/docs/produit/demarrage.md</path>
<type>file</type>
<content>
1: # Démarrage en 5 minutes
2: 
3: > **Ce que ce document est.** Le parcours le plus court pour installer **drave** et lancer
4: > les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
5: > développement. Chaque commande et chaque sortie ont été **rejouées le 2026-11-15** sur un
6: > clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
7: > Le relevé complet, les temps et le contrôle négatif sont dans
8: > [`reports/rapport-quickstart.md`](../../reports/rapport-quickstart.md) et
9: > [`reports/quickstart.json`](../../reports/quickstart.json).
10: 
11: **Prérequis** : Python **3.10+**, `git`, un terminal. Aucun GPU, aucun modèle, aucune clé pour
12: le chemin par défaut : le produit est **CPU, hors ligne et déterministe**.
13: 
14: ## 1. Cloner
15: 
16: ```bash
17: git clone --recurse-submodules https://github.com/stephanedenis/drave.git
18: cd drave
19: ```
20: 
21: > **Les sous-modules.** `tools/structures` (les données de S) et `tools/docwatch` sont des
22: > sous-modules ; sur cette machine leurs URLs sont **locales** (`/hom
… [13099 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la carte docs, de l'état courant et de la roadmap

- **read** `{"file_path": "/tmp/drave-clone-check2/docs/README.md"}`
- **read** `{"file_path": "/tmp/drave-clone-check2/docs/pilotage/en-cours.md"}`

  ```
<path>/tmp/drave-clone-check2/docs/README.md</path>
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
18: | [`methode/rangement.md`](methode/r
… [9808 caractères tronqués]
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

### 🤖 Assistant

⏵ Lecture de la roadmap et de la section identifiants

- **read** `{"file_path": "/tmp/drave-clone-check2/docs/pilotage/roadmap.md"}`

  ```
<path>/tmp/drave-clone-check2/docs/pilotage/roadmap.md</path>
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
12: > [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).
… [40480 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exécution des commandes produit et vérificateurs

- **bash** `{"command": "cd /tmp/drave-clone-check2 && python3 tools/drave.py analyser \"Le chat dort.\" 2>&1; echo \"[code=$?]\"", "description": "Run analyser command"}`

  ```
drave 0.1.0 — analyse heuristique (CPU, hors ligne)
langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)
POS  Le/DET chat/NOUN dort/VERB ./PONCT
SYNTAGMES
  GN   [0:7]   Le chat  rôle=objet     → dort
  GV   [8:12]  dort     rôle=predicat  → —
PRAGMATIQUE
  phrase [0:13] déclarative · acte=assertion · négation=non · modalité=non · double sens=non
COUVERTURE  (confiance max par niveau)  graphème=0.99 · mot=0.98 · pos=0.95 · syntagme=0.35 ·
            phrase=0.85 · discours=0.50 · pragmatique=0.45 · document=0.70
[code=0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && python3 tools/drave.py evaluer 2>&1 | head -40; echo \"[code=${PIPESTATUS[0]}]\"", "description": "Run evaluer command"}`

  ```
drave 0.1.0 — évaluation de l'heuristique sur le gold
gold vivant (hand + reel + synthétique) · 612 phrases · 3179 tokens · 239 cibles d'attachement

POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)
SYNTAGMES   F1 81.88 %  (P 86.64 % / R 77.62 %)
  tête      F1 90.83 %  (P 96.11 % / R 86.10 %)
  vue linéaire (partition filtrer) F1 81.88 %  · attachement 93.72 % de couverture
BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 80.14 % · attachement 91.85 %
ATTACHEMENT exact 88.70 % · couverture 93.72 % · exact sur span 94.64 % · top-k 89.54 %
  tête      couverture 100.00 % · top-k 95.54 %
PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %
FRACTION SÉMANTIQUE 54.76 %
CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)
[code=0]
  ```

### 🤖 Assistant

⏵ Exécution de la revue documentation, porte-tableaux et vérifie_backlog

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 300 python3 tools/revue_documentation.py 2>&1 | tail -60; echo \"[code=${PIPESTATUS[0]}]\"", "description": "Run documentation review"}`

  ```
revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[code=0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 300 bash tools/porte-tableaux.sh 2>&1 | tail -40; echo \"[code=${PIPESTATUS[0]}]\"", "description": "Run tables gate"}`

  ```
✅ 2028 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5372 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 48 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-11-25)
[code=0]
  ```

### 🤖 Assistant

⏵ Lecture de la frontière du backlog

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 300 python3 tools/verifie_backlog.py 2>&1 | tail -60; echo \"[code=${PIPESTATUS[0]}]\"", "description": "Run backlog verifier"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
[code=0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && git status --porcelain 2>&1 | head -20; echo \"---\"; git log --oneline -3 2>&1; echo \"---\"; cat .gitmodules; echo \"---\"; ls tools/docwatch tools/structures 2>&1 | head -10", "description": "Check git state and submodules"}`

  ```
---
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
4cd052217 DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)
8d7934a12 DOCS — R4.4 ALIGNÉE DANS EN-COURS ET LA FILE BLOQUÉE, GANTT N4 LIBRE (N2 = PLAFOND), PUBLICATION SIGNALÉE (s/v7 EN AVANCE DE 135 COMMITS)
---
[submodule "tools/docwatch"]
	path = tools/docwatch
	url = https://github.com/stephanedenis/docwatch.git
[submodule "tools/structures"]
	path = tools/structures
	url = /home/stephane/Data13TB/stephane/GitHub/drave-structures
---
tools/docwatch:

tools/structures:
  ```

### 🤖 Assistant

⏵ Vérification des hooks, des rouges tolérées et de la porte produit

- **bash** `{"command": "cd /tmp/drave-clone-check2 && ls tools/*.sh tools/*.py 2>/dev/null | head -60; echo \"--- hooks ---\"; ls -la .git/hooks 2>&1 | grep -v sample | head; echo \"--- config hooks ---\"; git config --get core.hooksPath; echo \"--- installe_hooks ---\"; sed -n '1,80p' tools/installe_hooks.sh  … [58 caractères tronqués]`

  ```
tools/adaptateur_langue.py
tools/aiguille.py
tools/aligneur_litteraire.py
tools/amplification.py
tools/analyse_alignement.py
tools/analyse_empreinte.py
tools/analyse_engram.py
tools/analyse_experts_statique.py
tools/analyse_flux.py
tools/analyse_hc.py
tools/analyse_litteraire.py
tools/analyse_octets_par_jeton.py
tools/analyse_reutilisation_experts.py
tools/analyse_union_experts.py
tools/ancre_professeur.py
tools/applique_pont.py
tools/approximabilite_bloc.py
tools/apres-telechargement-k3.sh
tools/archive_sessions.py
tools/atomes_prediction.py
tools/audit_drapeaux_harnais.py
tools/audit_sessions.py
tools/banc_612.py
tools/banc_cli_robuste.py
tools/banc_complet.py
tools/banc_durci.py
tools/banc-experts.py
tools/banc_generation.py
tools/banc_grammaticalite.py
tools/banc_lecteur.py
tools/banc_lecture.py
tools/banc_performance.py
tools/banc_perplexite_gold.py
tools/banc-prelire.py
tools/bench_listes.py
tools/blanchiment_entree.py
tools/bloc_code.py
tools/bloc_linguistique.py
tools/bloc_maths.py
tools/bloc_tableaux.py
tools/boucle-cerveau.sh
tools/boucle_directe.py
tools/bpb_natif.py
tools/bruit_entree.py
tools/budget_execution_locale.py
tools/c4_retard.sh
tools/c8_carte_profondeur.sh
to
… [1068 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '1,80p' docs/pilotage/references-non-regression.md 2>&1", "description": "Read tolerated regressions references"}`

  ```
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
> `indice` (876 s) et `melange` (110 s) **structurelles** ; `sessions` **rouge de circonstance** (heartbeat de la
> session courante rafraîchi, **rejouée verte après la passe**) ; `coalescence` incluse et verte. Journal
> `work/portes-1125-05h00/registre.txt`.

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à travers un tube** : le registre est
… [2772 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des compteurs, du backlog et du hook pre-commit

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"portes sur disque: $(ls tools/porte-*.sh 2>/dev/null | wc -l)\"; echo \"--- hook ---\"; sed -n '1,60p' tools/hooks/pre-commit 2>&1; echo \"--- backlog N2/A6.2 ---\"; ls docs/pilotage/backlog/ | head -20", "description": "Count gates, read hook and ba … [11 caractères tronqués]`

  ```
portes sur disque: 94
--- hook ---
#!/bin/sh
# pre-commit — l'état accompagne le fait, le journal accompagne le code.
#
# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
# ne vit que dans .git/hooks ne survit ni au clone ni au nettoyage.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 0

# 1. Aucun fait (reports/, roadmap, backlog) ne se commite sans sa ligne d'état.
#    C'est la garantie de fraîcheur de docs/pilotage/en-cours.md : elle ne dépend
#    pas de la survie d'une session « principale », elle est vérifiée au commit.
if ! python3 tools/verifie_etat_a_jour.py --index; then
    echo "  ⛔ commit refusé : un fait sans ligne d'état."
    echo "     mets docs/pilotage/en-cours.md à jour, puis :"
    echo "     git add docs/pilotage/en-cours.md"
    exit 1
fi

# 2. Archive les traces de session DSH avant chaque commit : le journal doit
#    accompagner le code, pas le suivre.
python3 tools/archive_sessions.py --quiet >/dev/null || { echo "  ⛔ archivage des sessions en échec"; exit 1; }
python3 tools/session_report.py --quiet >/dev/null || { echo "  ⛔ rapport de session en échec"; exit 1; }
# Le journal du jour, par thème (sources : git + jo
… [688 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"N2\" docs/pilotage/backlog/index.md | head -20; echo \"===\"; grep -rn \"A6.2-moe-local\\|A6.2\" docs/pilotage/backlog/index.md | head -10; echo \"=== frontière section ===\"; grep -n \"frontière\\|Frontière\" docs/pilotage/backlog/index.md | head … [55 caractères tronqués]`

  ```
57:| R11 | [Contexte hiérarchique et état de section](R11-contexte-hierarchique.md) | spécifiée | P1 | R01, N1, N2 | R1.1 |
79:| N2 | [Distillation native (50 000 séquences)](N2-distillation.md) | en cours | P1 | N1 | N2 |
===
86:| A6.2 | [Routage MoE appris](A6.2-moe-local.md) | partiel | P0 | — | A6.2 |
=== frontière section ===
130:- [Le graphe des dépendances](dependances.md) — les arêtes dures, les plafonds, la frontière et les priorités.
  ```

### 🤖 Assistant

⏵ Vérification du backlog index et de la fiche N2

- **read** `{"file_path": "/tmp/drave-clone-check2/docs/pilotage/backlog/index.md", "offset": 60, "limit": 80}`

  ```
<path>/tmp/drave-clone-check2/docs/pilotage/backlog/index.md</path>
<type>file</type>
<content>
60: | R21 | [Mémoire de travail et gist](R21-memoire-travail-gist.md) | spécifiée | P1 | R01, R11 | R2.1 |
61: | R22 | [Mémoire épisodique et relecture](R22-memoire-episodique.md) | spécifiée | P2 | R01, R21 | R2.2 |
62: | R31 | [Restitution : SFT de lecture](R31-restitution-sft.md) | spécifiée | P1 | R01, R03, R21 | R3.1 |
63: | R32 | [Citations et provenance](R32-citations-provenance.md) | spécifiée | P2 | R31, R01, R21 | R3.2 |
64: | R41 | [Bloc tableaux](R41-bloc-tableaux.md) | mesurée | P2 | R01 | R4.1 |
65: | R42 | [Bloc code (AST, exécution)](R42-bloc-code.md) | mesurée | P2 | R01 | R4.2 |
66: | R43 | [Bloc maths](R43-bloc-maths.md) | mesurée | P3 | R01 | R4.3 |
67: | R44 | [Encodeur visuel / OCR](R44-encodeur-visuel.md) | partiel | P3 | R41, R42, R43 | R4.4 |
68: | R51 | [Lecture croisée / multi-documents](R51-lecture-croisee.md) | spécifiée | P3 | R31, R32, R03, R01 | R5.1 |
69: | R52 | [Décodeur multilingue](R52-multilingue-decodeur.md) | spécifiée | P3 | B10.3, R31, R32 | R5.2 |
70: 
71: ## Les lignes ouvertes A/B/N
72: 
73: **17 fiches compactes.** Elles ne recopient pas les 
… [4291 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && head -30 docs/pilotage/backlog/N2-distillation.md 2>&1; echo \"=== A6.2 ===\"; head -20 docs/pilotage/backlog/A6.2-moe-local.md 2>&1", "description": "Read N2 and A6.2 fiches headers"}`

  ```
# N2 — Distillation native (50 000 séquences)

> **Statut** : en cours · **Priorité** : P1 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N2 · **Fiches de résultat** : `rapport-n2-200k`, `rapport-n2-r11`, `rapport-n2-fenetre`, `rapport-n2-production-fenetre`, `rapport-n2-distillation-native`
> **Résumé** : Faire tenir le natif sans professeur, sur 50 000 séquences, avec la porte < 2,5 de PPL.
> **Glossaire** : [distillation](../../theorie/glossaire/entrees/distillation.md) · [professeur / élève](../../theorie/glossaire/entrees/professeur-eleve.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [BPE](../../theorie/glossaire/entrees/bpe.md).

## Le besoin

Le student plafonne à 2,708 et la porte < 2,5 n'est pas atteinte. Les 130–256 de contexte sont négatifs ; il faut décider si le levier est la donnée, la capacité ou la hiérarchie.

La **hiérarchie** (l'état de section) a été **écartée** : R11 ne la retient pas. Le levier mesuré le **03/11** est la **fenêtre entraînée** (RoPE) — 1 024 est la recette de production.

## L'état

Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a
refait le mètre : corpus dédu
… [2392 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des outils du hook et des variables de portes

- **bash** `{"command": "cd /tmp/drave-clone-check2 && ls -la tools/verifie_etat_a_jour.py tools/archive_sessions.py tools/session_report.py tools/journal_auto.py tools/toutes-les-portes.sh tools/porte-produit.sh tools/taille_documents.py tools/verifie_en_cours.py 2>&1; echo \"--- JOURNAUX ---\"; grep -rn \"JOU … [149 caractères tronqués]`

  ```
-rwxr-xr-x. 1 stephane stephane  9149 25 nov 22:35 tools/archive_sessions.py
-rwxr-xr-x. 1 stephane stephane 25921 25 nov 22:35 tools/journal_auto.py
-rwxr-xr-x. 1 stephane stephane  6630 25 nov 22:35 tools/porte-produit.sh
-rwxr-xr-x. 1 stephane stephane 18006 25 nov 22:35 tools/session_report.py
-rw-r--r--. 1 stephane stephane  8082 25 nov 22:35 tools/taille_documents.py
-rwxr-xr-x. 1 stephane stephane  4422 25 nov 22:35 tools/toutes-les-portes.sh
-rw-r--r--. 1 stephane stephane  6099 25 nov 22:35 tools/verifie_en_cours.py
-rwxr-xr-x. 1 stephane stephane  8537 25 nov 22:35 tools/verifie_etat_a_jour.py
--- JOURNAUX ---
docs/methode/portes.md:22:`work/portes-<MMJJ>-<HHhMM>/registre.txt` (variable `JOURNAUX`). **`/tmp` est effacé au reboot** :
docs/methode/portes.md:24:`JOURNAUX=work/portes/<nom>`. Chaque ligne vaut :
docs/methode/portes.md:33:JOURNAUX=work/portes/passe-1102-19h32   # le dossier affiché au lancement
docs/methode/portes.md:34:awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"
docs/methode/portes.md:72:- Le journal de chaque porte est conservé dans `$JOURNAUX/<porte>.log` : en [cas](../theorie/glossaire/entrees/cas.md) de rouge, `tail -15` sur ce fichier
AGENTS.md:29
… [492 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -c \"^\\s*[0-9]\\+\\.\\|contrôle\" tools/porte-produit.sh 2>/dev/null; echo \"--- head porte-produit ---\"; sed -n '1,40p' tools/porte-produit.sh 2>&1", "description": "Inspect product gate"}`

  ```
1
--- head porte-produit ---
#!/usr/bin/env bash
# porte-produit — le premier produit : la CLI répond, le JSON est valide, le rejeu est identique.
#
# Ce qu'elle vérifie : `drave --version`, `analyser` (fr et en) rend un JSON parsable avec des
# étiquettes, `rejouer` rend le même sha256 deux fois, et le smoke test passe.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
ko=0
dit() { printf '  %s %s\n' "$1" "$2"; }

ver=$(python3 tools/drave.py --version 2>&1)
case "$ver" in drave*) dit ✅ "version : $ver" ;; *) dit ❌ "version : $ver"; ko=1 ;; esac

for langue in fr en; do
  case "$langue" in
    fr) texte="Le chat dort sur le toit." ;;
    en) texte="The cat sleeps on the roof." ;;
  esac
  sortie=$(python3 tools/drave.py analyser "$texte" --langue "$langue" --json 2>&1)
  if printf '%s' "$sortie" | python3 -c "
import json, sys
d = json.load(sys.stdin)
assert d['langue'] == '$langue', d.get('langue')
assert len(d['etiquettes']) > 5, len(d['etiquettes'])
assert any(e['niveau'] == 'syntagme' for e in d['etiquettes'])
assert any(e['niveau'] == 'pos' for e in d['etiquettes'])
" 2>/dev/null; then
    dit ✅ "analyser $langue : JSON valide, étiquettes et syntagmes"
  else
    dit ❌ "anal
… [367 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comptage des contrôles produit et lancement de la porte produit

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"dit \" tools/porte-produit.sh | sed -n '1,30p'; echo \"nb lines with dit: $(grep -c 'dit ' tools/porte-produit.sh)\"", "description": "Count controls in product gate"}`

  ```
12:case "$ver" in drave*) dit ✅ "version : $ver" ;; *) dit ❌ "version : $ver"; ko=1 ;; esac
28:    dit ✅ "analyser $langue : JSON valide, étiquettes et syntagmes"
30:    dit ❌ "analyser $langue : JSON invalide ou vide"; ko=1
44:  dit ✅ "profils : langue, script, confiance, 398 profils"
46:  dit ❌ "profils : sortie inattendue : $sortie"; ko=1
51:if [ -n "$a" ] && [ "$a" = "$b" ]; then dit ✅ "rejeu : $a deux fois"; else dit ❌ "rejeu instable : '$a' vs '$b'"; ko=1; fi
54:  dit ✅ "smoke test : $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-produit-tests.log | head -1)"
56:  dit ❌ "smoke test en échec (voir /tmp/porte-produit-tests.log)"; ko=1
60:  dit ✅ "evaluer --strict : $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-produit-strict.log | head -1)"
62:  dit ❌ "evaluer --strict en échec (voir /tmp/porte-produit-strict.log)"; ko=1
66:  dit ✅ "schéma v2 validé (5 cas v2 + 1 cas v1 + 20 phrases du gold)"
68:  dit ❌ "schéma v2 : validation en échec (voir /tmp/porte-produit-valide.log)"; ko=1
72:  dit ✅ "50 textes libres : $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-produit-libre.log | head -1)"
74:  dit ❌ "50 textes libres en échec (voir /tmp/porte-produit-libre.log)"; ko=1
79:  dit ✅ "restitution v0 : s
… [1255 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && timeout 200 bash tools/porte-produit.sh 2>&1 | tail -20; echo \"[code=${PIPESTATUS[0]}]\"", "description": "Run product gate", "run_in_background": true}`

  ```
started background job bash-526
  ```

### 🤖 Assistant

⏵ Lecture des consignes de contribution et de reprise

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '1,120p' docs/methode/continuite.md 2>&1", "description": "Read continuity method"}`

  ```
# Continuité — cycles longs, sous-agents, état unique

> **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
> [`en-cours`](../pilotage/en-cours.md). Ni planning ni résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
>
> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa
> **prochaine action**, et que la roadmap est à jour.

## 1. Les cycles DSH

| réglage | valeur | pourquoi |
|---|---|---|
| `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif : on ne s'arrête pas à 20 ou 50 rounds |
| goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
| reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |
| fin de cycle | résultat + fiche + commit + `en-cours` + roadmap | jamais « le temps est écoulé » |

- **Un cycle = un sous-chantier**, pas un round : plusieurs heures et délégations possibles.
- **Le cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ;
  l'agent lance, vérifie, note, il n'explore pas. [`plans-tarif
… [5180 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '1,100p' REPRISE.md 2>&1", "description": "Read REPRISE checklist"}`

  ```
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).

**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».

## 1. Les cinq premières minutes

```bash
date                                   # le fuseau réel (HNE en hiver, HAE en été) : on LIT l'horloge
git log --oneline -5                   # ce qui vient d'être f
… [6143 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des vérificateurs cités dans les parcours de contribution

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"=== verifie_etat_a_jour --index ===\"; timeout 120 python3 tools/verifie_etat_a_jour.py --index 2>&1 | tail -6; echo \"[code=${PIPESTATUS[0]}]\"; echo \"=== taille_documents ===\"; timeout 120 python3 tools/taille_documents.py 2>&1 | tail -6; echo \" … [204 caractères tronqués]`

  ```
=== verifie_etat_a_jour --index ===
  ✅ index : aucun fait stagé sans état
[code=0]
=== taille_documents ===
  T0 max : 3976 mots (budget 4 000)

  avertissements :
     · 71 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
[code=0]
=== verifie_en_cours ===
  en-cours · 1584 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
[code=0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && ls tools/sessions.py tools/verifie_journal.py 2>&1; echo \"=== sessions status ===\"; timeout 120 python3 tools/sessions.py --status 2>&1 | tail -15; echo \"[code=${PIPESTATUS[0]}]\"; echo \"=== work ===\"; ls work 2>&1 | head", "description": "Check sessio … [22 caractères tronqués]`

  ```
tools/sessions.py
tools/verifie_journal.py
=== sessions status ===
    8156fdcb-5033-4ba4 · terminé  · 37986 min · R0.1–R0.5
      → la boucle de lecture (R11, dépend de N2) ou la restitution (R31, dépend de R21) — toutes deux hors R0 ; sinon consolidation.
    N2-GPU             · terminé  · 38014 min · N2
      → N2 — la **hiérarchie** (état de section), porte **< 2,5** (meilleur **2,6998**, plateau **2,708**) ; **N5 gelé**.
    a9775987-49a7-4c03 · en pause · 2264 min · tools/cout_api.py, reports/rapport-cout-deux-usages.md, reports/cout-api.json, docs/pilotage/plans-tarif.md, AGENTS.md` (règle 12), docs/methode/ressources.md, docs/pilotage/en-cours.md`.
      → **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**, **routeur**, **préemption**.
    aeafe951-9c3d-4bb5 · terminé  · 30624 min · OCR des 8 `.PDF` du fonds CEGEP, qualification au texte natif, déduplication, manifeste et fiche de résultat.
      → aucune — session close ; l'intégration attendue est faite (`3e736901`).
    c3d0f0bd-e344-4600 · terminé  · 38241 min · R4.1–R4.3, B10.2bis, A8.3b
      → **B10.2bis** suite (encodeur) ; **A8.3b** ; **R4.4 bloqué**.
    e181ce02-cd50-488a · terminé  · 10884 min · Pensé
… [693 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du résultat de la porte produit

- **job_output** `{"job_id": "bash-526", "timeout_ms": 180000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Contrôle des renvois README/produit, du remote et des compteurs

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"✅ dans porte-produit: $(grep -c '✅' tools/porte-produit.sh)\"; echo \"--- titres produit/README ---\"; grep -nE \"^#{1,3} \" docs/produit/README.md | head -25; echo \"--- titres README racine ---\"; grep -nE \"^#{1,3} \" README.md | head -25", "descr … [51 caractères tronqués]`

  ```
✅ dans porte-produit: 18
--- titres produit/README ---
1:# Le premier produit — analyser un texte avec Drave
33:## Sommaire
45:## 1. À qui s'adresse le produit
61:## 2. Ce que le produit fait
99:## 3. Comment l'utiliser — cinq exemples réels
105:### 3.1 Analyser une phrase
128:### 3.2 Analyser en JSON et lire l'attachement
165:### 3.3 Mesurer sur le gold
266:### 3.3 quater Traiter un corpus
276:### 3.3 bis La vue des syntagmes qui se chevauchent — les champs du schéma v2
391:### 3.3 ter Le contexte (mémoire de discours)
400:### 3.4 Rejouer et vérifier le déterminisme
417:### 3.5 Le refus, et la langue inconnue
435:### 3.6 Restituer la surface (v0)
470:### 3.6 bis La base honnête — `--reel`
480:### 3.8 bis Générer avec le natif — `generer` (expérimental)
494:### 3.7 Le tagger en option — `--tagger`
622:### 3.8 Les profils de langue — `drave profils`
675:## 4. Ce que le produit ne fait pas encore
759:## 5. Performance
781:## 6. Garanties
836:## 7. Le CLI livré — contrat et manques
930:## 8. FAQ — dix questions
940:### 8.1 Quelles langues le produit reconnaît-il ?
950:### 8.2 Est-ce que ça marche hors ligne ?
--- titres README racine ---
1:# Drave
17:## Essayez — le premier produit
43
… [749 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"--- remote ---\"; git remote -v; echo \"--- branches ---\"; git branch -a 2>&1 | head; echo \"--- HEAD ---\"; git rev-parse --abbrev-ref HEAD; echo \"--- dates ---\"; git log -1 --format='%ci %s' ; git log --oneline origin/s/v7 -1 2>&1", "description … [41 caractères tronqués]`

  ```
--- remote ---
origin	/home/stephane/Data13TB/stephane/GitHub/Qtrinet/. (fetch)
origin	/home/stephane/Data13TB/stephane/GitHub/Qtrinet/. (push)
--- branches ---
* s/v7
  remotes/origin/HEAD -> origin/s/v7
  remotes/origin/backup/pre-scrub-20261101-133055
  remotes/origin/master
  remotes/origin/s/close
  remotes/origin/s/v7
--- HEAD ---
s/v7
--- dates ---
2026-11-25 22:32:34 -0500 DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
  ```

### 🤖 Assistant

⏵ Vérification des chiffres du produit et du dernier commit

- **bash** `{"command": "cd /tmp/drave-clone-check2 && sed -n '165,230p' docs/produit/README.md 2>&1", "description": "Read product README section 3.3"}`

  ```
### 3.3 Mesurer sur le gold

```bash
python3 tools/drave.py evaluer
```
```
drave 0.1.0 — évaluation de l'heuristique sur le gold
gold vivant (hand + reel + synthétique) · 612 phrases · 3179 tokens · 239 cibles d'attachement

POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)
SYNTAGMES   F1 79.02 %  (P 78.60 % / R 79.44 %)
  tête      F1 90.29 %  (P 92.61 % / R 88.08 %)
  vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture
ATTACHEMENT exact 99.58 % · couverture 99.58 % · exact sur span 100.00 % · top-k 98.74 %
  tête      couverture 100.00 % · top-k 99.16 %
PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %
FRACTION SÉMANTIQUE 54.76 %
CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)
```

**Lecture.** `exact 99.58 %` est le **rendement** (238/239 cibles) ; `exact sur span 100.00 %` est
l'**exactitude** sur les 238 segments dont le span est prédit. La seule cible restante (`g017`)
n'a pas de segment au bon span : c'est un plafond de **couverture**, pas d'attachement.
`--gold` mesure le gold gelé 602 (F1 78,82 %, POS 86,25 %). La commande sort **0** : elle ne
teste pas la cascade ; c
… [2340 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && git show --stat HEAD | head -30; echo \"--- en-cours dans HEAD ? ---\"; git show --name-only HEAD | grep -c \"en-cours\"; git show HEAD -- docs/pilotage/en-cours.md | head -20", "description": "Inspect last commit contents"}`

  ```
commit 1628118ff0307d1bedfde233b50d28f27aff6fa8
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 22:32:34 2026 -0500

    DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS

 README.md                                          |   4 +-
 docs/implantation/bloc-linguistique.md             |   2 +-
 docs/theorie/pre-traitement-linguistique.md        |   4 +-
 docs/theorie/rsn-3-niveaux.md                      |   2 +-
 journal/2026-11-25/README.md                       |   7 +-
 journal/2026-11-25/apprentissage.md                |   2 +-
 journal/2026-11-25/distribue.md                    |   5 +-
 journal/2026-11-25/docs.md                         |   2 +-
 journal/2026-11-25/memoire.md                      |   2 +-
 journal/2026-11-25/mesures.md                      |   2 +-
 journal/2026-11-25/modele.md                       |   2 +-
 journal/2026-11-25/moteur.md                       |   2 +-
 journal/2026-11-25/portes.md                       |   2 +-
 journal/README.md                                  |   2 +-
 .../3133b0ff-561f-41d4-9134-ed
… [379 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du verdict de la porte produit

- **job_output** `{"job_id": "bash-526", "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Inspection de l'avancement de la porte produit et du journal

- **bash** `{"command": "ls -la /tmp/porte-produit-*.log 2>/dev/null; echo \"---\"; tail -5 /tmp/porte-produit-tests.log 2>/dev/null; echo \"--- strict ---\"; tail -5 /tmp/porte-produit-strict.log 2>/dev/null; echo \"--- ps ---\"; ps aux | grep -E \"drave|porte-produit|unittest\" | grep -v grep | head -8", "des … [41 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 14450 25 nov 22:41 /tmp/porte-produit-autotest.log
-rw-r--r--. 1 stephane stephane  3679 25 nov 22:39 /tmp/porte-produit-exemples.log
-rw-r--r--. 1 stephane stephane   974 25 nov 22:39 /tmp/porte-produit-libre.log
-rw-r--r--. 1 stephane stephane  6157 25 nov 22:39 /tmp/porte-produit-restitution.log
-rw-r--r--. 1 stephane stephane  5768 25 nov 22:39 /tmp/porte-produit-restitution-v2.log
-rw-r--r--. 1 stephane stephane  1470 25 nov 22:39 /tmp/porte-produit-schema.log
-rw-r--r--. 1 stephane stephane   103 25 nov 22:39 /tmp/porte-produit-strict.log
-rw-r--r--. 1 stephane stephane  2617 25 nov 22:39 /tmp/porte-produit-tests.log
-rw-r--r--. 1 stephane stephane   830 25 nov 22:39 /tmp/porte-produit-valide.log
---

----------------------------------------------------------------------
Ran 30 tests in 14.515s

FAILED (failures=3)
--- strict ---
.....
----------------------------------------------------------------------
Ran 5 tests in 8.760s

OK
--- ps ---
stephane  616402  0.5  0.0   7836  4256 ?        Ss   22:41   0:00 bash -c python3 - <<'EOF' from pathlib import Path p=Path('docs/produit/demarrage.md'); t=p.read_text() old="""```bash git clone --recurse-
… [2861 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && grep -n \"clone public\\|public\" journal/2026-11-25/docs.md 2>&1 | head -6; echo \"=== commit msg ===\"; git log -1 --pretty=%B | head -8", "description": "Read journal note on public clone"}`

  ```
=== commit msg ===
DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
  ```

### 👤 Utilisateur

background job bash-526 (bash: cd /tmp/drave-clone-check2 && timeout 200 bash tools/porte-produit.sh 2>&1 | tail -20; echo "[code=${PIPESTATUS[0]}]") finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Lecture du verdict de la porte produit et de l'état du fichier corrigé en parallèle

- **job_output** `{"job_id": "bash-526"}`

  ```
✅ version : drave 0.1.0
  ✅ analyser fr : JSON valide, étiquettes et syntagmes
  ✅ analyser en : JSON valide, étiquettes et syntagmes
  ✅ profils : langue, script, confiance, 398 profils
  ✅ rejeu : sha256 2577786670e5752c deux fois
  ❌ smoke test en échec (voir /tmp/porte-produit-tests.log)
  ✅ evaluer --strict : Ran 5 tests
  ✅ schéma v2 validé (5 cas v2 + 1 cas v1 + 20 phrases du gold)
  ❌ 50 textes libres en échec (voir /tmp/porte-produit-libre.log)
  ✅ restitution v0 : surface exacte (miroir affiché)
  ✅ restitution v1 : forme canonique exacte, miroir strict distinct
  ✅ restitution v2 : rôles lisibles, rendu relu, contrôle détecté
  ❌ restitution v0/v1 en échec (voir /tmp/porte-produit-restitution.log)
  ❌ restitution v2 en échec (voir /tmp/porte-produit-restitution-v2.log)
  ✅ schéma v2 : Ran 9 tests
  ✅ refus : JSON avec refus, code 3
  ❌ exemples de la doc en écart (voir /tmp/porte-produit-exemples.log)
  ❌ autotest en échec (voir /tmp/porte-produit-autotest.log)
❌ porte produit rouge
[code=1]
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-check2 && git log --oneline -2; echo \"--- demarrage §1 actuel ---\"; sed -n '14,36p' docs/produit/demarrage.md; echo \"--- status ---\"; git status --porcelain | head", "description": "Check if quickstart was modified and committed"}`

  ```
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
4cd052217 DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)
--- demarrage §1 actuel ---
## 1. Cloner

```bash
git clone --recurse-submodules https://github.com/stephanedenis/drave.git
cd drave
```

> **Les sous-modules.** `tools/structures` (les données de S) et `tools/docwatch` sont des
> sous-modules ; sur cette machine leurs URLs sont **locales** (`/home/stephane/...`) et Git
> refuse le transport `file` par défaut : ajoutez `-c protocol.file.allow=always` à la commande
> (`git -c protocol.file.allow=always clone --recurse-submodules …`), ou lancez
> `git -c protocol.file.allow=always submodule update --init` après le clone. Le produit
> (`analyser`, `evaluer`, `restituer`) fonctionne **sans** eux ; seules les pages de S en ont
> besoin.

```text
Cloning into 'drave'...
```

Le clone ne télécharge **pas** les sous-modules : `tools/docwatch` et `tools/structures`
restent absents. Le CLI fonctionne sans eux ; l'écart que cela produit est dit au § 3.

## 2. Installer
--- s
… [9 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des échecs de la porte produit

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"=== tests (3 failures) ===\"; grep -A12 \"FAIL:\" /tmp/porte-produit-tests.log | head -40; echo \"=== libre ===\"; tail -15 /tmp/porte-produit-libre.log; echo \"=== exemples ===\"; tail -20 /tmp/porte-produit-exemples.log", "description": "Inspect fa … [20 caractères tronqués]`

  ```
=== tests (3 failures) ===
FAIL: test_roles_normalises_et_filtre_predicat (__main__.TestContratJSON.test_roles_normalises_et_filtre_predicat)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/tmp/drave-clone-check2/tools/tests/test_produit.py", line 249, in test_roles_normalises_et_filtre_predicat
    self.assertTrue(predicats)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^
AssertionError: [] is not true

======================================================================
FAIL: test_alternative_etiquette_les_chevauchements (__main__.TestPartition.test_alternative_etiquette_les_chevauchements)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/tmp/drave-clone-check2/tools/tests/test_produit.py", line 311, in test_alternative_etiquette_les_chevauchements
    self.assertTrue(any("alternative" in (e.get("meta") or {}) for e in segs))
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: False is not true

======================================================================
FAIL: test_analyser_francais (__main__.TestProduit.test_a
… [2259 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction et calibrage du rapport final (≤ 400 mots)

- **bash** `{"command": "cd /tmp && python3 - <<'EOF'\nt = \"\"\"Où en est le projet : moteur mature (A1–A8), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 238/239 avec tools/structures), natif en cours (N2), 94 portes dont 91 vertes (2 rouges tolérées + sessions de circonstance). Sur ce clone, revu … [2184 caractères tronqués]`

  ```
390 mots
  ```

### 🤖 Assistant

⏵ Vérification finale des compteurs et envoi au parent

- **bash** `{"command": "cd /tmp/drave-clone-check2 && echo \"❌ sortie porte-produit: $(grep -c '❌' /tmp/porte-produit-autotest.log 2>/dev/null) (autotest)\"; echo \"lignes de contrôle lues: 18\"; git status --porcelain | wc -l", "description": "Confirm failure count and clean tree"}`

  ```
❌ sortie porte-produit: 26 (autotest)
lignes de contrôle lues: 18
0
  ```

### 🤖 Assistant

⏵ Envoi du rapport au parent et réponse finale

- **bash** `{"command": "cd /tmp && python3 - <<'EOF'\nt = \"\"\"Où en est le projet (25/11, nuit close) : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec tools/structures), natif en cours (N2), 94 portes, 91 vertes (2 rouges tolérées, sess … [2184 caractères tronqués]`

  ```
393 mots
  ```

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "Parcours réel effectué dans /tmp/drave-clone-check2 (lecture seule, arbre resté propre, commit 1628118ff).\n\nOù en est le projet (25/11, nuit close) : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %,  … [2219 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Rapport final du parcours dans le clone

**Où en est le projet (25/11, nuit close)** : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec `tools/structures`), natif en cours (N2), 94 portes, 91 vertes (2 rouges tolérées, `sessions` de circonstance). Sur ce clone : `revue_documentation.py`, `porte-tableaux.sh` (2028 fichiers, 5372 liens), `verifie_backlog.py`, `analyser` et `evaluer` sortent 0.

**Première tâche non bloquée** : **A6.2 — le flux** (P0, partiel, non réclamée, fiche `A6.2-moe-local.md`, « Bloqué par : aucun »). `verifie_backlog.py` : « frontière (3) : A6.2, N2, N4 » ; la roadmap la met en tête.

**Contribuer** : `bash tools/installe_hooks.sh` (pre-commit versionné : un fait sans ligne d'état est refusé, journal archivé), lire `AGENTS.md` + `en-cours` + un doc de tâche, vérifier avec `revue_documentation.py`, `porte-tableaux.sh`, `taille_documents.py`, `verifie_en_cours.py`, puis `git add` explicite fichier par fichier ; `en-cours` ≤ 2 000 mots, roadmap à jour.

**Sans sous-module** : les 5 commandes passent (code 0), mais le produit se dégrade (`rôle=objet` au lieu de `rôle=agent` ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, `porte-produit.sh` échoue : **6 contrôles rouges sur 18** (tests `rôle=agent`, `alternative`, exemples de doc).

**Contradictions** :
1. N2 : roadmap « **clos** : N2 (la fenêtre) » vs `backlog/index.md` « N2 … en cours » et frontière N2.
2. README : « porte-produit.sh (10 contrôles, ~2 min) » ; le script en exécute **18**, prend ~4-5 min et sort rouge ici.
3. README : « toutes les portes (~1 h) » vs `REPRISE.md` « la passe dure des heures (≈5 h) ».
4. `demarrage.md` §1 : commande `git clone --recurse-submodules` puis « Le clone ne télécharge **pas** les sous-modules » ; et « leurs URLs sont locales » alors que `.gitmodules` donne docwatch en https GitHub.
5. `en-cours.md` « Mis à jour : 2026-11-25, 13 h 15 » vs dernier commit 22 h 32 ; « le clone public ne porte pas les docs du 25/11 » contredit le commit de tête « UN CLONE PUBLIC PASSE LA REVUE ».
6. README « attachement 238/239 (couverture 99,58 %) » vs exécution sans structures « exact 88.70 % · couverture 93.72 % » (écart expliqué seulement au §3 du quickstart).

**Note : 7/10.** Point restant : documenter le mode sans sous-module de `porte-produit.sh` (6 rouges attendues, 18 contrôles, ~4 min) — sinon le premier contributeur croit le dépôt cassé.

