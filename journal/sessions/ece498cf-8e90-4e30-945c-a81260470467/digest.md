# Session DSH — relecture

- identifiant : `ece498cf-8e90-4e30-945c-a81260470467`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:46:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : auditer et mettre à jour la porte N2 / le palier 1, re-pin sur le meilleur chiffre validé (2,6835 du 142 M q28 si le checkpoint et le mètre le confirment), et écrire une proposition de critère du palier 1 v4.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py. Tu peux modifier tools/porte-n2.sh, tools/porte_n2.py, outils/tests N2 associés, et créer/mettre à jour reports/rapport-porte-n2-repin.md, reports/porte-n2-repin.json, reports/palier1-critere-v4.md, reports/palier1-critere-v4.json ; ne modifie pas les autres rapports existants sans nécessité. Ne tue aucun processus.

OBJECTIF :
1. Lire tools/porte-n2.sh, tools/porte_n2.py, reports/n2-porte-propre-142m.json, reports/rapport-n2-porte-propre-142m.md, reports/n2-porte-propre.json, reports/palier1-critere-v3.json, docs/pilotage/natif-plan.md (lecture seule), et inventorier work/n2ac (checkpoints, sidecars, mètres eval_longueurs.py/rope_model.py) ainsi que work/n2* liés au palier 1.
2. Vérifier localement, en exécutant la porte/mètre (GPU disponible, ~30 s par mesure) :
   - quel checkpoint donne réellement 2,6835 (142 M q28) et quel est son chemin/side-car/sha256 ;
   - `bash tools/porte-n2.sh --mode mesure` sur ce checkpoint (ou la commande équivalente) et le chiffre val/test reproduit ;
   - la porte actuelle par défaut (2,7856) et ses constantes épinglées.
3. Si le checkpoint 2,6835 existe, est sain et reproductible : re-pinner proprement la porte N2 sur ce checkpoint par défaut (ou ajouter un point de référence 2,6835 clairement documenté si le point 2,7856 reste pour l'archive), mettre à jour les constantes de référence/tolérance dans tools/porte_n2.py et les tests associés, faire en sorte que `bash tools/porte-n2.sh` reste verte en mode non-régression (seuil 2,80) et imprime le statut absolu seuil 2,5 (manque 0,1835) ; vérifier le contrôle négatif (permutation) et le déterminisme. Ajoute un test/garde si possible.
4. Si le checkpoint n'existe pas ou ne reproduit pas 2,6835, ne casse rien : documente le blocage précis dans reports/porte-n2-repin.json et propose le re-pin conditionnel ; laisse la porte inchangée ou améliore seulement la documentation/test.
5. Rédiger la proposition de **critère du palier 1 v4** : lis le v3 et les mesures (palier1-critere-v3.json, seeds 1234/7/42, 73 M/34 M 0/3, q28 2/3, PPL 2,6835 vs 2,5), propose un critère pré-enregistré clair et falsifiable qui distingue q28 des petits modèles sans être arbitraire, avec contrôles négatifs et commandes ; mesure/verifie ce qui est possible avec les données présentes (pas de nouvel entraînement lourd). Écris reports/palier1-critere-v4.md + JSON ; ne touche pas à natif-plan/roadmap (le main l'intégrera).
6. Exécuter les tests/gardes concernés : `bash tools/porte-n2.sh` (ou `--sans-controle` si lent), tests N2 complets, et `bash tools/porte-trois-niveaux.sh` pour non-régression éventuelle. Ne lance pas de full pass.

Livrable final : diff des fichiers, sorties chiffrées de la porte avant/après (val/test, seuil, manque), résultat des tests, contenu clé de la proposition v4, blocages éventuels. Signale tout artefact manquant.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture des fichiers N2 et inventaire des checkpoints/outils

- **bash** `{"command": "pwd && ls -la && ls -la tools/porte-n2.sh tools/porte_n2.py reports/n2-porte-propre-142m.json reports/rapport-n2-porte-propre-142m.md reports/n2-porte-propre.json reports/palier1-critere-v3.json docs/pilotage/natif-plan.md 2>&1", "description": "List workspace and key N2 files"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
total 212
drwxr-xr-x. 1 stephane stephane    786 11 déc 09:52 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane  10168 11 déc 09:52 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138  7 déc 09:39 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 17 déc 08:45 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1532 16 déc 00:31 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------
… [1929 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/ 2>&1 | head -100; echo '--- n2ac ---'; ls -la work/n2ac 2>&1 | head -100; echo '--- n2* ---'; ls -d work/n2* 2>&1", "description": "Inventory work/n2ac and work/n2*"}`

  ```
total 7104
drwxr-xr-x. 1 stephane stephane    7574 15 déc 18:12 .
drwxr-xr-x. 1 stephane stephane     786 11 déc 09:52 ..
drwxr-xr-x. 1 stephane stephane     242 23 nov 11:35 agent-local
-rw-r--r--. 1 stephane stephane    1040 15 nov 03:23 atomes_cohortes.py
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_portes.sh
-rw-r--r--. 1 stephane stephane    2748  1 déc 15:31 banc-contenu-run1.log
-rw-r--r--. 1 stephane stephane    2736  1 déc 15:35 banc-contenu-run3b.log
-rw-r--r--. 1 stephane stephane    2815  1 déc 15:41 banc-contenu-run3c.log
-rw-r--r--. 1 stephane stephane    2797  1 déc 15:33 banc-contenu-run3.log
-rw-r--r--. 1 stephane stephane   46857  1 déc 15:25 banc-contenu-verif.json
drwxr-xr-x. 1 stephane stephane     562 16 déc 00:36 banc-performance
-rw-r--r--. 1 stephane stephane 1949730 30 nov 12:54 bge-m3-build.log
-rw-r--r--. 1 stephane stephane  132235 30 nov 12:52 bge-m3.log
-rw-r--r--. 1 stephane stephane    1399 30 nov 12:56 bge-test.log
-rw-------. 1 stephane stephane    4179 14 déc 03:03 bilan-nuit-1213.md
drwxr-xr-x. 1 stephane stephane     362 16 nov 03:27 chantier
drwxr-xr-x. 1 stephane stephane    1198 14 déc 04:50 chrono-couches
drwxr-xr-x. 1 steph
… [12951 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
3: #
4: # POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,
5: # contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre
6: # n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil suivi
7: # `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur le
8: # checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,7856** — 5 points de PPL
9: # d'écart pour un mètre qui ne mesure pas la même chose (`load_state_dict(strict=False)` charge
10: # les 127 tenseurs sans rien signaler, et applique une table de positions jamais apprise).
11: # Une porte qui utiliserait `eval_n2_propre.py` conclurait à une catastrophe au lieu d'un manque
12: # de 0,29. Cette porte appelle donc **`work/n2ac/eval_longueurs.py --rope`**, pas l'outil suivi.
13: #
14: # CE QU'ELLE MESURE (une exécution = 4 appels au mètre ; 27 s mesurées p
… [4860 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """porte_n2.py — le corps de `tools/porte-n2.sh` (mesure, contrôles, verdict, JSON).
3: 
4: Ce fichier ne porte **pas** la documentation d'usage : elle est dans `tools/porte-n2.sh`, qui est
5: l'entrée de la porte (globée par `tools/toutes-les-portes.sh`). Il exécute le mètre **existant**
6: `work/n2ac/eval_longueurs.py --rope` — jamais `tools/eval_n2_propre.py`, qui charge l'architecture
7: à positions absolues et rend 8,02 sur le checkpoint de la porte (2,7856 au mètre RoPE).
8: 
9: Découpage : la porte est en bash (usage, artefacts, codes) et le corps ici (sous-processus du
10: mètre, permutation, JSON) pour que les comparaisons de flottants et le JSON ne soient pas écrits
11: en `awk`. Aucun réentraînement, aucune écriture hors du dossier temporaire et du `--json` demandé.
12: """
13: from __future__ import annotations
14: 
15: import argparse
16: import hashlib
17: import json
18: import os
19: import pathlib
20: import random
21: import shutil
22: import subprocess
23: import sys
24: import tempfile
25: import time
26: from datetime import da
… [20514 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | head -100; echo '--- recent log ---'; git log --oneline -15", "description": "Check git status and recent history"}`

  ```
M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M tools/interactions/actions.py
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
--- recent log ---
d29959e32 Programme I — clôture : synthèse vague 2 corrigée (A13–A298, latences A259 dernier run, attributions A23/A62/A91/A123/A146), état 16 h 45
5ed7c62c9 Programme I — clôture : corrections audit A300 (en-cours 10 fiches mesurées, plan-interactions final 144/144/9 modules/72 surfaces/494 tests/21 bugs, doublon guide)
6ef4841d9 Programme I — clôture finale vague 2 : 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés, synthèse A13–A298 (6 formats/9 modules/3 capacités/34 commandes/36 clés)
50d359178 Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel 
… [2005 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-porte-propre-142m.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-porte-propre-142m.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-porte-propre.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v3.json", "limit": 250}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-porte-propre-142m.md</path>
<type>file</type>
<content>
1: # N2 — la porte propre : **2,6835** au 142 M q28, le prior pré-entraîné porte le gain (aléatoire 2,9612, lr 2e-4 2,8170) ; le seuil 2,5 manque de **0,1835**
2: 
3: > **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-14 (pose) · **15/12** (contrôles)
4: > **Verdict** : ✅ **le meilleur point de la porte propre est 2,6835** en validation (test **2,7368**)
5: > — **−0,1021** sous la référence 2,7856, **36 %** de l'écart au seuil 2,5 comblé ; il reste
6: > **0,1835**. Les **contrôles du 15/12** disent d'où vient le gain : à architecture égale (142 M),
7: > le **142 M aléatoire** fait **2,9612** (+0,2777 par rapport au q28) et le **142 M lr 2e-4** fait
8: > **2,8170** (+0,1335) ; le **34 M lr 1e-4** fait **2,7551** (+0,0716), le **73 M aléatoire**
9: > **2,8533**, le **73 M init palier 1** **2,9303**. **Le gain vient du prior q28 + lr 1e-4**, pas de
10: > la taille seule ; la capacité aléatoire (73 M ou 142 M) ne bat pas le 34 M à lr 1e-4. Tous les
11: > bras sont **déterministes** (`val == val_bis`), la **permutation** est sensible 
… [9889 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-porte-propre-142m.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.n2-porte-propre-142m",
3:  "version": 2,
4:  "date": "2026-12-15",
5:  "ligne": "N2 — la porte propre < 2,5",
6:  "question": "la capacité, une init pré-entraînée (q28, palier 1) ou le lr ferment-ils l écart au seuil 2,5 sur data/corpus_propre ?",
7:  "dispositif": {
8:   "corpus": "data/corpus_propre (train 3 244 858 o ; val/test 180 224 o ; sha_val d9ffb0bb… ; sha_test 566d467e…)",
9:   "recette": "RoPE, seq 512, window 512, lot 8, graine 1, 8 000 pas = 33 Mo vus (budget de propre512-8k) ; lr 1e-4 sauf mention",
10:   "metre": "tools/porte-n2.sh <pt> --mode mesure (eval_longueurs.py --rope, 8 lots x 16 fenêtres, canal fourni, L 1024) ; courbe eval_longueurs 128/256/512/1024",
11:   "reference_publiee": {
12:    "cas": "propre512-8k.pt",
13:    "params": 34301224,
14:    "init": "work/n2j/base-wiki-45m.pt",
15:    "lr": 0.0003,
16:    "pas": 8000,
17:    "val": 2.7856,
18:    "test": 2.8566,
19:    "permute": 1636.1104,
20:    "courbe": {
21:     "128": 2.9726,
22:     "256": 2.8988,
23:     "512": 2.8443,
24:     "1024": 2.7856
25:  
… [7976 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-porte-propre.json</path>
<type>file</type>
<content>
1: {
2:  "propre512_8k": {
3:   "fichier": "propre512-8k.pt",
4:   "val": "data/corpus_propre",
5:   "positions": "rope",
6:   "L128": 2.9726,
7:   "L256": 2.8988,
8:   "L512": 2.8443,
9:   "L1024": 2.7856
10:  },
11:  "propre512_8k_test": {
12:   "fichier": "propre512-8k.pt",
13:   "val": "/tmp/propre_test",
14:   "positions": "rope",
15:   "L128": 3.0649,
16:   "L512": 2.8875,
17:   "L1024": 2.8566
18:  },
19:  "propre128_32k": {
20:   "fichier": "propre128-32k.pt",
21:   "val": "data/corpus_propre",
22:   "positions": "rope",
23:   "L128": 2.9027,
24:   "L256": 2.9034,
25:   "L512": 3.0464,
26:   "L1024": 3.1107
27:  },
28:  "propre128_32k_test": {
29:   "fichier": "propre128-32k.pt",
30:   "val": "/tmp/propre_test",
31:   "positions": "rope",
32:   "L128": 3.015,
33:   "L512": 3.1104,
34:   "L1024": 3.1876
35:  },
36:  "entrainement_512": {
37:   "modele": "drave-n0-rope",
38:   "parametres": 34301224,
39:   "corpus": "data/corpus_propre/train.txt",
40:   "octets": 3244858,
41:   "pas": 8000,
42:   "seq": 512,
43:   "lot": 8,
44:   "lr": 0.0003,
45:   "graine": 
… [2254 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v3.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.palier1-critere-v3",
3:  "version": 1,
4:  "date": "2026-12-15T10:59:55",
5:  "critere": {
6:   "nom": "palier 1 v3 — pré-enregistré le 2026-12-15",
7:   "regime": "top40_0.5",
8:   "prompts": [
9:    "La France est",
10:    "Le chat",
11:    "Dans la ville",
12:    "Le gouvernement a décidé",
13:    "Paris est"
14:   ],
15:   "graines": [
16:    1234,
17:    7,
18:    42
19:   ],
20:   "octets": 200,
21:   "regles": [
22:    "UTF-8 : 5/5 sorties strictes, 0 octet invalide",
23:    "mots : mots pleins V14 de la génération >= 0,50 en moyenne",
24:    "boucle : aucun cycle consécutif >= 12 o, aucun segment >= 16 o répété >= 3 fois ; trigrammes <= 3",
25:    "syntaxe : >= 4/5 sorties avec au moins une GV, ciment moyen >= 0,40"
26:   ],
27:   "decision": "passe ssi >= 2 graines sur 3 passent les 4 règles ; greedy mesuré mais non jugeant",
28:   "controles": "poids au hasard (archi q28) et unigramme d'octets, graines 1234, doivent échouer"
29:  },
30:  "dispositif": {
31:   "outil": "tools/banc_palier1_critere_v3.py",
32:   "device": "cuda"
3
… [9461 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v3.json", "offset": 251, "limit": 300}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v3.json</path>
<type>file</type>
<content>
251:       "utf8": true,
252:       "mots": true,
253:       "boucle": false,
254:       "syntaxe": true,
255:       "passe": false
256:      },
257:      "lignes": [
258:       {
259:        "prompt": "La France est",
260:        "texte": " la pression de l'époque de l'époque de son père en 1894. Il entre en 1894 et le frère de Toronto et en 1940, son tend avec sa famille et son sourire à son travail et cherche de l'anglais et de s",
261:        "boucle_v3": true
262:       },
263:       {
264:        "prompt": "Le chat",
265:        "texte": "teur Jamais a reçu le dessin de son arrivée par la commune de The Maria Boudet de Maria Boudet de Maria Boudet de Maria Badet de Maria Badet de Maria Badet de Maria Badet de Maria Badet de Learento ",
266:        "boucle_v3": true
267:       },
268:       {
269:        "prompt": "Dans la ville",
270:        "texte": " de Bersançon et de Venise en Allemagne et le sortie de la commune de Bersançon. Géographie Le village est situé à environ du canton de Denis Augustin dans la région de la Marine au sud-est de l",
271:        
… [11227 caractères tronqués]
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
… [13137 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n2-clean-nuit/ 2>&1; echo '--- work/nuit-26-11 ---'; ls -la work/nuit-26-11/ 2>&1 | head -60; echo '--- palier1 reports ---'; ls -la reports/*palier1* 2>&1; echo '--- tools palier ---'; ls -la tools/*palier* tools/*n2* 2>&1 | head -100", "description": "Inspect n2-clean-nuit … [34 caractères tronqués]`

  ```
total 4741572
drwxr-xr-x. 1 stephane stephane      2046 15 déc 11:03 .
drwxr-xr-x. 1 stephane stephane      7574 15 déc 18:12 ..
-rw-r--r--. 1 stephane stephane      9712 14 déc 19:27 142m.log
-rw-r--r--. 1 stephane stephane      9726 15 déc 10:47 142m_lr2.log
-rw-r--r--. 1 stephane stephane 567761628 15 déc 10:47 142m_lr2_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567785774 15 déc 10:47 142m_lr2_rope_8k.pt
-rw-r--r--. 1 stephane stephane       534 15 déc 10:47 142m_lr2_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane      9663 15 déc 11:02 142m_random.log
-rw-r--r--. 1 stephane stephane 567761628 15 déc 11:02 142m_random_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567786173 15 déc 11:02 142m_random_rope_8k.pt
-rw-r--r--. 1 stephane stephane       517 15 déc 11:02 142m_random_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane 567761628 14 déc 19:27 142m_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567785178 14 déc 19:27 142m_rope_8k.pt
-rw-r--r--. 1 stephane stephane       531 14 déc 19:27 142m_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane      9649 14 déc 19:53 34m_lr1e4.log
-rw-r--r--. 1 stephane stephane 137224796 14 déc 19:53 34m_lr1e4_rope_8k.drvm
-rw-r--r--. 1 stephane steph
… [8932 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n2-clean-nuit/142m_rope_8k.pt.json; echo; echo '--- sha256 (may take a bit) ---'; sha256sum work/n2-clean-nuit/142m_rope_8k.pt; stat -c '%s %y' work/n2-clean-nuit/142m_rope_8k.pt; echo '--- mesure-142m.json ---'; cat work/n2-clean-nuit/mesure-142m.json", "description": "Verify  … [49 caractères tronqués]`

  ```
{
 "modele": "drave-n0-rope",
 "parametres": 141935400,
 "corpus": "data/corpus_propre/train.txt",
 "octets": 3244858,
 "pas": 8000,
 "seq": 512,
 "lot": 8,
 "lr": 0.0001,
 "graine": 1,
 "window": 512,
 "positions": "rope",
 "init": "work/nuit-26-11/q28.pt",
 "perte_finale": 0.9032784104347229,
 "ppl_val": 3.1779070517474564,
 "jetons_val": 32768,
 "tetes": true,
 "drvm": "work/n2-clean-nuit/142m_rope_8k.drvm",
 "sha256_drvm": "d57a0c3c3a395fd2d07ab5728c4d3ae5771ade42ba512425e20975a9851e5832",
 "duree_s": 5476.477614879608
}

--- sha256 (may take a bit) ---
c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f  work/n2-clean-nuit/142m_rope_8k.pt
567785178 2026-12-14 19:27:42.633544885 -0500
--- mesure-142m.json ---
{
 "porte": "porte-n2",
 "version": 1,
 "date_utc": "2026-12-15T00:28:45+00:00",
 "duree_s": 57.2,
 "mode": "mesure",
 "commande": "tools/porte-n2.sh work/n2-clean-nuit/142m_rope_8k.pt --mode mesure --json work/n2-clean-nuit/mesure-142m.json",
 "checkpoint": {
  "chemin": "work/n2-clean-nuit/142m_rope_8k.pt",
  "octets": 567785178,
  "sha256": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f",
  "reference": false,
  "sha256_attendu": "37c5673
… [2818 caractères tronqués]
  ```

- **bash** `{"command": "echo '--- tests n2 ---'; find tools -maxdepth 2 -type f \\( -iname '*n2*' -o -iname '*porte*' \\) | sort; echo '--- grep porte_n2 in tools tests ---'; grep -rl 'porte_n2\\|porte-n2' tools --include='*.py' --include='*.sh' | sort | head -80; echo '--- work/n2ac mètre ---'; ls -la work/n2 … [180 caractères tronqués]`

  ```
--- tests n2 ---
tools/eval_n2_budget.py
tools/eval_n2_propre.py
tools/eval_n2.py
tools/exporter_gguf_dense.py
tools/exporter_gguf.py
tools/importer_udhr.py
tools/porte-a2.6-experts.sh
tools/porte-action.sh
tools/porte-adaptateur-sortie.sh
tools/porte-audit-drapeaux.sh
tools/porte-b1110-hybride.sh
tools/porte-balayage.sh
tools/porte-banc-performance.sh
tools/porte-bloc-code.sh
tools/porte-bloc-linguistique.sh
tools/porte-bloc-maths.sh
tools/porte-bloc-tableaux.sh
tools/porte-budget.sh
tools/porte-bus.sh
tools/porte-bus-socket.sh
tools/porte-c4-retard.sh
tools/porte-cerveau.sh
tools/porte-chrono-couches.sh
tools/porte-cic.sh
tools/porte-coalescence.sh
tools/porte-codec-listes.sh
tools/porte-consolidation.sh
tools/porte-corpus-interactions.sh
tools/porte-coupe.sh
tools/porte-cycle-c2.sh
tools/porte-deepseek.sh
tools/porte-delais.sh
tools/porte-diff-couche.sh
tools/porte-document.sh
tools/porte-drvm-listes.sh
tools/porte-echange-experts.sh
tools/porte-episodique.sh
tools/porte-etat.sh
tools/porte-executeur.sh
tools/porte-flux.sh
tools/porte-format.sh
tools/porte-fusion.sh
tools/porte-gain.sh
tools/porte-greffe.sh
tools/porte-harnais-invariants.sh
tools/porte-homeostasie.sh
tools/porte
… [9633 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-critere-v3.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v3.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-critere-v3.md</path>
<type>file</type>
<content>
1: # N — critère palier 1 v3 : **q28 142 M PASSE (2/3 graines)**, 73 M et 34 M refusés (0/3), contrôles refusés
2: 
3: > **Ligne de roadmap** : **N** (le palier 1, le 142 M q28 candidat) · **Date** : 2026-12-15
4: > **Verdict** : ✅ **le critère palier 1 v3, pré-enregistré avant la mesure (commit `61b8a2c44`),
5: > est franchi par le 142 M q28 sur 2 graines sur 3** — graine 1 234 **PASSE** (V14 0,682,
6: > 0 boucle, ciment 0,601, 4/5 GV), graine 7 **PASSE** (V14 0,696, 0 boucle, ciment 0,535, 5/5 GV),
7: > graine 42 **échoue** d'une seule boucle (V14 0,665, ciment 0,563, 5/5 GV ; répétition
8: > « du Parlement du Royaume-Uni… » sur « Le gouvernement a décidé »). Le **palier 1 73 M** est
9: > **refusé sur les 3 graines** (2 boucles à chaque graine ; trigrammes 5, 5, 3) et la **référence
10: > 34 M** aussi (UTF-8 3/5 à la graine 1 234, V14 0,04–0,09, ciment 0,30–0,33). Les **contrôles
11: > négatifs** échouent : poids au hasard (UTF-8 0/5, V14 0,000) et unigramme (UTF-8 0/5, V14 0,014,
12: > ciment 0,394). La décision pré-enregistrée (**≥ 2 graines sur 3**) es
… [8155 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v3.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """banc_palier1_critere_v3.py — le critère palier 1 v3, pré-enregistré avant la mesure.
3: 
4: POURQUOI v3. Le critère v2 (3 prompts, 1 graine 1234, boucle cycle >= 8 o) a refusé
5: q28 sur une seule répétition immédiate de 8 octets ; le contrôle 3 graines a montré
6: que la graine décidait (q28 2/3, 73 M 1/3). v3 rend la décision robuste au tirage :
7: 5 prompts, 3 graines, seuil de boucle >= 12 o (et segment >= 16 o répété >= 3 fois),
8: décision à la majorité (>= 2/3 graines passent les 4 règles).
9: 
10: LES RÈGLES v3 (pré-enregistrées ; une graine passe ssi les 4 règles tiennent sur
11: les 5 prompts) :
12:   1. UTF-8 : 5/5 sorties strictes, 0 octet invalide ;
13:   2. mots : mots pleins V14 de la génération >= 0,50 en moyenne ;
14:   3. boucle : aucun cycle consécutif >= 12 o, aucun segment >= 16 o répété >= 3 fois
15:      (non chevauchant), trigrammes de mots générés <= 3 ;
16:   4. syntaxe : >= 4/5 sorties avec au moins une GV, ciment moyen >= 0,40.
17: Décision : le modèle passe v3 ssi >= 2 graines sur 3 passent ; le greedy
… [7628 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv 2>&1; echo '--- python ---'; ls -l ~/gpu-env/bin/python 2>&1; ~/gpu-env/bin/python -c 'import torch; print(torch.__version__, torch.cuda.is_available())' 2>&1; echo '--- meter head ---'; sed -n '1,12 … [162 caractères tronqués]`

  ```
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 1152 MiB, 16384 MiB, 11 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %
--- python ---
lrwxrwxrwx. 1 stephane stephane 7 31 jui 08:53 /home/stephane/gpu-env/bin/python -> python3
2.11.0+cu130 True
--- meter head ---
#!/usr/bin/env python3
"""eval_longueurs.py — la courbe de longueur d'un point de contrôle (absolu ou RoPE).

Le mètre est celui de N2 (`work/n2j/evalue_canal.py`) : canal fourni, fenêtres Van der Corput
dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle
longueur, y compris **1 000 octets** (la porte R1.1).

Usage :
  PYTHONPATH=. ~/gpu-env/bin/python work/n2ac/eval_longueurs.py <point.pt> \
      --longueurs 128,256,512,1000 [--rope] [--val data/wiki_fr/propre]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "work/n2j")

import torch  # noqa: E402

from tools.eval_n2_propre import charge, charger_bytes  # noqa: E402
import evalue_canal as ec  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("point")
    ap.add_argumen
… [4223 caractères tronqués]
  ```

- **bash** `{"command": "echo '--- tools/tests ---'; ls -la tools/tests 2>&1 | head -80; echo '--- test dirs ---'; find . -maxdepth 2 -type d -name '*test*' -not -path './work/*' -not -path './.git/*' | sort; echo '--- grep porte-n2 across tracked docs/reports/tools ---'; grep -rn 'porte-n2\\|porte_n2' tools do … [183 caractères tronqués]`

  ```
--- tools/tests ---
total 296
drwxr-xr-x. 1 stephane stephane  1634 16 déc 10:18 .
drwxr-xr-x. 1 stephane stephane 23406 16 déc 12:22 ..
drwxr-xr-x. 1 stephane stephane    90 15 nov 04:00 cic
drwxr-xr-x. 1 stephane stephane    76 29 oct 15:50 code
drwxr-xr-x. 1 stephane stephane   230 30 oct 12:57 documents
drwxr-xr-x. 1 stephane stephane  4664 16 déc 16:21 interactions
drwxr-xr-x. 1 stephane stephane  1090 27 nov 15:37 linguistique
drwxr-xr-x. 1 stephane stephane    26 29 oct 15:58 maths
drwxr-xr-x. 1 stephane stephane  2344 27 nov 15:42 __pycache__
-rw-------. 1 stephane stephane  7758  3 nov 11:21 qualifier_politique_drvm.py
-rw-------. 1 stephane stephane  6567  2 nov 21:15 qualifier_porte_bouge_drvm.py
-rw-------. 1 stephane stephane  5290  2 nov 18:45 qualifier_porte_drvm.py
-rw-r--r--. 1 stephane stephane  5997  4 nov 08:44 qualifier_porte_fenetre_drvm.py
-rw-------. 1 stephane stephane  5982  3 nov 11:21 qualifier_porte_minute_drvm.py
-rw-------. 1 stephane stephane  7580  2 nov 20:11 qualifier_porte_mobile_drvm.py
-rw-------. 1 stephane stephane  6445  2 nov 21:22 qualifier_porte_sto_drvm.py
-rw-------. 1 stephane stephane  6007  2 nov 21:29 qualifier_porte_sto_graines.py

… [8917 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,220p' tools/toutes-les-portes.sh; echo '--- porte-trois-niveaux ---'; sed -n '1,200p' tools/porte-trois-niveaux.sh", "description": "Read gate registry and three-level gate script"}`

  ```
#!/bin/bash
# toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait.
#
# POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS
# (`--attn-window` en réparti) que le v7 avait **délibérément retiré** en faisant voyager les
# trois réglages dans la trame (`main.rs:4432`). La porte ne pouvait donc plus passer — et
# personne ne l'a vu, parce que les portes étaient lancées **une par une**, à la main, quand
# on touchait la fonctionnalité du jour. Une porte qu'on croit verte et qui n'a pas tourné est
# exactement le défaut que ce dépôt traque (un drapeau inerte, une mesure qui ne mesure rien) :
# ici, appliqué aux instruments eux-mêmes.
#
# Ce que fait ce script, et ce qu'aucun autre ne faisait :
#   1. il lance **TOUTES** les `tools/porte-*.sh`, séquentiellement ;
#   2. il ne s'arrête PAS à la première rouge — il veut le tableau, pas la première tuile ;
#   3. il borne chaque porte dans le temps (`DELAI`, 1800 s par défaut) : une porte qui pend
#      est une porte ROUGE, pas une porte qu'on attend ;
#   4. il garde le journal de chacune (`JOURNAUX`) et n'affiche qu'une ligne par porte ;
#   5. il sort en 1 s'il y a la moindre rouge, en
… [8408 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv 2>&1; echo '--- references non-regression ---'; cat docs/pilotage/references-non-regression.md 2>&1 | head -160; echo '--- portes.md excerpts ---'; grep -n 'porte-n2\\|N2' docs/methode/portes.md 2>&1 | head -40",  … [57 caractères tronqués]`

  ```
pid, process_name, used_gpu_memory [MiB]
--- references non-regression ---
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Passe du 16/12 (nuit, 00 h 32 → 02 h 27) :** **99 portes, 96 vertes, 3 rouges** —
> `indice` (851 s) et `melange` (104 s) **tolérées** ; `porte-tableaux` **rouge de circonstance**
> (page `en-cours.md` datée du 15/12, dernier commit daté du 16/12), **corrigée** (page au 16/12) et
> **rejouée verte** ; `porte-trois-niveaux` (**99ᵉ porte**) **verte dans la passe** (test N1 neural
> 4/4 inclus). `cargo test --release` **167 verts**. Journal `work/portes/nuit-1612/registre.txt`.
>
> **Passe du 15/12 (soir, 15 h 20 → 17 h 16) :** **99 portes, 96 vertes, 3 rouges** —
> `indice` (856 s) et `melange` (106 s) **tolérées** ; `porte-lecteur` **rouge de circonstance**
> (la ligne N de `docs/pilotage/roadmap.md` devenue trop longue pour le contrôleur R0.2),
> **corrigée** (ligne N conden
… [6902 caractères tronqués]
  ```

- **bash** `{"command": "echo '--- tests referencing n2/rope/eval_longueurs/evalue_canal ---'; grep -rn 'eval_longueurs\\|rope_model\\|evalue_canal\\|porte.n2\\|propre512\\|142m_rope' tools/tests tools/*.py 2>/dev/null | head -100; echo '--- all files in tools/tests/linguistique ---'; ls -la tools/tests/linguis … [279 caractères tronqués]`

  ```
--- tests referencing n2/rope/eval_longueurs/evalue_canal ---
tools/porte_n2.py:2:"""porte_n2.py — le corps de `tools/porte-n2.sh` (mesure, contrôles, verdict, JSON).
tools/porte_n2.py:4:Ce fichier ne porte **pas** la documentation d'usage : elle est dans `tools/porte-n2.sh`, qui est
tools/porte_n2.py:6:`work/n2ac/eval_longueurs.py --rope` — jamais `tools/eval_n2_propre.py`, qui charge l'architecture
tools/porte_n2.py:31:REF_PT = "work/n2ac/propre512-8k.pt"
tools/porte_n2.py:49:METER = "work/n2ac/eval_longueurs.py"
tools/porte_n2.py:52:N_LOTS, FENETRES = 8, 16       # ce que fait evalue_canal.ppl
tools/porte_n2.py:62:    "Le mètre est CUDA-only (evalue_canal.fenetres fait .cuda()) : sans GPU, la porte sort 2.",
tools/porte_n2.py:195:    tmp = pathlib.Path(tempfile.mkdtemp(prefix="porte-n2-"))
tools/porte_n2.py:331:        print(f"  ✅ porte-n2 : {raison}")
tools/porte_n2.py:333:        print(f"  ❌ porte-n2 : {anomalies[0][1]}")
tools/porte_n2.py:355:            "porte": "porte-n2",
tools/porte_n2.py:360:            "commande": " ".join(["tools/porte-n2.sh"] + sys.argv[1:]),
--- all files in tools/tests/linguistique ---
total 2396
drwxr-xr-x. 1 stephane stephane   1090 27 nov 15:37 .
… [3447 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,260p' reports/rapport-porte-n2.md; echo '--- other report 142m? ---'; ls -la reports/*142* reports/*porte-n2* 2>&1", "description": "Read original porte-n2 report and list related reports"}`

  ```
# N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856

> **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-12-01 · **Verdict** : le
> chiffre publié **2,7856** (PPL RoPE à 1 024 octets sur `data/corpus_propre`) est **reproduit à
> l'identique** (2,7856 deux fois, test **2,8566**, contrôle permuté **1 636,11**), et il tient
> maintenant dans une porte : **`tools/porte-n2.sh`**, 27 s de GPU, code **0** en non-régression
> (≤ 2,80), code **1** en mode chantier (seuil 2,5). Le seuil scientifique **n'est pas atteint** :
> il manque **0,2856** en validation et **0,3566** en test. Le **palier 1** (`mix1024-100m-palier1.pt`,
> 73,4 M, positions absolues, corpus wiki de 3,7 Go) donne **13,4683** au mètre absolu et
> **34,4472** au mètre RoPE sur le corpus propre : **aucun** de ces chiffres n'est comparable à
> son **3,02** (autre corpus, autre architecture) ni au seuil **2,5**.

## La question

`reports/rapport-etat-n2.md` laisse trois choses à faire : retrouver et **reproduire** le
checkpoint qui donne 2,7856, **écrire** la porte qui n'existait pas, et **mesurer** le palier 1
sans confondre son 3,02 av
… [12410 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des checkpoints et mesure de la porte avant modification

- **bash** `{"command": "cat work/n2ac/propre512-8k.pt.json 2>&1; echo; sha256sum work/n2ac/propre512-8k.pt work/n2-clean-nuit/142m_rope_8k.pt; stat -c '%n %s' work/n2ac/propre512-8k.pt work/n2-clean-nuit/142m_rope_8k.pt; mkdir -p work/n2-repin; echo '=== BASELINE DEFAULT GATE ==='; bash tools/porte-n2.sh --jso … [197 caractères tronqués]`

  ```
{
 "modele": "drave-n0-rope",
 "parametres": 34301224,
 "corpus": "data/corpus_propre/train.txt",
 "octets": 3244858,
 "pas": 8000,
 "seq": 512,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "window": 512,
 "positions": "rope",
 "init": "work/n2j/base-wiki-45m.pt",
 "perte_finale": 0.8525079488754272,
 "ppl_val": 3.363862704237594,
 "jetons_val": 32768,
 "tetes": true,
 "drvm": "work/n2ac/propre512-8k.drvm",
 "sha256_drvm": "b2034de3cd0d84f4ea2481fe5f7b449eabf5534e4a8463fa0b000fbb73fb8bcf",
 "duree_s": 1561.0706672668457
}

37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc  work/n2ac/propre512-8k.pt
c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f  work/n2-clean-nuit/142m_rope_8k.pt
work/n2ac/propre512-8k.pt 137248474
work/n2-clean-nuit/142m_rope_8k.pt 567785178
=== BASELINE DEFAULT GATE ===
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/propre512-8k.pt (137 248 474 o)
  sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, s
… [695 caractères tronqués]
  ```

- **bash** `{"command": "echo '=== MESURE 142M q28 ==='; bash tools/porte-n2.sh work/n2-clean-nuit/142m_rope_8k.pt --mode mesure --json work/n2-repin/avant-142m.json 2>&1 | tee work/n2-repin/avant-142m.log; echo \"EXIT=${PIPESTATUS[0]}\"", "description": "Measure 142M q28 checkpoint with full gate", "timeoutMs" … [9 caractères tronqués]`

  ```
=== MESURE 142M q28 ===
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/142m_rope_8k.pt (567 785 178 o)
  sha256       : c1203b2a133ee354…825f  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,6835   (14.9 s)
  val   1 024 : 2,6835   (15.0 s, exécution 2)
  test  1 024 : 2,7368   (15.0 s)
  perm. 1 024 : 2113,0265   (15.2 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,6835 ; aucun seuil appliqué
  json         : work/n2-repin/avant-142m.json
EXIT=0
  ```

- **bash** `{"command": "grep -rn 'porte-n2\\.json\\|porte_n2\\|n2-porte-propre\\|REF_VAL_1024\\|REF_SHA\\|2.7856' tools --include='*.py' --include='*.sh' 2>/dev/null | grep -v tools/porte_n2.py | grep -v tools/porte-n2.sh | head -100; echo '--- check docs/README/reports index mention ---'; grep -rn 'rapport-po … [241 caractères tronqués]`

  ```
--- check docs/README/reports index mention ---
reports/README.md:124:| [`rapport-etat-n2.md`](rapport-etat-n2.md) | **B13** — l'état de N2 (porte propre, `porte-n2.sh`) |
reports/INDEX.md:878:| [rapport-porte-n2.md](rapport-porte-n2.md) | N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856 |
--- check tests that run all tools/tests ---
tools/porte-banc-performance.sh:16:if python3 tools/tests/test_banc_performance.py >"$tmp/tests.log" 2>&1; then
tools/porte-bloc-linguistique.sh:7:python3 -m unittest discover -s tools/tests/linguistique -p 'test_bloc_linguistique.py' || { echo "❌ tests"; exit 1; }
tools/porte-bloc-linguistique.sh:8:python3 tools/tests/test_profils.py || { echo "❌ profils CLI"; exit 1; }
tools/porte-bloc-linguistique.sh:11:python3 tools/tests/linguistique/gold.py >/dev/null || { echo "❌ gold"; exit 1; }
tools/porte-bloc-linguistique.sh:12:python3 tools/tests/linguistique/evaluer_gold.py --json /tmp/pensee-gold-porte.json >/dev/null || { echo "❌ évaluation gold"; exit 1; }
tools/porte-cic.sh:85:src = "tools/tests/cic/corpus_dor_cic_v1.json"
tools/porte-cic.sh:104:src = "tools/tests/cic/corpus_dor_c
… [1758 caractères tronqués]
  ```

- **bash** `{"command": "git ls-files tools/porte-n2.sh tools/porte_n2.py reports/porte-n2.json reports/rapport-porte-n2.md reports/n2-porte-propre-142m.json reports/rapport-n2-porte-propre-142m.md reports/palier1-critere-v3.json reports/palier1-critere-v3.md 2>&1; echo '--- HEAD version of porte_n2.py vs workt … [298 caractères tronqués]`

  ```
reports/n2-porte-propre-142m.json
reports/palier1-critere-v3.json
reports/porte-n2.json
reports/rapport-n2-porte-propre-142m.md
reports/rapport-porte-n2.md
tools/porte-n2.sh
tools/porte_n2.py
--- HEAD version of porte_n2.py vs worktree ---
--- reports/porte-n2.json current ---
{
 "porte": "porte-n2",
 "version": 1,
 "date_utc": "2026-12-01T20:21:01+00:00",
 "duree_s": 26.7,
 "mode": "non-regression",
 "commande": "tools/porte-n2.sh --json reports/porte-n2.json",
 "checkpoint": {
  "chemin": "work/n2ac/propre512-8k.pt",
  "octets": 137248474,
  "sha256": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc",
  "reference": true,
  "sha256_attendu": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc",
  "sidecar": {
   "modele": "drave-n0-rope",
   "parametres": 34301224,
   "corpus": "data/corpus_propre/train.txt",
   "octets": 3244858,
   "pas": 8000,
   "seq": 512,
   "lot": 8,
   "lr": 0.0003,
   "graine": 1,
   "window": 512,
   "positions": "rope",
   "init": "work/n2j/base-wiki-45m.pt",
   "perte_finale": 0.8525079488754272,
   "ppl_val": 3.363862704237594,
   "jetons_val": 32768,
   "tetes": true,
   "drvm": "work/n2ac/propre512-8k.drvm",
   "sha25
… [1252 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/porte-n2 2>&1; ls -la work/palier1-banc 2>&1 | head -40; echo '--- corpus propre files ---'; ls -la data/corpus_propre; cat reports/corpus-propre.json 2>&1 | head -100; echo '--- q28 sidecar ---'; cat work/nuit-26-11/q28.pt.json 2>&1 | head -80", "description": "Inventory N2 … [36 caractères tronqués]`

  ```
total 12
drwxr-xr-x. 1 stephane stephane  122  1 déc 15:16 .
drwxr-xr-x. 1 stephane stephane 7608 17 déc 08:49 ..
-rw-r--r--. 1 stephane stephane 3411  1 déc 15:11 essai-chantier.json
-rw-r--r--. 1 stephane stephane 3292  1 déc 15:09 essai-nominal.json
-rw-r--r--. 1 stephane stephane 3733  1 déc 15:16 palier1-mesure.json
drwxr-xr-x. 1 stephane stephane   48  1 déc 15:14 passe
total 684
drwxr-xr-x. 1 stephane stephane    264  1 déc 15:24 .
drwxr-xr-x. 1 stephane stephane   7608 17 déc 08:49 ..
-rw-r--r--. 1 stephane stephane   3664  1 déc 15:23 banc.log
-rw-------. 1 stephane stephane  18167  1 déc 15:24 banc.py
-rw-r--r--. 1 stephane stephane   1117  1 déc 15:07 banc-reference.log
-rw-------. 1 stephane stephane   2222  1 déc 15:24 fix_unigramme.py
-rw-------. 1 stephane stephane   7230  1 déc 15:16 merge.py
-rw-r--r--. 1 stephane stephane  37448  1 déc 15:25 mesures.json
-rw-r--r--. 1 stephane stephane  12800  1 déc 15:07 mesures-reference.json
-rw-------. 1 stephane stephane   1996  1 déc 15:05 parite.py
drwxr-xr-x. 1 stephane stephane    124  1 déc 15:59 __pycache__
-rw-r--r--. 1 stephane stephane    978  1 déc 15:05 rejeu.py
-rw-r--r--. 1 stephane stephane 591144  1 déc 15:00 v
… [2695 caractères tronqués]
  ```

- **bash** `{"command": "find . -path './.git' -prune -o -iname '*n2*' -print | sort | head -200; echo '--- grep test n2 in reports/docs ---'; grep -rn 'test_porte_n2\\|tests N2\\|tests.*porte-n2' reports docs tools 2>/dev/null | head -80", "description": "Find all N2-named files and test mentions"}`

  ```
./build/lib/tools/eval_n2_budget.py
./build/lib/tools/eval_n2_propre.py
./build/lib/tools/eval_n2.py
./data/diabla/raw/diabla.en2fr.eval-filter
./data/diabla/raw/diabla.en2fr.orig
./data/diabla/raw/diabla.en2fr.ref
./docs/pilotage/backlog/N2-distillation.md
./docs/theorie/glossaire/entrees/qwen2-5-0-5b-instruct.md
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/0qbew88n21ddnwb6z1k3c569g.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/5n2jpy2bo43jkkdsmfcj45uep.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/6jigc2sfygf7kswn2b7k2dxtf.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/9z8ss1etar1nt9gd93n2i6gxo.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/dfg65cn2vxp5jozf8n5kqz3td.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0ha1ydoyk1ud3yft6j59/dsoivn2d0bcfpaqsfpuslw0w6.o
./drave-core/target/debug/incremental/drave-0ch6ew45qonjn/s-hobgqicrtr-1tjtwv2-88zfr0h
… [15997 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,180p' tools/porte-n2.sh; echo '--- test_n1_neural_rsn head (is this N2?) ---'; sed -n '1,80p' tools/tests/test_n1_neural_rsn.py; echo '--- test_rsn_noyau head ---'; sed -n '1,60p' tools/tests/test_rsn_noyau.py", "description": "Review gate usage and candidate N2 tests"}`

  ```
#!/bin/bash
# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
#
# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,
# contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre
# n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil suivi
# `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur le
# checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,7856** — 5 points de PPL
# d'écart pour un mètre qui ne mesure pas la même chose (`load_state_dict(strict=False)` charge
# les 127 tenseurs sans rien signaler, et applique une table de positions jamais apprise).
# Une porte qui utiliserait `eval_n2_propre.py` conclurait à une catastrophe au lieu d'un manque
# de 0,29. Cette porte appelle donc **`work/n2ac/eval_longueurs.py --rope`**, pas l'outil suivi.
#
# CE QU'ELLE MESURE (une exécution = 4 appels au mètre ; 27 s mesurées pour la référence,
# 39 s pour le 73 M du palier 1) :
#   1. identité du checkpoint : sha256 épinglé + sidecar (paramètres, window, positions, corpus) ;
# 
… [11674 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,260p' tools/banc_palier1_critere.py", "description": "Read v2 bench metric definitions"}`

  ```
#!/usr/bin/env python3
"""banc_palier1_critere.py — le critère du palier 1 réécrit (v2) et mesuré sur le 142 M q28.

POURQUOI. Le critère du palier 1 disait « 50 octets cohérents sur 3 prompts ; répétition
≤ 3 » ([docs/pilotage/natif-plan.md]). Le banc du 2026-12-01 a montré qu'il ne mesure pas
ce qu'on croit : à 50 octets, « répétition ≤ 3 » est satisfait par du bruit, 50 octets ne
contiennent qu'un cycle, le décodage n'est pas nommé et la cohérence n'est pas définie.
Ce banc **pré-enregistre** un critère v2, puis le mesure sur :
  - le **candidat 142 M** (`work/nuit-26-11/q28.pt`, 141 935 400 paramètres, 100 000 pas,
    PPL val 2,760 sur `data/wiki_mix/propre/val.txt`) ;
  - le **palier 1** 73 M (`work/n2ac/mix1024-100m-palier1.pt`, PPL 3,021) ;
  - la **référence** 34 M (`work/n2ac/mix1024-60k.pt`, PPL 2,404) ;
  - deux **contrôles négatifs** : poids au hasard (même architecture que q28) et unigramme
    d'octets du corpus (aucune structure).

LE CRITÈRE v2 (pré-enregistré avant la mesure) — décodage **top-40 / T = 0,5** (graine
1 234), **3 prompts** fixes, **200 octets** générés par prompt :
  1. **UTF-8** : 3/3 sorties strictes, 0 octet invalide ;
  2. **mots** : mots pleins 
… [9592 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n2-clean-nuit/critere_seeds.py; echo '--- critere-seeds.json ---'; cat reports/palier1-critere-seeds.json; echo '--- v2 report key results ---'; grep -n 'seeds\\|graine\\|q28\\|73 M\\|34 M\\|0,50\\|ciment\\|boucle' reports/rapport-palier1-critere.md | head -120", "description": … [43 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""critere_seeds.py — robustnesse exploratoire du critère v2 : 3 graines, top-40/0,5, q28 et 73 M."""
import json, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import tools.banc_palier1_critere as bc
bc.VOCAB_V14 = bc.charger_vocab_v14()
bc.VOCAB_50K = bc.charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
analyseur = bc.bl.Heuristique()
out = {"seeds": [1234, 7, 42], "regime": "top40_0.5", "n": 200, "modeles": {}}
for nom in ("q28_142m", "palier1_73m"):
    m, cfg, _ = bc.charger_modele(bc.MODELES[nom]["pt"], "cuda")
    out["modeles"][nom] = {}
    for g in out["seeds"]:
        lignes = []
        for prompt in bc.PROMPTS:
            gen = bc.generer(m, prompt, 200, 40, 0.5, g)
            m200 = bc.mesurer_gen(gen, analyseur)
            m200.update({"prompt": prompt})
            lignes.append(m200)
        ag = bc.agreger(lignes)
        out["modeles"][nom][str(g)] = {"agregat": {k: ag[k] for k in (
            "mots_valides_v14_generation", "boucles", "repetition_trigrammes_generation_max",
            "ciment", "sorties_avec_gv")}, "jugement": bc.juger(ag)}
        print(nom, g, out["mode
… [11394 caractères tronqués]
  ```

- **bash** `{"command": "git ls-files | grep -i 'n2\\|porte' | head -100; echo '--- .gitignore ---'; cat .gitignore; echo '--- work/n2ac inventory names only ---'; ls work/n2ac | tr '\\n' ' ' | fold -sw 160 | head -80", "description": "Check tracked N2 files and n2ac inventory"}`

  ```
docs/methode/portes.md
docs/pilotage/backlog/A8.0-portes-ppl.md
docs/pilotage/backlog/N2-distillation.md
docs/schemas/natif-portes.svg
docs/schemas/pensee-portefeuille.svg
docs/theorie/glossaire/entrees/porte-de-correction.md
docs/theorie/glossaire/entrees/porte-de-format.md
docs/theorie/glossaire/entrees/porte-drave.md
docs/theorie/glossaire/entrees/porte.md
docs/theorie/glossaire/entrees/qwen2-5-0-5b-instruct.md
docs/theorie/synthese/03-les-modes-et-les-portes.md
docs/theorie/synthese/schemas/portes.svg
journal/2026-09-30/portes.md
journal/2026-10-01/portes.md
journal/2026-10-02/portes.md
journal/2026-10-03/portes.md
journal/2026-10-04/portes.md
journal/2026-10-05/portes.md
journal/2026-10-07/portes.md
journal/2026-10-08/portes.md
journal/2026-10-09/portes.md
journal/2026-10-10/portes.md
journal/2026-10-11/portes.md
journal/2026-10-12/portes.md
journal/2026-10-13/portes.md
journal/2026-10-14/portes.md
journal/2026-10-15/portes.md
journal/2026-10-16/portes.md
journal/2026-10-17/portes.md
journal/2026-10-21/portes.md
journal/2026-10-24/portes.md
journal/2026-10-25/portes.md
journal/2026-10-26/portes.md
journal/2026-10-27/portes.md
journal/2026-10-29/portes.md
journal/2026-10-30/por
… [8773 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport torch\nfor p in ['work/nuit-26-11/q28.pt','work/n2-clean-nuit/142m_rope_8k.pt','work/n2ac/mix1024-100m-palier1.pt','work/n2ac/mix1024-60k.pt']:\n    ck=torch.load(p,map_location='cpu',weights_only=False)\n    print(p, ck.get('config'))\nPY\necho '-- … [241 caractères tronqués]`

  ```
work/nuit-26-11/q28.pt {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 896, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
work/n2-clean-nuit/142m_rope_8k.pt {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 896, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 512, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
work/n2ac/mix1024-100m-palier1.pt {'vocab': 256, 'd_model': 640, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 640, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
work/n2ac/mix1024-60k.pt {'vocab': 256, 'd_model': 384, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 512, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 1024, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
--- rope_model head ---
#!/usr/bin/env python3
"""rope_model.py — la variante **positions relatives** du modèle natif (R1.1/R1.2).

Le modèle de `tools/native_model.py` ajoute une **position apprise absolue
… [6670 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn 'palier1\\|palier 1\\|critère.*v3\\|critere-v3' reports/README.md reports/INDEX.md 2>/dev/null | head -40; echo '--- rapport-etat-n2.md head ---'; sed -n '1,80p' reports/rapport-etat-n2.md; echo '--- existing v4? ---'; ls -la reports/*v4* 2>&1", "description": "Check documentat … [38 caractères tronqués]`

  ```
reports/README.md:63:| [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) | **N2** — la **porte propre** au **142 M q28** : **2,6835** val (test 2,7368), reste **0,1835** ; contrôles 15/12 : **aléatoire 2,9612**, **lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M palier 1 2,9303 |
reports/README.md:66:| [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) | **N** — critère palier 1 **v3** pré-enregistré : **q28 PASSE 2/3 graines** (1234, 7 ; 42 : 1 boucle), **73 M/34 M refusés 0/3**, contrôles refusés |
reports/README.md:68:| [`rapport-palier1-critere.md`](rapport-palier1-critere.md) | **N** — le critère du palier 1 réécrit (**v2** pré-enregistré) : **q28 142 M refusé d'une règle** (boucle 8 o, 1/3 sorties), **73 M de deux**, **34 M de trois** ; robustesse 3 graines : **q28 2/3**, 73 M 1/3 ; contrôles refusés ; q28 V14 **0,681**, ciment **0,595** |
reports/INDEX.md:25:| [rapport-100m-palier1.md](rapport-100m-palier1.md) | Le 100 M sur le palier 1 (3,44 Go) — le test de la donnée |
reports/INDEX.md:27:| [rapport-150m-nuit.md](rapport-150m-nuit.md) | Le palier 1 : deux 142 M, deux corpus, 110 000 pas — v1 garde la PPL, v2 gagne l'échant
… [8368 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Re-pin de la porte N2 sur le 142 M q28 (2,6835) et archive 2,7856

- **bash** `{"command": "cp tools/porte_n2.py work/n2-repin/porte_n2.py.avant; cp tools/porte-n2.sh work/n2-repin/porte-n2.sh.avant; echo sauvegarde-ok", "description": "Backup gate files before editing"}`

  ```
sauvegarde-ok
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "\"\"\"porte_n2.py — le corps de `tools/porte-n2.sh` (mesure, contrôles, verdict, JSON).\n\nCe fichier ne porte **pas** la documentation d'usage : elle est dans `tools/porte-n2.sh`, qui est\nl'entrée de  … [1658 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "# — la référence épinglée (le checkpoint de la porte publiée, 03/11 02:01) —\nREF_PT = \"work/n2ac/propre512-8k.pt\"\nREF_SHA = \"37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc\"\nREF_ … [1748 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "LIMITES = [\n    \"PPL n'est pas lecture : un chiffre sous 2,5 ne prouverait pas la restitution (règle du miroir).\",\n    \"2,7856 est le meilleur de quatre longueurs choisi sur la validation ; le test … [2091 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **bash** `{"command": "grep -n 'REF_\\|a\\.point\\|reference\\|version\\|archive' tools/porte_n2.py", "description": "Locate remaining reference usages in gate body"}`

  ```
11:(`work/n2ac/propre512-8k.pt`, 34 M) est conservé comme **archive** et rejouable par `--archive`.
38:REF_PT = "work/n2-clean-nuit/142m_rope_8k.pt"
39:REF_SHA = "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f"
40:REF_OCTETS = 567785178
41:REF_PARAMS = 141935400
42:REF_WINDOW = 512
43:REF_POSITIONS = "rope"
44:REF_CORPUS = "data/corpus_propre/train.txt"
45:REF_VAL_1024 = 2.6835          # repin : reports/n2-porte-propre-142m.json
46:REF_TEST_1024 = 2.7368         # repin ; informatif
49:# — la référence archivée (porte publiée du 03/11 02:01, conservée pour l'archive et --archive) —
84:    "L'archive 2,7856 (34 M, lr 3e-4) reste rejouable via --archive ; elle ne définit plus la référence active.",
88:def reference(nom: str = "active") -> dict:
89:    """La référence active (142 M q28, 2,6835) ou l'archive (34 M, 2,7856)."""
90:    if nom == "archive":
92:            "nom": "archive", "pt": ARCHIVE_PT, "sha256": ARCHIVE_SHA,
99:        "nom": "active", "pt": REF_PT, "sha256": REF_SHA,
100:        "octets": REF_OCTETS, "params": REF_PARAMS,
101:        "window": REF_WINDOW, "positions": REF_POSITIONS,
102:        "corpus": REF_CORPUS, "val": REF_VAL_1024,
103:      
… [1833 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "    ap = argparse.ArgumentParser(add_help=False)\n    ap.add_argument(\"point\", nargs=\"?\", default=REF_PT)\n    ap.add_argument(\"--mode\", choices=(\"non-regression\", \"chantier\", \"mesure\"),\n   … [2548 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "    if sidecar is None:\n        conformes.append(\"sidecar .pt.json absent\")\n    else:\n        for cle, attendu in ((\"parametres\", REF_PARAMS), (\"window\", REF_WINDOW),\n                          … [1042 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "        print(\"=== PORTE N2 — perplexité RoPE à %s octets sur le corpus propre ===\" % mille(l))\n        print(f\"  point        : {a.point} ({mille(octets_pt)} o)\")\n        print(f\"  sha256        … [478 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "    ecart_ref = (abs(mesures[\"val\"] - REF_VAL_1024)\n                 if reference and a.longueur == 1024 else None)\n    if ecart_ref is not None and ecart_ref > TOL_REF:\n        anomalies.append((\ … [1726 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "    if ecart_ref is not None:\n        morceaux.append(f\"référence {fr(REF_VAL_1024)} (écart {fr(ecart_ref)})\")", "new_string": "    if ecart_ref is not None:\n        morceaux.append(f\"référence {re … [55 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "    elif sidecar.get(\"positions\") != REF_POSITIONS:", "new_string": "    elif sidecar.get(\"positions\") != METER_POSITIONS:"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "        json_ck = {\n            \"chemin\": a.point,\n            \"octets\": octets_pt,\n            \"sha256\": sha_pt,\n            \"reference\": reference,\n            \"sha256_attendu\": REF_SHA … [2689 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", "old_string": "                \"reference\": ({\"attendu_val_1024\": REF_VAL_1024, \"ecart\": ecart_ref,\n                               \"attendu_test_1024\": REF_TEST_1024,\n                               \"test\": … [709 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py has been updated successfully.
  ```

- **bash** `{"command": "grep -n 'REF_\\|a\\.point\\|ref\\[' tools/porte_n2.py | head -120; echo '--- syntax check ---'; ~/gpu-env/bin/python -m py_compile tools/porte_n2.py && echo py_ok", "description": "Verify edited gate body references and syntax"}`

  ```
38:REF_PT = "work/n2-clean-nuit/142m_rope_8k.pt"
39:REF_SHA = "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f"
40:REF_OCTETS = 567785178
41:REF_PARAMS = 141935400
42:REF_WINDOW = 512
43:REF_POSITIONS = "rope"
44:REF_CORPUS = "data/corpus_propre/train.txt"
45:REF_VAL_1024 = 2.6835          # repin : reports/n2-porte-propre-142m.json
46:REF_TEST_1024 = 2.7368         # repin ; informatif
99:        "nom": "active", "pt": REF_PT, "sha256": REF_SHA,
100:        "octets": REF_OCTETS, "params": REF_PARAMS,
101:        "window": REF_WINDOW, "positions": REF_POSITIONS,
102:        "corpus": REF_CORPUS, "val": REF_VAL_1024,
103:        "test": REF_TEST_1024,
196:    point_arg = a.point if a.point is not None else ref["pt"]
208:    reference = sha_pt == ref["sha256"]
231:        for cle, attendu in (("parametres", ref["params"]), ("window", ref["window"]),
232:                             ("positions", ref["positions"]), ("corpus", ref["corpus"])):
235:    if reference and octets_pt != ref["octets"]:
236:        conformes.append(f"taille {mille(octets_pt)} o (attendu {mille(ref['octets'])} o)")
247:              + (f"  (référence épinglée : {ref['nom']})" if reference else 
… [1390 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour de l'en-tête et des options de tools/porte-n2.sh

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh", "old_string": "# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,\n# contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre\n# n' … [9589 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh has been updated successfully.
  ```

### 🤖 Assistant

⏵ Création du test/garde N2 des constantes et contrôles

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_n2.py", "content": "#!/usr/bin/env python3\n\"\"\"test_porte_n2.py — garde de la porte N2 (re-pin 2,6835, archive 2,7856).\n\nSans GPU par défaut : vérifie les constantes épinglées, les identités des checkpoints\n( … [6746 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_n2.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 tools/tests/test_porte_n2.py; echo \"EXIT=$?\"; echo '--- bash -n ---'; bash -n tools/porte-n2.sh && echo bash_ok; echo '--- help ---'; bash tools/porte-n2.sh --help | head -40", "description": "Run fast N2 guard tests and check help"}`

  ```
OK constantes : active 2,6835 (manque 0,1835), archive 2,7856, seuils 2,80/2,5
OK identités : 2/2 checkpoint(s) local(aux) vérifié(s)
OK permutation : même multiensemble, canal inchangé, mode identité = identité
EXIT=1
--- bash -n ---
bash_ok
--- help ---
USAGE.
  tools/porte-n2.sh [POINT] [--archive] [--mode non-regression|chantier|mesure] [--json FICHIER]
                    [--longueur 1024] [--seuil 2.5] [--non-regression 2.80] [--sans-controle]
  POINT par défaut : work/n2-clean-nuit/142m_rope_8k.pt (référence active re-pinnée, 2,6835).
  --archive : rejoue la référence archivée work/n2ac/propre512-8k.pt (34 M, 2,7856) ; sans
              POINT, sélectionne ce checkpoint et ses constantes (2,7856 / 2,8566).
  --mode mesure : aucun seuil appliqué ni imprimé ; pour un checkpoint **hors référence**
                  (palier 1, autre corpus) dont on veut le chiffre sans verdict. Les contrôles
                  (déterminisme, permutation) restent bloquants.
  --json FICHIER : écrit le JSON complet (verdict, mesures, contrôles, limites).
  --sans-controle : saute test, permutation et seconde mesure (diagnostic rapide, ~15 s pour la
                  référence active, ~7 s pour l'ar
… [794 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh", "old_string": "#   POINT par défaut : work/n2-clean-nuit/142m_rope_8k.pt (référence active re-pinnée, 2,6835).", "new_string": "#   POINT par défaut : work/n2-clean-nuit/142m_rope_8k.pt (référence active re-pinnée, 2, … [93 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_porte_n2.py; echo \"EXIT=$?\"", "description": "Rerun fast N2 guard tests"}`

  ```
OK constantes : active 2,6835 (manque 0,1835), archive 2,7856, seuils 2,80/2,5
OK identités : 2/2 checkpoint(s) local(aux) vérifié(s)
OK permutation : même multiensemble, canal inchangé, mode identité = identité
EXIT=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_n2.py", line 146, in <module>
    test_cli_rapide()
    ~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_porte_n2.py", line 109, in test_cli_rapide
    assert r.returncode == 2, (r.returncode, r.stdout + r.stderr)
           ^^^^^^^^^^^^^^^^^
AssertionError: (1, 'Traceback (most recent call last):\n  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", line 480, in <module>\n    main()\n    ~~~~^^\n  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py", line 195, in main\n    ref = reference("archive" if a.archive else "active")\n          ^^^^^^^^^\nUnboundLocalError: cannot access local variable \'reference\' where it is not associated with a value\n')
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/porte_n2.py')\ns=p.read_text()\ns=s.replace('def reference(nom: str = \"active\") -> dict:', 'def reference_epinglee(nom: str = \"active\") -> dict:')\ns=s.replace('ref = reference(\"archive\" if a.archive else \"active\")', 'ref … [417 caractères tronqués]`

  ```
OK constantes : active 2,6835 (manque 0,1835), archive 2,7856, seuils 2,80/2,5
OK identités : 2/2 checkpoint(s) local(aux) vérifié(s)
OK permutation : même multiensemble, canal inchangé, mode identité = identité
OK CLI : --help, checkpoint absent code 2, longueur non calibrée code 2
PORTE N2 : garde verte
EXIT=0
  ```

### 🤖 Assistant

⏵ Exécution de la porte re-pinnée (défaut, archive, chantier, auto-test permutation)

- **bash** `{"command": "set -u\necho '=== APRES — PORTE DEFAUT (reference active 2,6835) ==='\nbash tools/porte-n2.sh --json work/n2-repin/apres-defaut.json 2>&1 | tee work/n2-repin/apres-defaut.log\ncode_defaut=${PIPESTATUS[0]}; echo \"EXIT=$code_defaut\"\necho; echo '=== APRES — ARCHIVE 2,7856 (--archive) == … [932 caractères tronqués]`

  ```
=== APRES — PORTE DEFAUT (reference active 2,6835) ===
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/142m_rope_8k.pt (567 785 178 o)
  sha256       : c1203b2a133ee354…825f  (référence épinglée : active)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,6835   (25.0 s)
  val   1 024 : 2,6835   (29.7 s, exécution 2)
  test  1 024 : 2,7368   (31.6 s)
  perm. 1 024 : 2113,0265   (26.6 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence active 2,6835 (écart 0,0000)
  non-régression : 2,6835 ≤ 2,80 — tenue (marge 0,1165)
  seuil chantier : 2,6835 < 2,50 — non atteint, manque 0,1835 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,6835 ≤ 2,80 ; le seuil scientifique reste à 0,1835
  json         : work/n2-repin/apres-defaut.json
EXIT=0

=== APRES — ARCHIVE 2,7856 (--archive) ===
=== 
… [4412 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des données v3 pour le critère palier 1 v4

- **bash** `{"command": "cat > work/n2-repin/analyse_v4.py <<'PY'\n#!/usr/bin/env python3\n\"\"\"analyse_v4.py — vérifie le critère palier 1 v4 sur les données v3 existantes (sans entraînement).\"\"\"\nimport json, math, pathlib, sys\nRACINE = pathlib.Path(__file__).resolve().parents[2]\nsys.path.insert(0, str( … [9441 caractères tronqués]`

  ```
EXIT=0
{
 "q28_142m": {
  "textes": 15,
  "utf8_strict": 15,
  "octets_invalides": 0,
  "v14_moyen_global": 0.681,
  "v14_min_graine": 0.6654,
  "v14_max_graine": 0.6957,
  "boucles_total": 1,
  "taux_boucle": 0.0667,
  "trigrammes_max": 3,
  "gv_min_graine": 4,
  "ciment_moyen": 0.566,
  "r1_utf8": true,
  "r2_mots": true,
  "r3_boucle": true,
  "r4_syntaxe_gv": true,
  "ciment_diag_ge_040": true,
  "passe_v4": true,
  "passe_v3": true
 },
 "palier1_73m": {
  "textes": 15,
  "utf8_strict": 15,
  "octets_invalides": 0,
  "v14_moyen_global": 0.6236,
  "v14_min_graine": 0.5875,
  "v14_max_graine": 0.6542,
  "boucles_total": 6,
  "taux_boucle": 0.4,
  "trigrammes_max": 5,
  "gv_min_graine": 5,
  "ciment_moyen": 0.5873,
  "r1_utf8": true,
  "r2_mots": true,
  "r3_boucle": false,
  "r4_syntaxe_gv": true,
  "ciment_diag_ge_040": true,
  "passe_v4": false,
  "passe_v3": false
 },
 "reference_34m": {
  "textes": 15,
  "utf8_strict": 13,
  "octets_invalides": 0,
  "v14_moyen_global": 0.0638,
  "v14_min_graine": 0.0441,
  "v14_max_graine": 0.0885,
  "boucles_total": 0,
  "taux_boucle": 0.0,
  "trigrammes_max": 1,
  "gv_min_graine": 5,
  "ciment_moyen": 0.318,
  "r1_utf8": false,
  "r2_mots":
… [1950 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom math import comb\ndef fisher(a,b,c,d):\n    # two-sided Fisher exact for [[a,b],[c,d]]\n    n=a+b+c+d; r1=a+b; r2=c+d; c1=a+c\n    def p(a): return comb(r1,a)*comb(r2,c1-a)/comb(n,c1)\n    p0=p(a); lo=max(0,c1-r2); hi=min(r1,c1)\n    return sum(p(x) f … [394 caractères tronqués]`

  ```
Fisher boucle q28(1/15) vs 73M(6/15): (0.08007662835249042, 0.036877394636015325)
Wilson q28 loop: (0.011866895493268553, 0.2981652987378003) 73M loop: (0.1982449614134158, 0.6425316987937539)
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv", "description": "Check GPU availability before retrying tests"}`

  ```
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 12385 MiB, 16384 MiB, 100 %
1, 2 MiB, 16384 MiB, 0 %
pid, process_name, used_gpu_memory [MiB]
606249, /home/stephane/gpu-env/bin/python, 3186 MiB
607583, /home/stephane/gpu-env/bin/python, 8118 MiB
  ```

### 🤖 Assistant

⏵ Contrôles N2 sur GPU 1 : auto-test permutation et garde intégrée

- **bash** `{"command": "set -u\necho '=== AUTO-TEST PERMUTATION IDENTITE (GPU 1) ==='\nCUDA_VISIBLE_DEVICES=1 N2_PERMUTATION=identite bash tools/porte-n2.sh --json work/n2-repin/apres-permutation-identite.json 2>&1 | tee work/n2-repin/apres-permutation-identite.log\ncode_perm=${PIPESTATUS[0]}; echo \"EXIT=$cod … [417 caractères tronqués]`

  ```
=== AUTO-TEST PERMUTATION IDENTITE (GPU 1) ===
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/142m_rope_8k.pt (567 785 178 o)
  sha256       : c1203b2a133ee354…825f  (référence épinglée : active)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,6835   (13.4 s)
  val   1 024 : 2,6835   (12.9 s, exécution 2)
  test  1 024 : 2,7368   (13.1 s)
  perm. 1 024 : 2,6835   (13.0 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation INSENSIBLE · test au-dessus du val · référence active 2,6835 (écart 0,0000)
  non-régression : 2,6835 ≤ 2,80 — tenue (marge 0,1165)
  seuil chantier : 2,6835 < 2,50 — non atteint, manque 0,1835 (statut absolu, non appliqué ici)
  ❌ la validation permutée donne 2,6835 (≤ 100) : le mètre ne mesure plus l'ordre
  ❌ porte-n2 : la validation permutée donne 2,6835 (≤ 100) : le mètre ne mesure plus l'ordre
  json         : work/n2-repi
… [509 caractères tronqués]
  ```

- **bash** `{"command": "date -u +'%Y-%m-%dT%H:%M:%SZ'; date +'%Y-%m-%d %H:%M:%S %Z'; git rev-parse --short HEAD; git status --short -- tools/porte_n2.py tools/porte-n2.sh tools/tests/test_porte_n2.py reports/ | head -30", "description": "Check current date and modified files status"}`

  ```
2026-12-17T14:03:29Z
2026-12-17 09:03:29 EST
b211e140e
A  reports/rapport-i12-comptes.md
 M tools/porte-n2.sh
 M tools/porte_n2.py
?? tools/tests/test_porte_n2.py
  ```

### 🤖 Assistant

⏵ Mesure finale propre de la porte re-pinnée (GPU 1) en arrière-plan

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 bash tools/porte-n2.sh --json work/n2-repin/apres-defaut-propre.json > work/n2-repin/apres-defaut-propre.log 2>&1; echo $? > work/n2-repin/apres-defaut-propre.code", "description": "Run final clean default gate on GPU 1", "run_in_background": true}`

  ```
started background job bash-1186
  ```

### 🤖 Assistant

⏵ Rédaction de reports/palier1-critere-v4.json

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.json", "content": "{\n \"schema\": \"drave.palier1-critere-v4\",\n \"version\": 1,\n \"date\": \"2026-12-17\",\n \"statut\": \"proposition pré-enregistrée — vérifiée rétroactivement sur les données v3, pas enco … [15943 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.json</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

background job bash-1186 (bash: CUDA_VISIBLE_DEVICES=1 bash tools/porte-n2.sh --json work/n2-repin/apres-defaut-propre.json > work/n2-repin/apres-defaut-propre.log 2>&1; echo $? > work/n2-repin/apres-defaut-propre.code) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "python3 -c \"import json; d=json.load(open('reports/palier1-critere-v4.json')); print('json v4 ok', len(json.dumps(d)))\"; echo '--- snippet ---'; python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-critere-v3.json'))\ndef juge(ag):\n    textes=sum(x['textes'] for x in ag); … [859 caractères tronqués]`

  ```
json v4 ok 15119
--- snippet ---
q28_142m (True, True, True, True, True)
palier1_73m (True, True, False, True, False)
reference_34m (False, False, True, True, False)
aleatoire (False, False, True, True, False)
unigramme (False, False, True, True, False)
--- final clean run ---
0
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/142m_rope_8k.pt (567 785 178 o)
  sha256       : c1203b2a133ee354…825f  (référence épinglée : active)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,6835   (12.5 s)
  val   1 024 : 2,6835   (12.9 s, exécution 2)
  test  1 024 : 2,7368   (13.1 s)
  perm. 1 024 : 2113,0265   (12.6 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence active 2,6835 (écart 0,0000)
  non-régression : 2,6835 ≤ 2,80 — tenue (marge 0,1165)
  seuil chantier : 2,6835 < 2,50 — non atteint, manque 0,1835 (sta
… [176 caractères tronqués]
  ```

- **bash** `{"command": "sha256sum reports/palier1-critere-v4.json reports/palier1-critere-v3.json; python3 -c \"import json; d=json.load(open('work/n2-repin/apres-defaut-propre.json')); print(d['version'], d['mesures'], d['verdict'], d['reference_active']['nom'], d['checkpoint']['reference_nom'])\"", "descript … [49 caractères tronqués]`

  ```
9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1  reports/palier1-critere-v4.json
93d0113a6912f31aa17ca5b2e6e8bc07d807707eeddc1ec120712dafa706cb42  reports/palier1-critere-v3.json
2 {'val': 2.6835, 'val_bis': 2.6835, 'test': 2.7368, 'permute': 2113.0265} {'code': 0, 'seuils_appliques': True, 'non_regression': True, 'marge_non_regression': 0.1165, 'porte_chantier_atteinte': False, 'manque_chantier': 0.1835, 'anomalies': [], 'avertissements': []} active active
  ```

### 🤖 Assistant

⏵ Rédaction de reports/palier1-critere-v4.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.md", "content": "# N — critère du palier 1 **v4** (proposition pré-enregistrée) : génération q28 conforme sur les données v3, porte N2 non atteinte (2,6835 vs 2,5, manque 0,1835)\n\n> **Ligne de roadmap** : **N … [16815 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/palier1-critere-v4.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Assemblage de reports/porte-n2-repin.json à partir des mesures avant/après

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, datetime\nW=pathlib.Path('work/n2-repin')\ndef L(n): return json.loads((W/n).read_text(encoding='utf-8'))\ndef line(n, pat): return [l.strip() for l in (W/n).read_text(encoding='utf-8').splitlines() if pat in l]\navant_def=L('avant-defaut.json');  … [5983 caractères tronqués]`

  ```
écrit reports/porte-n2-repin.json 30174
drave.porte-n2-repin {'reference_active': 'work/n2-clean-nuit/142m_rope_8k.pt (142 M q28, sha256 c1203b2a…825f)', 'val_1024': 2.6835, 'test_1024': 2.7368, 'seuil_non_regression': 2.8, 'marge_non_regression': 0.1165, 'seuil_chantier': 2.5, 'manque_chantier': 0.1835, 'archive_conservee': 'work/n2ac/propre512-8k.pt (34 M, 2.7856, via --archive)', 'porte_defaut_verte': True, 'seuil_2_5_atteint': False, 'controles': {'determinisme': True, 'permutation': {'ppl': 2113.0265, 'sensible': True}, 'test_superieur_val': True, 'auto_test_permutation_identite_code': 1}}
  ```

### 🤖 Assistant

⏵ Exécution de la non-régression trois-niveaux et des tests N2

- **bash** `{"command": "bash tools/porte-trois-niveaux.sh > work/n2-repin/porte-trois-niveaux.log 2>&1; code=$?; tail -30 work/n2-repin/porte-trois-niveaux.log; echo \"EXIT=$code\"", "description": "Run three-level regression gate", "timeoutMs": 300000}`

  ```
OK noyau refus : 4 preuves invalides + flottant
OK faits flous : min/max 0,4/0,55, jamais promus, falsificateur, contexte, id neutre
OK déterminisme et rejeu (2 exécutions identiques)
RSN 3 niveaux : 5/5 tests
=== N1 : tests surface (miroir, invariance, contrôles) ===
OK déterminisme (2 runs = même empreinte RSN et canonique)
OK encodeur : 36 candidats, 3 prédications canoniques
OK refus du vide (0 candidat, statut refus, décodeur vide)
OK décodeur : surface canonique depuis les seuls corps de candidats
OK miroir minimum : RSN → surface canonique → RSN relue
OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée
OK contrôle négatif : RSN corrompue détectée, rôles permutés → miroir échoue
N1 surface : 7/7 tests
OK compact : 3 allers-retours, 5 refus
OK corpus : mini-corpus, 6 jeux, lexical tenu, formats valides
OK questions/QA : 3 questions, construction QA
OK riche : 8 gabarits génèrent une phrase
OK naturel : exclusion 61 phrases, 4 jeux, format et longueur
OK réel : golds réels hors 61, format et longueur
N1 neural RSN : 6/6 tests (sans torch)
=== N3 : tests du modèle à trois niveaux (banc 22 critères) ===
Modèle natif 3 niveaux : manifeste N1/N2/N3 va
… [1232 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/tests/test_rsn_noyau.py > work/n2-repin/test_rsn_noyau.log 2>&1; c1=$?; python3 tools/tests/test_n1_neural_rsn.py > work/n2-repin/test_n1_neural_rsn.log 2>&1; c2=$?; echo \"test_rsn_noyau EXIT=$c1\"; tail -5 work/n2-repin/test_rsn_noyau.log; echo \"test_n1_neural_rsn EXIT= … [127 caractères tronqués]`

  ```
test_rsn_noyau EXIT=0
OK noyau formel : tri-état, égalité, ordre, modus ponens, degré None
OK noyau refus : 4 preuves invalides + flottant
OK faits flous : min/max 0,4/0,55, jamais promus, falsificateur, contexte, id neutre
OK déterminisme et rejeu (2 exécutions identiques)
RSN 3 niveaux : 5/5 tests
test_n1_neural_rsn EXIT=0
OK questions/QA : 3 questions, construction QA
OK riche : 8 gabarits génèrent une phrase
OK naturel : exclusion 61 phrases, 4 jeux, format et longueur
OK réel : golds réels hors 61, format et longueur
N1 neural RSN : 6/6 tests (sans torch)
  ```

### 🤖 Assistant

⏵ Passe filtrée des portes N2 en arrière-plan et mise à jour du JSON

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 PORTES=\"n2\" DELAI=300 bash tools/toutes-les-portes.sh > work/n2-repin/toutes-portes-n2.log 2>&1; echo $? > work/n2-repin/toutes-portes-n2.code", "description": "Run filtered N2 gates via official registry", "run_in_background": true}`

  ```
started background job bash-1218
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/porte-n2-repin.json')\nd=json.loads(p.read_text(encoding='utf-8'))\nd['tests']['porte_trois_niveaux']={'commande':'bash tools/porte-trois-niveaux.sh','code':0,'resultat':'PORTE TENUE : N1 surface 12/12, N2 RSN 18/18 + 5/5 a … [518 caractères tronqués]`

  ```
ok
  ```

### 🤖 Assistant

⏵ Rédaction de reports/rapport-porte-n2-repin.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2-repin.md", "content": "# N2 — re-pin de la porte propre sur **2,6835** (142 M q28) : val 2,6835 / test 2,7368 reproduits, seuil 2,5 manqué de **0,1835**, archive 2,7856 conservée\n\n> **Ligne de roadmap** : **N2* … [13929 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2-repin.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **job_output** `{"job_id": "bash-1218", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Vérification finale des journaux, liens et diff des fichiers modifiés

- **bash** `{"command": "cat work/n2-repin/toutes-portes-n2.code; cat work/n2-repin/toutes-portes-n2.log; echo '--- registre ---'; find work -maxdepth 2 -path 'work/portes-*' -name 'registre.txt' -printf '%T@ %p\\n' | sort -n | tail -2 | cut -d' ' -f2- | while read f; do echo \"$f:\"; cat \"$f\"; done", "descri … [47 caractères tronqués]`

  ```
0
=== PASSE COMPLÈTE DES PORTES (1 portes, borne 300 s) ===
    journaux : work/portes-1217-09h07
  porte-n2               ✅                         111 s    ✅ porte-n2 : non-régression tenue : 2,6835 ≤ 2,80 ; le seuil scientifique reste à 0,1835
--- 1 vertes, 0 rouges ---
TOUTES LES PORTES SONT VERTES — et elles ont TOUTES tourné, ce que rien ne garantissait avant.
Journaux : work/portes-1217-09h07
--- registre ---
work/portes-1201-15h36/registre.txt:
porte-bloc-tableaux 0 1
porte-document 0 7
porte-etat 0 0
porte-n2 0 26
porte-rsn 0 2
porte-tableaux 0 1
--- 6 vertes, 0 rouges ---
work/portes-1217-09h07/registre.txt:
porte-n2 0 111
--- 1 vertes, 0 rouges ---
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, re\n# record filtered pass\np=pathlib.Path('reports/porte-n2-repin.json'); d=json.loads(p.read_text())\nd['tests']['passe_filtree_portes_n2']={'commande':'PORTES=\"n2\" DELAI=300 bash tools/toutes-les-portes.sh','code':0,'resultat':'1 porte (porte … [1206 caractères tronqués]`

  ```
JSON OK reports/porte-n2-repin.json
JSON OK reports/palier1-critere-v4.json
reports/rapport-porte-n2-repin.md liens 16 invalides []
reports/palier1-critere-v4.md liens 21 invalides []
--- sha v4 ---
9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1  reports/palier1-critere-v4.json
--- git status relevant ---
 M AGENTS.md
M  docs/pilotage/en-cours.md
 M journal/sessions/117e3ac4-aada-4e6f-b352-977bfcd1b463/digest.md
 M journal/sessions/117e3ac4-aada-4e6f-b352-977bfcd1b463/rapport.md
 M journal/sessions/156d7dd6-3c5a-4342-9437-d37d338a0883/digest.md
 M journal/sessions/156d7dd6-3c5a-4342-9437-d37d338a0883/rapport.md
 M journal/sessions/2468e2d5-6f62-431c-996f-09b0e1e24108/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/977989e2-c2f7-4e05-b77e-11e6678e8d35/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/a0a1d8a4-6c6b-4554-a5c8-379d4ebe8931/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/ece498cf-8e90-4e30-945c-a81260470467/digest.md
 M tools/porte-n2.sh
 M tools/porte_n2.py
?? journal/session
… [421 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecte du diff final et envoi du rapport à l'agent parent

- **bash** `{"command": "git diff --stat -- tools/porte_n2.py tools/porte-n2.sh; wc -l tools/tests/test_porte_n2.py reports/rapport-porte-n2-repin.md reports/porte-n2-repin.json reports/palier1-critere-v4.md reports/palier1-critere-v4.json; echo '--- key gate outputs ---'; grep -E 'val   1 024|test  1 024|perm\ … [475 caractères tronqués]`

  ```
tools/porte-n2.sh |  55 +++++++++++++----------
 tools/porte_n2.py | 129 ++++++++++++++++++++++++++++++++++++++++--------------
 2 files changed, 129 insertions(+), 55 deletions(-)
  149 tools/tests/test_porte_n2.py
  212 reports/rapport-porte-n2-repin.md
 1074 reports/porte-n2-repin.json
  251 reports/palier1-critere-v4.md
  307 reports/palier1-critere-v4.json
 1993 total
--- key gate outputs ---
work/n2-repin/avant-defaut.log:  val   1 024 : 2,7856   (7.0 s)
work/n2-repin/avant-defaut.log:  val   1 024 : 2,7856   (6.8 s, exécution 2)
work/n2-repin/avant-defaut.log:  test  1 024 : 2,8566   (7.1 s)
work/n2-repin/avant-defaut.log:  perm. 1 024 : 1636,1104   (6.9 s, graine 0, même canal)
work/n2-repin/avant-defaut.log:  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
work/n2-repin/avant-defaut.log:  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
work/n2-repin/avant-defaut.log:  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
work/n2-repin/apres-defaut-propre.log:  val   1 024 : 2,6835   (12.5 s)
work/n2-repin/apres-defaut-propre.log:  val   1 024 : 2,6835   (12.9 s, exécution 2)
work/n2-repi
… [3157 caractères tronqués]
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Re-pin N2 et critère palier 1 v4 terminés (aucun git add/commit/push ; en-cours/roadmap/AGENTS/journal/backlog/n1_neural_* non modifiés par moi).\n\n1) CHECKPOINT 2,6835 VÉRIFIÉ\n- Chemin : work/n2-clean-nuit/142m_rope_8k.pt ; sidecar  … [5086 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Synthèse finale du re-pin N2 et de la proposition palier 1 v4

**Re-pin N2 effectué et validé ; proposition palier 1 v4 rédigée et vérifiée rétroactivement.**

## 1. Checkpoint 2,6835 confirmé
- **Chemin** : `work/n2-clean-nuit/142m_rope_8k.pt`
- **sha256** : `c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f`
- **567 785 178 o**, **141 935 400 paramètres**, sidecar conforme (`drave-n0-rope`, `window` 512, `positions` rope, corpus `data/corpus_propre/train.txt`).
- Mesure `--mode mesure` : **val 2,6835 = 2,6835**, **test 2,7368**, **permuté 2 113,0265** (code 0).

## 2. Porte avant / après
| | Avant (défaut 2,7856) | Après (défaut 142 M 2,6835) |
|---|---:|---:|
| val 1 024 | 2,7856 = 2,7856 | **2,6835 = 2,6835** |
| test 1 024 | 2,8566 | **2,7368** |
| permuté | 1 636,1104 | **2 113,0265** |
| non-régression ≤ 2,80 | tenue, marge 0,0144 | **tenue, marge 0,1165** |
| seuil 2,5 | manque 0,2856 | **manque 0,1835** |
| code | 0 | **0** |

- Archive `--archive` : `work/n2ac/propre512-8k.pt` rejouée à l’identique (2,7856 / 2,8566 / 1 636,1104), code 0.
- `--mode chantier` : **code 1**, « PPL 2,6835 ≥ 2,50 (manque 0,1835) ».
- Auto-test `N2_PERMUTATION=identite` : **code 1**, « la validation permutée donne 2,6835 (≤ 100) : le mètre ne mesure plus l'ordre ». Un OOM transitoire GPU 0 dû à des processus tiers a été contourné sur GPU 1, sans tuer aucun processus.

## 3. Fichiers modifiés / créés
- **Modifiés** : `tools/porte_n2.py` (+129/-55 avec le shell : référence active 2,6835, constantes `ARCHIVE_*` 2,7856, option `--archive`, JSON v2), `tools/porte-n2.sh` (en-tête/usage/dépendances re-pinnés).
- **Créés** : `tools/tests/test_porte_n2.py`, `reports/porte-n2-repin.json`, `reports/rapport-porte-n2-repin.md`, `reports/palier1-critere-v4.json`, `reports/palier1-critere-v4.md`.
- **Non touchés** : `reports/porte-n2.json`, `reports/n2-porte-propre*.{json,md}`, `tools/n1_neural_*.py`, `docs/pilotage/*`, `AGENTS.md`, `journal/`, `backlog/`. Aucun `git add/commit/push`.

## 4. Tests exécutés
- `python3 tools/tests/test_porte_n2.py` : code 0.
- `CUDA_VISIBLE_DEVICES=1 python3 tools/tests/test_porte_n2.py --integration` : code 0 (2,6835 / test 2,7368 / permuté > 100 / manque 0,1835).
- `bash tools/porte-trois-niveaux.sh` : **code 0** (PORTE TENUE, 22/22 critères, N2 RSN 18/18, N1 neural 6/6).
- `python3 tools/tests/test_rsn_noyau.py` : code 0 (5/5) ; `test_n1_neural_rsn.py` : code 0 (6/6).
- `PORTES="n2" DELAI=300 bash tools/toutes-les-portes.sh` : **1 verte / 0 rouge**, registre `work/portes-1217-09h07/registre.txt`.

## 5. Critère palier 1 v4 (pré-enregistré, sha256 `9c23e044…15e1`)
- **A — génération** : top-40/T=0,5, 200 o, 5 prompts v3, **5 nouvelles graines** (2026, 2718, 31415, 1618, 4242) = 25 sorties ; R1 UTF-8 25/25 strict ; R2 V14 ≥ 0,50 en moyenne et par graine ; R3 boucles ≤ 10 % (≤ 1/15 en dev, ≤ 2/25 en confirmation) + trigrammes ≤ 3 ; R4 ≥ 4/5 GV par graine, **ciment retiré des règles décisives** (non monotone : aléatoire 0,821 > q28 0,566). Décision **jointe** sur l’ensemble, non majoritaire par graine.
- **Vérification rétroactive sur données v3** : q28 **PASS** (V14 0,681 ; 1 boucle/15 = 6,7 % ; trigrammes 3 ; GV ≥ 4/5), 73 M **refusé** (40 % de boucles, trigrammes 5), 34 M **refusé** (UTF-8 13/15, V14 0,064), aléatoire et unigramme **refusés** (UTF-8 0/5, V14 0 / 0,014).
- **Ancrages** : V14 0,50 ≈ 5,6× le max du 34 M (0,0885) et 0,1654 sous le min q28 (0,6654) ; 10 % de boucles entre q28 6,7 % et 73 M 40 % ; Fisher bilatéral q28/73 M = 0,080 sur 15 sorties (indicatif, d’où les 25 sorties de confirmation).
- **B — porte N2 sur le même checkpoint** : PPL val 1 024 < 2,5. **Aujourd’hui B échoue** (2,6835, manque 0,1835 ; test 0,2368), et A n’est pas encore mesuré sur `142m_rope_8k.pt` (le banc v3 mesure le q28 de base, autre checkpoint) → **palier 1 non validé**.
- **Contrôles/falsifiabilité** : aléatoire, unigramme, baselines 73 M/34 M doivent échouer A ; tout contrôle qui passe ou seuil modifié après confirmation rend v4 caduc.

## 6. Artefacts manquants / blocages
- Aucun artefact bloquant (checkpoint, sidecar, mètre, corpus, JSON v3 présents).
- Aucun test N2 préexistant trouvé : `tools/tests/test_porte_n2.py` créé.
- Pour la confirmation v4, il reste à ajouter les options `--graines` / `--modeles` au banc (ou un banc v4) et le support du chargeur RoPE pour mesurer A sur `142m_rope_8k.pt` ; commandes proposées dans le JSON v4.
- Seuil scientifique **< 2,5 toujours non atteint** : **0,1835** en validation, **0,2368** en test.

