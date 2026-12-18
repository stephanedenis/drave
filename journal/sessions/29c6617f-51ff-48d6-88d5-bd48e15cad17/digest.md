# Session DSH — relecture

- identifiant : `29c6617f-51ff-48d6-88d5-bd48e15cad17`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:12:10
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.

OBJECTIF : auditer les documents vivants hors pilotage mis à jour, corriger uniquement les faits manifestement périmés/contradictoires, et lister les cas ambigus. Lis d'abord `docs/pilotage/en-cours.md` (résumé) et `docs/pilotage/roadmap.md` (index), puis cherche dans `docs/` (hors `docs/archive/`) les affirmations périmées connues : « 49 fiches », « 65 arêtes », « 112 portes » quand le disque en a 113, « 158 docs » quand il y en a 162, « 4/4 cartes en JTAG » (état 14/12 : 3/4), « 701 tests » / « porte 124 » / « vagues 1–9 » pour I13 (état : 713 tests, porte 128, vagues 1–10), « 6 fiches I »/« 12 fiches I » (13 fiches I01–I13), « 34 M RoPE à recharger » (rechargé dans `reports/rapport-palier1-critere-v4-confirmation.md` : refusé R2 0,0920, verdict inchangé), « 27/10 » dans les renvois de `manques.md` (désormais daté 18/12), nombres de portes/fiches/docs obsolètes, liens/renvois vers des sections supprimées de roadmap.md (les pages de programme sont maintenant `roadmap-a-moteur.md`, `roadmap-b-intelligence.md`, `roadmap-n-natif.md`, `roadmap-r-lecteur.md`). Vérifie aussi `reports/README.md` et `reports/INDEX.md` contre le disque (utilise `python3 tools/index_reports.py` seulement si nécessaire — attention : ne modifie pas `reports/INDEX.md` si cela change trop ; tu peux le régénérer si l'outil est prévu pour ça et si le diff reste cohérent, signale-le).

FICHIERS AUTORISÉS EN ÉDITION : documents vivants de `docs/` HORS : `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap*.md`, `docs/pilotage/backlog/**`, `docs/pilotage/manques.md`, `docs/pilotage/references-non-regression.md`, `docs/pilotage/programme-i.md`, `docs/pilotage/programme-r.md`, `AGENTS.md`, `docs/README.md`, `journal/**`, `tools/**`, `reports/**` (sauf `reports/README.md` et `reports/INDEX.md` si nécessaire et justifié). Les documents datés (`Document daté`) ne se réécrivent pas s'ils sont explicitement des instantanés historiques : signale seulement s'ils contiennent un renvoi cassé. Ne commite pas, ne fais pas `git add`. Ne modifie pas la sémantique des mesures ni les chiffres historiques datés ; corrige seulement les compteurs/renvois/états actuels.

LIVRABLE : diff (noms de fichiers + résumé des corrections), liste des cas ambigus laissés, puis exécuter `python3 tools/revue_documentation.py`, `python3 tools/taille_documents.py`, `bash tools/porte-tableaux.sh` et rendre leurs codes + dernières lignes. Si tu ajoutes/supprimes un fichier, ne le fais pas (pas de nouveaux docs). Contrôle négatif : vérifie qu'aucune correction n'introduit de lien cassé ni ne dépasse un budget.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
1. fait — nombre de corrections ; 2. fichiers — chemins ; 3. mesure — commandes + codes ; 4. contrôle négatif — ce qui a été vérifié/refusé ; 5. ce qui pourrait le rendre faux ; 6. limites — cas ambigus laissés ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
Your parent agent id is "40e0ebff-e131-4bc9-8561-8c483e28d8b8". Before you finish, send your result to that agent with send_message({ agent_id: "40e0ebff-e131-4bc9-8561-8c483e28d8b8", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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
   **Carte des projets et de leurs statuts : [`../Panini/ECOSYSTEME.md`](../Panini/ECOSYSTEME.md)** (source unique côté Panini).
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

⏵ Lecture de l'état courant et de l'index roadmap avant audit.

- **bash** `{"command": "ls && echo \"---\" && ls docs docs/pilotage && echo \"---\" && wc -l docs/pilotage/en-cours.md docs/pilotage/roadmap.md", "description": "Lister racine, docs et pilotage"}`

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
lig-fr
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

docs/pilotage:
backlog
chantiers.md
en-cours.md
interlingua-6-chantiers.md
manques.md
natif-plan.md
plan-interactions.md
plans-tarif.md
plan-travail.md
programme-i.md
programme-r.md
README.md
references-non-regression.md
roadmap-a-moteur.md
roadmap-b-intelligence.md
roadmap.md
roadmap-n-natif.md
roadmap-r-lecteur.md
semaine-2.md
semaine-autonome.md
utilisation.md
---
   97 docs/pilotage/en-cours.md
  147 docs/pilotage/roadmap.md
  244 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-18, 11 h 10 HNE (**I13 Interlingua vagues 1–10** 713 tests / porte 128 ; **A6.2** routage appris ÷2 vs top-2 ; **N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N2** porte 2,6835, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; **backlog** 50 fiches / 68 arêtes / frontière 3 ; **roadmap découpée** en pages A/B/N/R)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: > **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
7: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.
8: 
9: ## Sessions en cours
10: 
11: ### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*
12: 
13: - **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
14: - **Rôle** : pilotage documentaire, sim
… [9478 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — le plan unique
2: 
3: > **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur),
4: > **I** (interactions) et les lignes **S** (structures), **L** (langue), **D** (données). L'ordre
5: > se décide par la **valeur** et les **dépendances**, jamais par une date. Ce document est
6: > l'**index** : les chiffres et le détail vivent dans les fiches `reports/` et les pages de
7: > programme ; l'**état courant** est [`en-cours.md`](en-cours.md). **Charger** une section ou une
8: > page de programme, jamais tout le plan.
9: 
10: > **Détail par programme** : [A — moteur](roadmap-a-moteur.md) · [B — intelligence](roadmap-b-intelligence.md) ·
11: > [N — natif](roadmap-n-natif.md) · [R — lecteur](roadmap-r-lecteur.md) · [I — interactions](programme-i.md).
12: > **Backlog** : [`backlog/index.md`](backlog/index.md) · [graphe](backlog/dependances.md) ·
13: > **carte** : [`chantiers-decision.svg`](../schemas/chantiers-decision.svg).
14: > **Histoire** : [`roadmap-detail-2026-10-29.
… [13799 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des affirmations périmées dans docs hors archive.

- **bash** `{"command": "grep -rnE \"49 fiches|65 arêtes|65 aretes|112 portes|158 (docs|documents)|4/4 JTAG|701 tests|porte[^a-z0-9-]*124|vagues 1[–-]9|6 fiches I|12 fiches I|I01[–-]I12|I01-I12|34 M( | )RoPE|34 M\" docs --include=\"*.md\" --exclude-dir=archive | head -100", "description": "Chercher affirmations … [29 caractères tronqués]`

  ```
docs/pilotage/backlog/N2-distillation.md:46:2,9612**, **142 M lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M init palier 1
docs/pilotage/backlog/N4-usage-sft.md:18:**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) : 27/40 (lr 1e-4) et 31/40 (lr 2e-4)** ; base 0/40 ; **40/40** sur l'échantillon vu ; **0 overlap** ; **exact 0/40** : l'arrêt n'est pas appris (pas de jeton de fin dans la cible). N4.8 (34 M `prof20k`, 0/40) : init absente, non rejouée. Les 5 échecs du 142 M sont accentués (`île` 1/4) ([fiche](../../../reports/rapport-n4-consignes-142m.md)).
docs/pilotage/backlog/N4-usage-sft.md:31:**15/12** : terminateur `\n` — **exact 35/40** au 142 M q28 (0/40 sans), **28/40** au 34 M pré-entraîné, 40/40 vus, rejeu identique ; **règles inédites 0/20** (négatif zéro-shot) ([fiche](../../../reports/rapport-n4-9-terminateur.md)). **N4.10** (15/12) : **split par règle** — 2 règles vues (1 000 paires) → 20/20 et 98/98 exacts sur elles ; **2 règles tenues → 0/20 et 0/98** (zéro-shot) ; toutes règles 16/20, 19/20, 98/98 ([fiche](../../../reports/rapport-n4-10-split-regles.md)).
… [7959 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"27/10\" docs --include=\"*.md\" --exclude-dir=archive | head -50; echo \"---roadmap refs---\"; grep -rnE \"roadmap\\.md#\" docs --include=\"*.md\" --exclude-dir=archive | head -80", "description": "Chercher 27/10 et renvois roadmap.md#"}`

  ```
docs/methode/modularisation.md:49:**Mise à jour du 27/10** : `tools/docwatch/` est le premier sous-module. C'est une
docs/methode/organisation-du-depot.md:16:| `REPRISE.md` | la **check-list de démarrage** : quoi lire, quoi vérifier, les pièges, où écrire | revu le 27/10 |
docs/pilotage/README.md:29:[`utilisation.md`](utilisation.md) (27/10), [`chantiers.md`](chantiers.md) (02/11),
docs/pilotage/manques.md:8:> **Note.** Le registre historique **M1–M9 / N1–N5** du 27/10 (moteur, modèle, architecture) a été
docs/produit/README.md:1107:| **l'ancien constat « pas de produit »** (27/10) | [`docs/pilotage/utilisation.md`](../pilotage/utilisation.md) |
docs/README.md:45:| [`pilotage/utilisation.md`](pilotage/utilisation.md) | ce qui marche aujourd'hui *(daté 27/10)* |
---roadmap refs---
  ```

- **bash** `{"command": "find docs -name \"*.md\" -not -path \"docs/archive/*\" | sort; echo \"---count---\"; find docs -name \"*.md\" -not -path \"docs/archive/*\" -not -name \"README.md\" | wc -l; echo \"---reports---\"; ls reports | head; wc -l reports/README.md reports/INDEX.md", "description": "Lister docs … [22 caractères tronqués]`

  ```
docs/implantation/adaptateurs-i12.md
docs/implantation/banc-lecture.md
docs/implantation/bloc-code.md
docs/implantation/bloc-linguistique.md
docs/implantation/bloc-maths.md
docs/implantation/bloc-tableaux.md
docs/implantation/configuration-nvme-raid-amd.md
docs/implantation/contexte-long.md
docs/implantation/convertisseur.md
docs/implantation/corpus-gele.md
docs/implantation/diehl-cook.md
docs/implantation/document-graph.md
docs/implantation/encodeur-visuel.md
docs/implantation/format-clusters.md
docs/implantation/format-flux.md
docs/implantation/format-liste-h.md
docs/implantation/format-rsn.md
docs/implantation/lecteur-controleur.md
docs/implantation/llm-externe.md
docs/implantation/modele-natif-3-niveaux.md
docs/implantation/moteur-de-pensee.md
docs/implantation/numa-segregation.md
docs/implantation/pipeline-lecture.md
docs/implantation/plan-4-fpga-40g.md
docs/implantation/strategies-fpga.md
docs/implantation/tete-balayage.md
docs/implantation/tokenisation.md
docs/methode/chantier-autonome.md
docs/methode/contexte.md
docs/methode/continuite.md
docs/methode/echantillonnage-vdc.md
docs/methode/illustrations.md
docs/methode/miroir.md
docs/methode/mission.md
docs/methode/modularisat
… [21745 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Balayage élargi des compteurs, renvois et outils de vérification.

- **bash** `{"command": "grep -rnE \"JTAG|4/4|3/4\" docs --include=\"*.md\" --exclude-dir=archive | grep -v \"backlog/\" | head -60; echo \"---manques---\"; grep -rn \"manques\" docs --include=\"*.md\" --exclude-dir=archive | head -60", "description": "Chercher JTAG et renvois manques"}`

  ```
docs/pilotage/plan-interactions.md:19:5. **Refus nommés** : console → code 0/3/4/5/1 ; HTTP → 200/400/413/422/503/500 ; JSON
docs/pilotage/plan-interactions.md:197:| V0 | I01, I02, I03, I05, I10 | ✅ mesurées | formats 144/144 miroir, 24/24 invariance, sonde 0,1667 ; 12 actions, parité 12/12, 8/8 refus ; 36 demandes, 12 confirmations, invariance 12/12 ; 9 modules, routage 9/9, substitution 18/18 ; parité console/API 12/12, refus 4/4, sécurité 15/15 |
docs/pilotage/plan-interactions.md:198:| V1 | I11, I04, I07 | ✅ mesurées | morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête, parité 3/3 ; 10/10 exécutions, effets/idempotence 10/10, annulations 4/4, refus 7/7 ; invariance 12/12, sonde format 0,1667 (fuite 1,0), classe 1,0 (mélangée 0,0), actions 36/36 ; robustesse 72 surfaces ×5 = 360, sonde 0,1667 |
docs/pilotage/plan-interactions.md:218:**Vague 26 (16/12)** : A294/A298 fuzz socle diff/lire 150 appels + 2 bugs corrigés (surrogates) ;  A291/A297 fuzz événements sessions + 3 bugs corrigés ; A295 fuzz routeur seed 2 300 requêtes ; A294/A296 en cours ;  A285/A286 HTTP brut 21 requêtes + fermeture client sans traceback (4 tests) ;  A282/A283 fuzz `formats.rendre` 900 appe
… [14959 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"49 fiches|65 arêtes|65 aretes|112 portes|158 docs|158 documents|701 tests|porte 124|vagues 1|6 fiches|12 fiches|13 fiches|I01|I12|I13|Interlingua\" reports/README.md reports/INDEX.md docs --include=\"*.md\" --exclude-dir=archive | grep -v \"backlog/\" | head -100", "descript … [40 caractères tronqués]`

  ```
reports/INDEX.md:340:| [rapport-i01-formats.md](rapport-i01-formats.md) | I01 — BlocFormat : 6 formats, miroir 144/144, invariance 24/24, sonde de format au hasard |
reports/INDEX.md:358:| [rapport-i12-adaptateurs-fichiers.md](rapport-i12-adaptateurs-fichiers.md) | I12 (partiel) — Adaptateurs fichiers et OntoWave : 24 tests, 10/10 objets fidèles, 42 fichiers / 9 304 octets |
reports/INDEX.md:359:| [rapport-i12-adaptateurs.md](rapport-i12-adaptateurs.md) | I12 (partiel) — Réseau, sessions, rôles et persistance : jeton 5/5, quota 4/4, sessions 11/11, multi-utilisateurs 8/8, TLS 3/3, persistance 5/5, sessions persistées 8/8 |
reports/INDEX.md:360:| [rapport-i12-comptes.md](rapport-i12-comptes.md) | Rapport I12 — comptes persistants + administration |
reports/INDEX.md:361:| [rapport-i12-file-execution.md](rapport-i12-file-execution.md) | I12 — File d'exécution durable (A305) |
reports/INDEX.md:362:| [rapport-i12-fuse.md](rapport-i12-fuse.md) | Rapport I12 — adaptateur FUSE noyau minimal (lecture seule) |
reports/INDEX.md:363:| [rapport-i12-parcours.md](rapport-i12-parcours.md) | Rapport I12 — parcours d'intégration de bout en bout (A309) |
reports/INDEX.md:364:| [rapport-i12-tls-mtls.m
… [15649 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo \"---\"; git log --oneline -3; echo \"---docs---\"; ls tools | head -50", "description": "Vérifier état git et liste outils"}`

  ```
---
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
ce89e8c64 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
7e0dfafc9 Clôture session e860c41f — rapport de session final (archive)
---docs---
a62_routage_appris.py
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
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_modele.py
banc_palier1_critere.py
banc_palier1_critere_v3.py
banc_palier1_critere_v4.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
banc_rag_contenu.py
banc_rag.py
banc_semantique.py
banc_trois_mondes.py
bench_l
… [131 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des documents candidats et exécution des contrôles de base.

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"EXIT=$?\"", "description": "Lancer la revue de documentation (base)", "timeoutMs": 120000}`

  ```
revue de documentation · 1143 fiche(s) · 1620 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
EXIT=0
  ```

- **bash** `{"command": "python3 tools/taille_documents.py; echo \"EXIT=$?\"; echo \"---tableaux---\"; bash tools/porte-tableaux.sh; echo \"EXIT=$?\"", "description": "Lancer taille documents et porte tableaux", "timeoutMs": 120000}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2779    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2155    148   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T
… [760 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md</path>
<type>file</type>
<content>
1: # Interlingua sémantique Drave/Panini-FS — plan des 6 chantiers
2: 
3: > **But** : rendre le modèle natif capable d'opérer **tous les formats, actions et interactions**
4: > comme un locuteur opère plusieurs langues — un **sens neutre**, N projections, N modules
5: > vérifiés. **Panini-FS n'est pas un compresseur** : c'est une représentation neutre,
6: > modulable, adressée par contenu (objets, annotations multiples, dictionnaire, provenance,
7: > patches, versions). La compression est au mieux un effet secondaire, jamais le critère.
8: > **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
9: > · **Vague 1** : C1 interlingua, C3 corpus/gold, C5 Panini hub, C6 boucle vérification.
10: 
11: ## Ce qui existe et ce qui manque
12: 
13: Le Programme I est clos : 6 formats, 12 actions, 3 surfaces, 34 commandes, socle I06/I08,
14: adaptateurs I12 (fichiers/FUSE/OntoWave/file/sessions/comptes/TLS), 577 tests. Le système
15: **symbolique** opère les formats/actions/interactions ; le **modèle natif** (`drave-n0`) est
16:
… [7452 caractères tronqués]
  ```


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
… [18038 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la classification documentaire et des index (docs, pilotage, reports).

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md</path>
<type>file</type>
<content>
1: # La documentation de Drave — la carte
2: 
3: > **`docs/` dit ce qui reste vrai** (méthode, état, théorie, implantation) ; les **chiffres** sont dans
4: > [`reports/`](../reports/), le **récit daté** dans [`journal/`](../journal/). Un tableau de mesures dans `docs/`
5: > **déménage** dans `reports/`.
6: 
7: > **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), la
8: > [roadmap](pilotage/roadmap.md) § « Lire les identifiants », l'**état** [`pilotage/en-cours.md`](pilotage/en-cours.md).
9: > **Chargement facultatif** : un document par tâche.
10: 
11: ## Méthode — comment on travaille
12: 
13: | document | pour quoi |
14: |---|---|
15: | [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
16: | [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
17: | [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
18: | [`methode/rangement.md`](methode/rangement.md) | les dossiers et la revue |
19: | [`methode/organisation-du-depot.md`](methode/organisation-du-depot.m
… [10502 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md</path>
<type>file</type>
<content>
1: # Le dossier pilotage — carte et ordre de lecture
2: 
3: > **Ce que ce dossier est.** Le **pilotage** du projet : l'état courant, l'ordre des chantiers,
4: > le plan de travail multi-sessions, les relations entre chantiers, les contrats du backlog, les
5: > manques et les références de non-régression. **Ce n'est pas** la documentation de conception
6: > (celle-ci est dans `docs/theorie/`, `docs/implantation/`, `docs/methode/`) ni les résultats
7: > (`reports/`) ni le récit (`journal/`).
8: >
9: > **Machine** : une seule ; plusieurs sessions travaillent en parallèle sur le même arbre de
10: > travail. Les territoires et la surveillance sont dans [`plan-travail.md`](plan-travail.md) ; le
11: > registre des ressources machine (GPU, CPU, RAM, IO) et son protocole sont au **§ 10** du même
12: > plan, outillé par `tools/ressources.py`.
13: 
14: ## L'ordre de lecture
15: 
16: | ordre | document | ce qu'il répond | quand le lire |
17: |---|---|---|---|
18: | 1 | [`en-cours.md`](en-cours.md) | que se passe-t-il **maintenant** ? | au début de chaque session |
19: | 2 | [`roadma
… [4085 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"Document daté|Document date|> \\*\\*Date|Date\\*\\* *:\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80; echo \"---datés---\"; grep -rln \"DATÉ\\|daté\\|Date\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80" … [47 caractères tronqués]`

  ```
docs/methode/rangement.md:60:> **Document daté — dernière vérification : AAAA-MM-JJ.**
docs/methode/modularisation.md:3:> **Document daté — dernière vérification : 2026-10-27.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
docs/methode/contexte.md:54:Les documents **datés** (« Document daté » en [tête](../theorie/glossaire/entrees/tete.md)) ne se chargent **jamais**
docs/pilotage/chantiers.md:10:> **Document daté — dernière vérification : 2026-11-02. Résumé —** la vue d'ensemble des chantiers au
docs/pilotage/plan-travail.md:9:> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
docs/pilotage/semaine-autonome.md:11:> **Document daté — dernière vérification : 2026-11-14. Résumé —** le plan et le bilan du chantier autonome
docs/pilotage/interlingua-6-chantiers.md:8:> **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
docs/pilotage/manques.md:3:> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas
docs/implantation/convertisseur.md:3:> **Document daté — dernière vérification : 2026-10-27.** Plan, note ou étude d'un chanti
… [2033 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/revue_documentation.py; echo \"---\"; sed -n '1,120p' reports/README.md", "description": "Lire l'outil de revue et reports/README"}`

  ```
#!/usr/bin/env python3
"""revue_documentation.py — LA REVUE DE FIN DE SOUS-CHANTIER (AGENTS.md §4).

Ce qu'elle vérifie, et qu'il faut corriger AVANT le commit de clôture :
  1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
  2. structure  : les sept chantiers de en-cours.md ont leur entrée, leur état et leur fiche ;
  3. annotation : les liens relatifs des docs/ et reports/ résolvent, et leur libellé ne
     ment pas sur la cible ; les sources externes sont citées ;
  4. fraîcheur  : en-cours.md date du dernier commit, ET aucun fait n'a été commité après
     le dernier état (comparaison de commits, pas de dates : voir verifie_etat_a_jour.py) ;
  5. cohérence  : la synthèse (index.md) liste les huit chapitres, le chapitre 7 et B10–B12 ;
     les compteurs de la page d'état sont ceux du disque (portes, chapitres, fiches, docs) ;
  6. vocabulaire : « jeton » ne désigne **jamais** la représentation sémantique neutre (RSN) ;
  7. navigation : aucun document vivant n'est orphelin, et aucun chemin en code inline
     ne pointe vers un fichier absent (hors gabarits `AAAA`, `<...>`, `*`).

Sortie : un rapport lisible, code 0 si tout passe, 1 sinon (u
… [22650 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche ciblée des compteurs I, JTAG 4/4 et liens roadmap obsolètes.

- **bash** `{"command": "grep -rnE \"701|porte[^a-z-]*124|vagues? 1[–-]9|1[–-]9.*vague|650|577 tests|6 fiches|12 fiches|13 fiches|34 M RoPE|RoPE à recharger|pas de produit|4/4.*JTAG|JTAG.*4/4\" docs reports/README.md reports/INDEX.md --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -100", … [56 caractères tronqués]`

  ```
docs/pilotage/backlog/index.md:99:**13 fiches.** La charte est [`../programme-i.md`](../programme-i.md), le plan détaillé
docs/pilotage/backlog/A5.4-fpga.md:135:  **4/4 cartes** en JTAG (`1-3.1`…`1-3.4`, IDCODE `0x029070dd`) — le port `1-3.2` est revenu
docs/pilotage/backlog/I13-interlingua-semantique.md:82:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
docs/pilotage/backlog/dependances.md:52:| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la recette | porte propre **2,6835** (reste 0,1835) ; palier 1 v4 non validé ; 34 M RoPE à recharger |
docs/pilotage/interlingua-6-chantiers.md:14:adaptateurs I12 (fichiers/FUSE/OntoWave/file/sessions/comptes/TLS), 577 tests. Le système
docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées
… [6886 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"roadmap[^)]*§|roadmap\\.md|roadmap-[a-z]\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -120", "description": "Chercher renvois aux sections roadmap"}`

  ```
docs/schemas/README.md:97:[`roadmap-gantt-2026-11-25.md`](../archive/roadmap-gantt-2026-11-25.md).
docs/methode/resultats.md:30:| `docs/pilotage/roadmap.md` | la **ligne de roadmap** (A… / B… / N… / R…) que le résultat fait avancer : son état y est mis à jour |
docs/methode/modularisation.md:4:> **feuille de route courante** est [`roadmap.md`](../pilotage/roadmap.md) ; l'**état** est
docs/methode/mission.md:5:> [`en-cours.md`](../pilotage/en-cours.md), le plan dans [`roadmap.md`](../pilotage/roadmap.md).
docs/methode/mission.md:54:[`roadmap.md`](../pilotage/roadmap.md) :
docs/methode/mission.md:77:[`roadmap.md`](../pilotage/roadmap.md).
docs/methode/illustrations.md:43:> [roadmap](../pilotage/roadmap.md) (le Gantt historique 25/11 est dans
docs/methode/illustrations.md:44:> [`l'archive`](../archive/roadmap-gantt-2026-11-25.md)) ; [en-cours](../pilotage/en-cours.md) se pilote à
docs/methode/organisation-du-depot.md:18:| `docs/pilotage/roadmap.md` | le **plan unique** : A, B, N, R et la prochaine action | la feuille de route |
docs/methode/organisation-du-depot.md:38:| **`docs/pilotage/`** | **où l'on en est** : état courant, roadmap, backlog, manques, repères de non-régression, util
… [17976 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' docs/implantation/plan-4-fpga-40g.md; echo \"===GREP JTAG context===\"; grep -n -C 3 \"4/4\" docs/implantation/plan-4-fpga-40g.md | head -120", "description": "Inspecter le plan FPGA 40G et ses 4/4 JTAG"}`

  ```
# Plan — les quatre FPGA, le ring 40G et Hauru

> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
> énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
> chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
> est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
> Le plan : quatre rôles par étage (ring, workers K1/K2, modèle S3/S4, bus) ; **une image par
> fonction**, un ID de nœud par énumération ; les portes **G0–G10**, avec **G6 scindé** en G6a (NIC
> énumérée, fait le 10/12) et G6b (lien, echo, débit, après G3).
>
> **Ligne de roadmap** : A5.4 · **Statut** : NIC en place et câblée ; `ring_phy` (PHY 40G) est le
> prochain verrou · **Date** : 2026-12-10.
> **Glossaire** : [FPGA](../theorie/glossaire/entrees/fpga.md) · [QSFP+](../theorie/glossaire/entrees/qsfp.md) · [PE](../theorie/glossaire/ent
… [9406 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/index_reports.py; echo \"---\"; sed -n '120,240p' tools/revue_documentation.py", "description": "Lire index_reports et suite revue documentation"}`

  ```
#!/usr/bin/env python3
"""index_reports.py — génère reports/INDEX.md à partir des en-têtes de fiches.

L'index est **exhaustif** et **déterministe** : une ligne par fiche, triée par nom,
avec son titre (premier `# `). Les fichiers d'infrastructure (`README.md`, `INDEX.md`
et `historique-*`) sont exclus du tableau ; les compteurs de `docs/pilotage/en-cours.md`
comptent, eux, tous les `.md` de `reports/`.

Usage :
    python3 tools/index_reports.py              # réécrit reports/INDEX.md
    python3 tools/index_reports.py --verifier   # ne réécrit rien, sort 1 si périmé
    python3 tools/index_reports.py --aide       # affiche l'aide (ne touche à rien)
"""
from __future__ import annotations

import argparse
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent


def titre(p: pathlib.Path) -> str:
    for ligne in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        if ligne.startswith("# "):
            return ligne[2:].strip().replace("|", "—")
    return p.stem.replace("-", " ")


def fiches() -> list[pathlib.Path]:
    return sorted(
        p for p in (RACINE / "reports").glob("*.md")
        if p.name not in ("README.md", "INDEX.md") and not p.n
… [6459 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'index reports et des renvois de sections roadmap.

- **bash** `{"command": "python3 tools/index_reports.py --verifier; echo \"VERIF_EXIT=$?\"; echo \"---index header---\"; head -12 reports/INDEX.md; echo \"---rows---\"; grep -c '^| \\[' reports/INDEX.md; echo \"---disk md---\"; ls reports/*.md | wc -l; echo \"---disk non infra---\"; ls reports/*.md | grep -vE ' … [325 caractères tronqués]`

  ```
VERIF_EXIT=1
---index header---
# Index des fiches de reports/

> **Généré** par `tools/index_reports.py` — **1123 fiches**. Les fichiers
> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
> la page d'état, elle, compte tous les `.md` de `reports/`.

| fiche | titre |
|---|---|
| [07-mesures-couche-commune.md](07-mesures-couche-commune.md) | 7. Les modèles alternatifs pour l'entrée et la sortie — vers une couche commune |
| [aiguille-30b.md](aiguille-30b.md) | aiguille v2 — /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf |
| [aiguille-gpt-oss.md](aiguille-gpt-oss.md) | aiguille v2 — /home/stephane/Data13TB/stephane/modeles/gguf/gpt-oss-120b-MXFP4.gguf |
| [alignement-verne.md](alignement-verne.md) | Alignement phrase à phrase — *Le Tour du monde en quatre-vingts jours* (français → anglais) |
---rows---
1123
---disk md---
1143
---disk non infra---
1140
---non indexed---
rapport-a6.2-hc.md
rapport-a6.2-routage-appris.md
rapport-interlingua-audit.md
rapport-interlingua-contrats.md
rapport-interlingua-corpus.md
rapport-interlingua-corpus-reel.md
rapport-interlingua-decodeur-appris.md
rapport-interlingua-drvm-torch
… [299 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"roadmap\\.md#|roadmap.md.*§|roadmap.*§|§.*roadmap|Programme [ABNR].*roadmap|roadmap.*Programme [ABNR]\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -100; echo \"---anchors---\"; grep -rnoE \"roadmap\\.md#[^) ]+\" docs --include=\"*.md\" --exc … [88 caractères tronqués]`

  ```
docs/pilotage/backlog/R03-banc-lecture-rapide.md:59:- [Programme R](../roadmap-r-lecteur.md#programme-r--le-lecteur-la-nouvelle-cible)
docs/pilotage/backlog/R41-bloc-tableaux.md:72:- [Programme R](../roadmap-r-lecteur.md#r4--les-blocs-structurels)
docs/pilotage/backlog/R42-bloc-code.md:69:- [Programme R](../roadmap-r-lecteur.md#r4--les-blocs-structurels)
docs/pilotage/backlog/R43-bloc-maths.md:70:- [Programme R](../roadmap-r-lecteur.md#r4--les-blocs-structurels)
docs/pilotage/backlog/R44-encodeur-visuel.md:82:- [Programme R](../roadmap-r-lecteur.md#r4--les-blocs-structurels)
docs/pilotage/backlog/B12.10-pipeline-m1-m4-m8.md:4:> **Ligne de roadmap** : B12.10 · **Fiche de résultat** : [rapport-cerveau-corrections.md](../../../reports/rapport-cerveau-corrections.md) § 11bis — split, oracle et marge
docs/pilotage/backlog/B12.10-pipeline-m1-m4-m8.md:31:- [Programme B](../roadmap-b-intelligence.md#programme-b--lintelligence-les-deux-étages)
docs/pilotage/backlog/R02-controleur-lecture.md:59:- [Programme R](../roadmap-r-lecteur.md#programme-r--le-lecteur-la-nouvelle-cible)
docs/pilotage/backlog/R04-tete-survol.md:58:- [Programme R](../roadmap-r-lecteur.md#r0--le-lecteur-v0-système-sans-en
… [5311 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"49 fiches|65 arêtes|65 aretes|158|112 portes|4/4 cartes|4 cartes.*JTAG|JTAG 4/4|6 fiches I|12 fiches I|vagues 1[–-]9|701 tests|porte[^a-z-]*124\" docs reports/README.md reports/INDEX.md --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80; echo \"---RE … [186 caractères tronqués]`

  ```
docs/pilotage/backlog/A5.4-fpga.md:4:> **État matériel (14/12)** : licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, **3/4 cartes en JTAG** (`1-3.2` : câble/port hub), les 3 joignables saines (`0xA5A501E6`), **0/2 liens** (carrier 0).
docs/pilotage/backlog/A5.4-fpga.md:135:  **4/4 cartes** en JTAG (`1-3.1`…`1-3.4`, IDCODE `0x029070dd`) — le port `1-3.2` est revenu
docs/pilotage/backlog/I13-interlingua-semantique.md:82:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
docs/pilotage/plan-interactions.md:218:**Vague 26 (16/12)** : A294/A298 fuzz socle diff/lire 150 appels + 2 bugs corrigés (surrogates) ;  A291/A297 fuzz événements sessions + 3 bugs corrigés ; A295 fuzz routeur seed 2 300 requêtes ; A294/A296 en cours ;  A285/A286 HTTP brut 21 requêtes + fermeture client sans traceback (4 tests) ;  A282/A283 fuzz `formats.rendre` 900 appels + 2 bugs corrigés (surrogates, contrôle XML) ; A285 HTTP brut en cours ;  A278/A
… [10784 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du dernier commit et des documents porteurs de renvois/faits périmés.

- **bash** `{"command": "git show --stat HEAD | head -100; echo \"---diff names---\"; git diff-tree --no-commit-id --name-status -r HEAD | head -100", "description": "Voir ce qui a été modifié au dernier commit"}`

  ```
commit db5a68d4f42075369e9b18dc3d0dbc21952ff215
Author: Stéphane <stephane@localhost>
Date:   Fri Dec 18 11:06:34 2026 -0500

    Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour

 docs/README.md                                     |    5 +-
 docs/archive/roadmap-gantt-2026-11-25.md           |   51 +
 docs/methode/illustrations.md                      |    3 +-
 docs/pilotage/README.md                            |    8 +-
 docs/pilotage/backlog/A2.6-ordonnanceur.md         |    2 +-
 docs/pilotage/backlog/A3.2-granularite.md          |    2 +-
 docs/pilotage/backlog/A3.3-seuil.md                |    2 +-
 docs/pilotage/backlog/A3.4-colab.md                |    2 +-
 docs/pilotage/backlog/A5.4-fpga.md                 |    2 +-
 docs/pilotage/backlog/A6.2-moe-local.md            |    2 +-
 docs/pilotage/backlog/A8.0-portes-ppl.md           |    2 +-
 docs/pilotage/backlog/A8.3-defaut.md               |    2 +-
 docs/pilotage/backlog/B1.5-prose-scientifique.md   |    2 +-
 .../backlog/B10.2bis-decodeur-attention-croisee.md |    2 +-
 docs/pilotage/backlog/B10.3-raisonnement-z.md      |    2 +-
 docs
… [6492 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"roadmap|§ N|N6|interactions|I01|I12|I13|partiel|clos\" docs/theorie/modele-natif.md | head -80; echo \"===trois-mondes===\"; grep -nE \"roadmap|§ N\" docs/theorie/trois-mondes.md; echo \"===lecture-rapide===\"; sed -n '1,20p;220,270p' docs/theorie/lecture-rapide.md", "descrip … [51 caractères tronqués]`

  ```
32:| **`drave-n0`** | le **modèle** : l'instance de 6 blocs qui remplit ce conteneur | [`roadmap.md`](../pilotage/roadmap.md) § N |
281:et l'état sont dans [`roadmap.md`](../pilotage/roadmap.md) § N ; la décision de conception dans
460:| **FFN creux routé** | 8 experts, top-2, k-WTA 25 % : la sparsité est un budget | [`roadmap.md`](../pilotage/roadmap.md) § N |
497:Les trois leçons sont écrites dans [`roadmap.md`](../pilotage/roadmap.md) § N, avec leurs fiches. Elles ne
707:- **Le plan et l'état** : [`roadmap.md`](../pilotage/roadmap.md) § N · [`en-cours.md`](../pilotage/en-cours.md) ·
===trois-mondes===
10:> (la sonde cross-lingue des atomes). La **ligne de roadmap** est **N6**.
174:## 10. Ce que cela impose à la roadmap (N6)
227:- **Le plan et l'état** : [`roadmap.md`](../pilotage/roadmap.md) § N6 · [`en-cours.md`](../pilotage/en-cours.md).
===lecture-rapide===
# La [lecture rapide](../theorie/glossaire/entrees/lecture-rapide.md) — ce que [Drave](../theorie/glossaire/entrees/drave.md) doit construire pour lire comme un humain

> **Ce que ce document est.** L'analyse des **techniques de lecture rapide** humaines et de ce qui manque à Drave
> pour les rendre utilisables sur les dif
… [5047 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' docs/theorie/interactions-modules.md; echo \"...\"; sed -n '130,190p' docs/theorie/interactions-modules.md; echo \"===produit interactions===\"; sed -n '1,40p;125,175p' docs/produit/interactions.md", "description": "Examiner docs interactions périmés"}`

  ```
# Les interactions, les formats et les actions — le système de modules sémantiques

> **Ce que ce document est.** La **théorie** du **programme I** : comment Drave passe des surfaces
> linguistiques aux **surfaces de présentation** (les formats), aux **opérations** (les actions) et
> à l'**interaction** (le protocole d'état), avec la **RSN** pour type neutre et un **socle
> sémantique modulable** — le lien avec **Panini-FS**, qui n'est pas un projet de compression. La
> charte est [`programme-i.md`](../pilotage/programme-i.md), le plan détaillé
> [`plan-interactions.md`](../pilotage/plan-interactions.md), les contrats
> [`backlog/index.md`](../pilotage/backlog/index.md). **Illustration :** aucune n'est nécessaire —
> les tables portent le contrat.

## 1. Le problème : la langue n'est qu'une surface parmi d'autres

Drave a résolu, pour la **langue**, ce que la vision demande pour **tout** : une **surface**
(texte, notation, diagramme, interface, requête) devient une **RSN** (un corps canonique et typé,
une annotation hors empreinte), et c'est sur la RSN seule que la pensée opère — deux écritures du
même sens donnent le même corps, donc la même décision
([`modele-natif.md`](modele-na
… [16495 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' docs/pilotage/plan-interactions.md; echo \"...\"; sed -n '185,240p' docs/pilotage/plan-interactions.md", "description": "Examiner plan-interactions état et historique"}`

  ```
# Le plan détaillé du programme I — vagues, fichiers, portes

> **Ce que ce document est.** Le **plan d'exécution** du programme I : vagues de travail, fichiers
> et dossiers à créer, portes d'acceptation, contrôles négatifs, parallélisation et
> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-16 : planification détaillée v3 (17/12 : I09/I12 clos).**
> La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), la charte
> [`programme-i.md`](programme-i.md), les contrats [`backlog/index.md`](backlog/index.md).
> **Ne pas charger par défaut** : on charge la fiche de la vague en cours.

## 1. Principes d'exécution

1. **Contrats d'abord** : aucune implémentation avant le contrat, le schéma et la porte (vague 0).
2. **Classique d'abord, natif ensuite** : I1–I2 sont classiques, déterministes, hors ligne ; le
   natif (I09) ne vient qu'avec un corpus et un A/B sur la même RSN.
3. **Zéro dépendance** : bibliothèque standard Python, pas de framework web, pas de clé, pas de
   réseau par défaut ; sympy reste un oracle de test, jamais une dépendance d'exécution.
4. **Un seul noyau, trois interfaces** : console, API HTTP et UI appellent le **même routeur de

… [14872 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche exhaustive des compteurs et renvois restants dans tous les docs.

- **bash** `{"command": "grep -rnE \"\\b49\\b|\\b65\\b\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -iE \"fiche|arête|arete|graphe|backlog|doc\" | head -40; echo \"---158---\"; grep -rnE \"\\b158\\b\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head  … [190 caractères tronqués]`

  ```
docs/methode/miroir.md:30:  basse) qui a **changé le sens** (mesure 65). Le miroir doit valider le **sens** (boucle, comparaison au sens
docs/methode/ressources.md:56:10,70 M, 16,02 M, 22,54 M, +1,65 à 1,92 %) ; le **masque calibré** à 4,04 M est **quasi égal** (0,02 %). Prochaine
docs/pilotage/backlog/R06-tete-relecture.md:4:> **Ligne de roadmap** : R0.4 · **Résultat** : [rapport-r06-relecture.md](../../../reports/rapport-r06-relecture.md) (triple négatif : relire plus ne change rien, 0/249) ; **v2** [rapport-r06-cascade.md](../../../reports/rapport-r06-cascade.md) — la **cascade** span → extractif → modèle : **0,325** contre 0,313 sur les paraphrases, 0,976 sur le lexical, 0,450 au pilote ; +1,2 point pour 9 appels. **v3** [rapport-r06-declencheur.md](../../../reports/rapport-r06-declencheur.md) : signaux sans échelle (couverture 0,906, accord 0,848) ; **v4** [rapport-r06-cascade-confiance.md](../../../reports/rapport-r06-cascade-confiance.md) : **cascade à confiance calibrée = oracle hors échantillon** (0,911 / 0,415). Le verrou est levé. **v5** [rapport-r06-calibration.md](../../../reports/rapport-r06-calibration.md) : **~50 golds** suffisent pour calibrer (0,906 à k=49), les p
… [10163 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"fiches? I|I01[–-]I12|I01-I12|6 fiches|12 fiches|13 fiches|I01.*I13|I13\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -v \"backlog/\" | head -80; echo \"---recharg---\"; grep -rnE \"recharg|charge_rope|RoPE\" docs --include=\"*.md\" --exclude- … [110 caractères tronqués]`

  ```
docs/pilotage/programme-i.md:4:> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-18 : I01–I13 mesurés/clos —
docs/pilotage/programme-i.md:6:> mTLS/CRL, file, verrou) ; I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte
docs/pilotage/programme-i.md:68:| **I5 — l'interlingua sémantique** | un sens neutre Panini-FS/RSN typé, N surfaces, N modules contractuels, vérification et corpus — sans compression comme finalité | I13 interlingua sémantique | ✅ **mesurée (17–18/12)** : 6 chantiers, vagues 1–10 livrées, 713 tests, porte `porte-interlingua` 128 tests ; limites nommées (gold humain T15/B13, ACME/HSM, A6.2 ÷10/30B, décodeur hybride non full neural, tête DRVM hors Rust) |
docs/pilotage/programme-i.md:110:**I01–I13 sont clos/mesurés au 18/12** : I09 (négatif écrit, le classique reste), I12
docs/pilotage/programme-i.md:112:verrou sessions) et I13 Interlingua (vagues 1–10, 713 tests, porte 128 tests, gold de référence
docs/pilotage/plan-interactions.md:206:fiches I09/I12) ; restent optionnels la tête native dans DRVM (`torch`/B13-T15) et ACME.
docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 
… [8892 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"manques\\.md|INDEX\\.md|README\\.md\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80; echo \"---27/10 all---\"; grep -rn \"27/10\" docs reports --include=\"*.md\" --exclude-dir=archive | head -50", "description": "Chercher renvois manques/IN … [20 caractères tronqués]`

  ```
docs/methode/rangement.md:50:régénéré par `python3 tools/index_reports.py` (→ [`reports/INDEX.md`](../../reports/INDEX.md)).
docs/methode/illustrations.md:28:  [`docs/schemas/README.md`](../schemas/README.md).
docs/methode/organisation-du-depot.md:15:| `README.md` | ce qu'est Drave, trois commandes, **où est quoi** | la vitrine, 283 lignes |
docs/methode/organisation-du-depot.md:21:| `docs/README.md` | l'**inventaire** de `docs/` | la carte d'orientation |
docs/methode/organisation-du-depot.md:38:| **`docs/pilotage/`** | **où l'on en est** : état courant, roadmap, backlog, manques, repères de non-régression, utilisation | `en-cours.md`, `roadmap.md`, `backlog/`, `manques.md` |
docs/methode/organisation-du-depot.md:41:| **`docs/produit/`** | ce qui **s'utilise** : quickstart, premier produit, exemples, CI | `demarrage.md`, `README.md`, `ci.md` |
docs/methode/organisation-du-depot.md:101:| `journal/AAAA-MM-JJ/README.md` | l'**index du jour** : les thèmes, tous les commits, les sessions, le **récit écrit à la main** (bloc « notes », préservé) |
docs/methode/organisation-du-depot.md:105:| `journal/README.md` | l'index général : les journées (dossiers) et les sessions — **régénéré**, ne
… [10589 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/pilotage/roadmap-n-natif.md; echo \"===roadmap-r headings===\"; grep -n '^#' docs/pilotage/roadmap-n-natif.md docs/pilotage/roadmap-r-lecteur.md docs/pilotage/roadmap-a-moteur.md docs/pilotage/roadmap-b-intelligence.md", "description": "Lire page roadmap N et titres … [22 caractères tronqués]`

  ```
# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)

> **Résumé.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base
> (GGUF, Qwen3-MoE, le modèle monolithique) par un format (**DRVM**) et un modèle (`drave-n0`)
> conçus pour Drave. **N6.6f** preuve Python+Rust **42/42** et **N6.7** OCR FR 0,477 sont mesurés ;
> restent **N1 neural** (13/61, F1 0,474 ; seuil non atteint), **N2** (porte propre 2,6835 ; palier 1
> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 audit et **N6.7** texte brut ;
> **N5 est gelé**. **Charger** pour une tâche N ; l'état courant est dans [`en-cours.md`](en-cours.md).

## Programme N — Le natif (DRVM, `drave-n0`, distillation)

**Repartir à neuf, pas à zéro.** Détail historique : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
plan : [`natif-plan.md`](natif-plan.md) · théorie : [`trois-mondes.md`](../theorie/trois-mondes.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifeste.md), payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b close (conversion et natif) ;
… [7293 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des compteurs vivants (glossaire, hub 07, reports) et du plan parent.

- **bash** `{"command": "cat journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md; echo \"---git status---\"; git status --short | head -40", "description": "Lire le plan parent et l'état git courant"}`

  ```
# Plan de session — 40e0ebff-e131-4bc9-8561-8c483e28d8b8

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8`
- **Rôle** : Pilotage documentaire, simplification de la roadmap, puis file « jamais en attente » en sous-agents
- **Périmètre** : docs/pilotage (en-cours, roadmap et détails, programme-i, backlog, références, manques, schémas), docs/README, tools de budget/backlog si nécessaire ; puis résultats des sous-agents (reports, tools)
- **Fichiers réservés** : `docs/pilotage/`, `docs/schemas/backlog-dependances.svg`, `docs/schemas/chantiers-decision.svg`, `docs/README.md`, `journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/`
- **Heartbeat** : 2026-12-18 11:10 EST
- **Prochaine action** : simplifier et mettre à jour en-cours/roadmap/backlog ; puis lancer les sous-agents de la file non bloquée jusqu'à 17 h
- **État** : actif
---git status---
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
?? tools/generer_consignes_couverture.py
?? tools/tests/tes
… [25 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/theorie/glossaire/entrees/*.md | wc -l; wc -l README.md; echo \"---07 hub---\"; head -40 reports/07-mesures-couche-commune.md; ls reports/07 2>/dev/null | head; echo \"---links p---\"; grep -n \"p1.md\\|p10.md\\|168\" reports/07-mesures-couche-commune.md | head -20; echo \"---re … [126 caractères tronqués]`

  ```
336
333 README.md
---07 hub---
> **Fiche de résultats** — ce document est le journal des mesures de la couche commune entrée-sortie
> (168 mesures, 6 erratums, les pièges d'instrument). La **théorie** et l'**état** sont dans
> [`docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md`](../docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md).

# 7. Les modèles alternatifs pour l'entrée et la sortie — vers une couche commune

> **Vocabulaire** : « couche commune » est le **nom historique** de l'**étage entrée-sortie** (voir le
> [glossaire](../docs/theorie/glossaire.md)) ; « couche 1 » désigne, lui, une **couche de neurones**. Les deux ne se
> confondent pas.

> **La question.** Peut-on arriver **plus vite** à une couche d'entrée-sortie **commune**, qui fasse
> **abstraction de la langue** — la langue, le dialecte, le style n'étant plus que des **paramètres** ?
> Cette note examine les familles de solutions, avec pour chacune : ce qu'elle gagne, ce qu'elle coûte, et
> **comment on le mesure**.

![Une couche commune, et la langue comme paramètre](../docs/theorie/synthese/schemas/couche-commune.svg)


## Les parties — les mesures, de la première à la dernière

Le chapit
… [8487 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' reports/rapport-interlingua-synthese.md; echo \"===head dates of missing reports===\"; for f in rapport-a6.2-hc.md rapport-a6.2-routage-appris.md rapport-interlingua-synthese.md rapport-interlingua-porte.md rapport-interlingua-gold-reference.md; do echo \"--- $f\"; head  … [100 caractères tronqués]`

  ```
# Interlingua sémantique Drave/Panini-FS — synthèse des 6 chantiers (vagues 1–10)

> **En une ligne** : les 6 chantiers du plan [`interlingua-6-chantiers.md`](../docs/pilotage/interlingua-6-chantiers.md)
> ont leurs premières briques mesurées et testées — interlingua typé (C1), contrats de modules
> (C2), corpus/gold (C3), baseline native numpy (C4), Panini-FS hub (C5), boucle de vérification
> (C6) — avec **négatifs écrits** là où le classique gagne et **limites nommées** ; vagues 3–10
> livrées (porte `porte-interlingua` 128 tests, 713 tests interaction, gold non humain 1 014 items ;
> limites : gold humain T15/B13, ACME/HSM, A6.2 ÷10/30B, décodeur hybride, tête DRVM hors Rust).
>
> **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
> · **Données** : [`interlingua-synthese.json`](interlingua-synthese.json) · **Aucun commit
> de sous-agent** : intégration et commits par le principal.

## Les 6 chantiers livrés (vague 1–2)

| chantier | module | résultat mesuré | tests | limites nommées |
|---|---|---|---|---|
| **C1 interlingua** | [`interlingua.py`](../tools/interactions/interlingua.py) | schéma `drave.interlingua.objet` v1 : 6 types, 9 
… [13791 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"vagues 1|577 tests|713 tests|701|porte 124|porte-interlingua\" docs reports/README.md --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80; echo \"---README 18/12---\"; grep -rn \"18/12\\|a6.2\\|interlingua\" reports/README.md", "description": "Cherche … [46 caractères tronqués]`

  ```
docs/pilotage/backlog/I13-interlingua-semantique.md:24:| **coût** | CPU seul, numpy/PyTorch optionnel ; porte `porte-interlingua` ≈ 44 s (128 tests) ; pas de réseau/GPU |
docs/pilotage/backlog/I13-interlingua-semantique.md:27:## Ce qui est mesuré (vagues 1–6, 17/12)
docs/pilotage/backlog/I13-interlingua-semantique.md:44:- **Parcours intégral** : 6 étapes C1→C6, 13/13 refus (3 tests) ; **porte `porte-interlingua`**
docs/pilotage/backlog/I13-interlingua-semantique.md:49:1. `bash tools/porte-interlingua.sh` : verte (8 modules de tests, 6 formats, 12 actions/3
docs/pilotage/backlog/I13-interlingua-semantique.md:79:1. ✅ vagues 1–6 : C1, C2, C3, C4, C5, C6 + parcours + porte + audit propriétés + corrections A1–A3 ;
docs/pilotage/backlog/I13-interlingua-semantique.md:82:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
docs/pilotage/backlog/I13-interlingua-semantique.md:83:5. ✅ vague 10 (18/12) : A6.2 routage appris **÷2** vs top-2 / **÷8** vs dense (PPL 32,30 vs 35,99 
… [5428 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des ancres, du registre des manques et de la fiche de confirmation N2.

- **bash** `{"command": "cat reports/rapport-palier1-critere-v4-confirmation.md | head -120; echo \"===manques headings===\"; grep -nE \"^#|M4|M6|N5|architecture\" docs/pilotage/manques.md | head -80", "description": "Lire confirmation N2 et structure manques.md"}`

  ```
# N — confirmation du critère palier 1 v4 : q28 et 142 M RoPE **refusés en A**, B échoue (2,6835 > 2,5), palier 1 **NON validé**

> **Ligne de roadmap** : **N** (le palier 1) · **Date** : 2026-12-17 · **Statut** : confirmation exécutée
> sur les 5 graines pré-enregistrées (2 026, 2 718, 31 415, 1 618, 4 242), sans entraînement.
> **Verdict** : ❌ **le palier 1 reste NON validé**.
> **A (génération) v4** : aucun candidat ne passe les 25 sorties. **q28 base refusé** (R1 UTF-8
> **24/25** — une troncature à 200 o au milieu d'un caractère, 0 octet de remplacement — et R3
> **trigrammes max 4 > 3** ; boucles 2/25 = 8 % ≤ 10 %, V14 0,6786 et GV min 4/5 conformes).
> **`142m_rope_8k` refusé** (R1 25/25 et R4 min 4/5 conformes, mais R2 V14 **0,1139** et R3
> **13/25 = 52 % de boucles, trigrammes max 60** : générations dégradées, chiffres/zéros en boucle).
> **Noté 73 M refusé** (R1, R3, R4), **34 M refusé** (R2 ; 0,0586 avec le chargeur absolu v3,
> **0,0920 avec le chargeur RoPE correct** — les deux échouent), **aléatoire et unigramme refusés**
> (R1/R2). **La falsification n° 3 de v4 est déclenchée** : q28 échoue A sur les nouvelles graines,
> et pas seulement par l'artefact de troncature
… [8630 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re, unicodedata\nroot=pathlib.Path('.')\ndef anchor(h):\n    h=h.strip().lower()\n    h=re.sub(r'[^\\w\\- ]','',h, flags=re.UNICODE)\n    h=h.replace(' ','-')\n    return h\n# collect anchors\nanchors={}\nfor p in root.glob('docs/**/*.md'):\n    if 'ar … [902 caractères tronqués]`

  ```
('reports/rapport-a2.6-branchement.md', '../docs/pilotage/backlog/A2.6-ordonnanceur.md#le-branchement-mode-demploi-relevé-le-19-11', ['a26--ordonnanceur--experts-et-tête', 'ce-qui-pourrait-le-rendre-faux', 'contrôles-négatifs', 'le-besoin', 'le-branchement-mode-demploi-relevé-le-1911--fait-le-2411'])
('reports/rapport-r0.7-decision.md', '../docs/pilotage/roadmap.md#programme-r--le-lecteur', ['ce-qui-est-bloqué-et-par-quoi', 'comment-lire-cette-roadmap', 'en-un-coup-dœil', 'la-file--jamais-en-attente-', 'la-roadmap-de-dravetheorieglossaireentreesdravemd--le-plan-unique'])
TOTAL 2
  ```

- **bash** `{"command": "grep -rnE \"I01[–-]I(09|10|11|12)|rapport-i01.*rapport-i1[012]|fiches I01|Programme I.*(12|6)\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -60; echo \"---all I13 non-pilotage---\"; grep -rn \"I13\\|interlingua\" docs --include=\"*.md\" --exclude-dir=arc … [139 caractères tronqués]`

  ```
docs/pilotage/backlog/I13-interlingua-semantique.md:11:Le Programme I (I01–I12) opère les formats, actions et interactions **symboliquement** ; le
docs/pilotage/programme-i.md:128:Les 6 chantiers qui prolongent le Programme I (interlingua typé, contrats de modules, corpus/gold, modèle natif, Panini-FS hub, boucle de vérification) sont **mesurés** (vagues 1–10, 17–18/12) : plan [`interlingua-6-chantiers.md`](interlingua-6-chantiers.md), fiche [`backlog/I13-interlingua-semantique.md`](backlog/I13-interlingua-semantique.md), synthèse [`reports/rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md).
docs/pilotage/interlingua-6-chantiers.md:13:Le Programme I est clos : 6 formats, 12 actions, 3 surfaces, 34 commandes, socle I06/I08,
docs/pilotage/en-cours.md:41:- **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
docs/produit/inter
… [584 caractères tronqués]
  ```

- **bash** `{"command": "git diff --stat; echo \"---working diff excluded summary---\"; git diff -- docs/pilotage/en-cours.md docs/pilotage/manques.md docs/pilotage/roadmap-n-natif.md docs/pilotage/backlog/dependances.md | head -160", "description": "Voir les modifications en cours du parent"}`

  ```
docs/pilotage/backlog/dependances.md | 2 +-
 docs/pilotage/en-cours.md            | 4 ++--
 docs/pilotage/manques.md             | 2 +-
 docs/pilotage/roadmap-n-natif.md     | 2 +-
 4 files changed, 5 insertions(+), 5 deletions(-)
---working diff excluded summary---
diff --git a/docs/pilotage/backlog/dependances.md b/docs/pilotage/backlog/dependances.md
index 67e052ca2..da53c8096 100644
--- a/docs/pilotage/backlog/dependances.md
+++ b/docs/pilotage/backlog/dependances.md
@@ -49,7 +49,7 @@ les génère depuis les fiches et l'index (une copie manuelle diverge au premier
 | item | état | pourquoi c'est libre | la prochaine action |
 |---|---|---|---|
 | **A6.2** | partiel | A6 est le programme, pas une arête ; aucun blocage | porter la porte **qualité égale ÷10** (÷2 atteint) ; décider le run 30B |
-| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la recette | porte propre **2,6835** (reste 0,1835) ; palier 1 v4 non validé ; 34 M RoPE à recharger |
+| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la recette | porte propre **2,6835** (reste 0,1835) ; palier 1 v4 non validé ; 34 M RoPE évalué (refusé R2) |
 | **N4** | partiel | aucune arête
… [9370 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des contextes à corriger et vérification des budgets cibles.

- **bash** `{"command": "sed -n '1,90p' docs/methode/mission.md; echo \"===glossaire 50-80===\"; sed -n '50,85p' docs/theorie/glossaire.md; echo \"===resultats 20-40===\"; sed -n '20,40p' docs/methode/resultats.md; echo \"===organisation===\"; sed -n '1,70p' docs/methode/organisation-du-depot.md", "description" … [51 caractères tronqués]`

  ```
# La mission, la stratégie et l'ordre des priorités

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). Il développe **la mission** ; les règles
> opérationnelles restent dans `AGENTS.md`, les résultats dans [`reports/`](../../reports/), l'état dans
> [`en-cours.md`](../pilotage/en-cours.md), le plan dans [`roadmap.md`](../pilotage/roadmap.md).
>
> **Vocabulaire** : *couche* = **couche de neurones** ; *étage* = **niveau d'architecture** (étage 1 entrée-sortie,
> étage 2 pensée) ; *jeton* = unité du **tokeniseur**, jamais la **représentation sémantique neutre (RSN)**, faite
> d'**unités de sens**. Voir le [glossaire](../theorie/glossaire.md).

## La vision, en une page

**Drave est un bus d'événements pour l'IA.** Les activations sont des **faits** — « le neurone 2 539 de la couche 23
a valu 27,8 » — regroupés en **listes valuées poussées** vers leurs lecteurs : le coût suit l'**activité**, pas la
taille du modèle. Le modèle devient **observable**, **décomposable**, **répartissable** et **rejouable**.

Le bus traite les **blocs** de la même façon, qu'ils soient **neuronaux** (l'intuition, la langue, la perception) ou
**classiques** (une règle, un solveur, un index, u
… [12272 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '20,45p;270,295p;450,505p;695,715p' docs/theorie/modele-natif.md; echo \"===trois-mondes end===\"; sed -n '215,235p' docs/theorie/trois-mondes.md; echo \"===plan fpga 290-320===\"; sed -n '285,320p' docs/implantation/plan-4-fpga-40g.md; echo \"===plan fpga 540-580===\"; sed -n '5 … [120 caractères tronqués]`

  ```
**Natif** veut dire **conçu pour le régime Drave**, pas « adapté après coup ». Le régime tient en quatre
propriétés : le modèle est **décomposable** (un bloc se lit et s'exécute seul), **répartissable** (un bloc va là
où son entrée est déjà), **observable** (chaque activation est un fait daté) et **rejouable** (la même trace
redonne le même résultat). Un modèle qui n'a pas ces quatre propriétés n'est pas natif, même s'il est écrit dans
un fichier qui s'appelle DRVM.

**Trois choses, et il faut les distinguer** :

| le mot | ce qu'il désigne | où il vit |
|---|---|---|
| **DRVM** | le **conteneur** : manifeste, graphe, tenseurs, exécution | [`architecture-native.md`](architecture-native.md) |
| **`drave-n0`** | le **modèle** : l'instance de 6 blocs qui remplit ce conteneur | [`roadmap.md`](../pilotage/roadmap.md) § N |
| **le régime** | la **manière d'exécuter** : listes valuées, sorties précoces, routes, rejeu | [`format-flux.md`](../implantation/format-flux.md) |

**Ce que le natif n'est pas** : un consommateur de GGUF, un petit Qwen3-MoE, un transformeur dans une boîte
neuve. GGUF est un **conteneur de tenseurs** ; Qwen3-MoE est une **architecture générique** ; les deux supposent
… [14113 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '155,185p' docs/produit/interactions.md; echo \"---tail---\"; tail -30 docs/produit/interactions.md; echo \"===577 in reports===\"; grep -rn \"577\" reports/rapport-journee-17-12.md reports/rapport-interlingua-synthese.md reports/rapport-interlingua-*.md 2>/dev/null | head -20; e … [267 caractères tronqués]`

  ```
## 5. Ce que ce produit ne fait pas

- **Traduction native** : le décodeur RSN est sous le plancher chrF 39,6 ; `natif-rsn` rend un
  **refus nommé** `TRADUCTION_NON_FIDELE` ; `professeur-api` exige un client/clé côté serveur
  (non configuré par défaut). La RSN source est publiée en **observation** (`rsn_utilisee:
  false`).
- **Solveur général** : pas d'intégrale, somme, matrice, équation non linéaire ; refus nommés.
- **FUSE, OntoWave, comptes persistants, administration des rôles** : I12 partiel (réseau,
  jetons/rôles, quota, sessions, persistance, snapshot JSON et TLS optionnel sont livrés ;
  FUSE/OntoWave et comptes persistants restent différés).
- **Modèle natif réel** : le banc I09 mesure le contrat des ports et l'A/B avec une référence
  numpy ; `drave-n0` reste à entraîner quand `torch` et un corpus/gold seront disponibles.

## 6. Vérifier

```bash
for p in format action interaction modules interfaces executeur socle corpus-interactions promotion \
         natif-multisurface i07-robustesse i10b-parite i12; do
  bash tools/porte-$p.sh || echo "ROUGE : $p"
done
python3 -m tools.interfaces.mesure_perf --porte
python3 -m tools.interfaces.mesure_concurrence --porte
python3 
… [4802 caractères tronqués]
  ```

- **bash** `{"command": "for f in $(comm -23 <(ls reports/*.md | xargs -n1 basename | grep -vE '^(README|INDEX|historique-.*)\\.md$' | sort) <(grep '^| \\[' reports/INDEX.md | sed -E 's/^\\| \\[([^]]+)\\].*/\\1/' | sort)); do printf \"%-45s \" \"$f\"; grep -m1 -E \"Date|date\" reports/$f | head -1; done", "desc … [57 caractères tronqués]`

  ```
rapport-a6.2-hc.md                            > **Ligne de roadmap** : A6.2 (le flux HC, §7 #3) · **Date** : 2026-12-17 · Données :
rapport-a6.2-routage-appris.md                > **Ligne de roadmap** : A6.2 · **Date** : 2026-12-18 · **JSON** :
rapport-interlingua-audit.md                  rapport-interlingua-contrats.md               rapport-interlingua-corpus.md                 rapport-interlingua-corpus-reel.md            rapport-interlingua-decodeur-appris.md        rapport-interlingua-drvm-torch.md             > **Ligne de roadmap** : I3.1 (natifs / DRVM) · **Date** : 2026-12-16 (mise à jour renforcée) ·
rapport-interlingua-gold-reference.md         > · **Date** : 2026-12-17 · **Aucun commit de sous-agent**.
rapport-interlingua-modele.md                 - **Provenance** : `{source}` ou `{source, date}` textuelles non vides.
rapport-interlingua-modele-natif.md           rapport-interlingua-panini-hub.md             rapport-interlingua-parcours.md               **Date** : session e860c41f (branche `s/v7`) — mesure reproductible, non committée.
rapport-interlingua-porte.md                  **Date** : session e860c41f — branche `s/v7`
rapport-interlingua-synthese.md               
… [222 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chiffres cités, du budget d'édition et des renvois §.

- **bash** `{"command": "sed -n '1,120p' tools/taille_documents.py; echo \"===line counts===\"; wc -l docs/theorie/vision.md docs/theorie/histoire.md docs/implantation/format-flux.md docs/methode/resultats.md README.md; echo \"===577 ctx===\"; sed -n '55,75p' reports/rapport-journee-17-12.md", "description": "L … [61 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""taille_documents.py — le budget de contexte et la cohésion des documents.

Ce que l'outil vérifie :
  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
  2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
     « Résumé » + « ne pas charger par défaut » ;
  3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
  4. le classement des plus gros documents, pour voir où le contexte part.

Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
est donnée à titre indicatif (≈ caractères / 4).

Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** :
elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
"""
from __future__ import annotations
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent

# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
BUDGETS: list[tuple[str, str, int
… [5094 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"§ *[ABNR][0-9]?|§ *«|§ *N|programme [RABN] de \\[|programme [RABN].*roadmap\\.md\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -80; echo \"===roadmap refs detailed===\"; grep -rn \"roadmap\" docs/theorie/carte.md docs/theorie/parcours.md docs … [261 caractères tronqués]`

  ```
docs/methode/mission.md:63:*Carpe diem* ([`relations-humaines.md`](relations-humaines.md) § Addendum) : on ne s'arrête pas parce qu'une
docs/pilotage/roadmap.md:45:**Le chemin court** : ce tableau (5 min) → [`en-cours.md`](en-cours.md) § « Ce qui est en cours »
docs/pilotage/en-cours.md:6:> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
docs/theorie/histoire.md:11:| **Qtrinet** (origine) | inférence de LLM en ternaire / multi-bits sur un cluster de cartes **Stratix V** (Microsoft Storey Peak), 100 % logique, sans DSP. Le cahier des charges d'origine est **conservé tel quel** : [`Qtrinet-bootstrap.md`](../../Qtrinet-bootstrap.md) — c'est un document daté, il n'est pas réécrit | `Qtrinet-bootstrap.md`, `README.md` §« Écarts avec le CDC » |
docs/theorie/parcours.md:67:**Le chemin** : [le README](../../README.md) → [la roadmap](../pilotage/roadmap.md) § « Lire les identifiants »
docs/theorie/parcours.md:68:→ [l'état](../pilotage/en-cours.md) § « Ce qui est en cours » → la fiche du [backlog](../pilotage/backlog/index.md)
docs/theorie/modele-natif.md:32:| **`drave-n0`** | le **modèle** : l'instance de 6 blocs qui rempl
… [4530 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"4/4|3/4\" docs/implantation/plan-4-fpga-40g.md; echo \"===headers of candidate docs===\"; for f in docs/produit/interactions.md docs/theorie/interactions-modules.md docs/pilotage/interlingua-6-chantiers.md docs/implantation/plan-4-fpga-40g.md docs/theorie/modele-natif.md doc … [238 caractères tronqués]`

  ```
3:> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
24:| Programmation JTAG | **4/4**, 42,84–42,88 s par carte, 0 erreur, SVF `otma_bringup.svf` (**design 2 HIP x8** de référence, 53 874 245 o ; le dossier `work/x1` est un nom de log, pas un design x1) | [session 36134aff](../../journal/sessions/36134aff-e81f-4541-890f-1e7d15a7d59f/rapport.md) (05/12) |
201:| JTAG FT232H | **4/4** (le 10/12) | OpenOCD 0.12, `interface/ftdi/um232h.cfg`, `ftdi_location` ; 2–6 MHz, ~43 s/carte ; `1-3.1`…`1-3.4` répondent (`0x029070dd`) ; le port `1-3.2` est revenu après rebranchement |
311:| **P0** | fait, sauf G3 | **licence faite** ; **M1 calculé** ; JTAG 4/4 ; **PRBS 40G sur 2 cartes à faire** ; **G2/G2b conditionnels** | G0–G5 (hors G2) |
561:(`T7/T6`) ; elle se programme sur **4/4** cartes. Le lien reste **down** (0/2 ports NIC,
===headers of candidate docs===
--- docs/produit/interactions.md
# Programme I — la console, l'API et l'UI des interactions

> **Ce que ce document est.** La **notice d'usage** du programme I (formats, actions,
> interactions, socle sémantique, exécuteur, cas d'usage pilotes). Elle dit comment lancer la
> console, l'API HTT
… [4308 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re\nfor p in sorted(pathlib.Path('docs').rglob('*.md')):\n    if 'archive' in p.parts or 'glossaire' in p.parts: continue\n    t=p.read_text(encoding='utf-8',errors='ignore')\n    if 'roadmap.md' in t or 'roadmap-n-natif' in t or 'roadmap-r-lecteur' in … [240 caractères tronqués]`

  ```
['BUDGETS', 'DATE_DOCS', 'DIAGRAMME', 'RACINE', 'annotations', 'classe', 'main', 'mots', 'mots_hors_diagrammes', 'pathlib', 're', 'sys']
  ```

- **bash** `{"command": "sed -n '120,260p' tools/taille_documents.py; echo \"===word counts targets===\"; python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools'); import taille_documents as td\nfor f in ['docs/methode/organisation-du-depot.md','docs/produit/interactions.md','docs/theorie/interact … [518 caractères tronqués]`

  ```
lignes.append((n, t.count("\n") + 1, rel, cat, budget))
            tete = "\n".join(t.splitlines()[:20])
            if cat in ("T0", "T1"):
                if not t.lstrip().startswith("#"):
                    violations.append(f"{rel} : pas de titre (#) en tête")
                if "> " not in tete:
                    violations.append(f"{rel} : pas de résumé (blockquote) dans les 20 premières lignes")
            if rel in DATE_DOCS:
                if "Résumé" not in tete:
                    violations.append(f"{rel} : document daté sans « Résumé » en tête")
                if "ne pas charger" not in tete.lower() and "ne jamais charger" not in tete.lower():
                    violations.append(f"{rel} : document daté sans consigne « ne pas charger par défaut »")
            if budget and n > budget:
                violations.append(f"{rel} : {n} mots > budget {budget} ({cat})")

    # fiches de résultats trop longues : avertissement, pas échec
    longues = []
    for p in sorted((RACINE / "reports").glob("*.md")):
        if p.name in ("README.md", "INDEX.md") or p.name.startswith("historique-"):
            continue
        n = p.read_text(encoding="utf-8", errors="igno
… [2698 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des descriptions périmées de la structure des programmes et des renvois archive.

- **bash** `{"command": "grep -rnE \"quatre chantiers|quatre programmes|cinq programmes|A, B, N, R|A/B/N/R|programme I|Programme I\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -v \"^docs/pilotage/backlog/\" | head -100; echo \"===archive liée===\"; grep -rn \"archive liée\\|arc … [161 caractères tronqués]`

  ```
docs/schemas/README.md:23:| [backlog-dependances.svg](backlog-dependances.svg) | le graphe des dépendances du backlog A/B/N/R/I, par couche | [le graphe](../pilotage/backlog/dependances.md) |
docs/methode/mission.md:28:> La **roadmap** découpe ces deux programmes en **quatre chantiers** : **A** (moteur), **B** (intelligence),
docs/methode/organisation-du-depot.md:18:| `docs/pilotage/roadmap.md` | le **plan unique** : A, B, N, R et la prochaine action | la feuille de route |
docs/methode/organisation-du-depot.md:56:> **Exception unique** : `docs/pilotage/roadmap.md` est le **plan vivant** (A/B/N/R) ; il ne va pas dans
docs/methode/continuite.md:98:| **bloquants** | un par chantier A/B/N/R, même « aucun » |
docs/pilotage/README.md:20:| 3 | [`roadmap-a-moteur.md`](roadmap-a-moteur.md) · [`roadmap-b-intelligence.md`](roadmap-b-intelligence.md) · [`roadmap-n-natif.md`](roadmap-n-natif.md) · [`roadmap-r-lecteur.md`](roadmap-r-lecteur.md) · [`programme-r.md`](programme-r.md) · [`programme-i.md`](programme-i.md) · [`plan-interactions.md`](plan-interactions.md) | le **détail par programme** (A, B, N, R, I) et les chartes | pour une tâche A, B, N, R ou I |
docs/pilotage/README.md:41:| `roadm
… [5917 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/theorie/carte.md; echo \"===vision roadmap===\"; sed -n '1,30p;135,150p' docs/theorie/vision.md", "description": "Lire carte et vision pour renvois roadmap"}`

  ```
# La carte de [Drave](../theorie/glossaire/entrees/drave.md) — l'index des sujets

> **Le hub des sujets.** Un lien, **un fichier**. Autres portes : [la vision](vision.md) ·
> [l'état](../pilotage/en-cours.md) · [la roadmap](../pilotage/roadmap.md) · [l'inventaire](../README.md) · [les résultats](../../reports/README.md) ·
> [le journal](../../journal/README.md) · [l'archive](../archive/README.md).

## Où l'on va, où l'on en est

| | |
|---|---|
| [la vision](vision.md) — le bus, les blocs, l'hybridation | |
| [la RSN à trois niveaux](rsn-3-niveaux.md) — le noyau, les faits, les affirmations | [le rapport](../../reports/rapport-rsn.md) |
| [l'interface de la RSN](rsn-interface.md) — cinq verbes, six paradigmes, la substitution | [les comparables](../../reports/rapport-rsn-comparables.md) |
| [la mission](../methode/mission.md) — deux programmes, priorités | |
| [l'état](../pilotage/en-cours.md) — ce qui est en cours, les chiffres, les questions | |
| [la roadmap](../pilotage/roadmap.md) — programmes A, B, N, R, I, lignes S, L, D | |
| [le programme I](interactions-modules.md) — formats, actions, interaction, socle neutre (Panini-FS) | |
| [la lecture rapide](lecture-rapide.md) · [l
… [11331 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/theorie/parcours.md; echo \"===semaine-2 head===\"; head -20 docs/pilotage/semaine-2.md; echo \"===utilisation head===\"; head -20 docs/pilotage/utilisation.md; echo \"===chantiers head===\"; head -15 docs/pilotage/chantiers.md", "description": "Lire parcours et en- … [21 caractères tronqués]`

  ```
# Les parcours de lecture — six profils, six chemins, un seul corpus

> **Ce que ce document est.** Le **guidon** de la documentation : six **profils de lecteurs**, et
> pour chacun un **chemin court** qui couvre la théorie dont il a besoin — sans lire toute la théorie
> ni les 336 fiches du glossaire. Un document de théorie n'appartient qu'à **un** parcours
> principal ; les autres le citent, ils ne le réécrivent pas.

## Le principe : trois couches, pas trente documents

| couche | ce qu'elle porte | où elle vit |
|---|---|---|
| **le récit** | pourquoi, pour qui, ce que ça change — **une** page | [`../..//README.md`](../../README.md) · [la vision](vision.md) |
| **les parcours** (ce document) | le chemin de **chaque profil** | ici |
| **les références** | le détail, les chiffres, les mesures | [`synthese/`](synthese/index.md) · [`glossaire.md`](glossaire.md) · [`../../reports/`](../../reports/README.md) |

**La règle de non-redondance.** Un fait vit **une fois** ; les autres documents le **citent** (un lien,
pas une copie). Si deux documents disent la même chose, l'un des deux est en trop : on le supprime ou
on le réduit à un renvoi.

## Profil 1 — Le curieux : « c'est quoi, ce 
… [9861 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des états datés restants (16/17/12) et en-têtes contradictoires.

- **bash** `{"command": "grep -rnE \"État au|état au|Mis à jour|mis à jour|Dernière|dernière\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -E \"2026|16/12|17/12|18/12|12/16|12/17\" | head -80; echo \"===16/12 occurrences===\"; grep -rn \"16/12\\|2026-12-16\" docs --include=\"*.m … [119 caractères tronqués]`

  ```
docs/methode/modularisation.md:3:> **Document daté — dernière vérification : 2026-10-27.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
docs/pilotage/chantiers.md:10:> **Document daté — dernière vérification : 2026-11-02. Résumé —** la vue d'ensemble des chantiers au
docs/pilotage/plan-travail.md:9:> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
docs/pilotage/semaine-autonome.md:11:> **Document daté — dernière vérification : 2026-11-14. Résumé —** le plan et le bilan du chantier autonome
docs/pilotage/programme-i.md:4:> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-18 : I01–I13 mesurés/clos —
docs/pilotage/plan-interactions.md:5:> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-16 : planification détaillée v3 (17/12 : I09/I12 clos).**
docs/pilotage/interlingua-6-chantiers.md:86:## État au 2026-12-17 (vagues 1–2)
docs/pilotage/manques.md:1:# Registre des manques — état au 18/12/2026
docs/pilotage/manques.md:3:> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas
docs/pilotage/en-cours.md:3:**Mis à jour : 2026-12-18, 11 h 
… [12879 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"partiel|différé|à entraîner|pas encore|reste à|non fait|à faire\" docs/produit docs/theorie/interactions-modules.md docs/pilotage/plan-interactions.md --include=\"*.md\" | head -80; echo \"===produit README head===\"; head -30 docs/produit/README.md; echo \"===ci===\"; head  … [91 caractères tronqués]`

  ```
docs/produit/demarrage.md:78:   **A6.2 — le flux** (partiel, non réclamée ; fiche `A6.2-moe-local.md`).
docs/produit/exemples.md:904:`g017` montre que la couverture n'est pas encore complète.
docs/produit/README.md:41:- [4. Ce que le produit ne fait pas encore](#4-ce-que-le-produit-ne-fait-pas-encore)
docs/produit/README.md:314:| `relation` | énumération | `inclut`, `inclus`, `meme_span`, `croise` | relation **du point de vue du porteur** : `inclut` = le porteur contient l'alternative ; `inclus` = l'alternative contient le porteur ; `croise` = intersection partielle |
docs/produit/README.md:535:| **réseau coupé** (après 3 essais) | **replie** sur l'heuristique | **0** | annotation heuristique | `drave: tagger : refus partiel : neuronal-pos: ErreurDeepSeek: réseau : …` ; JSON `refus` non vide, POS `source=heuristique` |
docs/produit/README.md:536:| **refus du modèle** (non JSON, JSON incomplet) | **replie** sur l'heuristique | **0** | annotation heuristique | `drave: tagger : refus partiel : neuronal-pos: ValueError: …` ; JSON `refus` non vide, POS `source=heuristique` |
docs/produit/README.md:543:`N/M phrase(s) refusée(s)` vont sur `stderr` ; le JSONL partiel est publié. `evaluer -
… [6114 caractères tronqués]
  ```

- **bash** `{"command": "git log -1 --format='%ad %s' -- docs/pilotage/utilisation.md; git log --format='%ad %s' -- docs/pilotage/utilisation.md | tail -3; echo \"---pilotage README diff last commit---\"; git show HEAD -- docs/pilotage/README.md docs/README.md | head -120", "description": "Vérifier date utilisa … [33 caractères tronqués]`

  ```
Mon Nov 30 08:46:45 2026 -0500 Phase C — le modèle local 3–7 B : Qwen2.5-3B-Instruct 23/24 (95,8 %) à 123 tok/s, 7B 23/24 à 71 tok/s, 0,5B 17/24 (hallucinations) ; le 3B est recommandé (2,1 Go, GPU 2× RTX 5000)
Sat Nov 28 21:36:26 2026 -0500 PHASE 0 — LE CLI drave QUOTIDIEN (tools/drave_quotidien.py) : SIGN (FR PAR LE LEXIQUE, EN PAR LE DÉCOMPOSEUR), VERIFY (DEUX CODECS), COMPOSE (5/5), SEARCH (1,000 CONTRE −0,153), CHAT, SERVE ; L'ARTICLE 1 DE LA DUDH SIGNE ET VÉRIFIÉ
Sat Nov 28 16:35:38 2026 -0500 DOCS — UTILISER DRAVE : LA VISION, LA RECHERCHE ET LE PLAN VERS LE QUOTIDIEN (6 USAGES, 4 PHASES, 7 MANQUES CHIFFRÉS)
Wed Oct 28 09:21:57 2026 -0400 DOCS — QUATRE FAMILLES : MÉTHODE, PILOTAGE, THÉORIE, IMPLANTATION
---pilotage README diff last commit---
commit db5a68d4f42075369e9b18dc3d0dbc21952ff215
Author: Stéphane <stephane@localhost>
Date:   Fri Dec 18 11:06:34 2026 -0500

    Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour

diff --git a/docs/README.md b/docs/README.md
index 4cdae4a55..282f84db1 100644
--- a/docs/README.md
+++ b/docs/README.md
@@ -34,7 +34,8 @@
 |---|---|
 | [`pilotage/README.md`]
… [4675 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"texte brut\\|N6.7\\|non conservé\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | head -40; echo \"===N2 34M mentions living===\"; grep -rn \"34 M\" docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -vE \"pilotage/(roadmap|e … [106 caractères tronqués]`

  ```
docs/pilotage/backlog/R11-contexte-hierarchique.md:10:Le natif surapprend 129 octets et échoue à 130–256. Avant d'allonger le contexte brut, il faut une hiérarchie : span → paragraphe → section → document, avec un état qui résume chaque section.
docs/pilotage/utilisation.md:69:**Le pont dhātu × V14 (N6.7, 29/11)** : la table a priori **14 atomes → 7 dhātu** tient **mot par mot** sur **3
docs/pilotage/natif-plan.md:188:## 10. Résultat du 17/12 — N1 naturel 10×, N4 analogies, N6.6f preuve, N2 re-pin/v4, N6.7 OCR
docs/pilotage/natif-plan.md:225:- **N6.7 OCR FR** ([fiche](../../reports/rapport-n6-7-ocr-fr.md)) : 186 docs `fra` (76 contenus
docs/pilotage/natif-plan.md:228:  (p 0,0001) ; anglais 0,511 ; blocage nommé : texte brut de la campagne non conservé.
docs/pilotage/roadmap-n-natif.md:5:> conçus pour Drave. **N6.6f** preuve Python+Rust **42/42** et **N6.7** OCR FR 0,477 sont mesurés ;
docs/pilotage/roadmap-n-natif.md:7:> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 audit et **N6.7** texte brut ;
docs/pilotage/roadmap-n-natif.md:23:| **N6** | **les trois mondes** : corps RSN à deux identités, ports `v14`/`niveaux`/`langue`, bloc `preuve`, banc à trois colonnes | 🔬 *
… [5932 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des mentions d'états I09/I12 et A6.2 dans les docs vivants.

- **bash** `{"command": "sed -n '95,150p' docs/produit/interactions.md; echo \"===demarrage 60-90===\"; sed -n '55,95p' docs/produit/demarrage.md", "description": "Lire contexte produit interactions et demarrage A6.2"}`

  ```
curl -s -X POST http://127.0.0.1:8765/api/v1/commande \
  -H 'Content-Type: application/json' \
  -d '{"schema":"drave.commande","version":1,"commande":"maths.calculer","params":{"formule":"\\frac{1}{3}+\\frac{1}{6}"}}'
```

- `GET /` : UI locale (HTML + JS vanilla, **sans CDN**) ; elle appelle uniquement l'API et
  affiche la réponse, la **RSN**, la **trace** et le **statut HTTP** avec `textContent`.
  Boutons d'exemple : format (HTML), action, morpion, maths, traduction, Markdown, socle,
  promotion, session ; champ **jeton** `password` non conservé.
- `GET /api/v1/{sante,version,capacites,diagnostic}` (`diagnostic` : contrôle de santé, 16 contrôles) ; `POST /api/v1/commande` avec une requête
  `{schema:"drave.commande", version:1, commande, params}`.
- **Réponse** `drave.reponse` : `{statut: "ok"|"refus"|"indisponible"|"erreur", resultat, rsn,
  refus, trace, cout}` ; codes HTTP `200`, `400` (usage), `422` (refus métier), `503`
  (dépendance), `500` ; `413` corps > 1 Mio, `404` chemin inconnu, `403` Host/Origin hors
  allowlist.
- **Sécurité** : écoute `127.0.0.1` par défaut, `Host`/`Origin` en allowlist, `Cache-Control:
  no-store`, `X-Content-Type-Options: nosniff`, CSP `defau
… [8492 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"A6\\.2|A5\\.4|JTAG|I09|I12|I13\" docs/produit docs/theorie docs/implantation docs/methode --include=\"*.md\" --exclude-dir=glossaire | head -100", "description": "Chercher mentions A6.2 A5.4 I09 I12 hors pilotage"}`

  ```
docs/produit/demarrage.md:78:   **A6.2 — le flux** (partiel, non réclamée ; fiche `A6.2-moe-local.md`).
docs/produit/interactions.md:10:> [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans
docs/produit/interactions.md:13:> **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel** (`drave-n0` non
docs/produit/interactions.md:14:> entraîné, `torch` absent), I12 **partiel** (réseau/jeton/quota/sessions/persistance ;
docs/produit/interactions.md:118:  rôles reste hors produit (I12 partiel).
docs/produit/interactions.md:119:- **Sessions** (`I12`) : `POST /api/v1/sessions` `{genre:"interaction"|"executeur",
docs/produit/interactions.md:141:| **I09 natif** | (banc) | ports N1/N2/N3 + A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12 ([rapport](../../reports/rapport-i09-natifs-multisurfaces.md)) ; **DRVM réel** (19 blocs, 126 tenseurs) en features top-5 : A/B négatif (1,0 vs 0,3333/0,5/0,5) ([rapport](../../reports/rapport-i09b-drvm.md)) ; **A301b `drave-n0`** MLP numpy entraîné (N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0, négatif écrit) ([rapport](../../reports/rapport-i09-drave-n0.md)) | **clos (17/12, négatif)** : tête hors DRVM, `torch`/B13-T15 absents |
… [8001 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"2026-12-1[678]|1[678]/12/2026|1[678]/12\" docs/produit docs/theorie docs/implantation docs/methode --include=\"*.md\" --exclude-dir=glossaire | head -100", "description": "Chercher dates récentes dans docs vivants hors pilotage"}`

  ```
docs/produit/interactions.md:13:> **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel** (`drave-n0` non
docs/produit/interactions.md:141:| **I09 natif** | (banc) | ports N1/N2/N3 + A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12 ([rapport](../../reports/rapport-i09-natifs-multisurfaces.md)) ; **DRVM réel** (19 blocs, 126 tenseurs) en features top-5 : A/B négatif (1,0 vs 0,3333/0,5/0,5) ([rapport](../../reports/rapport-i09b-drvm.md)) ; **A301b `drave-n0`** MLP numpy entraîné (N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0, négatif écrit) ([rapport](../../reports/rapport-i09-drave-n0.md)) | **clos (17/12, négatif)** : tête hors DRVM, `torch`/B13-T15 absents |
docs/produit/interactions.md:144:| **I12 réseau/sessions** | `serve --jeton --limite-requetes --socle --sessions --comptes-fichier --ca-clients --crl` | jeton **5/5**, quota **4/4**, sessions **11/11**, persistance **5/5**, TTL **2/2**, sessions persistées **8/8**, multi-utilisateurs **8/8**, TLS **3/3**, concurrence **5/5** ([rapport](../../reports/rapport-i12-adaptateurs.md)) ; **comptes/admin**, verrou sessions, **FUSE noyau**, adaptateurs fichiers/OntoWave, file durable, **mTLS/CRL**, parcours intégral ([
… [1670 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"12 fiches|6 fiches|13 fiches|I01|I12|I13\" docs/produit/interactions.md docs/theorie/interactions-modules.md docs/pilotage/plan-interactions.md | head -60", "description": "Chercher compteurs fiches I dans docs I"}`

  ```
docs/produit/interactions.md:10:> [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans
docs/produit/interactions.md:13:> **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel** (`drave-n0` non
docs/produit/interactions.md:14:> entraîné, `torch` absent), I12 **partiel** (réseau/jeton/quota/sessions/persistance ;
docs/produit/interactions.md:39:# I01 — formats
docs/produit/interactions.md:118:  rôles reste hors produit (I12 partiel).
docs/produit/interactions.md:119:- **Sessions** (`I12`) : `POST /api/v1/sessions` `{genre:"interaction"|"executeur",
docs/produit/interactions.md:133:| **I01 formats** | `format.*` ([fiche](../theorie/interactions-modules.md)) | 6 formats, miroir 144/144, invariance 24/24, sonde format 0,1667 ([rapport](../../reports/rapport-i01-formats.md)) | 6 formats pilotes (dont `markdown`, `xml`, `csv`), corps `document` |
docs/produit/interactions.md:142:| **I10 interfaces** | console/API/UI | parité 12/12, refus 4/4, sécurité 15/15 ([rapport](../../reports/rapport-i10-interfaces.md)) ; **A4** parité étendue 27/27, refus/dépendances 9/9 ([rapport](../../reports/rapport-i10b-parite-etendue.md)) ; **A19** performance ([rapport](../../rep
… [6352 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des noms de fiches I et du périmètre I12 avant édition.

- **bash** `{"command": "ls reports/rapport-i*.md; echo \"---admin I12---\"; grep -nE \"admin|rôle|role|compte\" docs/implantation/adaptateurs-i12.md | head -40; echo \"---report i12---\"; grep -nE \"admin|comptes|rôle\" reports/rapport-i12-adaptateurs.md reports/rapport-journee-17-12.md 2>/dev/null | head -40" … [64 caractères tronqués]`

  ```
reports/rapport-i01-formats.md
reports/rapport-i02-actions.md
reports/rapport-i03-interaction.md
reports/rapport-i04-executeur.md
reports/rapport-i05-modules.md
reports/rapport-i06-socle.md
reports/rapport-i07-corpus-interactions.md
reports/rapport-i07-robustesse.md
reports/rapport-i08-promotion.md
reports/rapport-i09b-drvm.md
reports/rapport-i09-drave-n0.md
reports/rapport-i09-natifs-multisurfaces.md
reports/rapport-i10b-parite-etendue.md
reports/rapport-i10c-performance.md
reports/rapport-i10d-concurrence.md
reports/rapport-i10e-securite.md
reports/rapport-i10-interfaces.md
reports/rapport-i11-cas-usage.md
reports/rapport-i12-adaptateurs-fichiers.md
reports/rapport-i12-adaptateurs.md
reports/rapport-i12-comptes.md
reports/rapport-i12-file-execution.md
reports/rapport-i12-fuse.md
reports/rapport-i12-parcours.md
reports/rapport-i12-tls-mtls.md
reports/rapport-i12-verrou-sessions.md
reports/rapport-i2c-qsfp.md
reports/rapport-idcode-cartes.md
reports/rapport-id-registre.md
reports/rapport-idt-config.md
reports/rapport-idt-datasheet.md
reports/rapport-idt-outils.md
reports/rapport-idt-relecture.md
reports/rapport-idt-write.md
reports/rapport-ie-sous-familles.md
reports/rapport-illega
… [4652 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,25p' docs/implantation/plan-4-fpga-40g.md; echo \"===continuite===\"; grep -n -C 2 \"A/B/N/R\" docs/methode/continuite.md; echo \"===wordcounts method===\"; python3 - <<'EOF'\nimport pathlib,sys\nsys.path.insert(0,'tools'); import taille_documents as td\nfor f in ['AGENTS.md', … [616 caractères tronqués]`

  ```
# Plan — les quatre FPGA, le ring 40G et Hauru

> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
> énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
> chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
> est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
> Le plan : quatre rôles par étage (ring, workers K1/K2, modèle S3/S4, bus) ; **une image par
> fonction**, un ID de nœud par énumération ; les portes **G0–G10**, avec **G6 scindé** en G6a (NIC
> énumérée, fait le 10/12) et G6b (lien, echo, débit, après G3).
>
> **Ligne de roadmap** : A5.4 · **Statut** : NIC en place et câblée ; `ring_phy` (PHY 40G) est le
> prochain verrou · **Date** : 2026-12-10.
> **Glossaire** : [FPGA](../theorie/glossaire/entrees/fpga.md) · [QSFP+](../theorie/glossaire/entrees/qsfp.md) · [PE](../theorie/glossaire/ent
… [1748 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE \"49 fiches|65 arêtes|158 docs|158 documents|112 portes|701 tests|porte[^a-z-]*124|vagues 1[–-]9|6 fiches|12 fiches|4/4 cartes|4 cartes sur 4\" . --include=\"*.md\" --exclude-dir=.git --exclude-dir=work --exclude-dir=data --exclude-dir=archive 2>/dev/null | grep -vE \"^\\./(jo … [255 caractères tronqués]`

  ```
./docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées en vague 4** (16 tests, 856 cas, 541 refus ; non-régression). **Vague 5 livrée** : C3c corpus stratifié/bruité/60 traces, C5c FUSE+verrou Panini, C6c audit chaîné 8/8 tampering ; porte 75 tests, 6,08 s. **Vague 6 livrée** : C4c encodeur bruité, interpréteur stratifié (capacité 1,0=1,0 ; action 0,7857/0,6071), politique 60 traces (famille 0,65 vs 0,7 ; acte final 0,7 vs 0,55) ; porte 79 tests, 9,51 s. **Vague 7 livrée** : C6d audit HMAC+ancre (13 tests), C2d contrats exécutables (211 contrôles, 10 tests), C3d corpus réel 90 docs/540 surfaces (7 tests), fiche backlog I13 ; porte 93 tests, 14,33 s. **Vague 8 post-torch** : T-1 PyTorch C4 CUDA (négatifs C3d/action/politique), T-2 tête DRVM torch (parité 1,7e-5, A/B négatif), T-3 décodeur appris (exact 0/180 vs symbolique 180/180), T-4 signature Ed25519+rotation ; porte 115 tests, 41,97 s. **Vague 9** : T-5 gold de référence non humain 1 014 items + protocole T15/B13, I1
… [787 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du contrat I12 pour corriger exactement la notice produit.

- **bash** `{"command": "sed -n '1,70p' docs/implantation/adaptateurs-i12.md; echo \"===produit interactions 100-125===\"; sed -n '100,126p' docs/produit/interactions.md", "description": "Lire contrat I12 et section sécurité de la notice"}`

  ```
# Contrat des adaptateurs I12 — fichiers, FUSE, OntoWave, file, comptes, TLS

> **Date** : 2026-12-17 · **Programme** : I (I12) · **Théorie** : [interactions-modules.md](../theorie/interactions-modules.md)
> **Fiches** : [I12](../pilotage/backlog/I12-adaptateurs-lourds.md) · **Rapports** : voir la
> section [Rapports](#rapports) plus bas.
>
> **Principe** : un adaptateur expose le socle ou le routeur **sans changer le noyau ni les
> schémas**. Les objets, annotations, identifiants, empreintes, refus nommés et versions du
> dictionnaire restent ceux de I06/I08/I09/I10 ; l'adaptateur n'est jamais une seconde source de
> vérité.

## 1. Adaptateurs livrés

| adaptateur | module | contrat |
|---|---|---|
| **fichiers** | [`tools/interactions/adaptateur_fichiers.py`](../../tools/interactions/adaptateur_fichiers.py) | `exporter(socle, dossier)` / `importer(dossier)` : arborescence déterministe (`index.json`, `dictionnaire.json`, `objets/<sha>/{corps,texte,annotation,provenance}`), 0700/0600, refus d'un fichier/dossier supplémentaire, hash/id incohérent, JSON cassé, dictionnaire absent/invalide ; import sans réparation ni écriture |
| **FUSE noyau** | [`tools/interactions/adaptateur_fuse.p
… [7461 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"713|577|porte-interlingua|total\" reports/rapport-interlingua-synthese.md | head -40; echo \"---tail synthese---\"; tail -80 reports/rapport-interlingua-synthese.md", "description": "Vérifier définition du total 713 tests"}`

  ```
7:> livrées (porte `porte-interlingua` 128 tests, 713 tests interaction, gold non humain 1 014 items ;
32:- **I-8 porte `porte-interlingua`** (113ᵉ porte) : **8 modules de tests = 65 tests verts**,
75:- Porte Interlingua : **79 tests verts**, 9,51 s ; total 8 modules de tests.
159:  (1 411 params/format, 8 466 total) apprend le **gabarit** (marqueurs + ops COPY, 3 gabarits/
164:  entraînement 6,35 s CUDA, total mesure 32,0 s ; 3 structures seulement, structure inédite non
170:  0,3296, −0,1704 vs NB) > linéaire/profond 0,5852 > fine-tuning 0,5778 > early heads 0,5481
---tail synthese---

## Vague 10 livrée — A6.2, décodeur hybride, DRVM renforcé (18/12 08 h 50)

- **A6.2 routage appris avec le flux** (`tools/a62_routage_appris.py`, 8 tests, 8,9 s) : sur
  `work/n2h/base-propre.drvm` (47,3 Mo, 6 blocs, 8 experts, top-2) + `data/corpus_en_val.txt`
  (fenêtres 128 o, splits disjoints 2048/512/1024, fuite=0) ; politique softmax linéaire par
  bloc distillée (état routeur 224 + position → 225 dims) : **fidélité top-1 0,993 /
  recouvrement top-2 0,996** ; au budget **k=1**, flux experts **4 658 688 o/jeton** = **÷2 vs
  top-2** (9 317 376) et **÷8 vs dense** (37 269 504), **PPL test 32,
… [5004 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Application des corrections ciblées dans les docs vivants autorisés.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "> [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans\n> [`en-cours.md`](../pilotage/en-cours.md).\n>\n> **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel**  … [740 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "  `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY` (TLS ≥ 1.2, HTTP en clair refusé) ; l'administration des\n  rôles reste hors produit (I12 partiel).", "new_string": "  `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY` (TLS … [206 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "**clos (17/12)** : FUSE ABI ctypes, OntoWave cible externe, ACME non géré, PBKDF2 local |", "new_string": "**clos (17/12)** : FUSE ABI ctypes, OntoWave cible externe, ACME non géré, PBKDF2 lo … [7 caractères tronqués]`

  ```
Error: old_string and new_string must differ
  ```

### 🤖 Assistant

⏵ Lecture formelle des fichiers cibles avant édition.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/interactions-modules.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/mission.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md</path>
<type>file</type>
<content>
1: # Programme I — la console, l'API et l'UI des interactions
2: 
3: > **Ce que ce document est.** La **notice d'usage** du programme I (formats, actions,
4: > interactions, socle sémantique, exécuteur, cas d'usage pilotes). Elle dit comment lancer la
5: > console, l'API HTTP et l'UI locale, quelles commandes existent, ce qu'elles garantissent et
6: > ce qu'elles ne font pas. La **théorie** est dans
7: > [`interactions-modules.md`](../theorie/interactions-modules.md), la **charte** dans
8: > [`programme-i.md`](../pilotage/programme-i.md), le **plan** dans
9: > [`plan-interactions.md`](../pilotage/plan-interactions.md), les **résultats** dans
10: > [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans
11: > [`en-cours.md`](../pilotage/en-cours.md).
12: >
13: > **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel** (`drave-n0` non
14: > entraîné, `torch` absent), I12 **partiel** (réseau/jeton/quota/sessions/persistance ;
15: > FUSE/OntoWave différés) ; **hors ligne, CPU, bibliothèque standard**.
16: 
17: ## 1. Démarrage
18: 
19: Tout se la
… [20405 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/interactions-modules.md</path>
<type>file</type>
<content>
1: # Les interactions, les formats et les actions — le système de modules sémantiques
2: 
3: > **Ce que ce document est.** La **théorie** du **programme I** : comment Drave passe des surfaces
4: > linguistiques aux **surfaces de présentation** (les formats), aux **opérations** (les actions) et
5: > à l'**interaction** (le protocole d'état), avec la **RSN** pour type neutre et un **socle
6: > sémantique modulable** — le lien avec **Panini-FS**, qui n'est pas un projet de compression. La
7: > charte est [`programme-i.md`](../pilotage/programme-i.md), le plan détaillé
8: > [`plan-interactions.md`](../pilotage/plan-interactions.md), les contrats
9: > [`backlog/index.md`](../pilotage/backlog/index.md). **Illustration :** aucune n'est nécessaire —
10: > les tables portent le contrat.
11: 
12: ## 1. Le problème : la langue n'est qu'une surface parmi d'autres
13: 
14: Drave a résolu, pour la **langue**, ce que la vision demande pour **tout** : une **surface**
15: (texte, notation, diagramme, interface, requête) devient une **RSN** (un corps canonique et typé,
16: un
… [12474 caractères tronqués]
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
… [8089 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/mission.md</path>
<type>file</type>
<content>
1: # La mission, la stratégie et l'ordre des priorités
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). Il développe **la mission** ; les règles
4: > opérationnelles restent dans `AGENTS.md`, les résultats dans [`reports/`](../../reports/), l'état dans
5: > [`en-cours.md`](../pilotage/en-cours.md), le plan dans [`roadmap.md`](../pilotage/roadmap.md).
6: >
7: > **Vocabulaire** : *couche* = **couche de neurones** ; *étage* = **niveau d'architecture** (étage 1 entrée-sortie,
8: > étage 2 pensée) ; *jeton* = unité du **tokeniseur**, jamais la **représentation sémantique neutre (RSN)**, faite
9: > d'**unités de sens**. Voir le [glossaire](../theorie/glossaire.md).
10: 
11: ## La vision, en une page
12: 
13: **Drave est un bus d'événements pour l'IA.** Les activations sont des **faits** — « le neurone 2 539 de la couche 23
14: a valu 27,8 » — regroupés en **listes valuées poussées** vers leurs lecteurs : le coût suit l'**activité**, pas la
15: taille du modèle. Le modèle devient **observable**, **décomposable**, **répartissable** et **rejouable**.
16: 
… [4084 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md", "limit": 40}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md", "offset": 300, "limit": 20}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md", "limit": 10}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md", "offset": 220, "limit": 15}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md", "limit": 15}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md", "offset": 228, "limit": 45}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md", "limit": 70}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "offset": 90, "limit": 15}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md</path>
<type>file</type>
<content>
1: # Plan — les quatre FPGA, le ring 40G et Hauru
2: 
3: > **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
4: > énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
5: > chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
6: > est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
7: > construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
8: > cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
9: > Le plan : quatre rôles par étage (ring, workers K1/K2, modèle S3/S4, bus) ; **une image par
10: > fonction**, un ID de nœud par énumération ; les portes **G0–G10**, avec **G6 scindé** en G6a (NIC
11: > énumérée, fait le 10/12) et G6b (lien, echo, débit, après G3).
12: >
13: > **Ligne de roadmap** : A5.4 · **Statut** : NIC en place et câblée ; `ring_phy` (PHY 40G) est le
14: > prochain v
… [3558 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md</path>
<type>file</type>
<content>
300: | **G9 — bus** | trace 16,6 Mo/passe | rejeu déterministe | liste corrompue → identité RSN refusée |
301: | **G10 — flash** | cycle power | l'image revient, `safe_idle` récupérable | JIC d'une autre carte refusé |
302: 
303: Les portes **G0–G5 et G2b** ne dépendent **pas** de la NIC ; **G6b** dépend de **G3** (PHY) et de
304: **G5** (ring). Le programme des prochaines semaines est donc **G3 d'abord** : la PHY 40G est le
305: chemin critique, et la NIC est déjà en place.
306: 
307: ## 6. L'ordre (la NIC n'est pas sur le chemin critique)
308: 
309: | phase | moment | travail | porte |
310: |---|---|---|---|
311: | **P0** | fait, sauf G3 | **licence faite** ; **M1 calculé** ; JTAG 4/4 ; **PRBS 40G sur 2 cartes à faire** ; **G2/G2b conditionnels** | G0–G5 (hors G2) |
312: | **P1** | **en cours (10/12)** | **NIC installée** (G6a fait) et **B câblé** ; **G3** (PHY) d'abord, puis **G5** (ring), puis **G6b** (lien, echo, débit) | G3–G6 |
313: | **P2** | après P1 | quatre workers K1/K2 | G7 |
314: | **P3** | après M1 | S3 (4 répliques) ou S4 (4 étages) | G8 |
31
… [457 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md</path>
<type>file</type>
<content>
1: # Le modèle Drave natif — un graphe, un flux, trois niveaux
2: 
3: > **Ce que ce document est.** La **théorie** du modèle natif : ce qu'il est (un **graphe de blocs** exécuté sur un
4: > **bus de faits**), ce qui le distingue d'un transformeur monolithique, et le **principe de séparation à trois
5: > niveaux** — surface, RSN, pensée — qui rend la neutralité **mesurable** au lieu de la promettre. Les **chiffres**
6: > de `drave-n0` et des campagnes N sont dans [`reports/`](../../reports/) ; le **format** dans
7: > [`architecture-native.md`](architecture-native.md) et [`format-flux.md`](../implantation/format-flux.md) ;
8: > l'**implémentation d'un bloc impulsionnel** dans [`diehl-cook.md`](../implantation/diehl-cook.md).
9: 
10: > **Fiche concept — le modèle natif.**

(Showing lines 1-10 of 712. Use offset=11 to continue.)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md</path>
<type>file</type>
<content>
220: ## 13. Où lire la suite
221: 
222: - **L'écart mesuré** (ce qui manque aux deux) : [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md).
223: - **Le contrat RSN** : [`modele-natif.md`](modele-natif.md) § 2 et [`protocole-semantique.md`](protocole-semantique.md).
224: - **Le corps à deux identités** : [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md).
225: - **La sonde des atomes** : [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md).
226: - **La généalogie** : [`genealogie-des-langues.md`](genealogie-des-langues.md).
227: - **Le plan et l'état** : [`roadmap.md`](../pilotage/roadmap.md) § N6 · [`en-cours.md`](../pilotage/en-cours.md).

(End of file - total 227 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md</path>
<type>file</type>
<content>
1: # La [lecture rapide](../theorie/glossaire/entrees/lecture-rapide.md) — ce que [Drave](../theorie/glossaire/entrees/drave.md) doit construire pour lire comme un humain
2: 
3: > **Ce que ce document est.** L'analyse des **techniques de lecture rapide** humaines et de ce qui manque à Drave
4: > pour les rendre utilisables sur les différents types de documents. Ce n'est **pas** une [fiche de résultat](../theorie/glossaire/entrees/fiche-de-resultat.md) : les
5: > chiffres cités sont ceux des fiches [`reports/`](../../reports/) ; le plan qui en découle est le **programme R**
6: > de [`roadmap.md`](../pilotage/roadmap.md) ; les fiches de fonctionnalité sont dans
7: > [`backlog/index.md`](../pilotage/backlog/index.md). **Chargement** : à lire quand la question est « que veut dire
8: > lire vite pour Drave ? » — pas pour l'[état](../theorie/glossaire/entrees/etat.md) courant.
9: 
10: ## En trois idées
11: 
12: 1. **La lecture rapide humaine n'est pas une vitesse, c'est une allocation** : survoler, balayer, lire
13:    sélectivement, revenir — selon le but et le type de
… [393 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md</path>
<type>file</type>
<content>
228: 
229: ## 9. Ce que cela change pour la roadmap
230: 
231: Le programme **R** de [`roadmap.md`](../pilotage/roadmap.md) traduit cette analyse en six phases :
232: 
233: - **R0 — le lecteur v0** : graphe de document, contrôleur classique, banc. **Sans entraînement**, avec le moteur
234:   existant. C'est la priorité non bloquée.
235: - **R1 — la fenêtre native** : contexte hiérarchique, curriculum, tokenisation. Dépend de N1/N2.
236: - **R2 — la mémoire** : gist, entités, store épisodique, relecture. Dépend de N5 et R1.
237: - **R3 — la restitution** : SFT de lecture, citations. Dépend de N4 et R0.
238: - **R4 — les blocs structurels** : tableaux, code, maths, vision. Dépend de R0.
239: - **R5 — la lecture croisée** : multi-documents, retrieval, multilingue. Dépend de R3.
240: 
241: Autrement dit, les **cinq couches** de la § 5 se projettent sur ces six phases : **R0** porte le document, la
242: politique et le banc ; **R1** la fenêtre ; **R2** la mémoire ; **R3** la restitution ; **R4/R5** les extensions
243: structurelles et croisées.
244: 
245: Les **fiches 
… [2054 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md</path>
<type>file</type>
<content>
1: # Organisation du dépôt — quel dossier pour quoi
2: 
3: > Écrit le **2026-10-10 10:20 HAE** (EDT, UTC−4) ; **revu le 2026-10-28 09 h 15 HAE**. Ce document est la **règle** : il dit ce qui va
4: > dans `docs/`, dans `reports/` et dans `journal/`, comment nommer, et comment horodater. Il
5: > existe parce que les trois dossiers étaient utilisés **en désordre** : des suivis d'avancement
6: > et des résultats de campagne dans `docs/`, des rapports de dizaines d'expériences dans un seul
7: > fichier de 179 Ko, et des **dates dans le futur**.
8: 
9: ---
10: 
11: ## 0. Les points d'entrée (ce qu'on lit en arrivant)
12: 
13: | fichier | rôle | remarque |
14: |---|---|---|
15: | `README.md` | ce qu'est Drave, trois commandes, **où est quoi** | la vitrine, 283 lignes |
16: | `REPRISE.md` | la **check-list de démarrage** : quoi lire, quoi vérifier, les pièges, où écrire | revu le 27/10 |
17: | `docs/pilotage/en-cours.md` | l'**état courant** (synthèse, chantiers, questions) | la page vivante |
18: | `docs/pilotage/roadmap.md` | le **plan unique** : A, B, N, R et la
… [4142 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
90: |---|---|
91: | **budget** | **≤ 2 000 mots** ; au-delà, **couper** (résumé + lien), pas relever |
92: | **cadence** | chaque cycle, avant chaque commit de clôture |
93: | **une ligne par résultat** | chiffre + lien vers fiche ; jamais le protocole |
94: | **prochaine action** | nommée + identifiant (N0.3b, N2.4…) |
95: | **écriture** | une session à la fois ; aucun fait sans sa ligne (hook `verifie_etat_a_jour.py`) |
96: | **sessions actives** | une sous-section/session : **champs** ci-dessous ; rôle = chantier |
97: | **plan** | `journal/sessions/<id>/plan.md` |
98: | **bloquants** | un par chantier A/B/N/R, même « aucun » |
99: | **questions ouvertes** | **5 au plus**, chacune avec son déblocage |
100: | **pas de logs** | ni tableaux, séries ou récit de round |
101: | **pas de doublon** | un résultat une fois ; supprimer la ligne périmée |
102: 
103: **Contrat de synergie** : **plan**, **ambition**, **stratégie**, **objectif final** — ce que la session réserve/attend
104: et son arrêt.

(Showing lines 90-104 of 134. Use offset=105 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "> [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans\n> [`en-cours.md`](../pilotage/en-cours.md).\n>\n> **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel**  … [740 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "  `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY` (TLS ≥ 1.2, HTTP en clair refusé) ; l'administration des\n  rôles reste hors produit (I12 partiel).", "new_string": "  `DRAVE_TLS_CERT`/`DRAVE_TLS_KEY` (TLS … [206 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "| **clos (17/12)** : FUSE ABI ctypes, OntoWave cible externe, ACME non géré, PBKDF2 local |", "new_string": "| **clos (17/12)** : FUSE ABI ctypes, OntoWave cible externe, ACME non géré, PBKDF … [11 caractères tronqués]`

  ```
Error: old_string and new_string must differ
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "| **I10 interfaces** | console/API/UI | parité 12/12, refus 4/4, sécurité 15/15 ([rapport](../../reports/rapport-i10-interfaces.md)) ; **A4** parité étendue 27/27, refus/dépendances 9/9 ([rap … [929 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md", "old_string": "- **FUSE, OntoWave, comptes persistants, administration des rôles** : I12 partiel (réseau,\n  jetons/rôles, quota, sessions, persistance, snapshot JSON et TLS optionnel sont livrés ;\n  FUSE/ … [746 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/interactions-modules.md", "old_string": "> **Mise à jour 16/12** : I01–I08, I10 et I11 sont mesurés (voir les fiches `reports/rapport-i01`\n> à `rapport-i11`) ; I09 est partiel (ports et A/B négatif ; DRVM réel en features t … [819 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/interactions-modules.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md", "old_string": "2. **[la roadmap](../pilotage/roadmap.md)** — le **plan unique** (A, B, N, R) : l'état réel de chaque\n   chantier et sa prochaine action. C'est le document qui dit ce qui est\n   fait (✅), en c … [396 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/mission.md", "old_string": "> La **roadmap** découpe ces deux programmes en **quatre chantiers** : **A** (moteur), **B** (intelligence),\n> **N** (natif) et **R** (lecteur). Les deux programmes de la vision restent l'ordre : … [586 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/mission.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md", "old_string": "[`roadmap.md`](../pilotage/roadmap.md) § N", "new_string": "[`roadmap-n-natif.md`](../pilotage/roadmap-n-natif.md)", "replace_all": true}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md has been updated. All occurrences were successfully replaced.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md", "old_string": "- **Le plan et l'état** : [`roadmap.md`](../pilotage/roadmap.md) § N6 · [`en-cours.md`](../pilotage/en-cours.md).", "new_string": "- **Le plan et l'état** : [`roadmap-n-natif.md`](../pilotage … [66 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/trois-mondes.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md", "old_string": "> chiffres cités sont ceux des fiches [`reports/`](../../reports/) ; le plan qui en découle est le **programme R**\n> de [`roadmap.md`](../pilotage/roadmap.md) ; les fiches de fonctionnalit … [251 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md", "old_string": "Le programme **R** de [`roadmap.md`](../pilotage/roadmap.md) traduit cette analyse en six phases :", "new_string": "Le programme **R** de [`roadmap-r-lecteur.md`](../pilotage/roadmap-r-lect … [47 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md", "old_string": "*Sources principales : [`docs/pilotage/roadmap.md`](../pilotage/roadmap.md) (programme R, états [A/B](../theorie/glossaire/entrees/a-b.md)/N) ;", "new_string": "*Sources principales : [`doc … [194 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/lecture-rapide.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md", "old_string": "| `README.md` | ce qu'est Drave, trois commandes, **où est quoi** | la vitrine, 283 lignes |", "new_string": "| `README.md` | ce qu'est Drave, trois commandes, **où est quoi** | la v … [22 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md", "old_string": "| `docs/pilotage/roadmap.md` | le **plan unique** : A, B, N, R et la prochaine action | la feuille de route |", "new_string": "| `docs/pilotage/roadmap.md` | le **plan unique** : A,  … [70 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md", "old_string": "> **Exception unique** : `docs/pilotage/roadmap.md` est le **plan vivant** (A/B/N/R) ; il ne va pas dans", "new_string": "> **Exception unique** : `docs/pilotage/roadmap.md` est le * … [48 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/organisation-du-depot.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "| **bloquants** | un par chantier A/B/N/R, même « aucun » |", "new_string": "| **bloquants** | un par chantier A/B/N/R/I, même « aucun » |"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md", "old_string": "**Documents datés — ne pas charger par défaut** : [`manques.md`](manques.md) (18/12),\n[`utilisation.md`](utilisation.md) (27/10), [`chantiers.md`](chantiers.md) (02/11),\n[`plan-travail.md`](plan … [258 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md", "old_string": "> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est\n> énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40 … [1185 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md", "old_string": "> **Ligne de roadmap** : A5.4 · **Statut** : NIC en place et câblée ; `ring_phy` (PHY 40G) est le\n> prochain verrou · **Date** : 2026-12-10.", "new_string": "> **Ligne de roadmap** : … [207 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md", "old_string": "| **P0** | fait, sauf G3 | **licence faite** ; **M1 calculé** ; JTAG 4/4 ; **PRBS 40G sur 2 cartes à faire** ; **G2/G2b conditionnels** | G0–G5 (hors G2) |", "new_string": "| **P0** | … [170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-4-fpga-40g.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md", "old_string": "Le Programme I est clos : 6 formats, 12 actions, 3 surfaces, 34 commandes, socle I06/I08,\nadaptateurs I12 (fichiers/FUSE/OntoWave/file/sessions/comptes/TLS), 577 tests. Le systèm … [342 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md", "old_string": "## État au 2026-12-17 (vagues 1–2)\n\n| chantier | module | tests | résultat clé |", "new_string": "## État au 2026-12-18 (vagues 1–10)\n\n**Bilan au 18/12** : **713 tests** inter … [249 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md", "old_string": "**Vague 9** : T-5 gold de référence non humain 1 014 items + protocole T15/B13, I13 mesurée, 701 tests, porte 124 tests. **Vague 10 (18/12)** : A6.2 routage appris ÷2 (PPL 32,30 v … [615 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/interlingua-6-chantiers.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md", "old_string": "  73 M/34 M refusés ; contrôles refusés), **B échoue** → palier 1 **non validé** ; note : 34 M est\n  un checkpoint RoPE à charger avec `charge_rope`.", "new_string": "  73 M/34 M refusés ; co … [185 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Mise à jour de l'en-tête du plan I et régénération de reports/INDEX.md.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md", "limit": 15}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md</path>
<type>file</type>
<content>
1: # Le plan détaillé du programme I — vagues, fichiers, portes
2: 
3: > **Ce que ce document est.** Le **plan d'exécution** du programme I : vagues de travail, fichiers
4: > et dossiers à créer, portes d'acceptation, contrôles négatifs, parallélisation et
5: > **coexistence** avec la session `5bfd42e1`. **État au 2026-12-16 : planification détaillée v3 (17/12 : I09/I12 clos).**
6: > La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), la charte
7: > [`programme-i.md`](programme-i.md), les contrats [`backlog/index.md`](backlog/index.md).
8: > **Ne pas charger par défaut** : on charge la fiche de la vague en cours.
9: 
10: ## 1. Principes d'exécution
11: 
12: 1. **Contrats d'abord** : aucune implémentation avant le contrat, le schéma et la porte (vague 0).
13: 2. **Classique d'abord, natif ensuite** : I1–I2 sont classiques, déterministes, hors ligne ; le
14:    natif (I09) ne vient qu'avec un corpus et un A/B sur la même RSN.
15: 3. **Zéro dépendance** : bibliothèque standard Python, pas de framework web, pas de clé, pas de

(Showing 
… [57 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/index_reports.py; echo \"EXIT=$?\"; python3 tools/index_reports.py --verifier; echo \"VERIF=$?\"; git diff --stat reports/INDEX.md; git diff reports/INDEX.md | head -40", "description": "Régénérer reports/INDEX.md et vérifier"}`

  ```
1141 fiches → reports/INDEX.md
EXIT=0
VERIF=0
 reports/INDEX.md | 20 +++++++++++++++++++-
 1 file changed, 19 insertions(+), 1 deletion(-)
diff --git a/reports/INDEX.md b/reports/INDEX.md
index 2145e3bb2..4b747896d 100644
--- a/reports/INDEX.md
+++ b/reports/INDEX.md
@@ -1,6 +1,6 @@
 # Index des fiches de reports/
 
-> **Généré** par `tools/index_reports.py` — **1123 fiches**. Les fichiers
+> **Généré** par `tools/index_reports.py` — **1141 fiches**. Les fichiers
 > d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
 > la page d'état, elle, compte tous les `.md` de `reports/`.
 
@@ -38,7 +38,9 @@
 | [rapport-a2.6-tete-q8.md](rapport-a2.6-tete-q8.md) | A2.6 — la tête Q8_0/Q6_K entre dans la règle, à perte nulle |
 | [rapport-a26-bilan.md](rapport-a26-bilan.md) | A2.6 — l'ordonnanceur est partiel : le générique et le KV sont faits, la tête est refusée, les experts bloqués |
 | [rapport-a26-lot-disque.md](rapport-a26-lot-disque.md) | A2.6 / A8.3 — le lot sur le disque : il accélère le calcul, il ne divise pas les lectures |
+| [rapport-a6.2-hc.md](rapport-a6.2-hc.md) | A6.2 — le flux HC de DeepSeek-V4.1 : **1 638 400 valeurs par jeton**, 800 Mio par pa
… [3165 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md", "old_string": "> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-16 : planification détaillée v3 (17/12 : I09/I12 clos).**", "new_string": "> **coexistence** avec la session `5bfd42e1`.  … [223 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md has been updated successfully.
  ```

- **bash** `{"command": "git status --short; echo \"---diff stat---\"; git diff --stat; echo \"---check old known strings living---\"; grep -rnE \"49 fiches|65 arêtes|158 docs|158 documents|4/4 cartes|JTAG 4/4|701 tests|porte 124|vagues 1–9|vagues 1-9|34 M RoPE à recharger|I01–I09|I12 partiel|État au 2026-12-16 … [211 caractères tronqués]`

  ```
[stderr]
bash: -c: line 1: unexpected EOF while looking for matching ``'
[exit code: 2]
  ```

- **bash** `{"command": "git status --short; echo \"---diff stat---\"; git diff --stat; echo \"---check old known strings living---\"; grep -rnE '49 fiches|65 arêtes|158 docs|158 documents|4/4 cartes|JTAG 4/4|701 tests|porte 124|vagues 1–9|vagues 1-9|34 M RoPE à recharger|I01–I09|I12 partiel|État au 2026-12-16| … [155 caractères tronqués]`

  ```
M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_cons
… [3691 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"REVUE=$?\"; echo \"---taille---\"; python3 tools/taille_documents.py; echo \"TAILLE=$?\"; echo \"---tableaux---\"; bash tools/porte-tableaux.sh; echo \"TABLEAUX=$?\"", "description": "Exécuter les trois contrôles demandés", "timeoutMs": 18000 … [2 caractères tronqués]`

  ```
revue de documentation · 1144 fiche(s) · 1621 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1143 fichiers, le disque en a 1144
     · compteurs : en-cours.md dit 1620 JSON, le disque en a 1621
REVUE=1
---taille---
  budget de contexte · documents chargeables
    mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2779    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499  
… [909 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re\nroot=pathlib.Path('.')\ndef anchor(h):\n    h=h.strip().lower()\n    h=re.sub(r'[^\\w\\- ]','',h, flags=re.UNICODE)\n    return h.replace(' ','-')\nanchors={}\nfor p in root.glob('docs/**/*.md'):\n    if 'archive' in p.parts: continue\n    txt=p.re … [752 caractères tronqués]`

  ```
('reports/rapport-a2.6-branchement.md', '../docs/pilotage/backlog/A2.6-ordonnanceur.md#le-branchement-mode-demploi-relevé-le-19-11')
('reports/rapport-r0.7-decision.md', '../docs/pilotage/roadmap.md#programme-r--le-lecteur')
TOTAL_ANCHORS_CASSEES 2
  ```

### 🤖 Assistant

⏵ Analyse des échecs concurrents (tableau roadmap N, compteurs) et diff de nos fichiers.

- **bash** `{"command": "git diff -- docs/pilotage/roadmap-n-natif.md | head -80; echo \"===N4-usage diff===\"; git diff -- docs/pilotage/backlog/N4-usage-sft.md | head -40; echo \"===new report files===\"; ls -l reports/rapport-n4-11-couverture-regles.md reports/resultats-n4-11-couverture.json 2>/dev/null", "d … [71 caractères tronqués]`

  ```
diff --git a/docs/pilotage/roadmap-n-natif.md b/docs/pilotage/roadmap-n-natif.md
index c24ac5810..0deda5ab3 100644
--- a/docs/pilotage/roadmap-n-natif.md
+++ b/docs/pilotage/roadmap-n-natif.md
@@ -16,9 +16,9 @@ plan : [`natif-plan.md`](natif-plan.md) · théorie : [`trois-mondes.md`](../the
 |---|---|---|---|
 | **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifeste.md), payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b close (conversion et natif) ; N0.1 6/6 (lecture vérifiée, payload corrompu refusé) |
 | **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28/64**, surface neutre fuite **0/171** (2 438 → 0), adaptateur + repli 8/8, décodage négatif 8/61 vs 9/61. **N1 neural** : gabarits 100 %/99,28 % ; **naturel 10×** 24k **13/61 (21,31 %), F1 0,474** ; 32k 11/61, **F1 0,505**, littérature 32/300 (10,67 %), externe 33/500 (6,6 %), gabarits 96–99 % ; **critère 50 %/F1 0,5 non atteint** (fiches [`neural`](../../reports/rapport-n1-neural.md) · [`naturel`](../../reports/rapport-n1-neural-naturel-10x.md) · [`surface`](../../reports/rapport-n1-sur
… [8478 caractères tronqués]
  ```

- **bash** `{"command": "git diff -- docs/implantation/plan-4-fpga-40g.md docs/methode/continuite.md docs/methode/mission.md docs/methode/organisation-du-depot.md docs/pilotage/README.md docs/pilotage/interlingua-6-chantiers.md docs/pilotage/natif-plan.md docs/pilotage/plan-interactions.md docs/produit/interact … [233 caractères tronqués]`

  ```
diff --git a/docs/implantation/plan-4-fpga-40g.md b/docs/implantation/plan-4-fpga-40g.md
index 8fa2610ab..b1b7b3356 100644
--- a/docs/implantation/plan-4-fpga-40g.md
+++ b/docs/implantation/plan-4-fpga-40g.md
@@ -1,17 +1,19 @@
 # Plan — les quatre FPGA, le ring 40G et Hauru
 
-> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
+> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (**3/4 JTAG au 14/12** : `1-3.2` HS ; 4/4 le 10/12) mais **aucune n'est
 > énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
 > chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
 > est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
-> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
-> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
+> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la **PHY 40G
+> émet depuis le 11/12** sans que le carrier monte (0/2 liens, refclk/
… [29437 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib,re,sys\nsys.path.insert(0,'tools'); import taille_documents as td\nfor f in ['docs/methode/organisation-du-depot.md','docs/methode/mission.md','docs/theorie/glossaire.md','docs/pilotage/README.md','docs/produit/interactions.md','docs/theorie/interaction … [1302 caractères tronqués]`

  ```
docs/methode/organisation-du-depot.md 1603 ('T1', 1800)
docs/methode/mission.md 763 ('T0', 1200)
docs/theorie/glossaire.md 1180 ('T1', 1500)
docs/pilotage/README.md 688 ('T1', 3500)
docs/produit/interactions.md 1903 ('', 0)
docs/theorie/interactions-modules.md 1971 ('', 0)
docs/pilotage/interlingua-6-chantiers.md 1194 ('', 0)
docs/implantation/plan-4-fpga-40g.md 7541 ('', 0)
docs/theorie/modele-natif.md 7444 ('', 0)
docs/theorie/trois-mondes.md 2813 ('', 0)
docs/theorie/lecture-rapide.md 3211 ('', 0)
docs/pilotage/natif-plan.md 2879 ('', 0)
docs/pilotage/plan-interactions.md 3522 ('', 0)
---link check changed files---
BROKEN 0
  ```

### 🤖 Assistant

⏵ Alerte au parent sur les échecs concurrents, puis dernière passe de cohérence.

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Alerte audit doc (sous-agent) — 2 échecs de contrôle viennent de fichiers HORS de mon périmètre éditable, en cours de modif concurrente par vous/une autre session :\n1) docs/pilotage/roadmap-n-natif.md:21 (ligne N4) a 5 cellules au lie … [1058 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md", "offset": 60, "limit": 20}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md</path>
<type>file</type>
<content>
60: **Ce qu'il couvre** : les 12 règles, l'état daté, les chantiers, la file « jamais en attente », le
61: routage par tâche.
62: 
63: **Ce qu'il ne lit pas** : la théorie entière — il ne charge que le document de sa tâche.
64: 
65: ## Profil 6 — Le nouveau lecteur des chantiers : « que fait-on en ce moment ? » (15 min)
66: 
67: **Le chemin** : [le README](../../README.md) → [la roadmap](../pilotage/roadmap.md) § « Lire les identifiants »
68: → [l'état](../pilotage/en-cours.md) § « Ce qui est en cours » → la fiche du [backlog](../pilotage/backlog/index.md)
69: de la ligne qui vous intéresse.
70: 
71: **Ce qu'il couvre** : ce que sont A/B/N/R et S/L/D, comment lire `A6.2`, `B13`, `J4`, `R0.7`, `palier 1`,
72: `liste-h`, `frontière` et `porte` ; puis les lignes qui comptent aujourd'hui et leur prochaine action.
73: 
74: **Ce qu'il ne lit pas** : la théorie, les mesures détaillées, les sessions. Il vient pour savoir **où en est le
75: projet** et **par quoi il avance**, pas pour le refaire.
76: 
77: ## La carte des documents (ce qui reste)
78: 
79: **Assez de théorie pour 
… [101 caractères tronqués]
  ```

- **bash** `{"command": "grep -rnE 'A/B/N/R([^/]|$)|A, B, N, R([^,]|$)|quatre chantiers|programme R.*roadmap\\.md|§ N([^0-9]|$)' docs --include=\"*.md\" --exclude-dir=archive --exclude-dir=glossaire | grep -v '^docs/pilotage/chantiers.md\\|^docs/pilotage/manques.md\\|^docs/pilotage/roadmap.md\\|^docs/pilotage/e … [179 caractères tronqués]`

  ```
docs/pilotage/backlog/index.md:156:- [La roadmap unique](../roadmap.md) — les programmes A, B, N, R et l'ordre du jour.
docs/pilotage/README.md:20:| 3 | [`roadmap-a-moteur.md`](roadmap-a-moteur.md) · [`roadmap-b-intelligence.md`](roadmap-b-intelligence.md) · [`roadmap-n-natif.md`](roadmap-n-natif.md) · [`roadmap-r-lecteur.md`](roadmap-r-lecteur.md) · [`programme-r.md`](programme-r.md) · [`programme-i.md`](programme-i.md) · [`plan-interactions.md`](plan-interactions.md) | le **détail par programme** (A, B, N, R, I) et les chartes | pour une tâche A, B, N, R ou I |
docs/pilotage/README.md:41:| `roadmap.md` · `roadmap-a-moteur.md` · `roadmap-b-intelligence.md` · `roadmap-n-natif.md` · `roadmap-r-lecteur.md` | le **hub** | l'index du plan et le détail par programme (A, B, N, R) |
docs/theorie/parcours.md:71:**Ce qu'il couvre** : ce que sont A/B/N/R et S/L/D, comment lire `A6.2`, `B13`, `J4`, `R0.7`, `palier 1`,
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md", "old_string": "**Ce qu'il couvre** : ce que sont A/B/N/R et S/L/D, comment lire `A6.2`, `B13`, `J4`, `R0.7`, `palier 1`,", "new_string": "**Ce qu'il couvre** : ce que sont A/B/N/R/I et S/L/D, comment lire `A6.2 … [37 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/parcours.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"REVUE=$?\"; echo \"---taille---\"; python3 tools/taille_documents.py | tail -6; echo \"TAILLE=${PIPESTATUS[0]}\"; echo \"---tableaux---\"; bash tools/porte-tableaux.sh; echo \"TABLEAUX=$?\"; echo \"---git status---\"; git status --short | hea … [89 caractères tronqués]`

  ```
revue de documentation · 1144 fiche(s) · 1621 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1143 fichiers, le disque en a 1144
     · compteurs : en-cours.md dit 1620 JSON, le disque en a 1621
REVUE=1
---taille---
  T0 max : 3650 mots (budget 4 000)

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
TAILLE=0
---tableaux---
  ❌ 1 tableau(x) ne rendront pas (mistune refuse le tableau ENTIER) :
     docs/pilotage/roadmap-n-natif.md:21 — 5 cellules ≠ 4 attendues
TABLEAUX=1
---git status---
 M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotag
… [1067 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôles finaux de nos fichiers et cohérence de reports/README.

- **bash** `{"command": "git diff --check; echo \"DIFF_CHECK=$?\"; echo \"---reports README links---\"; python3 - <<'EOF'\nimport pathlib,re\np=pathlib.Path('reports/README.md'); t=p.read_text(encoding='utf-8')\nbad=[]\nfor c in re.findall(r'\\]\\(([^)#]+)(?:#[^)]*)?\\)', t):\n    if c.startswith(('http','mailt … [857 caractères tronqués]`

  ```
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3256: trailing whitespace.
+-rw-r--r--. 1 stephane stephane  670 2026-12-17 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3399: trailing whitespace.
+    
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3594: trailing whitespace.
+docs/pilotage/en-cours.md:45:- **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; critère v4 : aucun candidat ne passe A, B échoue → **palier 1 non validé** ; 34 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3961: trailing whitespace.
+        if p["etat"] not 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:4289: trailing whitespace.
+docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées en vague 4** (16 tests, 856 cas, 541 refus ; non-régression). **Vague 5 livrée** : C3c corpus stratifié/bruité/60 traces, C5c FUSE+verrou Panini, C6c aud
… [1871 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur au parent et clôture du rapport.

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — 31 corrections dans 15 docs vivants autorisés + reports/INDEX régénéré (18 fiches ajoutées, 1123→1141) ; 2. fichiers — docs/implantation/plan-4-fpga-40g.md, docs/methode/{continuite,mission,organisation-du-depot}.md, docs/p … [2452 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 31 corrections dans 15 docs vivants autorisés + reports/INDEX régénéré (18 fiches ajoutées, 1123→1141)
2. fichiers — docs/implantation/plan-4-fpga-40g.md, docs/methode/{continuite,mission,organisation-du-depot}.md, docs/pilotage/{README,interlingua-6-chantiers,natif-plan,plan-interactions}.md, docs/produit/interactions.md, docs/theorie/{glossaire,interactions-modules,lecture-rapide,modele-natif,parcours,trois-mondes}.md, reports/INDEX.md
3. mesure — `python3 tools/revue_documentation.py` code 1 (1144 fiches/1621 JSON/162 doc/113 portes/8 chapitres ; ❌ compteurs en-cours 1143/1620 vs disque 1144/1621) ; `python3 tools/taille_documents.py` code 0 (T0 max 3650/4000 ; ✅ tous les documents chargeables dans leur budget) ; `bash tools/porte-tableaux.sh` code 1 (❌ docs/pilotage/roadmap-n-natif.md:21 — 5 cellules ≠ 4 attendues ; 2439 fichiers examinés)
4. contrôle négatif — 0 lien cassé dans mes 15 docs, 0 ancre introduite cassée, budgets respectés (organisation 1603/1800, glossaire 1180/1500, mission 763/1200, reports/README 2779/2800 inchangé), `index_reports.py --verifier`=0, aucun tableau cassé par mes edits, aucun fichier ajouté/supprimé, pas de git add/commit
5. ce qui pourrait le rendre faux — éditions concurrentes pendant l'audit (N4.11 + rapport/JSON n4-11 créés, roadmap-n-natif.md:21 cassé, en-cours non recompté) et reports/README non complété pour les fiches 18/12
6. limites — cas ambigus laissés : docs/README.md:45 utilisation.md encore *(daté 27/10)* (exclu ; en-tête dit 28/11–29/11, pilotage/README corrigé en 29/11), backlog/{A5.4:135 4/4 cartes historique, I13:82 701/124 historique}, backlog/index:156 omet I (exclu), compteurs de lignes obsolètes glossaire/parcours (vision 121 vs 147, format-flux 209 vs 187, resultats 47 vs 54), reports/README sans les fiches 18/12 (budget plein), 2 ancres cassées dans fiches historiques reports/ (rapport-a2.6-branchement.md, rapport-r0.7-decision.md) signalées seules, plan-interactions §9 reste daté 16–17/12
7. prochaine action — corriger roadmap-n-natif.md:21 (fusionner la 5e cellule N4) et en-cours compteurs 1144/1621, docs/README utilisation 29/11, puis relancer revue/tableaux et intégrer/committer
8. diff d'état — 18/12 — Audit docs vivants : 15 docs corrigés (I01–I13, JTAG 3/4, N2 34 M, renvois roadmap, compteurs), reports/INDEX régénéré (1141 fiches) ; taille verte ; revue/tableaux rouges sur edits concurrents hors périmètre (compteurs en-cours, tableau roadmap-n-natif N4).
9. commit — aucun
10. blocage — aucun pour mes corrections ; contrôles revue/tableaux bloqués par modifications concurrentes hors périmètre (roadmap-n-natif.md:21, compteurs en-cours)

