# Session DSH — relecture

- identifiant : `dd47f605-b2bc-4ea9-aa8c-c2ce44989180`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 21:32:36
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL UTILISATEUR (aucune connaissance préalable de Drave). Un premier test à froid avait relevé 8 frictions dans la documentation ; elle a été corrigée depuis. Ta mission : **re-vérifier uniquement ces 8 points**, en 5 à 10 minutes, sans relire tout le dépôt, sans modifier aucun fichier. Répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet.

Méthode : lis d'abord `docs/pilotage/roadmap.md` § « Lire les identifiants », puis `docs/README.md` (encadré « Nouveau ? »), `docs/theorie/parcours.md` (Profil 6), `docs/pilotage/en-cours.md` (3 premières lignes + « Ce qui reste »), le glossaire (`docs/theorie/glossaire/entrees/chantier.md`, et les notes « Ne pas confondre » / « Deux sens » dans `docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md` et `10-le-pont-linguistico-semantique-le-vocabu.md`), `README.md` (section « Essayez »), `docs/theorie/carte.md`. Pour chaque point, cite le fichier et une citation courte.

Les 8 points à trancher :
1. **J4 / « or de rôles »** : le premier rapport disait qu'il était employé sans définition. Est-il défini maintenant (quoi, où) ?
2. **DSH** : le premier rapport disait qu'il n'était jamais développé. Est-il développé maintenant ?
3. **« palier 1 »** : le premier rapport le trouvait défini trop tard (`natif-plan.md`) et ambigu dans `en-cours.md` (« plafonne à 7,03-7,05 »). Est-il défini tôt, avec son critère, et la ligne d'`en-cours` est-elle claire (métrique) ?
4. **`liste-h`** : le premier rapport le trouvait défini trop tard. Est-il défini tôt maintenant ?
5. **`A6.2`, `B13`, `R0.7`** : le premier rapport disait qu'il n'y avait pas de légende « x.y = sous-item ». Y a-t-il une légende claire ?
6. **Version du schéma** : le README racine disait `version: 1`, la notice produit disait v2. Que dit le README maintenant, et est-ce cohérent avec la sortie réelle de `python3 tools/drave.py analyser "Le chat dort." --json` ?
7. **Densité d'`en-cours.md`** : le premier rapport parlait d'un mur de chiffres et de sigles sans légende. Y a-t-il une aide à la lecture (même courte) ? Est-elle suffisante pour un nouveau lecteur, ou seulement un renvoi ?
8. **Homonymes** : `A/B` (programmes vs écart), `porte` (décision vs script), `frontière` (compromis vs graphe). Les deux sens sont-ils maintenant distingués, et où ?

Rends un tableau : point | corrigé / partiel / non | preuve (fichier + citation courte) | ce qui manque encore. Termine par :
- une note globale sur 10 de la compréhension d'un nouveau lecteur **avant** (d'après la liste ci-dessus) et **après** ;
- les 2 points qui restent les plus fragiles ;
- 3 améliorations minimales, classées par impact, si tu devais continuer.
Sois concis (600 mots max), en français, et ne modifie aucun fichier.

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

⏵ Lecture ciblée des 6 documents indiqués, sans modifier aucun fichier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l docs/pilotage/roadmap.md docs/README.md docs/theorie/parcours.md docs/pilotage/en-cours.md docs/theorie/glossaire/entrees/chantier.md docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md docs/theorie/glossaire/10-le-pont- … [119 caractères tronqués]`

  ```
398 docs/pilotage/roadmap.md
   113 docs/README.md
   115 docs/theorie/parcours.md
   112 docs/pilotage/en-cours.md
    11 docs/theorie/glossaire/entrees/chantier.md
   233 docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
   518 docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
   334 README.md
    79 docs/theorie/carte.md
  1913 total
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"identifiants\" -i docs/pilotage/roadmap.md | head -20", "description": "Locate identifiers section in roadmap"}`

  ```
26:### Lire les identifiants (nouveau lecteur)
33:| **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur 0,71, adjudication à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
  ```

### 🤖 Assistant

⏵ Lecture de la section « Lire les identifiants » et du README docs

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "offset": 1, "limit": 70}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md"}`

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
… [7967 caractères tronqués]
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

### 🤖 Assistant

⏵ Lecture du parcours Profil 6, d'en-cours et du glossaire

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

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
… [11044 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du glossaire (chantier, homonymes) et recherche de la section « Essayez »

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/chantier.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/chantier.md</path>
<type>file</type>
<content>
1: <!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
2: # Chantier
3: 
4: > **TL;DR — Chantier.** Une **ligne de travail** suivie par la roadmap. C'est un **programme** (**A** le moteur, **B** l'intelligence, **N** le natif, **R** le lecteur) ou une **ligne rattachée** (**S** les structures, **L** le bloc langue, **D** les données).
5: >
6: > **Ce que c'est, en clair.** Définition complète dans la famille.
7: >
8: > **Famille :** [1. Le projet, ses noms, sa méthode](../01-le-projet-ses-noms-sa-methode.md) · **Index :** [toutes les entrées](../README.md)
9: > · **Définition complète :** [la famille](../01-le-projet-ses-noms-sa-methode.md)
10: >
11: > **Références externes :** voir [les sources citées](../09-sources-externes-citees.md)

(End of file - total 11 lines)
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Ne pas confondre\\|Deux sens\\|homonym\\|A/B\\|porte\\|frontière\" docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md | head -60", "description": … [43 caractères tronqués]`

  ```
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:9:**A/B (écart A/B)** — Comparaison de deux exécutions ne différant que par un
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:11:chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi »
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:15:**Ne pas confondre** : dans la `docs/pilotage/roadmap.md`, **A** et **B** désignent les
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:16:**programmes** (moteur, intelligence) ; l'**écart A/B** est la méthode de comparaison définie ici.
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:41:Un chantier porte un identifiant (`A6.2`, `B13`), un **état** (✅ mesuré, 🔬 en cours, ⏳ à faire,
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:62:fermer un sprint « vert » : `cargo test --release` passe, les portes de
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:67:listes », et en français la drave, ces billots confiés à la rivière. Le mot porte
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:96:l'autre, et **elle ne porte pas le sens** à elle seule. **Ne jamais** l'employer pour la représentation sémantique
docs/
… [3635 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Essayez\\|version\" README.md | head -30", "description": "Locate Essayez section and version in root README"}`

  ```
17:## Essayez — le premier produit
30:**format est versionné** (`schema: "drave.annotation"`, `version: 2`, schéma publié dans
194:versionné. Les détails : [`docs/produit/README.md`](docs/produit/README.md).
227:au hasard en anglais (5,8 %) ; un **pont** (une grille de conversion apprise) le remonte à 100 %
276:| les **corpus** | [`data/`](data/) (non versionné) |
  ```

### 🤖 Assistant

⏵ Vérification des homonymes, de la carte et exécution réelle du schéma JSON

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/README.md", "limit": 60, "offset": 10}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md", "limit": 60, "offset": 1}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/carte.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/README.md</path>
<type>file</type>
<content>
10: modèle ; le modèle devient **décomposable**, **répartissable** sur du matériel divers, et **observable** — on peut le
11: tracer, le rejouer, le comparer.
12: 
13: *« Stream of logs » : le flux des listes. Et « la drave » — ces billots qu'on confiait à la rivière au printemps,
14: qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que fait le moteur : il ne lit pas des matrices, il
15: conduit un flux.*
16: 
17: ## Essayez — le premier produit
18: 
19: Le bloc linguistique s'utilise **aujourd'hui**, hors ligne, sur un CPU, sans modèle ni réseau :
20: 
21: ```bash
22: python3 tools/drave.py analyser "Le chat de la voisine qui dort sur le toit se réveille."
23: python3 tools/drave.py analyser "The cat that sleeps on the roof is black." --langue en --json
24: python3 tools/drave.py evaluer        # la mesure sur le gold (POS, F1, attachement)
25: python3 tools/drave.py rejouer "Le chat dort."   # vérifie le déterminisme (sha256)
26: ```
27: 
28: Sortie : une **annotation** — langue, classes de mots, syntagmes avec rôle et **cible
29: d'attachement**, acte de parole — avec 
… [2840 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md</path>
<type>file</type>
<content>
1: # 1. Le projet, ses noms, sa méthode
2: 
3: > **Famille 1 du glossaire** (12 familles). Index : [le glossaire](../glossaire.md).
4: 
5: ---
6: 
7: ## 1. Le projet, ses noms, sa méthode
8: 
9: **A/B (écart A/B)** — Comparaison de deux exécutions ne différant que par un
10: réglage, sur le même texte et les mêmes jetons. Le dépôt en fait la règle quand un
11: chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi »
12: (`docs/plan-gpu-topk.md:99`). **Où** : `--attn-topk` contre sans top-k,
13: `docs/implantation/contexte-long.md:557-567`.
14: 
15: **Ne pas confondre** : dans la `docs/pilotage/roadmap.md`, **A** et **B** désignent les
16: **programmes** (moteur, intelligence) ; l'**écart A/B** est la méthode de comparaison définie ici.
17: 
18: **Banc (bench)** — Dispositif de mesure isolé qui fait tourner une seule partie du
19: moteur sur des données choisies, pour que la bonne réponse soit connue d'avance.
20: Le dépôt en a plusieurs : `--banc-kv`, `--banc-mla`, `--banc-topk`, `--banc-vision`,
21: `--gpu-banc` (`drave-c
… [2797 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/carte.md</path>
<type>file</type>
<content>
1: # La carte de [Drave](../theorie/glossaire/entrees/drave.md) — l'index des sujets
2: 
3: > **Le hub des sujets.** Un lien, **un fichier**. Les autres portes : [la vision](vision.md) ·
4: > [l'état](../pilotage/en-cours.md) · [la roadmap](../pilotage/roadmap.md) · [l'inventaire](../README.md) · [les résultats](../../reports/README.md) ·
5: > [le journal](../../journal/README.md) · [l'archive](../archive/README.md).
6: 
7: ## Où l'on va, où l'on en est
8: 
9: | | |
10: |---|---|
11: | [la vision](vision.md) — le bus d'événements, les blocs, l'hybridation, ce qu'elle refuse | |
12: | [la RSN à trois niveaux](rsn-3-niveaux.md) — le noyau, les faits, les affirmations | [le rapport](../../reports/rapport-rsn.md) |
13: | [l'interface de la RSN](rsn-interface.md) — cinq verbes, six paradigmes, la substitution | [les comparables](../../reports/rapport-rsn-comparables.md) |
14: | [la mission](../methode/mission.md) — les deux programmes, l'ordre des priorités | |
15: | [l'état](../pilotage/en-cours.md) — ce qui est en cours, les chiffres qui comptent, les questions | |
16: | [la 
… [8590 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des définitions « frontière »/« porte » et de la sortie JSON réelle

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md", "limit": 30, "offset": 120}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md", "limit": 22, "offset": 495}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md</path>
<type>file</type>
<content>
120: (`tools/compare_logits.py --porte`, branché dans `tools/portes.sh`) : corrélation des
121: logits **par position** ≥ 0,95 au minimum et ≥ 0,98 en moyenne, top-1 identique
122: ≥ 85 %, perplexité à moins de 10 % — ce dernier critère **seulement au-delà de 64
123: prédictions**, parce que sur une fenêtre de 4 jetons le même moteur diverge de 25 %
124: et sur 63 prédictions de 6,4 % (mesuré sur V4-Flash,
125: `docs/plan-deepseek41-complet.md:385-430`). **La perplexité seule n'est pas
126: l'instrument** : sur une fenêtre courte elle amplifie le chaos au lieu de mesurer la
127: fidélité.
128: 
129: **Porte (de décision)** — Un chiffre, mesuré sur cette machine, qui décide de
130: continuer ou d'abandonner une branche ; « une porte non franchie arrête la
131: branche — pas de poursuite par inertie » (`docs/programme-recherche.md:134-135`,
132: `:210`). Exemples : *Porte A* (une variante bat le modèle de base de ≥1 % de
133: perplexité), *Porte C* (apprendre un fait à l'inférence sans oubli catastrophique).
134: 
135: **Deux sens.** La *
… [1182 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md</path>
<type>file</type>
<content>
495: > **2,145** chez le professeur — un facteur **3,4**. C'est un défaut réel, mais
496: > l'amplifier ne rétablit pas l'ordre contenu/langue (§60).
497: 
498: > **Frontière** *(trade-off frontier)* — l'ensemble des compromis atteignables entre deux
499: > quantités qu'on ne peut pas maximiser ensemble. Ici : **fidélité contre rapport
500: > contenu/langue**. Mesurée : à rapport 6,96 la fidélité tombe à 0,43 ; pour amener
501: > `P_cont` à la magnitude du professeur elle tombe à **0,24** (§69.3).
502: >
503: > **Deux sens.** La **frontière d'un compromis** (ici) et la **frontière du graphe** :
504: > les items disponibles du backlog, c'est-à-dire la première ligne non close
505: > (`docs/pilotage/backlog/dependances.md`).
506: 
507: > **Caractéristiques emboîtées** *(nested features)* — comparer des jeux de
508: > caractéristiques dont l'un contient l'autre, pour attribuer un effet à la partie
509: > ajoutée. C'est ainsi qu'on a montré que **l'axe de langue vient de l'entrée** et non du
510: > réservoir : l'entrée seule a un
… [484 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 120 python3 tools/drave.py analyser \"Le chat dort.\" --json 2>&1 | head -40; echo \"---EXIT:$?\"", "description": "Run analyser JSON and inspect schema version"}`

  ```
{
 "schema": "drave.annotation",
 "version": 2,
 "texte": "Le chat dort.",
 "langue": "fr",
 "script": "Latn",
 "source": "heuristique",
 "refus": "",
 "etiquettes": [
  {
   "niveau": "graphème",
   "type": "lettres",
   "valeur": "Le",
   "debut": 0,
   "fin": 2,
   "source": "heuristique",
   "confiance": 0.99,
   "candidats": [],
   "langue": "fr",
   "script": "Latn",
   "meta": {}
  },
  {
   "niveau": "mot",
   "type": "mot",
   "valeur": "Le",
   "debut": 0,
   "fin": 2,
   "source": "heuristique",
   "confiance": 0.98,
   "candidats": [],
   "langue": "fr",
   "script": "Latn",
   "meta": {}
  },
  {
   "niveau": "pos",
   "type": "DET",
   "valeur": "Le",
   "debut": 0,
---EXIT:0
  ```

### 🤖 Assistant

⏵ Recherche des définitions de « or de rôles », DSH et du statut de B13

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"or de rôles\" --include=*.md . | head -20; echo \"=== DSH ===\"; grep -rn \"DeepSeek Harness\" --include=*.md docs AGENTS.md README.md | head -10", "description": "Search or-de-roles and DSH definitions"}`

  ```
./reports/rapport-restitution-v2.md:102:Il n'existe pas d'or de rôles pour les 46 textes de la v0 : le gold S (`gold-analyseur.json`)
./reports/rapport-restitution-v2.md:307:2. **Un or de rôles plus large** : annoter les seconds cadres et les rôles hors cadre, puis
./reports/rapport-restitution-v3.md:397:1. **J4 — l'or de rôles** : annoter les seconds cadres et les rôles hors cadre, plusieurs
./reports/INDEX.md:280:| [rapport-j4-seconds-cadres.md](rapport-j4-seconds-cadres.md) | J4 — les seconds cadres : un second annotateur ne confirme pas l'or de rôles (F1 0,71), et certains désaccords sont les erreurs de l'or |
./reports/INDEX.md:475:| [rapport-or-roles-protocole.md](rapport-or-roles-protocole.md) | J4 — L'or de rôles : sept champs, deux codeurs, 144 rôles S, un or permuté |
./reports/rapport-semaine-2.md:170:n'annote que `agent`, `prédicat` et `lieu` : la prochaine mesure est **J4 — l'or de rôles**
./reports/rapport-semaine-2.md:198:| **D5** | la restitution v3 est **opt-in** (`--roles-v3`) ; la v2 reste le défaut ; **J4 — l'or de rôles** suit | W5 : 20/46 ; gold S 144/144 ; permutation 0/18 | ✅ appliquée (W5) |
./reports/rapport-semaine-2.md:202:elle ne migre **pas** la page `
… [2036 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"B13\" --include=*.md docs/pilotage/roadmap.md docs/pilotage/natif-plan.md docs/theorie/carte.md | head -20; echo \"=== produit version ===\"; grep -n \"version\" docs/produit/README.md | head -10; echo \"=== schema files = … [105 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:32:| **A6.2, B13, R0.7** | `programme + chantier` : A6.2 = le sous-item 2 du chantier A6 ; B13 = le moteur de pensée ; R0.7 = la couche linguistique (phase 0, item 7) |
docs/pilotage/roadmap.md:38:| **porte** | un script qui vérifie une affirmation et sort en erreur. Sauf « 183/183 » ou « porte B13 » : les **tâches internes du moteur de pensée**, pas les **portes du dépôt** |
docs/pilotage/roadmap.md:51:| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5** bloquée (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; le **décodeur** est levé (32,5 ; JW 26,7) mais le `z` ne porte que 1,5–2,6 points ; **B13** : **183/183 portes** (T0–T178 ; T132/T133 2/5), gold neuronal POS **0,9415**, cascade **0,6130/0,7574/1,0**, gold réel 432 **0,9065/0,4598/0,5633/0,9954** ([en-cours](en-cours.md)) | **B13** : le **gold B13** et la politique DRVM/native ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or de rôles) |
docs/pilotage/roadmap.md:75:3. **B — B13** : le **gold B13** et la **politique DRVM/native** ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or
docs/pilotage/roa
… [2040 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Dernière vérification : entrée de glossaire pour « or » et cohérence B13

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"^\\*\\*Or\\|or (gold\\|gold standard\\|Gold\\b\" --include=*.md docs/theorie/glossaire* docs/theorie/glossaire/ | head -10; echo \"=== palier 1 defs ===\"; grep -rn \"palier 1\" --include=*.md docs/pilotage/roadmap.md docs … [105 caractères tronqués]`

  ```
=== palier 1 defs ===
docs/pilotage/roadmap.md:35:| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
docs/pilotage/roadmap.md:52:| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle | 🔬 N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2 clôturée** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (consigne courte **24/24 vus, 0/4 tenus**) ; **N5 gelé** | **le palier 1** (corpus épinglé, run à époques égales) ; **`liste-h` dans DRVM** ; la **porte propre (0,29)** |
docs/pilotage/roadmap.md:73:2. **N — le palier 1** : le **corpus épinglé**, le run à époques égales ; **`liste-h` dans DRVM** ; la **porte
docs/pilotage/roadmap.md:199:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **clôturée** : la **fenêtre 1 024** est la recette (**2,4759 / 2,4373**, sous 2,5 ; porte propre **2,7856**) ; **production N2.ac** (mélange 1 Go, 20
… [1442 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Synthèse des 8 points vérifiés, sans modification de fichier

| # | point | verdict | preuve (fichier + citation) | ce qui manque encore |
|---|---|---|---|---|
| 1 | J4 / or de rôles | corrigé | `docs/pilotage/roadmap.md:33` : « J4 \| l'**or de rôles** (semaine 2) : la **référence annotée des rôles**, second annotateur 0,71, adjudication à faire » | « or » glosé seulement par « référence annotée » (aucune entrée glossaire) ; 0,71 sans métrique (F1) ; « adjudication » non défini |
| 2 | DSH | corrigé | `roadmap.md:39` : « DSH \| l'**agent** (**DeepSeek Harness**) ; le professeur et Copilot sont les deux autres usages » ; `AGENTS.md` r. 12 : « DSH (l'agent) est un **client API**, au plein tarif » | « Harness » reste opaque ; la distinction des coûts n'est pas dans le chemin de lecture Profil 6 |
| 3 | palier 1 | partiel | `roadmap.md:35` (tôt, avec critère) : « 100–150 M, 3–6 Go ; le critère est le **banc** […], **pas la PPL** ». `en-cours.md:53` : « le palier 1 **plafonne** à 7,03-7,05 de **PPL wikitext2** » | Métrique nommée, mais « plafonne » inverse le sens (PPL bas = mieux) et le chiffre contredit le « pas la PPL » |
| 4 | `liste-h` | corrigé | `roadmap.md:36` : « le format d'un **tenseur** rangé en **listes d'adresses** (hubs + queue Huffman) et valeurs quantifiées » | — |
| 5 | A6.2 / B13 / R0.7 | partiel | `roadmap.md:32` : « `programme + chantier` : A6.2 = le **sous-item 2** du chantier A6 ; B13 = le moteur de pensée ; R0.7 = la couche linguistique (**phase 0, item 7**) » | Règle générale « x.y = sous-item y » jamais énoncée ; R0.7 change de découpage (phase/item) ; **B13 = « moteur de pensée »** (roadmap) vs **« chaîne sémantique »** (`docs/theorie/carte.md:61`) |
| 6 | version du schéma | corrigé | `README.md:30` : « `schema: "drave.annotation"`, `version: 2` » ; exécution réelle : `"version": 2` (ex. 0) ; cohérent avec `docs/produit/README.md:16-17` et `tools/schemas/drave-annotation-v2.json` | — |
| 7 | densité d'`en-cours` | partiel | `en-cours.md:7` : « **Comment lire.** Identifiants […] : roadmap § « Lire les identifiants » » ; table « Les chiffres de l'état » avec colonne « contrôle » | C'est un **renvoi**, pas une aide : aucun sigle local (GV, F1, T0–T178, DRVM, `auto`) ; il faut sortir du document |
| 8 | homonymes | corrigé | `glossaire/01:15-16` : « **Ne pas confondre** : […] **A** et **B** désignent les **programmes** » ; `01:135-137` : « **Deux sens.** La **porte de décision** […] la **porte du dépôt** » ; `glossaire/10:503-505` : « **Deux sens.** La **frontière d'un compromis** […] la **frontière du graphe** » | Les trois notes sont dispersées (2 fichiers + `roadmap.md:37-38`) ; aucun renvoi depuis `en-cours` |

**Notes.** *Avant* (reconstitué d'après les 8 frictions) : **4/10** — jargon non développé, identifiants définis trop tard, version contradictoire. *Après* : **8/10** — la table des identifiants fait le gros du travail ; restent deux pièges de lecture.

**Les 2 plus fragiles** : (a) **palier 1 /`en-cours`:53** — le seul endroit qui contredit sa propre définition ; (b) **légende x.y + B13** — même sigle, deux noms (`roadmap` vs `carte.md`), et deux sens du point.

**3 améliorations minimales, par impact** :
1. Réécrire `en-cours.md:53` : « butte à **7,03–7,05 de PPL wikitext2** (suivi ; le critère reste le banc) ».
2. Trancher le nom de **B13** (« le moteur de pensée ») dans `carte.md:61`, et ajouter à `roadmap.md:32` la règle « `x.y` = sous-item y du chantier x ; R0.7 = item 7 de la phase R0 ».
3. Ajouter 6 lignes de sigles en tête d'`en-cours` (PPL, F1, GV, T0–T178, DRVM, `auto`), plutôt qu'un renvoi sec.

Aucun fichier modifié ; lecture et une seule exécution (`drave.py analyser`) en lecture seule.

