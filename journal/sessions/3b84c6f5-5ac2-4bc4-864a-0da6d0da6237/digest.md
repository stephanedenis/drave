# Session DSH — relecture

- identifiant : `3b84c6f5-5ac2-4bc4-864a-0da6d0da6237`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:49:40
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un DÉVELOPPEUR qui rejoint Drave. Tu travailles UNIQUEMENT dans le clone `/tmp/drave-clone-final` (HEAD `105cd4205`), lecture seule, 4 à 5 minutes, ne modifie rien. C'est la validation finale : le clone local représente l'état du dépôt ; la publication sur le remote est une décision humaine séparée, ne la compte pas comme un défaut de documentation.

Vérifie 6 points, avec **corrigé / partiel / non** + fichier + citation courte :
1. **N2** : la roadmap le liste-t-elle encore dans les « clos » alors que `backlog/index.md` le dit « en cours » et que la frontière le contient ?
2. **`porte-produit.sh`** : le README dit-il le bon nombre de contrôles et la bonne durée (18, ~4 min), et le quickstart documente-t-il les **6 rouges attendues sur 18** sans le sous-module S ?
3. **Durée des portes** : README et REPRISE disent-ils la même chose (~5 h / des heures) ?
4. **Clone** : la commande `git clone` du quickstart est-elle sans `--recurse-submodules`, et la note distingue-t-elle l'URL locale de `structures` de l'URL publique de `docwatch` ?
5. **État** : `en-cours.md` a-t-il une heure cohérente, des compteurs non figés (sessions/mandats), un registre signalé comme non versionné, et une note de publication qui distingue clone **local** et clone **distant** ?
6. **Mesures** : le README précise-t-il que POS/F1/attachement sont mesurés sur le **dépôt de développement** (sous-module S) ?

Termine par une note /10 « prêt à contribuer » et **un seul** point restant s'il existe. 350 mots max, français.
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

⏵ Vérification du clone et du HEAD, puis lecture des documents cibles

- **bash** `{"command": "cd /tmp/drave-clone-final && git log --oneline -1 && git status --porcelain | head -20 && ls", "description": "Check clone HEAD and top-level layout"}`

  ```
105cd4205 DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE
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
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && ls docs/pilotage docs/methode 2>/dev/null && echo '---' && grep -n \"N2\" docs/pilotage/roadmap.md | head -30", "description": "List pilotage/methode docs and grep N2 in roadmap"}`

  ```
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
---
52:| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle | 🔬 N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (consigne courte **24/24 vus, 0/4 tenus**) ; **N5 gelé** | **le palier 1** (corpus épinglé, run à époques égales) ; la **porte propre (0,29)** |
111:[N2] lasts 4 days and is 80% complete and is colored in #b26a00
127:[N2] starts at [N0/N1]'s end
197:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **campagne mesurée ; porte propre ouverte** : la **fenêtre 1 024** est la recette (**
… [1093 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée de la roadmap (section « clos ») et du backlog N2

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"clos\\|close\\|terminé\\|en cours\\|frontière\" docs/pilotage/roadmap.md | head -40", "description": "Grep clos/frontière markers in roadmap"}`

  ```
16:- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infra absente.
37:| **frontière (graphe)** | les **items disponibles** du [graphe de dépendances](backlog/dependances.md) (la première ligne non close) ; à ne pas confondre avec la frontière d'un compromis (fidélité / contenu) |
42:**Le chemin court** : ce tableau (5 min) → [`en-cours.md`](en-cours.md) § « Ce qui est en cours » (3 min) →
50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) | **A6.2** : le **flux** (joint
… [6431 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn -i \"N2\" docs/pilotage/backlog/index.md | head -20 && echo '--- FRONTIERE ---' && grep -rln -i \"frontière\" docs | head -20", "description": "Grep N2 in backlog and frontière file"}`

  ```
57:| R11 | [Contexte hiérarchique et état de section](R11-contexte-hierarchique.md) | spécifiée | P1 | R01, N1, N2 | R1.1 |
79:| N2 | [Distillation native (50 000 séquences)](N2-distillation.md) | en cours | P1 | N1 | N2 |
--- FRONTIERE ---
docs/theorie/pre-traitement-linguistique.md
docs/theorie/pensee-iterative.md
docs/theorie/parcours.md
docs/theorie/modele-natif.md
docs/theorie/glossaire/index.json
docs/theorie/glossaire/entrees/graphe-de-dependances.md
docs/theorie/glossaire/entrees/frontiere.md
docs/theorie/glossaire/README.md
docs/theorie/glossaire/12-la-lecture-le-document-et-ses-mesures.md
docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
docs/theorie/glossaire.md
docs/theorie/genealogie-des-langues.md
docs/theorie/contrat-bloc-langue.md
docs/schemas/pensee-portefeuille.svg
docs/schemas/pensee-meta.svg
docs/schemas/pensee-contrat.svg
docs/schemas/pensee-arbre.svg
docs/schemas/heuristique-niveaux.svg
docs/schemas/heuristique-cascade.svg
docs/schemas/chantiers-decision.svg
  ```

### 🤖 Assistant

⏵ Inspection de la liste « clos » de la roadmap et de la frontière du graphe

- **read** `{"file_path": "/tmp/drave-clone-final/docs/pilotage/roadmap.md", "offset": 352, "limit": 45}`

  ```
<path>/tmp/drave-clone-final/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
352: 
353: Quand une ligne est bloquée (corpus, compte, matériel), on prend la suivante — et le travail ne s'arrête pas :
354: 
355: - **non bloqué, à faire** : **A6.2** (le flux) ; **N** (le palier 1, la porte propre) ;
356:   **N4** (consigne courte) ; **A8.3b** (mode de lot) ; **S** (les référents, la rétro-traduction) ;
357:   **L** (la pragmatique, r353) ;
358: - **gelé** : **N5** (50–100 M) — après le verdict de R11 sur le schéma ;
359: - **bloqué, nommé** : B1.5 (corpus d'articles), A3.4 (compte Colab), A5.4 (rig/ring), B10.3 (encodeur),
360:   R4.4 (vérité humaine des scans) ;
361: - **clos** : B2.6 (le plan multi-tâches), B3 (le plan résiste), B4 (les opérateurs), B5/B6
362:   (les jeux), B7/B8 (langues et maîtres), C3.2 (familles), N0.3b (parité DRVM ↔ GGUF), B12.10 (négatif).
363: 
364: ## Ce qui est bloqué, et par quoi
365: 
366: | ligne | bloqué par | ce qu'il faudrait |
367: |---|---|---|
368: | B1.5 prose scientifique | aucun corpus parallèle humain d'articles FR/EN | un corpus (revue, actes, manuel) traduit par des humains |
369: | A3.4 Colab | le compte et le runtime Colab | un
… [2748 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '40,100p' docs/pilotage/backlog/index.md && echo '=== DEPENDANCES ===' && grep -n -i \"N2\\|fronti\" docs/pilotage/backlog/dependances.md | head -20", "description": "Read backlog table and dependances frontière"}`

  ```
non bloquant ; **P3** = plus tard, ou dépend d'un bloc absent (vision, maths, WAN).

## Le programme R (lecteur)

**20 fiches.** La colonne « dépend de » ne porte que les **arêtes dures** ; les plafonds et les
contraintes mesurées sont dans chaque fiche et dans le [graphe](dependances.md). Le chemin le plus
long est `R01 → R02 → R03 → R31 → R32 → R51`.

| id | fiche | statut | prio | dépend de | ligne |
|---|---|---|---|---|---|
| R01 | [Graphe de document et registre de régions](R01-graphe-document.md) | mesurée | P0 | — | R0.1 |
| R02 | [Contrôleur de lecture](R02-controleur-lecture.md) | mesurée | P0 | R01 | R0.2 |
| R03 | [Banc de lecture rapide](R03-banc-lecture-rapide.md) | mesurée | P0 | R01, R02 | R0.3 |
| R04 | [Tête de survol](R04-tete-survol.md) | mesurée | P1 | R03, R01 | R0.4 |
| R05 | [Tête de balayage](R05-tete-balayage.md) | mesurée | P1 | R03, R01 | R0.4 |
| R06 | [Tête de relecture](R06-tete-relecture.md) | partiel | P2 | R03, R21, R22 | R0.4 |
| R07 | [Routeur extractif / génératif](R07-routeur-extractif-generatif.md) | mesurée | P1 | R02, R03 | R0.5 |
| R11 | [Contexte hiérarchique et état de section](R11-contexte-hierarchique.md) | spécifiée | P1 | R01, N1, N2 
… [5209 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de `porte-produit.sh` : README, quickstart, 18 contrôles et 6 rouges

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn \"porte-produit\" --include=*.md --include=*.sh . | head -30", "description": "Locate porte-produit references"}`

  ```
./tools/porte-produit.sh:2:# porte-produit — le premier produit : la CLI répond, le JSON est valide, le rejeu est identique.
./tools/porte-produit.sh:53:if python3 tools/tests/test_produit.py >/tmp/porte-produit-tests.log 2>&1; then
./tools/porte-produit.sh:54:  dit ✅ "smoke test : $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-produit-tests.log | head -1)"
./tools/porte-produit.sh:56:  dit ❌ "smoke test en échec (voir /tmp/porte-produit-tests.log)"; ko=1
./tools/porte-produit.sh:59:if python3 tools/tests/test_evaluer_strict.py >/tmp/porte-produit-strict.log 2>&1; then
./tools/porte-produit.sh:60:  dit ✅ "evaluer --strict : $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-produit-strict.log | head -1)"
./tools/porte-produit.sh:62:  dit ❌ "evaluer --strict en échec (voir /tmp/porte-produit-strict.log)"; ko=1
./tools/porte-produit.sh:65:if python3 tools/verifier_schema_produit.py --gold 20 >/tmp/porte-produit-valide.log 2>&1; then
./tools/porte-produit.sh:68:  dit ❌ "schéma v2 : validation en échec (voir /tmp/porte-produit-valide.log)"; ko=1
./tools/porte-produit.sh:71:if python3 tools/tests/test_produit_libre.py >/tmp/porte-produit-libre.log 2>&1; then
./tools/porte-produit.sh:72:  dit ✅ "50 text
… [2433 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && ls -la tools/porte-produit.sh 2>/dev/null; wc -l tools/porte-produit.sh 2>/dev/null; grep -n \"controle\\|contrôle\\|DURÉE\\|minutes\\|min\" tools/porte-produit.sh 2>/dev/null | head -20", "description": "Inspect porte-produit script"}`

  ```
-rwxr-xr-x. 1 stephane stephane 6630 25 nov 22:49 tools/porte-produit.sh
150 tools/porte-produit.sh
106:assert d['controle_negatif_rendu']['detecte'], d['controle_negatif_rendu']
108:  dit ✅ "restitution v2 : rôles lisibles, rendu relu, contrôle détecté"
  ```

### 🤖 Assistant

⏵ Recherche des mentions « 18 contrôles / 6 rouges » et du quickstart

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn \"18\" README.md REPRISE.md docs/methode/*.md docs/pilotage/*.md 2>/dev/null | grep -i \"contr\\|porte\\|produit\\|min\" | head -30", "description": "Grep 18 contrôles in docs"}`

  ```
README.md:34:`bash tools/porte-produit.sh` (18 contrôles, ~4 min).
README.md:37:syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.
README.md:311:et les modules cerveau-langage (B12). S'y ajoutent, mesurés les 17 et 18/11 : le **contrat d'implémentation**
docs/methode/portes.md:12:[tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
docs/pilotage/chantiers.md:87:| **B — l'intelligence** | le sens, la logique, les jeux, les maîtres : que sait faire le système ? | ✅ B1–B12 ; B10.3 bloqué (encodeur) ; **B13** state store v0 + DRVF + **bloc linguistique** (POS **86,25 %**, F1 **0,7902**, attachement **238/238 labels (238/239 cibles, 0,9958)**, 1 span) + **produit `drave`** (contrat v1) ; **183/183** portes | B10.3 (encodeur) ; **B13** : 1 span (`g017`) ; la coordination S/A/R/N2 | A, N1, D (corpus) | R (R5), S/L (sémantique, pragmatique) |
docs/pilotage/chantiers.md:91:| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc
… [12769 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rln \"quickstart\\|Quickstart\\|QUICKSTART\" . --include=*.md | head -10 && echo '---' && grep -rn \"6 rouges\\|six rouges\\|rouges attendues\" . --include=*.md | head -20", "description": "Find quickstart and 6 rouges mentions"}`

  ```
./reports/rapport-quickstart.md
./reports/rapport-passe-1611.md
./reports/rapport-exemples-v2.md
./reports/rapport-bilan-exploitable.md
./reports/rapport-bilan-exploitable-2.md
./reports/README.md
./reports/INDEX.md
./journal/sessions/session-faf940b2-b9f9-4948-abe4-6aee0d73595c/rapport.md
./journal/sessions/session-faf940b2-b9f9-4948-abe4-6aee0d73595c/digest.md
./journal/sessions/session-cd495112-6c06-43ec-b56a-47ad7d92ba6f/rapport.md
---
./reports/rapport-pensee-porte-llm.md:83:- **La porte B13** reste à 134/140 (six rouges S) ; la politique a **6 tests unitaires**, pas un
./reports/rapport-pensee-porte-llm.md:94:4. **La porte B13** : les six rouges S ; les remettre à jour ou les qualifier.
./reports/rapport-pensee-politique-llm.md:96:- **La porte B13** est à 134/140 (six rouges de segmentation/anaphore corrélés au sous-module S
./reports/rapport-pensee-gold-syntagmes.md:104:- **La porte B13** est à **134/140** (six rouges de segmentation/anaphore corrélés au
./reports/rapport-pensee-gold-cascade.md:114:- **La porte B13** est à 134/140 (six rouges de segmentation/anaphore corrélés au sous-module S
./reports/rapport-b13-porte-134.md:18:(segmentation/hybride) et T132, T133 (lien an
… [3794 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du README (début, clone, mesures) et recherche des rouges attendues

- **read** `{"file_path": "/tmp/drave-clone-final/README.md", "limit": 120}`

  ```
<path>/tmp/drave-clone-final/README.md</path>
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
18:
… [6929 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"rouge\\|recurse-submodule\\|clone\\|sous-module\\|S\\b\" README.md | head -40", "description": "Grep README for rouge/clone/submodule"}`

  ```
3:> **Ce que ce document est.** La vitrine publique de Drave : la vision, les cinq axes, les deux
4:> étages, six résultats et l'état du dépôt. Les chiffres sont cités comme état ; les fiches sont
5:> dans [`reports/`](reports/). **Chargement :** T1 — ce résumé, puis la section utile.
7:**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Un moteur qui traite les
8:activations d'un réseau de neurones comme des **faits** — « le neurone 2 539 de la couche 23 a valu 27,8 » — et non
9:comme des cases dans une matrice. Le coût du calcul devient proportionnel à l'**activité**, pas à la taille du
10:modèle ; le modèle devient **décomposable**, **répartissable** sur du matériel divers, et **observable** — on peut le
13:*« Stream of logs » : le flux des listes. Et « la drave » — ces billots qu'on confiait à la rivière au printemps,
14:qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que fait le moteur : il ne lit pas des matrices, il
19:Le bloc linguistique s'utilise **aujourd'hui**, hors ligne, sur un CPU, sans modèle ni réseau :
22:python3 tools/drave.py analyser "Le chat de la voisine qui dort sur le toit se réveille."
23:python3 tools/d
… [2646 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche du fichier quickstart et des mentions de clone/sous-module S

- **bash** `{"command": "cd /tmp/drave-clone-final && ls | grep -i quick; find . -maxdepth 3 -iname \"*quick*\" -not -path \"./.git/*\" 2>/dev/null; echo '---'; grep -rln \"git clone\" --include=*.md . | head -15", "description": "Find quickstart file and git clone docs"}`

  ```
./reports/rapport-quickstart.md
./reports/quickstart.json
---
./tools/windows/README.md
./reports/rapport-spikegpt-216m.md
./reports/rapport-quickstart.md
./reports/rapport-exemples-v2.md
./reports/rapport-coordination-s.md
./reports/rapport-bilan-final.md
./reports/rapport-bilan-exploitable.md
./journal/sessions/session-b7949a81-8213-4b06-93b7-dca9a1fabf31/digest.md
./journal/sessions/session-a5cb52af-8e84-4452-a21e-1bba677dd8e4/rapport.md
./journal/sessions/session-a5cb52af-8e84-4452-a21e-1bba677dd8e4/digest.md
./journal/sessions/session-9f876d8f-5661-44f0-b052-0770211328ec/digest.md
./journal/sessions/session-698e0dda-697b-48fd-9006-61bed3c300e3/digest.md
./journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md
./journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/rapport.md
./journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/digest.md
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn \"6 rouges\\|six rouges\\|18 contrôles\\|18 controles\\|sans le sous-module\" README.md REPRISE.md docs/pilotage/en-cours.md docs/produit/*.md 2>/dev/null | head -25", "description": "Grep 6 rouges and 18 contrôles in key docs"}`

  ```
README.md:34:`bash tools/porte-produit.sh` (18 contrôles, ~4 min).
  ```

