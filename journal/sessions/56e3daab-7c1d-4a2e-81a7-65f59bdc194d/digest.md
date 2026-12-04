# Session DSH — relecture

- identifiant : `56e3daab-7c1d-4a2e-81a7-65f59bdc194d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-03 08:34:04
- agent : standard


## Tour 1

### 👤 Utilisateur

transforme ce dossier en repo git, avec remote public sur github. C'est un projet de font web avec ligatures spécialisées pour le français avec le principe un symbole, un son. Ainsi les lettres comme ph qui sonnent comme f, les "eau" sui sonne comme o, les an, en, eu, in, .. qui correspondent à un son simple sont liés.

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

⏵ Exploration du dossier Qtrinet pour comprendre le projet avant l'initialisation git

- **bash** `{"command": "pwd && ls -la", "description": "List current directory contents"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
total 212
drwxr-xr-x. 1 stephane stephane    786  3 déc 08:33 .
drwxr-xr-x. 1 stephane stephane   2622  1 déc 10:40 ..
-rw-r--r--. 1 stephane stephane  10037 26 nov 18:06 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 25 nov 13:16 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220  2 déc 07:35 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1312  1 déc 12:13 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------
… [1373 caractères tronqués]
  ```

- **bash** `{"command": "git rev-parse --show-toplevel 2>/dev/null; echo \"---\"; gh auth status 2>&1 | head -20; echo \"---\"; git config --global user.name; git config --global user.email", "description": "Check git status and GitHub CLI auth"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
---
github.com
  ✓ Logged in to github.com account stephanedenis (keyring)
  - Active account: true
  - Git operations protocol: ssh
  - Token: gho_************************************
  - Token scopes: 'gist', 'read:org', 'repo'
---
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Vérification de l'état git existant, des remotes et du contenu de `lig-fr`

- **bash** `{"command": "git remote -v; echo \"--- branches\"; git branch -a; echo \"--- log\"; git log --oneline -5 2>&1; echo \"--- status\"; git status --short | head -30; echo \"--- count\"; git status --short | wc -l; echo \"--- objects\"; du -sh .git; echo \"--- tracked\"; git ls-files | wc -l", "descript … [43 caractères tronqués]`

  ```
origin	git@github.com:stephanedenis/drave.git (fetch)
origin	git@github.com:stephanedenis/drave.git (push)
--- branches
  backup/pre-scrub-20261101-133055
  master
  s/close
* s/v7
  remotes/origin/HEAD -> origin/master
  remotes/origin/master
  remotes/origin/s/close
  remotes/origin/s/v7
--- log
f79662a9e N6.2c — le seuil Ł3 de rsn_atomes passe de 0,05 (valeur d'avant la mesure) à 0,01 (calibré) ; JSON régénéré, identités inchangées
b91813adc A5.4 — les 4 cartes deviennent programmables et le 40G arrive sur Hauru : priorités (bus matériel, M1, S4, noyaux V14), limites (licence Quartus, QSFP+ sans exemple, DDR3 9,7 Go/s) ; stratégies-fpga.md §11
f80a173b4 Dernier lot du 01/12 — les 9 grammaticalité du banc de nuit et la courbe PPL wikitext2 (16), les sessions des sous-agents (palier 1, porte, OCR) ; état à 899 fiches / 1 370 JSON
f74dd0422 journal — les sessions des sous-agents du 01/12 (RAG contenu, vérification, traductions, A6.2, livres) et l'index des sessions
779b898e7 reports/INDEX — 899 fiches (les 10 fiches du 01/12 : A6.2, palier 1, porte, livres, OCR, RAG contenu, vérification, traductions)
--- status
 M journal/README.md
 M journal/sessions/17ad3e92-53c8-42c1-a25b-38135
… [390 caractères tronqués]
  ```

- **bash** `{"command": "ls -la lig-fr; echo \"=== gitignore ===\"; cat .gitignore; echo \"=== gitmodules ===\"; cat .gitmodules; echo \"=== du ===\"; du -sh * .git 2>/dev/null | sort -h | tail -15", "description": "Inspect lig-fr, gitignore, sizes"}`

  ```
total 0
drwxr-xr-x. 1 stephane stephane   0  3 déc 08:33 .
drwxr-xr-x. 1 stephane stephane 786  3 déc 08:33 ..
=== gitignore ===
__pycache__/
*.pyc
.venv/
*.egg-info/
/build/
/dist/
reports/*.tmp
models/
data/
qtrinet-core/target/

# Traces de session : la copie brute reste sur disque (volumineuse, binaire),
# le digest markdown est versionné.
journal/sessions/*/session*.jsonl.zstd
journal/sessions/archive.log

# Outil de référence : la source est versionnée, le binaire se recompile
# (commande exacte dans tools/ref_logits.md).
tools/ref_logits
target/

# docwatch — SVG générés depuis les sources .puml/.mmd (docwatch les produit)
docs/**/*.puml.svg
docs/**/*.mmd.svg

# Campagnes GPU : points de contrôle et journaux de run (hors dépôt, archivés à part)
work/
=== gitmodules ===
[submodule "tools/docwatch"]
	path = tools/docwatch
	url = https://github.com/stephanedenis/docwatch.git
[submodule "tools/structures"]
	path = tools/structures
	url = /home/stephane/Data13TB/stephane/GitHub/drave-structures
=== du ===
36K	__pycache__
64K	bench
136K	src
356K	sprints
2,0M	dist
4,8M	docs
7,1M	build
42M	reports
117M	tools
119M	.git
523M	journal
714M	drave-core
2,5G	models
137G	data
194G	work
  ```

### 🤖 Assistant

⏵ Recherche d'un projet de fonte existant (fonts, ligatures, .fea) sur le disque

- **bash** `{"command": "head -40 README.md; echo \"=== pyproject ===\"; head -20 pyproject.toml", "description": "Read README and pyproject headers"}`

  ```
# Drave

> **Ce que ce document est.** La vitrine publique de Drave : la vision, les cinq axes, les deux
> étages, six résultats et l'état du dépôt. Les chiffres sont cités comme état ; les fiches sont
> dans [`reports/`](reports/). **Chargement :** T1 — ce résumé, puis la section utile.

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Un moteur qui traite les
activations d'un réseau de neurones comme des **faits** — « le neurone 2 539 de la couche 23 a valu 27,8 » — et non
comme des cases dans une matrice. Le coût du calcul devient proportionnel à l'**activité**, pas à la taille du
modèle ; le modèle devient **décomposable**, **répartissable** sur du matériel divers, et **observable** — on peut le
tracer, le rejouer, le comparer.

*« Stream of logs » : le flux des listes. Et « la drave » — ces billots qu'on confiait à la rivière au printemps,
qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que fait le moteur : il ne lit pas des matrices, il
conduit un flux.*

## Essayez — le premier produit

Le bloc linguistique s'utilise **aujourd'hui**, hors ligne, sur un CPU, sans modèle ni réseau :

```bash
python3 tools/drave.py analyse
… [2096 caractères tronqués]
  ```

- **bash** `{"command": "ls -la /home/stephane/Data13TB/stephane/GitHub/ | head -60", "description": "List sibling GitHub projects"}`

  ```
total 28
drwxr-xr-x. 1 stephane stephane  2622  1 déc 10:40 .
drwxr-xr-x. 1 stephane stephane  2454 31 oct 16:57 ..
drwxr-xr-x. 1 stephane stephane    80 31 jui 13:15 915-SPO (1).com
drwxr-xr-x. 1 stephane stephane   228 22 fév  2026 915-SPO.com
drwxr-xr-x. 1 stephane stephane   260  7 jun  2024 915-SPO.com-2
drwxr-xr-x. 1 stephane stephane    62  6 jun  2024 Ai_Docs
drwxr-xr-x. 1 stephane stephane    80  6 jun  2024 arduino-i2c-scanner
drwxr-xr-x. 1 stephane stephane   994  6 jun  2024 Arduino-IRremote
drwxr-xr-x. 1 stephane stephane    74  6 jun  2024 ArduinoNunchuk
drwxr-xr-x. 1 stephane stephane   724  2 déc 15:45 Biblio
drwxr-xr-x. 1 stephane stephane   404  6 jun  2024 Biblio-2
drwxr-xr-x. 1 stephane stephane   262  6 jun  2024 blue-pill-quickstart
drwxr-xr-x. 1 stephane stephane   248 11 mar  2026 bohemian-lab
-rwx--x--x. 1 stephane stephane  2421 18 oct 17:06 consolider_panini_research.sh
drwxr-xr-x. 1 stephane stephane   186  1 nov 16:42 contcal
drwxr-xr-x. 1 stephane stephane  1200 27 jan  2026 copilotage
drwxr-xr-x. 1 stephane stephane   248 27 jan  2026 copilotage-shared
drwxr-xr-x. 1 stephane stephane   408 16 mar  2026 DeDRM_tools
drwxr-xr-x. 1 stephane stephane   566
… [2797 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de traces d'un projet de fonte (ligatures, .fea, .ufo) ailleurs sur le disque

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && ls -d *[Ff]ont* *[Ll]ig* *[Tt]ypo* *[Qq]tr* 2>/dev/null; echo \"--- grep names\"; ls | grep -iE 'font|ligat|typog|qtrinet'", "description": "Look for font-related project folders"}`

  ```
Qtrinet
--- grep names
Qtrinet
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && timeout 60 find . -maxdepth 3 \\( -name '*.fea' -o -name '*.ufo' -o -name '*.glyphs' -o -name '*.designspace' -o -name '*.woff2' -o -name '*.ttf' -o -name '*.otf' \\) 2>/dev/null | head -30", "description": "Search for font source files"}`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Vérification des outils typographiques et de l'accès réseau avant de concevoir la fonte

- **bash** `{"command": "date; echo \"--- fonts\"; fc-list 2>/dev/null | head -5; echo \"--- dejavu\"; ls /usr/share/fonts/truetype/dejavu/ 2>/dev/null; echo \"--- python\"; python3 -c \"import fontTools; print('fontTools', fontTools.version)\" 2>&1; python3 -c \"import brotli; print('brotli ok')\" 2>&1; python … [141 caractères tronqués]`

  ```
jeu 03 déc 2026 08:38:16 EST
--- fonts
/usr/share/fonts/truetype/Roboto-Light.ttf: Roboto,Roboto Light:style=Light,Regular
/usr/share/fonts/truetype/OfficeCodeProD-BoldItalic.ttf: Office Code Pro D,Office Code Pro D Bold Italic:style=Bold Italic,Regular
/usr/share/fonts/truetype/Roboto-BoldItalic.ttf: Roboto:style=Bold Italic
/usr/share/fonts/truetype/Z003-MediumItalic.otf: Z003:style=Medium Italic
/usr/share/fonts/Adwaita/AdwaitaSans-Regular.ttf: Adwaita Sans:style=Bold
--- dejavu
--- python
fontTools 4.68.0
brotli ok
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import uharfbuzz; print('uharfbuzz ok')
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'uharfbuzz'
which: no hb-shape in (/home/stephane/IA/outils:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/IA/outils:/home/stephane/.local/share/../bin:/home/stephane/.cargo/bin:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/.local/bin:/usr/local/bin:/usr/bin:/bin:/home/stephane/.dotnet/tools:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin)
/usr/bin/pyftsubset
[exit code: 1]
  ```

- **bash** `{"command": "timeout 15 curl -sI https://github.com | head -3; echo \"---gh api\"; timeout 15 gh api user --jq .login 2>&1 | head -3; echo \"---google\"; timeout 15 curl -sI https://fonts.googleapis.com/css2?family=Inter | head -3", "description": "Check network and GitHub API access"}`

  ```
HTTP/2 200 
date: Thu, 03 Dec 2026 13:38:08 GMT
content-type: text/html; charset=utf-8
---gh api
stephanedenis
---google
HTTP/2 200 
content-type: text/css; charset=utf-8
vary: Sec-Fetch-Dest, Sec-Fetch-Mode, Sec-Fetch-Site
  ```

### 🤖 Assistant

⏵ Deux points strucutrants à confirmer avant de créer le dépôt public

- **ask_user_question** `{"questions": [{"id": "emplacement", "header": "Emplacement", "question": "Le dossier Qtrinet contient déjà le dépôt Drave (340 Go, remote drave.git). Où créer le projet de fonte ?", "options": [{"label": "Dans lig-fr/ (recommandé)", "description": "Sous-dossier autonome, Drave reste intact ; git in … [1175 caractères tronqués]`

  ```
{"answers":[{"id":"emplacement","selected":["Nouveau dossier frère GitHub/lig-fr"]},{"id":"rendu","selected":["Ligature graphique"]},{"id":"nom","selected":["lig-fr (recommandé)"]}]}
  ```

### 🤖 Assistant

⏵ Choix acté : dossier frère `GitHub/lig-fr`, ligatures graphiques, dépôt `lig-fr`. Je prépare l'atelier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && ls -d lig-fr 2>/dev/null; timeout 20 curl -s \"https://api.github.com/repos/stephanedenis/lig-fr\" | head -5; echo \"--- pillow\"; python3 -c \"import PIL; from PIL import ImageFont; print('Pillow', PIL.__version__)\" 2>&1; echo \"--- skia\" … [199 caractères tronqués]`

  ```
{
  "message": "Not Found",
  "documentation_url": "https://docs.github.com/rest/repos/repos#get-a-repository",
  "status": "404"
}
--- pillow
Pillow 13.0.0
--- skia
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pathops; print('pathops ok')
    ^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pathops'
--- venv
venv-ok
  ```

- **bash** `{"command": "mkdir -p /tmp/ligfr-base && cd /tmp/ligfr-base && timeout 90 curl -sL -o Inter-var.ttf \"https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf\" && ls -la Inter-var.ttf && python3 -c \"\nfrom fontTools.ttLib import TTFont\nf=TTFont('Inter-var.ttf')\nprint('upm', f[ … [394 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 876576  3 déc 08:39 Inter-var.ttf
upm 2048
missing []
axes [('opsz', 14.0, 14.0, 32.0), ('wght', 100.0, 400.0, 900.0)]
  ```

### 🤖 Assistant

⏵ Installation de l'atelier : dossier, venv de test (HarfBuzz), police de base Inter

- **bash** `{"command": "python3 -c \"from PIL import features; print('raqm', features.check('raqm')); print('freetype', features.version('freetype2'))\"; echo \"--- svg\"; python3 -c \"import cairosvg; print('cairosvg ok')\" 2>&1 | tail -1", "description": "Check Raqm shaping in Pillow"}`

  ```
raqm False
freetype 2.15.0
--- svg
ModuleNotFoundError: No module named 'cairosvg'
  ```

- **bash** `{"command": "mkdir -p /home/stephane/Data13TB/stephane/GitHub/lig-fr/{assets,src,tools,demo,tests,docs,dist} && cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 -m venv .venv && .venv/bin/pip -q install uharfbuzz fonttools brotli pillow 2>&1 | tail -3; .venv/bin/python -c \"import uharfb … [161 caractères tronqués]`

  ```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip
hb 0.57.0
  ```

### 🤖 Assistant

⏵ Prototype de fusion graphique des lettres, avec rendu PNG pour contrôle visuel

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cp /tmp/ligfr-base/Inter-var.ttf assets/Inter-var.ttf && .venv/bin/pip -q install freetype-py 2>&1 | tail -1; .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFon … [414 caractères tronqués]`

  ```
[notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip
p p (1254, 158)
h h (1211, 158)
a a (1150, 90)
e e (1194, 104)
u u (1211, 158)
c c (1170, 104)
g g (1256, 104)
o o (1228, 104)
n n (1210, 158)
m m (1794, 158)
glyphs 2933
xHeight 1118 cap 1490
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/proto.py <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\nfrom fontTools.feaLib.builder import ad … [1715 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/tmp/proto.py", line 51, in <module>
    addOpenTypeFeaturesFromString(f, fea)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 93, in addOpenTypeFeaturesFromString
    addOpenTypeFeatures(font, featurefile, tables=tables, debug=debug)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 68, in addOpenTypeFeatures
    builder.build(tables=tables, debug=debug)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 189, in build
    self.parseTree = Parser(self.file, self.glyphMap).parse()
                     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 133, in parse
    raise FeatureLibError(
    ...<3 lines>...
    )
fontTools.feaLib.
… [202 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\nimport re\np='/tmp/proto.py'\ns=open(p).read()\ns=s.replace(\"    glyf[name] = g\\n\", \"    glyf[name] = g\\n    f.setGlyphOrder(f.getGlyphOrder() + [name])\\n\")\nopen(p,'w').write(s)\nPY\n.venv/bin/python /tmp/pro … [63 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/tmp/proto.py", line 53, in <module>
    f.save('/tmp/proto.ttf')
    ~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py", line 382, in save
    writer_reordersTables = self._save(tmp)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py", line 437, in _save
    self._writeTable(tag, writer, done, tableCache)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py", line 1318, in _writeTable
    self._writeTable(masterTable, writer, done, tableCache)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py", line 1322, in _writeTable
    tabledata = self.getTableData(tag)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py", line 1344, in getTableData
    return self.tables[tag].co
… [754 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"def setGlyphOrder\" -A 12 .venv/lib64/python3.13/site-packages/fontTools/ttLib/ttFont.py; grep -n \"glyphOrder\" .venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/_g_l_y_f.py | head -20", "description": "Inspect gl … [20 caractères tronqués]`

  ```
1100:    def setGlyphOrder(self, glyphOrder: list[str]) -> None:
1101-        """Set the glyph order
1102-
1103-        Args:
1104-                glyphOrder ([str]): List of glyph names in order.
1105-        """
1106-        self.glyphOrder = glyphOrder
1107-        if hasattr(self, "_reverseGlyphOrderDict"):
1108-            del self._reverseGlyphOrderDict
1109-        for tag in ("GLYF", "glyf"):
1110-            if self.isLoaded(tag):
1111-                self[tag].setGlyphOrder(glyphOrder)
1112-
112:        self.glyphOrder = glyphOrder = ttFont.getGlyphOrder()
116:                glyphName = glyphOrder[i]
146:        if not hasattr(self, "glyphOrder"):
147:            self.glyphOrder = ttFont.getGlyphOrder()
155:        for glyphName in self.glyphOrder:
277:        if not hasattr(self, "glyphOrder"):
278:            self.glyphOrder = ttFont.getGlyphOrder()
293:    def setGlyphOrder(self, glyphOrder):
297:                glyphOrder ([str]): List of glyph names in order.
299:        self.glyphOrder = glyphOrder
307:        return self.glyphOrder[glyphID]
311:        for glyphID, glyphName in enumerate(self.glyphOrder):
319:        glyphOrder = self.glyphOrder
321:        if id 
… [424 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nf = TTFont('assets/Inter-var.ttf'); instantiateVariableFont(f, {'wght':400,'opsz':14}, inplace=True)\ng=f[' … [121 caractères tronqués]`

  ```
2933 2933 2933
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\nf = TTFont('assets/Inter-var.ttf'); inst … [570 caractères tronqués]`

  ```
before 2933 2933 2933 True
mid 2935 2934 2934
after 2935 2934 2935
last ['koronisaccentleft.cn', 'test.liga', 'test.liga'] ['koronisaccentleft.cn', 'test.liga', 'test.liga']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i '/f.setGlyphOrder(f.getGlyphOrder() + \\[name\\])/d' /tmp/proto.py && .venv/bin/python /tmp/proto.py && ls -la /tmp/proto.ttf", "description": "Rebuild prototype without manual glyph order"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/tmp/proto.py", line 51, in <module>
    addOpenTypeFeaturesFromString(f, fea)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 93, in addOpenTypeFeaturesFromString
    addOpenTypeFeatures(font, featurefile, tables=tables, debug=debug)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 68, in addOpenTypeFeatures
    builder.build(tables=tables, debug=debug)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 189, in build
    self.parseTree = Parser(self.file, self.glyphMap).parse()
                     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 133, in parse
    raise FeatureLibError(
    ...<3 lines>...
    )
fontTools.feaLib.
… [202 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/proto.py'; s=open(p).read()\ns=s.replace(\"fea = '''\", \"f.setGlyphOrder(list(f.getGlyphOrder()))\\nfea = '''\")\nopen(p,'w').write(s)\nPY\n.venv/bin/python /tmp/proto.py && ls -la /tmp/proto.ttf", "descript … [49 caractères tronqués]`

  ```
saved
-rw-r--r--. 1 stephane stephane 222896  3 déc 08:41 /tmp/proto.ttf
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/render.py <<'PY'\nimport sys\nimport uharfbuzz as hb\nimport freetype\nfrom PIL import Image, ImageDraw\n\ndef shape(path, text, on=True):\n    blob = hb.Blob.from_file_path(path)\n    face = hb.Face(blob)\n    font = hb.Fo … [1523 caractères tronqués]`

  ```
/tmp/preview1.png gids: [2933, 507, 852, 614]
  ```

- **read_image** `{"file_path": "/tmp/preview1.png"}`

  ```
Error: cannot read "/tmp/preview1.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```

### 🤖 Assistant

⏵ Pas d'accès visuel direct : je vérifie les modèles disponibles et je prépare un rendu ASCII de contrôle

- **list_subagent_models** `{}`

  ```
hauru-local — Hauru local (llama.cpp)
hauru-vision — Hauru vision (Qwen2.5-VL 7B)
deepseek-official — DeepSeek
  ```

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/models 2>/dev/null | head; ls /home/stephane/Data13TB/stephane/GitHub/Qtrinet/models 2>/dev/null | head; find /home/stephane -maxdepth 4 -iname '*vl*' -o -maxdepth 4 -iname '*vision*' 2>/dev/null | head", "description": "Look for local vision models"}`

  ```
Qwen2.5-0.5B-Q4_0.gguf
Qwen2.5-0.5B-Q8_0.gguf
vision
/home/stephane/.ServiceHub/logs/108DCF4A-Microsoft.VisualStudio.ProjectSystem.ProjectTreeProvider (0.1)-RemoteServiceBroker-383286-vlojmcwy-1.log
/home/stephane/.ServiceHub/logs/1D0E0880-AssemblyLoadContext-Microsoft.VisualStudio.Code.ServiceHost-21DD6A-784444-w3vldtke-1.log
/home/stephane/.ServiceHub/logs/1D0E0880-Microsoft.VisualStudio.TestWindow.VSCode.ProjectSystemProvider.Service (0.1)-RemoteServiceBroker-783722-obe4vlsd-1.log
/home/stephane/.ServiceHub/logs/350EB055-Microsoft.VisualStudio.CsDKTestWindow.Service-571464-nvlknih2-1.log
/home/stephane/.ServiceHub/logs/4254DE50-Microsoft.VisualStudio.Code.ServiceHost-291855-cqaypgvl-1.log
/home/stephane/.ServiceHub/logs/49541B4D-Microsoft.VisualStudio.CpsProjectIconSourceService-584929-kwjrozvl-1.log
/home/stephane/.ServiceHub/logs/51B9EF06-Microsoft.VisualStudio.Code.ServiceHost-544825-544097-avlpp2uh-1.log
/home/stephane/.ServiceHub/logs/6E574ABE-Microsoft.VisualStudio.ProjectSystem.ProjectTreeProvider-250948-5xclqnvl-1.log
/home/stephane/.ServiceHub/logs/80BCD7F6-Microsoft.VisualStudio.TestWindow.VSCode.ProjectSystemProvider.Service-222865-fkrvluiw-1.log
/home/stephane/.Servi
… [53 caractères tronqués]
  ```

- **list_subagent_models** `{"provider": "hauru-vision"}`

  ```
hauru-vision/Qwen2.5-VL-7B-Instruct-Q4_K_M.gguf — Qwen2.5-VL 7B (vision locale)
  ```

### 🤖 Assistant

⏵ Génération d'un aperçu ASCII pour juger la fusion, et test d'un sous-agent vision local

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/ascii.py <<'PY'\nimport uharfbuzz as hb, freetype\nfrom PIL import Image\n\ndef shape(path, text, on=True):\n    blob = hb.Blob.from_file_path(path); face = hb.Face(blob); font = hb.Font(face)\n    buf = hb.Buffer(); buf.ad … [1743 caractères tronqués]`

  ```
==================== phare ON
--.                                                 -                          ..                 .-
==================== phare OFF
-                           :.                         .:                        .                .-
==================== beau ON
#::.                                                                                      :: .:.:  .
%..*.                                                                                   .#--*=-+@  #
#::+                                                                                     *--+*-+%-:#
==================== beau OFF
=:                                --                               -:                             .-
  ```

- **subagent** `{"description": "Vision check of font render", "prompt": "Tu es un contrôleur visuel. Lis l'image /tmp/preview1.png avec l'outil read_image (fichier PNG, 4 lignes de texte : « phare » avec ligature, « phare » sans, « beau » avec, « beau » sans). Décris ce que tu vois précisément, ligne par ligne : l … [413 caractères tronqués]`

  ```
started subagent 556cdd10-8f6d-4462-acaf-636864046e67
  ```

### 🤖 Assistant

⏵ Correction du rendu (pitch des bitmaps FreeType) puis nouvel aperçu ASCII

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/renderlib.py <<'PY'\nimport uharfbuzz as hb, freetype\nfrom PIL import Image\n\ndef shape(path, text, on=True, features=None):\n    blob = hb.Blob.from_file_path(path); face = hb.Face(blob); font = hb.Font(face)\n    buf =  … [2806 caractères tronqués]`

  ```
============ phare ON composantes: 4
--.                                           .-                        .               .-
============ phare OFF composantes: 5
-                        :.                       -                      .               -
============ beau ON composantes: 2
#.::                                                                            -:::::=. -
#.-+                                                                            *-=*=-@=.#
============ beau OFF composantes: 4
=.                             -.                           ::                          .-
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/renderlib.py'; s=open(p).read()\ns=s.replace(\"            img.paste(0, (px, py, px+bm.width, py+bm.rows), g)\", \"            img.paste(0, (px, py, px+bm.width, py+bm.rows), g.point(lambda v: 255-v))\")\nope … [473 caractères tronqués]`

  ```
============ phare ON composantes: 10
*#:                                           .:                        :                -
============ phare OFF composantes: 11
+.                       -:                       -                      :               -
============ beau ON composantes: 7
:%#+                                                                            :-::-- =*:
:%*:                                                                            -**-+*.+%-
============ beau OFF composantes: 12
*-                             =.                           -:                          .+
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport freetype\nfrom PIL import Image\nface = freetype.Face('/tmp/proto.ttf'); face.set_pixel_sizes(0,120)\nface.load_char('p', freetype.FT_LOAD_RENDER | freetype.FT_LOAD_NO_HINTING)\ng = face.glyph; bm = g … [661 caractères tronqués]`

  ```
w,h,pitch,len,num_grays,mode 59 92 59 5428 256 2
first bytes b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00' unique [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]
bbox (0, 0, 59, 92) minmax (0, 255)
###################    #################
       ######                ###########
       ###                      ########
       ##                         ######
             #############          ####
           ##################        ###
         #####################        ##
         ######################        #
        ########################       #
        ########################       #
       #########################        
       #########################        
       #########################        
        ########################       #
        ########################       #
         ######################        #
          ####################        ##
           ##################        ###
             #############          ####
       ##                         ######
       ###                      ########
       ######                 ##########
       ############    #################
       ##############################
… [249 caractères tronqués]
  ```

### 👤 Utilisateur

Background subagent 556cdd10-8f6d-4462-acaf-636864046e67 failed before it finished.
It left no closing message.

### 🤖 Assistant

⏵ Le sous-agent vision a échoué ; je corrige le masque de rendu et continue en ASCII

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/renderlib.py'; s=open(p).read()\ns=s.replace(\"g.point(lambda v: 255-v)\", \"g\")\nopen(p,'w').write(s)\nPY\n.venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, asc … [355 caractères tronqués]`

  ```
============ phare ON composantes: 4
 ..                                  .                               .                    
============ phare OFF composantes: 5
 .                                      .                             .                   
============ beau ON composantes: 2
                                                                                          
 :                         .--.                                                           
============ beau OFF composantes: 4
 .                      .                     .                    .
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster\nimg = raster('/tmp/proto.ttf','phare',True,size=120)\nprint(img.size, img.getextrema(), img.getbbox())\ninv = img.point(lambda v:255-v)\np … [604 caractères tronqués]`

  ```
(5328, 216) (0, 255) (0, 0, 5328, 216)
inv bbox (49, 86, 4159, 199)
0 0
10 0
20 0
30 0
40 0
50 0
60 0
70 0
80 0
90 11
100 11
110 147
120 132
130 85
140 152
150 83
160 112
170 149
180 11
190 11
200 0
210 0
(5328, 216) L
 +                                                                                        
 +
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/renderlib.py'; s=open(p).read()\ns=s.replace(\"def raster(path, text, on=True, size=120, margin=40):\\n    face = freetype.Face(path); face.set_pixel_sizes(0, size)\",\n\"def raster(path, text, on=True, size= … [1160 caractères tronqués]`

  ```
============ phare ON composantes: 4 taille (387, 216)
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                        %@=                                                               
                        @@=                                                               
           :=- .=+*+=.  %@= -=++=:        .-++++-.   
… [7992 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test des règles contextuelles (nasales) et du match le plus long avec HarfBuzz

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/ctx.py <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\nfrom fontTools.feaLib.builder import addO … [1732 caractères tronqués]`

  ```
A an ['a_n.liga']
A ane ['a_n.liga', 'e']
A année ['a_n.liga', 'n', 'eacute', 'e']
A banane ['b', 'a_n.liga', 'a_n.liga', 'e']
A animal ['a_n.liga', 'i', 'm', 'a', 'l']
A grand ['g', 'r', 'a_n.liga', 'd']
A beau ['b', 'e_a_u.liga']
A au ['a_u.liga']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/ctx2.py <<'PY'\nexec(open('/tmp/ctx.py').read().split(\"feaA = \")[0])\nfeaB = '''\nlanguagesystem DFLT dflt; languagesystem latn dflt;\nfeature liga {\n  sub a n by a_n.liga;\n  ignore sub a' n [a e i o u y];\n  ignore sub … [259 caractères tronqués]`

  ```
B an ['a_n.liga']
B ane ['a_n.liga', 'e']
B année ['a_n.liga', 'n', 'eacute', 'e']
B banane ['b', 'a_n.liga', 'a_n.liga', 'e']
B animal ['a_n.liga', 'i', 'm', 'a', 'l']
B grand ['g', 'r', 'a_n.liga', 'd']
B bonne ['b', 'o', 'n', 'n', 'e']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('/tmp/ctxB.ttf')\ng=f['GSUB'].table\nfor i,l in enumerate(g.LookupList.Lookup):\n    st=l.SubTable[0]\n    print(i, 'type', l.LookupType, type(st).__name__, 'flag … [492 caractères tronqués]`

  ```
0 type 4 LigatureSubst flag 0
1 type 6 ChainContextSubst flag 0
[<fontTools.ttLib.tables.otTables.FeatureRecord object at 0x7fe8fe9caba0>]
liga [0, 1]
  ```

### 🤖 Assistant

⏵ Comprendre la sémantique exacte de `ignore sub` dans feaLib avant de bâtir les règles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"IgnoreSubst\\|ignore\" .venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py | head -30; echo ---; grep -rn \"class IgnoreSubst\" -A 30 .venv/lib64/python3.13/site-packages/fontTools/feaLib/ast.py | head -50", "de … [48 caractères tronqués]`

  ```
1100:            # like makeotf, warn and ignore the repeat: it adds nothing
---
891:class IgnoreSubstStatement(Statement):
892-    """An ``ignore sub`` statement, containing `one or more` contexts to ignore.
893-
894-    ``chainContexts`` should be a list of ``(prefix, glyphs, suffix)`` tuples,
895-    with each of ``prefix``, ``glyphs`` and ``suffix`` being
896-    `glyph-containing objects`_ ."""
897-
898-    def __init__(self, chainContexts, location=None):
899-        Statement.__init__(self, location)
900-        self.chainContexts = chainContexts
901-
902-    def build(self, builder):
903-        """Calls the builder object's ``add_chain_context_subst`` callback on
904-        each rule context."""
905-        for prefix, glyphs, suffix in self.chainContexts:
906-            prefix = [p.glyphSet() for p in prefix]
907-            glyphs = [g.glyphSet() for g in glyphs]
908-            suffix = [s.glyphSet() for s in suffix]
909-            builder.add_chain_context_subst(self.location, prefix, glyphs, suffix, [])
910-
911-    def asFea(self, indent=""):
912-        contexts = []
913-        for prefix, glyphs, suffix in self.chainContexts:
914-            res = ""
915-      
… [340 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation du blocage contextuel par glyphe dupliqué, puis inspection des features d'Inter

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('assets/Inter-var.ttf')\ng=f['GSUB'].table\nprint('features:', sorted(set(fr.FeatureTag for fr in g.FeatureList.FeatureRecord)))\nprint('scripts:', [(s.ScriptTag, … [245 caractères tronqués]`

  ```
features: ['aalt', 'calt', 'case', 'ccmp', 'cv01', 'cv02', 'cv03', 'cv04', 'cv05', 'cv06', 'cv07', 'cv08', 'cv09', 'cv10', 'cv11', 'cv12', 'cv13', 'cv14', 'dlig', 'dnom', 'frac', 'locl', 'numr', 'ordn', 'pnum', 'salt', 'sinf', 'ss01', 'ss02', 'ss03', 'ss04', 'ss05', 'ss06', 'ss07', 'ss08', 'subs', 'sups', 'tnum', 'zero']
scripts: [('DFLT', []), ('latn', ['CAT ', 'MOL ', 'ROM '])]
lookups 90
space glyph: space
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/block.py <<'PY'\nexec(open('/tmp/ctx.py').read().split(\"feaA = \")[0])\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph\nf = TTFont('assets/Inter-var.ttf'); instantiateVariableFont(f, {'wght':400,'opsz':14}, inplace=True … [2108 caractères tronqués]`

  ```
0 6
1 1
2 4
liga [0, 2]
an ['a_n.liga']
ane ['a', 'n.nonnasal', 'e']
année ['a', 'n.nonnasal', 'n', 'eacute', 'e']
animal ['a', 'n.nonnasal', 'i', 'm', 'a', 'l']
banane ['b', 'a', 'n.nonnasal', 'a', 'n.nonnasal', 'e']
grand ['g', 'r', 'a_n.liga', 'd']
bon ['b', 'o_n.liga']
bonne ['b', 'o', 'n.nonnasal', 'n', 'e']
bon ami ['b', 'o', 'n.nonnasal', 'space', 'a', 'm', 'i']
bon jour ['b', 'o_n.liga', 'space', 'j', 'o', 'u', 'r']
on ['o_n.liga']
onze ['o_n.liga', 'z', 'e']
  ```

### 🤖 Assistant

⏵ Écriture du moteur de fonte : table des 25 graphèmes, composition des ligatures, blocage des nasales

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && timeout 30 curl -sL -o assets/OFL.txt https://raw.githubusercontent.com/google/fonts/main/ofl/inter/OFL.txt && head -5 assets/OFL.txt && wc -l assets/OFL.txt; .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('as … [390 caractères tronqués]`

  ```
Copyright 2020 The Inter Project Authors (https://github.com/rsms/inter)

This Font Software is licensed under the SIL Open Font License, Version 1.1.
This license is copied below, and is also available with a FAQ at:
https://scripts.sil.org/OFL
93 assets/OFL.txt
0 'Copyright 2016 The Inter Project Authors (https://github.com/rsms/inter)'
1 'Inter'
2 'Regular'
3 '4.001;git-66647c0bb;RSMS;Inter-Regular-Regular'
4 'Inter Regular'
5 'Version 4.001;git-66647c0bb'
6 'Inter-Regular'
7 'Inter UI and Inter is a trademark of rsms.'
8 'rsms'
9 'Rasmus Andersson'
11 'https://rsms.me/'
12 'https://rsms.me/'
13 'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at: https://openfontlicense.org'
14 'https://openfontlicense.org'
0x153 oe
0x152 OE
0xe9 eacute
0xe8 egrave
0xe0 agrave
0xe2 acircumflex
0xe7 ccedilla
0x20 space
0xab guillemotleft
0xbb guillemotright
0x2019 quoteright
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && mkdir -p src/ligfr tests tools .github/workflows && ls", "description": "Create project directories"}`

  ```
assets
demo
dist
docs
src
tests
tools
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/table.py", "content": "\"\"\"La table des graphèmes français et des sons qu'ils notent.\n\nPrincipe du projet : **un symbole, un son**. Chaque graphème de plusieurs\nlettres qui note un son simple (``ph`` = /f/, ``eau`` = /o/, ` … [3535 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/table.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "\"\"\"Construction de la police Lig-FR à partir d'Inter.\n\nLe script :\n\n1. instancie la variable Inter à ``wght=400`` et ``opsz=14`` ;\n2. renomme la famille en ``Lig-FR`` (la police reste sous SIL OFL 1.1) ;\n3. crée les glyphes liés (``ph.liga``, ``eau.liga``…) par composition des\ … [9016 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "\"\"\"Lig-FR — police web française à ligatures « un symbole, un son ».\"\"\"\n\n__version__ = \"0.1.0\"\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/__init__.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/__init__.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"Point d'entrée : ``python3 tools/build.py``.\"\"\"\n\nfrom __future__ import annotations\n\nimport sys\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\nsys.path.insert(0, str(ROOT / \"src\"))\n\nfrom ligfr.build import main  # noqa:  … [130 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/tools/build.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py 2>&1 | tail -20", "description": "Run font build"}`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 2127, in parse_block_
    statements.append(self.parse_substitute_())
                      ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 886, in parse_substitute_
    ) = self.parse_glyph_pattern_(vertical=False)
        ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 441, in parse_glyph_pattern_
    gc = self.parse_glyphclass_(accept_glyphname=True)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 362, in parse_glyphclass_
    glyph = self.expect_glyph_()
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 2193, in expect_glyph_
    self.advance_lexer_()
    ~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/pa
… [451 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", "old_string": "#: Glyphes considérés comme des voyelles pour le blocage des nasales.\nVOWELS = (\n    \"a e i o u y à â ä é è ê ë î ï ô ö ù û ü ÿ œ æ\"\n)\n\n#: Toutes les lettres moins ``p`` et ``b`` : une consonne n … [1042 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py 2>&1 | tail -15", "description": "Rebuild with glyph-name classes"}`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 2127, in parse_block_
    statements.append(self.parse_substitute_())
                      ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 893, in parse_substitute_
    keyword = self.expect_keyword_("by")
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 2262, in expect_keyword_
    self.advance_lexer_()
    ~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/parser.py", line 2414, in advance_lexer_
    ) = next(self.lexer_)
        ~~~~^^^^^^^^^^^^^
  File "Lib/fontTools/feaLib/lexer.py", line 231, in fontTools.feaLib.lexer.IncludingLexer.__next__
  File "Lib/fontTools/feaLib/lexer.py", line 60, in fontTools.feaLib.lexer.Lexer.__next__
  File "Lib/fontTools/feaLib/lexer.py", line 163, in fontTools.feaLib.lexer.Lexer.next_
fontTools.feaLib.error.FeatureLibError: <features>:38:15: Unexpected character: 'œ'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nfrom ligfr.build import feature_text\nfor i,line in enumerate(feature_text().splitlines(),1):\n    print(f'{i:3} {line}')\nPY", "description": "Print generated FEA with line numbers"}`

  ```
1 languagesystem DFLT dflt;
  2 languagesystem latn dflt;
  3 
  4 # Empêche la ligature des nasales quand elles ne sont pas nasales :
  5 #   ane, animal, année, banane, bonne, bon ami  -> pas de ligature
  6 #   grand, enfant, onze, bon jour               -> ligature
  7 lookup BLOCK_NASAL {
  8   sub [a e i o u y agrave acircumflex adieresis eacute egrave ecircumflex edieresis icircumflex idieresis ocircumflex odieresis ugrave ucircumflex udieresis ydieresis oe ae] n' [a e i o u y agrave acircumflex adieresis eacute egrave ecircumflex edieresis icircumflex idieresis ocircumflex odieresis ugrave ucircumflex udieresis ydieresis oe ae n m] by n.nonnasal;
  9   sub [a e i o u y agrave acircumflex adieresis eacute egrave ecircumflex edieresis icircumflex idieresis ocircumflex odieresis ugrave ucircumflex udieresis ydieresis oe ae] n' space [a e i o u y agrave acircumflex adieresis eacute egrave ecircumflex edieresis icircumflex idieresis ocircumflex odieresis ugrave ucircumflex udieresis ydieresis oe ae] by n.nonnasal;
 10   sub [a e i o u y agrave acircumflex adieresis eacute egrave ecircumflex edieresis icircumflex idieresis ocircumflex odieresis ugrave ucircumflex udieresis ydiere
… [1054 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/table.py", "new_string": "@dataclass(frozen=True, slots=True)\nclass Ligature:\n    \"\"\"Un graphème lié et le son qu'il note.\"\"\"\n\n    grapheme: str\n    sequence: tuple[str, ...]  # noms de glyphes de la police de base\n  … [637 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/table.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('glyph_name = f\"{lig.grapheme}.liga\"', 'glyph_name = lig.glyph')\ns=s.replace('f\"  sub {\\' \\'.join(lig.sequence)} by {lig.grapheme}.liga;\"', 'f\"  sub {\\'  … [214 caractères tronqués]`

  ```
161:        glyph_name = lig.glyph
185:        f"  sub {' '.join(lig.sequence)} by {lig.glyph};"
dist/LigFR-Regular.ttf  (54 Kio)
dist/LigFR-Regular.woff2 (24 Kio)
742 glyphes, 25 ligatures
  ```

### 🤖 Assistant

⏵ Contrôle automatique : chaque ligature est-elle soudée, lisible, sans perdre ses contre-formes ?

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/qa.py <<'PY'\nimport sys\nsys.path.insert(0,'/tmp')\nfrom renderlib import shape, raster\nfrom ligfr.table import LIGATURES\nfrom fontTools.ttLib import TTFont\nfrom collections import deque\n\nPATH='dist/LigFR-Regular.ttf' … [2977 caractères tronqués]`

  ```
graphème glyphes                      compos trous  largeur   base  ratio
ph       ['ph.liga']                       1     1     2148   2465   0.87
ch       ['ch.liga']                       1     1     2068   2381   0.87
gn       ['gn.liga']                       1     1     2095   2466   0.85
qu       ['qu.liga']                       1     1     2094   2465   0.85
eau      ['eau.liga']                      1     2     2969   3555   0.84
au       ['au.liga']                       1     1     1990   2361   0.84
ai       ['ai.liga']                       2     1     1309   1646   0.80
ei       ['ei.liga']                       2     2     1411   1690   0.83
eu       ['eu.liga']                       1     2     2092   2405   0.87
œu       ['oeu.liga']                      1     3     2945   3258   0.90
ou       ['ou.liga']                       1     1     2122   2439   0.87
oi       ['oi.liga']                       2     1     1441   1724   0.84
an       ['an.liga']                       1     1     1989   2360   0.84
am       ['am.liga']                       1     1     2573   2944   0.87
en       ['en.liga']                       1     2     2091   2404   0.87
em       ['em.li
… [785 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf'); glyf=f['glyf']\nfor n in ['a','i','ai.li … [441 caractères tronqués]`

  ```
a xMin/xMax 90 992 adv (1150, 90) comps -
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
ai.liga xMin/xMax 90 1188 adv (1309, 90) comps [('a', 0), ('i', 813)]
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
n xMin/xMax 158 1052 adv (1210, 158) comps -
in.liga xMin/xMax 124 1214 adv (1372, 124) comps [('i', 0), ('n', 162)]
o xMin/xMax 104 1124 adv (1228, 104) comps -
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
========== ai
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                
… [6691 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les paires ai/in/oi ne se touchent pas : j'essaie un trait de liaison calé sur le contour des lettres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/barproto.py <<'PY'\nimport sys\nsys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f i … [3954 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/tmp/barproto.py", line 86, in <module>
    out=f'/tmp/bar_{label}.ttf'; build(out,overlap,bar)
                                 ~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/barproto.py", line 79, in build
    g=pen.glyph(); glyf[name]=g; g.recalcBounds(glyf); hmtx[name]=(offsets[-1]+hmtx[seq[-1]][0], g.xMin)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/pens/ttGlyphPen.py", line 146, in glyph
    components = self._buildComponents(componentFlags)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/pens/ttGlyphPen.py", line 104, in _buildComponents
    self._decompose(glyphName, transformation)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/pens/ttGlyphPen.py", line 62, in _decompose
    getattr(self.glyphSet[glyphName], self.drawMethod)(tpen)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
TypeError: Glyph.draw() missing 1 required positional argument: 'glyfTable'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/barproto.py'; s=open(p).read()\ns=s.replace(\"from fontTools.pens.ttGlyphPen import TTGlyphPen\", \"from fontTools.pens.ttGlyphPen import TTGlyphPen\\nfrom fontTools.pens.recordingPen import DecomposingRecord … [1332 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/tmp/barproto.py", line 89, in <module>
    out=f'/tmp/bar_{label}.ttf'; build(out,overlap,bar)
                                 ~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/barproto.py", line 55, in build
    rec=DecomposingRecordingPen(glyf); glyf[b].draw(rec, glyf)
                                       ~~~~~~~~~~~~^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/_g_l_y_f.py", line 1598, in draw
    pen.addComponent(glyphName, transform)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/pens/basePen.py", line 263, in addComponent
    glyph.draw(pen)
    ~~~~~~~~~~^^^^^
TypeError: Glyph.draw() missing 1 required positional argument: 'glyfTable'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/barproto.py'; s=open(p).read()\ns=s.replace(\"        pen=TTGlyphPen(glyf)\", \"        pen=TTGlyphPen(None); gset=f.getGlyphSet()\")\ns=s.replace(\"rec=DecomposingRecordingPen(glyf); glyf[b].draw(rec, glyf)\ … [202 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/tmp/barproto.py", line 89, in <module>
    out=f'/tmp/bar_{label}.ttf'; build(out,overlap,bar)
                                 ~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/barproto.py", line 48, in build
    for name,(seq,_,__) in parts_def.items():
             ^^^^^^^^^^
ValueError: too many values to unpack (expected 3)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '44,52p' /tmp/barproto.py; python3 - <<'PY'\np='/tmp/barproto.py'; s=open(p).read()\ns=s.replace(\"    for name,(seq,_,__) in parts_def.items():\", \"    for name, val in parts_def.items():\\n        seq = val[0]\")\nopen(p,'w' … [133 caractères tronqués]`

  ```
return pts

def build(out, overlap, bar=True, target_frac=0.55):
    parts_def = {'ph.liga':(['p','h'],'p','h'), 'ai.liga':(['a','i'],'a','i'), 'in.liga':(['i','n'],'i','n'), 'eau.liga':(['e','a','u'],'e','a','u')}
    for name,(seq,_,__) in parts_def.items():
        offsets=[]; x=0
        for i,b in enumerate(seq):
            if i: x = x + (glyf[seq[i-1]].xMax - glyf[b].xMin) - overlap
            offsets.append(x)
############################## ov55
--- ph
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                                                                
                   
… [4804 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom PIL import Image\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster\nf=TTFont('dist/LigFR-Regular.ttf'); g=f['glyf']['ai.liga']\nprin … [647 caractères tronqués]`

  ```
comps [('a', 0, 0), ('i', 813, 0)] bbox 90 1188
a 2 90 992
i -1 124 375
dotlessi 1 158 338
uni0307 1 122 373
row 300 minmax None
row 400 minmax None
row 500 minmax None
row 600 minmax None
row 700 minmax (542, 574)
row 800 minmax (519, 598)
bbox (83, 698, 621, 1463) size (719, 1800)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster\nimg=raster('dist/LigFR-Regular.ttf','ai',True,size=1000)\npx=img.load(); W,H=img.size\ninv=img.point(lambda v:255-v); x0,y0 … [421 caractères tronqués]`

  ```
bbox 83 698 621 1463
918 [(207, 427), (514, 601)]
938 [(170, 461), (514, 601)]
958 [(145, 482), (514, 601)]
978 [(127, 280), (361, 497), (514, 601)]
998 [(114, 232), (403, 508), (514, 601)]
1018 [(103, 208), (421, 601)]
1038 [(135, 192), (430, 601)]
1178 [(142, 434), (436, 601)]
1198 [(118, 366), (436, 601)]
1218 [(102, 243), (436, 601)]
1238 [(93, 200), (436, 601)]
1258 [(87, 181), (436, 601)]
1278 [(84, 174), (434, 601)]
1298 [(84, 171), (428, 601)]
1318 [(85, 173), (418, 601)]
1338 [(89, 181), (403, 601)]
1358 [(95, 198), (379, 601)]
1378 [(104, 236), (337, 430), (438, 601)]
1398 [(118, 416), (438, 601)]
1418 [(137, 398), (438, 601)]
1438 [(166, 370), (438, 601)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/barproto.py'; s=open(p).read()\ns=s.replace(\"for overlap,bar,label in [(55,False,'ov55'),(30,True,'ov30+bar'),(30,False,'ov30')]:\", \"for overlap,bar,label in [(30,True,'ov30+bar')]:\")\ns=s.replace(\"      … [243 caractères tronqués]`

  ```
############################## ov30+bar
--- ph
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                          
… [8038 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison de recouvrements plus francs (90/140) pour souder les paires récalcitrantes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/ovtest.py <<'PY'\nimport sys; sys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nimport ligfr.build as B\nfrom renderlib import raster, ascii_art\nfor ov in (90, 140):\n    B.overlap_for = lambda lig, ov=ov: ov\n    B.bui … [405 caractères tronqués]`

  ```
#################### overlap 90
--- ai
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                         
… [5002 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche automatique du recouvrement minimal qui soude chaque ligature sans boucher ses contre-formes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/tune.py <<'PY'\nimport sys; sys.path.insert(0,'src')\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\nim … [3155 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-54]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-54", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Écriture de la page de démonstration interactive (bascules, table des graphèmes, spécimen)

- **write** `{"content": "<!doctype html>\n<html lang=\"fr\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <title>Lig-FR — un symbole, un son</title>\n  <meta name=\"description\" content=\"Lig-FR, police web française à ligatures : ph, eau, a … [4684 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "@font-face {\n  font-family: \"Lig-FR\";\n  src: url(\"../dist/LigFR-Regular.woff2\") format(\"woff2\"),\n       url(\"../dist/LigFR-Regular.ttf\") format(\"truetype\");\n  font-weight: 400;\n  font-style: normal;\n  font-display: swap;\n}\n\n:root {\n  --paper: #f5f1e9;\n  --paper-deep … [5535 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/style.css</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "(() => {\n  \"use strict\";\n\n  const body = document.body;\n  const toggle = document.getElementById(\"liga\");\n  const size = document.getElementById(\"size\");\n  const sizeValue = document.getElementById(\"size-value\");\n\n  const apply = () => {\n    body.classList.toggle(\"liga … [1547 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/app.js</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **job_output** `{"job_id": "bash-54", "wait": false}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"import argparse\\nfrom pathlib import Path\", \"import argparse\\nimport json\\nfrom pathlib import Path\")\ns=s.replace('''def main() -> None:\n    parser = ar … [1710 caractères tronqués]`

  ```
263:def demo_js() -> str:
277:def export_demo(path: Path = ROOT / "demo" / "ligatures.js") -> Path:
  ```

- **job_output** `{"job_id": "bash-54", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Le calcul de contrôle est trop lent ; je cherche une bibliothèque compilée pour l'accélérer

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfor m in ['numpy','scipy','cv2','shapely','pathops','skimage']:\n    try:\n        __import__(m); print(m,'ok')\n    except Exception as e: print(m,'non')\nPY", "description": "Check for compiled image libra … [6 caractères tronqués]`

  ```
numpy non
scipy non
cv2 non
shapely non
pathops non
skimage non
  ```

### 👤 Utilisateur

background job bash-54 (bash: cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/tune.py <<'PY'
import sys; sys.path.insert(0,'src')
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
import freetype
from PIL import Image

f=TTFont('assets/Inter-var.ttf'); instantiateVariableFont(f,{'wght':400,'opsz':14},inplace=True)
glyf=f['glyf']; hmtx=f['hmtx']
def comp(name, parts, overlap):
    g=Glyph(); g.numberOfContours=-1; g.components=[]; x=0
    for i,b in enumerate(parts):
        if i: x = x + (glyf[parts[i-1]].xMax - glyf[b].xMin) - overlap
        c=GlyphComponent(); c.glyphName=b; c.x=x; c.y=0; c.flags=0; g.components.append(c)
    glyf[name]=g; g.recalcBounds(glyf); hmtx[name]=(x+hmtx[parts[-1]][0], g.xMin)

from ligfr.table import LIGATURES
OVS=list(range(20,201,10))
for lig in LIGATURES:
    for ov in OVS:
        comp(f"{lig.glyph}.o{ov}", lig.sequence, ov)
f.setGlyphOrder(list(f.getGlyphOrder())); f.save('/tmp/tune.ttf')

face=freetype.Face('/tmp/tune.ttf'); face.set_pixel_sizes(0,800)
order=f.getGlyphOrder(); gid={n:i for i,n in enumerate(order)}

def analyze(gname):
    face.load_glyph(gid[gname], freetype.FT_LOAD_RENDER|freetype.FT_LOAD_NO_HINTING)
    bm=face.glyph.bitmap; data=bytes(bm.buffer)
    if bm.pitch!=bm.width:
        data=b''.join(data[y*bm.pitch:y*bm.pitch+bm.width] for y in range(bm.rows))
    im=Image.frombytes('L',(bm.width,bm.rows),data).point(lambda v:255-v)  # encre=0
    px=im.load(); W,H=im.size
    def ink(x,y): return px[x,y]<128
    seen=[[False]*W for _ in range(H)]; comps=0
    for y in range(H):
        for x in range(W):
            if ink(x,y) and not seen[y][x]:
                comps+=1; st=[(x,y)]; seen[y][x]=True
                while st:
                    cx,cy=st.pop()
                    for dx in(-1,0,1):
                        for dy in(-1,0,1):
                            nx,ny=cx+dx,cy+dy
                            if 0<=nx<W and 0<=ny<H and not seen[ny][nx] and ink(nx,ny):
                                seen[ny][nx]=True; st.append((nx,ny))
    # trous: fond non connexe au bord
    bg=[[False]*W for _ in range(H)]; st=[]
    for x in range(W):
        for y in (0,H-1):
            if not ink(x,y) and not bg[y][x]: bg[y][x]=True; st.append((x,y))
    for y in range(H):
        for x in (0,W-1):
            if not ink(x,y) and not bg[y][x]: bg[y][x]=True; st.append((x,y))
    while st:
        cx,cy=st.pop()
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            nx,ny=cx+dx,cy+dy
            if 0<=nx<W and 0<=ny<H and not bg[ny][nx] and not ink(nx,ny):
                bg[ny][nx]=True; st.append((nx,ny))
    holes=sum(1 for y in range(H) for x in range(W) if not ink(x,y) and not bg[y][x])
    return comps, holes

base_holes={}
for lig in LIGATURES:
    expected=0
    for b in lig.sequence:
        if b not in base_holes: base_holes[b]=analyze(b)[1]
        expected+=base_holes[b]
    chosen=None; details=[]
    for ov in OVS:
        c,h=analyze(f"{lig.glyph}.o{ov}")
        details.append((ov,c,h))
        if c==1 and h>=expected:
            chosen=ov; break
    print(f"{lig.grapheme:5} attendu_trous={expected}  choisi={chosen}  {details[:6]}")
PY
PYTHONPATH=src .venv/bin/python /tmp/tune.py) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Recherche terminée : lecture des recouvrements optimaux par ligature

- **job_output** `{"job_id": "bash-54"}`

  ```
ph    attendu_trous=65366  choisi=20  [(20, 1, 65366)]
ch    attendu_trous=0  choisi=20  [(20, 1, 76440)]
gn    attendu_trous=62505  choisi=20  [(20, 1, 62505)]
qu    attendu_trous=65354  choisi=20  [(20, 1, 65354)]
eau   attendu_trous=49685  choisi=30  [(20, 2, 49711), (30, 1, 49707)]
au    attendu_trous=25627  choisi=20  [(20, 1, 25627)]
ai    attendu_trous=25627  choisi=None  [(20, 3, 25627), (30, 3, 25627), (40, 2, 25627), (50, 2, 25627), (60, 2, 25627), (70, 2, 25627)]
ei    attendu_trous=24058  choisi=None  [(20, 3, 24058), (30, 3, 24058), (40, 2, 24058), (50, 2, 24058), (60, 2, 58086), (70, 2, 57718)]
eu    attendu_trous=24058  choisi=20  [(20, 1, 24058)]
œu    attendu_trous=91672  choisi=20  [(20, 1, 91672)]
ou    attendu_trous=67608  choisi=20  [(20, 1, 67608)]
oi    attendu_trous=67608  choisi=None  [(20, 3, 67608), (30, 3, 67608), (40, 2, 67608), (50, 2, 67608), (60, 2, 67608), (70, 2, 67608)]
an    attendu_trous=25627  choisi=20  [(20, 1, 25627)]
am    attendu_trous=25627  choisi=20  [(20, 1, 25627)]
en    attendu_trous=24058  choisi=20  [(20, 1, 58364)]
em    attendu_trous=24058  choisi=20  [(20, 1, 58364)]
in    attendu_trous=0  choisi=None  [(20, 3, 0), (30, 3, 0), (
… [804 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du compteur de trous (régions, pas pixels) et relance rapide avec SciPy

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/pip -q install scipy numpy 2>&1 | tail -2; .venv/bin/python -c \"import scipy, numpy; print(scipy.__version__, numpy.__version__)\"", "description": "Install scipy for fast labeling"}`

  ```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip
1.18.1 2.5.5
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/tune2.py <<'PY'\nimport sys; sys.path.insert(0,'src')\nimport numpy as np\nfrom scipy import ndimage\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib. … [2440 caractères tronqués]`

  ```
graphème trous_attendus  resultat (recouvrement, composantes, trous)
ph                    1  choisi=20  [(20, 1, 1), (30, 1, 1), (40, 1, 1), (50, 1, 1), (60, 1, 1), (70, 1, 1), (80, 1, 1), (90, 1, 1)]
ch                    0  choisi=20  [(20, 1, 1), (30, 1, 1), (40, 1, 1), (50, 1, 1), (60, 1, 1), (70, 1, 1), (80, 1, 1), (90, 1, 1)]
gn                    1  choisi=20  [(20, 1, 1), (30, 1, 1), (40, 1, 1), (50, 1, 1), (60, 1, 1), (70, 1, 1), (80, 1, 1), (90, 1, 1)]
qu                    1  choisi=20  [(20, 1, 1), (30, 1, 1), (40, 1, 1), (50, 1, 1), (60, 1, 1), (70, 1, 1), (80, 1, 1), (90, 1, 1)]
eau                   2  choisi=30  [(20, 2, 2), (30, 1, 2), (40, 1, 2), (50, 1, 2), (60, 1, 3), (70, 1, 3), (80, 1, 3), (90, 1, 4)]
au                    1  choisi=20  [(20, 1, 1), (30, 1, 1), (40, 1, 1), (50, 1, 1), (60, 1, 1), (70, 1, 1), (80, 1, 1), (90, 1, 1)]
ai                    1  choisi=None  [(20, 3, 1), (30, 3, 1), (40, 2, 1), (50, 2, 1), (60, 2, 1), (70, 2, 1), (80, 2, 1), (90, 2, 1)]
ei                    1  choisi=None  [(20, 3, 1), (30, 3, 1), (40, 2, 1), (50, 2, 1), (60, 2, 2), (70, 2, 2), (80, 2, 2), (90, 2, 2)]
eu                    1  choisi=20  [(20, 1, 1), (30, 1, 1), (4
… [2209 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les ligatures contenant « i » ne se soudent jamais : je diagnostique le glyphe composite

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nimport freetype\nf=TTFont('/tmp/tune.ttf')\nfor n in ['ai.liga.o20','ai.liga.o210','i','ph.liga.o20']:\n    g=f['glyf'][n]\n    print(n, 'comps', [(c.glyphName, c.x) for c … [551 caractères tronqués]`

  ```
ai.liga.o20 comps [('a', 0), ('i', 848)] bbox 90 1223
ai.liga.o210 comps [('a', 0), ('i', 658)] bbox 90 1033
i comps [('dotlessi', 0), ('uni0307', 2)] bbox 124 375
ph.liga.o20 comps [('p', 0), ('h', 972)] bbox 158 2025
ai.liga.o20 gid 3059 bitmap 278 383 left 21 top 376 adv 21000
ai.liga.o210 gid 3078 bitmap 232 383 left 21 top 376 adv 18031
i gid 689 bitmap 62 376 left 30 top 376 adv 7750
ph.liga.o20 gid 2933 bitmap 457 467 left 38 top 364 adv 34109
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nimport freetype\nfrom PIL import Image\nf=TTFont('/tmp/tune.ttf'); order=f.getGlyphOrder(); gid={n:i for i,n in enumerate(order)}\nface=freetype.Face('/tmp/tune.ttf'); fac … [736 caractères tronqués]`

  ```
--- ai.liga.o210 232 x 383
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@*=:.   .:=*@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@+.           .+@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@:               :@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=                 =
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@:                 :
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@+                 +
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@=               =@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%-           -%@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#+=---=+#@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@%%%%%%%%%@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@@@@@@@@@%#*+--:.             ..:-=+#%@@@%-------------@@@
@@@@@@@@@@@@@@@@@#=:.                
… [5384 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Le « i » a un point détaché : je recalcule les attentes (composantes et surfaces) pour juger la fusion

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/qa2.py <<'PY'\nimport sys; sys.path.insert(0,'src')\nimport numpy as np\nfrom scipy import ndimage\nimport freetype\nfrom fontTools.ttLib import TTFont\nfrom ligfr.table import LIGATURES\n\nTTF='dist/LigFR-Regular.ttf'\nf=T … [1729 caractères tronqués]`

  ```
bases: {'a': (1, [np.int64(14423)]), 'c': (1, []), 'e': (1, [np.int64(13632)]), 'g': (1, [np.int64(35159)]), 'h': (1, []), 'i': (2, []), 'm': (1, []), 'n': (1, []), 'o': (1, [np.int64(38032)]), 'oe': (1, [np.int64(13626), np.int64(38032)]), 'p': (1, [np.int64(36756)]), 'q': (1, [np.int64(36769)]), 'u': (1, [])}

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       36756     36756   1.00
ch        1   1     1       41439         0   1.00
gn        1   1     1       35159     35159   1.00
qu        1   1     1       36769     36769   1.00
eau       1   1     2       28034     28055   1.00
au        1   1     1       14423     14423   1.00
ai        2   2     1       14423     14423   1.00
ei        2   2     2       32802     13632   2.41
eu        1   1     2       32192     13632   2.36
œu        1   1     3       70220     51658   1.36
ou        1   1     1       38032     38032   1.00
oi        2   2     1       38032     38032   1.00
an        1   1     1       14423     14423   1.00
am        1   1     1       14423     14423   1.00
en        1   1     2       32121     13632   2.36
em        1   1     2       32121     13632   2.36
in        2   2    
… [439 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure des contre-formes fermées par le recouvrement (e, c, œ) selon l'ampleur du recouvrement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/scan.py <<'PY'\nimport numpy as np\nfrom scipy import ndimage\nimport freetype\nfrom fontTools.ttLib import TTFont\nf=TTFont('/tmp/tune.ttf'); order=f.getGlyphOrder(); gid={n:i for i,n in enumerate(order)}\nface=freetype.Fa … [1135 caractères tronqués]`

  ```
== en
  ov= 20 comps=1 trous=[np.int64(19239), np.int64(13632)]
  ov= 30 comps=1 trous=[np.int64(19032), np.int64(13632)]
  ov= 40 comps=1 trous=[np.int64(18826), np.int64(13632)]
  ov= 50 comps=1 trous=[np.int64(18623), np.int64(13632)]
  ov= 60 comps=1 trous=[np.int64(18422), np.int64(13632)]
  ov= 70 comps=1 trous=[np.int64(18224), np.int64(13632)]
  ov= 80 comps=1 trous=[np.int64(18029), np.int64(13632)]
  ov= 90 comps=1 trous=[np.int64(17836), np.int64(13632)]
  ov=100 comps=1 trous=[np.int64(17645), np.int64(13632)]
== eu
  ov= 20 comps=1 trous=[np.int64(13632)]
  ov= 30 comps=1 trous=[np.int64(13632)]
  ov= 40 comps=1 trous=[np.int64(18878), np.int64(13632)]
  ov= 50 comps=1 trous=[np.int64(18673), np.int64(13632)]
  ov= 60 comps=1 trous=[np.int64(18471), np.int64(13632)]
  ov= 70 comps=1 trous=[np.int64(18273), np.int64(13632)]
  ov= 80 comps=1 trous=[np.int64(18077), np.int64(13632)]
  ov= 90 comps=1 trous=[np.int64(17882), np.int64(13632)]
  ov=100 comps=1 trous=[np.int64(17691), np.int64(13632)]
== ei
  ov= 20 comps=3 trous=[np.int64(13632)]
  ov= 30 comps=3 trous=[np.int64(13632)]
  ov= 40 comps=2 trous=[np.int64(13632)]
  ov= 50 comps=2 trous=[np.int64(13632)]
  ov= 60
… [2702 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle ASCII des mots critiques : « chat », « enfant », « beau » pour juger les apertures fermées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['chat','enfant','beau','phare']:\n    print('='*12, w)\n    print(ascii_art(raster('dist/LigFR-Regular … [85 caractères tronqués]`

  ```
============ chat
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                         -=-                                                    
                         %@@                                   -++:             
                         %@@.                                  +@@-             
              .-=***+-.  %@@  -+**+=:          :
… [6905 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Affinage : tester de très petits recouvrements (0–20) pour « ch »/« en » afin de garder l'aperture ouverte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/fine.py <<'PY'\nimport numpy as np\nfrom scipy import ndimage\nimport freetype\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import … [1799 caractères tronqués]`

  ```
== ch
  ov 0 (1, [])
  ov 2 (1, [])
  ov 4 (1, [np.int64(43691)])
  ov 6 (1, [np.int64(43691)])
  ov 8 (1, [np.int64(43537)])
  ov 10 (1, [np.int64(43536)])
  ov 12 (1, [np.int64(43383)])
  ov 14 (1, [np.int64(43230)])
  ov 16 (1, [np.int64(43230)])
  ov 18 (1, [np.int64(43078)])
  ov 20 (1, [np.int64(43077)])
== en
  ov 0 (1, [np.int64(13632)])
  ov 2 (1, [np.int64(13632)])
  ov 4 (1, [np.int64(13632)])
  ov 6 (1, [np.int64(13632)])
  ov 8 (1, [np.int64(13632)])
  ov 10 (1, [np.int64(13632)])
  ov 12 (1, [np.int64(13632)])
  ov 14 (1, [np.int64(13632)])
  ov 16 (1, [np.int64(13632)])
  ov 18 (1, [np.int64(19240), np.int64(13632)])
  ov 20 (1, [np.int64(19239), np.int64(13632)])
== eu
  ov 0 (1, [np.int64(13632)])
  ov 2 (1, [np.int64(13632)])
  ov 4 (1, [np.int64(13632)])
  ov 6 (1, [np.int64(13632)])
  ov 8 (1, [np.int64(13632)])
  ov 10 (1, [np.int64(13632)])
  ov 12 (1, [np.int64(13632)])
  ov 14 (1, [np.int64(13632)])
  ov 16 (1, [np.int64(13632)])
  ov 18 (1, [np.int64(13632)])
  ov 20 (1, [np.int64(13632)])
== em
  ov 0 (1, [np.int64(13632)])
  ov 2 (1, [np.int64(13632)])
  ov 4 (1, [np.int64(13632)])
  ov 6 (1, [np.int64(13632)])
  ov 8 (1, [np.int64(13632)])
  ov 10 (1, [n
… [735 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Choix final : fusion uniforme (45/30), apertures assumées ; reconstruction et contrôle complet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace(\"OVERLAP = 55\\nOVERLAP_TRIPLE = 40\", \"OVERLAP = 45\\nOVERLAP_TRIPLE = 30\")\nopen(p,'w').write(s)\nPY\n.venv/bin/python tools/build.py && PYTHONPATH=src .venv … [90 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (54 Kio)
dist/LigFR-Regular.woff2 (24 Kio)
742 glyphes, 25 ligatures
demo/ligatures.js
bases: {'a': (1, [np.int64(14423)]), 'c': (1, []), 'e': (1, [np.int64(13632)]), 'g': (1, [np.int64(35159)]), 'h': (1, []), 'i': (2, []), 'm': (1, []), 'n': (1, []), 'o': (1, [np.int64(38032)]), 'oe': (1, [np.int64(13626), np.int64(38032)]), 'p': (1, [np.int64(36756)]), 'q': (1, [np.int64(36769)]), 'u': (1, [])}

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       36756     36756   1.00
ch        1   1     1       41879         0   1.00
gn        1   1     1       35159     35159   1.00
qu        1   1     1       36769     36769   1.00
eau       1   1     2       28036     28055   1.00
au        1   1     1       14423     14423   1.00
ai        2   2     1       14423     14423   1.00
ei        2   2     1       13632     13632   1.00
eu        1   1     2       32392     13632   2.38
œu        1   1     3       70423     51658   1.36
ou        1   1     1       38032     38032   1.00
oi        2   2     1       38032     38032   1.00
an        1   1     1       14423     14423   1.00
am        1   1     1       14423     14423   1.00
en        
… [565 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace(\"OVERLAP_TRIPLE = 30\", \"OVERLAP_TRIPLE = 40\")\nopen(p,'w').write(s)\nPY\n.venv/bin/python tools/build.py && PYTHONPATH=src .venv/bin/python /tmp/qa2.py 2>&1 | … [65 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (54 Kio)
dist/LigFR-Regular.woff2 (24 Kio)
742 glyphes, 25 ligatures
demo/ligatures.js

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       36756     36756   1.00
ch        1   1     1       41879         0   1.00
gn        1   1     1       35159     35159   1.00
qu        1   1     1       36769     36769   1.00
eau       1   1     2       28034     28055   1.00
au        1   1     1       14423     14423   1.00
ai        2   2     1       14423     14423   1.00
ei        2   2     1       13632     13632   1.00
eu        1   1     2       32392     13632   2.38
œu        1   1     3       70423     51658   1.36
ou        1   1     1       38032     38032   1.00
oi        2   2     1       38032     38032   1.00
an        1   1     1       14423     14423   1.00
am        1   1     1       14423     14423   1.00
en        1   1     2       32322     13632   2.37
em        1   1     2       32322     13632   2.37
in        2   2     0           0         0   1.00
im        2   2     0           0         0   1.00
ain       2   2     1       14423     14423   1.00
ein       2   2     1       13632     13632   1.00
aim       2   2  
… [237 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification linguistique complète des formes produites (ligatures, blocages, match le plus long)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; order=TTFont(P).getGlyphOrder()\ndef sh(t,liga=True):\n    blob=hb.Blob.from_file_path(P); face=hb.Face( … [712 caractères tronqués]`

  ```
phare        ['ph.liga', 'a', 'r', 'e']
chat         ['ch.liga', 'a', 't']
montagne     ['m', 'on.liga', 't', 'a', 'gn.liga', 'e']
quatre       ['qu.liga', 'a', 't', 'r', 'e']
beau         ['b', 'eau.liga']
aussi        ['au.liga', 's', 's', 'i']
maison       ['m', 'ai.liga', 's', 'on.liga']
neige        ['n', 'ei.liga', 'g', 'e']
deux         ['d', 'eu.liga', 'x']
cœur         ['c', 'oeu.liga', 'r']
loup         ['l', 'ou.liga', 'p']
roi          ['r', 'oi.liga']
grand        ['g', 'r', 'an.liga', 'd']
champ        ['ch.liga', 'am.liga', 'p']
enfant       ['en.liga', 'f', 'an.liga', 't']
temps        ['t', 'em.liga', 'p', 's']
vin          ['v', 'in.liga']
important    ['im.liga', 'p', 'o', 'r', 't', 'an.liga', 't']
pain         ['p', 'ain.liga']
plein        ['p', 'l', 'ein.liga']
faim         ['f', 'aim.liga']
bon          ['b', 'on.liga']
ombre        ['om.liga', 'b', 'r', 'e']
brun         ['b', 'r', 'un.liga']
parfum       ['p', 'a', 'r', 'f', 'um.liga']
anne         ['a', 'n.nonnasal', 'n', 'e']
année        ['a', 'n.nonnasal', 'n', 'eacute', 'e']
animal       ['a', 'n.nonnasal', 'i', 'm.nonnasal', 'a', 'l']
banane       ['b', 'a', 'n.nonnasal', 'a', 'n.nonnasal', 'e']
bonne
… [771 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Le rendu est validé. J'écris maintenant les tests de non-régression et la configuration du projet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && head -20 demo/ligatures.js && echo ... && tail -5 demo/ligatures.js", "description": "Inspect generated demo data"}`

  ```
// Généré par tools/build.py depuis src/ligfr/table.py — ne pas éditer.
window.LIGATURES = [
  {
    "grapheme": "ph",
    "sound": "f",
    "example": "phare",
    "note": ""
  },
  {
    "grapheme": "ch",
    "sound": "ʃ",
    "example": "chat",
    "note": "sauf ch dur (chrétien, chœur)"
  },
  {
    "grapheme": "gn",
    "sound": "ɲ",
    "example": "montagne",
    "note": "sauf g+n en hiatus (stagner)"
  },
...
    "sound": "œ̃",
    "example": "parfum",
    "note": ""
  }
];
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('def export_demo(path: Path = ROOT / \"demo\" / \"ligatures.js\") -> Path:\\n    header = (\\n        \"// Généré par tools/build.py depuis src/ligfr/table.py — n … [495 caractères tronqués]`

  ```
277:DEMO_HEADER = "// Généré par tools/build.py depuis src/ligfr/table.py — ne pas éditer.\n"
281:    path.write_text(DEMO_HEADER + demo_js(), encoding="utf-8")
  ```

- **write** `{"content": "\"\"\"Tests de la police Lig-FR.\n\nLes tests construisent la police dans un dossier temporaire, puis interrogent\nle résultat avec HarfBuzz : c'est le rendu réel qui est vérifié, pas seulement\nla présence de règles dans le fichier.\n\"\"\"\n\nfrom __future__ import annotations\n\nfrom … [7856 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/tests/test_font.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Configuration du projet : packaging, dépendances, CI, licence MIT pour le code

- **write** `{"content": "[build-system]\nrequires = [\"setuptools>=68\"]\nbuild-backend = \"setuptools.build_meta\"\n\n[project]\nname = \"lig-fr\"\nversion = \"0.1.0\"\ndescription = \"Police web française à ligatures : un symbole, un son.\"\nreadme = \"README.md\"\nrequires-python = \">=3.10\"\nauthors = [{ n … [610 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/pyproject.toml</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "fonttools>=4.50\nbrotli>=1.1\nuharfbuzz>=0.40\npytest>=8\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/requirements.txt"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/requirements.txt</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": ".venv/\n__pycache__/\n*.py[cod]\n.pytest_cache/\n*.egg-info/\nbuild/\ndist/*.tmp\n.DS_Store\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.gitignore"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/.gitignore</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "MIT License\n\nCopyright (c) 2026 Stéphane Denis\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the \"Software\"), to deal\nin the Software without restriction, including without limitation the rights … [1098 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/LICENSE</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "name: build\n\non:\n  push:\n  pull_request:\n\npermissions:\n  contents: read\n\njobs:\n  font:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n\n      - uses: actions/setup-python@v5\n        with:\n          python-version: \"3.12\"\n          cache: pip\n … [636 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/.github/workflows/build.yml</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": ".PHONY: build test check clean\n\nbuild:\n\tpython3 tools/build.py\n\ntest:\n\tpython3 -m pytest\n\ncheck: build test\n\nclean:\n\trm -rf .pytest_cache\n\tfind . -name __pycache__ -type d -prune -exec rm -rf {} +\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/Makefile" … [1 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/Makefile</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Rédaction du README : principe, table des 25 ligatures, usage, technique, limites assumées

- **write** `{"content": "# Lig-FR\n\n**Un symbole, un son.**\n\n[![build](https://github.com/stephanedenis/lig-fr/actions/workflows/build.yml/badge.svg)](https://github.com/stephanedenis/lig-fr/actions/workflows/build.yml)\n[![démo](https://img.shields.io/badge/d%C3%A9mo-en%20ligne-8f3125)](https://stephanedeni … [7225 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "# Phonologie et règles de contexte\n\n> Ce document décrit **pourquoi** et **quand** les ligatures se forment. La\n> liste des graphèmes et les instructions de construction sont dans le\n> [README](../README.md).\n\n## Le principe appliqué\n\nUn graphème ne se lie que s'il note **un seu … [5462 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement de la construction et de la suite de tests complète

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py && .venv/bin/python -m pytest 2>&1 | tail -25", "description": "Build font and run pytest"}`

  ```
dist/LigFR-Regular.ttf  (54 Kio)
dist/LigFR-Regular.woff2 (24 Kio)
742 glyphes, 25 ligatures
demo/ligatures.js
/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python: No module named pytest
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/pip -q install pytest 2>&1 | tail -1; .venv/bin/python -m pytest 2>&1 | tail -30", "description": "Install pytest and run tests"}`

  ```
[notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed in 3.19s
  ```

### 🤖 Assistant

⏵ Vérification des métadonnées de la police et de la licence avant publication

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -in \"reserved\\|inter\" OFL.txt | head -10; echo \"=== name ===\"; .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf')\nfor nid in (0,1,2,3,4,5,6,7,8,9,11,12,13,14,16,17):\n    v=f[' … [290 caractères tronqués]`

  ```
=== name ===
0 "Copyright 2026 Stéphane Denis. Dérivé d'Inter, Copyright 2016 The Inter Project Authors (https://github.com/rsms/inter), sous SIL Open Font
1 'Lig-FR'
2 'Regular'
3 '0.100;LIGF;LigFR-Regular'
4 'Lig-FR Regular'
5 'Version 0.100'
6 'LigFR-Regular'
13 'This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at https://openfontlicens
14 'https://openfontlicense.org'
16 'Lig-FR'
17 'Regular'
tables ['GSUB', 'GlyphOrder', 'OS/2', 'STAT', 'cmap', 'gasp', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep']
glyphes 742 GSUB features ['liga']
[stderr]
grep: OFL.txt: No such file or directory
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && ls -la dist assets demo docs .github/workflows && echo \"=== tailles ===\" && du -sh . --exclude=.venv && find . -path ./.venv -prune -o -type f -print | wc -l", "description": "List deliverables and sizes"}`

  ```
assets:
total 868
drwxr-xr-x. 1 stephane stephane     40  3 déc 08:45 .
drwxr-xr-x. 1 stephane stephane    260  3 déc 08:55 ..
-rw-r--r--. 1 stephane stephane 876576  3 déc 08:40 Inter-var.ttf
-rw-r--r--. 1 stephane stephane   4377  3 déc 08:45 OFL.txt

demo:
total 16
drwxr-xr-x. 1 stephane stephane   54  3 déc 08:53 .
drwxr-xr-x. 1 stephane stephane  260  3 déc 08:55 ..
-rw-------. 1 stephane stephane 1655  3 déc 08:50 app.js
-rw-r--r--. 1 stephane stephane 2409  3 déc 08:54 ligatures.js
-rw-------. 1 stephane stephane 5419  3 déc 08:50 style.css

dist:
total 80
drwxr-xr-x. 1 stephane stephane    72  3 déc 08:46 .
drwxr-xr-x. 1 stephane stephane   260  3 déc 08:55 ..
-rw-r--r--. 1 stephane stephane 55704  3 déc 08:54 LigFR-Regular.ttf
-rw-r--r--. 1 stephane stephane 24548  3 déc 08:54 LigFR-Regular.woff2

docs:
total 8
drwxr-xr-x. 1 stephane stephane   26  3 déc 08:54 .
drwxr-xr-x. 1 stephane stephane  260  3 déc 08:55 ..
-rw-------. 1 stephane stephane 5660  3 déc 08:54 phonologie.md

.github/workflows:
total 4
drwxr-xr-x. 1 stephane stephane  18  3 déc 08:54 .
drwxr-xr-x. 1 stephane stephane  18  3 déc 08:45 ..
-rw-------. 1 stephane stephane 790  3 déc 08:54 build.yml
=== taill
… [16 caractères tronqués]
  ```

### 🤖 Assistant

⏵ La sous-ensemble a perdu le crénage et les features d'Inter : je diagnostique avant publication

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nfrom pathlib import Path\nfrom ligfr.build import build\nimport tempfile\nfrom fontTools.ttLib import TTFont\nout=Path(tempfile.mkdtemp())\np=build(out_dir=out, do_subset=False, verbose=False) … [346 caractères tronqués]`

  ```
tables ['GSUB', 'GlyphOrder', 'OS/2', 'STAT', 'cmap', 'gasp', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep']
GSUB feats ['liga']
pas de GPOS
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfor label, path, inst in [('orig','assets/Inter-var.ttf',False),('inst','assets/Inter-var.ttf',True)]:\n    … [424 caractères tronqués]`

  ```
orig tables ['GDEF', 'GPOS', 'GSUB', 'GlyphOrder', 'HVAR', 'MVAR', 'OS/2', 'STAT', 'avar', 'cmap', 'fvar', 'gasp', 'glyf', 'gvar', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep']
  GSUB ['aalt', 'calt', 'case', 'ccmp', 'cv01', 'cv02', 'cv03', 'cv04', 'cv05', 'cv06', 'cv07', 'cv08', 'cv09', 'cv10', 'cv11']
  GPOS ['cpsp', 'kern', 'mark', 'mkmk']
inst tables ['GDEF', 'GPOS', 'GSUB', 'GlyphOrder', 'OS/2', 'STAT', 'cmap', 'gasp', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep']
  GSUB ['aalt', 'calt', 'case', 'ccmp', 'cv01', 'cv02', 'cv03', 'cv04', 'cv05', 'cv06', 'cv07', 'cv08', 'cv09', 'cv10', 'cv11']
  GPOS ['cpsp', 'kern', 'mark', 'mkmk']
  ```

### 🤖 Assistant

⏵ Correction importante : conserver le crénage et les tables d'Inter en fusionnant notre `liga` dans le GSUB existant

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"from fontTools.ttLib import TTFont\\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\",\n\"from fontTools.ttLib import TTFont\\nfrom fontTools … [3761 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (110 Kio)
dist/LigFR-Regular.woff2 (40 Kio)
962 glyphes, 25 ligatures
demo/ligatures.js
tables ['GDEF', 'GPOS', 'GSUB', 'GlyphOrder', 'OS/2', 'STAT', 'cmap', 'gasp', 'glyf', 'head', 'hhea', 'hmtx', 'loca', 'maxp', 'name', 'post', 'prep']
GSUB ['calt', 'ccmp', 'dlig', 'liga', 'locl']
GPOS ['kern', 'mark', 'mkmk']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python -m pytest 2>&1 | tail -8; .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; order=TTFont(P).getGlyphOrder()\ndef sh(t,feats):\n    blob=hb.Blob.from_fil … [478 caractères tronqués]`

  ```
FAILED tests/test_font.py::test_nasal_ligatures[brun-un.liga] - AssertionErro...
FAILED tests/test_font.py::test_nasal_ligatures[parfum-um.liga] - AssertionEr...
FAILED tests/test_font.py::test_nasal_ligatures[bon jour-on.liga] - Assertion...
FAILED tests/test_font.py::test_nasal_ligatures[onze-on.liga] - AssertionErro...
FAILED tests/test_font.py::test_liaison_blocks_nasal - AssertionError: assert...
FAILED tests/test_font.py::test_ligature_glyphs_are_composites - KeyError: 'p...
FAILED tests/test_font.py::test_all_ligature_glyphs_exist - AssertionError: p...
72 failed, 21 passed in 8.23s
To kern on  [('T', 1162), ('o', 1228)]
To kern off [('T', 1322), ('o', 1228)]
phare [('p', 1254), ('h', 1211), ('a', 1150), ('r', 737), ('e', 1194)]
enfant [('e', 1194), ('n', 1210), ('f', 726), ('a', 1150), ('n', 1210), ('t', 670)]
  ```

### 🤖 Assistant

⏵ Régression : la fusion désactive le liga ; j'inspecte la structure GSUB produite

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf'); g=f['GSUB'].table\nprint('features:')\nfor i,r in enumerate(g.FeatureList.FeatureRecord):\n    print(' ',i,r.FeatureTag,r.Feature.Looku … [698 caractères tronqués]`

  ```
features:
  0 calt [9, 10, 13, 14]
  1 ccmp [1, 3]
  2 dlig [16, 20]
  3 locl [6]
  4 locl [5]
  5 locl [4]
  6 liga [21]
scripts:
  DFLT default [0, 1, 2, 6] langs []
  latn default [0, 1, 2, 6] langs [('CAT ', [0, 1, 2, 3, 6]), ('MOL ', [0, 1, 2, 4, 6]), ('ROM ', [0, 1, 2, 5, 6])]
lookups 22
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf'); g=f['GSUB'].table\nfor i in range(18, len(g.LookupList.Lookup)):\n    l=g.LookupList.Lookup[i]; st=l.SubTable[0]\n    print(i, 'type',  … [530 caractères tronqués]`

  ```
18 type 1 SingleSubst subtables 1
19 type 1 SingleSubst subtables 1
20 type 4 LigatureSubst subtables 1
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/otBase.py", line 902, in __getattr__
    raise AttributeError(attr)
AttributeError: Coverage
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nfrom ligfr.build import _prepare_font, feature_text, BASE_FONT\nfrom fontTools.feaLib.builder import addOpenTypeFeaturesFromString\nf=_prepare_font(BASE_FONT)\naddOpenTypeFeaturesFromString(f, … [622 caractères tronqués]`

  ```
lookups 3
feat 0 liga [0, 2]
0 type 6 sub 3
   chain fmt 3 in [['n']]
1 type 1 sub 1
2 type 4 sub 1
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 16, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/otBase.py", line 902, in __getattr__
    raise AttributeError(attr)
AttributeError: Coverage
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Cause trouvée : la contextuelle référence une lookup imbriquée non remappée ; je fusionne toutes les lookups avec remappage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"import argparse\\nimport json\\nfrom pathlib import Path\", \"import argparse\\nimport copy\\nimport json\\nfrom pathlib import Path\")\ns=s.replace(\"from font … [2322 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (111 Kio)
dist/LigFR-Regular.woff2 (40 Kio)
984 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed in 7.16s
  ```

### 🤖 Assistant

⏵ Vérification finale du façonnage par défaut, du crénage et des blocages après fusion

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; order=TTFont(P).getGlyphOrder()\ndef sh(t, feats=None):\n    blob=hb.Blob.from_file_path(P); face=hb.Face(blob); font=h … [751 caractères tronqués]`

  ```
phare      [('ph.liga', 2158), ('a', 1150), ('r', 737), ('e', 1194)]
enfant     [('en.liga', 2101), ('f', 758), ('an.liga', 1999), ('t', 670)]
anne       [('a', 1150), ('n.nonnasal', 1210), ('n', 1210), ('e', 1194)]
bon ami    [('b', 1254), ('o', 1228), ('n.nonnasal', 1210), ('space', 576), ('a', 1150), ('m.nonnasal', 1794), ('i', 496)]
bon jour   [('b', 1254), ('on.liga', 2131), ('space', 576), ('j', 496), ('ou.liga', 2132), ('r', 771)]
beau       [('b', 1254), ('eau.liga', 2969)]
chat       [('ch.liga', 2078), ('a', 1150), ('t', 670)]
montagne   [('m', 1794), ('on.liga', 2131), ('t', 680), ('a', 1150), ('gn.liga', 2105), ('e', 1194)]
quatre     [('qu.liga', 2104), ('a', 1150), ('t', 670), ('r', 737), ('e', 1194)]
To kern def [('T', 1162), ('o', 1228)] off [('T', 1322), ('o', 1228)]
GSUB feats [(0, 'calt', [8, 9, 12, 13]), (1, 'ccmp', [0, 2]), (2, 'dlig', [15, 19]), (3, 'locl', [5]), (4, 'locl', [4]), (5, 'locl', [3]), (6, 'liga', [20, 22])]
lookups 23
GPOS feats ['kern', 'mark', 'mkmk']
  ```

### 🤖 Assistant

⏵ Ajout de tests de non-régression pour le crénage et la page de démonstration

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('''    def shape(self, text: str, liga: bool = True) -> list[str]:\n        buf = hb.Buffer()\n        buf.add_str(text)\n        buf.guess_segment_properties()\n … [1514 caractères tronqués]`

  ```
........................................................................ [ 75%]
........................                                                 [100%]
96 passed in 7.63s
  ```

### 🤖 Assistant

⏵ Nettoyage final : licence à la racine, tailles à jour, chemins robustes, `.nojekyll`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cp assets/OFL.txt OFL.txt && touch .nojekyll && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('''    if verbose:\n        print(f\"{ttf_path.relative_to(ROOT)}  ({ttf_path.stat().st_size / 1024:.0f} Kio)\")\n … [1125 caractères tronqués]`

  ```
81:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (40 Kio) et
82:`LigFR-Regular.ttf` (111 Kio). La police est sous-ensemble au latin, aux accents
108:   combinants, la ponctuation et l'euro ; les 984 glyphes restants pèsent 40 Kio
js ok
  ```

### 🤖 Assistant

⏵ Test du site en local : statut HTTP de chaque ressource et cohérence des identifiants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8123 >/tmp/http.log 2>&1 & echo $! > /tmp/http.pid) && sleep 1 && for p in / /demo/style.css /demo/app.js /demo/ligatures.js /dist/LigFR-Regular.woff2 /dist/LigFR-Regular.ttf; do printf \"%-36s \" \"$p\"; curl  … [219 caractères tronqués]`

  ```
/                                    200 4687
/demo/style.css                      200 5419
/demo/app.js                         200 1655
/demo/ligatures.js                   200 2409
/dist/LigFR-Regular.woff2            200 40996
/dist/LigFR-Regular.ttf              200 113304
id="liga"
id="ligatures"
id="sample"
id="size"
id="size-value"
  ```

### 🤖 Assistant

⏵ Rendre la construction réellement reproductible : horodatage figé et vérification par double build

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"import argparse\\nimport copy\\nimport json\\nfrom pathlib import Path\", \"import argparse\\nimport copy\\nimport json\\nfrom datetime import datetime, timezon … [1405 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/tools/build.py", line 15, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 390, in main
    build(args.base, args.out, do_subset=not args.no_subset)
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 348, in build
    font.save(ttf_path, recalcTimestamp=False)
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: TTFont.save() got an unexpected keyword argument 'recalcTimestamp'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport inspect\nfrom fontTools.ttLib import TTFont\nprint(inspect.signature(TTFont.__init__))\nprint('attr', hasattr(TTFont('dist/LigFR-Regular.ttf'), 'recalcTimestamp'))\nPY", "description": "Check TTFont t … [14 caractères tronqués]`

  ```
(self, file: 'str | os.PathLike[str] | BinaryIO | None' = None, res_name_or_index: 'str | int | None' = None, sfntVersion: 'str' = '\x00\x01\x00\x00', flavor: 'str | None' = None, checkChecksums: 'int' = 0, verbose: 'bool | None' = None, recalcBBoxes: 'bool' = True, allowVID: 'Any' = NotImplemented, ignoreDecompileErrors: 'bool' = False, recalcTimestamp: 'bool' = True, fontNumber: 'int' = -1, lazy: 'bool | None' = None, quiet: 'bool | None' = None, _tableCache: 'MutableMapping[tuple[Tag, bytes], DefaultTable] | None' = None, cfg: 'Mapping[str, Any] | AbstractConfig' = {}, _useLegacyTTC: 'bool' = False) -> 'None'
attr True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('    font[\"head\"].modified = _fixed_timestamp()\\n    font.save(ttf_path, recalcTimestamp=False)',\n            '    font[\"head\"].modified = _fixed_timestamp( … [817 caractères tronqués]`

  ```
BUILD REPRODUCTIBLE
0c624b434d838ab0452aee6fe325600837daa19031f61e29f07e49a8fc49794a  dist/LigFR-Regular.ttf
b99b1ca5f434ddc6e8e62637d8de90b76f20f3c7a18cf7ab7f437d19bca2b397  dist/LigFR-Regular.woff2
  ```

### 🤖 Assistant

⏵ Derniers contrôles du fichier de police, puis initialisation du dépôt et premier commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && file dist/* && (fc-scan dist/LigFR-Regular.ttf 2>&1 | head -12) ; .venv/bin/python -m pytest 2>&1 | tail -2", "description": "Validate font files with file/fontconfig"}`

  ```
dist/LigFR-Regular.ttf:   TrueType Font data, 16 tables (FontKit), 1st "GDEF", 27 names, Macintosh, Copyright 2026 St\216phane Denis. D\216riv\216 d'Inter, Copyright 2016 The Inter Project Authors
dist/LigFR-Regular.woff2: Web Open Font Format (Version 2), TrueType, length 40892, version 0.6554
Pattern has 29 elts (size 32)
	family: "Lig-FR"(s)
	familylang: "en"(s)
	style: "Regular"(s)
	stylelang: "en"(s)
	fullname: "Lig-FR Regular"(s)
	fullnamelang: "en"(s)
	slant: 0(i)(s)
	weight: 80(f)(s)
	width: 100(f)(s)
	foundry: "LIGF"(s)
	file: "/home/stephane/Data13TB/stephane/GitHub/lig-fr/dist/LigFR-Regular.ttf"(s)
........................                                                 [100%]
96 passed in 7.21s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git init -b main -q && git config user.name \"Stéphane Denis\" && git config user.email \"$(gh api user --jq .id)+stephanedenis@users.noreply.github.com\" && git add -A && git status --short | head -40 && echo \"---\" && git status -- … [69 caractères tronqués]`

  ```
A  .github/workflows/build.yml
A  .gitignore
A  .nojekyll
A  LICENSE
A  Makefile
A  OFL.txt
A  README.md
A  assets/Inter-var.ttf
A  assets/OFL.txt
A  demo/app.js
A  demo/ligatures.js
A  demo/style.css
A  dist/LigFR-Regular.ttf
A  dist/LigFR-Regular.woff2
A  docs/phonologie.md
A  index.html
A  pyproject.toml
A  requirements.txt
A  src/ligfr/__init__.py
A  src/ligfr/build.py
A  src/ligfr/table.py
A  tests/test_font.py
A  tools/build.py
---
23
  ```

### 🤖 Assistant

⏵ Commit initial puis création du dépôt public GitHub `stephanedenis/lig-fr`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git commit -q -m \"Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son\" -m \"Police web dérivée d'Inter (SIL OFL 1.1), instanciée à 400/14 et renommée.\nVingt-cinq graphèmes français (ph, eau, an, en, eu, in…) sont soudés … [507 caractères tronqués]`

  ```
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh repo create stephanedenis/lig-fr --public --source=. --remote=origin --push --description \"Lig-FR — police web française à ligatures : un symbole, un son.\" 2>&1 | tail -10", "description": "Create public GitHub repo and push"}`

  ```
https://github.com/stephanedenis/lig-fr
To github.com:stephanedenis/lig-fr.git
 * [new branch]      HEAD -> main
branch 'main' set up to track 'origin/main'.
  ```

### 🤖 Assistant

⏵ Dépôt public créé. Ajout des topics et activation de GitHub Pages

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh repo edit stephanedenis/lig-fr --add-topic font --add-topic typography --add-topic ligatures --add-topic french --add-topic opentype --add-topic woff2 --add-topic webfont --add-topic fonttools 2>&1 | tail -3; echo \"--- pages ---\" … [171 caractères tronqués]`

  ```
--- pages ---
{"url":"https://api.github.com/repos/stephanedenis/lig-fr/pages","status":null,"cname":null,"custom_404":false,"html_url":"https://stephanedenis.github.io/lig-fr/","build_type":"legacy","source":{"branch":"main","path":"/"},"public":true,"protected_domain_state":null,"pending_domain_unverified_at":null,"https_enforced":true}
  ```

### 🤖 Assistant

⏵ Suivi du déploiement Pages et du premier run de CI

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && for i in $(seq 1 20); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); echo \"pages: $s\"; [ \"$s\" = \"built\" ] && break; sleep 6; done; echo \"--- site ---\"; curl -s -o /dev/null -w \"%{htt … [338 caractères tronqués]`

  ```
pages: building
pages: building
pages: building
pages: built
--- site ---
200
--- actions ---
in_progress		pages build and deployment	pages-build-deployment	main	dynamic	47121529521	22s	2026-12-03T13:59:04Z
in_progress		Graph Update: pip in /. #1752375885	Dependency Graph	main	dynamic	47121521081	25s	2026-12-03T13:59:01Z
in_progress		Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son	build	main	push	47121519964	26s	2026-12-03T13:59:00Z
--- topics ---
font fonttools french ligatures opentype typography webfont woff2
  ```

### 🤖 Assistant

⏵ Vérification des ressources déployées et attente du résultat de la CI

- **bash** `{"command": "for p in / /demo/style.css /demo/app.js /demo/ligatures.js /dist/LigFR-Regular.woff2 /dist/LigFR-Regular.ttf /docs/phonologie.md; do printf \"%-40s \" \"$p\"; curl -s -o /dev/null -w \"%{http_code} %{size_download}\\n\" \"https://stephanedenis.github.io/lig-fr$p\"; done; echo \"--- titr … [138 caractères tronqués]`

  ```
/                                        200 4687
/demo/style.css                          200 5419
/demo/app.js                             200 1655
/demo/ligatures.js                       200 2409
/dist/LigFR-Regular.woff2                200 40892
/dist/LigFR-Regular.ttf                  200 113304
/docs/phonologie.md                      200 5660
--- titre ---
<title>Lig-FR — un symbole, un son</title>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && for i in $(seq 1 30); do out=$(gh run view 47121519964 --repo stephanedenis/lig-fr --json status,conclusion --jq '\"\\(.status) \\(.conclusion)\"' 2>/dev/null); echo \"ci: $out\"; case \"$out\" in completed*) break;; esac; sleep 8; do … [50 caractères tronqués]`

  ```
ci: completed success
  ```

### 🤖 Assistant

⏵ CI verte et site en ligne. Création de la release v0.1.0 avec les fichiers de police

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.1.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.1 — un symbole, un son\" --notes \"Première version publique de Lig-FR.\n\n- 25 ligatures françaises (ph, ch, gn,  … [745 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.1.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
--- badge ---
passing
  ```

### 🤖 Assistant

⏵ Test d'un clone propre : construction, tests et comparaison des empreintes avec les fichiers publiés

- **bash** `{"command": "rm -rf /tmp/ligfr-clone && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone && cd /tmp/ligfr-clone && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m pytest -q 2>&1  … [271 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (111 Kio)
dist/LigFR-Regular.woff2 (40 Kio)
984 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 75%]
........................                                                 [100%]
0c624b434d838ab0452aee6fe325600837daa19031f61e29f07e49a8fc49794a  dist/LigFR-Regular.ttf
b99b1ca5f434ddc6e8e62637d8de90b76f20f3c7a18cf7ab7f437d19bca2b397  dist/LigFR-Regular.woff2
0c624b434d838ab0452aee6fe325600837daa19031f61e29f07e49a8fc49794a  dist/LigFR-Regular.ttf
b99b1ca5f434ddc6e8e62637d8de90b76f20f3c7a18cf7ab7f437d19bca2b397  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ Contrôle final de l'état du dépôt, de la visibilité et des liens publics

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && echo \"=== git ===\"; git log --oneline; git remote -v; git status --short | wc -l; echo \"=== repo ===\"; gh repo view stephanedenis/lig-fr --json name,url,visibility,description,defaultBranchRef,stargazerCount --jq '\"\\(.name) | \\ … [529 caractères tronqués]`

  ```
=== git ===
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
origin	git@github.com:stephanedenis/lig-fr.git (fetch)
origin	git@github.com:stephanedenis/lig-fr.git (push)
0
=== repo ===
lig-fr | PUBLIC | main | https://github.com/stephanedenis/lig-fr
Lig-FR — police web française à ligatures : un symbole, un son.
=== pages ===
https://stephanedenis.github.io/lig-fr/ | built | main/
=== urls ===
https://github.com/stephanedenis/lig-fr                      200
https://stephanedenis.github.io/lig-fr/                      200
https://github.com/stephanedenis/lig-fr/releases/tag/v0.1.0  200
  ```

### 🤖 Assistant

⏵ Dépôt public, démo et release en ligne : récapitulatif

## Le dépôt

- **Code + police + démo** : <https://github.com/stephanedenis/lig-fr> (public, branche `main`)
- **Démo interactive** : <https://stephanedenis.github.io/lig-fr/>
- **Release v0.1.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.1.0>
- **CI** : verte (construction + 96 tests de façonnage HarfBuzz)

Le projet est dans le dossier frère `GitHub/lig-fr`, comme choisi — le dépôt Drave de `Qtrinet` n'a pas été touché.

## Ce qui a été construit

**Lig-FR**, une police web dérivée d'Inter (SIL OFL 1.1), avec 25 ligatures graphiques françaises : `ph`, `ch`, `gn`, `qu`, `eau`, `au`, `ai`, `ei`, `eu`, `œu`, `ou`, `oi`, `an`, `am`, `en`, `em`, `in`, `im`, `ain`, `ein`, `aim`, `on`, `om`, `un`, `um`.

- `dist/LigFR-Regular.woff2` — 40 Kio, `dist/LigFR-Regular.ttf` — 111 Kio.
- Chaque ligature est un glyphe composite : les lettres sont soudées par recouvrement (45 unités pour deux lettres, 40 pour trois).
- **Contexte nasal** : `anne`, `animal`, `banane`, `bonne`, `une`, `vinyle`, `femme`, `automne` ne se lient pas ; `grand`, `enfant`, `champ`, `temps`, `pain`, `plein`, `brun` se lient. La liaison est gérée aussi : `bon jour` se lie, `bon ami` non.
- Le crénage et les accents d'Inter sont conservés (GPOS/GDEF).
- Construction **reproductible** : un clone propre reconstruit exactement les mêmes empreintes SHA-256.
- README (principe, table, usage CSS, limites), `docs/phonologie.md`, démo modifiable, tests, CI et release.

## Points à connaître

- C'est une **ligature graphique**, pas une transcription phonétique : les lettres restent des lettres, le texte sous-jacent est inchangé (copie, lecteurs d'écran, indexation).
- La soudure **ferme parfois une aperture** (`en`, `em`, `eu`, `œu`, `ch`) : c'est assumé et documenté ; `chat` peut se lire comme un `o` rapide.
- Les exceptions grecques (`chrétien`, `chœur`, `technique`), les majuscules et quelques cas morphologiques (`comte`, `bonheur`) ne sont pas traités en v0.1.
- Les ligatures se désactivent en CSS avec `font-feature-settings: "liga" 0`.

## Reconstruire

```bash
cd /home/stephane/Data13TB/stephane/GitHub/lig-fr
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python tools/build.py   # dist/ + demo/ligatures.js
.venv/bin/python -m pytest
```

Les réglages de dessin (recouvrements, séquences) sont dans `src/ligfr/table.py` ; le moteur de composition et les règles contextuelles dans `src/ligfr/build.py`.


## Tour 2

### 👤 Utilisateur

fais une page web de test dans le repo (web font)

### 🤖 Assistant

⏵ Ajout d'une page de test navigateur qui vérifie les ligatures en mesurant le texte avec et sans `liga`

- **write** `{"content": "<!doctype html>\n<html lang=\"fr\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <title>Tests navigateur — Lig-FR</title>\n  <meta name=\"description\" content=\"Vérification dans le navigateur des ligatures et des bl … [4934 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "/* Page de test — s'appuie sur les jetons de demo/style.css */\n\n.test-hero {\n  padding-bottom: 1.5rem;\n}\n\n.test-title {\n  margin: 0;\n  font-family: \"Lig-FR\", Georgia, serif;\n  font-weight: 400;\n  font-size: clamp(2.6rem, 7vw, 4.4rem);\n  line-height: 1;\n  letter-spacing: -0 … [4926 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.css</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "(() => {\n  \"use strict\";\n\n  const MEASURE_PX = 64;\n  const POSITIVE_MIN_DROP = 0.05;\n  const NEGATIVE_MAX_DELTA = 0.02;\n\n  // Mots qui contiennent une séquence trompeuse : la largeur ne doit pas bouger.\n  const NEGATIVE = [\n    [\"anne\", \"an devant n\"],\n    [\"année\", \" … [7952 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/demo/test.js</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lien vers la page de test depuis la démo, et mise à jour du README et des tests

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('''    </div>\n  </header>''','''    </div>\n    <p class=\"test-link\">\n      <a href=\"test.html\">Tester la police dans ce navigateur →</a>\n    </p>\n  </header>''') … [2016 caractères tronqués]`

  ```
js ok
........................................................................ [ 75%]
........................                                                 [100%]
  ```

### 🤖 Assistant

⏵ Recherche d'un navigateur headless pour valider la page de test en conditions réelles

- **bash** `{"command": "which chromium chromium-browser google-chrome google-chrome-stable firefox 2>/dev/null; ls /usr/bin | grep -iE 'chrom|firefox' | head", "description": "Check for headless browser"}`

  ```
/usr/bin/google-chrome
/usr/bin/google-chrome-stable
/usr/bin/firefox
firefox
google-chrome
google-chrome-stable
  ```

### 🤖 Assistant

⏵ Validation de la page de test dans Chrome headless : scores, statut et échecs éventuels

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8124 >/tmp/http2.log 2>&1 & echo $! > /tmp/http2.pid) && sleep 1 && rm -rf /tmp/ligfr-chrome && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/ligfr-chrome --virtual-tim … [535 caractères tronqués]`

  ```
exit=0
12942 /tmp/testdom.html
id="score-pos">23/25
id="score-neg">12/12
id="status-text">Police chargée, mais 2 test(s) échouent.
--- badges ---
      2 badge fail">ÉCHEC
     35 badge pass">OK
--- chrome err ---
  ```

### 🤖 Assistant

⏵ Deux ligatures échouent dans Chrome : j'identifie lesquelles et pourquoi

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\nimport re, html\ndoc=open('/tmp/testdom.html',encoding='utf-8').read()\nrows=re.findall(r'<tr>(.*?)</tr>', doc, re.S)\nfor r in rows:\n    if 'badge fail' in r:\n        cells=[html.unescape(re.sub('<[^>]+>','',c)).s … [253 caractères tronqués]`

  ```
['em', 'temps', 'ɑ̃', '177.8 px / 186.7 px', '+4.7 %', 'ÉCHEC']
['om', 'ombre', 'ɔ̃', '184.4 px / 194.0 px', '+4.9 %', 'ÉCHEC']
id="detail-check">oui — document.fonts.check(« Lig-FR »)
id="detail-family">ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\nimport re, html\ndoc=open('/tmp/testdom.html',encoding='utf-8').read()\nrows=re.findall(r'<tr>(.*?)</tr>', doc, re.S)\nvals=[]\nfor r in rows:\n    if 'badge' in r:\n        cells=[html.unescape(re.sub('<[^>]+>','',c … [378 caractères tronqués]`

  ```
(4.7, 'em', 'temps')
(4.9, 'om', 'ombre')
(5.0, 'ei', 'neige')
(5.2, 'um', 'parfum')
(5.5, 'ph', 'phare')
(5.8, 'qu', 'quatre')
(5.8, 'œu', 'cœur')
(6.3, 'eu', 'deux')
...
(12.5, 'ein', 'plein')
(14.6, 'aim', 'faim')
(16.0, 'ain', 'pain')
  ```

### 🤖 Assistant

⏵ Ajustement du seuil (les ligatures `em`/`om` ne font gagner que ~4,8 %) et correction du détail de famille

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/test.js'; s=open(p).read()\ns=s.replace(\"const POSITIVE_MIN_DROP = 0.05;\", \"const POSITIVE_MIN_DROP = 0.03;\")\ns=s.replace('els.detailFamily.textContent = getComputedStyle(els.probe).fontFamily;', 'els.de … [1866 caractères tronqués]`

  ```
id="score-pos">25/25
id="score-neg">12/12
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages.
     37 badge pass">OK
id="detail-family">Lig-FR, Georgia, serif
  ```

### 🤖 Assistant

⏵ Mise à jour du README (seuil réel), tests, commit et publication

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace(\"une ligature doit réduire la largeur d'au moins 5 %, un blocage doit la\\n   laisser stable à 2 % près.\", \"une ligature doit réduire la largeur d'au moins 3 %, un bloc … [778 caractères tronqués]`

  ```
144:3. une ligature doit réduire la largeur d'au moins 3 %, un blocage doit la
145:   laisser stable à 2 % près.
........................................................................ [ 75%]
........................                                                 [100%]
M  README.md
M  demo/style.css
A  demo/test.css
A  demo/test.js
M  index.html
A  test.html
M  tests/test_font.py
a0bcc7c Page de test navigateur — ligatures et blocages mesurés à l'exécution
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
  ```

### 🤖 Assistant

⏵ Push et vérification de la page de test déployée sur GitHub Pages

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 25); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); echo \"pages: $s\"; [ \"$s\" = \"built\" ] && break; sleep 6; done", "description": "Push an … [26 caractères tronqués]`

  ```
pushed
pages: built
  ```

- **bash** `{"command": "curl -s -o /dev/null -w \"test.html: %{http_code}\\n\" https://stephanedenis.github.io/lig-fr/test.html; rm -rf /tmp/ligfr-chrome2 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/ligfr-chrome2 --virtual-time-budget=20000 --dump-dom https://ste … [404 caractères tronqués]`

  ```
test.html: 404
exit=0
  ```

### 🤖 Assistant

⏵ La page n'est pas encore déployée : j'attends le nouveau build Pages

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh api repos/stephanedenis/lig-fr/pages/builds --jq '.[0:3][] | \"\\(.status) | \\(.commit) | \\(.created_at) | \\(.duration)\"'; echo \"--- workflow pages ---\"; gh run list --repo stephanedenis/lig-fr --workflow pages-build-deployme … [75 caractères tronqués]`

  ```
building | a0bcc7cf470cc3a45de7928b6cace91af21a75e4 | 2026-12-03T16:26:43Z | 0
built | 6c6ad398a6a1671286f9d3aa41f0c18a950e5a3a | 2026-12-03T13:59:03Z | 20151
--- workflow pages ---
in_progress		pages build and deployment	pages-build-deployment	main	dynamic	47150640433	8s	2026-12-03T16:26:44Z
completed	success	pages build and deployment	pages-build-deployment	main	dynamic	47121529521	25s	2026-12-03T13:59:04Z
  ```

- **bash** `{"command": "for i in $(seq 1 30); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); echo \"build: $s\"; [ \"$s\" = \"built\" ] && break; sleep 6; done; sleep 2; curl -s -o /dev/null -w \"test.html: %{http_code}\\n\" https://stephanedenis.github.io/lig-fr/test … [61 caractères tronqués]`

  ```
build: building
build: building
build: built
test.html: 200
  ```

### 🤖 Assistant

⏵ Page déployée : validation finale dans Chrome headless sur l'URL publique

- **bash** `{"command": "rm -rf /tmp/ligfr-chrome3 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/ligfr-chrome3 --virtual-time-budget=20000 --dump-dom https://stephanedenis.github.io/lig-fr/test.html > /tmp/testdom_pub.html 2>/tmp/chrome_pub.err; echo \"exit=$?\"; gr … [420 caractères tronqués]`

  ```
exit=0
id="score-pos">25/25
id="score-neg">12/12
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages.
     37 badge pass">OK
id="detail-family">Lig-FR, Georgia, serif
--- erreurs ---
  ```

### 🤖 Assistant

⏵ Contrôle final : CI sur le nouveau commit, liens publics et propreté du dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git status --short | wc -l; git log --oneline | head -3; echo \"--- CI ---\"; gh run list --repo stephanedenis/lig-fr --limit 2 --json name,status,conclusion,headSha --jq '.[] | \"\\(.name) | \\(.status) | \\(.conclusion) | \\(.headSh … [394 caractères tronqués]`

  ```
0
a0bcc7c Page de test navigateur — ligatures et blocages mesurés à l'exécution
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
--- CI ---
build | completed | success | a0bcc7c
pages build and deployment | completed | success | a0bcc7c
--- urls ---
https://stephanedenis.github.io/lig-fr/test.html                         200
https://stephanedenis.github.io/lig-fr/demo/test.css                     200
https://stephanedenis.github.io/lig-fr/demo/test.js                      200
https://github.com/stephanedenis/lig-fr/blob/main/test.html              200
  ```

### 🤖 Assistant

⏵ Page de test déployée et validée : récapitulatif

## La page

**<https://stephanedenis.github.io/lig-fr/test.html>**

Ajoutée au dépôt (`test.html`, `demo/test.css`, `demo/test.js`), liée depuis la démo et le README.

## Ce qu'elle vérifie

La page teste la police **à l'exécution**, sans outil externe :

1. chargement réel : `document.fonts.load()` puis `document.fonts.check()` ;
2. pour chaque mot, mesure de la largeur avec `font-feature-settings: "liga" 1` et `"liga" 0` dans un élément hors écran ;
3. une ligature doit faire perdre **au moins 3 %** de largeur ; un blocage doit la laisser stable à **2 % près**.

Trois tableaux :

- **25 ligatures** — graphème, mot, son API, largeurs mesurées, écart, état ;
- **12 blocages** — `anne`, `année`, `animal`, `banane`, `bonne`, `pomme`, `une`, `vinyle`, `femme`, `ami`, `bon ami`, `PHARE` ;
- **comparateur libre** — on tape un texte, les deux rendus s'affichent côte à côte avec l'écart mesuré.

Plus un score, un bouton **« Copier le rapport »** et les détails techniques (famille effectivement appliquée, navigateur).

## Validation

Chrome headless sur l'URL publique :

```
Police chargée : 25/25 ligatures, 12/12 blocages.
```

Le seuil est à 3 % et non 5 % parce que `em`/`om` ne font gagner que ~4,8 % sur un mot complet (`temps`, `ombre`) : la ligature est bien active, mais le `m` dilue le gain.

CI verte sur le commit `a0bcc7c`, Pages reconstruit, arbre de travail propre.


## Tour 3

### 👤 Utilisateur

le dédoublement de lettre est à travailler (remplacer le doublage par une diacritique, ou mettre la seconde lettre en exposant?). Pour les lettres collées, pourrait-on coller plus pour superposer les barres verticales et fusionner les vecteurs en quelque-chose de plus propre visuellement?

### 🤖 Assistant

⏵ Deux chantiers : fusion des contours par superposition de hampes, puis traitement du doublage. Je commence par l'outil de fusion booléenne

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/pip -q install skia-pathops 2>&1 | tail -2; .venv/bin/python - <<'PY'\nimport pathops, fontTools\nprint('pathops', getattr(pathops,'__version__','?'))\nfrom fontTools.pens.boolean import BooleanOperation\nimport inspect\npri … [177 caractères tronqués]`

  ```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python3 -m pip install --upgrade pip
pathops 0.9.2
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
ModuleNotFoundError: No module named 'fontTools.pens.boolean'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops, inspect\nprint('Path methods', [m for m in dir(pathops.Path) if not m.startswith('_')])\nprint('op sig', inspect.signature(pathops.op))\nprint('PathOp', list(pathops.PathOp))\nimport fontTool … [222 caractères tronqués]`

  ```
Path methods ['add', 'addPath', 'arcTo', 'area', 'bounds', 'clockwise', 'close', 'conicTo', 'contains', 'contours', 'controlPointBounds', 'convertConicsToQuads', 'cubicTo', 'draw', 'dump', 'fillType', 'firstPoints', 'getPen', 'isConvex', 'lineTo', 'moveTo', 'points', 'quadTo', 'reset', 'reverse', 'rewind', 'segments', 'simplify', 'stroke', 'transform', 'verbs']
op sig (one, two, operator, fix_winding=True, keep_starting_points=True, clockwise=False)
PathOp [<PathOp.DIFFERENCE: 0>, <PathOp.INTERSECTION: 1>, <PathOp.UNION: 2>, <PathOp.XOR: 3>, <PathOp.REVERSE_DIFFERENCE: 4>]
pens []
areaPen.py
basePen.py
boundsPen.py
cairoPen.py
cocoaPen.py
cu2quPen.py
explicitClosingLinePen.py
filterPen.py
freetypePen.py
hashPointPen.py
__init__.py
momentsPen.c
momentsPen.cpython-313-x86_64-linux-gnu.so
momentsPen.py
perimeterPen.py
pointInsidePen.py
pointPen.py
__pycache__
qtPen.py
qu2cuPen.py
quartzPen.py
recordingPen.py
reportLabPen.py
reverseContourPen.py
roundingPen.py
statisticsPen.py
svgPathPen.py
t2CharStringPen.py
teePen.py
transformPen.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops, inspect\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf'); gs=f.getGlyphSet()\np=pathops.Path()\nprint('getPen sig', inspect.signature(p.getPen))\npen=p.getPen()\nprint( … [715 caractères tronqués]`

  ```
getPen sig (glyphSet=None, allow_open_paths=True)
pen methods ['addComponent', 'closePath', 'curveTo', 'endPath', 'lineTo', 'moveTo', 'qCurveTo']
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
TypeError: object of type '_cython_3_2_4limitednofinalize.generator' has no len()
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.pens.ttGlyphPen import TTGlyphPen\nf=TTFont('dist/LigFR-Regular.ttf'); gs=f.getGlyphSet()\ndef mk(name, dx=0):\n    p=pathops.Path(); gs[nam … [565 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 6, in mk
  File "src/python/pathops/_pathops.pyx", line 676, in pathops._pathops.Path.transform
TypeError: must be real number, not tuple
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.pens.ttGlyphPen import TTGlyphPen\nf=TTFont('dist/LigFR-Regular.ttf'); gs=f.getGlyphSet()\ndef mk(name, dx=0):\n    p=pathops.Path(); gs[nam … [556 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 6, in mk
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/ttGlyphSet.py", line 299, in draw
    glyph.draw(pen, self.glyphSet.glyfTable, offset)
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/_g_l_y_f.py", line 1598, in draw
    pen.addComponent(glyphName, transform)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "src/python/pathops/_pathops.pyx", line 1008, in pathops._pathops.PathPen.addComponent
  File "src/python/pathops/_pathops.pyx", line 1010, in pathops._pathops.PathPen.addComponent
TypeError: Missing required glyphSet; can't decompose components
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.pens.ttGlyphPen import TTGlyphPen\nf=TTFont('dist/LigFR-Regular.ttf'); gs=f.getGlyphSet()\ndef mk(name, dx=0):\n    p=pathops.Path(); gs[nam … [612 caractères tronqués]`

  ```
union contours 3 bounds (104.0, -24.0, 1124.0, 1539.0) area 624435
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
AttributeError: 'Glyph' object has no attribute 'xMin'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Prototype de géométrie : détection des hampes verticales et profils de bord sur les contours réels

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfrom fontTools.pens.recordingPen import DecomposingRecordingPen\nf=TTFont('dist/LigFR-Regular.ttf'); gs=f.getGlyphSet()\nfor name in ['n','a','i']:\n    rec=DecomposingRec … [213 caractères tronqués]`

  ```
== n 15
moveTo ((338, 670),)
lineTo ((338, 0),)
lineTo ((158, 0),)
lineTo ((158, 1118),)
lineTo ((331, 1118),)
lineTo ((332, 847),)
lineTo ((307, 847),)
qCurveTo ((358, 1002), (547, 1132))
== a 23
moveTo ((471, -26),)
qCurveTo ((365, -26), (192, 54))
qCurveTo ((90, 414), (166, 534))
qCurveTo ((625, 660), (751, 674))
lineTo ((812, 755),)
qCurveTo ((812, 825), (760, 922))
qCurveTo ((498, 974), (384, 924))
lineTo ((122, 867),)
== i 11
moveTo ((158, 0),)
lineTo ((158, 1118),)
lineTo ((338, 1118),)
lineTo ((338, 0),)
closePath ()
moveTo ((249, 1301),)
qCurveTo ((198, 1301), (124, 1371))
qCurveTo ((124, 1470), (198, 1539))
  ```

### 🤖 Assistant

⏵ Calcul des hampes et des profils de bord, puis prototype de composition par union booléenne

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/geom.py <<'PY'\nfrom __future__ import annotations\nfrom dataclasses import dataclass\nfrom fontTools.pens.recordingPen import DecomposingRecordingPen\n\nSTEPS=8\n\ndef flatten(glyph_set, name):\n    rec=DecomposingRecordin … [4925 caractères tronqués]`

  ```
a   stems=[(903, 178, 0, 559)] left=903 right=903
e   stems=[] left=None right=None
i   stems=[(248, 180, 0, 1118)] left=248 right=248
o   stems=[] left=None right=None
u   stems=[(248, 180, 423, 1118), (964, 178, 0, 1118)] left=248 right=964
p   stems=[(246, 177, -418, 1118)] left=246 right=246
c   stems=[] left=None right=None
g   stems=[(1009, 178, -19, 1118)] left=1009 right=1009
q   stems=[] left=None right=None
n   stems=[(246, 176, 0, 1118), (962, 180, 0, 695)] left=246 right=962
m   stems=[(247, 178, 0, 1118), (897, 180, 0, 730), (1546, 180, 0, 749)] left=247 right=1546
h   stems=[(248, 180, 0, 1490), (962, 181, 0, 695)] left=248 right=962
l   stems=[(248, 180, 0, 1490)] left=248 right=248
r   stems=[(246, 177, 0, 1118)] left=246 right=246
s   stems=[] left=None right=None
t   stems=[] left=None right=None
d   stems=[(1008, 177, 0, 1490)] left=1008 right=1008
b   stems=[(246, 177, 0, 1490)] left=246 right=246
f   stems=[(330, 180, 0, 1227)] left=330 right=330
oe  stems=[] left=None right=None
  ```

### 🤖 Assistant

⏵ Prototype complet : offsets par hampes, union des contours, puis aperçu ASCII des mots clés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/fuse.py <<'PY'\nimport sys; sys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.pens.ttGlyp … [2577 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/tmp/fuse.py", line 59, in <module>
    offs,how,g=compose(lig.sequence)
               ~~~~~~~^^^^^^^^^^^^^^
  File "/tmp/fuse.py", line 55, in compose
    pen=TTGlyphPen(None); m.draw(pen); g=pen.glyph(); g.recalcBounds()
                                                      ~~~~~~~~~~~~~~^^
TypeError: Glyph.recalcBounds() missing 1 required positional argument: 'glyfTable'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/g=pen.glyph(); g.recalcBounds()/g=pen.glyph(); g.recalcBounds(glyf)/' /tmp/fuse.py && PYTHONPATH=/tmp .venv/bin/python /tmp/fuse.py", "description": "Fix recalcBounds and rerun fusion prototype"}`

  ```
ph    offs=[0, 986] ['edge@556'] adv=2197 bbox=(158, 1150)
ch    offs=[0, 905] ['edge@292'] adv=2116 bbox=(104, 1070)
gn    offs=[0, 763] ['stems'] adv=1973 bbox=(104, 1098)
qu    offs=[0, 932] ['edge@408'] adv=2143 bbox=(104, 1096)
eau   offs=[0, 976, 1804] ['edge@260', 'edge@408'] adv=3015 bbox=(90, 1094)
au    offs=[0, 828] ['edge@408'] adv=2039 bbox=(90, 1053)
ai    offs=[0, 655] ['stems'] adv=1151 bbox=(90, 992)
ei    offs=[0, 930] ['edge@500'] adv=1426 bbox=(104, 1094)
eu    offs=[0, 930] ['edge@500'] adv=2141 bbox=(104, 1094)
œu    offs=[0, 1783] ['edge@500'] adv=2994 bbox=(104, 1947)
ou    offs=[0, 960] ['edge@552'] adv=2171 bbox=(104, 1124)
oi    offs=[0, 960] ['edge@552'] adv=1456 bbox=(104, 1124)
an    offs=[0, 656] ['stems'] adv=1866 bbox=(90, 1052)
am    offs=[0, 656] ['stems'] adv=2450 bbox=(90, 1636)
en    offs=[0, 930] ['edge@500'] adv=2140 bbox=(104, 1094)
em    offs=[0, 930] ['edge@500'] adv=2724 bbox=(104, 1636)
in    offs=[0, 2] ['stems'] adv=1212 bbox=(124, 1052)
im    offs=[0, 1] ['stems'] adv=1795 bbox=(124, 1636)
ain   offs=[0, 655, 657] ['stems', 'stems'] adv=1867 bbox=(90, 1052)
ein   offs=[0, 930, 932] ['edge@500', 'stems'] adv=2142 bbox=(104, 1094)
aim  
… [299 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/fuse.py'; s=open(p).read()\ns=s.replace(\"\"\"    if ra and lb:\n        if min(ra[3],lb[3])-max(ra[2],lb[2]) > 0.25*xh:\n            return round(ra[0]-lb[0]), 'stems'\"\"\",\"\"\"    if ra and lb:\n         … [188 caractères tronqués]`

  ```
ph    offs=[0, 986] ['edge@556'] adv=2197 bbox=(158, 1150)
ch    offs=[0, 905] ['edge@292'] adv=2116 bbox=(104, 1070)
gn    offs=[0, 763] ['stems'] adv=1973 bbox=(104, 1098)
qu    offs=[0, 932] ['edge@408'] adv=2143 bbox=(104, 1096)
eau   offs=[0, 976, 1631] ['edge@260', 'stems'] adv=2842 bbox=(90, 1094)
au    offs=[0, 655] ['stems'] adv=1866 bbox=(90, 1053)
ai    offs=[0, 655] ['stems'] adv=1151 bbox=(90, 992)
ei    offs=[0, 930] ['edge@500'] adv=1426 bbox=(104, 1094)
eu    offs=[0, 930] ['edge@500'] adv=2141 bbox=(104, 1094)
œu    offs=[0, 1783] ['edge@500'] adv=2994 bbox=(104, 1947)
ou    offs=[0, 960] ['edge@552'] adv=2171 bbox=(104, 1124)
oi    offs=[0, 960] ['edge@552'] adv=1456 bbox=(104, 1124)
an    offs=[0, 656] ['stems'] adv=1866 bbox=(90, 1052)
am    offs=[0, 656] ['stems'] adv=2450 bbox=(90, 1636)
en    offs=[0, 930] ['edge@500'] adv=2140 bbox=(104, 1094)
em    offs=[0, 930] ['edge@500'] adv=2724 bbox=(104, 1636)
in    offs=[0, 2] ['stems'] adv=1212 bbox=(124, 1052)
im    offs=[0, 1] ['stems'] adv=1795 bbox=(124, 1636)
ain   offs=[0, 655, 657] ['stems', 'stems'] adv=1867 bbox=(90, 1052)
ein   offs=[0, 930, 932] ['edge@500', 'stems'] adv=2142 bbox=(104, 1094)
aim   offs=
… [293 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['in','ai','an','au','eau','ph','chat','beau','montagne','quatre','un']:\n    print('='*14, w)\n    pri … [118 caractères tronqués]`

  ```
============== in
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                            
… [32788 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de la connectivité et des contre-formes des ligatures fusionnées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed 's#TTF=.dist/LigFR-Regular.ttf.#TTF=\"/tmp/fuse.ttf\"#' /tmp/qa2.py > /tmp/qa_fuse.py && PYTHONPATH=src .venv/bin/python /tmp/qa_fuse.py 2>&1 | tail -28", "description": "Run counter/component QA on fusion prototype"}`

  ```
bases: {'a': (1, [np.int64(14423)]), 'c': (1, []), 'e': (1, [np.int64(13632)]), 'g': (1, [np.int64(35159)]), 'h': (1, []), 'i': (2, []), 'm': (1, []), 'n': (1, []), 'o': (1, [np.int64(38032)]), 'oe': (1, [np.int64(13626), np.int64(38032)]), 'p': (1, [np.int64(36756)]), 'q': (1, [np.int64(36769)]), 'u': (1, [])}

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       32464     36756   0.88  <--
ch        1   1     1       33661         0   1.00
gn        1   1     1       31823     35159   0.91
qu        1   1     1       33064     36769   0.90  <--
eau       1   1     2       22570     28055   0.80  <--
au        1   1     2       23784     14423   1.65
ai        2   2     2       25012     14423   1.73
ei        2   2     1       13154     13632   0.96
eu        1   1     2       26364     13632   1.93
œu        1   1     2       46824     51658   0.91
ou        1   1     1       33189     38032   0.87  <--
oi        2   2     1       36570     38032   0.96
an        1   1     2       24109     14423   1.67
am        1   1     2       24232     14423   1.68
en        1   1     2       27066     13632   1.99
em        1   1     2       24372     13632   1.79
… [469 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les fusions créent de nouvelles contre-formes : je localise précisément ces trous avant de décider

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport numpy as np, freetype\nfrom scipy import ndimage\nfrom fontTools.ttLib import TTFont\nf=TTFont('/tmp/fuse.ttf'); order=f.getGlyphOrder(); gid={n:i for i,n in enumerate(order)}\nface=freetype.Face('/tm … [976 caractères tronqués]`

  ```
ph.liga [(32464, (55, 210), (155, 398))]
an.liga [(13338, (75, 213), (171, 294)), (10771, (75, 213), (50, 154))]
ai.liga [(13338, (75, 213), (290, 413)), (11674, (75, 213), (168, 273))]
au.liga [(12110, (75, 213), (171, 290)), (11674, (75, 213), (49, 154))]
un.liga [(32657, (55, 210), (50, 290))]
en.liga [(14832, (71, 226), (188, 293)), (12234, (71, 226), (50, 143))]
om.liga [(30184, (71, 207), (52, 295))]
  ```

### 🤖 Assistant

⏵ Aperçu haute résolution des ligatures une à une pour lire les contre-formes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster\nfrom PIL import Image\ndef art(text):\n    img=raster('/tmp/fuse.ttf', text, True, size=220)\n    inv=img.point(lambda v:25 … [418 caractères tronqués]`

  ```
========== an
                                  ++++#######################+++                          
       ################   +++#######################################++                    
       ##################################################################+                
       #####################################################################+             
       #######################################################################+           
       #########################################################################+         
       ###########################################################################        
       #######################################++++++###############################+      
       ###############################++                ++##########################+     
      +############################+                        +########################+    
     ###########################+                             +#######################+   
    ##########################+                                 #######################   
    ++######################+                                    ######################+  
   
… [26551 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison : union des contours aux recouvrements actuels (sans superposer les hampes) pour préserver les contre-formes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/fuse45.py <<'PY'\nimport sys; sys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.pens.ttGl … [1485 caractères tronqués]`

  ```
saved

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       32464     36756   0.88  <--
ch        1   1     1       33661         0   1.00
gn        1   1     1       31823     35159   0.91
qu        1   1     1       33064     36769   0.90  <--
eau       1   1     2       22570     28055   0.80  <--
au        1   1     2       23784     14423   1.65
ai        2   2     2       25012     14423   1.73
ei        2   2     1       13154     13632   0.96
eu        1   1     2       26364     13632   1.93
œu        1   1     2       46824     51658   0.91
ou        1   1     1       33189     38032   0.87  <--
oi        2   2     1       36570     38032   0.96
an        1   1     2       24109     14423   1.67
am        1   1     2       24232     14423   1.68
en        1   1     2       27066     13632   1.99
em        1   1     2       24372     13632   1.79
in        2   2     0           0         0   1.00
im        2   2     0           0         0   1.00
ain       2   2     2       24109     14423   1.67
ein       2   2     2       27066     13632   1.99
aim       2   2     2       24232     14423   1.68
on        1   1     1       33657     38032   0.88 
… [162 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"TTF=\" /tmp/qa_fuse45.py /tmp/qa_fuse.py | head; cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i \"s#/tmp/fuse.ttf#/tmp/fuse45.ttf#\" /tmp/qa_fuse45.py && grep -n \"TTF=\" /tmp/qa_fuse45.py && PYTHONPATH=src .venv/bin/python /tmp/qa_fuse45.py 2>&1 | tail -27", "des … [40 caractères tronqués]`

  ```
/tmp/qa_fuse45.py:8:TTF="/tmp/fuse45.ttf"
/tmp/qa_fuse.py:8:TTF="/tmp/fuse.ttf"
8:TTF="/tmp/fuse45.ttf"

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       32464     36756   0.88  <--
ch        1   1     1       33661         0   1.00
gn        1   1     1       31823     35159   0.91
qu        1   1     1       33064     36769   0.90  <--
eau       1   1     2       22570     28055   0.80  <--
au        1   1     2       23784     14423   1.65
ai        2   2     2       25012     14423   1.73
ei        2   2     1       13154     13632   0.96
eu        1   1     2       26364     13632   1.93
œu        1   1     2       46824     51658   0.91
ou        1   1     1       33189     38032   0.87  <--
oi        2   2     1       36570     38032   0.96
an        1   1     2       24109     14423   1.67
am        1   1     2       24232     14423   1.68
en        1   1     2       27066     13632   1.99
em        1   1     2       24372     13632   1.79
in        2   2     0           0         0   1.00
im        2   2     0           0         0   1.00
ain       2   2     2       24109     14423   1.67
ein       2   2     2       27066     13632   1.99
aim 
… [260 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && md5sum /tmp/fuse.ttf /tmp/fuse45.ttf && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfor p in ['/tmp/fuse.ttf','/tmp/fuse45.ttf']:\n    f=TTFont(p); g=f['glyf']['an.liga']; h=f['hmtx']['an.liga']\n    print(p, 'conto … [236 caractères tronqués]`

  ```
cc90cdaa204424d73946501f71694606  /tmp/fuse.ttf
b64ab4b91cb8c43238cc2be955673ee3  /tmp/fuse45.ttf
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "<stdin>", line 4, in <genexpr>
AttributeError: 'tuple' object has no attribute 'coordinates'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfor p in ['/tmp/fuse.ttf','/tmp/fuse45.ttf']:\n    f=TTFont(p); g=f['glyf']['an.liga']; h=f['hmtx']['an.liga']\n    print(p, 'contours',g.numberOfContours,'bbox',g.xMin,g. … [129 caractères tronqués]`

  ```
/tmp/fuse.ttf contours 3 bbox 90 1052 adv (1866, 90)
  coords [(471, -26), (566, -26), (700, 30)]
/tmp/fuse45.ttf contours 3 bbox 90 1052 adv (1999, 90)
  coords [(471, -26), (566, -26), (700, 30)]
  ```

### 🤖 Assistant

⏵ Recherche d'un compromis : fusion maximale qui préserve les contre-formes, ligature par ligature

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/tune_union.py <<'PY'\nimport sys; sys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nimport pathops, freetype, numpy as np\nfrom scipy import ndimage\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer im … [4965 caractères tronqués]`

  ```
bases {'a': (1, np.int64(9999)), 'c': (0, 0), 'e': (1, np.int64(9360)), 'g': (1, np.int64(24417)), 'h': (0, 0), 'i': (0, 0), 'm': (0, 0), 'n': (0, 0), 'o': (1, np.int64(26417)), 'oe': (2, np.int64(26417)), 'p': (1, np.int64(25530)), 'q': (1, np.int64(25532)), 'u': (0, 0)}

gr.   choix    avance   base  réduc comps            trous  ratio
ph    ov120      2083   2465   0.85     1 [np.int64(22587)]   0.88
ch    ov120      2003   2381   0.84     1 [np.int64(23382)]   0.00
gn    stem       1973   2466   0.80     1 [np.int64(22099)]   0.91
qu    ov120      2029   2465   0.82     1 [np.int64(22959)]   0.90
eau   ov120      2809   3555   0.79     1 [np.int64(8074), np.int64(7543)]   0.81
au    ov120      1925   2361   0.82     1 [np.int64(8388), np.int64(8079)]   0.84
ai    stem       1151   1646   0.70     2 [np.int64(9212), np.int64(8079)]   0.92
ei    ov120      1346   1690   0.80     2 [np.int64(9015)]   0.96
eu    ov120      2027   2405   0.84     1 [np.int64(9453), np.int64(8802)]   1.01
œu    ov120      2880   3258   0.88     1 [np.int64(23048), np.int64(9361)]   0.87
ou    ov120      2057   2439   0.84     1 [np.int64(23048)]   0.87
oi    ov120      1376   1724   0.80     2 [np.in
… [994 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du choix : à défaut de candidat valide, préserver les contre-formes plutôt que forcer la fusion

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/tune_union.py'; s=open(p).read()\ns=s.replace(\"\"\"    best=None\n    for name,offs in candidates[lig.grapheme]:\n        c,h=metrics(name)\n        largest=h[0] if h else 0\n        adv=offs[-1]+hmtx[seq[-1 … [1341 caractères tronqués]`

  ```
gr.   choix    avance   base  réduc comps            trous  ratio
ph    ov120      2083   2465   0.85     1 [np.int64(22587)]   0.88
ch    ov120      2003   2381   0.84     1 [np.int64(23382)]   0.00
gn    stem       1973   2466   0.80     1 [np.int64(22099)]   0.91
qu    ov120      2029   2465   0.82     1 [np.int64(22959)]   0.90
eau   edge       3015   3555   0.85     1 [np.int64(8074), np.int64(7543)]   0.81
au    stem       1866   2361   0.79     1 [np.int64(8388), np.int64(8079)]   0.84
ai    stem       1151   1646   0.70     2 [np.int64(9212), np.int64(8079)]   0.92
ei    ov120      1346   1690   0.80     2 [np.int64(9015)]   0.96
eu    ov120      2027   2405   0.84     1 [np.int64(9453), np.int64(8802)]   1.01
œu    ov120      2880   3258   0.88     1 [np.int64(23048), np.int64(9361)]   0.87
ou    ov120      2057   2439   0.84     1 [np.int64(23048)]   0.87
oi    ov120      1376   1724   0.80     2 [np.int64(25331)]   0.96
an    stem       1866   2360   0.79     1 [np.int64(9212), np.int64(7468)]   0.92
am    stem       2450   2944   0.83     1 [np.int64(9165), np.int64(7631)]   0.92
en    ov120      2026   2404   0.84     1 [np.int64(10353), np.int64(8415)]   1.11
em    ov
… [720 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Récupération des décalages retenus et construction d'un prototype final fusionné

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat /tmp/chosen.json | python3 -m json.tool | head -60", "description": "Show chosen offsets"}`

  ```
{
    "ph": [
        "ph.liga.ov120",
        [
            0,
            872
        ]
    ],
    "ch": [
        "ch.liga.ov120",
        [
            0,
            792
        ]
    ],
    "gn": [
        "gn.liga.stem",
        [
            0,
            763
        ]
    ],
    "qu": [
        "qu.liga.ov120",
        [
            0,
            818
        ]
    ],
    "eau": [
        "eau.liga.edge",
        [
            0,
            976,
            1804
        ]
    ],
    "au": [
        "au.liga.stem",
        [
            0,
            655
        ]
    ],
    "ai": [
        "ai.liga.stem",
        [
            0,
            655
        ]
    ],
    "ei": [
        "ei.liga.ov120",
        [
            0,
            850
        ]
    ],
    "eu": [
        "eu.liga.ov120",
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/fusefinal.py <<'PY'\nimport sys, json; sys.path.insert(0,'src'); sys.path.insert(0,'/tmp')\nimport pathops\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools. … [1400 caractères tronqués]`

  ```
saved

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       32464     36756   0.88  <--
ch        1   1     1       33661         0   1.00
gn        1   1     1       31823     35159   0.91
qu        1   1     1       33064     36769   0.90  <--
eau       1   1     2       22570     28055   0.80  <--
au        1   1     2       23784     14423   1.65
ai        2   2     2       25012     14423   1.73
ei        2   2     1       13154     13632   0.96
eu        1   1     2       26364     13632   1.93
œu        1   1     2       46824     51658   0.91
ou        1   1     1       33189     38032   0.87  <--
oi        2   2     1       36570     38032   0.96
an        1   1     2       24109     14423   1.67
am        1   1     2       24232     14423   1.68
en        1   1     2       27066     13632   1.99
em        1   1     2       24372     13632   1.79
in        2   2     0           0         0   1.00
im        2   2     0           0         0   1.00
ain       2   2     2       24109     14423   1.67
ein       2   2     2       27066     13632   1.99
aim       2   2     2       24232     14423   1.68
on        1   1     1       33657     38032   0.88 
… [162 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Bug critique : le décalage des composants n'était pas appliqué (toutes les lettres superposées à l'origine). Je vérifie l'API de transformation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops\np=pathops.Path(); p.moveTo((0,0)); p.lineTo((100,0)); p.lineTo((100,100)); p.close()\nprint('before', p.bounds)\np.transform(1,0,0,1,500,0)\nprint('after tuple transform', p.bounds)\nq=pathop … [237 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "src/python/pathops/_pathops.pyx", line 220, in pathops._pathops.Path.moveTo
TypeError: moveTo() takes exactly 2 positional arguments (1 given)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport pathops\np=pathops.Path(); p.moveTo(0,0); p.lineTo(100,0); p.lineTo(100,100); p.close()\nprint('before', p.bounds)\np.transform(1,0,0,1,500,0)\nprint('after transform', p.bounds)\nprint('doc', pathops … [85 caractères tronqués]`

  ```
before (0.0, 0.0, 100.0, 100.0)
after transform (0.0, 0.0, 100.0, 100.0)
doc Path.transform(self, SkScalar scaleX=1, SkScalar skewY=0, SkScalar skewX=0, SkScalar scaleY=1, SkScalar translateX=0, SkScalar translateY=0, SkScalar perspectiveX=0, SkScalar perspectiveY=0, SkScalar perspectiveBias=1) -> Path

Apply 3x3 transformation matrix and return new transformed Path.

SkMatrix stores the values in row-major order:

[ scaleX skewX transX
  skewY scaleY transY
  perspX perspY perspBias ]

However here the first 6 parameters are in column-major order, like
the affine matrix vectors from SVG transform attribute:

[ a c e
  b d f    => [a b c d e f]
  0 0 1 ]

This is so one can easily unpack a 6-tuple as positional arguments
to this method.

>>> p1 = Path()
>>> p1.moveTo(1, 2)
>>> p1.lineTo(3, 4)
>>> affine = (2, 0, 0, 2, 0, 0)
>>> p2 = p1.transform(*affine)
>>> list(p2.segments) == [
...    ('moveTo', ((2.0, 4.0),)),
...    ('lineTo', ((6.0, 8.0),)),
...    ('endPath', ()),
... ]
True
  ```

### 🤖 Assistant

⏵ Correction du bug : `Path.transform` renvoie un nouveau chemin. Je relance la calibration avec les décalages réellement appliqués

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/p\\.transform(1,0,0,1,dx,0)/p=p.transform(1,0,0,1,dx,0)/' /tmp/fuse.py /tmp/fuse45.py /tmp/fusefinal.py /tmp/tune_union.py && grep -n \"transform\" /tmp/tune_union.py /tmp/fuse.py | head", "description": "Assign transformed  … [21 caractères tronqués]`

  ```
/tmp/tune_union.py:56:        p=pathops.Path(); gs[n].draw(p.getPen(glyphSet=gs)); p=p.transform(1,0,0,1,dx,0); paths.append(p)
/tmp/fuse.py:51:        p=pathops.Path(); gs[n].draw(p.getPen(glyphSet=gs)); p=p.transform(1,0,0,1,dx,0); paths.append(p)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=/tmp .venv/bin/python /tmp/tune_union.py 2>&1 | tail -28", "description": "Rerun union tuning with correct offsets"}`

  ```
bases {'a': (1, np.int64(9999)), 'c': (0, 0), 'e': (1, np.int64(9360)), 'g': (1, np.int64(24417)), 'h': (0, 0), 'i': (0, 0), 'm': (0, 0), 'n': (0, 0), 'o': (1, np.int64(26417)), 'oe': (2, np.int64(26417)), 'p': (1, np.int64(25530)), 'q': (1, np.int64(25532)), 'u': (0, 0)}

gr.   choix    avance   base  réduc comps            trous  ratio
ph    ov120      2083   2465   0.85     1 [np.int64(25517)]   1.00
ch    ov120      2003   2381   0.84     1 [np.int64(26953)]   0.00
gn    stem       1973   2466   0.80     1 [np.int64(24406)]   1.00
qu    ov120      2029   2465   0.82     1 [np.int64(25517)]   1.00
eau   ov120      2809   3555   0.79     1 [np.int64(12243), np.int64(10192)]   1.22
au    stem       1866   2361   0.79     1 [np.int64(9998)]   1.00
ai    stem       1151   1646   0.70     2 [np.int64(9998)]   1.00
ei    ov120      1346   1690   0.80     2 [np.int64(12497), np.int64(9359)]   1.34
eu    ov120      2027   2405   0.84     1 [np.int64(12093), np.int64(9359)]   1.29
œu    ov120      2880   3258   0.88     1 [np.int64(26403), np.int64(12090)]   1.00
ou    ov120      2057   2439   0.84     1 [np.int64(26403)]   1.00
oi    ov120      1376   1724   0.80     2 [np.int64(26403)]
… [918 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les hampes se superposent maintenant proprement, contre-formes préservées. Reconstruction et aperçu ASCII

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=/tmp .venv/bin/python /tmp/fusefinal.py && sed 's#/tmp/fuse45.ttf#/tmp/fusefinal.ttf#' /tmp/qa_fuse45.py > /tmp/qa_final.py && PYTHONPATH=src .venv/bin/python /tmp/qa_final.py 2>&1 | tail -27", "description": "Rebuild final … [26 caractères tronqués]`

  ```
saved

gr.   comps att trous  surf_trous  surf_att  ratio
ph        1   1     1       36740     36756   1.00
ch        1   1     1       38760         0   1.00
gn        1   1     1       35138     35159   1.00
qu        1   1     1       36747     36769   1.00
eau       1   1     4       60272     28055   2.15
au        1   1     1       14422     14423   1.00
ai        2   2     1       14422     14423   1.00
ei        2   2     2       31535     13632   2.31
eu        1   1     2       30957     13632   2.27
œu        1   1     3       68974     51658   1.34
ou        1   1     1       38022     38032   1.00
oi        2   2     1       38022     38032   1.00
an        1   1     1       14422     14423   1.00
am        1   1     1       14422     14423   1.00
en        1   1     2       30908     13632   2.27
em        1   1     2       30908     13632   2.27
in        2   2     0           0         0   1.00
im        2   2     0           0         0   1.00
ain       2   2     1       14422     14423   1.00
ein       2   2     2       31535     13632   2.31
aim       2   2     1       14422     14423   1.00
on        1   1     1       38022     38032   1.00
om        1   1     
… [132 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['an','ai','au','un','ph','chat','beau','eau','om','quatre']:\n    print('='*14, w)\n    print(ascii_ar … [122 caractères tronqués]`

  ```
============== an
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                            
… [30608 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Les ligatures sont maintenant réellement soudées et lisibles. Contrôle de mots complets avant intégration

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['en','enfant','plein','montagne','maison','bonjour','in','ain']:\n    print('='*14, w)\n    print(asci … [119 caractères tronqués]`

  ```
============== en
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                
… [19197 caractères tronqués]
  ```

### 🤖 Assistant

⏵ La fusion est validée visuellement. Je fige les stratégies par ligature et j'intègre le moteur au projet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/chosen.json'))\nfor k,(name,offs) in d.items():\n    print(f'{k:5} {name.split(\".\")[-1]:8} {offs}')\nPY", "description": "List chosen join strategies"}`

  ```
ph    ov120    [0, 872]
ch    ov120    [0, 792]
gn    stem     [0, 763]
qu    ov120    [0, 818]
eau   ov120    [0, 884, 1598]
au    stem     [0, 655]
ai    stem     [0, 655]
ei    ov120    [0, 850]
eu    ov120    [0, 816]
œu    ov120    [0, 1669]
ou    ov120    [0, 846]
oi    ov120    [0, 880]
an    stem     [0, 656]
am    stem     [0, 656]
en    ov120    [0, 816]
em    ov120    [0, 816]
in    stem     [0, 2]
im    stem     [0, 1]
ain   stem     [0, 655, 657]
ein   ov120    [0, 850, 947]
aim   stem     [0, 655, 656]
on    ov120    [0, 846]
om    ov120    [0, 846]
un    stem     [0, 718]
um    stem     [0, 718]
  ```

### 🤖 Assistant

⏵ Intégration du moteur de fusion au projet : géométrie, strategy par ligature, union booléenne

- **write** `{"content": "\"\"\"Géométrie des glyphes : profils de bord, hampes verticales, union.\n\nLe dessin des ligatures repose sur deux idées :\n\n1. **Superposer les hampes.** Quand deux lettres ont une hampe verticale au\n   contact (``a``+``n``, ``u``+``n``, ``i``+``n``…), on décale la seconde pour\n    … [10555 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/geometry.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace('''# Recouvrement des lettres à l'intérieur d'un glyphe lié, en unités de police\n# (Inter : 2048 unités/em). Un léger recouvrement suffit à souder les lettres ;\ … [1488 caractères tronqués]`

  ```
# autres ligatures utilisent un recouvrement de boîtes englobantes.
STEM_JOINS = frozenset(
    {"gn", "au", "ai", "an", "am", "in", "im", "ain", "aim", "un", "um"}
)

# Recouvrement des lettres sans hampe commune, en unités de police
# (Inter : 2048 unités/em). 120 soude franchement sans fermer les contre-formes.
OVERLAP = 120

# Consonnes dont le doublage est traité par une marque de gémination :
# nn, mm, ll, ss, tt, pp, rr, bb, cc, dd, ff, gg, zz.
GEMINATION = "bcdfglmnprstz"

# Épaisseur de la barre de gémination (sous la lettre, ou au-dessus pour les
# descendantes comme p, q, g).
GEMINATION_THICKNESS = 110
GEMINATION_GAP = 70


def by_grapheme() -> dict[str, Ligature]:
    return {lig.grapheme: lig for lig in LIGATURES}


def sorted_for_feature() -> list[Ligature]:
    """Les séquences les plus longues d'abord (``ain`` avant ``ai``)."""
    return sorted(LIGATURES, key=lambda lig: (-len(lig.sequence), lig.grapheme))


def uses_stem_join(lig: Ligature) -> bool:
    return lig.grapheme in STEM_JOINS
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", "offset": 1, "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py</path>
<type>file</type>
<content>
1: """Construction de la police Lig-FR à partir d'Inter.
2: 
3: Le script :
4: 
5: 1. instancie la variable Inter à ``wght=400`` et ``opsz=14`` ;
6: 2. renomme la famille en ``Lig-FR`` (la police reste sous SIL OFL 1.1) ;
7: 3. crée les glyphes liés (``ph.liga``, ``eau.liga``…) par composition des
8:    lettres de base, avec un léger recouvrement ;
9: 4. ajoute des doublons ``n.nonnasal`` / ``m.nonnasal`` et une passe
10:    contextuelle qui empêche la ligature des nasales quand elles ne sont pas
11:    nasales (``anne``, ``animal``, ``bonne``, ``bon ami``…) ;
12: 5. compile la fonction OpenType ``liga`` ;
13: 6. sous-ensemble la police au latin, aux accents et à la ponctuation française ;
14: 7. écrit ``dist/LigFR-Regular.ttf`` et ``dist/LigFR-Regular.woff2``.
15: """
16: 
17: from __future__ import annotations
18: 
19: import argparse
20: import copy
21: import json
22: from datetime import datetime, timezone
23: from pathlib import Path
24: 
25: from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
26: from fontTools.subset import Options, Subsetter
27: from fo
… [3322 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", "limit": 160, "offset": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py</path>
<type>file</type>
<content>
120:     for record in list(name.names):
121:         if record.nameID in drop:
122:             name.names.remove(record)
123: 
124:     copyright_notice = (
125:         "Copyright 2026 Stéphane Denis. "
126:         "Dérivé d'Inter, Copyright 2016 The Inter Project Authors "
127:         "(https://github.com/rsms/inter), sous SIL Open Font License 1.1."
128:     )
129:     records = {
130:         0: copyright_notice,
131:         1: FAMILY,
132:         2: STYLE,
133:         3: f"{VERSION};LIGF;{PS_NAME}",
134:         4: f"{FAMILY} {STYLE}",
135:         5: f"Version {VERSION}",
136:         6: PS_NAME,
137:         13: (
138:             "This Font Software is licensed under the SIL Open Font License, "
139:             "Version 1.1. This license is available with a FAQ at "
140:             "https://openfontlicense.org"
141:         ),
142:         14: "https://openfontlicense.org",
143:         16: FAMILY,
144:         17: STYLE,
145:     }
146:     for name_id, value in records.items():
147:         name.setName(value, name_id, 3, 1, 0x409)  # Windows, Unicode, angla
… [5316 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\n\ns=s.replace('''1. instancie la variable Inter à ``wght=400`` et ``opsz=14`` ;\n2. renomme la famille en ``Lig-FR`` (la police reste sous SIL OFL 1.1) ;\n3. crée les glyphes … [11133 caractères tronqués]`

  ```
10:   marque de gémination, dans la fonction ``clig`` ;
14:6. compile les fonctions OpenType ``clig`` et ``liga`` ;
54:VERSION = "0.200"
89:    "clig",
188:def add_ligature_glyphs(font: TTFont) -> None:
246:def add_gemination_glyphs(font: TTFont) -> None:
265:def feature_text() -> str:
283:feature clig {{
285:}} clig;
339:def merge_features(destination: TTFont, source: TTFont, tags: tuple[str, ...]) -> None:
419:    merge_features(font, twin, ("clig", "liga"))
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='pyproject.toml'; s=open(p).read()\ns=s.replace('version = \"0.1.0\"','version = \"0.2.0\"')\ns=s.replace('dependencies = [\\n  \"fonttools>=4.50\",\\n  \"brotli>=1.1\",\\n]','dependencies = [\\n  \"fonttools>=4.50 … [495 caractères tronqués]`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 472, in main
    build(args.base, args.out, do_subset=not args.no_subset)
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 414, in build
    font = _prepare_font(base_font)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 313, in _prepare_font
    add_gemination_glyphs(font)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 251, in add_gemination_glyphs
    if letter not in hmtx:
       ^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/_h_m_t_x.py", line 161, in __getitem__
    return self.metrics[glyphName]
           ~~~~~~~~~~~~^^^^^^^^^^^
KeyError: 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/if letter not in hmtx:/if letter not in glyf:/' src/ligfr/build.py && .venv/bin/python tools/build.py 2>&1 | tail -12", "description": "Fix hmtx membership test and rebuild"}`

  ```
dist/LigFR-Regular.ttf  (117 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
997 glyphes, 25 ligatures
demo/ligatures.js
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; f=TTFont(P); order=f.getGlyphOrder()\nprint('GSUB features', [(r.FeatureTag,r.Feature.LookupListIndex) for r in f['GSUB … [776 caractères tronqués]`

  ```
GSUB features [('calt', [8, 9, 12, 13]), ('ccmp', [0, 2]), ('dlig', [15, 19]), ('locl', [5]), ('locl', [4]), ('locl', [3]), ('clig', [20]), ('liga', [21, 23])]
lookups 24
phare      ['ph.liga', 'a', 'r', 'e']
enfant     ['en.liga', 'f', 'an.liga', 't']
anne       ['a', 'n.gem', 'e']
année      ['a', 'n.gem', 'eacute', 'e']
bonne      ['b', 'o', 'n.gem', 'e']
femme      ['f', 'e', 'm.gem', 'e']
ville      ['v', 'i', 'l.gem', 'e']
attendre   ['a', 't.gem', 'en.liga', 'd', 'r', 'e']
appeler    ['a', 'p.gem', 'e', 'l', 'e', 'r']
arriver    ['a', 'r.gem', 'i', 'v', 'e', 'r']
addition   ['a', 'd.gem', 'i', 't', 'i', 'on.liga']
abbaye     ['a', 'b.gem', 'a', 'y', 'e']
accident   ['a', 'c.gem', 'i', 'd', 'en.liga', 't']
affaire    ['a', 'f.gem', 'ai.liga', 'r', 'e']
jazz       ['j', 'a', 'z.gem']
pomme      ['p', 'o', 'm.gem', 'e']
animal     ['a', 'n.nonnasal', 'i', 'm.nonnasal', 'a', 'l']
bon ami    ['b', 'o', 'n.nonnasal', 'space', 'a', 'm.nonnasal', 'i']
bon jour   ['b', 'on.liga', 'space', 'j', 'ou.liga', 'r']
in         ['in.liga']
ain        ['ain.liga']
eau        ['eau.liga']
chat       ['ch.liga', 'a', 't']
bonne sans clig ['b', 'o', 'n.nonnasal', 'n', 'e']
bonne sans rien ['b', 
… [19 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Le doublage fonctionne. Contrôle visuel des marques de gémination dans les mots

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['bonne','femme','ville','appeler','année','attendre']:\n    print('='*12, w)\n    print(ascii_art(rast … [102 caractères tronqués]`

  ```
============ bonne
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
        .:.                                                             
        +@*                                                             
        =@*   ..            ..             ..            ...            
        =@*-#%%%@#-     .+%%%%%%+.    *@=+#%%@%+      -#%%%%%#:         
        +@@*:   :#@*   -@@=.  .=@@-   *@%=.  .*@#    #@+.   :#@+        
        =@%       %@-  @@:      :@@   *@+      @@.  =@#::::::-@@.       
        =@*       #@= .@@        @@.  *@=     .@@.  *@%#######**:       
        =@@.     .@@:  %@=      =@%   *@=     .@@.  -@#                 
        +@%#=
… [8210 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour des tests : ligatures simples fusionnées, gémination par défaut, désactivation par `clig`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace(\"from ligfr.build import DEMO_HEADER, build, demo_js\\nfrom ligfr.table import LIGATURES\", \"from ligfr.build import DEMO_HEADER, build, demo_js\\nfrom ligfr.ta … [4382 caractères tronqués]`

  ```
>       assert shaper.shape(word) == expected
E       AssertionError: assert ['au.liga', 's.gem', 'i'] == ['au.liga', 's', 's', 'i']
E         
E         At index 1 diff: 's.gem' != 's'
E         Right contains one more item: 'i'
E         Use -v to get more diff

tests/test_font.py:95: AssertionError
_________________________________ test_version _________________________________

font = <fontTools.ttLib.ttFont.TTFont object at 0x7fbae93a2210>

    def test_version(font: TTFont) -> None:
>       assert font["head"].fontRevision == pytest.approx(0.1, abs=0.001)
E       assert 0.1999969482421875 == 0.1 ± 0.001
E         
E         comparison failed
E         Obtained: 0.1999969482421875
E         Expected: 0.1 ± 0.001

tests/test_font.py:194: AssertionError
=========================== short test summary info ============================
FAILED tests/test_font.py::test_longest_match[aussi-expected1] - AssertionErr...
FAILED tests/test_font.py::test_version - assert 0.1999969482421875 == 0.1 ± ...
2 failed, 112 passed in 7.51s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('(\"aussi\", [\"au.liga\", \"s\", \"s\", \"i\"]),','(\"aussi\", [\"au.liga\", \"s.gem\", \"i\"]),')\ns=s.replace('assert font[\"head\"].fontRevision == pytest.app … [214 caractères tronqués]`

  ```
........................................................................ [ 63%]
..........................................                               [100%]
  ```

### 🤖 Assistant

⏵ La page de test couvre maintenant le doublage : mesure de `clig` et tableau dédié

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='test.html'; s=open(p).read()\ns=s.replace('''      Cette page vérifie que la police se charge et que chaque ligature se forme\n      <em>dans votre navigateur</em>. La méthode : mesurer la largeur du même mot\n    … [2643 caractères tronqués]`

  ```
41:        <strong id="score-gem">—</strong>
98:      <h2>3. Le doublage des consonnes</h2>
116:          <tbody id="tbody-gem"></tbody>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/test.js'; s=open(p).read()\ns=s.replace('''  const NEGATIVE = [''','''  const DOUBLING = [\n    [\"bonne\", \"nn\"],\n    [\"année\", \"nn\"],\n    [\"femme\", \"mm\"],\n    [\"pomme\", \"mm\"],\n    [\"ville … [4049 caractères tronqués]`

  ```
js ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"lastSummary\\|scoreGem\\|score-gem\\|FontFaceSet\" demo/test.js | head -20; grep -n \"tbody-gem\\|score-gem\" test.html", "description": "Inspect test.js summary handling"}`

  ```
47:    scoreGem: $("score-gem"),
64:  let lastSummary = { pos: "—", neg: "—" };
120:      setStatus("error", "Ce navigateur n'expose pas l'API FontFaceSet : test impossible.");
123:      els.scoreGem.textContent = "—";
198:    lastSummary = {
203:    els.scorePos.textContent = lastSummary.pos;
204:    els.scoreNeg.textContent = lastSummary.neg;
205:    els.scoreGem.textContent = lastSummary.gem;
219:          ? `Police chargée : ${lastSummary.pos} ligatures, ${lastSummary.neg} blocages, ${lastSummary.gem} doublages.`
263:      `Ligatures : ${lastSummary.pos}`,
264:      `Blocages : ${lastSummary.neg}`,
265:      `Doublages : ${lastSummary.gem}`,
41:        <strong id="score-gem">—</strong>
116:          <tbody id="tbody-gem"></tbody>
  ```

### 🤖 Assistant

⏵ Ajout de la bascule « Doublage » dans la démo et finition de la page de test

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/test.js'; s=open(p).read()\ns=s.replace('let lastSummary = { pos: \"—\", neg: \"—\" };','let lastSummary = { pos: \"—\", neg: \"—\", gem: \"—\" };')\nopen(p,'w').write(s)\n\np='index.html'; s=open(p).read()\n … [3395 caractères tronqués]`

  ```
js ok
  ```

### 🤖 Assistant

⏵ Tests Python puis validation de la page de test dans Chrome headless avec le doublage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python -m pytest -q 2>&1 | tail -3; (python3 -m http.server 8125 >/tmp/http3.log 2>&1 & echo $! > /tmp/http3.pid) && sleep 1 && rm -rf /tmp/ligfr-chrome4 && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox  … [530 caractères tronqués]`

  ```
........................................................................ [ 63%]
..........................................                               [100%]
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages.
     50 badge pass">OK
  ```

### 🤖 Assistant

⏵ Documentation : fusion par hampes, union des contours, doublage par gémination

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && ls -l dist && grep -n \"Kio\\|glyphes\\|recouvrement\\|Démo\\|Tester dans\\|Comment ça marche\\|Limites assumées\\|doubl\" README.md | head -30", "description": "Locate README sections to update"}`

  ```
total 164
-rw-r--r--. 1 stephane stephane 120316  3 déc 14:55 LigFR-Regular.ttf
-rw-r--r--. 1 stephane stephane  42536  3 déc 14:55 LigFR-Regular.woff2
15:> **Démo :** <https://stephanedenis.github.io/lig-fr/> — bascule des ligatures,
83:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (40 Kio) et
84:`LigFR-Regular.ttf` (111 Kio). La police est sous-ensemble au latin, aux accents
92:## Comment ça marche
98:   base sont posées avec un léger recouvrement — 45 unités pour deux lettres,
104:4. **Contexte nasal.** Un doublon `n.nonnasal` / `m.nonnasal` est substitué
110:   combinants, la ponctuation et l'euro ; les 984 glyphes restants pèsent 40 Kio
119:## Limites assumées
137:## Tester dans le navigateur
173:recouvrements, même police.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "offset": 60, "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md</path>
<type>file</type>
<content>
60: | `um` | /œ̃/ | parfum | |
61: 
62: ## Utilisation
63: 
64: ```css
65: @font-face {
66:   font-family: "Lig-FR";
67:   src: url("dist/LigFR-Regular.woff2") format("woff2");
68:   font-weight: 400;
69:   font-display: swap;
70: }
71: 
72: .texte {
73:   font-family: "Lig-FR", system-ui, sans-serif;
74:   font-feature-settings: "liga" 1; /* actif par défaut */
75: }
76: 
77: /* Pour lire sans ligatures */
78: .texte.sans-ligatures {
79:   font-feature-settings: "liga" 0;
80: }
81: ```
82: 
83: Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (40 Kio) et
84: `LigFR-Regular.ttf` (111 Kio). La police est sous-ensemble au latin, aux accents
85: français et à la ponctuation utile.
86: 
87: Les ligatures sont une substitution de rendu. Le texte sélectionné, copié,
88: indexé ou lu par un lecteur d'écran reste `phare`, `beau`, `enfant` — jamais une
89: transcription. C'est aussi ce qui permet de les désactiver sans perdre une
90: lettre.
91: 
92: ## Comment ça marche
93: 
94: 1. **Base.** [Inter](https://github.com/rsms/inter) est instanciée à
95:    `wght=400` et `opsz=14`, 
… [4144 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''| `um` | /œ̃/ | parfum | |\n\n## Utilisation''','''| `um` | /œ̃/ | parfum | |\n\n## Le doublage des consonnes\n\nUne consonne doublée note un seul son. Lig-FR la réduit … [6333 caractères tronqués]`

  ```
62:## Le doublage des consonnes
103:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (42 Kio) et
117:2. **Hampes superposées.** Quand deux lettres ont une hampe verticale au
139:   combinants, la ponctuation et l'euro ; les 997 glyphes restants pèsent 42 Kio
178:La page couvre 25 ligatures, 12 blocages et 13 doublages.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='docs/phonologie.md'; s=open(p).read()\nold=s[s.index('## Dessin des ligatures'):s.index('## Ajouter un graphème')]\nnew='''## Dessin des ligatures\n\nChaque ligature est un **glyphe simple** dont les contours ont  … [2965 caractères tronqués]`

  ```
109:## Dessin des ligatures
113:1. **Hampes superposées.** Pour `an`, `am`, `ai`, `au`, `gn`, `in`, `im`, `ain`,
122:3. **Union booléenne.** Les contours sont réunis avec skia-pathops. Le résultat
134:## Le doublage des consonnes
  ```

### 🤖 Assistant

⏵ Finitions de la démo : échantillon avec doublage, bascules fiables, version 0.2

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('''        Le chat de la voisine dort sur le toit. Les enfants chantent dans la\n        montagne et le beau temps revient. Un pain, un vin, un parfum&nbsp;:\n        tou … [2338 caractères tronqués]`

  ```
reproductible
........................................................................ [ 63%]
..........................................                               [100%]
  ```

### 🤖 Assistant

⏵ Validation navigateur de la démo et de la page de test après les changements

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8126 >/tmp/http4.log 2>&1 & echo $! > /tmp/http4.pid) && sleep 1 && rm -rf /tmp/chr-demo /tmp/chr-test && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr-demo --virtu … [784 caractères tronqués]`

  ```
id="sample" contenteditable="true" spellcheck="false" style="font-feature-settings: &quot;liga&quot;, &quot;clig&quot;;"
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages.
--- erreurs ---
  ```

### 🤖 Assistant

⏵ Commit de la version 0.2 : fusion des hampes et doublage géminé

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/<strong>Lig-FR<\\/strong> 0.1 — dérivé/<strong>Lig-FR<\\/strong> 0.2 — dérivé/' index.html && grep -o 'Lig-FR</strong> 0\\.[0-9]' index.html && git status --short && echo \"---\" && git diff --stat | tail -5", "description": … [42 caractères tronqués]`

  ```
Lig-FR</strong> 0.2
 M README.md
 M demo/app.js
 M demo/style.css
 M demo/test.css
 M demo/test.js
 M dist/LigFR-Regular.ttf
 M dist/LigFR-Regular.woff2
 M docs/phonologie.md
 M index.html
 M pyproject.toml
 M requirements.txt
 M src/ligfr/__init__.py
 M src/ligfr/build.py
 M src/ligfr/table.py
 M test.html
 M tests/test_font.py
?? src/ligfr/geometry.py
---
 src/ligfr/build.py       | 168 ++++++++++++++++++++++++++++++++++-------------
 src/ligfr/table.py       |  31 +++++----
 test.html                |  43 ++++++++++--
 tests/test_font.py       |  85 +++++++++++++++++++++---
 16 files changed, 459 insertions(+), 128 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.2 — hampes superposées, contours fusionnés, doublage géminé\" -m \"Les ligatures ne sont plus des composites superposés : les hampes verticales\nsont superposées (an, ai, am, au, gn, in, im, a … [665 caractères tronqués]`

  ```
86d2b70 Lig-FR 0.2 — hampes superposées, contours fusionnés, doublage géminé
a0bcc7c Page de test navigateur — ligatures et blocages mesurés à l'exécution
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
  ```

### 🤖 Assistant

⏵ Push de la 0.2 et suivi du déploiement Pages / CI

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); echo \"pages: $s\"; [ \"$s\" = \"built\" ] && break; sleep 6; done; curl -s -o /dev/null -w  … [134 caractères tronqués]`

  ```
pushed
pages: built
test.html: 200
  ```

### 🤖 Assistant

⏵ Validation de la page publique 0.2 et de la CI avec la nouvelle dépendance

- **bash** `{"command": "rm -rf /tmp/chr-pub2 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr-pub2 --virtual-time-budget=20000 --dump-dom https://stephanedenis.github.io/lig-fr/test.html > /tmp/pub_test2.html 2>/tmp/pub2.err; echo \"exit=$?\"; grep -o 'id=\"score- … [441 caractères tronqués]`

  ```
exit=0
id="score-pos">25/25
id="score-neg">12/12
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages.
--- ci ---
queued  86d2b70
completed success a0bcc7c
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh api repos/stephanedenis/lig-fr/pages/builds --jq '.[0:3][] | \"\\(.status) | \\(.commit[0:7]) | \\(.created_at)\"'; echo \"--- workflow ---\"; gh run list --repo stephanedenis/lig-fr --workflow pages-build-deployment --limit 2 --js … [139 caractères tronqués]`

  ```
building | 86d2b70 | 2026-12-03T19:58:37Z
built | a0bcc7c | 2026-12-03T16:26:43Z
built | 6c6ad39 | 2026-12-03T13:59:03Z
--- workflow ---
queued  86d2b70
completed success a0bcc7c
  ```

### 🤖 Assistant

⏵ Le déploiement 0.2 est encore en cours : j'attends Pages et la CI

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.commit[0:7]' 2>/dev/null); echo \"pages: $s $c\"; [ \"$s\ … [347 caractères tronqués]`

  ```
pages: building 86d2b70
pages: built 86d2b70
--- ci ---
ci: in_progress 
ci: completed success
  ```

### 🤖 Assistant

⏵ Vérification finale de la 0.2 publique, puis release

- **bash** `{"command": "rm -rf /tmp/chr-pub3 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr-pub3 --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?v=2\" > /tmp/pub_test3.html 2>/tmp/pub3.err; grep -o 'id=\"score-pos\">[^<] … [733 caractères tronqués]`

  ```
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages.
--- taille woff2 ---
42536
--- demo ---
id="sample" contenteditable="true" spellcheck="false" style="font-feature-settings: &quot;liga&quot;, &quot;clig&quot;;"
  ```

### 🤖 Assistant

⏵ La 0.2 est en ligne et validée. Création de la release

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.2.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.2 — hampes soudées, doublage marqué\" --notes \"Deux changements de dessin.\n\n**Hampes superposées.** Les ligatur … [1085 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.2.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
  ```

### 🤖 Assistant

⏵ Test d'un clone propre de la 0.2 : construction, tests, empreintes identiques

- **bash** `{"command": "rm -rf /tmp/ligfr-clone2 && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone2 && cd /tmp/ligfr-clone2 && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m pytest -q 2> … [244 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (117 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
997 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 63%]
..........................................                               [100%]
e1b926b00390a92735673e73cb03e99d53b2dc9a6f21ce4d9b124d103837ec1e  dist/LigFR-Regular.ttf
4d7bdb87dd31c273900dac52e3e88802ce60ab65d03bae57661b23370ccc997f  dist/LigFR-Regular.woff2
e1b926b00390a92735673e73cb03e99d53b2dc9a6f21ce4d9b124d103837ec1e  dist/LigFR-Regular.ttf
4d7bdb87dd31c273900dac52e3e88802ce60ab65d03bae57661b23370ccc997f  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ Contrôle final de l'état public et du dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git status --short | wc -l; git log --oneline | head -3; echo \"--- urls ---\"; for u in https://github.com/stephanedenis/lig-fr https://stephanedenis.github.io/lig-fr/ https://stephanedenis.github.io/lig-fr/test.html https://github.c … [342 caractères tronqués]`

  ```
0
86d2b70 Lig-FR 0.2 — hampes superposées, contours fusionnés, doublage géminé
a0bcc7c Page de test navigateur — ligatures et blocages mesurés à l'exécution
6c6ad39 Lig-FR 0.1 — vingt-cinq ligatures françaises, un symbole un son
--- urls ---
https://github.com/stephanedenis/lig-fr                          200
https://stephanedenis.github.io/lig-fr/                          200
https://stephanedenis.github.io/lig-fr/test.html                 200
https://github.com/stephanedenis/lig-fr/releases/tag/v0.2.0      200
--- ci ---
completed success
  ```

### 🤖 Assistant

⏵ Les deux chantiers sont livrés en 0.2 : je récapitule les choix et les liens

## 1. Le doublage

J'ai retenu **la diacritique** plutôt que l'exposant, parce qu'elle va dans le sens « un symbole, un son » : une lettre, une marque.

- `nn`, `mm`, `ll`, `ss`, `tt`, `pp`, `rr`, `bb`, `cc`, `dd`, `ff`, `gg`, `zz` deviennent **une lettre + une barre de gémination**.
- Barre **sous** la lettre ; **au-dessus** pour les descendantes `g`, `p`, `q`.
- C'est la fonction OpenType **`clig`**, active par défaut : `bonne` → un seul `n` marqué, `femme` → un seul `m`, `ville` → un seul `l`.
- `clig` passe **avant** `liga` : `nn` devient `n.gem`, donc `on` ne peut plus se lier dans `bonne` — ce qui est justement la prononciation correcte. Même chose pour `femme` (`em`), `pomme` (`om`), `année` (`an`).
- Désactivation : `font-feature-settings: "clig" 0` retrouve les deux lettres, sans toucher aux ligatures.

L'option **seconde lettre en exposant** n'est pas implémentée ; elle pourrait devenir un `ss01` alternatif si tu veux comparer les deux traitements.

## 2. La fusion des lettres collées

Les ligatures ne sont plus des composites superposés :

- **Hampes superposées** pour `an`, `ai`, `am`, `au`, `gn`, `in`, `im`, `ain`, `aim`, `un`, `um` : la hampe de la seconde lettre est décalée sur l'axe de celle de la première — une seule barre verticale au lieu de deux. `in` devient un `n` dont la hampe porte le point du `i`.
- **Union booléenne** de tous les contours (skia-pathops) : plus de double trait, plus de composants qui se chevauchent, un seul contour propre.
- Les autres paires se recouvrent de 120 unités.
- Contrôle : les contre-formes fermées de `a`, `o`, `p`, `q`, `g`, `œ` sont conservées à 100 % quand les hampes sont soudées.
- Reste la fermeture d'aperture de `en`, `em`, `eu`, `œu`, `ch` : la soudure ferme le `e`/`c` et crée un creux supplémentaire. C'est documenté, et c'est la prochaine chose à travailler si tu veux pousser plus loin (une encoche booléenne pourrait rouvrir l'aperture).

## En ligne

- **Dépôt** : <https://github.com/stephanedenis/lig-fr>
- **Démo** : <https://stephanedenis.github.io/lig-fr/> (bascule « Doublage » ajoutée)
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages**
- **Release v0.2.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.2.0>

Vérifications : 114 tests Python, CI verte, clone propre reconstruit à l'identique (mêmes SHA-256), WOFF2 42 Kio / TTF 117 Kio, 997 glyphes.


## Tour 4

### 👤 Utilisateur

bien, maintenant mettre les lettres muettes en exposant ou indice afin de réduire leur importance. la barre de dédoublement est trop près de la lettre, elle ne devrait pas toucher (serait-il préférable de mettre deux points au lieu d'une ligne?)

### 🤖 Assistant

⏵ Deux points de gémination (écartés de la lettre) et lettres muettes en exposant via `ss02`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace('''# Épaisseur de la barre de gémination (sous la lettre, ou au-dessus pour les\n# descendantes comme p, q, g).\nGEMINATION_THICKNESS = 110\nGEMINATION_GAP = 70'' … [2063 caractères tronqués]`

  ```
86:GEMINATION_DOT_DIAMETER = 110
87:GEMINATION_DOT_SPACING = 210
92:SILENT_LETTERS = "estdxpzc"
250:def draw_dot(pen, cx: float, cy: float, diameter: float, segments: int = 16) -> None:
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"draw_capsule\\|GEMINATION\\|def feature_text\\|feature_text(twin)\\|merge_features(font\\|add_gemination\\|LAYOUT_FEATURES\\|VERSION =\\|from .geometry\\|from .table\" src/ligfr/build.py | head -30", "description": "Locate b … [28 caractères tronqués]`

  ```
37:from .geometry import Geometry, draw_capsule, overlap_offsets, stem_offsets, union_glyph
38:from .table import (
39:    GEMINATION,
40:    GEMINATION_GAP,
41:    GEMINATION_THICKNESS,
54:VERSION = "0.200"
86:LAYOUT_FEATURES = [
232:        center_y = x_height + GEMINATION_GAP + GEMINATION_THICKNESS / 2
234:        center_y = -GEMINATION_GAP - GEMINATION_THICKNESS / 2
239:    draw_capsule(pen, x0, x1, center_y, GEMINATION_THICKNESS)
246:def add_gemination_glyphs(font: TTFont) -> None:
250:    for letter in GEMINATION:
265:def feature_text() -> str:
272:        f"  sub {letter} {letter} by {letter}.gem;" for letter in GEMINATION
279:lookup GEMINATION {{
281:}} GEMINATION;
284:  lookup GEMINATION;
313:    add_gemination_glyphs(font)
394:    options.layout_features = LAYOUT_FEATURES
419:    merge_features(font, twin, ("clig", "liga"))
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", "limit": 100, "offset": 215}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py</path>
<type>file</type>
<content>
215:             glyph.xMin,
216:         )
217: 
218: 
219: def _geminated_glyph(font: TTFont, letter: str):
220:     """Lettre + barre de gémination (sous la lettre, ou au-dessus)."""
221:     glyf = font["glyf"]
222:     glyph_set = font.getGlyphSet()
223:     pen = TTGlyphPen(None)
224:     recording = DecomposingRecordingPen(glyph_set)
225:     glyph_set[letter].draw(recording)
226:     recording.replay(pen)
227: 
228:     advance = font["hmtx"][letter][0]
229:     x_height = font["OS/2"].sxHeight
230:     descender = glyf[letter].yMin < -120
231:     if descender:
232:         center_y = x_height + GEMINATION_GAP + GEMINATION_THICKNESS / 2
233:     else:
234:         center_y = -GEMINATION_GAP - GEMINATION_THICKNESS / 2
235: 
236:     width = min(0.55 * advance, 640)
237:     x0 = advance / 2 - width / 2
238:     x1 = advance / 2 + width / 2
239:     draw_capsule(pen, x0, x1, center_y, GEMINATION_THICKNESS)
240: 
241:     glyph = pen.glyph()
242:     glyph.recalcBounds(glyf)
243:     return glyph
244: 
245: 
246: def add_gemination_glyphs(font: TTFont) -> None:
247:     
… [2472 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\n\ns=s.replace('''1. instancie la variable Inter à ``wght=400`` et ``opsz=14`` ;\n2. renomme la famille en ``Lig-FR`` (la police reste sous SIL OFL 1.1) ;\n3. compose les glyp … [8340 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (121 Kio)
dist/LigFR-Regular.woff2 (43 Kio)
1030 glyphes, 25 ligatures
demo/ligatures.js
  ```

### 🤖 Assistant

⏵ Vérification du façonnage des lettres muettes (avec une espace finale pour déclencher la règle)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; f=TTFont(P); order=f.getGlyphOrder()\nprint('feats', [(r.FeatureTag,r.Feature.LookupListIndex) for r in f['GSUB'].table … [692 caractères tronqués]`

  ```
feats [('calt', [8, 9, 12, 13]), ('ccmp', [0, 2]), ('dlig', [15, 19]), ('locl', [5]), ('locl', [4]), ('locl', [3]), ('ss02', [20]), ('clig', [21]), ('liga', [24, 26]), ('ss02', [22])]
lookups 27
'chat '        ['ch.liga', 'a', 't', 'space']
'maisons '     ['m', 'ai.liga', 's', 'on.liga', 's', 'space']
'grand '       ['g', 'r', 'an.liga', 'd', 'space']
'deux '        ['d', 'eu.liga', 'x', 'space']
'beaucoup '    ['b', 'eau.liga', 'c', 'ou.liga', 'p', 'space']
'nez '         ['n', 'e', 'z', 'space']
'blanc '       ['b', 'l.ss02', 'an.liga', 'c', 'space']
'avec '        ['a', 'v', 'e', 'c', 'space']
'porte '       ['p', 'o', 'r', 't', 'e', 'space']
'le '          ['l.ss02', 'e', 'space']
'que '         ['qu.liga', 'e', 'space']
'elle '        ['e', 'l.ss02', 'l.ss02', 'e', 'space']
'bonne '       ['b', 'o', 'n.gem', 'e', 'space']
'femme '       ['f', 'e', 'm.gem', 'e', 'space']
'année '       ['a', 'n.gem', 'eacute', 'e', 'space']
'sens '        ['s', 'en.liga', 's', 'space']
'net '         ['n', 'e', 't', 'space']
'donc '        ['d', 'on.liga', 'c', 'space']
'cap '         ['c', 'a', 'p', 'space']
'index '       ['in.liga', 'd', 'e', 'x', 'space']
'gaz '         ['g', 'a', 'z', 'spa
… [92 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Conflit : Inter a déjà une feature `ss02`. Je passe à `ss09` et j'inspecte la contextuelle des lettres muettes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('feature ss02 {{','feature ss09 {{')\ns=s.replace('}} ss02;','}} ss09;')\ns=s.replace('\"ss02\",','\"ss09\",')\ns=s.replace('\"ss02\"\\n','\"ss09\"\\n')\ns=s.repl … [976 caractères tronqués]`

  ```
11:5. passe les lettres muettes finales en exposant dans la fonction ``ss02`` ;
15:7. compile les fonctions OpenType ``clig``, ``ss02`` et ``liga`` ;
94:    "ss09",
349:# x, p, z, c après n/r. Couche optionnelle, activée par ss02.
354:feature ss09 {{
356:}} ss09;
491:    merge_features(font, twin, ("clig", "ss09", "liga"))
feats [(0, 'calt', [8, 9, 12, 13]), (1, 'ccmp', [0, 2]), (2, 'dlig', [15, 19]), (3, 'locl', [5]), (4, 'locl', [4]), (5, 'locl', [3]), (6, 'clig', [20]), (7, 'liga', [23, 25]), (8, 'ss09', [21])]
18 type 1 subs 1
19 type 4 subs 1
20 type 4 subs 1
21 type 6 subs 3
  in [['e']]
  la [['exclam', 'question', 'parenright', 'bracketright', 'quoteright', 'quotedblright', 'comma', 'period', 'ellipsis', 'colon', 'semicolon', 'guillemotleft', 'guillemotright', 'space', 'uni00A0', 'uni202F', 'uni2009']]
  recs [(0, 22)]
22 type 1 subs 1
23 type 6 subs 3
  in [['n']]
  la [['a', 'acircumflex', 'adieresis', 'agrave', 'ae', 'e', 'edieresis', 'egrave', 'eacute', 'ecircumflex', 'i', 'idieresis', 'icircumflex', 'm', 'n', 'o', 'odieresis', 'ocircumflex', 'oe', 'u', 'udieresis', 'ugrave', 'ucircumflex', 'y', 'ydieresis']]
  recs [(0, 24)]
24 type 1 subs 1
25 type 4 subs 1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('dist/LigFR-Regular.ttf'); g=f['GSUB'].table\nfor i in (21,22):\n    l=g.LookupList.Lookup[i]; print('lookup',i,'type',l.LookupType,'nsubs',len(l.SubTable))\n     … [530 caractères tronqués]`

  ```
lookup 21 type 6 nsubs 3
 sub 0 ChainContextSubst
   in [['e']] la [['exclam', 'question', 'parenright', 'bracketright', 'quoteright', 'quotedblright', 'comma', 'period', 'ellipsis', 'colon', 'semicolon', 'guillemotleft', 'guillemotright', 'space', 'uni00A0', 'uni202F', 'uni2009']]
   recs [(0, 22)]
 sub 1 ChainContextSubst
   in [['d', 'p', 's', 't', 'x', 'z']] la [['exclam', 'question', 'parenright', 'bracketright', 'quoteright', 'quotedblright', 'comma', 'period', 'ellipsis', 'colon', 'semicolon', 'guillemotleft', 'guillemotright', 'space', 'uni00A0', 'uni202F', 'uni2009']]
   recs [(0, 22)]
 sub 2 ChainContextSubst
   in [['c']] la [['exclam', 'question', 'parenright', 'bracketright', 'quoteright', 'quotedblright', 'comma', 'period', 'ellipsis', 'colon', 'semicolon', 'guillemotleft', 'guillemotright', 'space', 'uni00A0', 'uni202F', 'uni2009']]
   recs [(0, 22)]
lookup 22 type 1 nsubs 1
 sub 0 SingleSubst
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 11, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/ttLib/tables/otBase.py", line 902, in __getattr__
    raise AttributeError(attr)
AttributeErr
… [27 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; f=TTFont(P); order=f.getGlyphOrder()\nprint('nested mapping', f['GSUB'].table.LookupList.Lookup[22].SubTable[0].mapping … [573 caractères tronqués]`

  ```
nested mapping {'c': 'c.sup', 'd': 'd.sup', 'e': 'e.sup', 'p': 'p.sup', 's': 's.sup', 't': 't.sup', 'x': 'x.sup', 'z': 'z.sup'}
'chat '        ['ch.liga', 'a', 't.sup', 'space']
'maisons '     ['m', 'ai.liga', 's', 'on.liga', 's.sup', 'space']
'grand '       ['g', 'r', 'an.liga', 'd.sup', 'space']
'deux '        ['d', 'eu.liga', 'x.sup', 'space']
'beaucoup '    ['b', 'eau.liga', 'c', 'ou.liga', 'p.sup', 'space']
'nez '         ['n', 'e', 'z.sup', 'space']
'blanc '       ['b', 'l', 'an.liga', 'c.sup', 'space']
'avec '        ['a', 'v', 'e', 'c', 'space']
'porte '       ['p', 'o', 'r', 't', 'e.sup', 'space']
'le '          ['l', 'e', 'space']
'que '         ['qu.liga', 'e', 'space']
'elle '        ['e', 'l.gem', 'e', 'space']
'bonne '       ['b', 'o', 'n.gem', 'e.sup', 'space']
'femme '       ['f', 'e', 'm.gem', 'e.sup', 'space']
'année '       ['a', 'n.gem', 'eacute', 'e.sup', 'space']
'sens '        ['s', 'en.liga', 's.sup', 'space']
'net '         ['n', 'e', 't.sup', 'space']
'donc '        ['d', 'on.liga', 'c.sup', 'space']
'cap '         ['c', 'a', 'p.sup', 'space']
'index '       ['in.liga', 'd', 'e', 'x.sup', 'space']
'gaz '         ['g', 'a', 'z.sup', 'space']
sans ['ch.liga'
… [67 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement du garde-fou (deux lettres avant le e) et nettoyage des références à `ss02`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"  sub [{letters}] [{letters}] [{letters}] e' [{breaks}] by e.sup;\", \"  sub [{letters}] [{letters}] e' [{breaks}] by e.sup;\")\ns=s.replace(\"5. passe les lett … [1143 caractères tronqués]`

  ```
11:5. passe les lettres muettes finales en exposant dans la fonction ``ss09`` ;
15:7. compile les fonctions OpenType ``clig``, ``ss09`` et ``liga`` ;
94:    "ss09",
327:  sub [{letters}] [{letters}] e' [{breaks}] by e.sup;
349:# x, p, z, c après n/r. Couche optionnelle, activée par ss09.
354:feature ss09 {{
356:}} ss09;
491:    merge_features(font, twin, ("clig", "ss09", "liga"))
'elle ' ['e', 'l.gem', 'e.sup', 'space']
'que ' ['qu.liga', 'e.sup', 'space']
'une ' ['un.liga', 'e.sup', 'space']
'le ' ['l', 'e', 'space']
'de ' ['d', 'e', 'space']
'bonne ' ['b', 'o', 'n.gem', 'e.sup', 'space']
'ville ' ['v', 'i', 'l.gem', 'e.sup', 'space']
  ```

### 🤖 Assistant

⏵ Correction d'interaction : le `e` muet en exposant doit rester un contexte bloquant pour les nasales

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('''#: Toutes les lettres moins ``p`` et ``b`` : une consonne nasale suivie de\n#: ``p`` ou ``b`` est nasale (champ, ombre) ; suivie d'autre chose, non.\nLETTERS_E … [1718 caractères tronqués]`

  ```
'une ' ['u', 'n.nonnasal', 'e.sup', 'space']
'jeune ' ['j', 'eu.liga', 'n.nonnasal', 'e.sup', 'space']
'brune ' ['b', 'r', 'u', 'n.nonnasal', 'e.sup', 'space']
'aine ' ['ai.liga', 'n.nonnasal', 'e.sup', 'space']
'prochaine ' ['p', 'r', 'o', 'ch.liga', 'ai.liga', 'n.nonnasal', 'e.sup', 'space']
'bonne ' ['b', 'o', 'n.gem', 'e.sup', 'space']
'ville ' ['v', 'i', 'l.gem', 'e.sup', 'space']
'le ' ['l', 'e', 'space']
'que ' ['qu.liga', 'e.sup', 'space']
'animal ' ['a', 'n.nonnasal', 'i', 'm.nonnasal', 'a', 'l', 'space']
'grand ' ['g', 'r', 'an.liga', 'd.sup', 'space']
'chat ' ['ch.liga', 'a', 't.sup', 'space']
  ```

### 🤖 Assistant

⏵ Contrôle visuel des deux points de gémination et des exposants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nimport uharfbuzz as hb\nfor w,feats in [('bonne',{}),('femme',{}),('appeler',{}),('chat ',{'ss09':1}),('grand ', … [596 caractères tronqués]`

  ```
============ bonne {}
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
        =*:                                                           
        #@-                                                           
        *@-.=+*+-.       -+**+=.     -= .=+*+-       .=+**+:          
        #@##+==+%@+    =@@*==+#@*    #@#*+==*@%:    *@#+==*@%-        
        #@#      *@+  =@#      =@#   #@+     =@*   #@-      @@:       
        #@-      :@%  #@-       @@.  #@-     -@#  .@@#######%@=       
        #@+      =@#  *@+      .@@   #@-     -@#   @@: ....           
        #@@+.  .=@@:  .%@+.  .-@@-   #@-     -@#   -@%-    -%*        
        *%:+##%%%+.     =#%%%%%+.    *%-  
… [7450 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle visuel des exposants (avec rendu paramétrable) et des points de gémination

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='/tmp/renderlib.py'; s=open(p).read()\ns=s.replace(\"def shape(path, text, on=True, features=None):\\n    blob = hb.Blob.from_file_path(path); face = hb.Face(blob); font = hb.Font(face)\\n    buf = hb.Buffer(); buf … [1403 caractères tronqués]`

  ```
============== 'chat '
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                    .**:                               -                  
                    :@@=                             :*@=-                
               ..   .@@=   ..              ...       :+@=-                
           -#@@@@@@*=@@=-#%@@@@*:      -*%@@@@@%+.    -@                  
         :%@%=:..:=@@@@@#-...-#@@-    +@@+:...:#@@:   -@                  
        .@@#        =@@*       %@%             .@@+ 
… [3484 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour des tests pour les lettres muettes (`ss09`) et la version 0.3

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace(\"from ligfr.table import GEMINATION, LIGATURES\", \"from ligfr.table import GEMINATION, LIGATURES, SILENT_LETTERS\")\ns=s.replace('assert font[\"head\"].fontRevi … [2891 caractères tronqués]`

  ```
........................................................................ [ 54%]
...........................................................              [100%]
  ```

### 🤖 Assistant

⏵ Bascule « Lettres muettes » dans la démo et note sur les exceptions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('''      <label class=\"switch\">\n        <input type=\"checkbox\" id=\"gem\" checked>\n        <span>Doublage</span>\n      </label>''','''      <label class=\"switch\" … [3400 caractères tronqués]`

  ```
js ok
  ```

### 🤖 Assistant

⏵ Page de test : quatrième catégorie « lettres muettes » avec mesure de `ss09`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='test.html'; s=open(p).read()\ns=s.replace('''      Cette page vérifie que la police se charge, que chaque ligature se forme\n      et que le doublage des consonnes est traité <em>dans votre navigateur</em>.''',''' … [6545 caractères tronqués]`

  ```
js ok
46:        <strong id="score-silent">—</strong>
127:      <h2>4. Les lettres muettes</h2>
148:          <tbody id="tbody-silent"></tbody>
  ```

### 🤖 Assistant

⏵ Validation des tests Python et de la page navigateur avec les quatre catégories

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python -m pytest -q 2>&1 | tail -2; (python3 -m http.server 8127 >/tmp/http5.log 2>&1 & echo $! > /tmp/http5.pid) && sleep 1 && rm -rf /tmp/chr5 && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --user-da … [487 caractères tronqués]`

  ```
........................................................................ [ 54%]
...........................................................              [100%]
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
     60 badge pass">OK
  ```

### 🤖 Assistant

⏵ Documentation 0.3 : deux points de gémination et couche `ss09` des lettres muettes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''Une consonne doublée note un seul son. Lig-FR la réduit à **une lettre portant\nune marque de gémination** : une barre sous la lettre, ou au-dessus pour les\ndescendant … [6032 caractères tronqués]`

  ```
65:deux points de gémination** : deux points sous la lettre, ou au-dessus pour les
72:| `nn` | bonne, année | un `n` + deux points |
73:| `mm` | femme, pomme | un `m` + deux points |
74:| `ll` | ville, elle | un `l` + deux points |
75:| `ss` | poisson, aussi | un `s` + deux points |
83:## Les lettres muettes
127:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (43 Kio) et
155:   lettre et ses deux points de gémination. Elle passe **avant** `liga` : dans
167:   combinants, la ponctuation et l'euro ; les 1030 glyphes restants pèsent
168:   43 Kio en WOFF2.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '130,175p' docs/phonologie.md", "description": "Read doubling section of phonology doc"}`

  ```
sont conservées à 100 % de leur surface quand les hampes sont superposées ;
- la soudure peut fermer une aperture (`en`, `em`, `eu`, `œu`, `ch`) : la
  contre-forme fermée devient alors un creux supplémentaire.

## Le doublage des consonnes

Une consonne doublée note un seul son : `nn` dans `bonne`, `mm` dans `femme`,
`ll` dans `ville`. La fonction `clig` remplace la paire par **une lettre et une
barre de gémination** :

| Position | Lettres | Marque |
|---|---|---|
| sous la lettre | `b c d f l m n r s t z` | barre sous la ligne de base |
| au-dessus | `g p q` | barre au-dessus de la hauteur d'x |

Règles :

- `sub n n by n.gem;` etc., une règle par consonne ;
- `clig` passe **avant** `liga` : dans `bonne`, `nn` devient `n.gem`, donc
  `on` ne peut plus se lier ; dans `femme`, `mm` devient `m.gem`, donc `em`
  ne peut plus se lier ;
- le doublage ne touche pas une consonne simple : `animal` garde son `n` et son
  `m` ;
- la barre est une **convention typographique du projet** : elle marque le
  doublage orthographique, pas la durée. `ll` de `ville` et `ll` de `fille`
  portent la même marque alors que les sons diffèrent.

La fonction se désactive seule : `font-feature-settings: "c
… [851 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='docs/phonologie.md'; s=open(p).read()\ns=s.replace('''Une consonne doublée note un seul son : `nn` dans `bonne`, `mm` dans `femme`,\n`ll` dans `ville`. La fonction `clig` remplace la paire par **une lettre et une\ … [3060 caractères tronqués]`

  ```
138:deux points de gémination** :
163:## Les lettres muettes
165:La fonction `ss09`, optionnelle, réduit les lettres muettes finales en
193:Activation : `font-feature-settings: "ss09" 1`. La démo l'active par défaut ;
194:la page de test mesure `"ss09" 1` contre `"ss09" 0` sur un mot suivi d'une
  ```

### 🤖 Assistant

⏵ Version 0.3, reconstruction, tests et contrôle de reproductibilité

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='pyproject.toml'; s=open(p).read().replace('version = \"0.2.0\"','version = \"0.3.0\"'); open(p,'w').write(s)\np='src/ligfr/__init__.py'; s=open(p).read().replace('__version__ = \"0.2.0\"','__version__ = \"0.3.0\"' … [491 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
1005 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 54%]
...........................................................              [100%]
reproductible
4d8c5b198ab7f534c375e7c810b51e529cc87036e08930e87d54dbcf6fc3910e  dist/LigFR-Regular.ttf
6e0bcbea24cd56c7eeb07ce1738a1723c782b31c6946a37d3e58faa7bac4266f  dist/LigFR-Regular.woff2
  ```

### 🤖 Assistant

⏵ Tailles réelles (1005 glyphes, 42/119 Kio) et validation navigateur finale

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/`LigFR-Regular.woff2` (43 Kio)/`LigFR-Regular.woff2` (42 Kio)/; s/`LigFR-Regular.ttf` (121 Kio)/`LigFR-Regular.ttf` (119 Kio)/; s/1030 glyphes/1005 glyphes/; s/43 Kio en WOFF2/42 Kio en WOFF2/' README.md && grep -n \"42 Kio\ … [596 caractères tronqués]`

  ```
127:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (42 Kio) et
128:`LigFR-Regular.ttf` (119 Kio). La police est sous-ensemble au latin, aux accents
167:   combinants, la ponctuation et l'euro ; les 1005 glyphes restants pèsent
168:   42 Kio en WOFF2.
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && echo \"--- barre/ss02 restants ---\"; grep -rn \"barre de gémination\\|ss02\\|117 Kio\\|997 glyphes\\|1030\" README.md docs src demo test.html index.html 2>/dev/null | head; echo \"--- comment ça marche ---\"; sed -n '145,180p' README … [50 caractères tronqués]`

  ```
--- barre/ss02 restants ---
src/ligfr/table.py:90:# Lettres muettes passées en exposant par la fonction ss02 : e final, s, t, d,
index.html:121:          avec un seul <span class="mono">n</span> et une barre de gémination ;
--- comment ça marche ---
   Les autres paires utilisent un recouvrement de 120 unités (2048/em).
3. **Contours fusionnés.** Les contours des lettres sont réunis par une
   opération booléenne (skia-pathops). Plus de double trait, plus de composants
   superposés : un seul contour, des contre-formes propres. Les contre-formes
   fermées (`a`, `o`, `p`, `q`, `g`, `œ`) sont conservées ; la soudure peut en
   revanche fermer une aperture (`en`, `ch`).
4. **Fonction `liga`.** Vingt-cinq règles de substitution compilent en une
   lookup `liga`, active par défaut. HarfBuzz choisit la séquence la plus
   longue : `eau` avant `au`, `ain` avant `ai`.
5. **Doublage.** La fonction `clig` remplace `nn`, `mm`, `ll`, `ss`… par une
   lettre et ses deux points de gémination. Elle passe **avant** `liga` : dans
   `bonne`, `nn` devient `n` marqué, donc `on` ne peut plus se lier.
6. **Lettres muettes.** La fonction `ss09` remplace une lettre finale par son
   exposant quand elle 
… [1406 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nettoyage des dernières références (ss02, « barre ») puis commit de la 0.3

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read().replace('# Lettres muettes passées en exposant par la fonction ss02 : e final, s, t, d,','# Lettres muettes passées en exposant par la fonction ss09 : e final, s, t, d,'); ope … [786 caractères tronqués]`

  ```
........................................................................ [ 54%]
...........................................................              [100%]
 M README.md
 M demo/app.js
 M demo/style.css
 M demo/test.css
 M demo/test.js
 M dist/LigFR-Regular.ttf
 M dist/LigFR-Regular.woff2
 M docs/phonologie.md
 M index.html
 M pyproject.toml
 M src/ligfr/__init__.py
 M src/ligfr/build.py
 M src/ligfr/geometry.py
 M src/ligfr/table.py
 M test.html
 M tests/test_font.py
---
 test.html                |  42 ++++++++++++++--
 tests/test_font.py       |  53 +++++++++++++++++++-
 16 files changed, 384 insertions(+), 94 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python -m pytest 2>&1 | tail -1; git add -A && git commit -q -m \"Lig-FR 0.3 — deux points de gémination, lettres muettes en exposant\" -m \"Le doublage quitte la barre trop proche de la lettre pour deux points\nespacés (dia … [700 caractères tronqués]`

  ```
131 passed in 7.90s
d953e21 Lig-FR 0.3 — deux points de gémination, lettres muettes en exposant
86d2b70 Lig-FR 0.2 — hampes superposées, contours fusionnés, doublage géminé
a0bcc7c Page de test navigateur — ligatures et blocages mesurés à l'exécution
  ```

### 🤖 Assistant

⏵ Push de la 0.3 et attente du déploiement Pages / CI

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.commit[0:7]' 2>/dev/null);  … [158 caractères tronqués]`

  ```
pushed
pages: building d953e21
pages: building d953e21
pages: building d953e21
pages: building d953e21
pages: built d953e21
  ```

### 🤖 Assistant

⏵ Validation publique de la 0.3 (4 catégories) et état CI

- **bash** `{"command": "rm -rf /tmp/chr-pub4 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr-pub4 --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?v=3\" > /tmp/pub_test4.html 2>/dev/null; for id in score-pos score-neg scor … [377 caractères tronqués]`

  ```
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
--- ci ---
completed success d953e21
completed success 86d2b70
  ```

### 🤖 Assistant

⏵ Release v0.3.0 et contrôle de la démo publique

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.3.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.3 — deux points de gémination, lettres muettes en exposant\" --notes \"**Gémination.** La barre trop proche de la  … [1535 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.3.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
--- demo ---
id="silent" checked=""
id="sample" contenteditable="true" spellcheck="false" style="font-feature-settings: &quot;liga&quot;, &quot;clig&quot;, &quot;ss09&quot;;"
  ```

### 🤖 Assistant

⏵ Test d'un clone propre de la 0.3 et contrôle final des liens

- **bash** `{"command": "rm -rf /tmp/ligfr-clone3 && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone3 && cd /tmp/ligfr-clone3 && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m pytest -q 2> … [235 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
1005 glyphes, 25 ligatures
demo/ligatures.js
...........................................................              [100%]
4d8c5b198ab7f534c375e7c810b51e529cc87036e08930e87d54dbcf6fc3910e  dist/LigFR-Regular.ttf
6e0bcbea24cd56c7eeb07ce1738a1723c782b31c6946a37d3e58faa7bac4266f  dist/LigFR-Regular.woff2
4d8c5b198ab7f534c375e7c810b51e529cc87036e08930e87d54dbcf6fc3910e  dist/LigFR-Regular.ttf
6e0bcbea24cd56c7eeb07ce1738a1723c782b31c6946a37d3e58faa7bac4266f  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ Les deux ajustements sont livrés en 0.3 : récapitulatif et liens

## 1. Les deux points de gémination

La barre est remplacée par **deux points**, et l'écart est augmenté :

- diamètre 110 unités, entraxe 210, **distance de 160 unités** sous la lettre (0,08 em) ;
- les points ne touchent plus la lettre ;
- ils passent **sous** la lettre, ou **au-dessus** pour les descendantes `p`, `q`, `g` ;
- même règle qu'avant : `nn`, `mm`, `ll`, `ss`, `tt`, `pp`, `rr`, `bb`, `cc`, `dd`, `ff`, `gg`, `zz` → une lettre + les deux points, dans `clig`.

C'est plus lisible qu'une ligne : le signe ne ressemble plus à un soulignement partiel, et il reste net à petite taille.

## 2. Les lettres muettes en exposant

Nouvelle couche **`ss09`** : les lettres muettes finales passent en exposant (échelle 55 %, haut aligné sous la hauteur de capitale).

- `e` final après au moins deux lettres : `porte`, `bonne`, `elle` ;
- `s`, `t`, `d`, `x`, `p`, `z` finaux : `maisons`, `chat`, `grand`, `deux`, `beaucoup`, `nez` ;
- `c` final après `n`/`r` : `blanc`, `porc` — mais pas `avec`.

Deux points importants :

- **le `e` exposé reste bloquant pour les nasales** : `une` ne devient pas `un`, `jeune` ne devient pas `jeun` ;
- la règle est **heuristique**, pas lexicale. Exceptions documentées : `sens`, `fils`, `net`, `sept`, `but`, `sud`, `donc`, `cap`, `index`, `gaz`. `temps` et `enfants` ne marquent que le `s` (le `p`/`t` ne sont pas finaux). Enfin, la règle a besoin d’une espace ou d’une ponctuation après la lettre : le dernier mot d’un texte sans ponctuation n’est pas traité.

**Pourquoi optionnelle ?** Parce que la décision dépend du lexique, pas du seul contexte. La démo l’active par défaut pour que tu puisses juger ; dans une page, il suffit de :

```css
font-feature-settings: "liga" 1, "clig" 1, "ss09" 1;
```

et `"ss09" 0` coupe les exposants.

## En ligne

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — bascules Ligatures / Doublage / Muettes
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**
- **Release v0.3.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.3.0>
- WOFF2 42 Kio, TTF 119 Kio, 1005 glyphes ; 131 tests Python ; clone propre reconstruit à l’identique ; CI verte.

Si tu veux pousser plus loin : soit une variante **indice** (sous la ligne) pour comparer avec l’exposant, soit un petit lexique d’exceptions pour `sens`/`net`/`donc`/`cap`/`index`/`gaz`.


## Tour 5

### 👤 Utilisateur

Les deux points de gémination sont trop petits, presque invisibles. les lettres muettes en exposant ne semblent pas fonctionner.

### 🤖 Assistant

⏵ Deux causes probables : points trop petits, et lettres muettes dans une feature (`ss09`) jamais activée par défaut. Je passe les muettes dans `calt` et grossis les points

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace('GEMINATION_DOT_DIAMETER = 110\\nGEMINATION_DOT_SPACING = 210\\nGEMINATION_GAP = 160','GEMINATION_DOT_DIAMETER = 200\\nGEMINATION_DOT_SPACING = 300\\nGEMINATION_G … [338 caractères tronqués]`

  ```
86:GEMINATION_DOT_DIAMETER = 200
87:GEMINATION_DOT_SPACING = 300
88:GEMINATION_GAP = 140
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '330,400p' src/ligfr/build.py", "description": "Read merge_features implementation"}`

  ```
breaks = _glyph_class(font, SILENT_BREAKS)
    letters = LETTERS_EXCEPT_PB + " p b " + " ".join(f"{letter}.gem" for letter in GEMINATION)
    silent_rules = f"""\
  sub [{letters}] [{letters}] e' [{breaks}] by e.sup;
  sub s' [{breaks}] by s.sup;
  sub t' [{breaks}] by t.sup;
  sub d' [{breaks}] by d.sup;
  sub x' [{breaks}] by x.sup;
  sub p' [{breaks}] by p.sup;
  sub z' [{breaks}] by z.sup;
  sub [n r] c' [{breaks}] by c.sup;"""
    return f"""\
languagesystem DFLT dflt;
languagesystem latn dflt;

# Doublage des consonnes : nn, mm, ll… deviennent une lettre + marque.
lookup GEMINATION {{
{gemination_rules}
}} GEMINATION;

feature clig {{
  lookup GEMINATION;
}} clig;

# Lettres muettes finales : e muet (après trois lettres au moins), s, t, d,
# x, p, z, c après n/r. Couche optionnelle, activée par ss09.
lookup SILENT {{
{silent_rules}
}} SILENT;

feature ss09 {{
  lookup SILENT;
}} ss09;

# Empêche la ligature des nasales quand elles ne sont pas nasales :
#   ane, animal, année, banane, bonne, bon ami  -> pas de ligature
#   grand, enfant, onze, bon jour               -> ligature
lookup BLOCK_NASAL {{
  sub [{VOWELS_WITH_SUP}] n' [{VOWELS_WITH_SUP} n m] by n.nonnasal;
  sub [{VO
… [953 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '400,475p' src/ligfr/build.py", "description": "Read merge function body"}`

  ```
if seen is None:
        seen = set()
    if id(obj) in seen:
        return
    seen.add(id(obj))
    if isinstance(obj, otTables.SubstLookupRecord):
        obj.LookupListIndex += base
        return
    if isinstance(obj, (list, tuple)):
        for item in obj:
            _remap_lookup_records(item, base, seen)
        return
    if hasattr(obj, "__dict__"):
        for value in obj.__dict__.values():
            _remap_lookup_records(value, base, seen)


def merge_features(destination: TTFont, source: TTFont, tags: tuple[str, ...]) -> None:
    """Fusionne des fonctions compilées dans le GSUB d'origine.

    feaLib reconstruit la table GSUB à partir du code FEA et laisse tomber les
    tables GPOS/GDEF d'Inter (crénage, accents). On compile donc les fonctions
    dans un jumeau, puis on les ajoute aux lookups existants.
    """
    dst = destination["GSUB"].table
    src = source["GSUB"].table

    records = [r for r in src.FeatureList.FeatureRecord if r.FeatureTag in tags]
    found = {record.FeatureTag for record in records}
    if found != set(tags):
        raise RuntimeError(f"fonctions non compilées : {set(tags) - found}")

    first_lookup = len(dst.LookupList.Lookup)

… [1818 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('VERSION = \"0.300\"','VERSION = \"0.400\"')\ns=s.replace('''    \"clig\",\n    \"ss09\",\n    \"liga\",''','''    \"clig\",\n    \"liga\",''')\ns=s.replace('''#  … [2506 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
1005 glyphes, 25 ligatures
demo/ligatures.js
  ```

### 🤖 Assistant

⏵ Test du comportement par défaut : les muettes doivent s'appliquer sans réglage CSS

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; f=TTFont(P); order=f.getGlyphOrder()\nprint('feats', [(i,r.FeatureTag,r.Feature.LookupListIndex) for i,r in enumerate(f … [579 caractères tronqués]`

  ```
feats [(0, 'calt', [8, 9, 12, 13, 21]), (1, 'ccmp', [0, 2]), (2, 'dlig', [15, 19]), (3, 'locl', [5]), (4, 'locl', [4]), (5, 'locl', [3]), (6, 'clig', [20]), (7, 'liga', [23, 25])]
'chat '        default ['ch.liga', 'a', 't.sup', 'space']  calt off ['ch.liga', 'a', 't', 'space']
'maisons '     default ['m', 'ai.liga', 's', 'on.liga', 's.sup', 'space']  calt off ['m', 'ai.liga', 's', 'on.liga', 's', 'space']
'grand '       default ['g', 'r', 'an.liga', 'd.sup', 'space']  calt off ['g', 'r', 'an.liga', 'd', 'space']
'deux '        default ['d', 'eu.liga', 'x.sup', 'space']  calt off ['d', 'eu.liga', 'x', 'space']
'beaucoup '    default ['b', 'eau.liga', 'c', 'ou.liga', 'p.sup', 'space']  calt off ['b', 'eau.liga', 'c', 'ou.liga', 'p', 'space']
'nez '         default ['n', 'e', 'z.sup', 'space']  calt off ['n', 'e', 'z', 'space']
'blanc '       default ['b', 'l', 'an.liga', 'c.sup', 'space']  calt off ['b', 'l', 'an.liga', 'c', 'space']
'porte '       default ['p', 'o', 'r', 't', 'e.sup', 'space']  calt off ['p', 'o', 'r', 't', 'e', 'space']
'bonne '       default ['b', 'o', 'n.gem', 'e.sup', 'space']  calt off ['b', 'o', 'n.gem', 'e', 'space']
'ville '       default ['v', 'i', 'l.gem'
… [520 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour des tests : muettes actives par défaut via `calt`, désactivables par `calt 0`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('assert font[\"head\"].fontRevision == pytest.approx(0.3, abs=0.001)','assert font[\"head\"].fontRevision == pytest.approx(0.4, abs=0.001)')\ns=s.replace('''def t … [1615 caractères tronqués]`

  ```
........................................................................ [ 54%]
...........................................................              [100%]
  ```

### 🤖 Assistant

⏵ Bascule des muettes sur `calt` dans la démo et la page de test, avec cache-busting

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('href=\"demo/style.css\"','href=\"demo/style.css?v=4\"')\ns=s.replace('src=\"demo/ligatures.js\" defer','src=\"demo/ligatures.js?v=4\" defer')\ns=s.replace('src=\"demo/ap … [2914 caractères tronqués]`

  ```
aucune référence ss09
  ```

### 🤖 Assistant

⏵ Reconstruction avec points agrandis, vérification de leur taille et de l'activation par défaut

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py && .venv/bin/python -m pytest -q 2>&1 | tail -2 && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfrom fontTools.ttLib import T … [308 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
1005 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 54%]
...........................................................              [100%]
n bbox 158 0 1052 1132 contours 1
n.gem bbox 158 -340 1052 1132 contours 3
p bbox 158 -418 1150 1132 contours 2
p.gem bbox 158 -418 1150 1458 contours 4
                                                                    
                                                                    
                                                                    
                                                                    
                                                                    
                                                                    
                                                                    
                                                                    
        +*                                                          
        @@.                                                         
        @@ :+**+:       :=**+=.     -= :+**+:       :+**+-          
        @@##+==
… [512 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Documentation : points agrandis et muettes actives par défaut via `calt`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"ss09\\|diamètre 110\\|210\\|160 unités\" README.md docs/phonologie.md index.html | head -20", "description": "Locate remaining doc references"}`

  ```
README.md:66:descendantes (`p`, `q`, `g`). Les points sont écartés de la lettre (160 unités,
README.md:85:La couche **`ss09`** met les lettres muettes finales en exposant : `chat` avec
README.md:103:Activer : `font-feature-settings: "ss09" 1`. La démo l'active par défaut ; la
README.md:118:  font-feature-settings: "liga" 1, "clig" 1, "ss09" 1;
README.md:123:  font-feature-settings: "liga" 0, "clig" 0, "ss09" 0;
README.md:157:6. **Lettres muettes.** La fonction `ss09` remplace une lettre finale par son
README.md:188:  La couche `ss09` est optionnelle et se coupe.
README.md:210:4. les lettres muettes se mesurent avec `"ss09" 1` / `"ss09" 0`, sur un mot
docs/phonologie.md:145:Les points ont un diamètre de 110 unités, sont espacés de 210 et placés à
docs/phonologie.md:146:160 unités de la lettre : ils ne la touchent pas.
docs/phonologie.md:165:La fonction `ss09`, optionnelle, réduit les lettres muettes finales en
docs/phonologie.md:193:Activation : `font-feature-settings: "ss09" 1`. La démo l'active par défaut ;
docs/phonologie.md:194:la page de test mesure `"ss09" 1` contre `"ss09" 0` sur un mot suivi d'une
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''descendantes (`p`, `q`, `g`). Les points sont écartés de la lettre (160 unités,\nsoit 0,08 em) : ils ne la touchent pas.''','''descendantes (`p`, `q`, `g`). Diamètre 20 … [3441 caractères tronqués]`

  ```
aucune référence ss09
67:140 unités (0,07 em) : ils ne la touchent pas et restent visibles à petite
86:La fonction **`calt`** met les lettres muettes finales en exposant : `chat` avec
104:La couche est **active par défaut** (fonction `calt`, fusionnée dans le `calt`
105:d'Inter) ; `font-feature-settings: "calt" 0` la coupe, ainsi que les
126:  font-feature-settings: "liga" 0, "clig" 0, "calt" 0;
160:6. **Lettres muettes.** La fonction `calt` remplace une lettre finale par son
162:   fusionnée dans le `calt` d'Inter, donc active par défaut ; elle passe avant
192:  La couche est active par défaut et se coupe avec `calt 0`.
214:4. les lettres muettes se mesurent avec `"calt" 1` / `"calt" 0`, sur un mot
  ```

### 🤖 Assistant

⏵ Version 0.4, reconstruction et validation navigateur des deux corrections

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='pyproject.toml'; s=open(p).read().replace('version = \"0.3.0\"','version = \"0.4.0\"'); open(p,'w').write(s)\np='src/ligfr/__init__.py'; s=open(p).read().replace('__version__ = \"0.3.0\"','__version__ = \"0.4.0\"' … [682 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
1005 glyphes, 25 ligatures
demo/ligatures.js
........................................................................ [ 54%]
...........................................................              [100%]
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
  ```

### 🤖 Assistant

⏵ Contrôle des références, reproductibilité, puis commit de la 0.4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (grep -rn \"ss09\" README.md docs src demo test.html index.html || echo \"aucune référence ss09\"); .venv/bin/python tools/build.py >/dev/null && sha256sum dist/* > /tmp/d1 && .venv/bin/python tools/build.py >/dev/null && sha256sum di … [162 caractères tronqués]`

  ```
aucune référence ss09
reproductible
d007054092de32b6840b68eb2dce209b70736f76f935a8ce85d329e72a9d8100  dist/LigFR-Regular.ttf
d651ba3c82b9b7de16a5e783797a46e3da4f1c095d846e8d21bf2f2e008da578  dist/LigFR-Regular.woff2
 M README.md
 M demo/app.js
 M demo/style.css
 M demo/test.js
 M dist/LigFR-Regular.ttf
 M dist/LigFR-Regular.woff2
 M docs/phonologie.md
 M index.html
 M pyproject.toml
 M src/ligfr/__init__.py
 M src/ligfr/build.py
 M src/ligfr/table.py
 M test.html
 M tests/test_font.py
  ```

### 🤖 Assistant

⏵ Commit de la 0.4 : points agrandis et muettes actives par défaut

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.4 — points de gémination lisibles, muettes actives par défaut\" -m \"Les deux points de gémination passent à un diamètre de 200 unités, un\nentraxe de 300 et une distance de 140 à la lettre :  … [624 caractères tronqués]`

  ```
448657c Lig-FR 0.4 — points de gémination lisibles, muettes actives par défaut
d953e21 Lig-FR 0.3 — deux points de gémination, lettres muettes en exposant
  ```

### 🤖 Assistant

⏵ Push de la 0.4 et attente du déploiement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.commit[0:7]' 2>/dev/null);  … [155 caractères tronqués]`

  ```
pushed
pages: building 448657c
pages: building 448657c
pages: building 448657c
pages: building 448657c
pages: built 448657c
  ```

### 🤖 Assistant

⏵ Validation publique de la 0.4 et état CI

- **bash** `{"command": "rm -rf /tmp/chr-pub5 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr-pub5 --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?v=4\" > /tmp/pub_test5.html 2>/dev/null; for id in score-pos score-neg scor … [376 caractères tronqués]`

  ```
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Police chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
--- ci ---
completed success 448657c
  ```

### 🤖 Assistant

⏵ Clone propre, release v0.4.0 et contrôle de la démo publique

- **bash** `{"command": "rm -rf /tmp/ligfr-clone4 && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone4 && cd /tmp/ligfr-clone4 && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py >/dev/null && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m p … [246 caractères tronqués]`

  ```
...........................................................              [100%]
d007054092de32b6840b68eb2dce209b70736f76f935a8ce85d329e72a9d8100  dist/LigFR-Regular.ttf
d651ba3c82b9b7de16a5e783797a46e3da4f1c095d846e8d21bf2f2e008da578  dist/LigFR-Regular.woff2
d007054092de32b6840b68eb2dce209b70736f76f935a8ce85d329e72a9d8100  dist/LigFR-Regular.ttf
d651ba3c82b9b7de16a5e783797a46e3da4f1c095d846e8d21bf2f2e008da578  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ Release v0.4.0 et vérification de la démo publique

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.4.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.4 — points lisibles, muettes actives par défaut\" --notes \"**Points de gémination.** Diamètre 200 unités, entraxe … [1534 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.4.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
--- demo ---
id="silent" checked=""
id="sample" contenteditable="true" spellcheck="false" style="font-feature-settings: &quot;liga&quot;, &quot;clig&quot;, &quot;calt&quot;;"
  ```

### 🤖 Assistant

⏵ Les deux problèmes sont corrigés et déployés en 0.4 : récapitulatif

## 1. Les points de gémination

Ils étaient à 110 unités de diamètre — effectivement presque invisibles. Ils passent à :

- **diamètre 200** unités (2,7 px à 28 px),
- **entraxe 300**,
- **distance 140** à la lettre (0,07 em) : aucun contact.

Sous la lettre, ou au-dessus pour `p`, `q`, `g`. Vérifié sur `bonne`, `femme`, `ville`, `appeler` : les deux points sont nets.

## 2. Les lettres muettes

**La cause :** elles étaient dans la fonction `ss09`, une stylistic set **désactivée par défaut** ; il fallait donc un réglage CSS explicite, et les anciens `demo/app.js`/CSS pouvaient rester en cache.

**La correction :** leurs règles sont maintenant **fusionnées dans `calt`**, la fonction d’alternatives contextuelles d’Inter, **active par défaut**. Résultat : `chat`, `grand`, `maisons`, `deux`, `beaucoup`, `nez`, `blanc`, `porte` affichent leurs exposants sans aucun réglage.

- Le `e` exposé reste un contexte bloquant pour les nasales : `une` ne devient pas `un`.
- `font-feature-settings: "calt" 0` coupe la couche (et les alternatives contextuelles d’Inter, accessoirement).
- Les assets sont chargés en `?v=4` : CSS, JS et police ne devraient plus être servis depuis le cache précédent.

Les exceptions restent documentées : `sens`, `net`, `donc`, `cap`, `index`, `gaz` ; `temps`/`enfants` ne marquent que le `s` ; le dernier mot sans ponctuation finale n’est pas traité.

## Vérification

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — trois bascules : Ligatures, Doublage, Muettes (cochée par défaut)
- **Tests navigateur** : <https://stephanedenis.github.io/lig-fr/test.html> — **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**
- **Release v0.4.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.4.0>
- 131 tests Python, CI verte, clone propre reconstruit à l’identique (mêmes SHA-256), WOFF2 42 Kio / TTF 119 Kio, 1005 glyphes.

Si tu vois encore l’ancien rendu, un rechargement forcé (`Ctrl+Maj+R`) suffit ; les `?v=4` devraient de toute façon contourner le cache.


## Tour 6

### 👤 Utilisateur

ok, maintenant faisons une 2e fonte où la ligature est remplacée par une superposition verticale des lettres afin de garder une meilleure lisibilité des lettres distinctes pour un apprenant du français. Le bu étant de faciliter la lecture tout en maintenant l'aprentissage des lettres distinctes pour comprendre l'écriture source.

### 🤖 Assistant

⏵ Deuxième fonte : je construis « Lig-FR Pile », où chaque ligature devient une pile verticale de lettres distinctes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace('''# Lettres muettes passées en exposant par la fonction calt : e final, s, t, d,''','''# Fonte « Pile » : les lettres d'une ligature sont empilées verticalement, … [328 caractères tronqués]`

  ```
92:STACK_SCALE = 0.72
93:STACK_GAP = 40
94:STACK_PADDING = 20
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '35,70p' src/ligfr/build.py; echo \"---\"; sed -n '116,160p' src/ligfr/build.py; echo \"--- build/main ---\"; sed -n '455,530p' src/ligfr/build.py", "description": "Read build.py sections for refactor"}`

  ```
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.otTables import FeatureRecord
from fontTools.varLib.instancer import instantiateVariableFont

from .geometry import Geometry, draw_dot, overlap_offsets, stem_offsets, union_glyph
from .table import (
    GEMINATION,
    GEMINATION_DOT_DIAMETER,
    GEMINATION_DOT_SPACING,
    GEMINATION_GAP,
    LIGATURES,
    OVERLAP,
    SILENT_LETTERS,
    sorted_for_feature,
    uses_stem_join,
)

ROOT = Path(__file__).resolve().parents[2]
BASE_FONT = ROOT / "assets" / "Inter-var.ttf"
DIST = ROOT / "dist"

FAMILY = "Lig-FR"
STYLE = "Regular"
VERSION = "0.400"
PS_NAME = "LigFR-Regular"

#: Glyphes considérés comme des voyelles pour le blocage des nasales.
#: (Noms de glyphes : le lexer FEA n'accepte pas les caractères accentués.)
VOWELS = (
    "a e i o u y "
    "agrave acircumflex adieresis eacute egrave ecircumflex edieresis "
    "icircumflex idieresis ocircumflex odieresis "
    "ugrave ucircumflex udieresis ydieresis oe ae"
)

#: Le e muet passe en exposant (``e.sup``) et doit rester un contexte bloquant.
---

def _fixed_timestamp() -> int:
    """Secondes depuis 1904-01-01 (époque TrueType), figées à la version."""
  
… [4102 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"import argparse\\nimport copy\\nimport json\\nfrom datetime import datetime, timezone\",\"import argparse\\nimport copy\\nimport json\\nfrom dataclasses import  … [1968 caractères tronqués]`

  ```
61:VERSION = "0.500"
71:class Variant:
79:    Variant("fused", "Lig-FR", "LigFR-Regular"),
80:    Variant("stack", "Lig-FR Pile", "LigFRPile-Regular", stack=True),
162:def rename(font: TTFont, variant: Variant) -> None:
179:        3: f"{VERSION};LIGF;{variant.ps_name}",
181:        5: f"Version {VERSION}",
196:    font["head"].fontRevision = float(VERSION)
529:    ttf_path = out_dir / f"{PS_NAME}.ttf"
537:    woff2_path = out_dir / f"{PS_NAME}.woff2"
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"def add_ligature_glyphs\\|def _geminated_glyph\\|def _prepare_font\\|def build(\\|def main\" src/ligfr/build.py", "description": "Locate functions to patch"}`

  ```
220:def add_ligature_glyphs(font: TTFont) -> None:
251:def _geminated_glyph(font: TTFont, letter: str):
406:def _prepare_font(base_font: Path) -> TTFont:
511:def build(
570:def main() -> None:
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '220,250p' src/ligfr/build.py; echo ---; sed -n '406,425p' src/ligfr/build.py; echo ---; sed -n '570,590p' src/ligfr/build.py", "description": "Read exact sections"}`

  ```
def add_ligature_glyphs(font: TTFont) -> None:
    """Compose les ligatures : hampes superposées, contours fusionnés."""
    glyf = font["glyf"]
    hmtx = font["hmtx"]
    glyph_set = font.getGlyphSet()
    x_height = font["OS/2"].sxHeight
    geometries: dict[str, Geometry] = {}

    def geometry(name: str) -> Geometry:
        if name not in geometries:
            if name not in glyf:
                raise KeyError(f"glyphe de base absent d'Inter : {name}")
            geometries[name] = Geometry(glyph_set, name, x_height)
        return geometries[name]

    for lig in LIGATURES:
        for name in lig.sequence:
            geometry(name)
        offsets = None
        if uses_stem_join(lig):
            offsets = stem_offsets(lig.sequence, geometries)
        if offsets is None:
            offsets = overlap_offsets(glyf, lig.sequence, OVERLAP)
        glyph = union_glyph(glyph_set, lig.sequence, offsets, glyf)
        glyf[lig.glyph] = glyph
        hmtx[lig.glyph] = (
            offsets[-1] + hmtx[lig.sequence[-1]][0],
            glyph.xMin,
        )


---
def _prepare_font(base_font: Path) -> TTFont:
    """Inter instanciée, renommée, avec les doublons et les ligatures
… [1114 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"def add_ligature_glyphs(font: TTFont) -> None:\\n    \\\"\\\"\\\"Compose les ligatures : hampes superposées, contours fusionnés.\\\"\\\"\\\"\\n    glyf = font[\ … [5427 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
Lig-FR : 1005 glyphes, 25 ligatures
dist/LigFRPile-Regular.ttf  (119 Kio)
dist/LigFRPile-Regular.woff2 (42 Kio)
Lig-FR Pile : 1005 glyphes, 25 ligatures
demo/ligatures.js
  ```

### 🤖 Assistant

⏵ Inspection de la fonte Pile : hauteur des piles, métriques et aperçu ASCII

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nfor p in ['dist/LigFR-Regular.ttf','dist/LigFRPile-Regular.ttf']:\n    f=TTFont(p)\n    print('==',p, 'family', f['name'].getDebugName(1), 'asc', f['hhea'].ascent, 'desc', … [584 caractères tronqués]`

  ```
== dist/LigFR-Regular.ttf family Lig-FR asc 1984 desc -494 typoAsc 1984 winAsc 2269
   ph.liga bbox 158 -418 1925 1490 adv (2083, 158)
   eau.liga bbox 104 -26 2651 1132 adv (2809, 104)
   ain.liga bbox 90 -26 1709 1539 adv (1867, 90)
== dist/LigFRPile-Regular.ttf family Lig-FR Pile asc 2900 desc -500 typoAsc 2900 winAsc 2900
   ph.liga bbox 134 0 848 2229 adv (943, 134)
   eau.liga bbox 101 -10 814 2551 adv (912, 101)
   ain.liga bbox 106 0 777 2837 adv (911, 106)
============== ph (pile)
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                    ....    ..::..                          
                    %@@# .+@@@@@@@
… [14695 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tests de la fonte Pile : familles, métriques, piles plus hautes et plus étroites, façonnage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('from ligfr.build import DEMO_HEADER, build, demo_js','from ligfr.build import DEMO_HEADER, VARIANTS, build, demo_js')\ns=s.replace('''@pytest.fixture(scope=\"ses … [2967 caractères tronqués]`

  ```
E         
E         comparison failed
E         Obtained: 0.5
E         Expected: 0.4 ± 0.001

tests/test_font.py:210: AssertionError
=========================== short test summary info ============================
FAILED tests/test_font.py::test_version - assert 0.5 == 0.4 ± 0.001
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/pytest.approx(0.4, abs=0.001)/pytest.approx(0.5, abs=0.001)/' tests/test_font.py && .venv/bin/python -m pytest 2>&1 | tail -3", "description": "Fix version test and rerun"}`

  ```
........................................................................ [ 77%]
.........................................                                [100%]
185 passed in 16.53s
  ```

### 🤖 Assistant

⏵ Intégration de la fonte Pile à la démo : `@font-face`, sélecteur de fonte, interlignage adapté

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/style.css'; s=open(p).read()\ns=s.replace('''@font-face {\n  font-family: \"Lig-FR\";\n  src: url(\"../dist/LigFR-Regular.woff2?v=4\") format(\"woff2\"),\n       url(\"../dist/LigFR-Regular.ttf?v=4\") format( … [2706 caractères tronqués]`

  ```
demo/style.css:11:  font-family: "Lig-FR Pile";
demo/style.css:34:  --family: "Lig-FR", Georgia, serif;
demo/style.css:38:  --family: "Lig-FR Pile", Georgia, serif;
demo/style.css:160:  font-family: var(--family);
demo/style.css:233:  font-family: var(--family);
demo/style.css:250:  font-family: var(--family);
demo/test.css:117:  font-family: var(--family);
demo/test.css:197:  font-family: var(--family);
demo/test.css:246:  font-family: var(--family);
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('demo/style.css?v=4','demo/style.css?v=5')\ns=s.replace('demo/ligatures.js?v=4','demo/ligatures.js?v=5')\ns=s.replace('demo/app.js?v=4','demo/app.js?v=5')\ns=s.replace('' … [1435 caractères tronqués]`

  ```
8:  <link rel="stylesheet" href="demo/style.css?v=5">
9:  <script src="demo/ligatures.js?v=5" defer></script>
10:  <script src="demo/app.js?v=5" defer></script>
41:        <select id="family">
92:  font-family: "Lig-FR";
99:  font-family: "Lig-FR", system-ui, sans-serif;
149:      <strong>Lig-FR</strong> 0.5 — dérivé d'<a href="https://github.com/rsms/inter">Inter</a>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/app.js'; s=open(p).read()\ns=s.replace('''  const specimen = document.getElementById(\"sample\");''','''  const specimen = document.getElementById(\"sample\");\n  const family = document.getElementById(\"fami … [1168 caractères tronqués]`

  ```
js ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='test.html'; s=open(p).read()\ns=s.replace('demo/style.css?v=4','demo/style.css?v=5')\ns=s.replace('demo/test.css?v=4','demo/test.css?v=5')\ns=s.replace('demo/ligatures.js?v=4','demo/ligatures.js?v=5')\ns=s.replace … [3418 caractères tronqués]`

  ```
js ok
........................................................................ [ 77%]
.........................................                                [100%]
  ```

### 🤖 Assistant

⏵ Validation navigateur des deux fontes : soudée et Pile

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8130 >/tmp/http8.log 2>&1 & echo $! > /tmp/http8.pid) && sleep 1 && for q in \"?v=5\" \"?fonte=pile&v=5\"; do echo \"=== $q ===\"; rm -rf /tmp/chr8; timeout 90 google-chrome --headless=new --disable-gpu --no-sa … [444 caractères tronqués]`

  ```
=== ?v=5 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
id="detail-family">Lig-FR, Georgia, serif
=== ?fonte=pile&v=5 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR Pile chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
id="detail-family">"Lig-FR Pile", Georgia, serif
  ```

### 🤖 Assistant

⏵ Documentation des deux fontes et vérification des tailles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && ls -l dist && grep -n \"## Le principe\\|## Les vingt-cinq\\|## Utilisation\\|## Comment ça marche\\|## Tester dans le navigateur\\|Les fichiers sont\" README.md", "description": "Check dist sizes and README anchors"}`

  ```
total 328
-rw-r--r--. 1 stephane stephane 121932  3 déc 15:54 LigFRPile-Regular.ttf
-rw-r--r--. 1 stephane stephane  43240  3 déc 15:54 LigFRPile-Regular.woff2
-rw-r--r--. 1 stephane stephane 121868  3 déc 15:54 LigFR-Regular.ttf
-rw-r--r--. 1 stephane stephane  43204  3 déc 15:54 LigFR-Regular.woff2
20:## Le principe
32:## Les vingt-cinq ligatures
109:## Utilisation
130:Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` (42 Kio) et
139:## Comment ça marche
205:## Tester dans le navigateur
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''Lig-FR est une **police web française à ligatures**. Vingt-cinq graphèmes qui\nnotent un son simple — `ph`, `eau`, `an`, `en`, `eu`, `in`… — sont soudés en un\nseul sig … [5063 caractères tronqués]`

  ```
13:verticalement dans **Lig-FR Pile**. Les lettres restent reconnaissables :
33:## Deux fontes
38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 72 %, la dernière sur la ligne de base | apprentissage : chaque lettre reste distincte |
134:  font-family: "Lig-FR Pile";
135:  src: url("dist/LigFRPile-Regular.woff2") format("woff2");
147:  font-family: "Lig-FR Pile", system-ui, sans-serif;
159:`LigFRPile-Regular.woff2` (42 Kio chacun), avec leurs `.ttf` (119 Kio). Les deux
295:dist/            LigFR-Regular.* et LigFRPile-Regular.*
  ```

### 🤖 Assistant

⏵ Documentation de la fonte Pile et passage en version 0.5

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='docs/phonologie.md'; s=open(p).read()\ns=s.replace('''## Le doublage des consonnes''','''## La fonte Pile\n\nLa seconde famille, `Lig-FR Pile`, ne soude pas les lettres : elle les **empile\nverticalement**. Le des … [1521 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (119 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
Lig-FR : 1005 glyphes, 25 ligatures
dist/LigFRPile-Regular.ttf  (119 Kio)
dist/LigFRPile-Regular.woff2 (42 Kio)
Lig-FR Pile : 1005 glyphes, 25 ligatures
demo/ligatures.js
.........................................                                [100%]
185 passed in 15.30s
reproductible
  ```

### 🤖 Assistant

⏵ Contrôle de la démo avec la fonte Pile, puis commit de la 0.5

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8131 >/tmp/http9.log 2>&1 & echo $! > /tmp/http9.pid) && sleep 1 && rm -rf /tmp/chr9 && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chr9 --virtual-time-budget=12000 - … [445 caractères tronqués]`

  ```
<body class="liga-on pile">
id="family"
<option value="pile">
id="sample" contenteditable="true" spellcheck="false" style="font-feature-settings: &quot;liga&quot;, &quot;clig&quot;, &quot;calt&quot;;"
 M README.md
 M demo/app.js
 M demo/style.css
 M demo/test.css
 M demo/test.js
 M dist/LigFR-Regular.ttf
 M dist/LigFR-Regular.woff2
 M docs/phonologie.md
 M index.html
 M pyproject.toml
 M src/ligfr/__init__.py
 M src/ligfr/build.py
 M src/ligfr/table.py
 M test.html
 M tests/test_font.py
?? dist/LigFRPile-Regular.ttf
?? dist/LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Commit de la 0.5 et publication des deux fontes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.5 — seconde fonte Pile : ligatures empilées verticalement\" -m \"Nouvelle famille Lig-FR Pile, construite sur la même base Inter et les mêmes\nfonctions liga/clig/calt. Les 25 ligatures y sont … [712 caractères tronqués]`

  ```
35b78fe Lig-FR 0.5 — seconde fonte Pile : ligatures empilées verticalement
448657c Lig-FR 0.4 — points de gémination lisibles, muettes actives par défaut
  ```

### 🤖 Assistant

⏵ Push et attente du déploiement de la 0.5

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.commit[0:7]' 2>/dev/null);  … [149 caractères tronqués]`

  ```
pushed
pages: building 35b78fe
pages: building 35b78fe
pages: building 35b78fe
pages: building 35b78fe
pages: built 35b78fe
  ```

### 🤖 Assistant

⏵ Validation publique des deux fontes et état de la CI

- **bash** `{"command": "for q in \"?v=5\" \"?fonte=pile&v=5\"; do echo \"=== $q ===\"; rm -rf /tmp/chrP; timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrP --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html$q\" > /tmp/pubP.html 2 … [478 caractères tronqués]`

  ```
=== ?v=5 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
id="detail-family">Lig-FR, Georgia, serif
=== ?fonte=pile&v=5 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR Pile chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
id="detail-family">"Lig-FR Pile", Georgia, serif
--- ci ---
in_progress  35b78fe
  ```

### 🤖 Assistant

⏵ Clone propre des deux fontes et attente de la CI

- **bash** `{"command": "rm -rf /tmp/ligfr-clone5 && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone5 && cd /tmp/ligfr-clone5 && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py >/dev/null && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m p … [257 caractères tronqués]`

  ```
.........................................                                [100%]
7e3c4d08fa50cc763eaeb2a3890f7025d0f3c9cb4475b75df9c89f0d4b48ba4f  dist/LigFRPile-Regular.ttf
4032678e1805dc6198ba79cdb7540d5116b4c81da59b87782e4f16f5dfad8280  dist/LigFRPile-Regular.woff2
89766d737faa93bb11ac8002223bd761b70be0d6d9176a77b47267ec3e53050f  dist/LigFR-Regular.ttf
ff96fadf47a8672b6d08a72336bd62acc6b8bad8b62802473f908c3aaaeef40c  dist/LigFR-Regular.woff2
7e3c4d08fa50cc763eaeb2a3890f7025d0f3c9cb4475b75df9c89f0d4b48ba4f  dist/LigFRPile-Regular.ttf
4032678e1805dc6198ba79cdb7540d5116b4c81da59b87782e4f16f5dfad8280  dist/LigFRPile-Regular.woff2
89766d737faa93bb11ac8002223bd761b70be0d6d9176a77b47267ec3e53050f  dist/LigFR-Regular.ttf
ff96fadf47a8672b6d08a72336bd62acc6b8bad8b62802473f908c3aaaeef40c  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ CI et release v0.5.0 avec les quatre fichiers

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && for i in $(seq 1 30); do o=$(gh run list --repo stephanedenis/lig-fr --workflow build.yml --limit 1 --json status,conclusion --jq '.[0].status+\" \"+.[0].conclusion'); echo \"ci: $o\"; case \"$o\" in completed*) break;; esac; sleep 6; … [1403 caractères tronqués]`

  ```
ci: completed success
https://github.com/stephanedenis/lig-fr/releases/tag/v0.5.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
LigFRPile-Regular.ttf
LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Seconde fonte livrée en 0.5 : pile verticale, mêmes règles, mêmes tests

## Ce qui a été fait

**Lig-FR Pile** est une deuxième famille, construite sur la même base Inter et les mêmes fonctions OpenType (`liga`, `clig`, `calt`). Seul le dessin des 25 ligatures change :

- les lettres sont **empilées verticalement**, réduites à **72 %** ;
- la **première lettre est en haut**, la **dernière posée sur la ligne de base** : `ph` = `p` au-dessus de `h`, `eau` = `e` au-dessus de `a` au-dessus de `u` ;
- écart vertical de 40 unités, largeur = celle de la plus large lettre ;
- l’ascendante du fichier Pile passe à **2900 unités** pour que les piles de trois lettres (`eau`, `ain`, `ein`, `aim`, avec le `i` pointé) tiennent dans la ligne ;
- interlignage conseillé : **1,7 à 1,9**.

L’objectif est bien celui de l’apprenant : la grappe reste un seul signe — donc un seul son à apprendre — mais chaque lettre de l’écriture source reste visible et distincte.

## Où l’essayer

- **Démo avec sélecteur « Fonte »** : <https://stephanedenis.github.io/lig-fr/>
- **Directement en Pile** : <https://stephanedenis.github.io/lig-fr/?fonte=pile>
- **Tests des deux fontes** : <https://stephanedenis.github.io/lig-fr/test.html> — le sélecteur de fonte relance les mesures ; `?fonte=pile` ouvre directement la Pile.
- **Release v0.5.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.5.0>

## Vérifications

- **Lig-FR** et **Lig-FR Pile** passent toutes les deux : **25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes** dans Chrome headless, en local et sur l’URL publique.
- **185 tests Python** (dont les piles : familles, métriques, piles plus hautes et plus étroites, façonnage, intégration avec `clig`/`calt`).
- Construction **reproductible** : un clone propre reconstruit les quatre fichiers à l’identique (mêmes SHA-256).
- WOFF2 **42 Kio**, TTF **119 Kio** par fonte ; quatre fichiers dans `dist/`.

## Usage

```css
@font-face {
  font-family: "Lig-FR Pile";
  src: url("dist/LigFRPile-Regular.woff2") format("woff2");
}

.apprentissage {
  font-family: "Lig-FR Pile", system-ui, sans-serif;
  line-height: 1.8;
  font-feature-settings: "liga" 1, "clig" 1;
}
```

Le générateur `tools/build.py` construit désormais les deux fontes en une passe. Si tu veux modifier l’ordre de la pile (par exemple première lettre en bas), c’est `_stack_offsets` dans `src/ligfr/build.py` ; l’échelle, l’écart et les métriques sont dans `table.py`.


## Tour 7

### 👤 Utilisateur

les caractères superposés doivent être un peu plus petit et ne pas se toucher en mod pile. Ils pourraient quand c'est possible suivre la ligne du haut des caractères et dépasser par le bas s'il n'y a que 2 lettres. Certaines lettres muettes ne le sont pas : "et" se prononce é, doit donc tre lié, de même pour le ez de "nez" certaines ligatures sont standardisée comme le oe de coeur, on doit s'en inspirer.

### 🤖 Assistant

⏵ Deux ajustements à valider : la pile (échelle, haut aligné) et les ligatures `et`/`ez` comme vrais glyphes. Je teste d'abord la contextuelle FEA

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/test_et.py <<'PY'\nimport sys; sys.path.insert(0,'src')\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent\ … [1463 caractères tronqués]`

  ```
'et ' ['e', 'et.liga', 'space']
'net ' ['n', 'e', 'et.liga', 'space']
'chouette ' ['c', 'h', 'o', 'u', 'e', 't', 't', 'e', 'space']
'jouet ' ['j', 'o', 'u', 'e', 'et.liga', 'space']
'nez ' ['n', 'e', 'ez.liga', 'space']
'assez ' ['a', 's', 's', 'e', 'ez.liga', 'space']
'gaz ' ['g', 'a', 'z', 'space']
'et,' ['e', 't', 'comma']
  ```

### 🤖 Assistant

⏵ Test de la stratégie `e.et` + ligature contextuelle pour `et`/`ez` (sans toucher à `chouette`)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat > /tmp/test_et2.py <<'PY'\nimport sys; sys.path.insert(0,'src')\nfrom fontTools.ttLib import TTFont\nfrom fontTools.varLib.instancer import instantiateVariableFont\nfrom fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent … [1607 caractères tronqués]`

  ```
'et ' ['et.liga', 'space']
'net ' ['n', 'et.liga', 'space']
'chouette ' ['c', 'h', 'o', 'u', 'e', 't', 't', 'e', 'space']
'jouet ' ['j', 'o', 'u', 'et.liga', 'space']
'nez ' ['n', 'ez.liga', 'space']
'assez ' ['a', 's', 's', 'ez.liga', 'space']
'chantez ' ['c', 'h', 'a', 'n', 't', 'ez.liga', 'space']
'gaz ' ['g', 'a', 'z', 'space']
  ```

### 🤖 Assistant

⏵ Ajout des ligatures `et`/`ez` (contexte final) et nouvelle règle de pile : plus petite, haut aligné, débordement bas pour deux lettres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read()\ns=s.replace('''    Ligature(\"ei\", (\"e\", \"i\"), \"ɛ\", \"neige\"),''','''    Ligature(\"ei\", (\"e\", \"i\"), \"ɛ\", \"neige\"),\n    Ligature(\"et\", (\"e\", \"t\"), \"e … [1164 caractères tronqués]`

  ```
49:    Ligature("et", ("e", "t"), "e", "et", note="t final muet"),
76:CONTEXTUAL = frozenset({"et", "ez"})
100:STACK_SCALE = 0.62
101:STACK_GAP = 80
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('''from .table import (\n    GEMINATION,''','''from .table import (\n    CONTEXTUAL,\n    GEMINATION,''')\ns=s.replace('VERSION = \"0.500\"','VERSION = \"0.600\"' … [4906 caractères tronqués]`

  ```
add_ligature_glyphs(font, stack=variant.stack)
    ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 224, in add_ligature_glyphs
    add_stacked_ligature_glyphs(font)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/src/ligfr/build.py", line 296, in add_stacked_ligature_glyphs
    raise ValueError(
        f"{lig.grapheme} : pile descend à {bottom:.0f} < {STACK_DESCENDER}"
    )
ValueError: ph : pile descend à -847 < -650
  ```

### 🤖 Assistant

⏵ Ajustement de la profondeur : les piles `ph`/`ch` descendent à −847, je porte la descendante à −900

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/STACK_DESCENDER = -650/STACK_DESCENDER = -900/' src/ligfr/build.py && .venv/bin/python tools/build.py 2>&1 | tail -10", "description": "Set stack descender to -900 and rebuild"}`

  ```
dist/LigFR-Regular.ttf  (120 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
Lig-FR : 1009 glyphes, 27 ligatures
dist/LigFRPile-Regular.ttf  (120 Kio)
dist/LigFRPile-Regular.woff2 (42 Kio)
Lig-FR Pile : 1009 glyphes, 27 ligatures
demo/ligatures.js
  ```

### 🤖 Assistant

⏵ Inspection des nouvelles ligatures et de la pile haut-alignée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nfor P in ['dist/LigFR-Regular.ttf','dist/LigFRPile-Regular.ttf']:\n    f=TTFont(P); order=f.getGlyphOrder()\n    print('==',P, f['name'].getDebugNa … [636 caractères tronqués]`

  ```
== dist/LigFR-Regular.ttf Lig-FR asc 1984 desc -494
   et.liga bbox 104 -24 1583 1384 adv (1624, 104)
   ez.liga bbox 104 -24 1853 1132 adv (1979, 104)
   ph.liga bbox 158 -418 1925 1490 adv (2083, 158)
   eau.liga bbox 104 -26 2651 1132 adv (2809, 104)
   ain.liga bbox 90 -26 1709 1539 adv (1867, 90)
   'et ' ['et.liga', 'space']
   'nez ' ['n', 'ez.liga', 'space']
   'chouette ' ['ch.liga', 'ou.liga', 'e', 't.gem', 'e.sup', 'space']
   'chantez ' ['ch.liga', 'an.liga', 't', 'ez.liga', 'space']
   'jouet ' ['j', 'ou.liga', 'et.liga', 'space']
   'phare ' ['ph.liga', 'a', 'r', 'e.sup', 'space']
   'beau ' ['b', 'eau.liga', 'space']
== dist/LigFRPile-Regular.ttf Lig-FR Pile asc 2900 desc -900
   et.liga bbox 84 -545 698 1118 adv (780, 84)
   ez.liga bbox 84 -372 698 1118 adv (780, 84)
   ph.liga bbox 118 -847 733 1118 adv (817, 118)
   eau.liga bbox 90 -9 704 2288 adv (791, 90)
   ain.liga bbox 94 0 672 2534 adv (790, 94)
   'et ' ['et.liga', 'space']
   'nez ' ['n', 'ez.liga', 'space']
   'chouette ' ['ch.liga', 'ou.liga', 'e', 't.gem', 'e.sup', 'space']
   'chantez ' ['ch.liga', 'an.liga', 't', 'ez.liga', 'space']
   'jouet ' ['j', 'ou.liga', 'et.liga', 'space']
   'phare ' ['ph.l
… [71 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour des tests : `et`/`ez` contextuels, pile haut-alignée, version 0.6

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('assert font[\"head\"].fontRevision == pytest.approx(0.5, abs=0.001)','assert font[\"head\"].fontRevision == pytest.approx(0.6, abs=0.001)')\ns=s.replace('''    d … [4783 caractères tronqués]`

  ```
>       assert shaper.shape(word) == expected
E       AssertionError: assert ['u', 'n.nonn... 'e', 'space'] == ['u', 'n.nonn...sup', 'space']
E         
E         At index 2 diff: 'e' != 'e.sup'
E         Use -v to get more diff

tests/test_font.py:257: AssertionError
=========================== short test summary info ============================
FAILED tests/test_font.py::test_silent_letters_in_superscript[blanc ] - Asser...
FAILED tests/test_font.py::test_silent_letters_in_superscript[une ] - Asserti...
  ```

### 🤖 Assistant

⏵ Ordre des lookups corrigé : `et`/`ez` d'abord, puis les muettes, puis les ligatures et le blocage nasal

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\nstart=s.index('    return f\"\"\"\\\\\\nlanguagesystem DFLT dflt;')\nend=s.index('\"\"\"', start+20)+3\nnew='''    return f\"\"\"\\\\\nlanguagesystem DFLT dflt;\nlanguagesyst … [1764 caractères tronqués]`

  ```
........................................................................ [ 36%]
........................................................................ [ 73%]
...................................................                      [100%]
  ```

### 🤖 Assistant

⏵ Page de test et démo : 27 ligatures, `et`/`ez` affichées avec un déclencheur de fin de mot

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='test.html'; s=open(p).read()\ns=s.replace('<h2>1. Les vingt-cinq ligatures</h2>','<h2>1. Les vingt-sept ligatures</h2>')\nopen(p,'w').write(s)\n\np='demo/test.js'; s=open(p).read()\ns=s.replace('''    [\"nez\", \" … [2742 caractères tronqués]`

  ```
js ok
  ```

### 🤖 Assistant

⏵ Interlignage de la Pile et préparation des URLs v=6

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/style.css'; s=open(p).read()\ns=s.replace('body.pile .specimen-text { line-height: 1.95; }','body.pile .specimen-text { line-height: 2; }')\ns=s.replace('body.pile .rendered { line-height: 1.5; }','body.pile  … [1069 caractères tronqués]`

  ```
index.html:8:  <link rel="stylesheet" href="demo/style.css?v=6">
index.html:9:  <script src="demo/ligatures.js?v=6" defer></script>
index.html:10:  <script src="demo/app.js?v=6" defer></script>
test.html:8:  <link rel="stylesheet" href="demo/style.css?v=6">
test.html:9:  <link rel="stylesheet" href="demo/test.css?v=6">
test.html:10:  <script src="demo/ligatures.js?v=6" defer></script>
test.html:11:  <script src="demo/test.js?v=6" defer></script>
demo/style.css:3:  src: url("../dist/LigFR-Regular.woff2?v=6") format("woff2"),
demo/style.css:4:       url("../dist/LigFR-Regular.ttf?v=6") format("truetype");
demo/style.css:12:  src: url("../dist/LigFRPile-Regular.woff2?v=6") format("woff2"),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"Vingt\\|vingt\\|72 %\\|40 unités\\|2900\\|-500\\|nez\\|25 ligatures\\|397\\|1005\\|42 Kio\\|119 Kio\\|1209\" README.md docs/phonologie.md | head -40", "description": "Locate README/doc references to update"}`

  ```
README.md:10:Lig-FR est une **police web française à ligatures**, en deux fontes. Vingt-cinq
README.md:19:> vérification des 25 ligatures et des blocages, mesurés dans votre navigateur.
README.md:38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 72 %, la dernière sur la ligne de base | apprentissage : chaque lettre reste distincte |
README.md:41:et les mêmes règles contextuelles. Seul le dessin des 25 ligatures change :
README.md:43:empilés. L'ascendante du fichier est portée à 2900 unités pour que les piles
README.md:46:## Les vingt-cinq ligatures
README.md:81:140 unités (0,07 em) : ils ne la touchent pas et restent visibles à petite
README.md:102:avec un petit `x`, `beaucoup` avec un petit `p`, `nez` avec un petit `z`,
README.md:159:`LigFRPile-Regular.woff2` (42 Kio chacun), avec leurs `.ttf` (119 Kio). Les deux
README.md:183:4. **Fonction `liga`.** Vingt-cinq règles de substitution compilent en une
README.md:200:   combinants, la ponctuation et l'euro ; les 1005 glyphes restants pèsent
README.md:201:   42 Kio en WOFF2.
README.md:209:sont réduites à 72 %, empilées de haut en bas (première lettre en haut, dernière
README.md:210:posée sur la ligne de base), avec un 
… [758 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '46,90p' README.md; echo \"--- pile ---\"; sed -n '205,245p' README.md", "description": "Read README table and Pile sections"}`

  ```
## Les vingt-cinq ligatures

| Graphème | Son | Exemple | Remarque |
|---|---|---|---|
| `ph` | /f/ | phare | |
| `ch` | /ʃ/ | chat | sauf `ch` dur (chrétien, chœur) |
| `gn` | /ɲ/ | montagne | sauf `g`+`n` en hiatus (stagner) |
| `qu` | /k/ | quatre | |
| `eau` | /o/ | beau | |
| `au` | /o/ | aussi | |
| `ai` | /ɛ/ | maison | |
| `ei` | /ɛ/ | neige | |
| `eu` | /ø/ | deux | |
| `œu` | /ø/ | cœur | |
| `ou` | /u/ | loup | |
| `oi` | /wa/ | roi | |
| `an` | /ɑ̃/ | grand | pas devant voyelle ni `n`/`m` |
| `am` | /ɑ̃/ | champ | devant `p` ou `b` |
| `en` | /ɑ̃/ | enfant | pas devant voyelle ni `n`/`m` |
| `em` | /ɑ̃/ | temps | devant `p` ou `b` |
| `in` | /ɛ̃/ | vin | pas devant voyelle |
| `im` | /ɛ̃/ | important | devant `p` ou `b` |
| `ain` | /ɛ̃/ | pain | |
| `ein` | /ɛ̃/ | plein | |
| `aim` | /ɛ̃/ | faim | |
| `on` | /ɔ̃/ | bon | pas devant voyelle ni `n`/`m` |
| `om` | /ɔ̃/ | ombre | devant `p` ou `b` |
| `un` | /œ̃/ | brun | pas devant voyelle |
| `um` | /œ̃/ | parfum | |

## Le doublage des consonnes

Une consonne doublée note un seul son. Lig-FR la réduit à **une lettre suivie de
deux points de gémination** : deux points sous la lettre, ou au-dessus pour les
descendantes (`p
… [2978 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '95,120p' README.md; echo ---; sed -n '176,205p' README.md; echo ---; sed -n '252,266p' README.md", "description": "Read silent, build, test sections"}`

  ```
une durée : le `ll` de `ville` et celui de `fille` sont marqués de la même
façon.

## Les lettres muettes

La fonction **`calt`** met les lettres muettes finales en exposant : `chat` avec
un petit `t`, `grand` avec un petit `d`, `maisons` avec un petit `s`, `deux`
avec un petit `x`, `beaucoup` avec un petit `p`, `nez` avec un petit `z`,
`blanc` avec un petit `c`, `porte` avec un petit `e`. L'exposant est réduit à
55 % et remonté à hauteur de capitale.

C'est une **heuristique de contexte**, pas un dictionnaire :

- `e` final marqué après au moins deux lettres (`porte`, `bonne`, `elle`) ;
  pas dans `le`, `de` ;
- `s`, `t`, `d`, `x`, `p`, `z` finaux ;
- `c` final seulement après `n` ou `r` (`blanc`, `porc`), pas dans `avec` ;
- exceptions non traitées : `sens`, `fils`, `net`, `sept`, `but`, `sud`,
  `donc`, `cap`, `index`, `gaz` ; `temps` et `enfants` ne marquent que le `s`
  (le `p` et le `t` ne sont pas finaux) ;
- la règle a besoin d'une **espace ou d'une ponctuation** après la lettre : le
  dernier mot d'un texte sans ponctuation finale n'est pas traité.

La couche est **active par défaut** (fonction `calt`, fusionnée dans le `calt`
d'Inter) ; `font-feature-settings: "calt" 0` l
… [2992 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('en deux fontes. Vingt-cinq\\ngraphèmes','en deux fontes. Vingt-sept\\ngraphèmes')\ns=s.replace('vérification des 25 ligatures','vérification des 27 ligatures')\ns=s.repla … [5482 caractères tronqués]`

  ```
10:Lig-FR est une **police web française à ligatures**, en deux fontes. Vingt-sept
13:verticalement dans **Lig-FR Pile**. Les lettres restent reconnaissables :
19:> vérification des 27 ligatures et des blocages, mesurés dans votre navigateur.
23:Le français écrit un même son avec plusieurs lettres. /f/ s'écrit `f` ou `ph` ;
24:/o/ s'écrit `o`, `au` ou `eau` ; /ɑ̃/ s'écrit `an`, `am`, `en` ou `em`. Le projet
28:Cette version 0.1 réalise le principe par **ligature graphique** : les lettres
29:sont composées et soudées, elles ne sont pas remplacées par une transcription
31:décide quelles séquences se lient — et lesquelles ne se lient pas.
37:| **Lig-FR** | lettres soudées : hampes superposées, contours fusionnés | lecture courante |
38:| **Lig-FR Pile** | lettres empilées verticalement, réduites à 62 % ; deux lettres suivent la ligne du haut et dépassent en bas, trois restent sur la ligne de base | apprentissage : chaque lettre reste distincte |
40:La fonte Pile garde la même table, les mêmes fonctions `clig`, `calt` et `liga`,
41:et les mêmes règles contextuelles. Seul le dessin des 27 ligatures change :
42:`ph` devient un `p` au-dessus d'un `h`, `eau` un `e`, un `a` et un `u`
43:emp
… [544 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read().replace('Cette version 0.1 réalise','Cette version réalise'); open(p,'w').write(s)\np='docs/phonologie.md'; s=open(p).read()\ns=s.replace('''- échelle 72 %, écart vertical de 40 unités … [2939 caractères tronqués]`

  ```
139:- échelle **62 %**, écart vertical de **80** unités, padding horizontal de 20 ;
147:- l'ascendante du fichier est portée à 2900 unités, la descendante à −900 et
148:  l'interligne à 80, pour que les piles de trois lettres (`eau`, `ain`, `ein`,
156:## et, ez : deux ligatures contextuelles
215:| `z` | finale | `riz` (dans `nez`, `ez` est la ligature /e/) |
  ```

### 🤖 Assistant

⏵ Contrôle visuel des ligatures `et`/`ez` et des piles haut-alignées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor P,label,words in [('dist/LigFR-Regular.ttf','fused',['et','ez']),('dist/LigFRPile-Regular.ttf','pile',['ph', … [188 caractères tronqués]`

  ```
============ fused et
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                     .+++.                
                                     :@@@-                
                     ...             :@@@-                
                .-*%@@@@@@#+:     +@@@@@@@@@@%            
               +@@@%*+==+#@@@#.   :++*@@@*+++=           
… [16217 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification directe des contours de `et.liga` dans les deux fontes (pile ou soudée ?)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport freetype\nfrom PIL import Image\nfrom fontTools.ttLib import TTFont\ndef art(path,name,cols=50):\n    f=TTFont(path); order=f.getGlyphOrder(); gid={n:i for i,n in enumerate(order)}\n    face=freetype. … [816 caractères tronqués]`

  ```
== dist/LigFR-Regular.ttf et.liga bitmap 87 84
                                   ######         
                                   ######         
                                   ######         
                                   ######         
            ++++++++++        +++++######++++++++ 
        +################+   #################### 
     +######################+#################### 
    #########++    ++#########+++++######++++++++ 
  +#######+            +#######    ######         
  ######+                +######   ######         
 ######+                  #######  ######         
+#####+                    ######  ######         
######+++++++++++++++++++++######+ ######         
#################################+ ######         
#################################+ ######         
######+                            ######         
+#####+                            ######         
 ######                            ######         
 +######                  +#+++    ######         
  +######+               +######+  ######+        
   +########+         ++#######+   +######+       
     +########################      ############# 
       +###################+   
… [7513 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation navigateur des 27 ligatures et des deux fontes après les changements

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8132 >/tmp/http10.log 2>&1 & echo $! > /tmp/http10.pid) && sleep 1 && for q in \"?v=6\" \"?fonte=pile&v=6\"; do echo \"=== $q ===\"; rm -rf /tmp/chr10; timeout 90 google-chrome --headless=new --disable-gpu --no … [406 caractères tronqués]`

  ```
=== ?v=6 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
=== ?fonte=pile&v=6 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR Pile chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
  ```

### 🤖 Assistant

⏵ Contrôle des références obsolètes, version 0.6 et reproductibilité finale

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (grep -rn \"vingt-cinq\\|25 ligatures\\|72 %\\|40 unités\\|1005\\|119 Kio\\|ss09\\|petit \\`z\\`\" README.md docs test.html index.html src 2>/dev/null || echo \"aucune référence obsolète\"); python3 - <<'PY'\np='pyproject.toml'; s=ope … [527 caractères tronqués]`

  ```
README.md:90:140 unités (0,07 em) : ils ne la touchent pas et restent visibles à petite
README.md:111:avec un petit `x`, `beaucoup` avec un petit `p`, `riz` avec un petit `z`,
README.md:193:4. **Fonction `liga`.** Vingt-sept ligatures : vingt-cinq règles directes et
docs/phonologie.md:184:140 unités de la lettre : ils ne la touchent pas et restent visibles.
docs/phonologie.md:204:exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.
dist/LigFR-Regular.ttf  (120 Kio)
dist/LigFR-Regular.woff2 (42 Kio)
Lig-FR : 1009 glyphes, 27 ligatures
dist/LigFRPile-Regular.ttf  (120 Kio)
dist/LigFRPile-Regular.woff2 (42 Kio)
Lig-FR Pile : 1009 glyphes, 27 ligatures
demo/ligatures.js
...................................................                      [100%]
195 passed in 14.77s
reproductible
total 328
-rw-r--r--. 1 stephane stephane 122492  3 déc 16:21 LigFRPile-Regular.ttf
-rw-r--r--. 1 stephane stephane  43340  3 déc 16:21 LigFRPile-Regular.woff2
-rw-r--r--. 1 stephane stephane 122464  3 déc 16:20 LigFR-Regular.ttf
-rw-r--r--. 1 stephane stephane  43400  3 déc 16:20 LigFR-Regular.woff2
  ```

### 🤖 Assistant

⏵ Commit de la 0.6 : `et`/`ez` contextuels et piles repensées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.6 — et/ez contextuels et pile haut-alignée\" -m \"Ajout de deux ligatures /e/ : et et ez, formées seulement en fin de mot\n(devant espace ou ponctuation) par une contextuelle e→e.et/e.ez puis  … [675 caractères tronqués]`

  ```
92712ec Lig-FR 0.6 — et/ez contextuels et pile haut-alignée
35b78fe Lig-FR 0.5 — seconde fonte Pile : ligatures empilées verticalement
  ```

### 🤖 Assistant

⏵ Push de la 0.6 et attente du déploiement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git push -q && echo pushed && for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/lig-fr/pages/builds/latest --jq '.commit[0:7]' 2>/dev/null);  … [149 caractères tronqués]`

  ```
pushed
pages: built 92712ec
  ```

### 🤖 Assistant

⏵ Validation publique des 27 ligatures et des deux fontes, puis release

- **bash** `{"command": "for q in \"?v=6\" \"?fonte=pile&v=6\"; do echo \"=== $q ===\"; rm -rf /tmp/chrF; timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrF --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html$q\" > /tmp/pubF.html 2 … [425 caractères tronqués]`

  ```
=== ?v=6 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
=== ?fonte=pile&v=6 ===
id="score-pos">25/25
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR Pile chargée : 25/25 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
--- ci ---
in_progress  92712ec
  ```

### 🤖 Assistant

⏵ La page publique affiche encore 25 ligatures : je vérifie les données générées et le commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && echo \"local graphemes: $(grep -c '\"grapheme\"' demo/ligatures.js)\"; echo \"git graphemes: $(git show 92712ec:demo/ligatures.js | grep -c '\"grapheme\"')\"; git show 92712ec:demo/ligatures.js | grep '\"grapheme\"' | tail -5; echo \" … [203 caractères tronqués]`

  ```
local graphemes: 27
git graphemes: 27
    "grapheme": "aim",
    "grapheme": "on",
    "grapheme": "om",
    "grapheme": "un",
    "grapheme": "um",
--- table ---
27 ['on', 'om', 'un', 'um']
  ```

- **bash** `{"command": "echo \"--- html heading ---\"; curl -s \"https://stephanedenis.github.io/lig-fr/test.html?cb=111\" | grep -o 'vingt-[a-z]* ligatures'; echo \"--- test.js version ---\"; curl -s \"https://stephanedenis.github.io/lig-fr/demo/test.js?cb=111\" | grep -o \"Lig-FR Pile\\|score-silent\\|27\\|S … [350 caractères tronqués]`

  ```
--- html heading ---
vingt-sept ligatures
--- test.js version ---
      1 Lig-FR Pile
      1 score-silent
      5 SILENT
--- ligatures count ---
27
--- et/ez ---
    "grapheme": "et",
    "example": "et",
    "grapheme": "ez",
  ```

- **bash** `{"command": "echo \"--- exact v=6 ---\"; for u in \"demo/ligatures.js?v=6\" \"demo/test.js?v=6\" \"test.html?v=6\"; do printf \"%-30s \" \"$u\"; curl -s \"https://stephanedenis.github.io/lig-fr/$u\" | grep -c '\"grapheme\"\\|score-silent\\|vingt-sept' ; done; rm -rf /tmp/chrG && timeout 120 google-c … [495 caractères tronqués]`

  ```
--- exact v=6 ---
demo/ligatures.js?v=6          27
demo/test.js?v=6               2
test.html?v=6                  2
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
vingt-sept ligatures
  ```

### 🤖 Assistant

⏵ La page publique est à jour (27/27) ; validation de la Pile publique et de la CI

- **bash** `{"command": "rm -rf /tmp/chrH && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrH --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?fonte=pile&cb=444&v=6\" > /tmp/pubH.html 2>/dev/null; for id in score-pos score-neg … [502 caractères tronqués]`

  ```
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">10/10
id="status-text">Lig-FR Pile chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes.
id="detail-family">"Lig-FR Pile", Georgia, serif
--- ci ---
ci: completed success
  ```

### 🤖 Assistant

⏵ Clone propre de la 0.6 puis release v0.6.0

- **bash** `{"command": "rm -rf /tmp/ligfr-clone6 && git clone -q https://github.com/stephanedenis/lig-fr /tmp/ligfr-clone6 && cd /tmp/ligfr-clone6 && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py >/dev/null && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m p … [242 caractères tronqués]`

  ```
...................................................                      [100%]
b05d43f2e266abc975142fb66b7f166261c59f500b7a192026367c1efeab3bc2  dist/LigFRPile-Regular.ttf
ed5271a90d5ae449e3354a48657b4c1fa893034cf4b4d5d670a477c69061dbc8  dist/LigFRPile-Regular.woff2
38bd886613e3ce2036aba1fa8f0c70b70e06cdb644c14b29a6ab339c08bf9047  dist/LigFR-Regular.ttf
62befe89c1738d496f8f2d7eddf76a47d3bd2b8b83bebe38a3b6379f448e588e  dist/LigFR-Regular.woff2
b05d43f2e266abc975142fb66b7f166261c59f500b7a192026367c1efeab3bc2  dist/LigFRPile-Regular.ttf
ed5271a90d5ae449e3354a48657b4c1fa893034cf4b4d5d670a477c69061dbc8  dist/LigFRPile-Regular.woff2
38bd886613e3ce2036aba1fa8f0c70b70e06cdb644c14b29a6ab339c08bf9047  dist/LigFR-Regular.ttf
62befe89c1738d496f8f2d7eddf76a47d3bd2b8b83bebe38a3b6379f448e588e  dist/LigFR-Regular.woff2
clean=0
  ```

### 🤖 Assistant

⏵ Release v0.6.0 avec les quatre fichiers et récapitulatif final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.6.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 dist/LigFRPile-Regular.ttf dist/LigFRPile-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.6 — et/ez contextuels et pile haut-alignée\" --notes \"**e … [1080 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.6.0
--- assets ---
LigFR-Regular.ttf
LigFR-Regular.woff2
LigFRPile-Regular.ttf
LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Les trois demandes sont livrées en 0.6 : piles ajustées, `et`/`ez` ligaturés

## 1. La fonte Pile

- **Lettres plus petites** : échelle **62 %** (au lieu de 72 %).
- **Aucun contact** : écart vertical porté à **80 unités**.
- **Deux lettres** : la pile **suit la ligne du haut** (hauteur d’x) et **dépasse sous la ligne de base** — `ph`, `ch`, `ai`, `nez`, `et`…
- **Trois lettres** : la pile reste posée sur la ligne de base et monte (`eau`, `ain`, `ein`, `aim`).
- Métriques : ascendante **2900**, descendante **−900** ; interligne conseillé **1,9 à 2,1**.

## 2. `et` et `ez` : de vraies ligatures /e/

Ce ne sont plus des lettres muettes en exposant, mais des **glyphes liés contextuels**, dans l’esprit du `œ` de `cœur` :

- `et` → une ligature /e/ (`et`, `jouet`, `projet`) ;
- `ez` → une ligature /e/ (`nez`, `chez`, `chantez`) ;
- la contextuelle `e → e.et` / `e → e.ez` n’agit que devant `t`/`z` **suivi d’une espace ou d’une ponctuation** ;
- `chouette` garde ses deux `t` (le `t` n’est pas final) ;
- exceptions assumées : `net`, `sept` (le `t` se prononce), `gaz` (le `z` se prononce).

L’ordre des lookups a été corrigé pour que `une` garde son `e` dans le contexte nasal et `blanc` son `c` après le `n` : `et`/`ez` → lettres muettes → blocage nasal → autres ligatures.

## Vérification

- **27 ligatures** au total ; les deux fontes passent dans Chrome headless :
  **27/27 ligatures, 12/12 blocages, 13/13 doublages, 10/10 muettes**.
- **195 tests Python**, CI verte, clone propre reconstruit à l’identique.
- WOFF2 **42 Kio**, TTF **120 Kio** par fonte.

## Liens

- **Démo** : <https://stephanedenis.github.io/lig-fr/> — sélecteur de fonte
- **Direct en Pile** : <https://stephanedenis.github.io/lig-fr/?fonte=pile>
- **Tests** : <https://stephanedenis.github.io/lig-fr/test.html> (et `?fonte=pile`)
- **Release v0.6.0** : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.6.0>

Les fichiers sont dans `dist/` : `LigFR-Regular.*` (soudée) et `LigFRPile-Regular.*` (empilée).


## Tour 8

### 👤 Utilisateur

le dernier e est muet dans "année". en a-t-on oublié d'autres?

### 🤖 Assistant

⏵ Audit : je vérifie d'abord `année` avec une fin de mot, puis les pluriels et les consonnes avant le `s`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; order=TTFont(P).getGlyphOrder()\ndef sh(t):\n    blob=hb.Blob.from_file_path(P); face=hb.Face(blob); font=hb.Font(face) … [442 caractères tronqués]`

  ```
'année'      ['a', 'n.gem', 'eacute', 'e']
'année '     ['a', 'n.gem', 'eacute', 'e.sup', 'space']
'années '    ['a', 'n.gem', 'eacute', 'e', 's.sup', 'space']
'portes '    ['p', 'o', 'r', 't', 'e', 's.sup', 'space']
'tables '    ['t', 'a', 'b', 'l', 'e', 's.sup', 'space']
'elles '     ['e', 'l.gem', 'e', 's.sup', 'space']
'vie '       ['v', 'i', 'e.sup', 'space']
'rue '       ['r', 'u', 'e.sup', 'space']
'le '        ['l', 'e', 'space']
'les '       ['l', 'e', 's.sup', 'space']
'des '       ['d', 'e', 's.sup', 'space']
'grands '    ['g', 'r', 'an.liga', 'd', 's.sup', 'space']
'petits '    ['p', 'e', 't', 'i', 't', 's.sup', 'space']
'temps '     ['t', 'em.liga', 'p', 's.sup', 'space']
'enfants '   ['en.liga', 'f', 'an.liga', 't', 's.sup', 'space']
'blancs '    ['b', 'l', 'an.liga', 'c', 's.sup', 'space']
'poids '     ['p', 'oi.liga', 'd', 's.sup', 'space']
'longs '     ['l', 'on.liga', 'g', 's.sup', 'space']
'vingt '     ['v', 'in.liga', 'g', 't.sup', 'space']
'doigt '     ['d', 'oi.liga', 'g', 't.sup', 'space']
'doigts '    ['d', 'oi.liga', 'g', 't', 's.sup', 'space']
'sang '      ['s', 'an.liga', 'g', 'space']
  ```


## Tour 9

### 👤 Utilisateur

après-ça, fait un repo voisin "lig-en" pour l'anglais. Dans les deux langues, tu peux ajouter une variante avec graphie historique, comme le thorn pour les "th" anglais et tous symboles qui se sont transformés au contact de la typographie limitée.

### 🤖 Assistant

⏵ Fin de l'audit français : `e` avant `s`, consonnes avant `s`, `g` muet, puis vérification mot par mot

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/table.py'; s=open(p).read().replace('SILENT_LETTERS = \"estdxpzc\"','SILENT_LETTERS = \"estdxpzcg\"'); open(p,'w').write(s)\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('''    breaks = _glyph_c … [2126 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (120 Kio)
dist/LigFR-Regular.woff2 (43 Kio)
Lig-FR : 1010 glyphes, 27 ligatures
dist/LigFRPile-Regular.ttf  (120 Kio)
dist/LigFRPile-Regular.woff2 (43 Kio)
Lig-FR Pile : 1010 glyphes, 27 ligatures
demo/ligatures.js
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigFR-Regular.ttf'; order=TTFont(P).getGlyphOrder()\ndef sh(t):\n    blob=hb.Blob.from_file_path(P); face=hb.Face(blob); font=hb.Font(face) … [516 caractères tronqués]`

  ```
'année'      ['a', 'n.gem', 'eacute', 'e']
'année '     ['a', 'n.gem', 'eacute', 'e.sup', 'space']
'années '    ['a', 'n.gem', 'eacute', 'e.sup', 's.sup', 'space']
'portes '    ['p', 'o', 'r', 't', 'e.sup', 's.sup', 'space']
'tables '    ['t', 'a', 'b', 'l', 'e.sup', 's.sup', 'space']
'elles '     ['e', 'l.gem', 'e.sup', 's.sup', 'space']
'pères '     ['p', 'egrave', 'r', 'e.sup', 's.sup', 'space']
'chères '    ['ch.liga', 'egrave', 'r', 'e.sup', 's.sup', 'space']
'chênes '    ['ch.liga', 'ecircumflex', 'n.nonnasal', 'e.sup', 's.sup', 'space']
'fêtes '     ['f', 'ecircumflex', 't', 'e', 's.sup', 'space']
'complètes ' ['c', 'om.liga', 'p', 'l', 'egrave', 't', 'e', 's.sup', 'space']
'notes '     ['n', 'o', 't', 'e.sup', 's.sup', 'space']
'côtes '     ['c', 'ocircumflex', 't', 'e.sup', 's.sup', 'space']
'routes '    ['r', 'ou.liga', 't', 'e.sup', 's.sup', 'space']
'vies '      ['v', 'i', 'e.sup', 's.sup', 'space']
'rues '      ['r', 'u', 'e.sup', 's.sup', 'space']
'grands '    ['g', 'r', 'an.liga', 'd.sup', 's.sup', 'space']
'petits '    ['p', 'e', 't', 'i', 't.sup', 's.sup', 'space']
'temps '     ['t', 'em.liga', 'p.sup', 's.sup', 'space']
'enfants '   ['en.liga', 'f', 'an.liga', 't.
… [544 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tests français 0.7 : `année`, pluriels, consonnes avant `s`, `g` muet

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('pytest.approx(0.6, abs=0.001)','pytest.approx(0.7, abs=0.001)')\ns=s.replace('''    \"avec \": [\"a\", \"v\", \"e\", \"c\", \"space\"],\n    \"le \": [\"l\", \"e … [2811 caractères tronqués]`

  ```
E         Expected: 0.7 ± 0.001

tests/test_font.py:214: AssertionError
=========================== short test summary info ============================
FAILED tests/test_font.py::test_version - assert 0.600006103515625 == 0.7 ± 0...
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read().replace('VERSION = \"0.600\"','VERSION = \"0.700\"'); open(p,'w').write(s)\np='pyproject.toml'; s=open(p).read().replace('version = \"0.6.0\"','version = \"0.7.0\"'); open(p,' … [564 caractères tronqués]`

  ```
........................................................................ [ 66%]
........................................................................ [ 99%]
.                                                                        [100%]
  ```

### 🤖 Assistant

⏵ Page de test et démo : 18 cas de muettes, exemples de table avec une fin de mot

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='demo/test.js'; s=open(p).read()\ns=s.replace('''    [\"ville\", \"e\"],\n  ];''','''    [\"ville\", \"e\"],\n    [\"année\", \"e final\"],\n    [\"années\", \"e + s\"],\n    [\"portes\", \"e + s\"],\n    [\"grands … [479 caractères tronqués]`

  ```
js ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''un petit `t`, `grand` avec un petit `d`, `maisons` avec un petit `s`, `deux`\navec un petit `x`, `beaucoup` avec un petit `p`, `riz` avec un petit `z`,\n`blanc` avec un … [3317 caractères tronqués]`

  ```
[stderr]
bash: -c: line 45: unexpected EOF while looking for matching ``'
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '100,135p' README.md; echo ---; sed -n '200,215p' README.md; echo ---; sed -n '260,275p' README.md", "description": "Read README silent and counts sections"}`

  ```
| `tt`, `pp`, `rr`, `bb`, `cc`, `dd`, `ff`, `gg`, `zz` | attendre, appeler, arriver, abbaye, accident, addition, affaire, aggraver, jazz | la consonne marquée |

La marque est dans la fonction `clig`, active par défaut ; `clig 0` retrouve
l'orthographe à deux lettres. Elle signale le **doublage orthographique**, pas
une durée : le `ll` de `ville` et celui de `fille` sont marqués de la même
façon.

## Les lettres muettes

La fonction **`calt`** met les lettres muettes finales en exposant : `chat` avec
un petit `t`, `grand` avec un petit `d`, `maisons` avec un petit `s`, `deux`
avec un petit `x`, `beaucoup` avec un petit `p`, `riz` avec un petit `z`,
`blanc` avec un petit `c`, `porte` avec un petit `e`. `et` et `ez` ne sont
**pas** des lettres muettes : ce sont des ligatures /e/ (voir ci-dessus).

La couche traite aussi les finales suivies du `s` du pluriel ou de la 2e
personne : `années` (e + s), `portes`, `tables`, `elles`, `notes`, `vies`,
`pères` ; `grands`, `petits`, `temps`, `enfants`, `blancs`, `poids` (consonne
+ s) ; `longs`, `doigts` (g muet). L'exposant est réduit à
55 % et remonté à hauteur de capitale.

C'est une **heuristique de contexte**, pas un dictionnaire :

- `e` 
… [2988 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"18 lettres\\|1010\\|43 Kio\\|120 Kio\" README.md; echo \"--- test page count ---\"; grep -c '\\[\"' demo/test.js; grep -n \"score-silent\" demo/test.js | head -3; echo \"--- docs silent ---\"; sed -n '195,235p' docs/phonolog … [53 caractères tronqués]`

  ```
182:`LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120 Kio). Les deux
224:   combinants, la ponctuation et l'euro ; les 1010 glyphes restants pèsent
225:   43 Kio en WOFF2.
287:La page couvre 27 ligatures, 12 blocages, 13 doublages et 18 lettres muettes,
--- test page count ---
60
69:    scoreSilent: $("score-silent"),
--- docs silent ---
  marquent le doublage orthographique, pas la durée. `ll` de `ville` et `ll`
  de `fille` portent la même marque alors que les sons diffèrent.

La fonction se désactive seule : `font-feature-settings: "clig" 0` retrouve
`nn`, `mm`, `ll`… sans toucher aux ligatures.

## Les lettres muettes

La fonction `calt`, active par défaut, réduit les lettres muettes finales en
exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.
Elle est fusionnée dans le `calt` d'Inter ; `calt 0` la coupe.

| Lettre | Condition | Exemple |
|---|---|---|
| `e` | finale, précédée d'au moins deux lettres | `porte`, `bonne`, `elle` |
| `s` | finale | `maisons`, `vous` |
| `t` | finale | `chat`, `petit` |
| `d` | finale | `grand`, `pied` |
| `x` | finale | `deux`, `vieux` |
| `p` | finale | `beaucoup`, `loup` |
| `z` | finale | `riz` (dan
… [1013 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "old_string": "| `e` | finale, précédée d'au moins deux lettres | `porte`, `bonne`, `elle` |\n| `s` | finale | `maisons`, `vous` |", "new_string": "| `e` | finale, précédée d'au moins deux lettres | `porte`, `bonne`,  … [178 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "old_string": "| `z` | finale | `riz` (dans `nez`, `ez` est la ligature /e/) |\n| `c` | finale, précédée de `n` ou `r` | `blanc`, `porc` |", "new_string": "| `z` | finale | `riz` (dans `nez`, `ez` est la ligature /e/) … [225 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md": file changed since it was read — re-read the file, then retry
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "offset": 200, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md</path>
<type>file</type>
<content>
200: 
201: ## Les lettres muettes
202: 
203: La fonction `calt`, active par défaut, réduit les lettres muettes finales en
204: exposant : échelle 55 %, haut aligné à 40 unités sous la hauteur des capitales.
205: Elle est fusionnée dans le `calt` d'Inter ; `calt 0` la coupe.
206: 
207: | Lettre | Condition | Exemple |
208: |---|---|---|
209: | `e` | finale, précédée d'au moins deux lettres | `porte`, `bonne`, `elle` |
210: | `s` | finale | `maisons`, `vous` |
211: | `t` | finale | `chat`, `petit` |
212: | `d` | finale | `grand`, `pied` |
213: | `x` | finale | `deux`, `vieux` |
214: | `p` | finale | `beaucoup`, `loup` |
215: | `z` | finale | `riz` (dans `nez`, `ez` est la ligature /e/) |
216: | `c` | finale, précédée de `n` ou `r` | `blanc`, `porc` |
217: 
218: La lettre doit être suivie d'une **espace ou d'une ponctuation** ; la règle est
219: une substitution contextuelle avec lookahead. Conséquences :
220: 
221: - le `e` final de `le` et `de` n'est pas marqué (une seule lettre avant) ;
222: - `que` et `une` sont marqués ; le `e` de `une` reste un contexte bloquant
223:   pour
… [1195 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "new_string": "| `e` | finale, précédée d'au moins deux lettres | `porte`, `bonne`, `elle` |\n| `e` | devant le `s` final : deux consonnes, voyelle+consonne, voyelle, ou `r` | `années`, `portes`, `notes`, `vies`, `pèr … [178 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "new_string": "| `c` | finale, précédée de `n` ou `r` | `blanc`, `porc` |\n| `t d p z g` | devant le `s` final | `grands`, `petits`, `temps`, `poids`, `longs` |\n| `g` | finale, ou devant `t`/`s` | `sang`, `vingt`, `d … [95 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "new_string": "- `temps` et `enfants` marquent `p`/`t` puis le `s` ;\n- `et` et `ez` ne sont pas des lettres muettes : ce sont les ligatures /e/\n  ci-dessus ;\n- `fêtes`, `bêtes`, `têtes`, `complètes` gardent leur `e … [861 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation navigateur des 18 cas de lettres muettes sur les deux fontes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && (python3 -m http.server 8133 >/tmp/http11.log 2>&1 & echo $! > /tmp/http11.pid) && sleep 1 && for q in \"?v=7\" \"?fonte=pile&v=7\"; do echo \"=== $q ===\"; rm -rf /tmp/chr11; timeout 90 google-chrome --headless=new --disable-gpu --no … [408 caractères tronqués]`

  ```
=== ?v=7 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
id="status-text">Lig-FR chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes.
=== ?fonte=pile&v=7 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
id="status-text">Lig-FR Pile chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes.
  ```

### 🤖 Assistant

⏵ Clôture française 0.7 : reproductibilité, commit, puis passage à l'anglais

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py >/dev/null && .venv/bin/python -m pytest 2>&1 | tail -1 && sha256sum dist/* > /tmp/u1 && .venv/bin/python tools/build.py >/dev/null && sha256sum dist/* > /tmp/u2 && diff /tmp/u1 /tmp/u2 && echo reproduc … [92 caractères tronqués]`

  ```
217 passed in 15.26s
reproductible
 M README.md
 M demo/app.js
 M demo/style.css
 M demo/test.js
 M dist/LigFR-Regular.ttf
 M dist/LigFR-Regular.woff2
 M dist/LigFRPile-Regular.ttf
 M dist/LigFRPile-Regular.woff2
 M docs/phonologie.md
 M index.html
 M pyproject.toml
 M src/ligfr/__init__.py
 M src/ligfr/build.py
 M src/ligfr/table.py
 M test.html
 M tests/test_font.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.7 — muettes avant le s, g muet, audit de année\" -m \"La couche calt couvre désormais le e avant le s final (années, portes,\nnotes, vies, pères), les consonnes avant le s (grands, petits, tem … [1004 caractères tronqués]`

  ```
pushed
pages: building 717a994
pages: building 717a994
pages: building 717a994
pages: building 717a994
pages: built 717a994
  ```

### 🤖 Assistant

⏵ Validation publique de la 0.7 et release, avant l'anglais

- **bash** `{"command": "rm -rf /tmp/chrV && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrV --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?cb=777&v=7\" > /tmp/pubV.html 2>/dev/null; for id in score-pos score-neg score-gem  … [1204 caractères tronqués]`

  ```
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
id="status-text">Lig-FR chargée : 27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes.
https://github.com/stephanedenis/lig-fr/releases/tag/v0.7.0
LigFR-Regular.ttf
LigFR-Regular.woff2
LigFRPile-Regular.ttf
LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Avant l'anglais : vérification des glyphes historiques disponibles (þ, ð, ƿ, ȝ, ſ, ligatures)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python - <<'PY'\nfrom fontTools.ttLib import TTFont\nf=TTFont('assets/Inter-var.ttf'); cmap=f.getBestCmap()\nfor cp,name in [(0xFE,'thorn'),(0xF0,'eth'),(0x1BF,'wynn'),(0x21D,'yogh'),(0x17F,'long s'),(0xE6,'ae'),(0x153,'oe') … [878 caractères tronqués]`

  ```
thorn 0xfe thorn
eth 0xf0 eth
wynn 0x1bf uni01BF
yogh 0x21d uni021D
long s 0x17f longs
ae 0xe6 ae
oe 0x153 oe
st 0xfb05 None
st2 0xfb06 None
ff 0xfb00 None
fi 0xfb01 None
fl 0xfb02 None
ffi 0xfb03 None
ffl 0xfb04 None
r rotunda 0xa75b None
tironian 0x204a uni204A
-rw-r--r--. 1 stephane stephane 851176  3 déc 18:25 EBGaramond.ttf
[stderr]
bash: line 7: .venv/bin/python: No such file or directory
[exit code: 127]
  ```

### 🤖 Assistant

⏵ Variante historique française : long s `ſ` par `ss01` (avant de créer `lig-en`)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace('VERSION = \"0.700\"','VERSION = \"0.800\"')\ns=s.replace('''    \"clig\",\n    \"liga\",''','''    \"clig\",\n    \"liga\",\n    \"ss01\",''')\ns=s.replace('''fe … [1226 caractères tronqués]`

  ```
maison ss01 ['m', 'ai.liga', 's', 'on.liga'] off ['m', 'ai.liga', 's', 'on.liga']
sons ss01 ['s', 'on.liga', 's'] off ['s', 'on.liga', 's']
histoire ss01 ['h', 'i', 'longs', 't', 'oi.liga', 'r', 'e'] off ['h', 'i', 's', 't', 'oi.liga', 'r', 'e']
poisson ss01 ['p', 'oi.liga', 's.gem', 'on.liga'] off ['p', 'oi.liga', 's.gem', 'on.liga']
français  ss01 ['f', 'r', 'an.liga', 'ccedilla', 'ai.liga', 's.sup', 'space'] off ['f', 'r', 'an.liga', 'ccedilla', 'ai.liga', 's.sup', 'space']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\nblock='''\n# Variante historique : le s non final devient un s long.\nlookup HISTORICAL {{\n  sub s' [{letters}] by longs;\n}} HISTORICAL;\n\nfeature ss01 {{\n  lookup HISTOR … [918 caractères tronqués]`

  ```
maison ss01 ['m', 'ai.liga', 'longs', 'on.liga'] off ['m', 'ai.liga', 's', 'on.liga']
sons ss01 ['longs', 'on.liga', 's'] off ['s', 'on.liga', 's']
histoire ss01 ['h', 'i', 'longs', 't', 'oi.liga', 'r', 'e'] off ['h', 'i', 's', 't', 'oi.liga', 'r', 'e']
poisson ss01 ['p', 'oi.liga', 's.gem', 'on.liga'] off ['p', 'oi.liga', 's.gem', 'on.liga']
français  ss01 ['f', 'r', 'an.liga', 'ccedilla', 'ai.liga', 's.sup', 'space'] off ['f', 'r', 'an.liga', 'ccedilla', 'ai.liga', 's.sup', 'space']
  ```

### 🤖 Assistant

⏵ Finalisation française 0.8 : long s `ss01`, tests et bascule « Histoire »

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='tests/test_font.py'; s=open(p).read()\ns=s.replace('pytest.approx(0.7, abs=0.001)','pytest.approx(0.8, abs=0.001)')\ns=s.replace('''def test_kerning_is_preserved(font: TTFont) -> None:''','''def test_ss01_feature_ … [1895 caractères tronqués]`

  ```
........................................................................ [ 65%]
........................................................................ [ 98%]
....                                                                     [100%]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='index.html'; s=open(p).read()\ns=s.replace('''      <label class=\"switch\" title=\"Lettres muettes finales en exposant (calt)\">\n        <input type=\"checkbox\" id=\"silent\" checked>\n        <span>Muettes</sp … [2830 caractères tronqués]`

  ```
js ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='README.md'; s=open(p).read()\ns=s.replace('''## Le doublage des consonnes''','''## Variante historique\n\nLa fonction **`ss01`** remplace le `s` non final par le **s long** `ſ` :\n`maiſon`, `hiſtoire`, `sons` (le  … [1829 caractères tronqués]`

  ```
README.md:85:## Variante historique
README.md:87:La fonction **`ss01`** remplace le `s` non final par le **s long** `ſ` :
README.md:91:`font-feature-settings: "ss01" 1` ou la bascule «&nbsp;Histoire&nbsp;» de la
README.md:184:/* Variante historique : s long */
README.md:187:  font-feature-settings: "liga" 1, "clig" 1, "ss01" 1;
docs/phonologie.md:172:## Variante historique
docs/phonologie.md:174:La fonction `ss01` remplace le `s` non final par le **s long** `ſ`. Elle est
docs/phonologie.md:179:`font-feature-settings: "ss01" 1`.
220 passed in 15.61s
reproductible
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.8 — variante historique : s long\" -m \"La fonction ss01 remplace le s non final par le s long ſ (maiſon, hiſtoire,\nsons) ; le s final reste court et le ss doublé (s.gem) n'est pas transformé … [1411 caractères tronqués]`

  ```
pushed
pages: built 35f2b4a
https://github.com/stephanedenis/lig-fr/releases/tag/v0.8.0
LigFR-Regular.ttf
LigFR-Regular.woff2
LigFRPile-Regular.ttf
LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Correction importante avant l'anglais : Inter possède déjà `ss01` ; je déplace la variante historique française sur `ss09`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/ss01/ss09/g' src/ligfr/build.py tests/test_font.py index.html demo/style.css demo/app.js README.md docs/phonologie.md && sed -i 's/0\\.8 — dérivé/0.8.1 — dérivé/; s/?v=8/?v=9/g' index.html && sed -i 's/?v=8/?v=9/g' test.html … [980 caractères tronqués]`

  ```
........................................................................ [ 98%]
....                                                                     [100%]
ss09 ['m', 'ai.liga', 'longs', 'on.liga'] ss01 off ['m', 'ai.liga', 's', 'on.liga']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add -A && git commit -q -m \"Lig-FR 0.8.1 — variante historique sur ss09\" -m \"Inter possède déjà ss01 : la variante historique (s long) est déplacée sur\nss09 pour ne pas activer les alternatives d'Inter. Tests, démo et docs sui … [535 caractères tronqués]`

  ```
pushed
https://github.com/stephanedenis/lig-fr/releases/tag/v0.8.1
  ```

### 🤖 Assistant

⏵ Création du dépôt voisin `lig-en` : base Inter, 28 ligatures anglaises, variante historique `ss09` (þ, ȝ, ƿ, ſ)

- **bash** `{"command": "mkdir -p /home/stephane/Data13TB/stephane/GitHub/lig-en/{assets,src/ligen,tools,tests,demo,docs,dist,.github/workflows} && cd /home/stephane/Data13TB/stephane/GitHub/lig-en && cp ../lig-fr/assets/Inter-var.ttf assets/ && cp ../lig-fr/assets/OFL.txt assets/ && cp ../lig-fr/OFL.txt . && c … [155 caractères tronqués]`

  ```
total 12
drwxr-xr-x. 1 stephane stephane  104  3 déc 18:32 .
drwxr-xr-x. 1 stephane stephane 2646  3 déc 18:32 ..
drwxr-xr-x. 1 stephane stephane   40  3 déc 18:32 assets
drwxr-xr-x. 1 stephane stephane    0  3 déc 18:32 demo
drwxr-xr-x. 1 stephane stephane    0  3 déc 18:32 dist
drwxr-xr-x. 1 stephane stephane    0  3 déc 18:32 docs
drwxr-xr-x. 1 stephane stephane   18  3 déc 18:32 .github
-rw-------. 1 stephane stephane 1287  3 déc 18:32 LICENSE
-rw-r--r--. 1 stephane stephane 4377  3 déc 18:32 OFL.txt
drwxr-xr-x. 1 stephane stephane   10  3 déc 18:32 src
drwxr-xr-x. 1 stephane stephane    0  3 déc 18:32 tests
drwxr-xr-x. 1 stephane stephane    0  3 déc 18:32 tools
  ```

- **write** `{"content": "\"\"\"Lig-EN — an English web font of sound ligatures, with a historical set.\"\"\"\n\n__version__ = \"0.1.0\"\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/__init__.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/__init__.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "\"\"\"The English grapheme table.\n\nOne symbol, one sound: a multi-letter spelling that notes a single sound is\nfused into one glyph by ``liga``. The historical layer (``ss09``) replaces the\nletters that limited typography erased: thorn for ``th``, yogh for ``gh``,\nwynn for ``w``, l … [2536 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/table.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "\"\"\"Build Lig-EN from Inter.\n\n1. instantiate Inter at ``wght=400`` / ``opsz=14`` and rename it ``Lig-EN``;\n2. fuse each English spelling with a boolean union (skia-pathops);\n3. compile ``liga`` (modern) and ``ss09`` (historical: þ, ȝ, ƿ, ſ);\n4. subset to Latin, punctuation and th … [10717 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/src/ligen/build.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"Entry point: python3 tools/build.py.\"\"\"\n\nfrom __future__ import annotations\n\nimport sys\nfrom pathlib import Path\n\nROOT = Path(__file__).resolve().parents[1]\nsys.path.insert(0, str(ROOT / \"src\"))\n\nfrom ligen.build import main  # noqa: E402\n\n … [122 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/tools/build.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py 2>&1 | tail -10", "description": "Build English font"}`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 1414, in add_single_subst
    self.add_single_subst_chained_(location, prefix, suffix, mapping)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 1516, in add_single_subst_chained_
    chain = self.get_lookup_(location, ChainContextSubstBuilder)
  File "/home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/lib64/python3.13/site-packages/fontTools/feaLib/builder.py", line 273, in get_lookup_
    raise FeatureLibError(
    ...<3 lines>...
    )
fontTools.feaLib.error.FeatureLibError: <features>:12:3: Within a named lookup block, all rules must be of the same lookup type and flag
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && python3 - <<'PY'\np='src/ligen/build.py'; s=open(p).read()\ns=s.replace('''lookup HISTORICAL {{\n  sub t h by thorn;\n  sub g h by uni021D;\n  sub w by uni01BF;\n  sub s' [{LETTERS}] by longs;\n}} HISTORICAL;\n\nfeature {HISTORICAL_TA … [620 caractères tronqués]`

  ```
dist/LigEN-Regular.ttf  (116 Kio)
dist/LigEN-Regular.woff2 (42 Kio)
984 glyphs, 28 ligatures
demo/ligatures.js
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python - <<'PY'\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\nP='dist/LigEN-Regular.ttf'; f=TTFont(P); order=f.getGlyphOrder()\nprint('family', f['name'].getDebug … [830 caractères tronqués]`

  ```
family Lig-EN feats [('calt', [8, 9, 12, 13]), ('ccmp', [0, 2]), ('dlig', [15, 19]), ('locl', [5]), ('locl', [4]), ('locl', [3]), ('liga', [24]), ('ss09', [20, 21, 22])]
think     ['th.liga', 'i', 'n', 'k']
ship      ['sh.liga', 'i', 'p']
church    ['ch.liga', 'u', 'r', 'ch.liga']
phone     ['ph.liga', 'o', 'n', 'e']
when      ['wh.liga', 'e', 'n']
back      ['b', 'a', 'ck.liga']
sing      ['s', 'i', 'ng.liga']
queen     ['qu.liga', 'ee.liga', 'n']
read      ['r', 'ea.liga', 'd']
see       ['s', 'ee.liga']
moon      ['m', 'oo.liga', 'n']
out       ['ou.liga', 't']
cow       ['c', 'ow.liga']
coin      ['c', 'oi.liga', 'n']
boy       ['b', 'oy.liga']
rain      ['r', 'ai.liga', 'n']
day       ['d', 'ay.liga']
boat      ['b', 'oa.liga', 't']
autumn    ['au.liga', 't', 'u', 'm', 'n']
saw       ['s', 'aw.liga']
new       ['n', 'ew.liga']
field     ['f', 'ie.liga', 'l', 'd']
night     ['n', 'igh.liga', 't']
catch     ['c', 'a', 'tch.liga']
bridge    ['b', 'r', 'i', 'dge.liga']
nation    ['n', 'a', 'tion.liga']
vision    ['v', 'i', 'sion.liga']
nature    ['n', 'a', 'ture.liga']
--- historical ---
think     ['thorn', 'i', 'n', 'k']
the       ['thorn', 'e']
night     ['n', 'i', 'uni021D', 't
… [244 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Construction du dépôt anglais : tests, packaging, CI

- **write** `{"content": "\"\"\"Tests for Lig-EN, built and shaped with HarfBuzz.\"\"\"\n\nfrom __future__ import annotations\n\nfrom pathlib import Path\n\nimport pytest\nimport uharfbuzz as hb\nfrom fontTools.ttLib import TTFont\n\nfrom ligen.build import DEMO_HEADER, build, demo_js\nfrom ligen.table import LI … [5451 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/tests/test_font.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "[build-system]\nrequires = [\"setuptools>=68\"]\nbuild-backend = \"setuptools.build_meta\"\n\n[project]\nname = \"lig-en\"\nversion = \"0.1.0\"\ndescription = \"Lig-EN — an English web font of sound ligatures, with a historical layer.\"\nreadme = \"README.md\"\nrequires-python = \">=3.1 … [639 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/pyproject.toml</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "fonttools>=4.50\nbrotli>=1.1\nskia-pathops==0.9.2\nuharfbuzz>=0.40\npytest>=8\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/requirements.txt"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/requirements.txt</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": ".venv/\n__pycache__/\n*.py[cod]\n.pytest_cache/\n*.egg-info/\nbuild/\ndist/*.tmp\n.DS_Store\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/.gitignore"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/.gitignore</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "name: build\n\non:\n  push:\n  pull_request:\n\npermissions:\n  contents: read\n\njobs:\n  font:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-python@v5\n        with:\n          python-version: \"3.12\"\n          cache: pip\n   … [608 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/.github/workflows/build.yml</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": ".PHONY: build test check clean\n\nbuild:\n\tpython3 tools/build.py\n\ntest:\n\tpython3 -m pytest\n\ncheck: build test\n\nclean:\n\trm -rf .pytest_cache\n\tfind . -name __pycache__ -type d -prune -exec rm -rf {} +\n", "file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/Makefile" … [1 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/Makefile</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement des tests anglais

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m pytest 2>&1 | tail -12", "description": "Run English tests"}`

  ```
........................................................................ [ 93%]
.....                                                                    [100%]
77 passed in 7.31s
  ```

### 🤖 Assistant

⏵ Page de démonstration anglaise : moderne + historique (þ, ȝ, ƿ, ſ)

- **write** `{"content": "<!doctype html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <title>Lig-EN — one symbol, one sound</title>\n  <meta name=\"description\" content=\"Lig-EN, an English web font of sound ligatures, wi … [5113 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "@font-face {\n  font-family: \"Lig-EN\";\n  src: url(\"../dist/LigEN-Regular.woff2?v=1\") format(\"woff2\"),\n       url(\"../dist/LigEN-Regular.ttf?v=1\") format(\"truetype\");\n  font-weight: 400;\n  font-style: normal;\n  font-display: swap;\n}\n\n:root {\n  --paper: #f3f0ea;\n  --ca … [5067 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/style.css</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "(() => {\n  \"use strict\";\n\n  const toggle = document.getElementById(\"liga\");\n  const history = document.getElementById(\"history\");\n  const size = document.getElementById(\"size\");\n  const sizeValue = document.getElementById(\"size-value\");\n  const sample = document.getElem … [1848 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/app.js</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "<!doctype html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"utf-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n  <title>Browser tests — Lig-EN</title>\n  <meta name=\"description\" content=\"In-browser verification of the Lig-EN ligatures.\">\n  <li … [2519 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": ".test-hero { padding-bottom: 1.5rem; }\n\n.test-title {\n  margin: 0;\n  font-family: \"Lig-EN\", Georgia, serif;\n  font-weight: 400;\n  font-size: clamp(2.6rem, 7vw, 4.4rem);\n  line-height: 1;\n}\n\n.test-main { padding-top: 1rem; }\n\n.status-card {\n  display: inline-flex;\n  align … [1961 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/test.css</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "(() => {\n  \"use strict\";\n\n  const MEASURE_PX = 64;\n  const MIN_DROP = 0.03;\n  const $ = (id) => document.getElementById(id);\n\n  const score = $(\"score\");\n  const status = $(\"status\");\n  const statusDot = $(\"status-dot\");\n  const statusText = $(\"status-text\");\n  cons … [2676 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/demo/test.js</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ README, licence et documentation historique du dépôt anglais

- **write** `{"content": "# Lig-EN\n\n**One symbol, one sound.**\n\n[![build](https://github.com/stephanedenis/lig-en/actions/workflows/build.yml/badge.svg)](https://github.com/stephanedenis/lig-en/actions/workflows/build.yml)\n[![demo](https://img.shields.io/badge/demo-online-1f4d6b)](https://stephanedenis.gith … [5470 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"content": "MIT License\n\nCopyright (c) 2026 Stéphane Denis\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the \"Software\"), to deal\nin the Software without restriction, including without limitation the rights … [1069 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/lig-en/LICENSE": file has not been read — read the file, then retry
  ```

- **write** `{"content": "# The historical layer\n\n`ss09` is a stylistic set, off by default. It rewrites a few letters that\nlimited typography replaced with digraphs.\n\n| Historical | Unicode | Modern | Sound |\n|---|---|---|---|\n| þ thorn | U+00FE | `th` | /θ/, /ð/ |\n| ȝ yogh | U+021D | `gh` | varied, oft … [1308 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/docs/historical.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/LICENSE", "limit": 5}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/LICENSE</path>
<type>file</type>
<content>
1: MIT License
2: 
3: Copyright (c) 2026 Stéphane Denis
4: 
5: Permission is hereby granted, free of charge, to any person obtaining a copy

(Showing lines 1-5 of 27. Use offset=6 to continue.)
</content>
  ```

- **write** `{"content": "MIT License\n\nCopyright (c) 2026 Stéphane Denis\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the \"Software\"), to deal\nin the Software without restriction, including without limitation the rights … [1069 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/LICENSE</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && touch .nojekyll && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python tools/build.py && /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python -m pytest 2>&1 | tail -2 && (python3 -m http.server 8140 >/tmp/http12 … [538 caractères tronqués]`

  ```
dist/LigEN-Regular.ttf  (116 Kio)
dist/LigEN-Regular.woff2 (42 Kio)
984 glyphs, 28 ligatures
demo/ligatures.js
.....                                                                    [100%]
77 passed in 8.00s
id="score">28/28
id="status-text">Lig-EN loaded: 28/28 ligatures active.
     28 badge pass">OK
  ```

### 🤖 Assistant

⏵ Initialisation git et création du dépôt public `stephanedenis/lig-en`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && git init -b main -q && git config user.name \"Stéphane Denis\" && git config user.email \"$(gh api user --jq .id)+stephanedenis@users.noreply.github.com\" && git add -A && git commit -q -m \"Lig-EN 0.1 — twenty-eight English ligatures … [768 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-en
To github.com:stephanedenis/lig-en.git
 * [new branch]      HEAD -> main
branch 'main' set up to track 'origin/main'.
  ```

### 🤖 Assistant

⏵ Topics, GitHub Pages et déploiement du dépôt anglais

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && gh repo edit stephanedenis/lig-en --add-topic font --add-topic typography --add-topic ligatures --add-topic english --add-topic historical --add-topic woff2 --add-topic opentype --add-topic fonttools 2>&1 | tail -2; gh api --method PO … [414 caractères tronqués]`

  ```
{"url":"https://api.github.com/repos/stephanedenis/lig-en/pages","status":null,"cname":null,"custom_404":false,"html_url":"https://stephanedenis.github.io/lig-en/","build_type":"legacy","source":{"branch":"main","path":"/"},"public":true,"protected_domain_state":null,"pending_domain_unverified_at":null,"https_enforced":true}pages: {"message":"Not Found","documentation_url":"https://docs.github.com/rest/pages/pages#get-latest-pages-build","status":"404"}
pages: building
pages: building
pages: building
pages: built
site: 200
  ```

### 🤖 Assistant

⏵ Validation publique du site anglais et de la CI

- **bash** `{"command": "rm -rf /tmp/chrEN2 && timeout 120 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrEN2 --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-en/test.html?cb=1\" > /tmp/en_pub.html 2>/dev/null; grep -o 'id=\"score\">[^<]*' /tmp/en_pub … [782 caractères tronqués]`

  ```
id="score">28/28
id="status-text">Lig-EN loaded: 28/28 ligatures active.
     28 badge pass">OK
--- demo ---
id="ligatures"
1
class="historical">think
class="historical">ship
class="historical">church
class="historical">phone
class="historical">when
class="historical">back
--- ci ---
completed success
  ```

### 🤖 Assistant

⏵ Release anglaise v0.1.0 et contrôle final des deux dépôts

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && gh release create v0.1.0 dist/LigEN-Regular.ttf dist/LigEN-Regular.woff2 --repo stephanedenis/lig-en --title \"Lig-EN 0.1 — sound ligatures and the historical layer\" --notes \"Twenty-eight English sound ligatures fused by liga: th, s … [974 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-en/releases/tag/v0.1.0
LigEN-Regular.ttf
LigEN-Regular.woff2
--- urls ---
https://github.com/stephanedenis/lig-en                          200
https://stephanedenis.github.io/lig-en/                          200
https://stephanedenis.github.io/lig-en/test.html                 200
https://github.com/stephanedenis/lig-fr/releases/tag/v0.8.1      200
  ```

### 🤖 Assistant

⏵ Les deux dépôts sont en ligne : audit français 0.8.1 et nouveau `lig-en` 0.1

## 1. L'audit français — `année` et les autres

`année` **fonctionne** quand le mot est suivi d'une espace ou d'une ponctuation : `année ` ou `année,` donnent bien `anné` + `e` en exposant. Le cas qui échouait est le **mot en toute fin de flux** : OpenType n'a pas de primitive « fin de texte », donc le `e` final n'a pas de caractère après lui pour déclencher la règle. C'est documenté, et la table de démo ajoute maintenant une espace insécable après chaque exemple rendu.

J'ai complété les cas oubliés :

- **`e` avant le `s` final** : `années`, `portes`, `tables`, `elles`, `notes`, `vies`, `pères` (deux consonnes, voyelle+consonne, voyelle, ou `r`) ;
- **consonnes avant le `s`** : `grands`, `petits`, `temps`, `enfants`, `blancs`, `poids` ;
- **`g` muet** : `sang`, `long`, `vingt`, `doigt`, `doigts` ;
- les exceptions sont dites : `fêtes`, `complètes` (e prononcé), `chênes`/`tempêtes` (règle du e avant s), `sens`, `net`, `donc`, `cap`, `index`, `gaz`…

**18 cas de muettes** dans la page de test, **220 tests** Python, CI verte. Version **0.8.1**.

## 2. Variante historique française

La fonction **`ss09`** (déplacée de `ss01` car Inter possède déjà `ss01`) remplace le `s` non final par le **s long `ſ`** : `maiſon`, `hiſtoire`, `sons`. Le `s` final reste court, le `ss` doublé n'est pas transformé. Disponible dans **Lig-FR** et **Lig-FR Pile**, avec la bascule « Histoire » dans la démo.

## 3. Le dépôt voisin `lig-en`

**<https://github.com/stephanedenis/lig-en>** (public)

- **28 ligatures anglaises** : `th`, `sh`, `ch`, `ph`, `wh`, `ck`, `ng`, `qu`, `ea`, `ee`, `oo`, `ou`, `ow`, `oi`, `oy`, `ai`, `ay`, `oa`, `au`, `aw`, `ew`, `ie`, `igh`, `tch`, `dge`, `tion`, `sion`, `ture` — fusionnées par `liga` (union booléenne, base Inter).
- **Couche historique `ss09`** : **þ** (thorn) pour `th`, **ȝ** (yogh) pour `gh`, **ƿ** (wynn) pour `w`, **ſ** (long s) pour un `s` non final. Elle passe avant `liga` : `think` → *þink*, `night` → *niȝt*, `water` → *ƿater*, `see` → *ſee*.
- Démo avec bascules **Ligatures / Historical / Size** et table moderne + historique.
- **77 tests** Python, page navigateur **28/28**, WOFF2 42 Kio, TTF 116 Kio.

**Liens**

- Démo : <https://stephanedenis.github.io/lig-en/>
- Tests : <https://stephanedenis.github.io/lig-en/test.html>
- Release : <https://github.com/stephanedenis/lig-en/releases/tag/v0.1.0>

## Limites assumées

- L'anglais est très irrégulier : `ea`, `ou`, `ough` ne font pas un son unique ; la table est une aide à la lecture, pas un dictionnaire de prononciation.
- La couche historique est **heuristique** : `ghost` devient *ȝost*, `w` est réécrit même quand il est muet (`write` → *ƿrite*), et les ligatures savantes `æ`/`œ` ne sont pas reconstruites.
- Les variantes historiques sont des **stylistic sets** (`ss09`), pas des fichiers séparés : le texte sous-jacent n'est jamais modifié. On peut les figer en familles distinctes plus tard si besoin.
- La variante historique française ne fait pour l'instant que le **s long** ; les ligatures `st`/`ct`, le r rotunda et les formes insulaires restent à dessiner.

Les deux dépôts sont publics, avec Pages, CI et releases ; `lig-fr` est en **0.8.1** et `lig-en` en **0.1.0**.


## Tour 10

### 👤 Utilisateur

Excellent! il reste des détails à travailler pour mieux distinguer les lettres ligaturées. e.g. chat le ch lié ressemble à un d. il faut ouvrir les lettres avec un léger espace (ici dan le haut) pour éviter les ambiguités.

### 🤖 Assistant

⏵ Correction de lisibilité : ouvrir l'aperture des ligatures commençant par `c`/`e`/`œ` avec un petit pont de pied

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '1,45p' src/ligfr/build.py; echo ---; sed -n '220,290p' src/ligfr/build.py", "description": "Read build imports and ligature function"}`

  ```
"""Construction de la police Lig-FR à partir d'Inter.

Le script :

1. instancie la variable Inter à ``wght=400`` et ``opsz=14`` ;
2. renomme la famille en ``Lig-FR`` (la police reste sous SIL OFL 1.1) ;
3. compose les glyphes liés (``ph.liga``, ``eau.liga``…) en superposant les
   hampes au contact et en fusionnant les contours (union booléenne) ;
4. traite le doublage des consonnes (``nn``, ``mm``, ``ll``, ``ss``…) par
   deux points de gémination, dans la fonction ``clig`` ;
5. passe les lettres muettes finales en exposant dans la fonction ``calt`` ;
6. ajoute des doublons ``n.nonnasal`` / ``m.nonnasal`` et une passe
   contextuelle qui empêche la ligature des nasales quand elles ne sont pas
   nasales (``anne``, ``animal``, ``bonne``, ``bon ami``…) ;
7. compile les fonctions OpenType ``clig``, ``calt`` et ``liga`` ;
8. sous-ensemble la police au latin, aux accents et à la ponctuation française ;
9. écrit ``dist/LigFR-Regular.ttf`` et ``dist/LigFR-Regular.woff2``.
"""

from __future__ import annotations

import argparse
import copy
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from fontTools.feaLib.builder import 
… [3502 caractères tronqués]
  ```


  ```
============ phare ON composantes: 4 taille (387, 216)
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                                                                                          
                        %@=                                                               
                        @@=                                                               
           :=- .=+*+=.  %@= -=++=:        .-++++-.   
… [3558 caractères tronqués]
  ```


  ```
a xMin/xMax 90 992 adv (1150, 90) comps -
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
ai.liga xMin/xMax 90 1188 adv (1309, 90) comps [('a', 0), ('i', 813)]
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
n xMin/xMax 158 1052 adv (1210, 158) comps -
in.liga xMin/xMax 124 1214 adv (1372, 124) comps [('i', 0), ('n', 162)]
o xMin/xMax 104 1124 adv (1228, 104) comps -
i xMin/xMax 124 375 adv (496, 124) comps [('dotlessi', 0), ('uni0307', 2)]
========== ai
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                
… [3229 caractères tronqués]
  ```


  ```
############################## ov30+bar
--- ph
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                          
… [3938 caractères tronqués]
  ```


  ```
============ chat
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                         -=-                                                    
                         %@@                                   -++:             
                         %@@.                                  +@@-             
              .-=***+-.  %@@  -+**+=:          :
… [3808 caractères tronqués]
  ```


  ```
============== in
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                            
… [3211 caractères tronqués]
  ```


  ```
========== an
                                  ++++#######################+++                          
       ################   +++#######################################++                    
       ##################################################################+                
       #####################################################################+             
       #######################################################################+           
       #########################################################################+         
       ###########################################################################        
       #######################################++++++###############################+      
       ###############################++                ++##########################+     
      +############################+                        +########################+    
     ###########################+                             +#######################+   
    ##########################+                                 #######################   
    ++######################+                                    ######################+  
   
… [3885 caractères tronqués]
  ```


  ```
============== an
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                              
                                                                            
… [3820 caractères tronqués]
  ```


  ```
============== en
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                                                
                                                
… [3210 caractères tronqués]
  ```


  ```
============ bonne
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
                                                                        
        .:.                                                             
        +@*                                                             
        =@*   ..            ..             ..            ...            
        =@*-#%%%@#-     .+%%%%%%+.    *@=+#%%@%+      -#%%%%%#:         
        +@@*:   :#@*   -@@=.  .=@@-   *@%=.  .*@#    #@+.   :#@+        
        =@%       %@-  @@:      :@@   *@+      @@.  =@#::::::-@@.       
        =@*       #@= .@@        @@.  *@=     .@@.  *@%#######**:       
        =@@.     .@@:  %@=      =@%   *@=     .@@.  -@#                 
        +@%#=
… [3760 caractères tronqués]
  ```


  ```
============ bonne {}
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
        =*:                                                           
        #@-                                                           
        *@-.=+*+-.       -+**+=.     -= .=+*+-       .=+**+:          
        #@##+==+%@+    =@@*==+#@*    #@#*+==*@%:    *@#+==*@%-        
        #@#      *@+  =@#      =@#   #@+     =@*   #@-      @@:       
        #@-      :@%  #@-       @@.  #@-     -@#  .@@#######%@=       
        #@+      =@#  *@+      .@@   #@-     -@#   @@: ....           
        #@@+.  .=@@:  .%@+.  .-@@-   #@-     -@#   -@%-    -%*        
        *%:+##%%%+.     =#%%%%%+.    *%-  
… [3958 caractères tronqués]
  ```


  ```
== dist/LigFR-Regular.ttf family Lig-FR asc 1984 desc -494 typoAsc 1984 winAsc 2269
   ph.liga bbox 158 -418 1925 1490 adv (2083, 158)
   eau.liga bbox 104 -26 2651 1132 adv (2809, 104)
   ain.liga bbox 90 -26 1709 1539 adv (1867, 90)
== dist/LigFRPile-Regular.ttf family Lig-FR Pile asc 2900 desc -500 typoAsc 2900 winAsc 2900
   ph.liga bbox 134 0 848 2229 adv (943, 134)
   eau.liga bbox 101 -10 814 2551 adv (912, 101)
   ain.liga bbox 106 0 777 2837 adv (911, 106)
============== ph (pile)
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                                                            
                    ....    ..::..                          
                    %@@# .+@@@@@@@
… [3792 caractères tronqués]
  ```


  ```
============ fused et
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                                          
                                     .+++.                
                                     :@@@-                
                     ...             :@@@-                
                .-*%@@@@@@#+:     +@@@@@@@@@@%            
               +@@@%*+==+#@@@#.   :++*@@@*+++=           
… [3289 caractères tronqués]
  ```


  ```
== dist/LigFR-Regular.ttf et.liga bitmap 87 84
                                   ######         
                                   ######         
                                   ######         
                                   ######         
            ++++++++++        +++++######++++++++ 
        +################+   #################### 
     +######################+#################### 
    #########++    ++#########+++++######++++++++ 
  +#######+            +#######    ######         
  ######+                +######   ######         
 ######+                  #######  ######         
+#####+                    ######  ######         
######+++++++++++++++++++++######+ ######         
#################################+ ######         
#################################+ ######         
######+                            ######         
+#####+                            ######         
 ######                            ######         
 +######                  +#+++    ######         
  +######+               +######+  ######+        
   +########+         ++#######+   +######+       
     +########################      ############# 
       +###################+   
… [3954 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && python3 - <<'PY'\np='src/ligfr/build.py'; s=open(p).read()\ns=s.replace(\"from fontTools.feaLib.builder import addOpenTypeFeaturesFromString\", \"import pathops\\n\\nfrom fontTools.feaLib.builder import addOpenTypeFeaturesFromString\" … [4243 caractères tronqués]`

  ```
dist/LigFR-Regular.ttf  (121 Kio)
dist/LigFR-Regular.woff2 (43 Kio)
Lig-FR : 1010 glyphes, 27 ligatures
dist/LigFRPile-Regular.ttf  (120 Kio)
dist/LigFRPile-Regular.woff2 (43 Kio)
Lig-FR Pile : 1010 glyphes, 27 ligatures
demo/ligatures.js
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && PYTHONPATH=src .venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['ch','chat','enfant','beau','cœur']:\n    print('='*14,w)\n    print(ascii_art(raster('dist/LigFR-Regu … [94 caractères tronqués]`

  ```
============== ch
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                         
… [9163 caractères tronqués]
  ```


  ```
============== ch
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                                          
                                                         
… [3647 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des largeurs et des tests après l'ouverture des apertures

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python -m pytest -q 2>&1 | tail -5", "description": "Run tests after aperture changes"}`

  ```
E         Expected: 0.81 ± 0.001

tests/test_font.py:214: AssertionError
=========================== short test summary info ============================
FAILED tests/test_font.py::test_version - assert 0.899993896484375 == 0.81 ± ...
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -i 's/pytest.approx(0.81, abs=0.001)/pytest.approx(0.9, abs=0.001)/' tests/test_font.py && sed -i 's/version = \"0.8.1\"/version = \"0.9.0\"/' pyproject.toml && sed -i 's/__version__ = \"0.8.1\"/__version__ = \"0.9.0\"/' src/ligfr … [826 caractères tronqués]`

  ```
........................................................................ [ 98%]
....                                                                     [100%]
=== ?v=10 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
=== ?fonte=pile&v=10 ===
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
  ```


> **Compactage de contexte** — résumé conservé :

```
## Primary Request and Intent
- Initial: "transforme ce dossier en repo git, avec remote public sur github. C'est un projet de font web avec ligatures spécialisées pour le français avec le principe un symbole, un son. Ainsi les lettres comme ph qui sonnent comme f, les "eau" sui sonne comme o, les an, en, eu, in, .. qui correspondent à un son simple sont liés."
- User chose: new sibling folder `GitHub/lig-fr` (not Qtrinet/Drave), **graphic ligature** (not phonemic), repo name `lig-fr`.
- Then: "fais une page web de test dans le repo (web font)" → `test.html`, 25/12/13 checks.
- Then: "le dédoublement de lettre est à travailler (remplacer le doublage par une diacritique, ou mettre la seconde lettre en exposant?). Pour les lettres collées, pourrait-on coller plus pour superposer les barres verticales et fusionner les vecteurs en quelque-chose de plus propre visuellement?" → 0.2: stem superposition + boolean union + gemination bar.
- Then: "mettre les lettres muettes en exposant ou indice afin de réduire leur importance. la barre de dédoublement est trop près de la lettre, elle ne devrait pas toucher (serait-il préférable de mettre deux points au lieu d'une ligne?)" → 0.3/0.4: two dots, silent letters.
- Then: "les caractères superposés doivent être un peu plus petit et ne pas se toucher en mod pile. Ils pourraient quand c'est possible suivre la ligne du haut des caractères et dépasser par le bas s'il n'y a que 2 lettres. Certaines lettres muettes ne le sont pas : "et" se prononce é, doit donc être lié, de même pour le ez de "nez" certaines ligatures sont standardisées comme le oe de coeur, on doit s'en inspirer."
- Latest work: second font **Lig-FR Pile** (stacked letters), `et`/`ez` ligatures, pile scale 0.62 / gap 80 / top-aligned for 2-letter stacks / descender −900. Currently mid-integration/validation.

## Key Technical Concepts
- Font build: Python 3.13 venv, `fontTools` 4.68, `brotli`, `uharfbuzz` 0.57, `skia-pathops` 0.9.2, pytest (185 tests passed before latest 27-ligature changes).
- Base: Inter variable `assets/Inter-var.ttf`, instanced `wght=400, opsz=14`, renamed; SIL OFL 1.1.
- Families: `Lig-FR` (fused, PS `LigFR-Regular`) and `Lig-FR Pile` (stacked, PS `LigFRPile-Regular`).
- GSUB features: `liga` (ligatures + nasal block), `clig` (gemination dots), `calt` (silent letters, merged into Inter's calt), `et`/`ez` contextual ligatures in `liga`.
- Silent letters: `calt` default-on; e final after ≥2 preceding glyphs; s,t,d,x,p,z final; c after n/r; requires space/punctuation lookahead; `e.sup` stays a blocking context for nasals.
- Gemination: two dots (diameter 200, spacing 300, gap 140), below letter or above for `g p q`, in `clig`.
- Pile: letters scaled 0.62, gap 80; 2-letter stacks top-aligned to x-height (1118) and hang below baseline; 3-letter stacks bottom-aligned on baseline; ascender 2900, descender −900, lineGap 80 (hhea/OS2/win metrics); line-height ~1.9–2.1.
- Fused composition: stem superposition (`STEM_JOINS`) + `pathops` boolean union; default overlap 120.
- `et`/`ez`: contextual via `e.et`/`e.ez` duplicate + lookahead break, then `e.et t → et.liga`, `e.ez z → ez.liga`; only word-final, avoids `chouette`; runs in `liga` **before** silent `calt` (calt moved after liga).
- Reproducibility: fixed `head.modified` 2026-01-01; `recalcTimestamp=False`; clean clone builds identical SHA-256.
- GitHub Pages + Actions; cache-busting `?v=5` (needs bump to v=6 for latest).

## Files and Code
- `/home/stephane/Data13TB/stephane/GitHub/lig-fr` — repo root, branch `main`, remote `git@github.com:stephanedenis/lig-fr.git`.
- `src/ligfr/table.py` — 27 `LIGATURES` incl. `et`/`ez` (`/e/`); `CONTEXTUAL={"et","ez"}`; `STEM_JOINS={"gn","au","ai","an","am","in","im","ain","aim","un","um"}`; `OVERLAP=120`; `GEMINATION="bcdfglmnprstz"`; dot constants 200/300/140; `SILENT_LETTERS="estdxpzc"`; stack `STACK_SCALE=0.62`, `STACK_GAP=80`, `STACK_PADDING=20`.
- `src/ligfr/build.py` — `VERSION="0.600"`; `Variant`/`VARIANTS`; `rename(font
… [5586 caractères tronqués]
```

### 👤 Utilisateur

This is an automatically generated checkpoint condensing an earlier span of the conversation to free up context. Treat the captured context as established background and build on it without restating it. Continue the task directly from the messages that follow, without acknowledging this checkpoint.

<compacted-summary>
## Primary Request and Intent
- Initial: "transforme ce dossier en repo git, avec remote public sur github. C'est un projet de font web avec ligatures spécialisées pour le français avec le principe un symbole, un son. Ainsi les lettres comme ph qui sonnent comme f, les "eau" sui sonne comme o, les an, en, eu, in, .. qui correspondent à un son simple sont liés."
- User chose: new sibling folder `GitHub/lig-fr` (not Qtrinet/Drave), **graphic ligature** (not phonemic), repo name `lig-fr`.
- Then: "fais une page web de test dans le repo (web font)" → `test.html`, 25/12/13 checks.
- Then: "le dédoublement de lettre est à travailler (remplacer le doublage par une diacritique, ou mettre la seconde lettre en exposant?). Pour les lettres collées, pourrait-on coller plus pour superposer les barres verticales et fusionner les vecteurs en quelque-chose de plus propre visuellement?" → 0.2: stem superposition + boolean union + gemination bar.
- Then: "mettre les lettres muettes en exposant ou indice afin de réduire leur importance. la barre de dédoublement est trop près de la lettre, elle ne devrait pas toucher (serait-il préférable de mettre deux points au lieu d'une ligne?)" → 0.3/0.4: two dots, silent letters.
- Then: "les caractères superposés doivent être un peu plus petit et ne pas se toucher en mod pile. Ils pourraient quand c'est possible suivre la ligne du haut des caractères et dépasser par le bas s'il n'y a que 2 lettres. Certaines lettres muettes ne le sont pas : "et" se prononce é, doit donc être lié, de même pour le ez de "nez" certaines ligatures sont standardisées comme le oe de coeur, on doit s'en inspirer."
- Latest work: second font **Lig-FR Pile** (stacked letters), `et`/`ez` ligatures, pile scale 0.62 / gap 80 / top-aligned for 2-letter stacks / descender −900. Currently mid-integration/validation.

## Key Technical Concepts
- Font build: Python 3.13 venv, `fontTools` 4.68, `brotli`, `uharfbuzz` 0.57, `skia-pathops` 0.9.2, pytest (185 tests passed before latest 27-ligature changes).
- Base: Inter variable `assets/Inter-var.ttf`, instanced `wght=400, opsz=14`, renamed; SIL OFL 1.1.
- Families: `Lig-FR` (fused, PS `LigFR-Regular`) and `Lig-FR Pile` (stacked, PS `LigFRPile-Regular`).
- GSUB features: `liga` (ligatures + nasal block), `clig` (gemination dots), `calt` (silent letters, merged into Inter's calt), `et`/`ez` contextual ligatures in `liga`.
- Silent letters: `calt` default-on; e final after ≥2 preceding glyphs; s,t,d,x,p,z final; c after n/r; requires space/punctuation lookahead; `e.sup` stays a blocking context for nasals.
- Gemination: two dots (diameter 200, spacing 300, gap 140), below letter or above for `g p q`, in `clig`.
- Pile: letters scaled 0.62, gap 80; 2-letter stacks top-aligned to x-height (1118) and hang below baseline; 3-letter stacks bottom-aligned on baseline; ascender 2900, descender −900, lineGap 80 (hhea/OS2/win metrics); line-height ~1.9–2.1.
- Fused composition: stem superposition (`STEM_JOINS`) + `pathops` boolean union; default overlap 120.
- `et`/`ez`: contextual via `e.et`/`e.ez` duplicate + lookahead break, then `e.et t → et.liga`, `e.ez z → ez.liga`; only word-final, avoids `chouette`; runs in `liga` **before** silent `calt` (calt moved after liga).
- Reproducibility: fixed `head.modified` 2026-01-01; `recalcTimestamp=False`; clean clone builds identical SHA-256.
- GitHub Pages + Actions; cache-busting `?v=5` (needs bump to v=6 for latest).

## Files and Code
- `/home/stephane/Data13TB/stephane/GitHub/lig-fr` — repo root, branch `main`, remote `git@github.com:stephanedenis/lig-fr.git`.
- `src/ligfr/table.py` — 27 `LIGATURES` incl. `et`/`ez` (`/e/`); `CONTEXTUAL={"et","ez"}`; `STEM_JOINS={"gn","au","ai","an","am","in","im","ain","aim","un","um"}`; `OVERLAP=120`; `GEMINATION="bcdfglmnprstz"`; dot constants 200/300/140; `SILENT_LETTERS="estdxpzc"`; stack `STACK_SCALE=0.62`, `STACK_GAP=80`, `STACK_PADDING=20`.
- `src/ligfr/build.py` — `VERSION="0.600"`; `Variant`/`VARIANTS`; `rename(font,variant)`; `add_context_duplicates` (`e.et`,`e.ez`); `add_stacked_ligature_glyphs`; `_apply_stack_metrics` (2900/−900/80); `STACK_DESCENDER=-900`, `STACK_LINE_GAP=80`; `feature_text(font)` with `ET_CONTEXT`, `ET_LIG`, `liga` then `calt`; `merge_features(tags=("clig","calt","liga"))`; `build(...,variant=VARIANTS[0])`; `main()` builds both and exports demo.
- `src/ligfr/geometry.py` — flatten/profiles/stems, `stem_offsets`, `overlap_offsets`, `union_glyph`, `draw_dot`.
- `tests/test_font.py` — 185 tests before et/ez; fixtures `built`, `font`, `stacked`, `stack_font`, `shaper`, `stack_shaper`; stack tests; silent tests; version expects 0.5 (must become 0.6); `test_every_ligature_is_one_glyph` currently shapes `lig.grapheme` without trailing space (must change for et/ez).
- `dist/LigFR-Regular.{ttf,woff2}`, `dist/LigFRPile-Regular.{ttf,woff2}` — both 120 KB/42 KB, 1009 glyphs after latest build.
- `index.html` — demo, selectors `#liga`, `#gem`, `#silent`, `#family` (fused/pile), `?fonte=pile`, cache `?v=5`, footer 0.5.
- `test.html` — 4 categories + family selector, `?fonte=pile`, cache `?v=5`.
- `demo/app.js`, `demo/test.js`, `demo/style.css`, `demo/test.css` — family variable `--family`, pile line-height, measure feature settings, `ss09`→`calt`; test positive measuring needs trailing space for et/ez and counts 27.
- `demo/ligatures.js` — generated from table (now 27 rows, but not committed yet).
- `README.md`, `docs/phonologie.md` — 0.5 docs; pending updates: 27 ligatures, `et`/`ez`, pile 0.62/top-aligned/descender, counts, sizes.
- `pyproject.toml` / `src/ligfr/__init__.py` — 0.5.0 (pending 0.6.0).

## Errors and Fixes
- `pathops.Path.transform` returns new path; ignoring return caused all letters at origin → fixed `p = p.transform(...)`.
- `merge_features` needed nested `SubstLookupRecord` remapping; missing lookup caused no ligatures → append all source lookups and `_remap_lookup_records`.
- `ss02`/`ss09` stylistic sets off by default and conflicting with Inter → silent rules moved into merged `calt`, default-on; cache busting added.
- Silent `e` before `liga` broke nasal block (`une`→`un`); fixed by adding `e.sup` to block classes; latest reorder (calt after liga) makes this safe anyway.
- Gemination dots too small → diameter 200; latest user says still too small/no touch → now 200/300/140 (already 200; maybe further increase if needed).
- Pile `ph` bottom −847 < −650 → `STACK_DESCENDER=-900`.
- `TTFont.save(recalcTimestamp=...)` unsupported → set `font.recalcTimestamp=False`.
- `if letter not in hmtx` iterates table → use `glyf`.
- `feaLib` contextual `sub e t' [break] by et.liga` produced `e + et.liga` (wrong) → use `e.et` duplicate + conditional single sub + ligature.
- `Glyph.recalcBounds()` requires `glyfTable` → pass `glyf`.
- Version test expected 0.4/0.5 mismatches → update.

## Pending Jobs
- Finish `et`/`ez` integration end-to-end:
  - Update tests for 27 ligatures, et/ez contextual shaping, silent `nez` now `ez.liga`, version 0.6.
  - Update demo/test page counts/heading 25→27 and trailing-space measurement/display for et/ez.
  - Update README/docs (table rows, pile 0.62/top-aligned/−900, counts/sizes).
  - Bump pyproject/`__init__` 0.6.0, footer 0.6, cache `?v=6`.
- Rebuild both fonts, run tests, verify reproducibility.
- Validate both fonts in headless Chrome (`?fonte=pile`, 27/27, 12/12, 13/13, 10/10).
- Commit, push, wait Pages/CI, release v0.6.0 with 4 assets.
- Possibly inspect/adjust fused `et.liga`/`ez.liga` appearance (bbox/ASCII) and Pile 2-letter top alignment.

## Current Work
- Just built with new table/build changes: 27 ligatures, 1009 glyphs, both fonts 120 Kio TTF / 42 Kio WOFF2.
- Verified shaping:
  - Fused: `et `→`et.liga`, `nez `→`n,ez.liga`, `chouette `→`ch.liga,ou.liga,e,t.gem,e.sup`, `chantez `→`ch.liga,an.liga,t,ez.liga`, `jouet `→`j,ou.liga,et.liga`, `phare `→`ph.liga,a,r,e.sup`.
  - Pile metrics: asc 2900, desc −900; `et.liga` bbox 84,−545,698,1118; `ph.liga` 118,−847,733,1118; `eau.liga` 90,−9,704,2288; `ain.liga` 94,0,672,2534.
- Not yet updated: tests, demo/page counts, README/docs, versions, cache, commit.

## Next Step
- Update `tests/test_font.py` for 27 ligatures/et-ez/version 0.6 and run `pytest`; then rebuild, validate both fonts in Chrome, update docs/demo counts, commit/push/release v0.6.0.

## Critical Context
- User wants Pile letters **smaller**, **not touching**, 2-letter stacks **top-aligned to the top line and overflowing below**; 3-letter stacks can stay bottom-aligned.
- User explicitly says `et` is pronounced /e/ and must be ligated, and `ez` of `nez` likewise; standard ligatures like `œ` are the model.
- `et`/`ez` must only form word-finally (before space/punctuation) to avoid `chouette`; known exceptions `net`, `sept`, `gaz` remain documented.
- Silent letters are heuristic and default-on via `calt`; disable with `"calt" 0`; exceptions documented.
- Fused font `Lig-FR` should preserve previous behavior; Pile is an alternate family, not a replacement.
- Test page measurements rely on width differences with features on/off; for `et`/`ez` measure with a trailing space; display cells need NBSP to show the ligature.
- Repo is public: https://github.com/stephanedenis/lig-fr; demo https://stephanedenis.github.io/lig-fr/; test https://stephanedenis.github.io/lig-fr/test.html.
- Original `Qtrinet`/Drave repo must remain untouched; project lives in sibling `GitHub/lig-fr`.
- Cache-busting currently `?v=5`; bump to `?v=6` after latest changes.
- `dist/` is committed; assets 4 files; version tags v0.1.0–v0.5.0 exist; v0.6.0 pending.
</compacted-summary>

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

<system-reminder>
The available skill catalog changed. This complete catalog replaces every earlier available-skills list in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

Use only names in this replacement catalog. If the user names a listed skill, or the task clearly matches its description, call the `skill` tool with the exact name before acting.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

### 🤖 Assistant

⏵ Je documente l'ouverture des apertures, puis je livre la 0.9 française

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"Contours fusionnés\\|120 Kio\\|43 Kio\" README.md; grep -n \"Contours\\|soudure\\|recouvrement\" docs/phonologie.md | head", "description": "Locate docs sections for aperture note"}`

  ```
197:`LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120 Kio). Les deux
216:3. **Contours fusionnés.** Les contours des lettres sont réunis par une
240:   43 Kio en WOFF2.
131:- la soudure peut fermer une aperture (`en`, `em`, `eu`, `œu`, `ch`) : la
261:6. Choisir la stratégie de soudure : ajouter le graphème à `STEM_JOINS` dans
263:   recouvrement de 120 unités s'applique.
  ```

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "limit": 40, "offset": 190}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "limit": 30, "offset": 118}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "limit": 25, "offset": 252}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md</path>
<type>file</type>
<content>
190: /* Pour lire sans ligatures, sans doublage ni exposants */
191: .texte.sans-ligatures {
192:   font-feature-settings: "liga" 0, "clig" 0, "calt" 0;
193: }
194: ```
195: 
196: Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` et
197: `LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120 Kio). Les deux
198: fontes sont sous-ensembles au latin, aux accents français et à la ponctuation
199: utile.
200: 
201: Les ligatures sont une substitution de rendu. Le texte sélectionné, copié,
202: indexé ou lu par un lecteur d'écran reste `phare`, `beau`, `enfant` — jamais une
203: transcription. C'est aussi ce qui permet de les désactiver sans perdre une
204: lettre.
205: 
206: ## Comment ça marche
207: 
208: 1. **Base.** [Inter](https://github.com/rsms/inter) est instanciée à
209:    `wght=400` et `opsz=14`, puis renommée `Lig-FR` (la police reste sous SIL
210:    OFL 1.1).
211: 2. **Hampes superposées.** Quand deux lettres ont une hampe verticale au
212:    contact — `a`+`n`, `u`+`n`, `i`+`n`, `a`+`i`, `g`+`n`, `a`+`u`, `u`+`n` — la
213:    seconde est décalée pour q
… [1363 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md</path>
<type>file</type>
<content>
118: 2. **Recouvrement mesuré.** Pour les autres paires — `ph`, `ch`, `qu`, `eau`,
119:    `eu`, `ou`, `oi`, `on`, `om`, `œu`, `en`, `em`, `ei`, `ein` — les boîtes
120:    englobantes se recouvrent de 120 unités (2048/em), ce qui soude franchement
121:    sans fermer les contre-formes.
122: 3. **Union booléenne.** Les contours sont réunis avec skia-pathops. Le résultat
123:    n'a plus de doubles traits ni de composants superposés : un seul contour,
124:    des contre-formes propres.
125: 
126: Le contrôle automatique compte les composantes connexes et les contre-formes :
127: 
128: - toutes les ligatures sont soudées en un bloc (le point du `i` reste détaché) ;
129: - les contre-formes fermées du `a`, du `o`, du `p`, du `q`, du `g` et du `œ`
130:   sont conservées à 100 % de leur surface quand les hampes sont superposées ;
131: - la soudure peut fermer une aperture (`en`, `em`, `eu`, `œu`, `ch`) : la
132:   contre-forme fermée devient alors un creux supplémentaire.
133: 
134: ## La fonte Pile
135: 
136: La seconde famille, `Lig-FR Pile`, ne soude pas les lettres : elle les **
… [845 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md</path>
<type>file</type>
<content>
252: ## Ajouter un graphème
253: 
254: 1. Ajouter une entrée dans `LIGATURES` (`src/ligfr/table.py`) avec sa séquence
255:    de glyphes, son son API et un exemple.
256: 2. Vérifier que la police de base contient les glyphes de la séquence.
257: 3. Relancer `python tools/build.py` puis `pytest`.
258: 4. Contrôler le rendu : la ligature doit être soudée, plus étroite que la
259:    séquence nue, et ne pas fermer une contre-forme utile.
260: 5. Mettre à jour le README et, si le contexte change, ce document.
261: 6. Choisir la stratégie de soudure : ajouter le graphème à `STEM_JOINS` dans
262:    `table.py` si les deux lettres ont une hampe au contact, sinon le
263:    recouvrement de 120 unités s'applique.
264: 
265: Les séquences plus longues sont compilées d'abord, et HarfBuzz choisit la plus
266: longue au rendu : `ain` avant `ai`, `eau` avant `au`.

(End of file - total 266 lines)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` et\n`LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120–121 Kio). Les\ndeux fontes sont sous-ensembles au latin, aux accents français … [330 caractères tronqués]`

  ```
Error: old_string was not found in "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md"
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "3. **Contours fusionnés.** Les contours des lettres sont réunis par une\n   opération booléenne (skia-pathops). Plus de double trait, plus de composants\n   superposés : un seul contour, des contre-formes propre … [2135 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "limit": 65, "offset": 194}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md</path>
<type>file</type>
<content>
194: ```
195: 
196: Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` et
197: `LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120 Kio). Les deux
198: fontes sont sous-ensembles au latin, aux accents français et à la ponctuation
199: utile.
200: 
201: Les ligatures sont une substitution de rendu. Le texte sélectionné, copié,
202: indexé ou lu par un lecteur d'écran reste `phare`, `beau`, `enfant` — jamais une
203: transcription. C'est aussi ce qui permet de les désactiver sans perdre une
204: lettre.
205: 
206: ## Comment ça marche
207: 
208: 1. **Base.** [Inter](https://github.com/rsms/inter) est instanciée à
209:    `wght=400` et `opsz=14`, puis renommée `Lig-FR` (la police reste sous SIL
210:    OFL 1.1).
211: 2. **Hampes superposées.** Quand deux lettres ont une hampe verticale au
212:    contact — `a`+`n`, `u`+`n`, `i`+`n`, `a`+`i`, `g`+`n`, `a`+`u`, `u`+`n` — la
213:    seconde est décalée pour que les deux hampes aient le même axe. La soudure
214:    devient **une seule barre** : `an`, `in`, `un` et `ai` partagent leur hampe.
215:    Les autres paires 
… [3241 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "`LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120–121 Kio). Les\ndeux fontes sont sous-ensembles au latin, aux accents français et à la\nponctuation utile.", "old_string": "`LigFRPile-Regular.wof … [147 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "8. **Contexte nasal.** Un doublon `n.nonnasal` / `m.nonnasal` est substitué", "old_string": "7. **Contexte nasal.** Un doublon `n.nonnasal` / `m.nonnasal` est substitué"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "9. **Sous-ensemble.** La police finale ne garde que le latin, les diacritiques\n   combinants, la ponctuation et l'euro ; les 1010 glyphes restants pèsent\n   43 Kio en WOFF2.\n10. **Tests.** Le rendu est vérifi … [646 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "new_string": "3. **Union booléenne.** Les contours sont réunis avec skia-pathops. Le résultat\n   n'a plus de doubles traits ni de composants superposés : un seul contour,\n   des contre-formes propres.\n4. **Apertur … [1510 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md", "new_string": "6. Choisir la stratégie de soudure : ajouter le graphème à `STEM_JOINS` dans\n   `table.py` si les deux lettres ont une hampe au contact ; si la première\n   lettre est `c`, `e` ou `œ`, l'ouverture d'ap … [319 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/docs/phonologie.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Livraison française 0.9.0 : reproductibilité, commit, Pages et release

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && .venv/bin/python tools/build.py >/dev/null && sha256sum dist/* > /tmp/z1 && .venv/bin/python tools/build.py >/dev/null && sha256sum dist/* > /tmp/z2 && diff /tmp/z1 /tmp/z2 && echo reproductible && .venv/bin/python -m pytest -q 2>&1 | … [1429 caractères tronqués]`

  ```
reproductible
....                                                                     [100%]
pushed
pages: built 34c2d89
id="score-pos">27/27
id="score-neg">12/12
id="score-gem">13/13
id="score-silent">18/18
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && gh release create v0.9.0 dist/LigFR-Regular.ttf dist/LigFR-Regular.woff2 dist/LigFRPile-Regular.ttf dist/LigFRPile-Regular.woff2 --repo stephanedenis/lig-fr --title \"Lig-FR 0.9 — apertures ouvertes, ch ne se lit plus comme un d\" --n … [673 caractères tronqués]`

  ```
https://github.com/stephanedenis/lig-fr/releases/tag/v0.9.0
LigFR-Regular.ttf
LigFR-Regular.woff2
LigFRPile-Regular.ttf
LigFRPile-Regular.woff2
  ```

### 🤖 Assistant

⏵ Même correctif pour l'anglais : `ch`, `ea`, `ee`, `ew` avec aperture ouverte et pont de pied

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && sed -n '1,35p' src/ligen/build.py; grep -n \"def add_ligature_glyphs\" -A 22 src/ligen/build.py; grep -n \"class Geometry\\|def overlap_offsets\\|def union_glyph\" src/ligen/geometry.py", "description": "Inspect English build for aper … [12 caractères tronqués]`

  ```
"""Build Lig-EN from Inter.

1. instantiate Inter at ``wght=400`` / ``opsz=14`` and rename it ``Lig-EN``;
2. fuse each English spelling with a boolean union (skia-pathops);
3. compile ``liga`` (modern) and ``ss09`` (historical: þ, ȝ, ƿ, ſ);
4. subset to Latin, punctuation and the historical glyphs;
5. write ``dist/LigEN-Regular.ttf`` and ``.woff2``.
"""

from __future__ import annotations

import argparse
import copy
import json
from datetime import datetime, timezone
from pathlib import Path

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables
from fontTools.ttLib.tables.otTables import FeatureRecord
from fontTools.varLib.instancer import instantiateVariableFont

from .geometry import overlap_offsets, union_glyph
from .table import LIGATURES, sorted_for_feature

ROOT = Path(__file__).resolve().parents[2]
BASE_FONT = ROOT / "assets" / "Inter-var.ttf"
DIST = ROOT / "dist"

FAMILY = "Lig-EN"
STYLE = "Regular"
VERSION = "0.100"
PS_NAME = "LigEN-Regular"
129:def add_ligature_glyphs(font: TTFont) -> None:
130-    """Fuse the letters of each spelli
… [976 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && python3 - <<'PY'\np='src/ligen/build.py'; s=open(p).read()\ns=s.replace(\"from fontTools.feaLib.builder import addOpenTypeFeaturesFromString\", \"import pathops\\n\\nfrom fontTools.feaLib.builder import addOpenTypeFeaturesFromString\\ … [4772 caractères tronqués]`

  ```
dist/LigEN-Regular.ttf  (116 Kio)
dist/LigEN-Regular.woff2 (42 Kio)
984 glyphs, 28 ligatures
demo/ligatures.js
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && sed -i 's/pytest.approx(0.1, abs=0.001)/pytest.approx(0.2, abs=0.001)/' tests/test_font.py && sed -i 's/version = \"0.1.0\"/version = \"0.2.0\"/' pyproject.toml && sed -i 's/__version__ = \"0.1.0\"/__version__ = \"0.2.0\"/' src/ligen/ … [281 caractères tronqués]`

  ```
........................................................................ [ 93%]
.....                                                                    [100%]
77 passed in 7.77s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && PYTHONPATH=src /home/stephane/Data13TB/stephane/GitHub/lig-fr/.venv/bin/python - <<'PY'\nimport sys; sys.path.insert(0,'/tmp')\nfrom renderlib import raster, ascii_art\nfor w in ['ch','church','cheese']:\n    print('='*12,w)\n    prin … [583 caractères tronqués]`

  ```
============ ch
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                                                      
                                   -*+*-        
… [4253 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Livraison anglaise 0.2 : commit, Pages, validation et release

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && git add -A && git commit -q -m \"Lig-EN 0.2 — open apertures for ch, ck, ea, ee, ew\" -m \"The first letter of these ligatures (c or e) now keeps a 60-unit gap at\n0.82 x-height and is joined by a 90-unit foot bridge. ch no longer rea … [1495 caractères tronqués]`

  ```
pushed
pages: built f11e109
id="score">28/28
id="status-text">Lig-EN loaded: 28/28 ligatures active.
https://github.com/stephanedenis/lig-en/releases/tag/v0.2.0
  ```

### 🤖 Assistant

⏵ Les deux fontes ont maintenant des apertures ouvertes ; `ch` ne se lit plus comme un `d`

## Le diagnostic

Dans `ch`, la hampe du `h` venait fermer l’aperture du `c` : le bloc obtenu avait la silhouette d’un `d`. Le même phénomène touchait `en`, `eu`, `ei`, `eau`, `œu`, `et`, `ez`… et, côté anglais, `ch`, `ck`, `ea`, `ee`, `ew`.

## La correction

Pour toute ligature dont la **première lettre est `c`, `e` ou `œ`** :

- la seconde lettre est décalée pour laisser **60 unités de jour en haut** de l’aperture (à 0,82 × hauteur d’x) ;
- un **pont de pied** de **90 unités** relie les deux lettres au niveau de la ligne de base ;
- l’ensemble reste un seul contour fusionné (union pathops), mais **le haut est ouvert** : `ch` se lit `c` + `h`, pas `d`.

En français : `ch`, `en`, `em`, `eu`, `ei`, `eau`, `ein`, `œu`, `et`, `ez`.  
En anglais : `ch`, `ck`, `ea`, `ee`, `ew`.

La **fonte Pile** n’est pas concernée : les lettres y sont déjà empilées et distinctes.

## Livraisons

**Lig-FR 0.9.0**
- Démo : <https://stephanedenis.github.io/lig-fr/>
- Tests : <https://stephanedenis.github.io/lig-fr/test.html> — **27/27 ligatures, 12/12 blocages, 13/13 doublages, 18/18 muettes**
- Release : <https://github.com/stephanedenis/lig-fr/releases/tag/v0.9.0>
- 220 tests Python.

**Lig-EN 0.2.0**
- Démo : <https://stephanedenis.github.io/lig-en/>
- Tests : <https://stephanedenis.github.io/lig-en/test.html> — **28/28 ligatures**
- Release : <https://github.com/stephanedenis/lig-en/releases/tag/v0.2.0>
- 77 tests Python.

Les constantes sont réglables dans `src/ligfr/build.py` et `src/ligen/build.py` : `APERTURE_GAP = 60`, `APERTURE_BRIDGE_THICKNESS = 90`, `APERTURE_BRIDGE_Y = 90`. Si le jour doit être plus franc à petite taille, il suffit d’augmenter `APERTURE_GAP` (par exemple 80) ; le pont de pied garde la ligature d’un seul bloc.


## Tour 11

### 👤 Utilisateur

bon! Maintenant, juste un petit commentairs dans les readme et sites publiques pour dire que certains trouveront ça hérétique, d'autres pratiques. Prenenz le temps d'apprivoisez ce que peut vous apporter cette font gratuite et libre. Si vous ne l'aimez pas, n'hésitez pas à y proposer des variantes avec vos améliorations.

### 🤖 Assistant

⏵ J’ajoute la note « hérétique ou pratique » aux deux README et aux deux sites publics

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '1,55p' README.md; echo \"=== index tail ===\"; grep -n \"notes\\|footer\\|Deux fontes\" index.html | tail -8", "description": "Locate French README intro and index notes"}`

  ```
# Lig-FR

**Un symbole, un son.**

[![build](https://github.com/stephanedenis/lig-fr/actions/workflows/build.yml/badge.svg)](https://github.com/stephanedenis/lig-fr/actions/workflows/build.yml)
[![démo](https://img.shields.io/badge/d%C3%A9mo-en%20ligne-8f3125)](https://stephanedenis.github.io/lig-fr/)
[![police](https://img.shields.io/badge/police-SIL%20OFL%201.1-blue)](OFL.txt)
[![code](https://img.shields.io/badge/code-MIT-green)](LICENSE)

Lig-FR est une **police web française à ligatures**, en deux fontes. Vingt-sept
graphèmes qui notent un son simple — `ph`, `eau`, `an`, `en`, `eu`, `in`… —
sont traités par la fonction OpenType `liga` : soudés dans **Lig-FR**, empilés
verticalement dans **Lig-FR Pile**. Les lettres restent reconnaissables :
c'est la graphie qui se resserre, pas le texte qui change.

> **Démo :** <https://stephanedenis.github.io/lig-fr/> — bascule des ligatures,
> spécimen modifiable, table des graphèmes.
> **Tests navigateur :** <https://stephanedenis.github.io/lig-fr/test.html> —
> vérification des 27 ligatures et des blocages, mesurés dans votre navigateur.

## Le principe

Le français écrit un même son avec plusieurs lettres. /f/ s'écrit `f` ou `ph` ;
/o/ s
… [1695 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && sed -n '1,45p' README.md; echo \"=== index tail ===\"; grep -n \"historical letters\\|footer\\|notes\" index.html | tail -8", "description": "Locate English README intro and index notes"}`

  ```
# Lig-EN

**One symbol, one sound.**

[![build](https://github.com/stephanedenis/lig-en/actions/workflows/build.yml/badge.svg)](https://github.com/stephanedenis/lig-en/actions/workflows/build.yml)
[![demo](https://img.shields.io/badge/demo-online-1f4d6b)](https://stephanedenis.github.io/lig-en/)
[![font](https://img.shields.io/badge/font-SIL%20OFL%201.1-blue)](OFL.txt)
[![code](https://img.shields.io/badge/code-MIT-green)](LICENSE)

Lig-EN is an **English web font of sound ligatures**. Twenty-eight spellings
that note a single sound — `th`, `sh`, `ea`, `igh`, `tion`… — are fused into one
glyph by the OpenType `liga` feature.

The font also carries a **historical layer** (`ss09`): it brings back the
letters that limited typography erased — thorn **þ** for `th`, yogh **ȝ** for
`gh`, wynn **ƿ** for `w`, and the long s **ſ** for a non-final `s`.

> **Demo:** <https://stephanedenis.github.io/lig-en/>
> **Browser tests:** <https://stephanedenis.github.io/lig-en/test.html>

This is the English sibling of [Lig-FR](https://github.com/stephanedenis/lig-fr).

## The twenty-eight ligatures

| Spelling | Sound | Example | |
|---|---|---|---|
| `th` | /θ/, /ð/ | think | |
| `sh` | /ʃ/ | ship | |
… [562 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "limit": 50, "offset": 115}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html", "limit": 35, "offset": 100}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html</path>
<type>file</type>
<content>
115:         d'écran lit donc la langue, pas la fonte.
116:       </p>
117:     </section>
118: 
119:     <section class="notes">
120:       <h2>Ce que la police sait, ce qu'elle ignore</h2>
121:       <ul>
122:         <li><strong>Les nasales sont contextuelles.</strong> <span class="mono">an</span>
123:           se lie dans <em>grand</em> et <em>enfant</em>, mais pas dans
124:           <em>anne</em>, <em>animal</em>, <em>banane</em> ni <em>bonne</em> :
125:           la consonne qui suit décide.</li>
126:         <li><strong>La liaison devant voyelle est respectée.</strong>
127:           <em>bon jour</em> se lie, <em>bon ami</em> non.</li>
128:         <li><strong>Les exceptions grecques restent à la main.</strong>
129:           <span class="mono">ch</span> se lie partout, y compris dans
130:           <em>chrétien</em> et <em>chœur</em> où il note /k/.</li>
131:         <li><strong>Le doublage est marqué.</strong> <em>bonne</em> s'écrit
132:           avec un seul <span class="mono">n</span> et deux points de gémination ;
133:           la bascule «&nbsp;Doublage&nbsp;» retrouv
… [1839 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html</path>
<type>file</type>
<content>
100:         <span class="historical-inline">ſ</span>.
101:       </p>
102:     </section>
103: 
104:     <section class="notes">
105:       <h2>The historical letters</h2>
106:       <ul>
107:         <li><strong>Thorn þ</strong> wrote /θ/ and /ð/; it disappeared when
108:           early typefaces lacked the glyph and printers used <span class="mono">th</span>.</li>
109:         <li><strong>Yogh ȝ</strong> wrote several sounds, including the
110:           <span class="mono">gh</span> of <em>night</em> and <em>though</em>.</li>
111:         <li><strong>Wynn ƿ</strong> wrote /w/; it was replaced by
112:           <span class="mono">w</span>.</li>
113:         <li><strong>Long s ſ</strong> was the non-final form of
114:           <span class="mono">s</span>; it vanished when typewriters and
115:           limited type cases kept only the short form.</li>
116:       </ul>
117:       <p class="hint">
118:         The historical layer is a stylistic set: the underlying text is never
119:         changed. It applies to lowercase only and keeps the modern digraphs it
120:         does not 
… [475 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && sed -n '1,30p' demo/style.css; echo \"=== en ===\"; cd ../lig-en && sed -n '1,30p' demo/style.css", "description": "Check CSS variables for note styling"}`

  ```
@font-face {
  font-family: "Lig-FR";
  src: url("../dist/LigFR-Regular.woff2?v=10") format("woff2"),
       url("../dist/LigFR-Regular.ttf?v=10") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Lig-FR Pile";
  src: url("../dist/LigFRPile-Regular.woff2?v=10") format("woff2"),
       url("../dist/LigFRPile-Regular.ttf?v=10") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

:root {
  --paper: #f5f1e9;
  --paper-deep: #ece6da;
  --card: #fffdf8;
  --ink: #17140f;
  --muted: #6d6458;
  --line: #d9d0c1;
  --accent: #8f3125;
  --accent-soft: #e9d9d3;
  --radius: 16px;
  --max: 1080px;
  --size: 28px;
=== en ===
@font-face {
  font-family: "Lig-EN";
  src: url("../dist/LigEN-Regular.woff2?v=2") format("woff2"),
       url("../dist/LigEN-Regular.ttf?v=2") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}

:root {
  --paper: #f3f0ea;
  --card: #fffdf8;
  --ink: #17150f;
  --muted: #6d665a;
  --line: #d8d0c2;
  --accent: #1f4d6b;
  --accent-soft: #dce7ee;
  --size: 28px;
  --max: 1080px;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  backgroun
… [233 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "API. La table ci-dessous donne néanmoins le son visé, parce que c'est lui qui\ndécide quelles séquences se lient — et lesquelles ne se lient pas.\n\n> **Un parti pris.** Certains trouveront l'idée **hérétique**  … [682 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md", "new_string": "This is the English sibling of [Lig-FR](https://github.com/stephanedenis/lig-fr).\n\n> **A matter of taste.** Some will call this **heresy**: touching the letters,\n> fusing what spelling separates, replacing se … [520 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-en/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "new_string": "    </section>\n\n    <section class=\"parti-pris\">\n      <h2>Un parti pris</h2>\n      <p>Certains trouveront l'idée <strong>hérétique</strong> : toucher aux\n        lettres, souder ce que l'orthographe sép … [573 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html", "new_string": "    </section>\n\n    <section class=\"parti-pris\">\n      <h2>A matter of taste</h2>\n      <p>Some will call this <strong>heresy</strong>: touching the letters,\n        fusing what spelling separates, repla … [506 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-en/index.html has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat >> demo/style.css <<'CSS'\n\n/* Note de parti pris */\n.parti-pris {\n  max-width: 52rem;\n  padding: 1.5rem 1.7rem;\n  border: 1px solid var(--line);\n  border-radius: var(--radius, 16px);\n  background: #f7f2e7;\n}\n.parti-pris  … [870 caractères tronqués]`

  ```
125:    <section class="parti-pris">
8:  <link rel="stylesheet" href="demo/style.css?v=11">
155:    <section class="parti-pris">
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && grep -n \"stylesheet\" index.html test.html; cd ../lig-fr && grep -n \"stylesheet\" index.html test.html", "description": "Verify CSS cache-busting queries"}`

  ```
index.html:8:  <link rel="stylesheet" href="demo/style.css">
test.html:8:  <link rel="stylesheet" href="demo/style.css">
test.html:9:  <link rel="stylesheet" href="demo/test.css">
index.html:8:  <link rel="stylesheet" href="demo/style.css?v=11">
test.html:8:  <link rel="stylesheet" href="demo/style.css?v=11">
test.html:9:  <link rel="stylesheet" href="demo/test.css?v=11">
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-en && sed -i 's|href=\"demo/style.css\"|href=\"demo/style.css?v=3\"|; s|href=\"demo/test.css\"|href=\"demo/test.css?v=3\"|' index.html test.html && grep -n \"stylesheet\" index.html test.html && git add README.md index.html test.html demo/s … [868 caractères tronqués]`

  ```
index.html:8:  <link rel="stylesheet" href="demo/style.css?v=3">
test.html:8:  <link rel="stylesheet" href="demo/style.css?v=3">
test.html:9:  <link rel="stylesheet" href="demo/test.css?v=3">
en-pushed
fr-pushed
  ```

### 🤖 Assistant

⏵ Attente des Pages et vérification publique de la note dans les deux langues

- **bash** `{"command": "for repo in lig-fr lig-en; do echo \"=== $repo ===\"; cd /home/stephane/Data13TB/stephane/GitHub/$repo; head=$(git rev-parse --short=7 HEAD); for i in $(seq 1 40); do s=$(gh api repos/stephanedenis/$repo/pages/builds/latest --jq '.status' 2>/dev/null); c=$(gh api repos/stephanedenis/$re … [771 caractères tronqués]`

  ```
=== lig-fr ===
pages: building 43061b4 (head 43061b4)
pages: building 43061b4 (head 43061b4)
pages: building 43061b4 (head 43061b4)
pages: built 43061b4 (head 43061b4)
=== lig-en ===
pages: built 57fb484 (head 57fb484)
=== public text ===
      1 gratuite et libre
      1 hérétique
      1 Un parti pris
      1 A matter of taste
      1 free and open
      1 heresy
=== readme ===
1
1
  ```

- **bash** `{"command": "echo \"fr css: $(curl -s 'https://stephanedenis.github.io/lig-fr/demo/style.css?v=11' | grep -c '\\.parti-pris')\"; echo \"en css: $(curl -s 'https://stephanedenis.github.io/lig-en/demo/style.css?v=3' | grep -c '\\.parti-pris')\"; rm -rf /tmp/chrNote && timeout 90 google-chrome --headle … [354 caractères tronqués]`

  ```
fr css: 4
en css: 4
class="parti-pris"
Take the time to see what this
  ```

### 🤖 Assistant

⏵ La note est en ligne dans les deux README et sur les deux démos

C’est ajouté, en français et en anglais, dans les README **et** sur les pages publiques :

> **Un parti pris.** Certains trouveront l’idée **hérétique** : toucher aux lettres, souder ce que l’orthographe sépare, remplacer des suites par des symboles. D’autres la trouveront **pratique** : un son, un signe, moins d’ambiguïté à la lecture.
>
> Prenez le temps d’apprivoiser ce que peut apporter cette police **gratuite et libre**. Si vous ne l’aimez pas, n’hésitez pas à proposer des variantes avec vos améliorations : le projet est ouvert, les fichiers sont là, et les désaccords font souvent les meilleures idées.

Et la version anglaise, **A matter of taste**, avec *heresy / practical*, *free and open*, et la même invitation à proposer des variantes.

**Liens**

- <https://stephanedenis.github.io/lig-fr/> — section « Un parti pris »
- <https://github.com/stephanedenis/lig-fr> — README
- <https://stephanedenis.github.io/lig-en/> — section « A matter of taste »
- <https://github.com/stephanedenis/lig-en> — README

C’est un changement de documentation uniquement : les fontes restent en **0.9.0** (français) et **0.2.0** (anglais), sans nouvelle release. Les deux Pages sont déployées et la note est bien rendue avec son encadré.


## Tour 12

### 👤 Utilisateur

est-ce qu'on peut passer facilement du français à l'anglais et vice-versa?

### 🤖 Assistant

⏵ Oui pour les sites ; j’ajoute un sélecteur FR/EN et je précise la bascule côté fonte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"<body>\\|<header\" index.html test.html | head -6; cd ../lig-en && grep -n \"<body>\\|<header\" index.html test.html | head -6", "description": "Locate body/header anchors for language nav"}`

  ```
index.html:13:  <header class="hero">
test.html:14:  <header class="hero test-hero">
index.html:12:<body>
index.html:13:  <header class="hero">
test.html:13:<body>
test.html:14:  <header class="hero test-hero">
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"<body\" index.html test.html", "description": "Find French body tags"}`

  ```
index.html:12:<body class="liga-on">
test.html:13:<body class="liga-on test-page">
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "new_string": "<body class=\"liga-on\">\n  <nav class=\"lang-switch\" aria-label=\"Langue\">\n    <span aria-current=\"page\">FR</span>\n    <a href=\"https://stephanedenis.github.io/lig-en/\" hreflang=\"en\" lang=\"en\">EN</ … [56 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html", "new_string": "<body class=\"liga-on test-page\">\n  <nav class=\"lang-switch\" aria-label=\"Langue\">\n    <span aria-current=\"page\">FR</span>\n    <a href=\"https://stephanedenis.github.io/lig-en/test.html\" hreflang=\"en\ … [84 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html", "new_string": "<body>\n  <nav class=\"lang-switch\" aria-label=\"Language\">\n    <a href=\"https://stephanedenis.github.io/lig-fr/\" hreflang=\"fr\" lang=\"fr\">FR</a>\n    <span aria-current=\"page\">EN</span>\n  </nav>", " … [22 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html", "new_string": "<body>\n  <nav class=\"lang-switch\" aria-label=\"Language\">\n    <a href=\"https://stephanedenis.github.io/lig-fr/test.html\" hreflang=\"fr\" lang=\"fr\">FR</a>\n    <span aria-current=\"page\">EN</span>\n  </ … [30 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html": file changed since it was read — re-read the file, then retry
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "limit": 18}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html", "limit": 18}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html", "limit": 18}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html", "limit": 18}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html</path>
<type>file</type>
<content>
1: <!doctype html>
2: <html lang="fr">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Lig-FR — un symbole, un son</title>
7:   <meta name="description" content="Lig-FR, police web française à ligatures : ph, eau, an, en, eu, in… chaque son simple en un seul symbole.">
8:   <link rel="stylesheet" href="demo/style.css?v=11">
9:   <script src="demo/ligatures.js?v=10" defer></script>
10:   <script src="demo/app.js?v=10" defer></script>
11: </head>
12: <body class="liga-on">
13:   <header class="hero">
14:     <p class="eyebrow">Police web · français</p>
15:     <h1 class="wordmark">Lig-FR</h1>
16:     <p class="tagline">Un symbole, un son.</p>
17:     <p class="lede">
18:       Vingt-cinq graphèmes français — <span class="mono">ph</span>,

(Showing lines 1-18 of 177. Use offset=19 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html</path>
<type>file</type>
<content>
1: <!doctype html>
2: <html lang="fr">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Tests navigateur — Lig-FR</title>
7:   <meta name="description" content="Vérification dans le navigateur des ligatures et des blocages contextuels de la police Lig-FR.">
8:   <link rel="stylesheet" href="demo/style.css?v=11">
9:   <link rel="stylesheet" href="demo/test.css?v=11">
10:   <script src="demo/ligatures.js?v=10" defer></script>
11:   <script src="demo/test.js?v=10" defer></script>
12: </head>
13: <body class="liga-on test-page">
14:   <header class="hero test-hero">
15:     <p class="eyebrow"><a href="index.html">← Lig-FR</a> · vérification</p>
16:     <h1 class="test-title">Tests navigateur</h1>
17:     <p class="lede">
18:       Cette page vérifie que la police se charge, que chaque ligature se forme,

(Showing lines 1-18 of 211. Use offset=19 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html</path>
<type>file</type>
<content>
1: <!doctype html>
2: <html lang="en">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Lig-EN — one symbol, one sound</title>
7:   <meta name="description" content="Lig-EN, an English web font of sound ligatures, with a historical layer: thorn, yogh, wynn and long s.">
8:   <link rel="stylesheet" href="demo/style.css?v=3">
9:   <script src="demo/ligatures.js" defer></script>
10:   <script src="demo/app.js" defer></script>
11: </head>
12: <body>
13:   <header class="hero">
14:     <p class="eyebrow">English web font</p>
15:     <h1 class="wordmark">Lig-EN</h1>
16:     <p class="tagline">One symbol, one sound.</p>
17:     <p class="lede">
18:       Twenty-eight English spellings that note a single sound — <span class="mono">th</span>,

(Showing lines 1-18 of 146. Use offset=19 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html</path>
<type>file</type>
<content>
1: <!doctype html>
2: <html lang="en">
3: <head>
4:   <meta charset="utf-8">
5:   <meta name="viewport" content="width=device-width, initial-scale=1">
6:   <title>Browser tests — Lig-EN</title>
7:   <meta name="description" content="In-browser verification of the Lig-EN ligatures.">
8:   <link rel="stylesheet" href="demo/style.css?v=3">
9:   <link rel="stylesheet" href="demo/test.css?v=3">
10:   <script src="demo/ligatures.js" defer></script>
11:   <script src="demo/test.js" defer></script>
12: </head>
13: <body>
14:   <header class="hero test-hero">
15:     <p class="eyebrow"><a href="index.html">← Lig-EN</a> · verification</p>
16:     <h1 class="test-title">Browser tests</h1>
17:     <p class="lede">
18:       Each example is measured at 64 px with <code class="mono">"liga" 1</code>

(Showing lines 1-18 of 74. Use offset=19 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "new_string": "<body class=\"liga-on\">\n  <nav class=\"lang-switch\" aria-label=\"Langue\">\n    <span aria-current=\"page\">FR</span>\n    <a href=\"https://stephanedenis.github.io/lig-en/\" hreflang=\"en\" lang=\"en\">EN</ … [56 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html", "new_string": "      Vingt-sept graphèmes français — <span class=\"mono\">ph</span>,", "old_string": "      Vingt-cinq graphèmes français — <span class=\"mono\">ph</span>,"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/index.html has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html", "new_string": "<body class=\"liga-on test-page\">\n  <nav class=\"lang-switch\" aria-label=\"Langue\">\n    <span aria-current=\"page\">FR</span>\n    <a href=\"https://stephanedenis.github.io/lig-en/test.html\" hreflang=\"en\ … [84 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/test.html has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/index.html", "new_string": "<body>\n  <nav class=\"lang-switch\" aria-label=\"Language\">\n    <a href=\"https://stephanedenis.github.io/lig-fr/\" hreflang=\"fr\" lang=\"fr\">FR</a>\n    <span aria-current=\"page\">EN</span>\n  </nav>", " … [22 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-en/index.html has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/test.html", "new_string": "<body>\n  <nav class=\"lang-switch\" aria-label=\"Language\">\n    <a href=\"https://stephanedenis.github.io/lig-fr/test.html\" hreflang=\"fr\" lang=\"fr\">FR</a>\n    <span aria-current=\"page\">EN</span>\n  </ … [30 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-en/test.html has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && cat >> demo/style.css <<'CSS'\n\n/* Language switch */\n.lang-switch {\n  position: fixed;\n  top: 1rem;\n  right: 1.2rem;\n  z-index: 50;\n  display: inline-flex;\n  gap: 0.15rem;\n  padding: 0.22rem;\n  border: 1px solid var(--line) … [1544 caractères tronqués]`

  ```
../lig-fr/index.html:8:  <link rel="stylesheet" href="demo/style.css?v=12">
../lig-fr/test.html:8:  <link rel="stylesheet" href="demo/style.css?v=12">
index.html:8:  <link rel="stylesheet" href="demo/style.css?v=4">
test.html:8:  <link rel="stylesheet" href="demo/style.css?v=4">
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && grep -n \"^## \\|^### \\|sans-ligatures\\|font-feature-settings\" README.md | head -20; echo \"=== en ===\"; cd ../lig-en && grep -n \"^## \\|^### \\|\\.plain\\|font-feature-settings\" README.md | head -20", "description": "Locate REA … [39 caractères tronqués]`

  ```
21:## Le principe
43:## Deux fontes
57:## Les vingt-sept ligatures
95:## Variante historique
101:`font-feature-settings: "ss09" 1` ou la bascule «&nbsp;Histoire&nbsp;» de la
104:## Le doublage des consonnes
126:## Les lettres muettes
161:d'Inter) ; `font-feature-settings: "calt" 0` la coupe, ainsi que les
165:## Utilisation
184:  font-feature-settings: "liga" 1, "clig" 1;
190:  font-feature-settings: "liga" 1, "clig" 1;
197:  font-feature-settings: "liga" 1, "clig" 1, "ss09" 1;
201:.texte.sans-ligatures {
202:  font-feature-settings: "liga" 0, "clig" 0, "calt" 0;
216:## Comment ça marche
259:### La fonte Pile
271:## Limites assumées
304:## Tester dans le navigateur
309:2. pour chaque mot, il mesure la largeur du texte avec `font-feature-settings:
324:## Construire et tester
=== en ===
31:## The twenty-eight ligatures
69:## Historical layer
71:`font-feature-settings: "ss09" 1` (or the **Historical** toggle in the demo)
90:## Use it
102:  font-feature-settings: "liga" 1;
107:  font-feature-settings: "liga" 1, "ss09" 1;
111:.plain {
112:  font-feature-settings: "liga" 0;
120:## Build and test
135:## How it works
149:## Limits
159:## License and credits
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "limit": 20, "offset": 196}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md", "limit": 15, "offset": 106}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md</path>
<type>file</type>
<content>
196:   font-family: "Lig-FR", system-ui, sans-serif;
197:   font-feature-settings: "liga" 1, "clig" 1, "ss09" 1;
198: }
199: 
200: /* Pour lire sans ligatures, sans doublage ni exposants */
201: .texte.sans-ligatures {
202:   font-feature-settings: "liga" 0, "clig" 0, "calt" 0;
203: }
204: ```
205: 
206: Les fichiers sont dans [`dist/`](dist/) : `LigFR-Regular.woff2` et
207: `LigFRPile-Regular.woff2` (43 Kio chacun), avec leurs `.ttf` (120–121 Kio). Les
208: deux fontes sont sous-ensembles au latin, aux accents français et à la
209: ponctuation utile.
210: 
211: Les ligatures sont une substitution de rendu. Le texte sélectionné, copié,
212: indexé ou lu par un lecteur d'écran reste `phare`, `beau`, `enfant` — jamais une
213: transcription. C'est aussi ce qui permet de les désactiver sans perdre une
214: lettre.
215: 

(Showing lines 196-215 of 371. Use offset=216 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md</path>
<type>file</type>
<content>
106:   font-family: "Lig-EN", system-ui, sans-serif;
107:   font-feature-settings: "liga" 1, "ss09" 1;
108: }
109: 
110: /* Turn the ligatures off */
111: .plain {
112:   font-feature-settings: "liga" 0;
113: }
114: ```
115: 
116: The files are in [`dist/`](dist/): `LigEN-Regular.woff2` (42 Kio) and
117: `LigEN-Regular.ttf` (116 Kio). The font is subsetted to Latin, punctuation and
118: the historical glyphs.
119: 
120: ## Build and test

(Showing lines 106-120 of 165. Use offset=121 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "> **Version anglaise :** [Lig-EN](https://github.com/stephanedenis/lig-en) —\n> la même idée pour l'anglais, avec une couche historique (þ, ȝ, ƿ, ſ).\n\n## Le principe", "old_string": "## Le principe"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md", "new_string": "transcription. C'est aussi ce qui permet de les désactiver sans perdre une\nlettre.\n\n### Bilingue\n\nLes deux projets sont deux familles distinctes. Pour un texte mixte, on change\nde famille avec la langue :\ … [544 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-fr/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/lig-en/README.md", "new_string": "The files are in [`dist/`](dist/): `LigEN-Regular.woff2` (42 Kio) and\n`LigEN-Regular.ttf` (116 Kio). The font is subsetted to Latin, punctuation and\nthe historical glyphs.\n\n### Bilingual\n\nThe two projects  … [687 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/lig-en/README.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Commit du sélecteur FR/EN et de la note bilingue, puis déploiement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/lig-fr && git add README.md index.html test.html demo/style.css && git commit -q -m \"Site — sélecteur FR/EN et guide bilingue\" -m \"Ajout d'un sélecteur de langue fixe sur la démo et les tests, avec lien\ndirect vers Lig-EN. Le README expliqu … [1137 caractères tronqués]`

  ```
fr-pushed
en-pushed
=== lig-fr ===
pages: building fe017f5
pages: building fe017f5
pages: building fe017f5
pages: built fe017f5
=== lig-en ===
pages: built 0ba3122
  ```

### 🤖 Assistant

⏵ Vérification publique du sélecteur FR/EN et des guides bilingues

- **bash** `{"command": "echo \"--- fr page ---\"; curl -s \"https://stephanedenis.github.io/lig-fr/?cb=lang\" | grep -o 'class=\"lang-switch\"\\|href=\"https://stephanedenis.github.io/lig-en/\"\\|Vingt-sept graphèmes' | sort | uniq -c; echo \"--- en page ---\"; curl -s \"https://stephanedenis.github.io/lig-en/ … [748 caractères tronqués]`

  ```
--- fr page ---
      1 class="lang-switch"
      1 href="https://stephanedenis.github.io/lig-en/"
      1 Vingt-sept graphèmes
--- en page ---
      1 class="lang-switch"
      1 href="https://stephanedenis.github.io/lig-fr/"
--- fr test ---
      1 class="lang-switch"
      1 lig-en/test.html
--- en test ---
      1 class="lang-switch"
      1 lig-fr/test.html
--- readme ---
1
1
  ```

- **bash** `{"command": "rm -rf /tmp/chrL1 && timeout 90 google-chrome --headless=new --disable-gpu --no-sandbox --user-data-dir=/tmp/chrL1 --virtual-time-budget=20000 --dump-dom \"https://stephanedenis.github.io/lig-fr/test.html?cb=lang2\" > /tmp/frL.html 2>/dev/null; grep -o 'id=\"score-pos\">[^<]*\\|id=\"sco … [392 caractères tronqués]`

  ```
id="score-pos">27/27
id="score-silent">18/18
id="score">28/28
  ```

### 🤖 Assistant

⏵ Oui, à deux niveaux : un clic sur les sites, un `font-family` par langue dans un texte

## 1. Entre les sites : un clic

J’ai ajouté un **sélecteur FR / EN** fixe en haut à droite des quatre pages publiques :

- **Lig-FR** : [démo](https://stephanedenis.github.io/lig-fr/) · [tests](https://stephanedenis.github.io/lig-fr/test.html)
- **Lig-EN** : [démo](https://stephanedenis.github.io/lig-en/) · [tests](https://stephanedenis.github.io/lig-en/test.html)

Le lien `EN` de Lig-FR mène directement à Lig-EN, et réciproquement. Les READMEs se renvoient aussi entre eux, et j’ai ajouté une section **Bilingue / Bilingual**.

## 2. Dans un texte : oui, mais par `font-family`

Les deux fontes sont deux **familles distinctes** : `Lig-FR` ne connaît que la table française, `Lig-EN` que la table anglaise. Pour un document mixte :

```css
:lang(fr) { font-family: "Lig-FR", system-ui, sans-serif; }
:lang(en) { font-family: "Lig-EN", system-ui, sans-serif; }
```

```html
<p lang="fr">Un texte en français.</p>
<p lang="en">An English text.</p>
<p>Un mot <span lang="en">English</span> dans une phrase française.</p>
```

Le `lang` sélectionne la règle CSS ; c’est le `font-family` qui décide de la table de ligatures. **Le `lang` seul ne suffit pas** : les fontes actuelles n’ont pas de systèmes de langue `FRA` / `ENG` avec des lookups différents. Il faut donc changer explicitement de famille, et utiliser des `<span lang="…">` pour les mots étrangers dans un paragraphe. Le navigateur ne détecte pas la langue tout seul.

## 3. Pourquoi pas une seule fonte pour les deux ?

Parce que les tables se contredisent :

- `an`, `en`, `in`, `on`, `eu`… sont des ligatures nasales **françaises** ; dans *can*, *in*, *on*, elles seraient fausses ;
- `th`, `sh`, `ea`, `igh`, `tion`… sont des ligatures **anglaises** absentes de Lig-FR ;
- quelques graphèmes se ressemblent (`ph`, `ch`, `qu`) mais ne recouvrent pas les mêmes règles.

Utiliser Lig-FR pour de l’anglais produirait des nasales indues ; utiliser Lig-EN pour du français laisserait passer les ligatures françaises. La bascule par `font-family` est donc la bonne approche.

Une **fonte bilingue unique** serait possible avec des systèmes de langue OpenType (`latn` + `FRA`/`ENG`), des lookups `locl` ou des fonctionnalités conditionnées par la langue. C’est un projet de build à part, pas un simple réglage : je peux le tenter si tu veux une `Lig-Bilingue`.

## 4. État

- Aucun changement de fonte : **Lig-FR 0.9.0**, **Lig-EN 0.2.0**.
- Les pages publiques sont déployées ; les tests restent **27/27** (FR) et **28/28** (EN).
- Le sélecteur FR/EN est aussi présent sur les pages de test.

