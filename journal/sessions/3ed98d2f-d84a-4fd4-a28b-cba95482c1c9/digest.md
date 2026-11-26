# Session DSH — relecture

- identifiant : `3ed98d2f-d84a-4fd4-a28b-cba95482c1c9`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 15:56:53
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL UTILISATEUR qui découvre le dépôt Drave (répertoire de travail : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Tu n'as AUCUNE connaissance préalable du projet, de son jargon, de ses chantiers. Tu ne dois PAS utiliser tes connaissances générales sur les LLM pour combler les trous : si un terme n'est pas défini dans la documentation, tu le signales comme un bloquant.

Protocole strict :
1. Commence par lire `README.md` à la racine, puis suis les liens que tu juges utiles. Tu peux lire `docs/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`, le glossaire (`docs/theorie/glossaire.md` et ses fiches), `docs/theorie/vision.md`, `docs/theorie/parcours.md`, `docs/produit/demarrage.md`. Tu peux aussi lire `AGENTS.md`. Ne lis PAS le code source ni les rapports de `reports/` (sauf si un document d'entrée t'y envoie explicitement pour comprendre un terme).
2. Budget : environ 15 à 20 minutes de lecture, pas plus. Note ton parcours (fichiers lus, dans l'ordre).
3. Réponds ensuite à ces questions, en citant le fichier et la section où tu as trouvé la réponse (ou en disant « introuvable ») :
   Q1. Qu'est-ce que Drave, en 3 phrases ?
   Q2. Quels sont les chantiers actifs aujourd'hui ? Que signifient A, B, N, R, S, L, D ?
   Q3. Que signifient concrètement A6.2, B13, J4, R0.7, « le palier 1 », « liste-h », « porte », « frontière » ?
   Q4. Où en est le projet : qu'est-ce qui est mesuré, qu'est-ce qui est bloqué, quelle est la prochaine action ?
   Q5. Quelle est la différence entre `docs/`, `reports/` et `journal/` ?
   Q6. Par où un nouveau contributeur commencerait-il pour faire quelque chose d'utile ?
   Q7. Quels sont les 3 chiffres ou résultats les plus importants à retenir, et que signifient-ils ?
4. Termine par un rapport de friction : les 8 principaux endroits où tu as été perdu, avec le fichier et si possible la ligne, et une suggestion concrète et minimale pour chaque (ajouter une définition, un lien, une ligne de légende, etc.). Distingue clairement : (a) ce qui manque, (b) ce qui est présent mais trop tard, (c) ce qui est présent mais trop dense/jargonneux.
5. Ne modifie AUCUN fichier. Rends ton rapport en français, structuré, concis (800 mots max), avec des citations courtes.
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

⏵ Lecture du README racine pour démarrer le parcours

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/README.md"}`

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
… [22416 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la carte documentaire et de l'état courant

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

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
7: > **Chargement facultatif.** Lire [`AGENTS.md`](../AGENTS.md), puis le document de la tâche. L'**état courant** est
8: > [`pilotage/en-cours.md`](pilotage/en-cours.md) ; la **roadmap** est [`pilotage/roadmap.md`](pilotage/roadmap.md).
9: 
10: ## Méthode — comment on travaille
11: 
12: | document | pour quoi |
13: |---|---|
14: | [`methode/mission.md`](methode/mission.md) | la vision, les deux programmes, l'ordre des priorités |
15: | [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | échantillonnage déterministe des fenêtres (van der Corput) |
16: | [`methode/resultats.md`](methode/resultats.md) | ce qu'un résultat doit porter : chiffre, contrôle, commit, fiche |
17: | [`methode/rangement.md`](methode/rangement.md) | les 
… [9877 caractères tronqués]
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
6: 
7: ## Sessions en cours
8: 
9: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
10: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
11: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
12: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
13: >
14: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
15: 
16: ### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*
17: 
18: - **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
19: - **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de 
… [10851 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la roadmap et du glossaire

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md"}`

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
… [38229 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md</path>
<type>file</type>
<content>
1: # Glossaire raisonné de Drave
2: 
3: Ce document explique **tout le vocabulaire** employé dans `docs/` et `reports/`, pour quelqu'un qui ne
4: connaît ni les grands modèles de langage, ni le matériel, ni le vocabulaire de la
5: mesure de performance. Il se lit seul : chaque notion est définie sur place, et
6: chaque définition renvoie au fichier du dépôt qui l'emploie.
7: 
8: ---
9: 
10: ## Mode d'emploi
11: 
12: **Ce que contient une entrée.** Chaque entrée suit le même patron :
13: 
14: > **Terme** *(forme développée française ; forme anglaise)* — définition en une à
15: > trois phrases, sans prérequis. La définition dit **où** le moteur s'en sert
16: > (fichier, outil ou drapeau du dépôt, avec un numéro de ligne quand il aide) et,
17: > quand une source externe stable existe, la référence **Réf.** (article,
18: > spécification, documentation officielle).
19: 
20: **Conventions de lecture.**
21: 
22: - `chemin:ligne` renvoie à un fichier **du dépôt**, à la ligne indiquée. Exemple :
23:   `docs/theorie/vision.md:34`.
24: - Les liens externes pointent vers des artic
… [8064 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des fiches de glossaire pour le jargon (A/B/N/R, palier, porte)

- **bash** `{"command": "ls docs/theorie/glossaire/entrees/ | head -80; echo \"---\"; ls docs/theorie/glossaire/entrees/ | wc -l", "description": "Liste des fiches du glossaire"}`

  ```
a-b.md
accumulateur.md
aer.md
aiguillage.md
alm.md
amplification-chaotique.md
analyse-discriminante-lineaire.md
apport-propre.md
ast.md
attention-creuse.md
attention.md
attrition.md
auc.md
avx2-avx-512-simd.md
banc-degenere-un-banc-qui-passe-ne-prouve-pas-qu-il-mesure.md
banc-de-lecture-rapide.md
banc-externe.md
banc.md
bande-passante.md
batchnorm.md
biais.md
binaire-drave-crate-drave-core.md
bitnet-b1-58.md
blake2b.md
bloc-de-quantification-echelle-par-bloc.md
boite-noire.md
boxing.md
bpe.md
b-poids.md
cache-compresse-partage.md
calcul-par-reservoir.md
caracteristiques-emboitees.md
caracteristiques.md
cas.md
catalogue.md
cdc.md
cegep.md
charge-flux-chargeflux.md
chrf.md
closed-book.md
coefficient-de-determination.md
coherence-des-documents.md
colab-notebook-tunnel.md
complement-de-schur.md
compression-de-contexte.md
concept-commun.md
constante-de-temps.md
contamination.md
contexte.md
contrat-d-activation.md
contrat.md
contribution.md
controle-negatif.md
controleur-de-lecture.md
corps.md
corpus-aligne.md
corpus.md
corpus-non-aligne.md
correlation-de-pearson.md
correlation-de-spearman.md
correlation-difference-symetrique-accord-top-1.md
correlation-partielle.md
couche-0.md
couche-ci
… [365 caractères tronqués]
  ```

- **grep** `{"pattern": "palier|liste-h|frontière|porte", "path": "docs/theorie/glossaire/entrees", "include": "*.md"}`

  ```
Found 41 matches

docs/theorie/glossaire/entrees/charge-flux-chargeflux.md
Line 4: > **TL;DR — Charge · Flux · ChargeFlux.** Structures internes du protocole : `ChargeFlux::Dense(Vec<f32>)` porte un vecteur, `ChargeFlux::Liste(...)` une liste quantifiée, `ChargeFlux::Lot(Vec<f32>)` un lot d'états aplati. `plat()` rend le vecteur plat d'un lot ; `en_dense()` panique nommément sur un lot, pour qu'on n'appelle pas la mauvaise conversion (`drave-core/src/main.rs`, `docs/plan-prefill-reparti.md:116-126`).

docs/theorie/glossaire/entrees/caracteristiques.md
Line 4: > **TL;DR — Caractéristiques.** Les colonnes de la matrice sur laquelle porte la régression. Ici : les états du réservoir, et éventuellement l'entrée du professeur.

docs/theorie/glossaire/entrees/cache-compresse-partage.md
Line 4: > **TL;DR — Cache compressé partagé (kvsourcelayerids).** Dans V4.1, seules quelques couches (**2, 8, 14, 20**) portent un compresseur et publient les clés compressées ; les couches suivantes (3..7, 9..13, 15..19, 21..39) **lisent les mêmes clés** au lieu de calculer les leurs. Un compresseur calculé couche par couche donnerait d'autres clés — un résultat faux qui ne casse rien.

docs/theorie/glossa
… [13129 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fiches A/B, frontière, porte et des entrées nommées

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/a-b.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/frontiere.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/porte.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/a-b.md</path>
<type>file</type>
<content>
1: <!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
2: # A/B (écart A/B)
3: 
4: > **TL;DR — A/B (écart A/B).** Comparaison de deux exécutions ne différant que par un réglage, sur le même texte et les mêmes jetons. Le dépôt en fait la règle quand un chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi » (`docs/plan-gpu-topk.md:99`).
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


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/frontiere.md</path>
<type>file</type>
<content>
1: <!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
2: # Frontière
3: 
4: > **TL;DR — Frontière.** L'ensemble des compromis atteignables entre deux quantités qu'on ne peut pas maximiser ensemble. Ici : **fidélité contre rapport contenu/langue**.
5: >
6: > **Ce que c'est, en clair.** Définition complète dans la famille.
7: >
8: > **Famille :** [10. Le pont linguistico-sémantique — le vocabulaire de l'émulation](../10-le-pont-linguistico-semantique-le-vocabu.md) · **Index :** [toutes les entrées](../README.md)
9: > · **Définition complète :** [la famille](../10-le-pont-linguistico-semantique-le-vocabu.md)
10: >
11: > **Références externes :** voir [les sources citées](../09-sources-externes-citees.md)

(End of file - total 11 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/porte.md</path>
<type>file</type>
<content>
1: <!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
2: # Porte (de décision)
3: 
4: > **TL;DR — Porte (de décision).** Un chiffre, mesuré sur cette machine, qui décide de continuer ou d'abandonner une branche ; « une porte non franchie arrête la branche — pas de poursuite par inertie » (`docs/programme-recherche.md:134-135`, `:210`). Exemples : *Porte A* (une variante bat le modèle de base de ≥1 % de perplexité), *Porte C* (apprendre un fait à l'inférence sans oubli catastrophique).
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

- **grep** `{"pattern": "palier 1|palier", "include": "*.md", "path": "docs"}`

  ```
Found 22 matches

docs/pilotage/en-cours.md
Line 26: - **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la décision `auto`.
Line 39: - **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
Line 51: - **N — l'entraînement et les corpus** (18-21/11) : 73 M **4,6792 → 3,0098** ; **150 M** v1 **2,844** / v2 **3,038** ; **nuit** : le palier 1 plafonne à **7,03-7,05** ; **rejeu des fenêtres** ; [nuit](../../reports/rapport-nuit-palier1-110k.md), [rejeu](../../reports/rapport-rejeu-des-fenetres.md), [sélection](../../reports/rapport-selection-contenu.md).
Line 78: | **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le corpus épinglé) ; B10.3 bloqué |

docs/pilotage/roadmap.md
Line 32: | **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle | 🔬 N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2 clôturée** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (consigne courte **24/24 vus, 0/4 tenu
… [2486 caractères tronqués]
  ```

- **grep** `{"pattern": "liste-h|liste h|listes Huffman", "include": "*.md", "path": "docs"}`

  ```
Found 16 matches

docs/README.md
Line 76: | [`implantation/format-clusters.md`](implantation/format-clusters.md) · [`implantation/format-liste-h.md`](implantation/format-liste-h.md) | le modèle éclaté en clusters · le format des listes Huffman |

docs/pilotage/en-cours.md
Line 37: - **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
Line 40: - **Prochaine action** : **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits.
Line 54: - **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+0,21/+0,12** (2,8/11/34 M) ; GPU ×1,3, bus ÷2,7 — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes
… [2170 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du plan natif (paliers) et de la spécification liste-h

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md", "limit": 100}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-liste-h.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md</path>
<type>file</type>
<content>
1: # Le plan du natif — de 34 M (collages) à un modèle qui écrit
2: 
3: > **Ce que ce document est.** Le **plan de travail** du modèle natif : les paliers, leur coût, leur
4: > critère de sortie, l'ordre des chantiers. Il part du diagnostic du 16/11
5: > ([`rapport-natif-exploitable.md`](../../reports/rapport-natif-exploitable.md)) : le 34 M
6: > **modélise** (PPL 2,40) mais **ne compose pas** (le banc de génération). Il ne promet pas de
7: > dates : il nomme les **critères** et les **dépendances**.
8: 
9: ## 1. Le diagnostic, en une ligne
10: 
11: **La plomberie est faite** (entraînement, génération, service HTTP/Rust, DRVM, distillation, SFT) ;
12: **la qualité manque** — et elle se paie en **échelle + données + alignement**, pas en jours.
13: 
14: ## 2. Les paliers
15: 
16: | palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
17: |---|---|---|---|---|---|
18: | **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
19: | **1 — le pas suivant** | **100–150 M** |
… [6004 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-liste-h.md</path>
<type>file</type>
<content>
1: # Le payload `liste-h` (v1) — spécification
2: 
3: > **Ce que ce document est.** La **spécification** du payload `liste-h` : le format qui range un
4: > tenseur en **listes d'adresses** (préfixe partagé + queue entropique) et en **valeurs quantifiées**.
5: > Il vit dans un [DRVM](../theorie/glossaire/entrees/drvm.md) (champ `quant` du tenseur).
6: > **Chargement :** T1 — lire ce résumé et la section utile. Code de référence :
7: > [`tools/codec_listes.py`](../../tools/codec_listes.py) (`encoder_matrice` / `decoder_matrice`).
8: > Chiffres et choix : [`reports/rapport-drvm-listes.md`](../../reports/rapport-drvm-listes.md).
9: 
10: Le payload porte, dans cet ordre : un **préfixe partagé** (les *hubs*, adresses présentes dans
11: **toutes** les listes), la **queue** de chaque liste en écarts triés codés par Huffman canonique, et
12: les **valeurs** en int8, int4 ou ternaire avec une échelle f32 par liste.
13: 
14: ## 1. Le tenseur dans le manifeste
15: 
16: | champ | valeur |
17: |---|---|
18: | `name` | le nom du tenseur (identique à l'export f32) |
19: | `d
… [2380 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la vision, des parcours et recherche de « J4 »

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md</path>
<type>file</type>
<content>
1: # [Drave](../theorie/glossaire/entrees/drave.md) — la vision
2: 
3: > *« Stream of logs »* : le flux des listes. Et, en français d'ici, **la drave** — ces billots qu'on confiait à la
4: > rivière au printemps, qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que [fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md) ce moteur : il ne lit
5: > pas des matrices, il conduit un flux.
6: 
7: Ce document dit **ce que le projet cherche**, et ce qu'il refuse. Les chiffres, les protocoles et les comptes rendus
8: vivent dans [`reports/`](../../reports/) ; l'[état](../theorie/glossaire/entrees/etat.md) courant dans [`en-cours.md`](../pilotage/en-cours.md) ; le plan dans
9: [`roadmap.md`](../pilotage/roadmap.md). Ici : ce qui reste vrai quand les chiffres changent.
10: 
11: ## La raison d'être
12: 
13: **Drave est un bus d'événements pour l'IA.** Les activations d'un réseau sont des **faits** — « le [neurone](../theorie/glossaire/entrees/neurone.md) 2 539 de
14: la [couche](../theorie/glossaire/entrees/couche.md) 23 a valu 27,8 » —, regroupés en **listes 
… [10323 caractères tronqués]
  ```

- **grep** `{"include": "*.md", "path": "docs", "pattern": "\\bJ4\\b"}`

  ```
Found 20 matches

docs/pilotage/en-cours.md
Line 26: - **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la décision `auto`.
Line 39: - **Ce que font les autres** : N (le palier 1) ; A (A2.6) ; R0.7 (J4).
Line 80: | **R — le lecteur** | **R0.7** | **R0.7 — tagger 612 0,9575 ; réel 452 0,9500 ; W2 402 0,9643, H50 0,8607 ; W3 défaut hors ligne ; Y1 `auto` | **J4 — l'or de rôles** ; Panini (les 26 signatures) |
Line 90: **R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
Line 103: - **Pensée** : l'**absence** est-elle annotable ? → le **v0 suivant** tranche ; la v3 sépare les cinq rôles (**18/18**) mais le gold v2 reste à **20/46** ; J4 suit.

docs/pilotage/roadmap.md
Line 31: | **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5** bloquée (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; le **décodeur** est levé (32,5 ; JW 26,7) mais le `z` ne porte que 1,5–2,6 points ; **B13** : **183/183 portes** (T0–T178 ; T132/T133 2/5), gold neuronal POS **0,9415**, cascade **0,6130/0,
… [3189 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des parcours de lecture et du démarrage produit

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/demarrage.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md</path>
<type>file</type>
<content>
1: # Les parcours de lecture — cinq profils, cinq chemins, un seul corpus
2: 
3: > **Ce que ce document est.** Le **guidon** de la documentation : cinq **profils de lecteurs**, et
4: > pour chacun un **chemin court** qui couvre la théorie dont il a besoin — sans lire les 38 documents
5: > de théorie ni les 335 fiches du glossaire. Un document de théorie n'appartient qu'à **un** parcours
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
16: **La règle de non-redondance.** Un fait vit **une fois** ; les autres documents le **citent** 
… [5645 caractères tronqués]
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

⏵ Vérification des sigles DSH, PPL et « or » dans le glossaire

- **bash** `{"command": "ls docs/theorie/glossaire/entrees/ | grep -Ei 'dsh|ppl|perplex|gold|or-|pas-|palier|drvm|j[0-9]' ; echo \"---\"; grep -rniE '\\bDSH\\b' docs/theorie/glossaire/ | head -5; echo \"---\"; grep -rniE '^# .*(perplex|PPL)' docs/theorie/glossaire/entrees/ | head -5", "description": "Chercher f … [22 caractères tronqués]`

  ```
banc-degenere-un-banc-qui-passe-ne-prouve-pas-qu-il-mesure.md
drvm.md
perplexite.md
poppler.md
profilage-par-neurone-ppl-profil.md
---
---
docs/theorie/glossaire/entrees/perplexite.md:2:# Perplexité (PPL)
docs/theorie/glossaire/entrees/profilage-par-neurone-ppl-profil.md:2:# Profilage par neurone · --ppl-profil
docs/theorie/glossaire/entrees/poppler.md:2:# Poppler (pdftotext, pdftoppm, pdfinfo)
  ```

- **bash** `{"command": "grep -rn \"schema.*version\\|version.*1\\b\" docs/produit/README.md | head -10; echo \"---\"; sed -n '20,40p' docs/produit/README.md", "description": "Vérifier version du schéma produit"}`

  ```
9:> **livré** (version **0.1.0**) : `analyser`, `evaluer`, `rejouer`, `restituer` et `--version`
17:> `version: 2`) : le schéma v2 ajoute `meta.partition` et `meta.alternative`, et la **version 1
50:| **développeur NLP** | un JSON déterministe, des spans, une confiance, des candidats | le format est **versionné** (schéma v2) ; v1 reste lue (§ 7) |
365:**La rétro-compatibilité v1.** Les **huit champs obligatoires** de la racine (`schema`, `version`,
377:`tools/verifier_schema_produit.py` lit `version` et choisit le schéma ; il compile les deux une
382:python3 tools/verifier_schema_produit.py --json          # 5 cas v2 + 1 cas v1, versions_lues [1, 2]
386:Au 14/11 : **6 cas, 0 échec**, `versions_lues: [1, 2]`, `v1_lue: true`, `v2_refuse_v1: true`,
388:française ramenée à `version: 1` et privée de `meta.partition`/`meta.alternative`. Le détail de la
428:(`refus: "vide"`, `schema: "drave.annotation"`, `version: 2`, `etiquettes: []`) et sort avec le
792:| **format versionné** | `schema: "drave.annotation"`, `version: 2` ; v1 reste lue | `tools/schemas/` ; `python3 tools/verifier_schema_produit.py --gold 20` |
---
> **06/11**, et l'`evaluer` du § 3.3 a été relancé le **16/11** (gold viva
… [1204 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/theorie/glossaire/entrees/ | grep -Ei 'gold|etalon|reference|or-' ; echo \"---\"; grep -rniE '\\bor de rôles\\b|\\bgold\\b' docs/theorie/glossaire/ | head -8", "description": "Chercher définitions gold/or"}`

  ```
reference-independante.md
---
docs/theorie/glossaire/entrees/span.md:4:> **TL;DR — Span.** Intervalle de texte délimité par deux offsets. Un **span gold** est l'intervalle de référence qui contient la réponse attendue ; il sert à mesurer l'exactitude et la **citation**.
docs/theorie/glossaire/index.json:2354:      "resume": "Intervalle de texte délimité par deux offsets. Un **span gold** est l'intervalle de référence qui contient la réponse attendue ; il sert à mesurer l'exactitude et la **citation**."
docs/theorie/glossaire/12-la-lecture-le-document-et-ses-mesures.md:39:**Span** *(span gold)* — Intervalle de texte délimité par deux offsets. Un **span gold** est l'intervalle
  ```

- **bash** `{"command": "grep -rniE '\\bDSH\\b' docs/ README.md | head -10; echo \"---définition?\"; grep -rniE 'DSH.*(DeepSeek|agent)|DeepSeek Harness' docs/ README.md | head -10", "description": "Chercher une définition de DSH"}`

  ```
docs/archive/roadmap-detail-2026-10-29.md:19:- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
docs/methode/continuite.md:3:> **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
docs/methode/continuite.md:9:## 1. Les cycles DSH
docs/methode/ressources.md:58:- **Deux usages de l'API, deux coûts** : **DSH (l'agent)** est lui aussi un client DeepSeek —
docs/methode/ressources.md:99:**dédié en priorité basse** : un run lourd le **préempte** (`serve.sh stop`) et DSH retombe sur l'API. Le serveur désigné
docs/methode/chantier-autonome.md:3:> **La question.** Peut-on laisser l'agent travailler **plusieurs jours** sans surveillance ? DSH
docs/methode/chantier-autonome.md:6:> **La réponse courte.** DSH fournit l'**agent** (les rounds, la session reprenable, la compaction,
docs/methode/chantier-autonome.md:11:## 1. Ce que DSH donne — et ce qui manque
docs/methode/chantier-autonome.md:13:| DSH fournit | conséquence |
docs/methode/chantier-autonome.md:32:**Le fait décisif, mesuré** : `dsh --profile headless` **exige** `DEEPSEEK_API_KEY` ; sans elle,
---définition?
docs/methode/continuite.md:3:> **Objet.
… [1653 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport et envoi au parent

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "RAPPORT — Lecture de Drave par un nouvel utilisateur (aucun fichier modifié ; reports/ et code source non lus).\n\nParcours (~18 min) : README.md → docs/README.md → docs/pilotage/en-cours.md → docs/pilotage/roadmap.md → docs/theorie/gl … [5230 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Livraison du rapport final

# Rapport — lecture de Drave par un nouvel utilisateur

**Parcours (~18 min)** : `README.md` → `docs/README.md` → `docs/pilotage/en-cours.md` → `docs/pilotage/roadmap.md` → `docs/theorie/glossaire.md` (+ fiches `porte`, `frontiere`, `a-b`) → `docs/pilotage/natif-plan.md` → `docs/implantation/format-liste-h.md` → `docs/theorie/vision.md` → `docs/theorie/parcours.md` → `docs/produit/demarrage.md`. `AGENTS.md` fourni en contexte. Aucun fichier de `reports/` ni code source lu ; aucun fichier modifié.

**Q1.** Drave est une vision de l'IA centrée sur les flots de données : les activations sont des faits en listes valuées poussées vers leurs lecteurs, donc le coût suit l'activité, pas la taille du modèle (`README.md` §« Le cœur » ; `vision.md` §« La raison d'être »). Le but : un modèle observable, décomposable, répartissable et rejouable, pour des modèles hétérogènes sur du matériel limité (`README.md` §« L'origine »). C'est aussi un produit : `drave analyser` annote hors ligne, de façon déterministe, français et anglais (`README.md` §« Essayez »).

**Q2.** Quatre programmes actifs — **A** moteur, **B** intelligence, **N** natif, **R** lecteur — et trois lignes — **S** structures, **L** bloc langue, **D** données (`roadmap.md:3-4`). Deux sessions actives : « Coût » et « Listes » (`en-cours.md:16-41`). Têtes de front : A6.2/A5.4, palier 1 (N), B13, J4/R0.7 (`roadmap.md` §« L'ordre du jour »).

**Q3.**
- **A6.2** = sous-item de A6 « apprendre des flux » : 17,3 Go lus = le chargement, pas les experts ; il manque « le flux » (`roadmap.md:131` ; `en-cours.md:53`).
- **B13** = « moteur de pensée » (RSN plurielle, arbre d'états, anytime), 183/183 portes ; prochaine action : gold B13 et politique DRVM/native (`roadmap.md:160`).
- **J4** = « l'or de rôles », référence annotée des rôles (second annotateur 0,71, adjudication) (`en-cours.md:90` ; `semaine-2.md:54`).
- **R0.7** = couche linguistique à neuf niveaux, heuristique CPU + neuronal ; 398 langues à 0,9687 (`roadmap.md:235`).
- **Palier 1** = modèle 100–150 M, 3–6 Go, critère « 50 octets cohérents sur 3 prompts », répétition ≤ 3 (`natif-plan.md:16-19`).
- **liste-h** = payload DRVM : listes d'adresses (hubs + queue Huffman) et valeurs quantifiées (`format-liste-h.md:1-12`).
- **Porte** = trois sens : décision (`porte.md:4`), test automatisé (`AGENTS.md` règle 3), entrée documentaire ; d'où « 94 portes » vs « 183/183 portes ».
- **Frontière** = deux sens : items disponibles du graphe (`roadmap.md:75` ; `graphe-de-dependances.md:4`) et compromis fidélité/contenu (`frontiere.md:4`).

**Q4.** **Mesuré** : 94 portes, 91/3 au 25/11 (`en-cours.md:68`) ; A2.6 clos ; POS 86,25 % (95,75 % avec `--tagger`), F1 0,7902, attachement 238/239 (`README.md:36-37`) ; N2 2,4759/2,4373 ; 398 langues 0,9687. **Bloqué** : A3.4 (Colab), A5.4 (rig/ring), B1.5 (corpus), B10.3 (encodeur), R4.4 (scans), N5 gelé ; B13/R0.7 attendent J4 (`roadmap.md:345-353`). **Prochaine action** : A6.2 « le flux », palier 1 sur corpus épinglé, puis gold B13 et J4 (`roadmap.md:51-58`).

**Q5.** `docs/` = ce qui reste vrai (méthode, pilotage, théorie, implantation) ; `reports/` = résultats mesurés, fiches, JSON ; `journal/` = récit daté et sessions (`AGENTS.md` règle 1 ; `docs/README.md:107-112`). Un résultat dans `docs/` déménage ; sans contrôle négatif, ce n'est pas un résultat.

**Q6.** Profil 5 : `AGENTS.md` → `en-cours` → `roadmap` → document de sa tâche (`parcours.md:56-63`). Puis une ligne « non bloqué, à faire » de la file — A6.2, palier 1, `liste-h`, N4, A8.3b, R4.4, S, L — avec la méthode résultat (`roadmap.md:333-339`). Utilisateur : `produit/demarrage.md`.

**Q7.** (1) **~22 %** : seuil où les listes battent le dense ; au-dessus, le dense gagne — la niche du moteur (`README.md:93-96`). (2) **86,25 % / 95,75 %** POS, F1 **0,7902**, attachement **238/239** : la qualité du produit (`README.md:36-38`). (3) **1 005×** : 149,03 $ DSH contre 0,148 $ professeur ; contrainte opérationnelle des règles 11–12 (`en-cours.md:24,66`).

## Rapport de friction (8 points)

### (a) Ce qui manque
1. **J4 / « or de rôles »** — `en-cours.md:26,90` : employé sans définition ni fiche ; seule explication dans `semaine-2.md:54`. → Ligne dans `en-cours` + fiche glossaire « or (gold) de rôles ».
2. **DSH** — `AGENTS.md` règle 12, `en-cours.md:24,45` : jamais développé. → « DSH = DeepSeek Harness, l'agent » à la première occurrence.

### (b) Présent, mais trop tard
3. **Palier 1** — défini seulement `natif-plan.md:16-19`, employé `en-cours.md:26,51,78` et `roadmap.md:32`. → Lien + définition courte ; `en-cours.md:51` (« plafonne à 7,03-7,05 ») ne dit pas si c'est un échec ou un run antérieur.
4. **liste-h** — défini `format-liste-h.md:1-12`, employé `en-cours.md:37,54` et `roadmap.md:32`. → Lien + « tenseur en listes d'adresses + Huffman ».
5. **A6.2 / B13 / R0.7** — sens uniquement dans les tableaux `roadmap.md:124-160,235` ; pas de légende « x.y = sous-item ». → Légende de deux lignes en tête d'`en-cours`.
6. **Version du schéma** — `README.md:31` dit `version: 1` ; `demarrage.md:134` et `produit/README.md:17` disent v2. → Corriger le README ou le dater.

### (c) Présent, mais trop dense/jargonneux
7. **`en-cours.md:24-54`** — mur de chiffres et sigles (PPL, bpb, Go/s, T132/T133, « le pas ») sans légende ; `en-cours.md:87` (« la qualité suit le pas ~5,5e-4 ») est opaque. → Cinq lignes de légende + un lien par sigle.
8. **A/B, porte, frontière** — homonymes : `a-b.md:4` définit « écart A/B » (comparaison), alors que `roadmap.md:3` fait de A et B des programmes ; `porte.md:4` et `frontiere.md:4` ne donnent qu'un sens sur deux, alors que `en-cours.md:62` compte « 94 portes » (tests) et `roadmap.md:75` dit « frontière (graphe) ». → Renvoi « programmes A/B : voir roadmap » + second sens en tête des fiches.


## Tour 2

### 👤 Utilisateur

Agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0 sent a message: 
Merci, ton rapport a servi de contrôle négatif : les documents ont été corrigés depuis. Peux-tu faire une **re-vérification ciblée des 8 points de friction** (5 à 10 min, sans relire tout le dépôt, sans modifier aucun fichier) ? Pour chacun, réponds « corrigé / partiel / non » avec le fichier et la citation courte qui le prouve. Les changements sont notamment : une légende « Lire les identifiants » dans `docs/pilotage/roadmap.md` (A/B/N/R, S/L/D, A6.2/B13/R0.7, J4, W2/T132, palier 1, liste-h, frontière, porte, DSH, PPL/bpb) ; un encadré « Nouveau ? » dans `docs/README.md` ; un profil 6 « nouveau lecteur des chantiers » dans `docs/theorie/parcours.md` ; une entrée « Chantier » au glossaire (336 fiches) et des notes « deux sens » pour A/B, porte, frontière ; `PPL wikitext2` et `pas d'apprentissage` précisés dans `en-cours.md` ; le README racine corrigé (`version: 2`, `183/183 portes B13`, A/B/N/R · S/L/D). Termine par une note globale sur 10 de la compréhension d'un nouveau lecteur, avant/après.

### 🤖 Assistant

⏵ Re-vérification ciblée des huit points de friction

- **bash** `{"command": "sed -n '1,90p' docs/pilotage/roadmap.md", "description": "Lire l'en-tête et la légende de la roadmap"}`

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
… [8730 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,40p' docs/README.md; echo '=== PARCOURS ==='; grep -n \"Profil 6\\|nouveau lecteur\\|Nouveau\" docs/theorie/parcours.md docs/README.md", "description": "Lire l'encadré Nouveau et le profil 6"}`

  ```
# La documentation de Drave — la carte

> **`docs/` dit ce qui reste vrai** : la méthode, l'état, la théorie, l'implantation. Les **chiffres** vivent dans
> [`reports/`](../reports/) ; le **récit daté** dans [`journal/`](../journal/). Une page de `docs/` qui se remplit de
> tableaux de mesures **déménage** dans `reports/`.

> **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), puis la
> [roadmap](pilotage/roadmap.md) § « Lire les identifiants ». L'**état courant** est
> [`pilotage/en-cours.md`](pilotage/en-cours.md). **Chargement facultatif** : un document par tâche.

## Méthode — comment on travaille

| document | pour quoi |
|---|---|
| [`methode/mission.md`](methode/mission.md) | la vision, les deux programmes, l'ordre des priorités |
| [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | échantillonnage déterministe des fenêtres (van der Corput) |
| [`methode/resultats.md`](methode/resultats.md) | ce qu'un résultat doit porter : chiffre, contrôle, commit, fiche |
| [`methode/rangement.md`](methode/rangement.md) | les quatre dossiers (`docs/`, `reports/`, `journal/`, `data/`) et la revue |
| [`methode/organisation-du-depot.md`](methode/orga
… [2207 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des corrections du glossaire, du README et d'en-cours

- **bash** `{"command": "grep -n \"version: 2\\|version: 1\\|183/183\\|A/B/N/R\\|S/L/D\" README.md | head -20; echo '=== EN-COURS ==='; grep -n \"wikitext2\\|pas d'apprentissage\\|PPL\\|bpb\" docs/pilotage/en-cours.md | head -20", "description": "Vérifier README racine et en-cours"}`

  ```
30:**format est versionné** (`schema: "drave.annotation"`, `version: 2`, schéma publié dans
37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.
269:| **la roadmap** (A/B/N/R · S/L/D, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
=== EN-COURS ===
39:- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h`** dans DRVM (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
53:- **N — l'entraînement et les corpus** (18-21/11) : 73 M **4,6792 → 3,0098** ; **150 M** v1 **2,844** / v2 **3,038** ; **nuit** : le palier 1 plafonne à **7,03-7,05 de PPL wikitext2** ; **rejeu des fenêtres** ; [nuit](../../reports/rapport-nuit-palier1-110k.md), [rejeu](../../reports/rapport-rejeu-des-fenetres.md), [sélection](../../reports/rapport-selection-contenu.md).
89:**Listes** : clos — la qualité suit le **p
… [92 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/theorie/glossaire/entrees/ | grep -i chantier; echo '=== CHANTIER ==='; sed -n '1,25p' docs/theorie/glossaire/entrees/chantier.md 2>/dev/null; echo '=== A-B ==='; sed -n '1,20p' docs/theorie/glossaire/entrees/a-b.md; echo '=== PORTE ==='; sed -n '1,20p' docs/theorie/glossaire/en … [164 caractères tronqués]`

  ```
chantier.md
=== CHANTIER ===
<!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
# Chantier

> **TL;DR — Chantier.** Une **ligne de travail** suivie par la roadmap. C'est un **programme** (**A** le moteur, **B** l'intelligence, **N** le natif, **R** le lecteur) ou une **ligne rattachée** (**S** les structures, **L** le bloc langue, **D** les données).
>
> **Ce que c'est, en clair.** Définition complète dans la famille.
>
> **Famille :** [1. Le projet, ses noms, sa méthode](../01-le-projet-ses-noms-sa-methode.md) · **Index :** [toutes les entrées](../README.md)
> · **Définition complète :** [la famille](../01-le-projet-ses-noms-sa-methode.md)
>
> **Références externes :** voir [les sources citées](../09-sources-externes-citees.md)
=== A-B ===
<!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
# A/B (écart A/B)

> **TL;DR — A/B (écart A/B).** Comparaison de deux exécutions ne différant que par un réglage, sur le même texte et les mêmes jetons. Le dépôt en fait la règle quand un chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi » (`docs/plan-gpu-topk.md:99`).
>
> **Ce que c'est, en clair.** Définition complète dans la famille
… [1932 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des notes « deux sens » dans les familles du glossaire

- **bash** `{"command": "grep -rn \"deux sens\\|Deux sens\\|autre sens\\|homonym\" docs/theorie/glossaire/ | head -20; echo '=== COUNT ==='; grep -n \"336\\|335\" docs/theorie/glossaire.md docs/theorie/glossaire/README.md | head -10", "description": "Chercher notes deux sens et compte des fiches"}`

  ```
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:28:**CDC** *(polysémie)* — Dans le corpus, **deux sens** :
docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md:135:**Deux sens.** La **porte de décision** (ce chiffre) et la **porte du dépôt** : un
docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md:503:> **Deux sens.** La **frontière d'un compromis** (ici) et la **frontière du graphe** :
docs/theorie/glossaire/entrees/cdc.md:4:> **TL;DR — CDC.** Dans le corpus, **deux sens** : 1. **cahier des charges** : le document d'origine du projet, `Qtrinet-bootstrap.md`, qui imposait l'inférence ternaire sur FPGA, « 100 % logique, sans DSP » (`docs/theorie/histoire.md:11`) ; 2.
docs/theorie/glossaire/index.json:34:      "resume": "Dans le corpus, **deux sens** : 1. **cahier des charges** : le document d'origine du projet, `Qtrinet-bootstrap.md`, qui imposait l'inférence ternaire sur FPGA, « 100 % logique, sans DSP » (`docs/theorie/histoire.md:11`) ; 2."
=== COUNT ===
docs/theorie/glossaire.md:127:> **336 entrées**, une **fiche courte** par entrée dans [`glossaire/entrees/`](glossaire/entrees/), et
docs/theorie/glossaire/README.md:13:**336 entrées.** Index gén
… [39 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '65,95p' docs/theorie/parcours.md", "description": "Lire le profil 6"}`

  ```
## Profil 6 — Le nouveau lecteur des chantiers : « que fait-on en ce moment ? » (15 min)

**Le chemin** : [le README](../../README.md) → [la roadmap](../pilotage/roadmap.md) § « Lire les identifiants »
→ [l'état](../pilotage/en-cours.md) § « Ce qui est en cours » → la fiche du [backlog](../pilotage/backlog/index.md)
de la ligne qui vous intéresse.

**Ce qu'il couvre** : ce que sont A/B/N/R et S/L/D, comment lire `A6.2`, `B13`, `J4`, `R0.7`, `palier 1`,
`liste-h`, `frontière` et `porte` ; puis les lignes qui comptent aujourd'hui et leur prochaine action.

**Ce qu'il ne lit pas** : la théorie, les mesures détaillées, les sessions. Il vient pour savoir **où en est le
projet** et **par quoi il avance**, pas pour le refaire.

## La carte des documents (ce qui reste)

**Assez de théorie pour tout couvrir, en 9 documents** :

| # | document | pour qui | mots |
|---|---|---|---:|
| 1 | [`vision.md`](vision.md) — le cœur, les cinq axes | 1, 2, 3, 4, 5 | 1 400 |
| 2 | [`architecture-native.md`](architecture-native.md) — le format et le modèle | 3 | 1 200 |
| 3 | [`modele-natif.md`](modele-natif.md) — le traité (trois niveaux, bus, graphe, DRVM) | 3 | 7 300 |
| 3 bis | [`rsn-3-niveaux.md`](rs
… [805 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des notes A/B et du détail d'en-cours

- **bash** `{"command": "grep -n \"A/B\\|écart A/B\\|programmes A\\|programme A\" docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md | head -20; echo '=== PORTE 130-145 ==='; sed -n '128,145p' docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md; echo '=== FRONTIERE 498-510 ==='; sed -n '498,510p' … [133 caractères tronqués]`

  ```
9:**A/B (écart A/B)** — Comparaison de deux exécutions ne différant que par un
11:chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi »
16:**programmes** (moteur, intelligence) ; l'**écart A/B** est la méthode de comparaison définie ici.
=== PORTE 130-145 ===

**Porte (de décision)** — Un chiffre, mesuré sur cette machine, qui décide de
continuer ou d'abandonner une branche ; « une porte non franchie arrête la
branche — pas de poursuite par inertie » (`docs/programme-recherche.md:134-135`,
`:210`). Exemples : *Porte A* (une variante bat le modèle de base de ≥1 % de
perplexité), *Porte C* (apprendre un fait à l'inférence sans oubli catastrophique).

**Deux sens.** La **porte de décision** (ce chiffre) et la **porte du dépôt** : un
**script** `tools/porte-*.sh` qui vérifie une affirmation et sort en erreur
(`docs/methode/portes.md`). Dans l'état et la méthode, « porte » seul désigne la seconde.

**Porte Drave** — Épreuve propre au projet, opposée à la porte de correction :
nombre d'événements par jeton non nul, trace écrite puis **rejouée à l'identique**,
découpage en grappes qui donne la même perplexité, flux nouveau lisible par un
outil d'analyse (`docs/plan-deepse
… [1189 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '18,56p' docs/pilotage/en-cours.md; echo '=== 84-95 ==='; sed -n '84,95p' docs/pilotage/en-cours.md", "description": "Relire les passages denses d'en-cours"}`

  ```
### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêtre pleine.
- **Plan** : coût.
- **Ambition** : le prix d'une tâche en deux lignes, et la nuit plus jamais « gratuite » par convention.
- **Stratégie** : les traces d'abord, le prix par fenêtre, puis la règle.
- **Objectif final** : deux compteurs, une règle de nuit, des leviers chiffrés.
- **Fait** : **1 005×** — **149,03 $** DSH contre **0,148 $** professeur ; **60 %** au plein tarif ; **56 %** en lecture de cache ; borne haute **169,41 $** ; **règle 12** et **cycle de préparation** ; **5/5** mandats clos (`d916d591`) ; [fiche](../../reports/rapport-cout-deux-usages.md), [JSON](../../reports/cout-api.json).
- **Ce qu'elle fait** : les **deux usages** et les leviers : **−44,67 $** en déplaçant le plein, **−41,9 $** (projection) par un contexte court, la nuit à scripts.
- **Ce que font les autres** : N (le palier 1) ; B13 et R0.7 attendent **J4** et la déc
… [6008 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la note A/B et vérification finale des compteurs

- **bash** `{"command": "sed -n '5,18p' docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md; echo '=== GLOSSAIRE HEAD ==='; sed -n '120,130p' docs/theorie/glossaire.md; echo '=== README 26-40 ==='; sed -n '26,40p' README.md", "description": "Lire la note A/B et les corrections du README"}`

  ```
---

## 1. Le projet, ses noms, sa méthode

**A/B (écart A/B)** — Comparaison de deux exécutions ne différant que par un
réglage, sur le même texte et les mêmes jetons. Le dépôt en fait la règle quand un
chiffre absolu n'est pas reproductible : « seul l'écart A/B fait foi »
(`docs/plan-gpu-topk.md:99`). **Où** : `--attn-topk` contre sans top-k,
`docs/implantation/contexte-long.md:557-567`.

**Ne pas confondre** : dans la `docs/pilotage/roadmap.md`, **A** et **B** désignent les
**programmes** (moteur, intelligence) ; l'**écart A/B** est la méthode de comparaison définie ici.

**Banc (bench)** — Dispositif de mesure isolé qui fait tourner une seule partie du
=== GLOSSAIRE HEAD ===
| **8.** Points relevés, non corrigés | [08-points-releves-non-corriges.md](glossaire/08-points-releves-non-corriges.md) | 153 |
| **9.** Sources externes citées | [09-sources-externes-citees.md](glossaire/09-sources-externes-citees.md) | 79 |
| **10.** Le pont linguistico-sémantique — le vocabulaire de l'émulation | [10-le-pont-linguistico-semantique-le-vocabu.md](glossaire/10-le-pont-linguistico-semantique-le-vocabu.md) | 514 |
| **11.** Sources externes ajoutées par le §10 | [11-sources-externes-ajoutees
… [1658 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relevé des numéros de ligne exacts des corrections

- **bash** `{"command": "grep -n \"Lire les identifiants\\|^| \\*\\*A, B, N, R\\|^| \\*\\*S, L, D\\|^| \\*\\*A6.2\\|^| \\*\\*J4\\|^| \\*\\*palier 1\\|^| \\*\\*liste-h\\|^| \\*\\*frontière\\|^| \\*\\*porte\\|^| \\*\\*DSH\\|^| \\*\\*PPL\" docs/pilotage/roadmap.md; echo '==='; grep -n \"Ne pas confondre\\|Deux sen … [285 caractères tronqués]`

  ```
26:### Lire les identifiants (nouveau lecteur)
30:| **A, B, N, R** | les quatre **programmes** : A le moteur, B l'intelligence, N le natif, R le lecteur |
31:| **S, L, D** | les trois **lignes rattachées** : S les structures, L le bloc langue, D les données |
32:| **A6.2, B13, R0.7** | `programme + chantier` : A6.2 = le sous-item 2 du chantier A6 ; B13 = le moteur de pensée ; R0.7 = la couche linguistique (phase 0, item 7) |
33:| **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur 0,71, adjudication à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
35:| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
36:| **liste-h** | le format d'un **tenseur** rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([la spécification](../implantation/format-liste-h.md)) |
37:| **frontière (graphe)** | les **items disponibles** du [graphe de dépendances](backlog/dependances.md) (la première ligne non close) ; à ne pas c
… [1147 caractères tronqués]
  ```

