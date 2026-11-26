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

### 🤖 Assistant

⏵ Lecture de REPRISE.md (clone, portes, 6 rouges attendues)

- **bash** `{"command": "cd /tmp/drave-clone-final && wc -l REPRISE.md && sed -n '1,140p' REPRISE.md", "description": "Read REPRISE.md first half"}`

  ```
178 REPRISE.md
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
git log --oneline -5                   # ce qui
… [9616 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du quickstart produit `docs/produit/demarrage.md` (clone, 6 rouges)

- **bash** `{"command": "cd /tmp/drave-clone-final && ls docs/produit/ && wc -l docs/produit/demarrage.md && sed -n '1,150p' docs/produit/demarrage.md", "description": "Read docs/produit/demarrage.md"}`

  ```
ci.md
demarrage.md
exemples.md
README.md
329 docs/produit/demarrage.md
# Démarrage en 5 minutes

> **Ce que ce document est.** Le parcours le plus court pour installer **drave** et lancer
> les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
> développement. Chaque commande et chaque sortie ont été **rejouées le 2026-11-15** sur un
> clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
> Le relevé complet, les temps et le contrôle négatif sont dans
> [`reports/rapport-quickstart.md`](../../reports/rapport-quickstart.md) et
> [`reports/quickstart.json`](../../reports/quickstart.json).

**Prérequis** : Python **3.10+**, `git`, un terminal. Aucun GPU, aucun modèle, aucune clé pour
le chemin par défaut : le produit est **CPU, hors ligne et déterministe**.

## 1. Cloner

```bash
git clone https://github.com/stephanedenis/drave.git
cd drave
```

> **Les sous-modules (optionnels).** `tools/structures` (les données de S) et `tools/docwatch`
> sont des sous-modules. Le clone ci-dessus ne les prend pas : le produit (`analyser`, `evaluer`,
> `restituer`) fonctionne **sans** eux. Pour les initialiser — si leurs URLs sont acces
… [5268 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification croisée : nombre réel de contrôles, sous-modules, durées, en-cours

- **bash** `{"command": "cd /tmp/drave-clone-final && echo '--- compte des contrôles ---' && grep -cE '^dit (✅|❌)' tools/porte-produit.sh; grep -nE '^dit (✅|❌)|^ko=|^if ' tools/porte-produit.sh | head -40; echo '--- .gitmodules ---' && cat .gitmodules", "description": "Count checks in porte-produit and read git … [9 caractères tronqués]`

  ```
--- compte des contrôles ---
0
8:ko=0
34:if sortie=$(python3 tools/drave.py profils --texte "Le chat dort." --json 2>&1) \
51:if [ -n "$a" ] && [ "$a" = "$b" ]; then dit ✅ "rejeu : $a deux fois"; else dit ❌ "rejeu instable : '$a' vs '$b'"; ko=1; fi
53:if python3 tools/tests/test_produit.py >/tmp/porte-produit-tests.log 2>&1; then
59:if python3 tools/tests/test_evaluer_strict.py >/tmp/porte-produit-strict.log 2>&1; then
65:if python3 tools/verifier_schema_produit.py --gold 20 >/tmp/porte-produit-valide.log 2>&1; then
71:if python3 tools/tests/test_produit_libre.py >/tmp/porte-produit-libre.log 2>&1; then
77:if sortie=$(python3 tools/drave.py restituer "Le chat dort." 2>&1) \
84:if sortie=$(python3 tools/drave.py restituer "Le chat dort." --canonique --json 2>&1) \
98:if sortie=$(python3 tools/drave.py restituer "Le chat dort." --roles --json 2>&1) \
113:if python3 tools/tests/test_restitution.py >/tmp/porte-produit-restitution.log 2>&1; then
119:if python3 tools/tests/test_restitution_v2.py >/tmp/porte-produit-restitution-v2.log 2>&1; then
125:if python3 tools/tests/test_schema_produit.py >/tmp/porte-produit-schema.log 2>&1; then
132:if [ "$code" -eq 3 ] && printf '%s' "$refus" | py
… [545 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && echo '=== README durées/portes ===' && grep -n -i \"toutes-les-portes\\|5 h\\|heures\\|4 min\\|durée\\|passe\" README.md; echo '=== README dépôt dev/S ===' && grep -n -i \"dépôt de développement\\|sous-module\\|structures\" README.md", "description": "Grep R … [39 caractères tronqués]`

  ```
=== README durées/portes ===
34:`bash tools/porte-produit.sh` (18 contrôles, ~4 min).
48:sait pas ce qui se passe dedans, et on ne peut ni le découper ni le répartir.
126:**Le transport existe** : deux processus se passent des flux (protocole **v5**, modes dense / listes / blocs / lot
160:   **qualité de traducteur** : la traduction est-elle fidèle, et le sens passe-t-il ?
304:bash tools/toutes-les-portes.sh        # toutes les portes (~5 h)
313:à 0,694×) ; le **tagger API à 0,9572** contre 0,8625 hors ligne (+9,47, pour deux centimes les 612 phrases) ;
=== README dépôt dev/S ===
36:**Mesuré au 20/11 (dépôt de développement)** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),
275:| le **serveur de documentation** (sous-module) | `tools/docwatch/` · [dépôt public](https://github.com/stephanedenis/docwatch) |
281:**Sous-module.** `tools/docwatch/` est un dépôt Git indépendant. Après un clone :
  ```

### 🤖 Assistant

⏵ Comptage exact des contrôles de `porte-produit.sh` et lecture complète

- **read** `{"file_path": "/tmp/drave-clone-final/tools/porte-produit.sh"}`

  ```
<path>/tmp/drave-clone-final/tools/porte-produit.sh</path>
<type>file</type>
<content>
1: #!/usr/bin/env bash
2: # porte-produit — le premier produit : la CLI répond, le JSON est valide, le rejeu est identique.
3: #
4: # Ce qu'elle vérifie : `drave --version`, `analyser` (fr et en) rend un JSON parsable avec des
5: # étiquettes, `rejouer` rend le même sha256 deux fois, et le smoke test passe.
6: set -uo pipefail
7: cd "$(dirname "$0")/.." || exit 1
8: ko=0
9: dit() { printf '  %s %s\n' "$1" "$2"; }
10: 
11: ver=$(python3 tools/drave.py --version 2>&1)
12: case "$ver" in drave*) dit ✅ "version : $ver" ;; *) dit ❌ "version : $ver"; ko=1 ;; esac
13: 
14: for langue in fr en; do
15:   case "$langue" in
16:     fr) texte="Le chat dort sur le toit." ;;
17:     en) texte="The cat sleeps on the roof." ;;
18:   esac
19:   sortie=$(python3 tools/drave.py analyser "$texte" --langue "$langue" --json 2>&1)
20:   if printf '%s' "$sortie" | python3 -c "
21: import json, sys
22: d = json.load(sys.stdin)
23: assert d['langue'] == '$langue', d.get('langue')
24: assert len(d['etiquettes']) > 5, len(d['etiquettes'])
25: assert any(e['niveau'] == 'syntagme' for e in d['etiquettes'])
26: assert any(e['n
… [6103 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de `en-cours.md` (heure, compteurs, registre, publication)

- **bash** `{"command": "cd /tmp/drave-clone-final && wc -w docs/pilotage/en-cours.md && sed -n '1,90p' docs/pilotage/en-cours.md", "description": "Read start of en-cours.md"}`

  ```
1608 docs/pilotage/en-cours.md
# En ce moment

**Mis à jour : 2026-11-25, 22 h 45 HNE (nuit close ; passe 94 portes, 91/3)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
>
> **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
>
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
> rendent un **diff** (voir [continuité](../methode/continuite.md)).

## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../
… [8289 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"rouge\\|18\\|sous-module\\|structures\" docs/produit/demarrage.md | head -30; echo '=== README 270-310 ===' && sed -n '265,315p' README.md", "description": "Grep demarrage rouges and read README tail"}`

  ```
21:> **Les sous-modules (optionnels).** `tools/structures` (les données de S) et `tools/docwatch`
22:> sont des sous-modules. Le clone ci-dessus ne les prend pas : le produit (`analyser`, `evaluer`,
24:> `git submodule update --init --recursive` ; sur cette machine, l'URL de `tools/structures` est
33:Le CLI fonctionne sans sous-modules ; l'écart que cela produit est dit au § 3.
61:(les sous-modules restent optionnels, voir § 1) :
78:**Sans le sous-module S**, `bash tools/porte-produit.sh` a **6 contrôles rouges attendues sur 18**
86:## 3. Les commandes (sorties d'un clone sans sous-module)
89:> `tools/structures` (son URL dans `.gitmodules` est un chemin local). C'est ce qu'un débutant
90:> obtient. Le dépôt de développement, avec ce sous-module, rend `rôle=agent`, `GV → chat`, et
108:**Clone sans `tools/structures`** : `rôle=objet` ; le dépôt de développement rend `rôle=agent` et `→ chat`.
132:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.
142:POS         exactitude 86.25 %  (fermé 93.73 %, ouvert 79.18 %)
=== README 270-310 ===
| vous cherchez… | allez à |
|---|---|
| **l'état c
… [3931 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de l'heure, des compteurs et de la note de publication dans `en-cours`

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"clone\\|registre\\|sessions / mandats\\|heartbeat\\|publication\\|publi\" docs/pilotage/en-cours.md | head -30", "description": "Grep en-cours for clone/registre/heartbeat"}`

  ```
46:- **Bloquants** : heartbeat à rafraîchir (mandat actif). **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).
72:| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
73:| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` (local, non versionné ; un clone public ne le porte pas) — lire `awk '$1 ~ /^porte-/ && $2'` |
98:**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; le clone public **distant** ne porte pas les docs du 25/11, alors qu'un clone **local** du dépôt passe la revue — **pousser** (décision humaine).
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && date && git log -1 --format='%H%n%ad%n%cd' --date=iso && echo '--- mtimes ---' && stat -c '%y %n' docs/pilotage/en-cours.md docs/produit/demarrage.md README.md REPRISE.md", "description": "Check system time, commit date and file mtimes"}`

  ```
mer 25 nov 2026 22:51:50 EST
105cd420597d55e56d2a99563c743ce632bfa648
2026-11-25 22:46:22 -0500
2026-11-25 22:46:22 -0500
--- mtimes ---
2026-11-25 22:49:17.421017647 -0500 docs/pilotage/en-cours.md
2026-11-25 22:49:17.423691909 -0500 docs/produit/demarrage.md
2026-11-25 22:49:17.408456367 -0500 README.md
2026-11-25 22:49:17.409017620 -0500 REPRISE.md
  ```

### 🤖 Assistant

⏵ Lecture de la fin de `en-cours.md` (reste, publication, heartbeat)

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '85,135p' docs/pilotage/en-cours.md", "description": "Read en-cours tail and publication note"}`

  ```
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run à `--compteur-suite` (données neuves) ; la porte propre (0,29) ; N4.
**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : M0/M1, P2, RTL), A6.2.
**R** : la décision de routage du tagger (option b) ; J4 — l'or de rôles mesuré (second annotateur **0,71**, adjudication à faire).
**B** : B13 (gold neuronal) ; B10.3. **Panini** : 26 signatures V14, calibration 42/44. **L** : la pragmatique, r353.
**D** : 11 livres Wikisource, Gutenberg.
**Publication** : `s/v7` est **en avance** sur `origin/s/v7` ; le clone public **distant** ne porte pas les docs du 25/11, alors qu'un clone **local** du dépôt passe la revue — **pousser*
… [1359 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"porte-produit\\|4 min\\|durée\\|minutes\" reports/rapport-quickstart.md | head -20; echo '--- quickstart json ---'; python3 - <<'EOF'\nimport json\ntry:\n    d=json.load(open('reports/quickstart.json'))\n    print(type(d), list(d)[:20] if isinst … [146 caractères tronqués]`

  ```
1:# T3 — le démarrage en 5 minutes : clone public, installation, trois commandes, JSON, tagger, erreurs
68:Le « 5 minutes » est humain : lecture, activation, vérification. La machine fait le reste en
69:**13,64 s** ; le document est écrit pour tenir en cinq minutes de lecture et d'exécution.
194:clone public. C'est le compromis honnête : le parcours de 5 minutes **tient**, la qualité
--- quickstart json ---
<class 'dict'> ['schema', 'version', 'date', 'tache', 'document', 'verdict', 'environnement', 'temps_s', 'commandes', 'tagger', 'erreurs', 'controle_negatif', 'fichiers']
  ```

### 🤖 Assistant

⏵ Inspection du diff du commit de validation pour repérer ce qui a été corrigé

- **bash** `{"command": "cd /tmp/drave-clone-final && git show --stat --oneline HEAD | head -20 && echo '=== DIFF ===' && git show HEAD -- README.md REPRISE.md docs/produit/demarrage.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -300", "description": "Show HEAD commit diff for key docs"}`

  ```
105cd4205 DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE
 README.md                                          |  11 +-
 docs/methode/contexte.md                           |   3 +-
 docs/pilotage/en-cours.md                          |  10 +-
 docs/pilotage/references-non-regression.md         |   5 +
 docs/pilotage/roadmap.md                           |   2 +-
 docs/produit/demarrage.md                          |   7 +-
 journal/2026-11-25/README.md                       |   5 +-
 journal/2026-11-25/docs.md                         |   3 +-
 journal/README.md                                  |   4 +-
 .../3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | 191 ++++++++++++++++++++
 .../rapport.md                                     |  17 +-
 .../74947af5-ce2e-400f-9db0-8f14e210946f/digest.md | 197 +++++++++++++++++++++
 .../rapport.md                                     |  31 +++-
 .../97c79989-7c08-4a4f-94c3-58afd1fa4677/digest.md |  37 ++++
 journal/sessions/MANIFEST.md                       |   8 +-
 15 files changed, 492 insertions(+), 39 deletions(-)
=== DIF
… [8525 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des 6 rouges réellement observées dans la session de validation

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"6 rouges\\|six rouges\\|rouges attendues\\|porte-produit\" journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | head -20", "description": "Grep parent session digest for 6 reds"}`

  ```
7979:Sans sous-module : les 5 commandes passent (code 0), mais le produit se dégrade (rôle=objet au lieu de rôle=agent ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, porte-produit.sh échoue : 6 contrôles rouges sur 18 (tests rôle=agent, alternative, exemples de doc).
7983:2. README : « porte-produit.sh (10 contrôles, ~2 min) » ; le script en exécute 18, prend ~4-5 min et sort rouge ici.
7989:Note : 7/10. Point restant : documenter le mode sans sous-module de porte-produit.sh (6 rouges attendues, 18 contrôles, ~4 min) — sinon le premier contributeur croit le dépôt cassé.
8003:**Sans sous-module** : les 5 commandes passent (code 0), mais le produit se dégrade (`rôle=objet` au lieu de `rôle=agent` ; F1 81,88 %/attachement 88,70 % au lieu de 79,02 %/99,58 %). Surtout, `porte-produit.sh` échoue : **6 contrôles rouges sur 18** (tests `rôle=agent`, `alternative`, exemples de doc).
8007:2. README : « porte-produit.sh (10 contrôles, ~2 min) » ; le script en exécute **18**, prend ~4-5 min et sort rouge ici.
8013:**Note : 7/10.** Point restant : documenter le mode sans sous-module de `porte-produit.sh` (6 rouges attendues, 18 contrôles, ~4 min) — sinon le premier contr
… [1037 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn -i \"alternative\" reports/rapport-quickstart.md docs/produit/*.md reports/quickstart.json 2>/dev/null | head -15", "description": "Grep alternative in quickstart docs"}`

  ```
docs/produit/demarrage.md:79:(rôle=agent, alternative, exemples) : ce n'est pas un dépôt cassé, le produit de base reste mesurable.
docs/produit/exemples.md:11:> `meta.partition`/`meta.alternative` ; v1 reste lue
docs/produit/exemples.md:76:- `meta.alternative` : la liste des autres segments du groupe (`type`, `debut`, `fin`, `source`,
docs/produit/exemples.md:96:           partition:.meta.partition, alternative:.meta.alternative, candidats,
docs/produit/exemples.md:494:  (`membres: 3` ; rang 1 = REL longue, rang 2 = GV, rang 3 = REL courte) et `meta.alternative`
docs/produit/exemples.md:496:  `partition:.meta.partition, alternative:.meta.alternative` (voir le `FILTRE` du § 0).
docs/produit/README.md:17:> `version: 2`) : le schéma v2 ajoute `meta.partition` et `meta.alternative`, et la **version 1
docs/produit/README.md:65:(`"drave.annotation"`) et `version` (`2`) ; en v2, `meta.partition` et `meta.alternative`
docs/produit/README.md:282:Quatre vues (`--partition`) : `alternative` (défaut : les deux segments restent, `meta.alternative`
docs/produit/README.md:285:(l'ancienne sortie). Le défaut est `alternative`.
docs/produit/README.md:289:`meta.alternative` ; les autres n'en portent
… [673 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport de validation antérieur pour comparer les 6 constats

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '7960,8015p' journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md", "description": "Read prior validation result in digest"}`

  ```
3. roadmap, file : « non bloqué : N (le palier 1) » vs `natif-plan.md` : « la donnée (3–6 Go propres) | le palier 1 bloqué ».
4. `contexte.md` recopie « AGENTS 1 200, en-cours 2 000, tâche 1 200 » puis « Ne pas recopier les budgets ici ».
5. `en-cours` renvoie à `work/portes-1125-05h00/registre.txt`, absent du clone (`work/` inexistant) : passe invérifiable.
6. Mineur : « onze champs » annoncés, douze dans `en-cours` (« Fait » en plus).

**Note : 7/10.** Routage et règles clairs, mais compteurs faux, heartbeat périmé et registre absent empêchent de vérifier l'état seul.
**Point restant :** réconcilier `en-cours` avec l'outillage (compteurs, heartbeat, registre) avant d'ouvrir un cycle.

### 👤 Utilisateur

Agent 74947af5-ce2e-400f-9db0-8f14e210946f sent a message: 
Parcours réel effectué dans /tmp/drave-clone-check2 (lecture seule, arbre resté propre, commit 1628118ff).

Où en est le projet (25/11, nuit close) : moteur mature (A1–A8, quelques lignes bloquées), produit exploitable (POS 86,25 %, F1 79,02 %, attachement 99,58 % avec tools/structures), natif en cours (N2), 94 portes, 91 vertes (2 rouges tolérées, sessions de circonstance). Sur ce clone : revue_documentation.py, porte-ta
… [4660 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '1,20p' docs/produit/demarrage.md && echo '--- git show demarrage full ---' && git show HEAD -- docs/produit/demarrage.md | sed -n '1,80p'", "description": "Re-read quickstart note and its diff"}`

  ```
# Démarrage en 5 minutes

> **Ce que ce document est.** Le parcours le plus court pour installer **drave** et lancer
> les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
> développement. Chaque commande et chaque sortie ont été **rejouées le 2026-11-15** sur un
> clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
> Le relevé complet, les temps et le contrôle négatif sont dans
> [`reports/rapport-quickstart.md`](../../reports/rapport-quickstart.md) et
> [`reports/quickstart.json`](../../reports/quickstart.json).

**Prérequis** : Python **3.10+**, `git`, un terminal. Aucun GPU, aucun modèle, aucune clé pour
le chemin par défaut : le produit est **CPU, hors ligne et déterministe**.

## 1. Cloner

```bash
git clone https://github.com/stephanedenis/drave.git
cd drave
```

--- git show demarrage full ---
commit 105cd420597d55e56d2a99563c743ce632bfa648
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 22:46:22 2026 -0500

    DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE

diff --git a/d
… [1707 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de toutes les mentions docwatch/structures dans le quickstart

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -n -i \"docwatch\\|structures\\|github\" docs/produit/demarrage.md", "description": "Grep docwatch/structures in quickstart"}`

  ```
17:git clone https://github.com/stephanedenis/drave.git
21:> **Les sous-modules (optionnels).** `tools/structures` (les données de S) et `tools/docwatch`
24:> `git submodule update --init --recursive` ; sur cette machine, l'URL de `tools/structures` est
27:> distant ne peut pas les récupérer : seules les pages de S et docwatch en ont besoin.
64:git clone https://github.com/stephanedenis/drave.git
89:> `tools/structures` (son URL dans `.gitmodules` est un chemin local). C'est ce qu'un débutant
108:**Clone sans `tools/structures`** : `rôle=objet` ; le dépôt de développement rend `rôle=agent` et `→ chat`.
132:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && git log --oneline -5 && echo '--- les 3 derniers commits sur demarrage ---' && git log --oneline -5 -- docs/produit/demarrage.md", "description": "Check recent commits history for quickstart"}`

  ```
105cd4205 DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE
85c30035e DOCS — QUICKSTART : CLONE PUBLIC SANS SOUS-MODULES (ILS SONT OPTIONNELS ET LEURS URLS SONT LOCALES) ; LA CONTRIBUTION UTILISE LE MÊME CLONE
ff9e442dd DOCS — QUICKSTART : LE CLONE PUBLIC PEUT ÊTRE EN RETARD SUR s/v7, DEMANDER LA BRANCHE DE DÉVELOPPEMENT
1628118ff DOCS — UN CLONE PUBLIC PASSE LA REVUE : RESSOURCES NON VERSIONNÉES (data/, work/, models/, SOUS-MODULES, PANINI) IGNORÉES PAR LES VÉRIFICATEURS ; LIENS CLIQUABLES VERS ELLES SUPPRIMÉS
4cd052217 DOCS — PUBLICATION SANS COMPTEUR MOUVANT (s/v7 EN AVANCE SUR origin)
--- les 3 derniers commits sur demarrage ---
105cd4205 DOCS — CLONE NEUF SANS SOUS-MODULE : 6 ROUGES DE PORTE-PRODUIT DOCUMENTÉES, N2 RETIRÉ DES CLOS, COMPTEURS ET REGISTRE NON VERSIONNÉS, HEARTBEAT SIGNALÉ, BUDGETS SANS RECOPIE
85c30035e DOCS — QUICKSTART : CLONE PUBLIC SANS SOUS-MODULES (ILS SONT OPTIONNELS ET LEURS URLS SONT LOCALES) ; LA CONTRIBUTION UTILISE LE MÊME CLONE
ff9e442dd DOCS — QUICKSTART : LE CLONE PUBLIC PEUT ÊTRE EN RETARD SUR s/v7, DEMANDER LA BRANCHE DE DÉ
… [466 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale des deux affirmations du quickstart et du décompte des rouges

- **bash** `{"command": "cd /tmp/drave-clone-final && grep -rn \"recurse-submodules\" docs/produit/demarrage.md README.md REPRISE.md; echo \"exit=$?\"; grep -n \"6 contrôles\\|rouges\" journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | tail -10", "description": "Confirm no recurse flag and find r … [12 caractères tronqués]`

  ```
exit=1
6460:docs/pilotage/semaine-2.md:57:| | après-midi | **La clôture** : revue, rapport de semaine 2, état, roadmap, journal, tag. **Pas de passe complète relancée** : le relevé lit `work/portes/` et cible les portes du diff. **21–22 = réserve** pour les décalages. | pilote | rapport semaine 2 + JSON ; portes lues par `awk '$2 != 0'` ; rouges tolérées nommées ; tag `semaine-2-2026-11-20` posé sur le dernier commit de code vert. | toutes |
6581:- les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
6695:5. Passe 91/3 — CORRIGÉ. en-cours l.3 « passe 94 portes, 91/3 » ; l.73 « `sessions` rouge de circonstance (heartbeat rafraîchi, rejouée verte après la passe) ». `references-non-regression.md` l.7 : « 94 portes, 91 vertes, 3 rouges — `indice` … `melange` structurelles ; `sessions` … rejouée verte après la passe ». Aucun « 91/2 ». Registre `work/portes-1125-05h00/registre.txt` : 94 lignes, 91 à 0, 3 non nulles (`indice`, `melange`, `sessions`).
6733:**5. Passe 91/3 — CORRIGÉ.** en-cours l.3 « passe 94 portes, **91/3** » ; l.73 : `sessions` « **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) »
… [2115 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp/drave-clone-final && sed -n '1,30p' docs/produit/demarrage.md | cat -n | sed -n '14,29p'", "description": "Numbered view of quickstart clone note"}`

  ```
14	## 1. Cloner
    15	
    16	```bash
    17	git clone https://github.com/stephanedenis/drave.git
    18	cd drave
    19	```
    20	
    21	> **Les sous-modules (optionnels).** `tools/structures` (les données de S) et `tools/docwatch`
    22	> sont des sous-modules. Le clone ci-dessus ne les prend pas : le produit (`analyser`, `evaluer`,
    23	> `restituer`) fonctionne **sans** eux. Pour les initialiser — si leurs URLs sont accessibles —
    24	> `git submodule update --init --recursive` ; sur cette machine, l'URL de `tools/structures` est
    25	> **locale** (`/home/stephane/...`) et Git refuse le transport `file` par défaut :
    26	> `git -c protocol.file.allow=always submodule update --init --recursive`. Un clone public
    27	> distant ne peut pas les récupérer : seules les pages de S et docwatch en ont besoin.
    28	
    29	```text
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent puis réponse finale

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "Validation finale du clone /tmp/drave-clone-final (HEAD 105cd4205, lecture seule). Résultat en 6 points :\n\n1. **N2 — corrigé.** `docs/pilotage/roadmap.md` : « **clos** : B2.6… N0.3b (parité DRVM ↔ GGUF), B12.10 » — N2 n'y figure plus … [1619 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Résultat final de la validation

**1. N2 — corrigé.** `docs/pilotage/roadmap.md` : « **clos** : B2.6… N0.3b (parité DRVM ↔ GGUF) » — N2 n'y figure plus ; `backlog/index.md` le dit « en cours » et `backlog/dependances.md` le place à la frontière.

**2. `porte-produit.sh` — corrigé.** `README.md` : « (18 contrôles, ~4 min) » ; le script compte bien 18 contrôles. `docs/produit/demarrage.md` : « **Sans le sous-module S**… **6 contrôles rouges attendues sur 18** (rôle=agent, alternative, exemples) ».

**3. Durées — corrigé.** `README.md` : « toutes les portes (~5 h) » ; `REPRISE.md` : « la passe dure **des heures** (≈5 h) ».

**4. Clone — partiel.** La commande est `git clone https://github.com/stephanedenis/drave.git`, sans `--recurse-submodules` (l. 17). La note dit « l'URL de `tools/structures` est **locale** », mais conclut « Un clone public distant ne peut pas les récupérer » et ne donne pas l'URL publique de docwatch (pourtant `https` dans `.gitmodules`).

**5. État — corrigé.** `en-cours.md` : « 2026-11-25, 22 h 45 HNE » (commit à 22 h 46) ; « sessions / mandats | **voir l'outil** » ; registre « local, non versionné ; un clone public ne le porte pas » ; « clone public **distant** » vs « clone **local** ». L'avance de `origin/s/v7` relève de la décision humaine, pas d'un défaut documentaire.

**6. Mesures — corrigé.** `README.md` : « **Mesuré au 20/11 (dépôt de développement)** : POS 86,25 %… F1 0,7902, attachement 238/239 ».

**Note : 9/10 « prêt à contribuer ».**

**Point restant unique** : dans le quickstart §1, préciser que seul `tools/structures` est local/inaccessible et que `tools/docwatch` est public (URL `https`), donc récupérable par un clone distant. La phrase « Un clone public distant ne peut pas les récupérer » est fausse pour docwatch et laisse un contributeur croire qu'aucun sous-module n'est récupérable.

