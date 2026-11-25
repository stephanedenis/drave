# Session DSH — relecture

- identifiant : `f0a900f6-8039-4d1e-b9c5-c2526111472c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-24 20:10:43
- agent : standard


## Tour 1

### 👤 Utilisateur

étudie la faisabilité d'optimiser les flux d'événement en utilisant une approche une approche avec coalescence / addition avant sortie pour réduire la taille du flux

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

⏵ Exploration du dépôt pour situer les flux d'événements et l'état courant

Je commence par charger le contexte minimal imposé par `AGENTS.md` (état courant + documents de tâche) et par localiser le code des flux d'événements.

- **bash** `{"command": "ls -la && echo \"---- git ----\" && git log --oneline -8 && echo \"---- status ----\" && git status --short | head -40", "description": "List repository root and git state"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane    774 16 nov 03:32 .
drwxr-xr-x. 1 stephane stephane   2574 16 nov 10:32 ..
-rw-r--r--. 1 stephane stephane  10029 23 nov 18:53 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2750 20 nov 23:16 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 16 nov 04:02 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 24 nov 19:53 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1172 24 nov 08:08 journal
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1272 16 nov 01:44 pyproject.toml
drwxr-xr-x. 1 stephane stephane     64  6 nov 09:5
… [2731 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "limit": 160}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA)**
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
19: - **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêt
… [10733 caractères tronqués]
  ```

- **bash** `{"command": "echo \"=== src ===\"; ls -R src | head -60; echo \"=== drave-core ===\"; ls -R drave-core | head -60; echo \"=== tools sample ===\"; ls tools | head -80", "description": "Inspect source tree layout"}`

  ```
=== src ===
src:
bpe_np.py
encoding.py
gguf_min.py
__pycache__
roofline.py
sparsity.py
ternary.py
tiny_model.py
transformer_np.py

src/__pycache__:
bpe_np.cpython-313.pyc
encoding.cpython-313.pyc
gguf_min.cpython-313.pyc
roofline.cpython-313.pyc
sparsity.cpython-313.pyc
ternary.cpython-313.pyc
tiny_model.cpython-313.pyc
transformer_np.cpython-313.pyc
=== drave-core ===
drave-core:
Cargo.lock
Cargo.toml
gpu
README.md
src
target
tests

drave-core/gpu:
compiler.sh
cuda_stub.h
drave_gpu.cu
drave_gpu.ptx

drave-core/src:
bus.rs
clusters.rs
drvm.rs
engine.rs
engram.rs
episodique.rs
formats.rs
gguf.rs
gpu.rs
kimi_k3.rs
liste_h.rs
list.rs
main.rs
materiel.rs
model.rs
mrope.rs
native.rs
placement.rs
tokenizer.rs
topologie.rs
trace_globale.rs

drave-core/target:
CACHEDIR.TAG
debug
release

drave-core/target/debug:
build
deps
drave
drave.d
examples
incremental

drave-core/target/debug/build:

drave-core/target/debug/deps:
drave-0fde18393e99a236
drave-0fde18393e99a236.d
drave-134a7c586a1c5812
drave-134a7c586a1c5812.d
drave-2791b33947595577
drave-2791b33947595577.d
=== tools sample ===
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
ana
… [1459 caractères tronqués]
  ```

- **bash** `{"command": "grep -rl --include=*.py -iE \"event|evenement|événement|bus\" src drave-core 2>/dev/null | head -40", "description": "Find event/bus related Python files"}`

  ```
src/sparsity.py
src/transformer_np.py
  ```

### 🤖 Assistant

⏵ Localisation du bus d'événements dans `drave-core`

- **bash** `{"command": "wc -l drave-core/src/bus.rs drave-core/src/engine.rs tools/analyse_flux.py src/transformer_np.py 2>/dev/null", "description": "Count lines of key files"}`

  ```
170 drave-core/src/bus.rs
 1029 drave-core/src/engine.rs
  135 tools/analyse_flux.py
  142 src/transformer_np.py
 1476 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/bus.rs", "limit": 200}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/bus.rs</path>
<type>file</type>
<content>
1: //! Bus de MODULATION — des scalaires diffusés, pas des données.
2: //!
3: //! POURQUOI CE MODULE (docs/plan-cerveau-complet.md, capacité C5). Dans un cerveau,
4: //! quelques dizaines de milliers de neurones (noradrénaline, dopamine, sérotonine,
5: //! acétylcholine) modifient le **gain** de milliards d'autres : c'est un scalaire
6: //! diffus, pas un chemin de données. Le plan en fait la capacité C5, et nos mesures
7: //! lui ont donné une raison précise : notre seule règle d'apprentissage locale a été
8: //! réfutée **faute de signal de valeur**, et moduler `η` par la nouveauté *dégrade*.
9: //!
10: //! CE QUE CE MODULE EST, ET CE QU'IL N'EST PAS. Il porte des canaux nommés et leurs
11: //! valeurs ; il ne décide pas de leur effet — **chaque région décide** de ce qu'elle
12: //! en fait (c'est la définition biologique du neuromodulateur). Le premier
13: //! consommateur câblé ici est le **gain de région** : `gain` neutre = 1,0, et un gain
14: //! neutre doit laisser la sortie **identique au bit près** — c'est la porte de la
15: //! capacité, et elle a des dents : un 
… [6825 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -iE \"flux d'événements|flux d.evenements|event stream|événement\" README.md docs/theorie/*.md drave-core/src/*.rs 2>/dev/null | head -40", "description": "Search for event stream concept references"}`

  ```
README.md:71:de **rejouer à volonté** des événements. Partant de là, on crée des modèles plus facilement et on combine des
docs/theorie/architecture-native.md:6:> événementiels**, avec des sorties précoces, des routes, des contrats d'activation et du rejeu.
docs/theorie/carte.md:11:| [la vision](vision.md) — le bus d'événements, les blocs, l'hybridation, ce qu'elle refuse | |
docs/theorie/deux-entropies.md:88:événement (la géométrie est uniforme) ; l'ordonnancement ne paie que group-aware, et faiblement ; et le vrai levier
docs/theorie/deux-entropies.md:116:4. **Attendre une géométrie variable par événement** sur les poids — elle est uniforme ; seule l'activation la porte.
docs/theorie/glossaire.md:80:   2 319 lignes de Rust sans dépendance, 5,3 G événements/s sur CPU, 16 jetons
docs/theorie/histoire.md:12:| **le virage événementiel** | l'idée qui a tout changé : ne plus multiplier des matrices, mais **pousser des listes d'activation** vers leurs destinations (AER, *Address Event Representation*). Le prototype C mesure **7,79 G événements/s**, le croisement push/pull est mesuré à **~22 % de densité** | `reports/rapport-cpu-aer.md`, `reports/rapport-croisement-push-pull.md`, `report
… [3994 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,80p tools/analyse_flux.py; echo \"=== transformer_np ===\"; sed -n 1,60p src/transformer_np.py", "description": "Inspect flux analysis tool and numpy transformer"}`

  ```
#!/usr/bin/env python3
"""Analyse PURE d'une trace de flux : ce que la vision appelle « voir le modèle
neurone par neurone », mais chiffré par couche et sans exécuter le moteur.

Ce que l'outil répond, et pourquoi ces questions-là :

* **quelle couche est creuse** ? C'est la décision push/pull du projet (le
  croisement mesuré est à ~22 % de densité) — mais elle se prend PAR COUCHE, pas
  pour le modèle entier ;
* **quels neurones sont PERSISTANTS** (actifs dans presque tous les jetons) ?
  Ceux-là ne bénéficient d'aucune sparsité : les compter dit combien de
  « toujours là » porte le modèle ;
* **les mêmes neurones dominent-ils d'une couche à l'autre** ? Un recouvrement
  élevé des top-k voisins voudrait dire qu'une direction unique traverse la pile.

Usage : analyse_flux.py <trace> [<trace2> ...] [--top 100]
"""
import struct
import sys


def _paires(f, n, version, bloc=32):
    """Lit `n` paires (indice, valeur) du corps, selon la version du format.

    v1 : indice u32 + valeur i16 (6 octets) — c'est ce que cet outil lisait, et
         c'est ce qui le faisait planter dès que le moteur est passé à la v2.
    v2 : écart u8 (255 = indice absolu sur DEUX octets) + valeur i16.
   
… [4161 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs", "limit": 230}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs</path>
<type>file</type>
<content>
1: //! Moteur d'exécution par événements — version optimisée (4 optimisations).
2: //!
3: //! 1. **Réduction incrémentale** : chaque worker ne remet à zéro que les
4: //!    destinations qu'il a touchées, et le demandeur ne réduit que la fenêtre
5: //!    utile. Fini le memset de 114 Ko (16 × 896 × 8 o) par appel.
6: //! 2. **Traitement par blocs + décodage SWAR** : les écarts d'un octet sont
7: //!    décodés 8 à la fois dans un mot de 64 bits (`word & 0x8080…` = test
8: //!    vectoriel), et l'accumulation se fait sans contrôle de borne.
9: //! 3. **Vecteur d'activation creux explicite** (`SparseVec`) : indices et valeurs
10: //!    contigus, plus aucun test de zéro ni accès indirect au tableau dense.
11: //! 4. **Listes fusionnées** (`FusedSign`) : une seule liste triée par destination
12: //!    au lieu de deux (+, −) — l'accès à l'accumulateur devient **monotone**.
13: //!
14: //! Barrière par *spin* (atomiques) au lieu de canaux : le coût fixe d'un appel
15: //! passe de quelques dizaines de microsecondes à quelques microsecondes.
16: 
17: use crate::list::{DenseQ
… [8844 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -iE \"pousser|push|sortie|émettre|emettre|emit|topk|top_k|seuil|coalesc|fusion\" drave-core/src/engine.rs | head -60", "description": "Map output/emission functions in engine"}`

  ```
11://! 4. **Listes fusionnées** (`FusedSign`) : une seule liste triée par destination
17:use crate::list::{DenseQ4, DenseQ8, FusedSign, PushMat, SignedDelta, BLOC_Q4};
39:            if v != 0 { idx.push(i as u32); val.push(v); }
68:/// Accumule une ligne en liste fusionnée (écarts triés + bits de signe).
98:    // fois, à la sortie. Passer par le pointeur à chaque événement créait une
156:/// Accumule une ligne en **listes par source avec valeur** (mode push).
157:/// Chaque événement est `varint(écart de sortie) + i8(valeur)` ; la contribution
161:pub fn row_val_into(m: &PushMat, r: usize, xq: i64, acc: &mut [i32],
229:    push: AtomicPtr<PushMat>,
232:    /// activation dense pour le mode 3 (produit scalaire par ligne de sortie)
245:    /// Échelles d'activation du lot, taille du lot, et sortie du lot.
256:    /// 0 = listes signées, 1 = listes fusionnées, 2 = listes par source valuées
356:            } else if let Ok(a) = morceau.parse::<usize>() { cpus.push(a); }
376:    /// complet, par worker. Remettre à zéro la seule fenêtre du travail
382:    /// réellement servi (i32 pour le mode push, i64 pour fusion et 2-listes).
410:            push: AtomicPtr::new(std::ptr::null_mut()
… [695 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -iE \"coalesc|coalescence|addition avant|avant sortie\" docs reports tools journal 2>/dev/null | head -30", "description": "Check prior work on coalescence"}`

  ```
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_googlesql_builtins.py:100:    'COALESCE',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_mysql_builtins.py:626:    'coalesce',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_postgres_builtins.py:72:    'COALESCE',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_qlik_builtins.py:323:    "coalesce",
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_sql_builtins.py:22:    'CLUSTER', 'COALESCE', 'COBOL', 'COLLATE', 'COLLATION',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_tsql_builtins.py:81:    'coalesce',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/_tsql_builtins.py:559:    'coalesce',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/configs.py:722:    collection_functions = ('alltrue', 'anytrue', 'chunklist', 'coalesce',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/configs.py:723:                            'coalescelist', 'compact', 'concat', 'contains',
tools/docwatch/.venv/lib/python3.13/site-packages/pygments/lexers/dax.py:45:                    'coalesce', 
… [4098 caractères tronqués]
  ```

- **bash** `{"command": "ls tools | grep -iE \"flux|event|trace\" ; echo \"=== portes ===\"; ls tools | grep -E \"^porte-\" | head -100", "description": "List flux/trace tools and gates"}`

  ```
analyse_flux.py
diff_flux.py
drvm_trace.py
flux_codec.py
granularite_flux.py
porte-flux.sh
porte-trace.sh
profil_flux.py
trace_compacite.py
trace_gpu.py
=== portes ===
porte-a2.6-experts.sh
porte-adaptateur-sortie.sh
porte-audit-drapeaux.sh
porte-b1110-hybride.sh
porte-balayage.sh
porte-banc-performance.sh
porte-bloc-code.sh
porte-bloc-linguistique.sh
porte-bloc-maths.sh
porte-bloc-tableaux.sh
porte-budget.sh
porte-bus.sh
porte-bus-socket.sh
porte-c4-retard.sh
porte-cerveau.sh
porte-cic.sh
porte-codec-listes.sh
porte-consolidation.sh
porte-coupe.sh
porte-cycle-c2.sh
porte-deepseek.sh
porte-delais.sh
porte-diff-couche.sh
porte-document.sh
porte-drvm-listes.sh
porte-echange-experts.sh
porte-episodique.sh
porte-etat.sh
porte-flux.sh
porte-fusion.sh
porte-gain.sh
porte-greffe.sh
porte-harnais-invariants.sh
porte-homeostasie.sh
porte-horloge.sh
porte-indice.sh
porte-jeux.sh
porte-jumeaux.sh
porte-lecteur.sh
porte-lecture.sh
porte-m5-brouillon.sh
porte-melange.sh
porte-memoire.sh
porte-miroir-blocs.sh
porte-mistral.sh
porte-n3-cache.sh
porte-n3-composition.sh
porte-n3-court.sh
porte-n3-deux-processus.sh
porte-n3-deux-regions.sh
porte-n3-generation.sh
porte-n3-inventaire.sh
porte-n3-moteu
… [821 caractères tronqués]
  ```

- **bash** `{"command": "ls -la models data 2>/dev/null | head -40; echo \"=== traces ===\"; find . -name \"*.drvf\" -o -name \"*trace*flux*\" 2>/dev/null | grep -v target | head -20", "description": "Locate models, data, and trace files"}`

  ```
data:
total 961812
drwxr-xr-x. 1 stephane stephane      2750 20 nov 23:16 .
drwxr-xr-x. 1 stephane stephane       774 16 nov 03:32 ..
drwxr-xr-x. 1 stephane stephane       220 22 oct 22:05 adaptateurs
drwxr-xr-x. 1 stephane stephane        32 19 oct 14:30 alignement
-rw-r--r--. 1 stephane stephane  59784525 21 oct 01:02 composition-etats.npz
-rw-r--r--. 1 stephane stephane  30539912 21 oct 03:44 composition-verne-14b-etats.npz
-rw-r--r--. 1 stephane stephane  21144969 21 oct 01:38 composition-verne-7b-etats.npz
-rw-r--r--. 1 stephane stephane  12037642 21 oct 01:30 composition-verne-etats.npz
-rw-r--r--. 1 stephane stephane 151064111 21 oct 23:31 composition-verne-large-etats.npz
-rw-r--r--. 1 stephane stephane 147255554 21 oct 23:47 composition-verne-plan-etats.npz
-rw-r--r--. 1 stephane stephane     97900 29 oct 14:19 consignes_train.jsonl
-rw-r--r--. 1 stephane stephane      1931 29 oct 14:19 consignes_val.jsonl
-rw-r--r--. 1 stephane stephane 100276153  8 oct 09:42 corpus_en.txt
-rw-r--r--. 1 stephane stephane   2032162  8 oct 09:42 corpus_en_val.txt
-rw-r--r--. 1 stephane stephane  17031747 17 oct 18:26 corpus_fr_litterature.txt
-rw-r--r--. 1 stephane stephane   4402195 28 oct
… [1790 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,140p tools/porte-flux.sh", "description": "Read flux gate"}`

  ```
#!/bin/bash
# Porte du DÉCOUPAGE : deux nœuds, un petit modèle, cinq modes de flux.
#
# Pourquoi elle existe : le défaut de la `pre` reçue (sprint 13) a vécu jusqu'à
# ce qu'on compare des tenseurs à la main sur un modèle de 365 Go et quatre
# minutes par passe. Aucune porte ne couvrait un COUPLE DE NŒUDS ; celle-ci le
# fait en quelques secondes, sur Qwen2.5-0.5B, et elle attrape trois familles de
# défauts d'un coup :
#   · la couture (l'état rendu par le second nœud doit être celui de la passe
#     complète — pour les modes exacts, au bit près) ;
#   · le cadriciel de flux lui-même (en-tête, mode, compte `np`, positions) ;
#   · l'accord entre les modes (un mode avec perte ne doit pas coûter plus que
#     son codec).
#
# Les modes 0 (f32 dense), 1 et 3 (lot dense) sont EXACTS : écart attendu 0,00e0.
# Les modes 2 et 4 passent par le codec quantifié (indices par écarts, valeurs i8,
# une échelle par bloc de 32 canaux) : leur écart est une perte assumée, et la
# porte vérifie qu'il reste sous un plafond mesuré, pas qu'il est nul.
#
#   THREADS=N (défaut 8) : nombre de threads ; A8.3d a montré que l'écart de lot
#   survit à 1 thread — ce n'est pas le pool, c'est le noyau par lot
… [5727 caractères tronqués]
  ```

- **bash** `{"command": "for f in tools/flux_codec.py tools/granularite_flux.py tools/profil_flux.py tools/trace_compacite.py; do echo \"######## $f\"; sed -n 1,45p \"$f\"; done", "description": "Read headers of flux tools"}`

  ```
######## tools/flux_codec.py
#!/usr/bin/env python3
"""Encodeur/décodeur de RÉFÉRENCE du flux d'activation (format DRVF v1 et v2).

Le format de trace et le contrat d'échange de la phase 3 sont le MÊME format :
une liste d'activation est ce qu'un nœud distant doit recevoir pour continuer le
calcul. Ce fichier est la deuxième implémentation de ce format — la première est
en Rust (`--trace-flux`) — et c'est ce qui permet de dire qu'il est sans
ambiguïté : deux implémentations indépendantes, un aller-retour identique.

Structure :
    en-tête   "DRVF" · u16 version · u32 n_layer · u32 hidden
    liste     u16 couche · u32 position · u32 n_actifs · f32 echelle
              puis n_actifs × ( u32 indice · i16 valeur )          [v1]
              puis n_actifs × ( u8 écart · i16 valeur )            [v2]
                   l'écart de 255 annonce l'indice ABSOLU sur u16
    fin       u16 0xFFFF

v2 : les indices sont écrits par ÉCARTS (la liste est triée). Mesuré sur une trace
réelle de 512 jetons : 132 396 736 octets en v1, **66 370 408** en v2 (−49,87 %),
à contenu identique — le rejeu redonne la même perplexité au chiffre près.

Usage :
    flux_codec.py <trace>            # vérifie l'a
… [6014 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -iE \"coalesc|addition|somme|fusion|agrég|agreg\" docs/pilotage/roadmap.md docs/theorie/vision.md docs/theorie/architecture-native.md docs/theorie/modele-natif.md | head -50", "description": "Search architecture docs for coalescence/addition concepts"}`

  ```
docs/pilotage/roadmap.md:34:| **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/glossaire/entrees/contrat.md), cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0000 ; analyse heuristique (5 schémas) ; **contrat de substitution écrit** ([`contrat-bloc-langue.md`](../theorie/contrat-bloc-langue.md)) ; **frontière : script 1,0, langue 0,137 (libellés) / 0,9687 (texte long)** ; **porte des quatre modes : neuronal 0,9309/0,8226/0,8784 ; fusion 0,928/0,802/0,857** ; **fusion réparée par niveau : 0,9309/0,8226/0,8784/0,9954 (le max)** ([fiche](../../reports/rapport-pensee-fusion-reparee.md)) ; **corpus commun UDHR : 21 textes, 418/438 paires exactes (95,4 %), 20 écarts exclus** ([fiche](../../reports/rapport-corpus-commun.md)) ; **J3.1 retrieval à époque contrôlée : l'écriture domine (+0,609), l'époque ne pèse pas à écriture contrôlée (−0,034/siècle, p=0,19), le brut est un effet de composition (0,238 vs 0,427)** ([fiche](../../reports/rapport-retrieval-epoque.md)) ; **J3.2 généalogie à deux faces : Panini couvre 5/21 langues (200/210 paires « inconnues »), Glottolog 21/21 ; 154/154 paires hors script au hasard exact, le si
… [9438 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,90p docs/theorie/vision.md", "description": "Read vision document header"}`

  ```
# [Drave](../theorie/glossaire/entrees/drave.md) — la vision

> *« Stream of logs »* : le flux des listes. Et, en français d'ici, **la drave** — ces billots qu'on confiait à la
> rivière au printemps, qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que [fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md) ce moteur : il ne lit
> pas des matrices, il conduit un flux.

Ce document dit **ce que le projet cherche**, et ce qu'il refuse. Les chiffres, les protocoles et les comptes rendus
vivent dans [`reports/`](../../reports/) ; l'[état](../theorie/glossaire/entrees/etat.md) courant dans [`en-cours.md`](../pilotage/en-cours.md) ; le plan dans
[`roadmap.md`](../pilotage/roadmap.md). Ici : ce qui reste vrai quand les chiffres changent.

## La raison d'être

**Drave est un bus d'événements pour l'IA.** Les activations d'un réseau sont des **faits** — « le [neurone](../theorie/glossaire/entrees/neurone.md) 2 539 de
la [couche](../theorie/glossaire/entrees/couche.md) 23 a valu 27,8 » —, regroupés en **listes valuées poussées** vers leurs lecteurs. Le coût du calcul devient
proportionnel à l'**activité**, pas à la taille du modèle ; le modèle devient **observable**,
… [5387 caractères tronqués]
  ```

- **bash** `{"command": "ls -la models; echo \"=== dispo ===\"; df -h . | tail -1; echo \"=== dumps ===\"; ls work | head -40; find work -maxdepth 2 -name \"*dump*\" -o -maxdepth 2 -name \"*.bin\" 2>/dev/null | head -20", "description": "Check local models and dumps"}`

  ```
total 863324
drwxr-xr-x. 1 stephane stephane       100  3 nov 09:12 .
drwxr-xr-x. 1 stephane stephane       774 16 nov 03:32 ..
-rw-r--r--. 1 stephane stephane 352972352 25 sep 17:13 Qwen2.5-0.5B-Q4_0.gguf
-rw-r--r--. 1 stephane stephane 531068480 25 sep 16:52 Qwen2.5-0.5B-Q8_0.gguf
drwxr-xr-x. 1 stephane stephane       138 15 oct 09:02 vision
=== dispo ===
/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB
=== dumps ===
agent-local
atomes_cohortes.py
attente_portes.sh
banc-performance
chantier
clean
corpus-commun
corpus-wiki-langues.log
corpus-wiki.log
corpus-wiki-reste.log
cout_fpga.py
dedup
dr
entete-references.txt
finaliser_ocr.py
fpga-couts.png
fpga-strategies.png
gen_svg_fpga.py
hub-nuit.md
j32
j71
listes
long
maj_references2.py
maj_references3.py
maj_references.py
maj_table_seule.py
msg-1335.txt
msg-80-2.txt
msg-backlog-n2.txt
msg-bilan.txt
msg-claims.txt
msg-cle2.txt
msg-cle3.txt
msg-cle.txt
msg-cpt.txt
msg-etat.txt
msg-homeo2.txt
msg-homeo.txt
msg-j2.txt
  ```

- **bash** `{"command": "grep -n \"trace-flux\\|trace_flux\\|DUMP_COUCHES\\|dump_couches\" drave-core/src/main.rs drave-core/src/*.rs | head -40", "description": "Find trace and dump flags in engine"}`

  ```
drave-core/src/main.rs:21:    "DUMP_COUCHES",
drave-core/src/main.rs:1053:/// flux, `--trace-flux` en inférence, `--threads` figé…), et chacun était
drave-core/src/main.rs:1302:    trace_flux: Option<String>,
drave-core/src/main.rs:1543:            "--trace-flux" => { o.trace_flux = Some(suivant(i).clone()); 2 }
drave-core/src/main.rs:1777:        trace_flux, trace_couches, flux_forcer, ..
drave-core/src/main.rs:1833:    // `--trace-flux` était ignoré en inférence : on le branche, comme en
drave-core/src/main.rs:1836:    if let Some(chemin) = trace_flux.as_deref() {
drave-core/src/main.rs:3276:                        if let Ok(prefixe) = std::env::var("DRAVE_DUMP_COUCHES") {
drave-core/src/main.rs:3435:                            if let Ok(prefixe) = std::env::var("DRAVE_DUMP_COUCHES") {
drave-core/src/main.rs:3484:                if let Ok(prefixe) = std::env::var("DRAVE_DUMP_COUCHES") {
drave-core/src/main.rs:6367:    if opt.trace_flux.is_some() || opt.flux_forcer.is_some() {
drave-core/src/main.rs:6368:        eprintln!("[banc-mla] ni --trace-flux ni --flux-forcer ne s'appliquent à ce \
drave-core/src/main.rs:8206:        ppl_profil, lot, profil_neurones, neurones_sortie, trace_
… [2750 caractères tronqués]
  ```

- **bash** `{"command": "ls reports | grep -iE \"flux|trace|event\" | head -40; echo \"=== grep rapports flux ===\"; grep -rln -iE \"coalesc\" reports/*.md 2>/dev/null | head; echo \"=== wikitext ===\"; ls -la data/wikitext2_test.txt drave-core/target/release/drave 2>/dev/null", "description": "Check existing f … [24 caractères tronqués]`

  ```
a80-porte-flux.json
a80-porte-trace.json
a83a-flux.json
drvm-trace.json
rapport-a80-porte-flux.md
rapport-a80-porte-trace.md
rapport-a83a-flux.md
rapport-analyse-flux.md
rapport-compacite-trace.md
rapport-drvm-trace.md
rapport-granularite-flux.md
rapport-p0-flux.md
restitution-fra-flux.json
restitution-udhr-flux.json
=== grep rapports flux ===
=== wikitext ===
-rw-r--r--. 1 stephane stephane  359041 25 sep 18:02 data/wikitext2_test.txt
-rwxr-xr-x. 2 stephane stephane 3270360 24 nov 12:24 drave-core/target/release/drave
  ```

- **bash** `{"command": "sed -n 60,142p src/transformer_np.py; echo \"=== usages ===\"; grep -rn \"transformer_np\" --include=*.py tools src | head -20", "description": "Read numpy Qwen2 forward and its users"}`

  ```
self.embd = g.dequant("token_embd.weight")          # (vocab, hidden)
        self.out_norm = g.dequant("output_norm.weight")
        self.layers = []
        for L in range(self.n_layer):
            d = {"attn_norm": g.dequant(f"blk.{L}.attn_norm.weight"),
                 "ffn_norm": g.dequant(f"blk.{L}.ffn_norm.weight"),
                 "Wq": g.dequant(f"blk.{L}.attn_q.weight"),
                 "bq": g.dequant(f"blk.{L}.attn_q.bias"),
                 "Wk": g.dequant(f"blk.{L}.attn_k.weight"),
                 "bk": g.dequant(f"blk.{L}.attn_k.bias"),
                 "Wv": g.dequant(f"blk.{L}.attn_v.weight"),
                 "bv": g.dequant(f"blk.{L}.attn_v.bias"),
                 "Wo": g.dequant(f"blk.{L}.attn_output.weight"),
                 "Wg": g.dequant(f"blk.{L}.ffn_gate.weight"),
                 "Wu": g.dequant(f"blk.{L}.ffn_up.weight"),
                 "Wd": g.dequant(f"blk.{L}.ffn_down.weight")}
            self.layers.append(d)
            if verbose and L == 0:
                print(f"  couche {L} chargée, Wq {d['Wq'].shape}")

    # ------------------------------------------------------------------ forward
    def forward(self, ids: np.ndarray, collect: dict
… [3188 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,60p reports/rapport-granularite-flux.md; echo \"===== analyse =====\"; sed -n 1,50p reports/rapport-analyse-flux.md", "description": "Read prior flux measurement summaries"}`

  ```
# Granularité des listes et volume des flux entre unités — mesuré

> Fil repris le 03/10 (bloc 26) : « séparer les grappes et les couches en listes
> plus fines pour qu'elles puissent être sur des unités de traitement différentes,
> et surtout réduire le volume des flux d'activation potentiels entre unités.
> Plus de petits lots d'événements = plus de flexibilité pour l'optimisation en
> temps réel. »
>
> C'est l'axe 3 de `docs/theorie/vision.md` (« Distribuer, c'est router des listes »), dont
> les points ouverts étaient : la granularité, l'ordonnanceur de placement, et le
> flux de poids depuis le NVMe. Ce rapport mesure la granularité sur des
> **activations réelles** de V4-Flash (`DRAVE_DUMP_COUCHES`, 43 couches × 4
> positions ; tenseur `l_last` = le flux de coupure, 16 384 valeurs = 4 copies
> d'hyper-connexion × 4 096, soit **65 536 octets en f32**).

## 1. Ce que le flux pèse selon sa représentation (une liste pour tout le flux)

| seuil θ (fraction du max) | événements | DRVF v2 (écart u8 + i16) | % du dense f32 | « v3 » (échelle f16/32 + i8) | % dense | erreur L2 |
|---|---|---|---|---|---|---|
| 0,01 | 12 071 | 36 227 o | 55,3 % | 25 180 o | 38,4 % | **0,041** |
| 0,02 |
… [4395 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"seuil\\|TraceFlux\\|trace_flux\\|pousser\\|liste\" drave-core/src/model.rs | grep -iE \"seuil|trace\" | head -30; echo \"=== list.rs trace ===\"; grep -n \"TraceFlux\\|pub struct\\|fn ecrire\\|impl\" drave-core/src/list.rs | head -50", "description": "Locate threshold and trac … [17 caractères tronqués]`

  ```
777:    /// d'activation passe sous `seuil_push` (0,22) : on ne peut donc pas le savoir avant de
1799:        // seuil = k-ième plus grande magnitude (sélection en O(n))
1800:        let (_, &mut seuil, _) = abs.select_nth_unstable_by(n_in - k, |a, b| a.partial_cmp(b).unwrap());
1801:        for v in row.iter_mut() { if v.abs() < seuil { *v = 0.0; } }
1879:        // (`seuil_push = 0.22`, `reports/rapport-croisement-push-pull.md`).
1965:        // faudra réduire (lancements groupés, flux) avant de descendre le seuil.
2141:    /// nombre de blocs reste sous ce seuil, le top-k les garde TOUS et le
2538:/// Trace du **flux d'activation** : par (couche, position), la liste des
2542:pub struct TraceFlux {
2557:impl TraceFlux {
2573:        Ok(TraceFlux { version, bloc: 32, fichier: f, couches, octets: 14,
2676:/// Relit une trace de flux et rend, pour (couche, position), la liste
2677:/// enregistrée. C'est le pendant du `TraceFlux` : ce qu'un nœud distant devrait
2854:    /// l'effet du seuil d'un neurone à décharge sur un modèle préentraîné
2912:    /// (`reports/rapport-croisement-push-pull.md` : le seuil est passé de 0,15 à
2915:    pub seuil_push: f32,
2985:    pub trace: Option<Tr
… [1401 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "offset": 2538, "limit": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs</path>
<type>file</type>
<content>
2538: /// Trace du **flux d'activation** : par (couche, position), la liste des
2539: /// neurones actifs — indice, valeur — avec son échelle. C'est le cœur de la
2540: /// vision mis sur disque : on peut rejouer, comparer, et c'est aussi le format
2541: /// qu'un nœud distant devrait recevoir pour continuer le calcul.
2542: pub struct TraceFlux {
2543:     /// Version écrite : 2 (indices par écarts, valeurs i16 — SANS PERTE) ou
2544:     /// 3 (`DRAVE_TRACE_BLOCS=1` : valeurs i8 et une échelle f16 par bloc de 32
2545:     /// canaux, ~22 % plus petit, avec perte).
2546:     pub version: u16,
2547:     /// Nombre de canaux par bloc d'échelle en v3.
2548:     pub bloc: usize,
2549:     pub fichier: std::io::BufWriter<std::fs::File>,
2550:     /// Couches à tracer (toutes si vide).
2551:     pub couches: Vec<usize>,
2552:     pub octets: u64,
2553:     pub enregistrements: u64,
2554:     pub actifs: u64,
2555: }
2556: 
2557: impl TraceFlux {
2558:     pub fn nouveau(chemin: &str, couches: Vec<usize>, hidden: usize, n_layer: usize)
2559:         -> std::io::Result<Self> {
2
… [7158 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"act_thresh\\|act-thresh\\|seuil_act\\|sparse\" drave-core/src/model.rs | head -30", "description": "Find activation threshold code"}`

  ```
2852:    /// `act_thresh` écarte les activations sous cette fraction du maximum du
2857:    pub act_thresh: f32,
5088:            act_thresh: 0.0, act_topk: 0, act_renorm: false,
6179:            quantifier(&hn, &mut xi, &mut sx, self.act_levels, self.act_thresh);
6230:                                     self.act_thresh, 0,
6397:                quantifier(&att, &mut ai[..t * n_in_wo], &mut sa, self.act_levels, self.act_thresh);
6421:            quantifier(&hn, &mut xi, &mut sx, self.act_levels, self.act_thresh);
6592:                quantifier(&gate, &mut gi, &mut sg, self.act_levels, self.act_thresh);
7951:                if let Some((sv, sx)) = Self::quant_scratch(&hn, self.act_levels, self.act_thresh,
8009:                Self::matvec(pool, g, &lay.wq, &hn, &mut q, events, &mut paires[0], self.act_levels, self.act_thresh, tk(0), self.act_renorm, &mut scratch, self.seuil_push);
8010:                Self::matvec(pool, g, &lay.wk, &hn, &mut k, events, &mut paires[0], self.act_levels, self.act_thresh, tk(1), self.act_renorm, &mut scratch, self.seuil_push);
8011:                Self::matvec(pool, g, &lay.wv, &hn, &mut v, events, &mut paires[0], self.act_levels, self.act_thresh, tk(2
… [2107 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"\\.ecrire(\\|trace\\.\" drave-core/src/model.rs | grep -v \"write_all\" | head -30", "description": "Find where TraceFlux is written during forward"}`

  ```
5096:            // le modèle — une exécution = une trace.
5276:            // modèle à experts a la FFN dense vide) sans backtrace.
6277:                        kvc.ecrire(hh, pos, &ki[hh * hd..(hh + 1) * hd],
6452:                    let jeton = self.jeton_trace.saturating_sub(t as u64) + i as u64;
6647:        if trace.is_none() && force.is_none() { return; }
6674:            } else if let Some(tr) = trace.as_mut() {
6677:                tr.ecrire(base + l, j0 as usize, &actifs, e);
7949:            } else if self.trace.is_some() {
7956:                    self.trace.as_mut().unwrap().ecrire(l, j as usize, &actifs, sx);
8051:                        kvc.ecrire(hh, pos, &k[hh * hd..(hh + 1) * hd], &v[hh * hd..(hh + 1) * hd]);
8442:            } else if self.trace.is_some() {
8449:                    self.trace.as_mut().unwrap().ecrire(l + 1000, j as usize, &actifs, sx);
9619:            c.ecrire(1, 2, &k, &v);
9638:            c.ecrire(1, 2, &k2, &v);
  ```

- **bash** `{"command": "sed -n 2840,2870p drave-core/src/model.rs; echo \"=== quantifier ===\"; grep -n \"fn quantifier\\|fn quant_scratch\" drave-core/src/model.rs", "description": "Read act_thresh docs and quantizer location"}`

  ```
pub paires: [u64; 3],
    /// PROTOCOLE v8 : le compte de paires à ÉMETTRE dans la trame de réponse. Le NŒUD le
    /// remplit avant d'envoyer (`run_serveur_flux`) ; le PILOTE le laisse à zéro. Le champ est
    /// donc DIRECTIONNEL : dans un en-tête partagé par les deux sens, zéro veut dire « je ne
    /// suis pas le nœud », et c'est écrit ici pour que la prochaine relecture ne le prenne pas
    /// pour une mesure symétrique.
    pub paires_flux: u64,
    /// Nombre de niveaux de quantification des **activations** (127 pour int8,
    /// 32767 pour int16). Les poids restent int8 : c'est la précision de
    /// l'activation qui décide de la fidélité au modèle flottant.
    pub act_levels: f32,
    /// Parcimonie **imposée** à l'inférence, sans aucun entraînement.
    /// `act_thresh` écarte les activations sous cette fraction du maximum du
    /// vecteur ; `act_topk` ne garde que les k plus grandes. Les deux imitent
    /// l'effet du seuil d'un neurone à décharge sur un modèle préentraîné
    /// ordinaire — c'est la seule façon d'obtenir un débit variable sans
    /// réentraîner quoi que ce soit.
    pub act_thresh: f32,
    pub act_topk: usize,
    /// Renormalisation homéo
… [823 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "limit": 45, "offset": 6640}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "limit": 30, "offset": 7938}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs</path>
<type>file</type>
<content>
6640:     /// couche (famille attention, base 0, et famille FFN, base 1000) et les deux
6641:     /// doivent écrire les MÊMES clés. Avant, le compteur avançait de `t` à chaque
6642:     /// appel : une trace écrite avec `--lot N` n'était rejouable qu'avec le même N
6643:     /// (relecture adversariale, D3).
6644:     fn flux_lot(trace: &mut Option<TraceFlux>, force: &mut Option<FluxRelecteur>,
6645:                 j0: u64, base: usize, l: usize, t: usize,
6646:                 xi: &mut [i32], sx: &mut [f32], h: usize) {
6647:         if trace.is_none() && force.is_none() { return; }
6648:         let mut j0 = j0;                 // clé du jeton i du lot : j0 + i
6649:         for i in 0..t {
6650:             if let Some(r) = force.as_mut() {
6651:                 if let Some((ech, paires)) = r.listes.get(&((base + l) as u16, j0 as u32)).cloned() {
6652:                     for v in xi[i * h..(i + 1) * h].iter_mut() { *v = 0; }
6653:                     for (idx, q) in paires {
6654:                         if (idx as usize) < h { xi[i * h + idx as usize] = q as i32; 
… [1740 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs</path>
<type>file</type>
<content>
7938:                 r.appliquer(l, j as usize, &mut hn);
7939:                 if verif && r.servies < 4 {
7940:                     let mut mx = 0f32;
7941:                     let mut dyn_ = 0f32;
7942:                     for (a, b) in avant.iter().zip(hn.iter()) {
7943:                         mx = mx.max((a - b).abs());
7944:                         dyn_ = dyn_.max(a.abs());
7945:                     }
7946:                     println!("[verif] couche {l} pos {pos} : écart max {mx:.3e} sur une \
7947: dynamique de {dyn_:.3e} (relatif {:.2e})", mx / dyn_.max(1e-9));
7948:                 }
7949:             } else if self.trace.is_some() {
7950:                 let mut tmp = Vec::with_capacity(h);
7951:                 if let Some((sv, sx)) = Self::quant_scratch(&hn, self.act_levels, self.act_thresh,
7952:                                                             tk(0), self.act_renorm, &mut tmp) {
7953:                     let mut actifs = vec![0i32; h];
7954:                     for (&i, &v) in sv.idx.iter().zip(sv.val.iter()) { actifs[i as usize] = v; }
7955:
… [940 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -iE \"coalesc|addition|somme de listes|fusion de listes|join\" drave-core/src/*.rs | head -40", "description": "Search Rust for list addition/coalescence"}`

  ```
drave-core/src/clusters.rs:187:    let commun = dossier.join("commun.gguf");
drave-core/src/clusters.rs:213:    let mapping = Mapping::lire(&dossier.join("mapping.tsv"))?;
drave-core/src/clusters.rs:304:        let p = std::env::temp_dir().join(nom);
drave-core/src/clusters.rs:358:        let d = std::env::temp_dir().join("drave_dossier_clusters");
drave-core/src/clusters.rs:364:        std::fs::write(d.join("commun.gguf"), gguf_synth(&commun, 0, 1.0)).unwrap();
drave-core/src/clusters.rs:370:            std::fs::write(d.join(format!("cluster-{c:02}.gguf")),
drave-core/src/clusters.rs:374:        std::fs::write(d.join("mapping.tsv"), "\
drave-core/src/clusters.rs:421:        let d = std::env::temp_dir().join("drave_sous_ensemble");
drave-core/src/clusters.rs:426:        std::fs::write(d.join("commun.gguf"), gguf_synth(&t, 0, 1.0)).unwrap();
drave-core/src/clusters.rs:430:            std::fs::write(d.join(format!("cluster-{c:02}.gguf")),
drave-core/src/clusters.rs:433:        std::fs::write(d.join("mapping.tsv"), "\
drave-core/src/clusters.rs:477:        let d = std::env::temp_dir().join("drave_clusters_trou");
drave-core/src/clusters.rs:480:        std::fs::write(d.join("commun.ggu
… [2835 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"liste\" docs/theorie/modele-natif.md | grep -iE \"addition|somme|fusion|join|coalesc\" | head -20; echo \"=== A6.2 ===\"; grep -rn \"A6.2\" docs/pilotage/roadmap.md | head -5", "description": "Check model doc and roadmap for list fusion"}`

  ```
=== A6.2 ===
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (M0/M1, puis rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
220:8. **Les bloqués** : A3.4 ([Colab](../theorie/glossaire/entrees/colab-notebook-tunnel.md)), A5.4 ([FPGA](../theorie/glossaire/entrees/fpga.md)) ; A6.2 ([MoE](../theorie/glossaire/entrees/moe.md) local), B1.5 (corpus scientifique) — on prend la ligne
238:[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
256:[A3.4/A5.4/A6.2] starts at [A2.6]'s end
284:| **A2** | placer sur une machine : [KV](../theorie/glossaire/entree
… [295 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des outils : trace DRVF, rejeu forcé et perplexité

- **bash** `{"command": "./drave-core/target/release/drave --help 2>&1 | grep -nE \"trace|flux|ppl|lot|act-|ctx\" | head -40", "description": "Check engine CLI flags for traces and PPL"}`

  ```
4:note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
  ```

- **bash** `{"command": "grep -n \"Q8_0\\|q8_0\\|dequant\" src/gguf_min.py | head -20; echo \"=== python ===\"; python3 -c \"import numpy; print(numpy.__version__)\"", "description": "Check Q8 dequant support and numpy"}`

  ```
6:  - les tenseurs en F32 / F16 / Q8_0 / Q4_0 (suffisant pour étudier la structure),
30:GGML_Q8_0 = 8
32:_BLOCK = {GGML_Q4_0: (32, 18), GGML_Q8_0: (32, 34)}   # (valeurs/bloc, octets/bloc)
100:    def dequant(self, name: str) -> np.ndarray:
101:        """Retourne le tenseur en float32 (Q8_0/Q4_0 déquantifiés simplement)."""
113:            if t.ttype == GGML_Q8_0:
128:        """Niveaux entiers quantifiés AVANT mise à l'échelle (Q4_0 / Q8_0).
135:            raise NotImplementedError("niveaux bruts : Q4_0/Q8_0 seulement")
140:        if t.ttype == GGML_Q8_0:
=== python ===
2.5.3
  ```

- **bash** `{"command": "./drave-core/target/release/drave 2>&1 | head -30; echo \"=== rc=$? ===\"", "description": "Run engine without args for usage"}`

  ```
usage: drave <modele.gguf|dossier-de-clusters> [--matrix NOM] [--threads N]
       drave --drvm-inspect MODELE.drvm  en-tête, graphe et tenseurs DRVM
       drave <modele> --infer (--ids 1,2,3 | --prompt TEXTE | --ids-file F)
             [--n 32] [--temp 0] [--ctx 512] [--threads N]
       drave <modele> --ppl FICHIER-IDS [--ctx N] [--limit N] [--dense]
       drave --fusionner-trace T1 T2 [...] [--fusion-sortie F]
                                     fusionne des traces de plusieurs processus,
                                     ordonnées par le TEMPS MURAL, mesure la
                                     dérive des horloges et confronte les deux
                                     bouts de chaque lien. Ne charge aucun
                                     modèle.
       drave <modele> --reflexe-essai N [--ids-file F]
                                     RÉFLEXE (C8) : un modèle TRONQUÉ à L
                                     couches, tête appliquée à la fin de la
                                     plage. Mesure l'accord de sa décision avec
                                     celle du modèle entier, par profondeur :
                                     combien de couches pour
… [919 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '\"--trace-flux\"\\|\"--flux-forcer\"\\|\"--ppl\"\\|\"--lo\\b\\|--lot\\|\"--act-thresh\"\\|\"--ctx\"' drave-core/src/main.rs | head -20", "description": "Find flag parsing definitions"}`

  ```
651:        (opt.ppl, "--ppl"), (opt.infer, "--infer"),
1108:    // `--lot N > 1` n'est PAS une simple affaire de vitesse : le chemin par lots
1464:            "--ppl" => { o.ppl = true; o.ids_file = Some(suivant(i).clone()); 2 }
1543:            "--trace-flux" => { o.trace_flux = Some(suivant(i).clone()); 2 }
1544:            "--flux-forcer" => { o.flux_forcer = Some(suivant(i).clone()); 2 }
1611:            "--ctx" => { o.ctx = suivant(i).parse().unwrap(); o.ctx_impose = true; 2 }
1617:            "--lot" => { o.lot = suivant(i).parse().unwrap(); 2 }
1631:            "--act-thresh" => { o.act_thresh = suivant(i).parse().unwrap(); 2 }
5306:    // `--lot T` : préremplissage par LOTS sur le fil. La référence locale est
5472:mode de lot, le 4) : le lot part en f32 dense. À --lot 1, le mode choisi s'applique.");
8344:effective est W+D : ce modèle N'EST PLUS celui du fichier. Exige --lot 1.");
8952:        // mode 4 : `--flux-blocs --act-thresh 1.0 --lot 1` mourait).
  ```

- **bash** `{"command": "grep -n \"flux_forcer\" drave-core/src/main.rs | head -20; echo \"---\"; sed -n 8260,8300p drave-core/src/main.rs", "description": "Inspect flux-forcer loading and constraints"}`

  ```
1305:    flux_forcer: Option<String>,
1544:            "--flux-forcer" => { o.flux_forcer = Some(suivant(i).clone()); 2 }
1777:        trace_flux, trace_couches, flux_forcer, ..
1844:    if let Some(chemin) = flux_forcer.as_deref() {
6367:    if opt.trace_flux.is_some() || opt.flux_forcer.is_some() {
8206:        ppl_profil, lot, profil_neurones, neurones_sortie, trace_flux, trace_couches, flux_forcer,
8256:    if let Some(chemin) = flux_forcer.as_deref() {
---
                         r.listes.len() + r.listes_blocs.len());
                mdl.flux_force = Some(r);
            }
            Err(e) => eprintln!("[flux] lecture impossible de {chemin} : {e}"),
        }
    }
    if let Some(chemin) = trace_flux.as_deref() {
        match model::TraceFlux::nouveau(chemin, trace_couches.clone(), mdl.cfg.hidden,
                                        mdl.cfg.n_layer) {
            Ok(t) => { println!("[trace] flux enregistré dans {chemin}"); mdl.trace = Some(t); }
            Err(e) => eprintln!("[trace] impossible d'écrire {chemin} : {e}"),
        }
    }
    // Texte brut : les identifiants viennent du tokenizer du modèle, donc du
    // même découpage que celui qui a servi à l'ent
… [1346 caractères tronqués]
  ```

- **bash** `{"command": "mkdir -p work/coalescence && ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --tokenize --fichier data/wikitext2_test.txt --sortie work/coalescence/ids.txt 2>&1 | tail -3; wc -l work/coalescence/ids.txt 2>/dev/null; head -c 200 work/coalescence/ids.txt", "description": " … [46 caractères tronqués]`

  ```
85626 tokens écrits dans work/coalescence/ids.txt (vocabulaire du modèle : 151936)
réversibilité : texte reconstruit identique ✅ (359041 octets)
0 work/coalescence/ids.txt
198,284,8397,425,10965,465,284,14731,8397,425,10965,465,374,458,6364,4531,1154,12425,323,33496,12089,659,1260,1030,264,8640,569,12,31,39400,3476,389,279,12425,4013,576,8596,304,220,17,15,15,15,659,109
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl work/coalescence/ids.txt --limit 64 --ctx 64 --lot 1 --threads 4 2>&1 | tail -8", "description": "Baseline perplexity with 64 tokens"}`

  ```
paires (poids × activation) par token : attention 44.7 M · experts 0.0 M · partagé 454.9 M · scores 11 K · total 499.7 M
    occupation des poids : 99.2 % de non-nuls (489995762 sur 493961216) — attention 99.1 % · experts 0.0 %
    ⇒ si la représentation était CREUSE (non-nuls × activations vivantes, hypothèse) : 495.6 M paires par token au lieu de 499.6 M (÷1.01)
    dont en listes (une paire y est un événement) : 0.0 M — le reste est dense (déquantifié ou f32)
    part de l'attention dans le flux total : 9.0 %
    postes (ms/token) : projets-attn 4.16 | rope 0.66 | attention 5.36 | proj+mlp 45.83 | somme 56.01 | reste (tête + échantillonnage) 10.93
    dont tête de sortie 12.45 | notation log-sum-exp 1.31 (le reste du « reste » n'est pas chronométré)
    dont attention : scores 0.16 | softmax 0.10 | somme pondérée + écriture KV 5.10
[stderr]

real	0m5,605s
user	0m24,166s
sys	0m0,570s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for th in 0 0.05; do echo \"=== thresh $th ===\"; ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl work/coalescence/ids.txt --limit 64 --ctx 64 --lot 1 --threads 4 --act-thresh $th 2>&1 | grep -iE \"perplexité|pa … [84 caractères tronqués]`

  ```
=== thresh 0 ===
      63 tokens notés — perplexité cumulée 27.496  (14.7 tok/s)
=== perplexité 27.4964 sur 63 tokens (0 événements, 4.3 s) ===
    paires (poids × activation) par token : attention 44.7 M · experts 0.0 M · partagé 454.9 M · scores 11 K · total 499.7 M
=== thresh 0.05 ===
      63 tokens notés — perplexité cumulée 4532.741  (7.7 tok/s)
=== perplexité 4532.7413 sur 63 tokens (439003095 événements, 8.2 s) ===
    paires (poids × activation) par token : attention 39.9 M · experts 0.0 M · partagé 398.6 M · scores 11 K · total 438.5 M
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl work/coalescence/ids.txt --limit 64 --ctx 64 --lot 1 --threads 4 --act-thresh 0 --trace-flux work/coalescence/base0.drvf 2>&1 | grep -iE \"perplexité|trace\"; … [80 caractères tronqués]`

  ```
[trace] flux enregistré dans work/coalescence/base0.drvf
      63 tokens notés — perplexité cumulée 27.496  (15.1 tok/s)
[trace] 3072 listes · 2750739 neurones actifs · 8 Mo
=== perplexité 27.4964 sur 63 tokens (0 événements, 4.2 s) ===
-rw-r--r--. 1 stephane stephane 8295241 24 nov 20:18 work/coalescence/base0.drvf
[stderr]

real	0m5,591s
user	0m24,418s
sys	0m0,564s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl work/coalescence/ids.txt --limit 64 --ctx 64 --lot 1 --threads 4 --act-thresh 0 --flux-forcer work/coalescence/base0.drvf 2>&1 | grep -iE \"perplexité|flux|ma … [93 caractères tronqués]`

  ```
[flux] rejeu depuis work/coalescence/base0.drvf : 3072 listes enregistrées
      63 tokens notés — perplexité cumulée 27.496  (15.6 tok/s)
  rejeu             : 3072 listes servies, 0 manquantes
=== perplexité 27.4964 sur 63 tokens (0 événements, 4.0 s) ===
    part de l'attention dans le flux total : 9.0 %
[stderr]

real	0m8,984s
user	0m39,010s
sys	0m2,154s
  ```

- **bash** `{"command": "sed -n 45,120p tools/flux_codec.py", "description": "Read DRVF v2 encoder reference"}`

  ```
for i, v in actifs:
            if version == 1:
                out += PAIRE_V1.pack(i, v)
            else:
                ecart = i - prev
                if ecart < 255:
                    out += PAIRE_V2.pack(ecart, v)
                else:
                    out += bytes([255]) + struct.pack("<H", i) + struct.pack("<h", v)
                prev = i
    out += FIN.pack(0xFFFF)
    return bytes(out)


def decoder(blob):
    magie, version, n_layer, hidden = ENTETE.unpack_from(blob, 0)
    assert magie == MAGIE, "magie absente"
    assert version in (1, 2, 3), f"version {version} inconnue (ce lecteur lit la 1, la 2 et la 3)"
    off = ENTETE.size
    listes = []
    while True:
        if off + FIN.size > len(blob):
            break                      # fin de fichier : la sentinelle est optionnelle
        couche, = FIN.unpack_from(blob, off)
        if couche == 0xFFFF:
            break
        couche, pos, n, echelle = LISTE.unpack_from(blob, off)
        off += LISTE.size
        actifs = []
        prev = 0
        echelles = None
        if version == 3:
            # v3 : nombre de blocs u32 · échelles f16 · paires (écart u8, valeur i8)
            n_blocs, = struct
… [1490 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de coalescence (bucket + addition) et de son banc

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_flux.py", "content": "#!/usr/bin/env python3\n\"\"\"Coalescence d'un flux d'événements AVANT SORTIE : regrouper des adresses\nvoisines et ADDITIONNER leurs valeurs, puis émettre un seul événement.\n\nLe problème\n------ … [10693 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/coalescence_flux.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport re\np='tools/coalescence_flux.py'\ns=open(p).read()\n\ns=s.replace('''def erreur(liste):\n    \"\"\"(L2, L1, masse) de la liste reconstruite, en unités de l'activation.\"\"\"\n    l2 = l1 = masse = 0.0\n     … [5400 caractères tronqués]`

  ```
ok
work/coalescence/base0.drvf : 3072 listes · 24 couches · 896 cachés · 8295241 octets
règle           w      évén. évén./réf     octets oct./réf  annulés  déplacés    L2 rel    masse
base            1    2750739    1.0000    8295241   1.0000        0         0    1.0000 1.000000
base            2    1375916    0.5002    4170772   0.5028      672   1375119    0.9960 0.953323
base            4     688019    0.2501    2107081   0.2540      433   2062675    0.9965 0.837461
base            8     344041    0.1251    1075147   0.1296      184   2406699    0.9876 0.762779
max             2    1375916    0.5002    4170772   0.5028      672   1374151    0.9960 0.953323
max             4     688019    0.2501    2107081   0.2540      433   2062287    0.9965 0.837461
max             8     344041    0.1251    1075147   0.1296      184   2406514    0.9876 0.762779
sans-addition   2    1376252    0.5003    4171780   0.5029        0         0    0.9586 2.423894
sans-addition   4     688128    0.2502    2107408   0.2541        0         0    0.9094 3.082550
sans-addition   8     344064    0.1251    1075216   0.1296        0         0    0.8546 3.579534
hasard          2    1375418    0.5000    416
… [245 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'tools')\nimport coalescence_flux as cf\nn,h,v,l = cf.lire('work/coalescence/base0.drvf')\nmx = max(abs(x) for _,_,_,a in l for _,x in a)\nprint(\"max |v| =\", mx, \"n listes\", len(l) … [312 caractères tronqués]`

  ```
max |v| = 32767 n listes 3072
echelles distinctes 2959 exemples [4.5e-05, 0.000311, 0.000251, 0.000279, 0.000498]
3734:fn poser_niveaux(mdl: &mut model::Model, abits: u32, source: &str) {
3735-    if abits > 16 {
3736-        eprintln!("[activation] --abits {abits} demandé ({source}) : borné à 16 (32 767 \
3737-niveaux), la borne du stockage i16 des activations quantifiées. Au-delà, les valeurs \
3738-étaient silencieusement saturées et le calcul faux d'un facteur 2^(abits-16).");
3739-    }
3740-    mdl.act_levels = niveaux_activation(abits);
3741-}
3742-
3743-fn appliquer_quantification(mdl: &mut model::Model, opt: &Options) {
3744-    let abits = if opt.abits_impose { opt.abits } else { 8 };
3745-    poser_niveaux(mdl, abits, "modes flux");
3746-    mdl.act_thresh = opt.act_thresh;
1346:    ctx: usize, threads: usize, abits: u32, dense: bool, auto: bool,
1347:    /// Vrai si `--ctx`, `--threads` ou `--abits` ont été donnés : leurs défauts
1350:    ctx_impose: bool, threads_impose: bool, abits_impose: bool,
1433:        hebb_out: String::from("hebb.bin"), keep: 1.0, abits: 8,
1613:            "--abits" => { o.abits = suivant(i).parse().unwrap(); o.abits_impose = true; 2 }
1772:  
… [381 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 3715,3735p drave-core/src/main.rs; grep -n \"fn niveaux_activation\" -A 8 drave-core/src/*.rs", "description": "Read activation levels function"}`

  ```
/// Applique les réglages de quantification de la ligne de commande à un modèle
/// des chemins FLUX. Ils étaient ignorés dans `--flux-serveur` et
/// `--ppl-reparti` : un `--act-thresh 0,05` n'y changeait rien, et le mode
/// « listes » transportait donc une liste PLEINE au lieu d'une liste creuse —
/// le défaut « le drapeau est analysé mais jamais appliqué », déjà vu cinq fois.
/// Niveaux d'activation pour `--abits N`, **bornés à ce que le stockage accepte**.
///
/// Les activations quantifiées circulent en `i16` (les noyaux d'experts prennent
/// `&[i16]`) et les conversions saturent à ±32 767. Au-delà de 16 bits, les
/// valeurs quantifiées dépassent cette borne : elles étaient SILENCIEUSEMENT
/// ramenées à 32 767, ce qui revient à diviser l'activation par 2^(abits−16) —
/// mesuré sur V4.1 : `--abits 16` donne 12 889 de perplexité, `--abits 24` en
/// donne 127 496 (10× pire), sans un mot. On borne donc, et on le DIT.
fn niveaux_activation(abits: u32) -> f32 {
    let abits = abits.clamp(1, 16);
    ((1u32 << (abits - 1)) - 1) as f32
}

/// Applique `--abits` en le bornant, en ANNONÇANT la borne.
fn poser_niveaux(mdl: &mut model::Model, abits: u32, source: &str) {
    if ab
… [623 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"poser_niveaux\" drave-core/src/main.rs; echo \"---\"; sed -n 8230,8260p drave-core/src/main.rs", "description": "Trace PPL activation level defaults"}`

  ```
1818:    poser_niveaux(&mut mdl, abits, "inférence");
3734:fn poser_niveaux(mdl: &mut model::Model, abits: u32, source: &str) {
3745:    poser_niveaux(mdl, abits, "modes flux");
8289:    poser_niveaux(&mut mdl, abits, "perplexité");
8693:        // au-delà de 16 bits, on borne (et `poser_niveaux` le DIT)
---
            // `--depuis N` : on charge N jetons de plus que la limite, pour que
            // le premier jeton noté ait un contexte complet (voir plus bas).
            .take(limit.saturating_add(depuis))
            .collect()
    };
    // Garde-fou : des identifiants hors vocabulaire signifient qu'on nourrit le
    // modèle avec le découpage d'un AUTRE modèle. La perplexité ne mesurerait
    // alors que l'absurdité de l'entrée — vérifié : 42 127 au lieu de 11.
    if let Some(v) = vocab {
        if let Some(&mauvais) = ids.iter().find(|&&i| i as usize >= v) {
            panic!("identifiant {mauvais} ≥ vocabulaire du modèle ({v}) : \
                    ce fichier de jetons vient d'un autre tokenizer");
        }
    }
    if !idfile.is_empty() {
        println!("{idfile} : {} tokens, fenêtres de {ctx}", ids.len());
    }

    let mut mdl = match g_drvm {
        Some(
… [717 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, collections\nsys.path.insert(0,'tools')\nimport coalescence_flux as cf\nn,h,v,l = cf.lire('work/coalescence/base0.drvf')\nc=collections.Counter()\nfor couche,pos,ech,a in l:\n    m=max((abs(x) for _,x i … [309 caractères tronqués]`

  ```
max par liste : [(32767, 3072)]
exemple 0 1 4.5375396439339966e-05 887 32767
  ```

- **bash** `{"command": "grep -n \"abits\" drave-core/src/main.rs | sed -n 1,30p; echo \"---\"; sed -n 8278,8292p drave-core/src/main.rs", "description": "Find PPL abits default assignment"}`

  ```
1346:    ctx: usize, threads: usize, abits: u32, dense: bool, auto: bool,
1347:    /// Vrai si `--ctx`, `--threads` ou `--abits` ont été donnés : leurs défauts
1350:    ctx_impose: bool, threads_impose: bool, abits_impose: bool,
1433:        hebb_out: String::from("hebb.bin"), keep: 1.0, abits: 8,
1613:            "--abits" => { o.abits = suivant(i).parse().unwrap(); o.abits_impose = true; 2 }
1772:        flux, session, chat, ctx: ctx_opt, threads: threads_opt, abits: abits_opt,
1773:        ctx_impose, threads_impose, abits_impose, dense, auto, q4, b6, attn_sinks_impose,
1787:    let abits = if abits_impose { abits_opt } else { 8 };
1818:    poser_niveaux(&mut mdl, abits, "inférence");
3720:/// Niveaux d'activation pour `--abits N`, **bornés à ce que le stockage accepte**.
3725:/// ramenées à 32 767, ce qui revient à diviser l'activation par 2^(abits−16) —
3726:/// mesuré sur V4.1 : `--abits 16` donne 12 889 de perplexité, `--abits 24` en
3728:fn niveaux_activation(abits: u32) -> f32 {
3729:    let abits = abits.clamp(1, 16);
3730:    ((1u32 << (abits - 1)) - 1) as f32
3733:/// Applique `--abits` en le bornant, en ANNONÇANT la borne.
3734:fn poser_niveaux(mdl: &mut model::Model, 
… [1655 caractères tronqués]
  ```

