# Session DSH — relecture

- identifiant : `21961e36-5f63-404d-ad2b-b3a08f3fa7c1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 21:43:01
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un DÉVELOPPEUR QUI REJOINT le projet Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as aucune connaissance préalable du projet. Tu dois évaluer si la documentation permet à un nouveau collaborateur d'être opérationnel rapidement. Ne modifie AUCUN fichier ; tu peux exécuter des commandes en lecture seule ou des commandes produit inoffensives.

Protocole (20 min max) :
1. Pars de `README.md`, puis suis les liens d'entrée. Lis ce qui est nécessaire pour répondre, pas tout.
2. Essaie réellement : (a) installer/utiliser le produit avec les commandes du `docs/produit/demarrage.md` (si l'installation est déjà faite, lance au moins `python3 tools/drave.py analyser "Le chat dort."` et `python3 tools/drave.py evaluer` si raisonnable) ; (b) lancer les vérifications documentaires (`python3 tools/revue_documentation.py`, `bash tools/porte-tableaux.sh`) ; (c) trouver l'état courant et une première tâche non bloquée ; (d) comprendre comment écrire un résultat, mettre à jour l'état et committer.
3. Réponds à : Q1 que fait le projet ? Q2 quelles sont les commandes minimales pour travailler ? Q3 où est l'état courant, quels chantiers sont actifs ? Q4 quelle première tâche choisirais-tu, et pourquoi ? Q5 quel est le workflow exact d'une contribution (fichier, fiche, commit, état, portes) ? Q6 quelles sont les règles à ne pas violer ?
4. Rapport de friction : pour chaque blocage, donne le fichier + ligne, la citation courte, la gravité (bloquant / ralentit / cosmétique) et une correction minimale. Distingue (a) information absente, (b) information présente mais introuvable/trop tard, (c) information contradictoire.
5. Termine par une note /10 « prêt à contribuer » et les 3 corrections les plus rentables.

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

⏵ Exploration du README et des docs d'entrée du projet Drave

- **bash** `{"command": "pwd && ls -la && echo \"---README---\" && wc -l README.md AGENTS.md 2>/dev/null", "description": "List workspace root and key files"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
total 212
drwxr-xr-x. 1 stephane stephane    774 16 nov 03:32 .
drwxr-xr-x. 1 stephane stephane   2574 16 nov 10:32 ..
-rw-r--r--. 1 stephane stephane  10029 23 nov 18:53 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2750 20 nov 23:16 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 25 nov 13:16 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 25 nov 21:39 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1192 25 nov 00:08 journal
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1272 16 nov 01:44 pyproject.toml
dr
… [1371 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/ docs/produit/ docs/methode/ docs/pilotage/ tools/ 2>/dev/null", "description": "List docs and tools directories"}`

  ```
docs/:
agent
archive
implantation
methode
pilotage
produit
README.md
schemas
theorie

docs/methode/:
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

docs/pilotage/:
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

docs/produit/:
ci.md
demarrage.md
exemples.md
README.md

tools/:
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_genera
… [10329 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du README et des documents de démarrage produit

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/demarrage.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/README.md</path>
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
17: ## Essayez
… [22415 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/demarrage.md</path>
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
22: > sous-modules ; sur cette machine leurs URLs
… [11422 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de l'état courant et de la roadmap en parallèle des premiers essais produit

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 --version && python3 tools/drave.py analyser \"Le chat dort.\" ; echo \"[exit=$?]\"", "description": "Run drave analyser command"}`

  ```
Python 3.13.16
drave 0.1.0 — analyse heuristique (CPU, hors ligne)
langue=fr script=Latn source=heuristique · 20 étiquettes · unités sémantiques=2 (61.5% du texte)
POS  Le/DET chat/NOUN dort/VERB ./PONCT
SYNTAGMES
  GN   [0:7]   Le chat  rôle=agent     → dort
  GV   [8:12]  dort     rôle=predicat  → chat
PRAGMATIQUE
  phrase [0:13] déclarative · acte=assertion · négation=non · modalité=non · double sens=non
COUVERTURE  (confiance max par niveau)  graphème=0.99 · mot=0.98 · pos=0.95 · syntagme=0.55 ·
            phrase=0.85 · discours=0.50 · pragmatique=0.45 · document=0.70
[exit=0]
  ```

### 🤖 Assistant

⏵ Exécution des mesures produit et des vérifications documentaires

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 180 python3 tools/drave.py evaluer 2>&1 | head -40 ; echo \"[exit=${PIPESTATUS[0]}]\"", "description": "Run drave evaluer"}`

  ```
drave 0.1.0 — évaluation de l'heuristique sur le gold
gold vivant (hand + reel + synthétique) · 612 phrases · 3179 tokens · 239 cibles d'attachement

POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)
SYNTAGMES   F1 79.02 %  (P 78.60 % / R 79.44 %)
  tête      F1 90.29 %  (P 92.61 % / R 88.08 %)
  vue linéaire (partition filtrer) F1 81.44 %  · attachement 93.72 % de couverture
BASE RÉELLE (hand + reel, 452 phrases)  POS 88.91 % · F1 79.06 % · attachement 99.46 %
ATTACHEMENT exact 99.58 % · couverture 99.58 % · exact sur span 100.00 % · top-k 98.74 %
  tête      couverture 100.00 % · top-k 99.16 %
PRAGMATIQUE acte 99.67 % · négation 97.71 % · modalité 98.86 % · double sens 94.44 %
FRACTION SÉMANTIQUE 54.76 %
CONTRÔLE NÉGATIF cible exacte tirée au hasard 1.67 % (graine 0, 239 cibles)
[exit=0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 240 python3 tools/revue_documentation.py 2>&1 | tail -60 ; echo \"[exit=${PIPESTATUS[0]}]\"", "description": "Run documentation review tool"}`

  ```
revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[exit=0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -20 && echo \"---\" && git log --oneline -8 && echo \"---branch---\" && git branch --show-current && echo \"---dirty count---\" && git status --porcelain | wc -l", "description": "Show git state and recent c … [8 caractères tronqués]`

  ```
M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
---
7e705d64f DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000
6754fe20b DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 « NOUVEAU LECTEUR », ENTRÉE « CHANTIER » (336 FICHES), SCHÉMA v2 DANS LE README ; T0 3 999/4 000
ec0281a1a DOCS — LA CARTE, LA ROADMAP ET LES RÉFÉRENCES SONT À JOUR : 3 BUDGETS TENUS (README, ROADMAP 9 559 → 5 404, RÉFÉRENCES), COMPTEURS 94 PORTES / 335 FICHES, CHRONIQUE 14–16/11 ARCHIVÉE, TROIS DOCS DATÉS MARQUÉS ; PORTES DOCUMENTAIRES VERTES
da63abd08 JOURNAL — LE LOT Q8 : LA TÊTE 2–3× LA SÉRIE, 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
5adfbeb29 GPU — LE LOT Q8 : LA TÊTE 2–3× LE NOYAU WARP ET 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
37758e57c JOURNAL — GROS MODÈLES SPIKE : LE NORD 1,088B TOURNE (458), LE 618M 266, LE 140M 415 ; LE 216M RESTE LE MEILLEUR (201) ; LE 7B SANS POIDS
61924ddc8 GROS MODÈLES S
… [360 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la porte tableaux et lecture du workflow de contribution

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 bash tools/porte-tableaux.sh 2>&1 | tail -40 ; echo \"[exit=${PIPESTATUS[0]}]\"", "description": "Run tableaux documentation gate"}`

  ```
✅ 2027 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5420 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-25)
[exit=0]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/portes.md"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/portes.md</path>
<type>file</type>
<content>
1: # Les portes : lancer, lire le verdict, ne pas se tromper de rouge
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant de lancer ou de lire les portes**.
4: 
5: ## La commande
6: 
7: ```bash
8: bash tools/toutes-les-portes.sh
9: ```
10: 
11: Elle lance **toutes** les `tools/porte-*.sh`, séquentiellement, **sans s'arrêter à la première rouge** (on veut le
12: [tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
13: **plusieurs heures** sur Hauru (**94 portes** ; ≈5 h le 25/11 ; certaines entraînent de petits modèles,
14: d'autres utilisent les [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md) ; `porte-deepseek` est **hors réseau** et rapide).
15: La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
16: **de circonstance** (heartbeat rafraîchi, **repassée verte**). La liste et le diagnostic sont dans

… [4018 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la roadmap et du protocole de rangement/commit

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/rangement.md"}`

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
… [40518 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/rangement.md</path>
<type>file</type>
<content>
1: # Le rangement, et la revue de documentation
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). La règle la plus souvent violée du dépôt : à lire
4: > **avant de classer un fichier** ou de clore un sous-chantier.
5: 
6: ## Les quatre dossiers (règle stricte)
7: 
8: | dossier | ce qu'il contient | ce qu'il ne contient **jamais** |
9: |---|---|---|
10: | **`docs/`** | quatre familles : **méthode**, **pilotage**, **théorie**, **implantation** — ce qui reste vrai quand les chiffres changent | des **résultats** de mesure, des tableaux de chiffres, des comptes rendus de round |
11: | **`reports/`** | les **résultats mesurés** : fiches, séries de mesures, tableaux, erratums, récits de round, JSON de résultats | la documentation de référence |
12: | **`journal/`** | le **récit daté** : ce qui a été fait, quand, et ce qu'on en a appris | les chiffres seuls (ils vont dans `reports/`) |
13: | **`data/`** | les corpus et leur généalogie (`data/udhr/`, `data/corpus_*.txt`, `data/eurlex/`) | du code |
14: 
15: Dans `docs/`, les quatre familles sont **séparé
… [4435 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des affirmations, des portes tolérées et du parcours d'installation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"--- drave installed? ---\" && (command -v drave && drave --version) 2>&1 ; echo \"--- rejouer ---\" && python3 tools/drave.py rejouer \"Le chat dort.\" 2>&1 | tail -5 ; echo \"[exit=${PIPESTATUS[0]}]\" ; echo \"--- 95.75/95.72 … [194 caractères tronqués]`

  ```
--- drave installed? ---
--- rejouer ---
rejeu identique : oui
  texte      : 'Le chat dort.'
  langue     : fr
  étiquettes : 20
  JSON       : 4390 octets · sha256 f6355d8175a75854…
[exit=0]
--- 95.75/95.72 grep ---
README.md:36:**Mesuré au 20/11** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),
README.md:207:Avec l'option `--tagger` (l'API DeepSeek), le POS monte à **95,75 %** pour ~0,02 $ les 612 phrases.
README.md:314:à 0,694×) ; le **tagger API à 0,9572** contre 0,8625 hors ligne (+9,47, pour deux centimes les 612 phrases) ;
docs/produit/README.md:583:95,75 %** (**+9,5 pts**) ; sur le **réel 452**, **88,91 % → 95,00 %** (**+6,1 pts**) — le
docs/produit/README.md:971:**86,25 % à 95,75 %** (**+9,5 pts**) ; sur le réel 452, de **88,91 % à 95,00 %** (**+6,1**).
docs/pilotage/en-cours.md:50:- **R0.7 / W2–W3 — le tagger** : 402 **0,9198 → 0,9643**, H50 **0,6842 → 0,8607** ; défaut hors ligne **0 socket** ; **lot 612** : POS **0,9572** contre **0,8625** (**+9,47**), **0 refus**, **0,01869 $** — [W2](../../reports/rapport-tagger-h50.md), [lot](../../reports/rapport-tagger-612.md).
docs/pilotage/en-cours.md:80:| **B — l'intelligence** | **B13** | **B13 : 183/183,
… [179 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md</path>
<type>file</type>
<content>
1: # Références de non-régression
2: 
3: > **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
4: > changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
5: > (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).
6: 
7: > **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
8: > `indice` (876 s) et `melange` (110 s) **structurelles** ; `sessions` **de circonstance** (le heartbeat de la
9: > session courante, rafraîchi, **repassée verte**) ; `coalescence` incluse et verte. Journal
10: > `work/portes-1125-05h00/registre.txt`.
11: 
12: ## 1. Ce qui se vérifie en une commande
13: 
14: | quoi | commande | attendu |
15: |---|---|---|
16: | tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
17: | toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière
… [3161 caractères tronqués]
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

### 🤖 Assistant

⏵ Recherche du parcours « nouvelle contribution » et de la première tâche non bloquée

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/chantier-autonome.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/chantier-autonome.md</path>
<type>file</type>
<content>
1: # Le chantier autonome — le méta-harnais
2: 
3: > **La question.** Peut-on laisser l'agent travailler **plusieurs jours** sans surveillance ? DSH
4: > en est-il capable seul, ou faut-il un **méta-harnais** ?
5: >
6: > **La réponse courte.** DSH fournit l'**agent** (les rounds, la session reprenable, la compaction,
7: > les sous-agents) ; il ne fournit **pas** la **couche de contrôle** d'un chantier long. Le
8: > méta-harnais est `tools/chantier/` : une **file de tâches**, un **superviseur** qui lance l'agent,
9: > **vérifie l'acceptation** et persiste l'état, et un **arrêt propre**. Il est en place et testé.
10: 
11: ## 1. Ce que DSH donne — et ce qui manque
12: 
13: | DSH fournit | conséquence |
14: |---|---|
15: | les **rounds** (`max_goal_rounds`) et la continuation | l'agent ne s'arrête pas après un tour |
16: | la **session reprenable** (`--session-id`) | on peut reprendre une session interrompue |
17: | la **compaction** (le checkpoint) | le contexte ne déborde pas |
18: | les **sous-agents** et le **workflow** | on parallélise les analyses |
19: | le 
… [5125 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md</path>
<type>file</type>
<content>
1: # Les parcours de lecture — six profils, six chemins, un seul corpus
2: 
3: > **Ce que ce document est.** Le **guidon** de la documentation : six **profils de lecteurs**, et
4: > pour chacun un **chemin court** qui couvre la théorie dont il a besoin — sans lire les 38 documents
5: > de théorie ni les 336 fiches du glossaire. Un document de théorie n'appartient qu'à **un** parcours
6: > principal ; les autres le citent, ils ne le réécrivent pas.
7: 
8: ## Le principe : trois couches, pas trente documents
9: 
10: | couche | ce qu'elle porte | où elle vit |
11: |---|---|---|
12: | **le récit** | pourquoi, pour qui, ce que ça change — **une** page | [`../..//README.md`](../../README.md) · [la vision](vision.md) |
13: | **les parcours** (ce document) | le chemin de **chaque profil** | ici |
14: | **les références** | le détail, les chiffres, les mesures | [`synthese/`](synthese/index.md) · [`glossaire.md`](glossaire.md) · [`../../reports/`](../../reports/README.md) |
15: 
16: **La règle de non-redondance.** Un fait vit **une fois** ; les autres documents le **citent** (un
… [6433 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' REPRISE.md && echo \"=== docs/README head ===\" && sed -n '1,80p' docs/README.md", "description": "Read reprise and docs README headers"}`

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
… [10612 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Audit de REPRISE.md, point d'entrée « nouvelle session » potentiellement périmé

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/REPRISE.md", "offset": 60, "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/REPRISE.md</path>
<type>file</type>
<content>
60: * `porte-greffe.sh`, `porte-indice.sh`, `porte-melange.sh` : la botte de foin est **versionnée**
61:   dans le dépôt (`tools/niah_4096_0.5.txt`, régénérable par `tools/construire-niah.py`). Elle
62:   vivait dans `/tmp/campagne24` **sans jamais avoir été versionnée** : sa disparition a rendu trois
63:   portes « code 2 » le 12/10, et c'est la leçon — **un fichier d'entrée de mesure qui n'est pas
64:   versionné rend la mesure non reproductible** (on ne peut plus distinguer « le moteur a changé » de
65:   « l'entrée a changé »).
66: 
67: Sur la botte de foin **régénérée**, `porte-greffe` est verte ; `porte-indice` et `porte-melange`
68: sont **rouges pour une raison de contenu** (l'indice extérieur tombe à 482 jetons de l'aiguille pour
69: un hasard à 370) — la porte documente elle-même que l'effet est **réel mais non robuste**.
70: Les fiches de `reports/` citent des chemins de `/tmp` dans leur section « protocole, pour rejouer » :
71: elles **donnent la commande d'entraînement**, donc tout se reconstruit — rien ne dépend d'un fichier
72: temporaire qui aurait disparu sans trace.
… [8528 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"49 portes\\|138 tests\\|28/10\\|94 portes\\|dernière passe\" REPRISE.md docs/pilotage/references-non-regression.md docs/methode/portes.md | head -30 && echo \"--- count portes ---\" && ls tools/porte-*.sh | wc -l && echo \" … [144 caractères tronqués]`

  ```
REPRISE.md:47:| les repères chiffrés | [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md) | la dernière passe et les rouges tolérées |
docs/pilotage/references-non-regression.md:7:> **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
docs/pilotage/references-non-regression.md:17:| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
docs/methode/portes.md:13:**plusieurs heures** sur Hauru (**94 portes** ; ≈5 h le 25/11 ; certaines entraînent de petits modèles,
docs/methode/portes.md:15:La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
--- count portes ---
94
--- test count ---
7516:/// POURQUOI UN ESSAI PLUTÔT QU'UN TEST UNITAIRES. Les tests du module montrent que
8774:mod tests_niveaux {
8795:mod tests_flux {
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '280,380p' REPRISE.md", "description": "Read REPRISE tail"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"49\\|46 vertes\\|1 h 40\\|138 tests\\|28/10\" REPRISE.md | head -20 && echo \"--- lines 30-55 ---\" && sed -n '30,55p' REPRISE.md", "description": "Locate stale numbers in REPRISE"}`

  ```
--- lines 30-55 ---
2. **Lire** `en-cours` (« Session en cours » + « Ce qui reste »), puis **un** document de tâche.
3. **Déléguer** 2 à 4 sous-agents sur les actions indépendantes ; le principal garde l'état, la roadmap, les commits.
4. **Intégrer** : vérifier, mettre à jour `en-cours` (une ligne/résultat + prochaine action), la roadmap, committer.
5. **Si la limite tombe** : écrire `en-cours` + ce fichier, committer, puis `update_goal resume`.
6. **Goal en pause** : ouvrir la session qui le porte, demander « reprends le goal » ; l'agent fait `get_goal` puis `update_goal resume`. Si la pause vient de la limite, `edit max_goal_rounds=1000` avant.

Un sous-agent ne touche **jamais** `en-cours`, `roadmap` ou `AGENTS` ; il rend un **diff d'état** que le principal applique.

## 2. Ce qui doit être vert

| quoi | commande | attendu |
|---|---|---|
| tests | `cd drave-core && cargo test --release` | zéro échec ; le compte est dans la sortie |
| le calcul (non-régression) | `tools/porte-flux.sh` | cinq modes verts, ~2 min |
| toutes les portes | `tools/toutes-les-portes.sh` | toutes tournent ; les rouges sont **celles de `docs/pilotage/references-non-regression.md`** ; la passe dure **des
… [1029 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && stat -c '%y %s %n' REPRISE.md docs/pilotage/en-cours.md README.md && echo \"---status---\" && git status --short && echo \"---diff REPRISE---\" && git diff --stat REPRISE.md", "description": "Check mtimes and git status for concurren … [9 caractères tronqués]`

  ```
2026-11-25 21:46:23.575302243 -0500 13623 REPRISE.md
2026-11-25 21:35:32.151600422 -0500 11915 docs/pilotage/en-cours.md
2026-11-25 16:04:14.587351137 -0500 22538 README.md
---status---
 M REPRISE.md
 M docs/methode/contexte.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
---diff REPRISE---
 REPRISE.md | 21 ++++++++++++++-------
 1 file changed, 14 insertions(+), 7 deletions(-)
  ```

### 🤖 Assistant

⏵ Identification de la frontière du backlog et de la première action non bloquée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"frontière\\|disponible\\|A6.2\\|J4\\|N4\\|R4.4\" docs/pilotage/backlog/dependances.md | head -40 && echo \"=== head ===\" && sed -n '1,50p' docs/pilotage/backlog/dependances.md", "description": "Inspect backlog dependency f … [9 caractères tronqués]`

  ```
6:> inversées, frontière) et **dessiné** dans
34:la frontière encadrée en vert et les **sources de blocage** nommées en bas. Elle se régénère par
48:- **La frontière fait 4 items** : le « jamais en attente » n'est pas une file d'un seul élément.
68:| **A6.2** | libre | A6 (acquis) | **pas** « aucun MoE local » : le MoE existe (Qwen3-30B-A3B Q4, 18 Go) ; le blocage est la **résidence mono-GPU 16 Go**, relevé le 06/11 | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
89:| **N4** | partiel | — | N2 (plafond) | N5 | [N4-usage-sft.md](N4-usage-sft.md) |
90:| **N5** | sans fiche | N2 (dure), N4 (dure) | — | — | — |
108:| **R31** | spécifiée | R01 (dure), R03 (dure), R21 (dure) | N4 (plafond) | R32, R51, R52 | [R31-restitution-sft.md](R31-restitution-sft.md) |
141:6. **Sept dépendances manquantes.** `R11` prend en entrée les frontières de section de `R01` sans
151:`mesurée`). `N4` est à la fois « partiel » et « non bloqué » ; `B12.10` aussi. La disponibilité se
154:## 5. La frontière : ce qui est réellement non bloqué
162:| **A2.6** | partiel | `A2` mesuré ; `A6.2` est un plafond, pas une arête ; tête **refusée par décision**, `placement.rs` a **8 tests** | experts et placement dans la règle
… [3932 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' docs/pilotage/backlog/index.md", "description": "Read backlog index"}`

  ```
# Le backlog des fonctionnalités — index

> **Ce que ce dossier est.** Une **fiche par fonctionnalité** à documenter et à implémenter : le programme
> **R (le lecteur)** et les lignes ouvertes des programmes A, B et N. Une fiche n'est **pas** un résultat :
> elle porte le besoin, le contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse. Le
> résultat, quand il existe, vit dans `reports/`.
>
> **La roadmap** est [`../roadmap.md`](../roadmap.md) ; l'**analyse** qui a ouvert le programme R est
> [`../../theorie/lecture-rapide.md`](../../theorie/lecture-rapide.md) ; l'**état courant** est
> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **37 fiches** : 20 pour R, 17 pour les lignes
> ouvertes A/B/N ; le **graphe** des dépendances est dans [`dependances.md`](dependances.md).

## Comment utiliser une fiche

1. **Lire le besoin et le contrat** — c'est ce qui dit si la fonctionnalité est prête à être codée.
2. **Vérifier la porte et les contrôles négatifs** — sans eux, la fonctionnalité n'est pas mesurable.
3. **Écrire la fiche de résultat dans `reports/`** quand la mesure existe, puis mettre à jour la fiche et la
… [4039 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '145,215p' docs/pilotage/backlog/dependances.md", "description": "Read dependency frontier section in detail"}`

  ```
7. **Une priorité inversée.** `R06` (P1) dépendait de `R22` (P2) : l'urgent attendait le moins
   urgent. `R06` passe **P2** — il est la troisième des trois têtes, derrière le store et derrière
   `R04`/`R05`, qui ne demandent que le banc.

Et un défaut de méthode, qui n'est pas dans le graphe : **le statut mélange deux axes** —
l'avancement de la fiche (`spécifiée`, `prête`, `en cours`) et l'état de la mesure (`partiel`,
`mesurée`). `N4` est à la fois « partiel » et « non bloqué » ; `B12.10` aussi. La disponibilité se
**calcule** (c'est ce que fait l'outil), elle ne se déclare pas dans un champ à deux sens.

## 5. La frontière : ce qui est réellement non bloqué

**Quatre items** — c'est la file « jamais en attente » réelle. Une ligne **mesurée**, **bloquée**
ou dont une dépendance dure n'est pas levée n'y figure pas ; les lignes `bloquée` (B10.3 par le
négatif de B10.2bis, R44 par l'OCR) en sont exclues par leur statut.

| item | état | pourquoi c'est libre | la prochaine action |
|---|---|---|---|
| **A2.6** | partiel | `A2` mesuré ; `A6.2` est un plafond, pas une arête ; tête **refusée par décision**, `placement.rs` a **8 tests** | experts et placement dans la règle `choisir` |

… [3763 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '55,75p' docs/pilotage/backlog/dependances.md", "description": "Read A6.2 row context in dependency table"}`

  ```
table recopiée à la main diverge au premier ajout. « Acquis » = la ligne est mesurée ou close, elle
ne demande aucun travail ; « sans fiche » = une ligne ouverte de la roadmap qui n'a pas encore de
contrat, donc pas de porte ni de contrôle négatif.

### A — le moteur

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **A2.6** | partiel | A2 (acquis) | — | — | [A2.6-ordonnanceur.md](A2.6-ordonnanceur.md) |
| **A3.2** | mesurée | A3 (acquis) | — | A3.3 | [A3.2-granularite.md](A3.2-granularite.md) |
| **A3.3** | mesurée | A3.2 (dure) | — | — | [A3.3-seuil.md](A3.3-seuil.md) |
| **A3.4** | bloquée | A3 (acquis) | bloqué : le compte et le runtime Colab | — | [A3.4-colab.md](A3.4-colab.md) |
| **A5.4** | bloquée | A5 (acquis) | bloqué : la carte Stratix V | — | [A5.4-fpga.md](A5.4-fpga.md) |
| **A6.2** | libre | A6 (acquis) | **pas** « aucun MoE local » : le MoE existe (Qwen3-30B-A3B Q4, 18 Go) ; le blocage est la **résidence mono-GPU 16 Go**, relevé le 06/11 | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
| **A8.0** | mesurée | A8 (acquis) | — | A8.3 | [A8.0-portes-ppl.md](A8.0-portes-ppl.md) |
| **A8.3** | mesurée | A8.0 (dure) | — 
… [168 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/verifie_backlog.py 2>&1 | tail -20 ; echo \"[exit=${PIPESTATUS[0]}]\" ; echo \"--- en-cours check ---\" ; python3 tools/verifie_en_cours.py 2>&1 | tail -8 ; echo \"[exit=${PIPESTATUS[0]}]\"", "description": "Run backlog … [31 caractères tronqués]`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A2.6, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
[exit=0]
--- en-cours check ---
  en-cours · 1599 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
[exit=0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' docs/pilotage/backlog/A6.2-moe-local.md", "description": "Read A6.2 backlog sheet status"}`

  ```
# A6.2 — Routage MoE appris (MoE local)

> **Statut** : bloquée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A6 · **Bloqué par** : aucun MoE local dans 16 Go de VRAM
> **Ligne de roadmap** : A6.2 · **Fiche de résultat attendue** : rapport-a62-moe.md (à créer dans `reports/`)
> **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
> **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).

## Le besoin

Aucun MoE local ne tient dans 16 Go de VRAM ; le routage appris reste donc non mesuré.

## L'état

A6.1 et A6.3 ont rendu leurs négatifs ; A6.2 bloqué par le matériel.

## La porte

Qualité égale, coût de routage ÷10, sur un MoE qui tient.

## Contrôles négatifs

- routage aléatoire ; routage dense ; même budget

## Prochaine action

Dès qu'un MoE tient, mesurer le routage ; sinon, garder la ligne bloquée et prendre la suivante.

## Voir aussi

- [Programme A](../roadmap.md#programme-a--le-moteur-la-drave-les-flux)
- [Manques, M1](../../pilotage/manques.m
… [2 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"4 items\\|frontière (3)\\|3 à la frontière\\|Quatre items\" docs/pilotage/backlog/dependances.md docs/pilotage/en-cours.md README.md docs/pilotage/roadmap.md | head", "description": "Find frontier count statements"}`

  ```
docs/pilotage/backlog/dependances.md:48:- **La frontière fait 4 items** : le « jamais en attente » n'est pas une file d'un seul élément.
docs/pilotage/backlog/dependances.md:156:**Quatre items** — c'est la file « jamais en attente » réelle. Une ligne **mesurée**, **bloquée**
docs/pilotage/en-cours.md:84:| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | 1 ligne sans fiche | `verifie_backlog.py` |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,20p' docs/pilotage/backlog/A2.6-ordonnanceur.md && echo \"=== N4 ===\" && sed -n '1,20p' docs/pilotage/backlog/N4-usage-sft.md && echo \"=== backlog A/N rows ===\" && sed -n '80,100p' docs/pilotage/backlog/index.md", "descr … [44 caractères tronqués]`

  ```
# A2.6 — Ordonnanceur : experts et tête

> **Statut** : partiel · **Priorité** : P2 · **Programme** : A · **Dépend de** : A2
> **Ligne de roadmap** : A2.6 · **Fiche de résultat** :
> [`placement-kv-8k`](../../../reports/rapport-placement-kv-8k.md).
> **Résumé** : chaque opérateur là où son flux coûte le moins cher — et **seulement** là où
> la qualité le permet.

## Le besoin

Le placement n'est pas un choix de confort : un opérateur mal placé paie le flux à chaque
passe. La règle doit dire, pour un opérateur, **où il tient** et **ce qu'il coûte** — et
refuser une place qui coûte la qualité. Aujourd'hui la règle existe pour le KV ; les experts
et la tête ne sont pas encore ordonnancés.

## L'état

**Partiel** — `drave-core/src/placement.rs` porte les **bandes mesurées**, `cout`,
`classement`, `kv_en_vram` et la règle générale `choisir` : le moins cher **où ça tient**.
Le **KV l'applique** : à 8 k, **×1,93 / ×5,8** ([fiche](../../../reports/rapport-placement-kv-8k.md)).
=== N4 ===
# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiche
… [2715 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des hooks Git et du garde-fou d'état avant commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"hooksPath=$(git config core.hooksPath)\" && ls -l .git/hooks/pre-commit 2>/dev/null || echo \"pas de .git/hooks/pre-commit\" ; echo \"--- tools/installe_hooks.sh ---\" && sed -n '1,40p' tools/installe_hooks.sh 2>/dev/null ; ec … [112 caractères tronqués]`

  ```
hooksPath=
-rwxr-xr-x. 1 stephane stephane 1470 31 oct 12:55 .git/hooks/pre-commit
--- tools/installe_hooks.sh ---
#!/bin/sh
# installe_hooks.sh — installe le hook pre-commit versionné (état + journal).
#
# Le hook est dans tools/hooks/pre-commit, pas seulement dans .git/hooks : il est
# ainsi versionné, relu en revue, et réinstallable. À lancer après un clone.
set -u
cd "$(dirname "$0")/.."
install -m 0755 tools/hooks/pre-commit .git/hooks/pre-commit \
    || { echo "  ❌ hook NON installé (voir l'erreur ci-dessus)"; exit 1; }
[ -x .git/hooks/pre-commit ] || { echo "  ❌ .git/hooks/pre-commit absent ou non exécutable"; exit 1; }
echo "  hook installé : .git/hooks/pre-commit (état + journal)"
--- hooks dir ---
pre-commit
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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"installe_hooks\\|hooks/pre-commit\\|hook pre-commit\\|hook `pre-commit`\" README.md AGENTS.md REPRISE.md docs/produit/demarrage.md docs/methode/*.md | head -20 ; echo \"--- hook content ---\" ; sed -n '1,60p' tools/hooks/p … [66 caractères tronqués]`

  ```
AGENTS.md:51:    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
docs/methode/continuite.md:89:| **écriture** | toute session écrit `en-cours`, **une à la fois** ; aucun fait (`reports/`, roadmap, backlog) ne se commite sans sa ligne (hook `pre-commit`) |
docs/methode/continuite.md:139:`revue_documentation.py` ; le hook refuse un fait sans `en-cours`.
--- hook content ---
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
    echo "     git add docs/pilotage/
… [737 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^## \\|^### \" docs/produit/README.md | head -50 && echo \"--- commands ---\" && grep -n \"drave rejouer\\|drave restituer\\|drave generer\" docs/produit/README.md | head -20", "description": "Inspect product notice structu … [4 caractères tronqués]`

  ```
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
957:### 8.3 Combien ça coûte ?
966:### 8.4 Qu'est-ce que `--tagger` change ?
977:### 8.5 Quel est le format de sortie, et est-il stable ?
989:### 8.6 Que veut dire « attachement », et à
… [614 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,45p' docs/produit/README.md && echo \"--- links to demarrage ---\" && grep -rn \"produit/demarrage\\|demarrage.md\" README.md docs/README.md AGENTS.md docs/theorie/parcours.md docs/produit/README.md | head", "description":  … [39 caractères tronqués]`

  ```
# Le premier produit — analyser un texte avec Drave

> **Ce que ce document est.** La notice d'usage du **premier produit** de Drave : le bloc
> linguistique, utilisable **aujourd'hui**, sur un CPU, sans modèle et sans réseau. Il dit à qui
> il s'adresse, ce qu'il fait, comment l'exécuter, ce qu'il ne fait pas, ce qu'il coûte et ce
> qu'il garantit.
>
> **Vérifié le 2026-11-15** sur la branche `s/v7`. Le point d'entrée `tools/drave.py` est
> **livré** (version **0.1.0**) : `analyser`, `evaluer`, `rejouer`, `restituer` et `--version`
> existent, et la
> porte produit est verte. Le **tagger POS par API** est livré **en option** (`--tagger`,
> § 3.7) : clé et réseau pour qui le demande, **heuristique hors ligne par défaut**. Le
> **prototype `--tagger auto`** (complété le **2026-11-15**, § 3.7) choisit l'API si une clé
> existe, l'heuristique sinon, **sans changer le code de sortie** ; il ne change pas le défaut.
> Le format
> est **version 2** (`schema: "drave.annotation"`,
> `version: 2`) : le schéma v2 ajoute `meta.partition` et `meta.alternative`, et la **version 1
> reste lue** ([`tools/schemas/`](../../tools/schemas/)). Les sorties du § 3.1, du § 3.4 et du
> § 3.5 ont été relanc
… [2106 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final des budgets documentaires et des codes de sortie annoncés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/drave.py analyser \"\" >/tmp/out.txt 2>/tmp/err.txt; echo \"[exit=$?]\"; echo \"stdout:\"; cat /tmp/out.txt; echo \"stderr:\"; cat /tmp/err.txt", "description": "Test empty-text refusal code"}`

  ```
[exit=3]
stdout:
stderr:
drave: refus d'analyse : vide (le texte doit contenir au moins une lettre ou un chiffre)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 120 python3 tools/taille_documents.py 2>&1 | tail -25 ; echo \"[exit=${PIPESTATUS[0]}]\"", "description": "Run document budget check"}`

  ```
mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5789    399   T1   9000  docs/pilotage/roadmap.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3499    335   T1   3500  README.md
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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"A6.2\\|A2.6\\|N3\" docs/pilotage/backlog/index.md | head -10 && echo \"---\" && grep -n \"A6.2\\|A2.6\" docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/A2.6-ordonnanceur.md | head -8 && echo \"--- en-cours exa … [201 caractères tronqués]`

  ```
86:| A6.2 | [Routage MoE appris](A6.2-moe-local.md) | bloquée | P3 | A6 | A6.2 |
89:| A2.6 | [Ordonnanceur : experts et tête](A2.6-ordonnanceur.md) | partiel | P2 | A2 | A2.6 |
90:| N3 | [Opérations natives en production](N3-operations-natives.md) | mesurée | P2 | N1 | N3 |
---
docs/pilotage/backlog/A6.2-moe-local.md:1:# A6.2 — Routage MoE appris (MoE local)
docs/pilotage/backlog/A6.2-moe-local.md:4:> **Ligne de roadmap** : A6.2 · **Fiche de résultat attendue** : rapport-a62-moe.md (à créer dans `reports/`)
docs/pilotage/backlog/A6.2-moe-local.md:14:A6.1 et A6.3 ont rendu leurs négatifs ; A6.2 bloqué par le matériel.
docs/pilotage/backlog/A2.6-ordonnanceur.md:1:# A2.6 — Ordonnanceur : experts et tête
docs/pilotage/backlog/A2.6-ordonnanceur.md:4:> **Ligne de roadmap** : A2.6 · **Fiche de résultat** :
--- en-cours exact ---
| chantier | frontière (graphe) | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A5 · les listes** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go) | **la nuit du 24-25** (le pas à 3 graines, deux tailles) ; **le flux A6.2** |
| **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit in
… [3672 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi des deux contradictions majeures au parent avant le rapport final

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "Audit docs Drave (en cours) — 2 contradictions à trancher avant de conclure, constatées vers 21:45 :\n\n1) Statut A6.2 contradictoire. Roadmap.md:50 et en-cours.md:79 le donnent « libre » / prochaine action « le flux » ; mais backlog/i … [966 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Lecture du registre de portes pour vérifier le verdict 91/3

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -d work/portes-* 2>/dev/null | tail -3 && echo \"--- registre ---\" && f=$(ls -d work/portes-* 2>/dev/null | tail -1)/registre.txt; echo \"$f\"; test -f \"$f\" && awk '$2 != 0' \"$f\" && echo \"lignes=$(wc -l < \"$f\")\"", "descri … [45 caractères tronqués]`

  ```
work/portes-j12-1107-12h58
work/portes-n3-cloture
work/portes-w5
--- registre ---
work/portes-w5/registre.txt
porte-greffe 124 600
porte-homeostasie 124 600
porte-indice 124 600
porte-melange 1 146
porte-profondeur-routee 124 600
porte-sessions 1 0
porte-vision 124 600
--- 78 vertes, 7 rouges ---
lignes=86
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"--- registres ---\" && find work -maxdepth 3 -name registre.txt -printf '%TY-%Tm-%Td %TH:%TM %p\\n' 2>/dev/null | sort | tail -10 && echo \"--- portes dirs recent ---\" && ls -ldt work/*/ 2>/dev/null | head -8 && echo \"--- 11 … [112 caractères tronqués]`

  ```
--- registres ---
2026-11-24 22:22 work/portes-1124-22h22/registre.txt
2026-11-25 06:58 work/portes-1125-05h00/registre.txt
2026-11-25 10:21 work/portes-1125-10h21/registre.txt
2026-11-25 11:31 work/portes-1125-11h31/registre.txt
2026-11-25 12:07 work/portes-1125-12h07/registre.txt
2026-11-25 13:32 work/portes/docs-audit-1125/registre.txt
2026-11-25 13:34 work/portes/docs-audit-1125b/registre.txt
2026-11-25 16:06 work/portes/docs-comprehension-1125/registre.txt
2026-11-25 16:07 work/portes/docs-comprehension-1125c/registre.txt
2026-11-25 21:36 work/portes/docs-recontrole-1125/registre.txt
--- portes dirs recent ---
drwxr-xr-x. 1 stephane stephane  1234 25 nov 21:35 work/portes/
drwxr-xr-x. 1 stephane stephane   212 25 nov 12:07 work/portes-1125-12h07/
drwxr-xr-x. 1 stephane stephane   212 25 nov 11:31 work/portes-1125-11h31/
drwxr-xr-x. 1 stephane stephane    86 25 nov 11:25 work/nord/
drwxr-xr-x. 1 stephane stephane   212 25 nov 10:21 work/portes-1125-10h21/
drwxr-xr-x. 1 stephane stephane    88 25 nov 10:18 work/spikegpt/
drwxr-xr-x. 1 stephane stephane  2896 25 nov 07:15 work/listes/
drwxr-xr-x. 1 stephane stephane  3774 25 nov 06:48 work/portes-1125-05h00/
--- 1125? ---
drwxr-x
… [65 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && f=work/portes-1125-05h00/registre.txt; echo \"$f : $(wc -l < \"$f\") lignes\"; awk '$2 != 0' \"$f\"; echo \"--- 91/3? ---\"; awk '$2==0{v++} $2!=0{r++} END{print \"vertes=\"v, \"rouges=\"r}' \"$f\"", "description": "Read cited regist … [12 caractères tronqués]`

  ```
work/portes-1125-05h00/registre.txt : 95 lignes
porte-indice 1 876
porte-melange 1 110
porte-sessions 1 0
--- 91 vertes, 3 rouges ---
--- 91/3? ---
vertes=91 rouges=4
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"commit\\|message\\|majuscule\\|git add\" docs/methode/organisation-du-depot.md | head -20 && echo \"---\" && grep -rn \"git add\\|message de commit\\|phrase-titre\" docs/methode/*.md AGENTS.md | head -20", "description": "C … [39 caractères tronqués]`

  ```
89:> Date réelle : AAAA-MM-JJ HH:MM HAE (source : commit <hash>)
101:| `journal/AAAA-MM-JJ/README.md` | l'**index du jour** : les thèmes, tous les commits, les sessions, le **récit écrit à la main** (bloc « notes », préservé) |
102:| `journal/AAAA-MM-JJ/<thème>.md` | les **commits du jour de ce thème**, les titres de tour de session qui s'y rattachent, les mesures touchées |
110:**C'est automatisé** (`tools/journal_auto.py`, appelé par le `pre-commit`) : les commits du jour
137:HAE**, en 77 commits. Toute date d'un document doit pouvoir être **retrouvée dans git** ; sinon
143:travail au lieu d'être lues. Corrigé en prenant l'heure du **commit** qui a écrit chaque document
---
docs/methode/continuite.md:105:`porte-etat.sh` compare les commits. Git : `git status`, `git add` explicite, jamais `-A`/`commit -a`,
docs/methode/resultats.md:4:> résultats, ou un message de commit.
docs/methode/resultats.md:32:Le message de commit suit la convention du dépôt : **une phrase-titre en majuscules** qui porte le chiffre et le
AGENTS.md:51:    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
  ```

### 🤖 Assistant

**Audit d'embarquement — Drave** (constaté le 25/11 vers 21:45 ; `REPRISE.md` et `docs/methode/contexte.md` étaient en cours d'édition par une autre session : revérifier les lignes avant correction).

**Q1 — Le projet.** Drave est une vision de l'IA centrée sur les **flots de données** : les activations sont des faits regroupés en listes valuées poussées vers leurs lecteurs, pour un coût proportionnel à l'activité, un modèle décomposable, répartissable et rejouable. Le dépôt porte cette recherche (programmes A moteur, B intelligence, N natif, R lecteur) **et** un produit utilisable : le bloc linguistique `drave` (langue, POS, syntagmes, attachement, pragmatique ; hors ligne CPU, JSON v2 déterministe ; 612 phrases, POS 86,25 %, F1 79,02 %, attachement 99,58 %).

**Q2 — Commandes minimales.** Le CLI `drave` n'était pas installé sur ce clone ; j'ai utilisé le chemin historique, prévu par `demarrage.md` §2 :
```bash
python3 tools/drave.py analyser "Le chat dort."   # OK
python3 tools/drave.py evaluer                    # OK, 86,25 / 79,02 / 99,58
python3 tools/drave.py rejouer "Le chat dort."    # OK, rejeu identique
python3 tools/revue_documentation.py              # OK
bash tools/porte-tableaux.sh                      # OK
python3 tools/verifie_en_cours.py                 # OK (1 599 mots)
```
Installation documentée : `python3 -m venv .venv && source .venv/bin/activate && python3 -m pip install -e .` puis `drave --version`. Passe complète : `bash tools/toutes-les-portes.sh` (~5 h ; registre `work/portes-1125-05h00/registre.txt`, 91/3). Je ne l'ai pas lancée ; j'ai vérifié le registre.

**Q3 — État et chantiers actifs.** Source unique : `docs/pilotage/en-cours.md` (25/11 13:15). Deux sessions actives : **Coût** (`a977…`, coût DSH/professeur, règle 12) et **Listes** (`1fb7…`, A5/A6, Huffman, `liste-h`). Chantiers actifs : A6.2/A5, N2 + palier 1, B13 + J4, R0.7/tagger, Panini, L pragmatique, D livres. La roadmap ordonne : A6.2 le flux, N palier 1, B13, J4, S/L/D. La colonne « bloquant (ressource) » (`en-cours.md:77-84`) mélange chiffres et blocages : elle ne dit pas clairement ce qui est bloqué.

**Q4 — Première tâche.** **N4 — consigne courte**, sous-tâche « construire le jeu tenu à l'écart + le harnais d'évaluation » avant le SFT. C'est le seul item de la frontière calculée qui ne soit ni clos ni déjà dans une session active ; aucune arête dure ; la porte est écrite (≥ 80 % de consignes courtes non vues tenues, refus explicite, pas de fuite) ; l'échec connu est une mémorisation (24/24 vus, 0/4 tenus), donc commencer par la mesure est borné et utile. A6.2 est le n°1 de la roadmap, mais son statut est contradictoire (F1).

**Q5 — Workflow exact.** (1) Lire `AGENTS.md` + `en-cours` + un doc de tâche ; choisir une ligne non bloquée. (2) Mesurer ; fiche + JSON dans `reports/` (chiffre, dispositif, contrôle négatif, falsifiants) ; récit dans `journal/AAAA-MM-JJ/` ; ligne dans `en-cours` (chiffre + lien + prochaine action) ; ligne de roadmap marquée. (3) Portes : `bash tools/toutes-les-portes.sh` ; lire `$JOURNAUX/registre.txt` par `awk '$2 != 0'` (jamais les marqueurs ni un tube) ; seules rouges admises = `references-non-regression.md`. Puis revue doc, `porte-tableaux`, `taille_documents`, `verifie_en_cours`, `verifie_journal`, `verifier_schemas`. (4) `git add` explicite (jamais `-A`/`-a`), titre en majuscules avec chiffre + verdict, corps = dispositif + contrôles ; un commit par résultat ; pas d'amend sur le commit d'autrui. Le hook `pre-commit` (état + journal) s'installe par `bash tools/installe_hooks.sh` — non documenté au démarrage (F4). (5) Sous-agent : jamais `en-cours`/`roadmap`/`AGENTS` ; rendre un diff d'état.

**Q6 — Règles à ne pas violer.** Quatre dossiers (`docs/` = état/concepts, `reports/` = mesures, `journal/` = récit, `data/` = corpus) ; un résultat sans contrôle négatif n'est pas un résultat ; verdict des portes par le registre, rouges tolérées seulement ; revue doc + tableaux avant clôture ; SVG uniquement, pas d'ASCII art ; un seul écrivain de `en-cours`, sous-agents hors état/roadmap/AGENTS, `git add` explicite ; ne jamais rester en attente (ligne suivante) ; Panini/Nipada, miroir entrée/sortie, GPU Drave prioritaire, fenêtres tarifaires DeepSeek.

**Friction.**
- **F1 (c) — contradictoire, bloquant pour le choix de tâche.** `roadmap.md:50` et `en-cours.md:79` donnent A6.2 « libre » / prochaine action « le flux » ; mais `backlog/index.md:86` le donne « bloquée P3 » et `backlog/A6.2-moe-local.md:3` dit « Statut : bloquée … Bloqué par : aucun MoE local dans 16 Go ». Correction : un seul statut, aligné sur la roadmap (ou retirer A6.2 des prochaines actions).
- **F2 (c) — contradictoire, ralentit.** `dependances.md:48` et `:156` annoncent « 4 items » (A2.6, N2, N3, N4) ; `python3 tools/verifie_backlog.py` sort « frontière (3) : A2.6, N2, N4 » et `en-cours.md:84` dit « 3 à la frontière ». A2.6 est pourtant « clos » (`en-cours.md:54`, `roadmap.md:50`) et N3 « mesurée » (`index.md:90`). Correction : supprimer la liste manuelle §5 et pointer la sortie de l'outil.
- **F3 (b) — présente mais trop tard, ralentit.** `demarrage.md:83-92` montre `rôle=objet`, `syntagme=0.35` ; l'exécution réelle donne `rôle=agent`, `→ chat`, `0.55`. `:109-113` montre F1 81,88 / attachement 88,70 ; le dépôt de dev donne F1 79,02 / 99,58 (README:36-40). La note `:58-62` l'explique, mais **avant** les blocs. Correction : étiqueter chaque bloc « clone sans sous-module » et ajouter la sortie du dépôt de dev.
- **F4 (a) — absente, ralentit.** `continuite.md:89` et `:139` affirment que le hook refuse un fait sans ligne d'état, mais aucun point d'entrée ne dit `bash tools/installe_hooks.sh` ; un clone neuf n'a pas le hook. Correction : ajouter cette commande après le clone dans `demarrage.md` (ou `REPRISE.md` §1).
- **F5 (b) — présente mais dispersée, ralentit.** `README.md:290` propose six parcours de **lecture** (aucun « contributeur ») ; le chemin première contribution est éclaté entre `AGENTS.md`, `resultats.md`, `portes.md` et `continuite.md`. Correction : un encadré « première contribution » de 6 lignes dans `README.md` § « Par où commencer ».

**Note : 7/10 « prêt à contribuer ».** Le produit se lance, les vérifications documentaires passent, l'état est sérieux ; la couche d'orientation vers une première tâche n'est pas fiable (statuts contradictoires, quickstart daté, garde-fou non installé).

**Les 3 corrections les plus rentables :**
1. Trancher A6.2 et régénérer la frontière depuis `verifie_backlog.py` (F1+F2) : c'est ce qui débloque Q4.
2. Encadré « première contribution » : venv, 4 commandes, `revue_documentation`, `porte-tableaux`, `installe_hooks`, liens vers `resultats.md` et `continuite.md` (F4+F5).
3. Rejouer `demarrage.md` sur HEAD et séparer explicitement sorties « clone public » / « dépôt de dev » (F3).

