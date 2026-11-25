# Session DSH — relecture

- identifiant : `4586c3b7-b963-4483-8177-54150a075c38`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-24 19:12:41
- agent : standard


## Tour 1

### 👤 Utilisateur

étudie différe3ntes stratégies d'implémentation d'architecture drave natif sur fpga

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

⏵ Exploration du dépôt et de l'état courant avant d'étudier les stratégies FPGA

- **bash** `{"command": "ls -la && echo '---' && ls docs && echo '---' && ls reports | head -50", "description": "List repository root and docs"}`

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
drwxr-xr-x. 1 stephane stephane    220 24 nov 18:51 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1172 24 nov 08:08 journal
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1272 16 nov 01:44 pyproject.toml
drwxr-xr-x. 1 stephane stephane     64  6 nov 09:5
… [2411 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -i \"fpga\" --include=*.md --include=*.py --include=*.json --include=*.txt -l . 2>/dev/null | grep -v node_modules | head -50", "description": "Find existing FPGA mentions"}`

  ```
[still running after 60000ms; moved to background job bash-2]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Lecture de l'état courant et recherche ciblée des mentions matérielles

- **job_kill** `{"job_id": "bash-2", "reason": "Recherche grep trop lente, remplacée par l'outil grep"}`

  ```
requested cancellation of job bash-2
  ```

- **bash** `{"command": "wc -l docs/pilotage/en-cours.md docs/pilotage/roadmap.md && ls docs/implantation | head -40 && echo '--- schemas' && ls docs/schemas | head -40", "description": "Check docs sizes and implantation folder"}`

  ```
110 docs/pilotage/en-cours.md
  538 docs/pilotage/roadmap.md
  648 total
banc-lecture.md
bloc-code.md
bloc-linguistique.md
bloc-maths.md
bloc-tableaux.md
configuration-nvme-raid-amd.md
contexte-long.md
convertisseur.md
corpus-gele.md
diehl-cook.md
document-graph.md
encodeur-visuel.md
format-clusters.md
format-flux.md
format-liste-h.md
lecteur-controleur.md
llm-externe.md
moteur-de-pensee.md
numa-segregation.md
pipeline-lecture.md
tete-balayage.md
tokenisation.md
--- schemas
arbre-referents.svg
backlog-dependances.svg
bloc-linguistique-niveaux.svg
bloc-linguistique-substitution.svg
chantiers-decision.svg
chantiers-vision.svg
decision.puml
decision.puml.svg
diehl-cook-architecture.svg
diehl-cook-banc.svg
diehl-cook-boucle.svg
diehl-cook-conformite.svg
diehl-cook-contrat.svg
diehl-cook-dynamique.svg
diehl-cook-memoire.svg
diehl-cook-pipeline.svg
diehl-cook-placements.svg
diehl-cook-taux.svg
diehl-cook-temps.svg
format-flux.svg
heuristique-cascade.svg
heuristique-coloration.svg
heuristique-cout.svg
heuristique-multilingue.svg
heuristique-niveaux.svg
jeux-symboliques.svg
modules-cerveau-langage.svg
natif-anti-patrons.svg
natif-cout-activite.svg
natif-drvm.svg
natif-granularite.svg
natif
… [157 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-24, 18 h 50 HNE (A6.2 mesuré ; bascule ~5,5e-4 ; la nuit)**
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
19: - **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règl
… [10674 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/theorie/ && echo '---' && ls reports | grep -i -E \"fpga|materiel|hardware|natif\" | head -30", "description": "List theory docs and hardware reports"}`

  ```
architecture-native.md
carte.md
contrat-bloc-langue.md
deux-entropies.md
genealogie-des-langues.md
glossaire
glossaire.md
histoire.md
jeux-symboliques.md
lecture-rapide.md
modele-natif.md
modules-cerveau-langage.md
parcours.md
pensee-iterative.md
pre-traitement-linguistique.md
protocole-semantique.md
rsn-3-niveaux.md
rsn-interface.md
semantique-universaux.md
synthese
vision.md
---
bilan-multi-materiel.md
deepseek-natif-300.json
fiche-modele-natif.md
listes-2x2-1m8-natif.json
listes-natif-12m.json
listes-natif-6000.json
listes-natif-densites.json
natif-val-deux-decoupages.json
rapport-bilan-natif.md
rapport-listes-modele-natif.md
rapport-materiel-disque-ou-cpu.md
rapport-natif-exploitable.md
rapport-natif-listes-12m.md
rapport-natif-numpy.md
rapport-natif-val-deux-decoupages.md
  ```

- **grep** `{"pattern": "A5\\.4|FPGA|fpga", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs", "include": "*.md"}`

  ```
Found 78 matches

docs/archive/roadmap-detail-2026-10-29.md
Line 28: | **A — le moteur** | A1–A8 : les formats, le placement, le transport, le rejeu, les matériels | A3.4 (Colab), A5.4 (FPGA), A6.2 (MoE local) — **bloqués** |
Line 95: | A5.1 | **Trois matériels** : SIMD x86, PTX sur Quadro, logique FPGA | ✅ | noyaux écrits et vérifiés |
Line 98: | A5.4 | **Le FPGA** : un opérateur complet, alimenté par le même format de flux | 🧱 | dépend d'un accès matériel (le PE événementiel et le lecteur DDR3 existent et sont vérifiés) |
Line 100: **Prochaine action** : aucune — le 8 bits tardif est gratuit (+0,03 %), le 4 bits +2,7 % ; A5.4 est bloquée par le matériel.
Line 429:    (**corpus absent**), A6.2 (**pas de MoE local**), A3.4 (**compte Colab**), A5.4 (**FPGA**).
Line 460: - **bloqué, nommé** : B1.5 (le corpus d'articles), A3.4 (le compte Colab), A5.4 (le FPGA), A6.2 (pas de MoE
Line 471: | A5.4 FPGA | l'accès au matériel Stratix V | la carte (le design existe) |

docs/methode/relations-humaines.md
Line 107: > et un FPGA en USB. D'autres ressources peuvent être ajoutées. C'est un très grand
Line 123:   fils, 2 GPU liés en NVLink, un FPGA en USB. Les employer quand une mesure le

docs/a
… [13748 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"A5.4\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md 2>/dev/null; echo '---'; ls reports | grep -i -E \"a5|materiel|p2|rtl\" | head -40", "description": "Locate A5.4 roadmap lines and related reports"}`

  ```
docs/pilotage/roadmap.md:29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
docs/pilotage/roadmap.md:220:8. **Les bloqués** : A3.4 ([Colab](../theorie/glossaire/entrees/colab-notebook-tunnel.md)), A5.4 ([FPGA](../theorie/glossaire/entrees/fpga.md)) ; A6.2 ([MoE](../theorie/glossaire/entrees/moe.md) local), B1.5 (corpus scientifique) — on prend la ligne
docs/pilotage/roadmap.md:238:[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
docs/pilotage/roadmap.md:256:[A3.4/A5.4/A6.2] starts at [A2.6]'s end
docs/pilotage/roadmap.md:287:| *
… [2109 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des documents FPGA existants et de l'architecture native

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/bilan-multi-materiel.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md</path>
<type>file</type>
<content>
1: # A5.4 — Opérateur FPGA complet
2: 
3: > **Statut** : bloquée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : l'accès au rig (4 cartes + ring 40G + Ethernet dédiés, à bringup) et le programme RTL
4: > **Ligne de roadmap** : A5.4 · **Fiche de résultat attendue** : rapport-a54-fpga.md (à créer dans `reports/`)
5: > **Résumé** : Exécuter un opérateur complet sur FPGA, alimenté par le même format de flux.
6: > **Glossaire** : [FPGA](../../theorie/glossaire/entrees/fpga.md) · [PE](../../theorie/glossaire/entrees/pe.md) · [événement](../../theorie/glossaire/entrees/evenement.md).
7: 
8: ## Le besoin
9: 
10: Le PE événementiel et le lecteur DDR3 existent et sont vérifiés ; il manque l'accès au matériel
11: Stratix V **et** les quatre pièces qui font un opérateur complet : contrôleur DDR3 réel, séquenceur
12: sur les 168 matrices, chemin retour accumulateur → liste, opérations non matricielles en RTL.
13: 
14: ## L'état (17/11)
15: 
16: **Le matériel n'est plus le blocage principal** : Stéphane dispose de **4 cartes Stratix V** monté
… [2918 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/bilan-multi-materiel.md</path>
<type>file</type>
<content>
1: # Bilan multi-matériel — CPU, FPGA, GPU
2: 
3: État au terme des trois implémentations. Tous les chiffres marqués **mesuré** ont
4: été pris sur cette machine, avec le code de ce dépôt ; ceux marqués *projeté* ou
5: *déduit* le sont explicitement, avec leur base.
6: 
7: Machine : 2 × Xeon E5-2687W v3 (20 cœurs / 40 threads, 125 Go), 2 × Quadro
8: RTX 5000 (16 Go, NVLink 25,78 Go/s), 1 carte Stratix V GS (Storey Peak,
9: DDR3 9,66 Go/s, PCIe Gen3 ×8 6,5 Go/s, QSFP+ 4,8 Go/s).
10: 
11: Modèle de référence pour toutes les comparaisons : **Qwen2.5-0.5B-Instruct Q8_0**,
12: 494 M de poids, 4 864 dimensions cachées, 24 couches. Un token = **352,8 M
13: d'événements** (0,7 Go de listes lues).
14: 
15: ---
16: 
17: ## 1. Ce qui a été construit
18: 
19: | Cible | Livrable | Taille | Vérification |
20: |---|---|---|---|
21: | **CPU** | `drave-core` — moteur d'événements, tokenizer BPE, forward Qwen2, génération, perplexité | **2 547 lignes de Rust, `std` seul, 0 dépendance** | tokens identiques à la référence numpy ; perplexité identique ; 14/14 au banc des décodeurs |

… [8710 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/architecture-native.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/architecture-native.md</path>
<type>file</type>
<content>
1: # Architecture native Drave — le format et le modèle
2: 
3: > **Décision.** Drave ne doit pas être un consommateur de GGUF ni un petit Qwen3-MoE. GGUF est un
4: > **conteneur de tenseurs** ; Qwen3-MoE est une **architecture générique**. Les deux supposent un
5: > modèle **monolithique, dense, exécuté d'un bloc**, alors que Drave est un **graphe de blocs
6: > événementiels**, avec des sorties précoces, des routes, des contrats d'activation et du rejeu.
7: > On repart donc **à neuf** : un format **DRVM** et un modèle **`drave-n0`**, entraîné pour ce
8: > régime, pas adapté après coup.
9: 
10: ## 1. Ce qui ne va pas avec GGUF
11: 
12: GGUF sait stocker des **tenseurs** et des **métadonnées** ; il ne sait pas dire :
13: 
14: | ce dont Drave a besoin | GGUF |
15: |---|---|
16: | un **graphe de blocs** avec ports et régions | absent |
17: | des **sorties précoces** et un **réflexe** | absent |
18: | une **table de routage** (experts, blocs, seuils) | absent |
19: | un **contrat d'activation** (liste valuée, dtype, échelle) | absent |
20: | un **rejeu** reproduct
… [6494 caractères tronqués]
  ```

- **bash** `{"command": "ls -la FPGA-Stratix-V 2>/dev/null || cat .gitmodules; echo '---'; git -C . status --short | head -20; git -C . log --oneline -5", "description": "Inspect FPGA submodule and git state"}`

  ```
[submodule "tools/docwatch"]
	path = tools/docwatch
	url = https://github.com/stephanedenis/docwatch.git
[submodule "tools/structures"]
	path = tools/structures
	url = /home/stephane/Data13TB/stephane/GitHub/drave-structures
---
3daef52c MIROIR AU PAS JUSTE — LE DENSE GAGNE À L'ENTRÉE (3,1280 CONTRE 3,1630) ET À LA SORTIE (0,951 CONTRE 0,868 DE MOTS VALIDES) : LE GAIN DU MASQUE À lr ÉLEVÉ ÉTAIT UN ARTEFACT DE STABILITÉ, LE MIROIR NE LE SAUVE PAS ; LA NUIT SAUVE SES POINTS DE CONTRÔLE
2d5dac1f ÉTAT — EN-TÊTE RESSERRÉ (3 999 MOTS)
7c1e3567 A6.2 — LE CONTRÔLE À CHAUD : UNE SECONDE EXÉCUTION RELIT 16,1 Go (31 510 888 BLOCS) — CHAQUE DÉMARRAGE RELIT LE MODÈLE, C'EST BIEN LE CHARGEMENT
8e5dac7d ÉTAT — EN-TÊTE RESSERRÉ (3 998 MOTS)
2b66f38a PORTES — DEUX PASSES LE 24/11, 93 PORTES 90/3 CHACUNE ; INDICE ET MELANGE STRUCTURELLES, SESSIONS CIRCONSTANCIEL (HEARTBEAT DE LA SESSION COURANTE, RAFRAÎCHI, VERT APRÈS)
  ```

- **bash** `{"command": "ls -d ../FPGA-Stratix-V 2>/dev/null && ls ../FPGA-Stratix-V | head -30; echo '---'; ls .. | head -40", "description": "Locate the FPGA hardware repository"}`

  ```
../FPGA-Stratix-V
device
docs
qsf
README.md
rtl
sim
syn
tb
tools
---
915-SPO (1).com
915-SPO.com
915-SPO.com-2
Ai_Docs
arduino-i2c-scanner
Arduino-IRremote
ArduinoNunchuk
Biblio
Biblio-2
blue-pill-quickstart
bohemian-lab
consolider_panini_research.sh
contcal
copilotage
copilotage-shared
DeDRM_tools
drave-structures
emails
equipement-kindle
equipment-cam-IP-PTZ
equipment-dvr-coax
equipment-hauru
equipment-kamaji
equipment-mystery
equipment-ponyo
equipment-radio
equipment-remarkable
equipment-router
equipment-totoro
ESP32-CAM-Experiments
ESP-Experiments
financemeteo
FPGA-Stratix-V
GitHub-Centralized
gods-eye-view
hauru-top
jtag-mpsse-blaster
jtag-quartus-ft232h
Jumeau-Stephane-Denis
linux_signing_key.pub
  ```

- **bash** `{"command": "sed -n '1,140p' docs/implantation/convertisseur.md", "description": "Read converter/format implementation doc"}`

  ```
# Convertisseur et chargement : ce que la mesure dit de faire

> **Document daté — dernière vérification : 2026-10-27.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
> **feuille de route courante** est [`roadmap.md`](../pilotage/roadmap.md) ; l'**état** est
> [`en-cours.md`](../pilotage/en-cours.md).
>
> **Résumé —** Le **convertisseur et le chargement** : zéros, clusters, MoE, tuning CPU/GPU ; ce que la mesure dit de faire.
> **Chargement :** document daté ; **ne pas charger par défaut**. Lire ce résumé, puis la section
> utile.

> Directive : « un convertisseur de modèle haute fidélité afin d'avoir un
> chargement optimal : abolition des zéros, identification des clusters et MoE,
> tuning CPU/hyperthread/core pour les calques sur CPU et similaires pour les
> calques sur GPU avec optimisation des calques en fonction des routes PCIe ».
>
> Ce document confronte chacun de ces quatre points à la mesure, puis propose le
> format et l'ordre de marche.

## 1. Ce que « chargement optimal » veut dire, mesuré

Le chargement d'un modèle passait par une **copie complète** : déquantifier les
f32, puis reconstruire les poids dans notre disposition. Mesuré sur le
… [5366 caractères tronqués]
  ```

- **bash** `{"command": "cd ../FPGA-Stratix-V && ls -R docs rtl tb syn tools | head -120 && echo '=== README ===' && sed -n '1,120p' README.md", "description": "Inspect FPGA repo structure and README"}`

  ```
docs:
bellman_ford_rtl.md
carte-storey-peak.md
journal-bringup.md
multicartes.md
rapport-lecteur-ddr3.md
rapport-pe-evenementiel.md
resume-8-pages.md
toolchain.md

rtl:
event_engine.sv
event_pe.sv
event_reader.sv
v14_graph_dijkstra.sv
v14_l2_distance.sv

syn:
db
eng
event_pe_dsp0.qpf
event_pe_dsp0.qsf
event_pe_dsp1.qpf
event_pe_dsp1.qsf
event_pe.sdc
incremental_db
output_files_dsp0
output_files_dsp1
reader

syn/db:
altsyncram_gqr1.tdf
event_pe_dsp0.(0).cnf.cdb
event_pe_dsp0.(0).cnf.hdb
event_pe_dsp0.(1).cnf.cdb
event_pe_dsp0.(1).cnf.hdb
event_pe_dsp0.(2).cnf.cdb
event_pe_dsp0.(2).cnf.hdb
event_pe_dsp0.asm.qmsg
event_pe_dsp0.asm.rdb
event_pe_dsp0.cmp.bpm
event_pe_dsp0.cmp.cdb
event_pe_dsp0.cmp.hdb
event_pe_dsp0.cmp.idb
event_pe_dsp0.cmp.logdb
event_pe_dsp0.cmp_merge.kpt
event_pe_dsp0.cmp.rdb
event_pe_dsp0.db_info
event_pe_dsp0.fit.qmsg
event_pe_dsp0.hier_info
event_pe_dsp0.hif
event_pe_dsp0.lpc.html
event_pe_dsp0.lpc.rdb
event_pe_dsp0.lpc.txt
event_pe_dsp0.map.ammdb
event_pe_dsp0.map_bb.cdb
event_pe_dsp0.map_bb.hdb
event_pe_dsp0.map_bb.logdb
event_pe_dsp0.map.bpm
event_pe_dsp0.map.cdb
event_pe_dsp0.map.hdb
event_pe_dsp0.map.kpt
event_pe_dsp0.map.logdb
event_pe_dsp0.map.qmsg
event_pe
… [6412 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examen du matériel Stratix V et des résultats RTL déjà mesurés

- **bash** `{"command": "cd ../FPGA-Stratix-V && sed -n '1,200p' docs/carte-storey-peak.md", "description": "Read board hardware reference"}`

  ```
# Carte Microsoft « Storey Peak » — référence matérielle vérifiée

> Consolidation des connaissances sur la carte, vérifiées sur sources (constructeur,
> rétro-ingénierie publique) et par mesure sur la machine `Hauru` (T7910) le 2026-09-25.
> Tout ce qui n'est pas vérifié est explicitement marqué **[à vérifier]**.

## 1. Identité

| Champ | Valeur |
|-------|--------|
| Désignations | `X930613-001` (Microsoft), HP `X930613`, Microsoft `DAT6MTHUEB0`, « Storey Peak » |
| Variante | « Pikes Peak » = même carte en version PCIe seule (sans QSFP) |
| Type | SmartNIC / accélérateur FPGA (Catapult v2, Microsoft Azure) |
| FPGA | Altera **Stratix V GS** `5SGSKF40I3LNAC` — **pièce custom Microsoft** |
| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |
| PCI ID | `1414:b100` et `1414:b101` (vendor = Microsoft) |
| Format | 111 mm × 168 mm, hauteur pleine, demi-longueur, **refroidissement actif obligatoire** |
| Date | ~2014, End of Life |

Sources : [TheRetroWeb](https://theretroweb.com/expansioncards/s/microsoft-azure-x930613-001-fpga-card),
[TechInfoDepot](https://techinfodepot.shoutwiki.com/wiki/Microsoft_Azure_X930613-001),
[série de blogs J
… [7219 caractères tronqués]
  ```

- **bash** `{"command": "cd ../FPGA-Stratix-V && sed -n '1,160p' docs/rapport-pe-evenementiel.md && echo '===== LECTEUR =====' && sed -n '1,160p' docs/rapport-lecteur-ddr3.md", "description": "Read event PE and DDR3 reader reports"}`

  ```
# PE événementiel sur Stratix V — premiers résultats matériels

Première brique de RTL du projet : l'unité de calcul qui exécute
`acc[adresse] += x × poids` à partir d'un flux d'événements, **sans aucun
multiplieur**. Vérifiée en simulation sur les données réelles du modèle, puis
synthétisée sur la vraie puce.

Machine : Quartus Prime Standard 21.1.1, device **5SGSMD5K1F40C1** (Stratix V GS,
celui de la carte Storey Peak).

---

## 1. Vérification : 308 919 événements réels, aucune divergence

Le flux de test n'est pas synthétique : `tools/gen_events.py` lit le GGUF de
Qwen2.5-0.5B, quantifie `blk.0.ffn_gate.weight` exactement comme le moteur
logiciel (int8, une échelle par ligne de sortie) et écrit les listes par source
au format matériel. Le banc de test compare l'accumulateur du RTL à celui calculé
en logiciel **avec la même arithmétique**.

| Sources | Mots | Résultat |
|---|---|---|
| 1 | 4 837 | ✅ aucune divergence |
| 2 | 9 667 | ✅ |
| 4 | 19 335 | ✅ |
| 16 | 77 275 | ✅ |
| **64** | **308 919** | ✅ **aucune divergence**, 4 864 destinations |

Simulateur : **iverilog 13.0, construit depuis les sources** (flex 2.6.4 puis
iverilog, dans `$HOME`). Aucune licence n'est nécessaire
… [12210 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des dimensions mesurées du modèle natif drave-n0

- **bash** `{"command": "grep -rn -E \"12 M|12M|drave-n0|d_model|dimension cachée|hidden\" docs/theorie/modele-natif.md docs/pilotage/natif-plan.md 2>/dev/null | head -40; echo '---'; sed -n '1,120p' docs/pilotage/natif-plan.md", "description": "Find native model sizing details"}`

  ```
docs/theorie/modele-natif.md:6:> de `drave-n0` et des campagnes N sont dans [`reports/`](../../reports/) ; le **format** dans
docs/theorie/modele-natif.md:12:> **contrats typés**, exécuté par un **bus de listes valuées**, et **rejouable** à l'octet. `drave-n0` en est la
docs/theorie/modele-natif.md:32:| **`drave-n0`** | le **modèle** : l'instance de 6 blocs qui remplit ce conteneur | [`roadmap.md`](../pilotage/roadmap.md) § N |
docs/theorie/modele-natif.md:270:![drave-n0 : un graphe, pas une pile](../schemas/natif-graphe-n0.svg)
docs/theorie/modele-natif.md:272:**`drave-n0` en une ligne** : 11,47 M de paramètres, **6 blocs**, un vocabulaire d'**octets** (256), une
docs/theorie/modele-natif.md:297:  "model": {"name": "drave-n0", "tokenizer": {"kind": "bytes", "vocab": 256}},
docs/theorie/modele-natif.md:564:| critère | GGUF + transformeur | DRVM + `drave-n0` |
docs/theorie/modele-natif.md:617:- **Trop petit** : 12 M ne parle pas ; `drave-n0` est un **banc de mécanismes**, pas un assistant. Si on le juge
---
# Le plan du natif — de 34 M (collages) à un modèle qui écrit

> **Ce que ce document est.** Le **plan de travail** du modèle natif : les paliers, leur coût, leur
> critère de so
… [6491 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E \"événements|evenements|G év|M év|par token\" reports/rapport-natif-listes-12m.md 2>/dev/null | head -30; echo '---'; sed -n '1,80p' reports/rapport-natif-listes-12m.md", "description": "Read native 12M list report highlights"}`

  ```
---
# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo

> **En une ligne** : sur le **11 299 752** paramètres natif entraîné 3 000 pas au corpus épinglé,
> le FFN à **10 %** coûte **+0,2272 bpb (+10,8 %)** quand la structure est **imposée avec un
> préfixe partagé**, contre **+0,2439** (prune → réentraînement) et **+0,2826** (masque
> aléatoire) : **le préfixe imposé est le meilleur des trois**, et il divise le coût des
> adresses par **1,65** (656,1 contre 1 082,4 bits/liste). Encodé en `liste-h`, le modèle
> entraîné est **quasi sans perte** (2,31855 contre 2,31879) et le fichier passe de **45,20 à
> 9,40 Mo (×4,81)**. À taille égale, il **bat le dense 2 bits de 0,41 bpb et le dense ternaire
> de 0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main.
>
> **Lignes de roadmap** : **N** (le modèle) et **A5** (la représentation) · **Date** : 2026-11-23 ·
> Données : [`listes-natif-12m.json`](listes-natif-12m.json) · Dispositif :
> [`bench_listes.py`](../tools/bench_listes.py), [`nuit-natif-listes.sh`](../tools/nuit-natif-listes.sh),
> format 
… [3556 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '250,380p' docs/theorie/modele-natif.md", "description": "Read drave-n0 specification"}`

  ```
condition d'une mesure honnête : le dense est un **chemin de première classe**, pas un pis-aller. La fiche est
dans [`rapport-croisement-push-pull.md`](../../reports/rapport-croisement-push-pull.md) ; le format et ses
mesures dans [`format-flux.md`](../implantation/format-flux.md).

**Le même format sert quatre choses** : la **trace** (`--trace-flux`), le **rejeu** (`--flux-forcer`), le
**transport** (`--flux-serveur`) et l'**analyse** (`profil_flux.py`, `analyse_flux.py`, `diff_flux.py`). Une liste
d'activation est une liste d'activation, qu'elle aille sur le disque ou sur le réseau. C'est ce qui rend le
modèle **observable** : le flux n'est pas un sous-produit du calcul, c'est l'instrument de réglage.

**Le rejeu est exact, et il a un piège nommé.** Le champ `jeton` de DRVF est un **compteur global**, pas la
position dans la fenêtre : avec `--depuis`, un même jeton traité dans deux fenêtres consomme **deux** clés. Une
trace ne se rejoue donc qu'avec la même configuration de fenêtres. Le format le dit, parce qu'une trace qui se
rejoue en silence avec une perplexité fausse est pire qu'une trace qui refuse.

## 4. Le graphe — blocs, régions, routes, têtes

L'unité de conception n'es
… [7472 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,160p' docs/implantation/format-flux.md", "description": "Read DRVF activation stream format"}`

  ```
# Le format de flux ([DRVF](../theorie/glossaire/entrees/drvf.md)) — spécification

> **Ce que ce document est.** La **spécification** du format de flux : une [trace](../theorie/glossaire/entrees/trace.md), un [rejeu](../theorie/glossaire/entrees/rejeu.md), un
> transport et une analyse dans les mêmes octets. **Chargement :** T1 — lire ce résumé, puis la
> section utile ; le protocole réseau est détaillé plus bas.

Ce format sert **quatre choses à la fois**, et c'est délibéré :

1. la **trace** d'exécution (`--trace-flux`) : ce qui s'est passé, [couche](../theorie/glossaire/entrees/couche.md) par
   couche ;
2. le **rejeu** (`--flux-forcer`) : on réinjecte les activations enregistrées et
   le calcul repart de là ;
3. le **transport** (phase 3, `--flux-serveur` / `--ppl-reparti`) : ce qu'un nœud
   distant reçoit pour continuer le calcul ;
4. l'**analyse** : les mêmes octets, relus par `tools/profil_flux.py`,
   `tools/analyse_flux.py` et `tools/diff_flux.py`, disent quels neurones
   travaillent — c'est la donnée qui permet d'adapter l'architecture à la tâche,
   et c'est la finalité du projet (`docs/theorie/vision.md` §2).

Un seul format pour les quatre, parce que ce sont les mê
… [8585 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E \"dim|couches|blocs|experts|n_experts|hidden\" tools/nuit-natif-listes.sh tools/train_natif.py 2>/dev/null | head -40; echo '---'; ls tools | grep -i natif", "description": "Find native model training dimensions"}`

  ```
tools/nuit-natif-listes.sh:51:  --dim 224 --blocs 6 --experts 8 --expert-hidden 288 \
---
bpb_natif.py
corpus_natif.py
distiller_natif.py
generer_natif.py
nuit-natif-listes.sh
serveur_natif.py
sft_natif.py
  ```

- **bash** `{"command": "grep -rn -E \"11,47|11\\.47|11 299 752|11,3 M|dim.*296|dim.*192\" reports/fiche-modele-natif.md reports/rapport-natif-numpy.md 2>/dev/null | head -30; echo '---'; sed -n '1,80p' reports/fiche-modele-natif.md", "description": "Read native model factsheet"}`

  ```
---
# Fiche du modèle natif — `drave-n0-rope` (34,3 M)

> **Ce que cette fiche est.** La **carte d'identité** du modèle natif : ce qu'il est, sur quoi il a
> été entraîné, ce qu'il sait faire, ses limites, sa licence et son usage prévu. Elle ne remplace
> pas les mesures : elle les **situe**. Les chiffres renvoient à leurs fiches.

## 1. Identité

| champ | valeur |
|---|---|
| nom | **`drave-n0-rope`** (le checkpoint `mix1024-60k`) |
| paramètres | **34 301 224** |
| architecture | `drave-n0` : **d_model 384**, **6 blocs**, **4 têtes**, la **MoE** (8 experts, `expert_hidden` 512, top-2, k-WTA 0,25), la **pensée** (2 pas `tanh`), les têtes précoces (blocs 1, 3, 5), le pont de région |
| positions | **RoPE** |
| tokenizer | **octets** (vocab 256) — pas de BPE |
| contexte | **1 024** octets |
| fichier | le `.pt` (`work/n2ac/mix1024-60k.pt`) et le **DRVM** (`work/n2ac/mix1024-60k.drvm`, **130,9 Mo**, `inspect` **sans torch**) |

## 2. L'entraînement

| champ | valeur |
|---|---|
| corpus | `data/wiki_mix/propre/train.txt` — **1,017 Go** (des articles de la Wikipédia française, le « propre ») |
| ratio | **29,7 octets/paramètre** (au-delà de la loi de Chinchilla, 20) |
| pas | **30 0
… [2885 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\np='reports/listes-natif-12m.json'\nd=json.load(open(p))\ndef walk(o,pre=''):\n    if isinstance(o,dict):\n        for k,v in o.items():\n            if isinstance(v,(dict,list)):\n                walk(v,pre+'/'+k)\n            else:\n                s=str … [200 caractères tronqués]`

  ```
/schema = drave.bench-listes
/version = 1
/date = 2026-11-23T17:34:15
/corpus/train = data/wiki_mix/propre/train.txt
/corpus/octets_train = 64000000
/corpus/sha256_train_tranche = 8ff2f162ad2f9b93de4afcca91f3e19f6fe7117f33f6e941882b9706a72dc5d1
/corpus/val = data/wiki_mix/propre/val.txt
/corpus/octets_val = 2000000
/corpus/sha256_val_tranche = 8cc40a2d6112369a18a0e67616df7504ad007fc673b191391e9fe0f7d41db385
/corpus/epingle = fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f
/config/dim = 224
/config/blocs = 6
/config/experts = 8
/config/expert_hidden = 288
/config/largeur_listes = 2304
/config/seq = 256
/config/lot = 32
/config/lr = 0.0005
/config/pas = 3000
/config/hub_frac = 0.5
/config/device = cuda
/runs [list len 8 ]
/conclusion/bpb_par_variante/libre@0.1/bpb_moyen = 2.1137
/conclusion/bpb_par_variante/libre@0.1/bpb_ecart_type = 0.00466
/conclusion/bpb_par_variante/libre@0.1/n = 2
/conclusion/bpb_par_variante/uniforme@0.1/bpb_moyen = 2.3963
/conclusion/bpb_par_variante/uniforme@0.1/bpb_ecart_type = 0.01409
/conclusion/bpb_par_variante/uniforme@0.1/n = 2
/conclusion/bpb_par_variante/hubs@0.1/bpb_moyen = 2.34088
/conclusion/bpb_par_variante/hubs@0.1/bpb_ecart_type
… [4010 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E \"taille|octets|Mo|paramètres|non-FFN|FFN\" reports/rapport-drvm-listes.md | head -30; echo '---'; grep -rn -E \"hubs|support|densit|FFN\" tools/bench_listes.py | head -30", "description": "Find size breakdown of liste-h format"}`

  ```
1:# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %
7:> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier
11:> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle
25:| [`drvm_listes.py`](../tools/drvm_listes.py) | écrit un DRVM dont les **trois matrices FFN** sont `quant="liste-h"` (le reste en f32), avec le **même manifeste** que l'export de référence (`manifeste_drvm`) — deux exporteurs, un manifeste |
34:**Le banc (575 540 paramètres, validation épinglée, 6 lots de 16 × 192)** — le même modèle
40:| f32 | 3,61833 | — | 2,302 Mo |
41:| **entraîné 10 % (`hubs`) + `liste-h` int8** | **3,62369** | **+0,0054** | **0,618 Mo** |
42:| entraîné 10 % + `liste-h` ternaire | 3,71614 | +0,0978 | 0,580 Mo |
43:| dense int8 (`liste-h` à densité 1) | 3,61830 | +0,0000 | 1,027 Mo |
44:| dense 4 bits (est.) | 3,61867 | +0,0003 | 0,756 Mo |
45:| dense 2 bits (est.) | 3,71420 | +0,0959 | 0,646 Mo |
46:| dense ternaire à échelles (est.) | 3,77081 | +0,1525 | 0,590 Mo |
47:| **ap
… [3913 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '60,110p' reports/rapport-drvm-listes.md; echo '=== bench_listes size ==='; grep -n -E \"octets|taille|nbytes|numel|4 \\*|f32\" tools/bench_listes.py | head -40", "description": "Clarify model file size breakdown"}`

  ```
dense 4 bits (0,756 Mo, 3,6187), il échange **0,005 bpb contre 18 % de taille**.

Et le ternaire, dans le même format, coûte +0,098 bpb sur le modèle entraîné : il ne devient
gratuit que si le modèle est **entraîné ternaire** — ce que le format permet, pas ce qu'il
fait.

**Les vrais natifs** (taille seulement, cf. § 3) : 47,26 → **11,68 Mo** (×4,05, FFN ×23,99)
pour le 11,8 M ; 293,5 → **67,1 Mo** (×4,37) pour le 73,4 M. Le fichier ne gagne que ×4 quand
le FFN gagne ×24 : **les tenseurs non-FFN restés en f32 sont le poste dominant** (10,1 Mo sur
11,7 ; 57,5 sur 67,1). C'est la ligne 4 de la file du natif qui décide du gain réel.

## 2 bis. Le décodeur : de 8,7× plus lent à plus rapide que le f32 (mesuré, puis corrigé)

Premier jet : le DRVM `liste-h` du 11,8 M se chargeait en **1 287 ms** contre **147 ms** en f32
(×8,7) — le décodage Huffman **bit par bit en Python** payait ~3,5 M de symboles. Corrigé en
deux temps, mesuré à chaque fois :

| DRVM | avant | après | fichier |
|---|---:|---:|---:|
| 11,8 M `liste-h` 10 % | 1 287 ms | **679 ms** | 11,68 Mo |
| 11,3 M `hubs` 10 % | — | **605 ms** | 9,40 Mo |
| 11,3 M dense int8 | 1 697 ms | **149 ms** | 17,55 Mo |
| référence f32 (11,8
… [3012 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E \"dense_non_ffn|3,61|3\\.61|non-FFN\" tools/*.py reports/listes-natif-12m.json | head -20", "description": "Find non-FFN quantization measurement"}`

  ```
tools/drvm_listes.py:60:        # Le DENSE non-FFN (attention, embeddings, têtes) : c'est 80 % du fichier restant.
tools/drvm_listes.py:129:                    help="quantifie aussi les tenseurs 2-D non-FFN (8 bits, format liste-h dense)")
reports/listes-natif-12m.json:2321: "dense_non_ffn": {
reports/listes-natif-12m.json:2324:  "apres_mo": 3.61,
reports/listes-natif-12m.json:2351:  "lecture": "a 3,61 Mo le liste bat le dense 2 bits (4,33 Mo) de 0,69 bpb et il est plus petit ; le dense int4 (7,12 Mo) reprend au-dessus de ~6 Mo"
  ```

### 🤖 Assistant

⏵ Cadrage du livrable : note de conception, schémas SVG et lien backlog

- **bash** `{"command": "date; echo '---'; ls journal | tail -20; echo '---'; sed -n '1,40p' journal/$(ls journal | grep -E '^2026-11' | tail -1) 2>/dev/null || true", "description": "Check date and journal format"}`

  ```
mar 24 nov 2026 19:19:55 EST
---
2026-11-03
2026-11-04
2026-11-05
2026-11-06
2026-11-07
2026-11-13
2026-11-14
2026-11-15
2026-11-16
2026-11-17
2026-11-18
2026-11-19
2026-11-20
2026-11-21
2026-11-22
2026-11-23
2026-11-24
README.md
sessions
THEMES.md
---
  ```

- **bash** `{"command": "sed -n '1,50p' docs/implantation/contexte-long.md; echo '=== schemas verifier ==='; sed -n '1,120p' tools/verifier_schemas.py", "description": "Read doc header style and SVG validation rules"}`

  ```
# Contexte long : ce que 1 M veut dire, et par où ça casse

> **Document daté — dernière vérification : 2026-10-27.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
> **feuille de route courante** est [`roadmap.md`](../pilotage/roadmap.md) ; l'**état** est
> [`en-cours.md`](../pilotage/en-cours.md).
>
> **Résumé —** Ce que **1 M de contexte** veut dire : budgets par poste, où ça casse (préremplissage, cache, rotation), mesures à 8 192 et 1 M.
> **Chargement :** document daté ; **ne pas charger par défaut**. Lire ce résumé, puis la section
> utile.

> Tous les chiffres de budget viennent de `drave-core <modele> --plan --ctx N`,
> qui les calcule depuis les métadonnées du GGUF. Les bandes passantes sont
> celles mesurées sur cette machine (deux Quadro RTX 5000 16 Go, 125 Go de RAM,
> NVMe à ~3,5 Go/s, 20 cœurs Haswell AVX2).

## 1. Ce que les modèles déclarent

| modèle | contexte entraîné | initial | facteur YaRN | 1 M, c'est… |
|---|---|---|---|---|
| gpt-oss-120b | 131 072 | 4 096 | ×32 | ×8 au-delà du déclaré → extrapolation |
| Qwen3-30B-A3B | 262 144 | — | — | ×4 au-delà du déclaré |
| Qwen2.5-VL-7B | 32 768 | — | — | ×32 au-delà |

Autrement dit :
… [6756 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln -E \"sortie précoce|tête précoce|early|réflexe\" reports/*.md | head -20; echo '---'; grep -rn -E \"précoce|réflexe\" reports/rapport-*.md | grep -E \"gain|coût|accord|%|mesur\" | head -20", "description": "Find early-exit measurements"}`

  ```
reports/campagne-benefices.md
reports/historique-passes-portes.md
reports/INDEX.md
reports/rapport-budget-decision.md
reports/rapport-c8-echelle.md
reports/rapport-c8-generalisation.md
reports/rapport-c8-inter-langue.md
reports/rapport-c8-peripherie.md
reports/rapport-c8-sonde-profondeur.md
reports/rapport-c8-tete-entrainee.md
reports/rapport-c8-transfert-corpus.md
reports/rapport-e5-distillation.md
reports/rapport-etat-n2.md
reports/rapport-inkling-2-mini.md
reports/rapport-modele-drave.md
reports/rapport-mur-memoire-4bits.md
reports/rapport-n3.1-etat.md
reports/rapport-n3.2a-service.md
reports/rapport-n3.2b2-cache.md
reports/rapport-n3.3a-routes.md
---
reports/rapport-32b-couche-confondant.md:23:c'est une couche précoce. La comparaison « à couche 18 fixe » mesure donc **deux choses à la fois** : la taille et la
reports/rapport-budget-decision.md:22:| **chemin court 8 couches** | réflexe | **119,3 M** | **−66,7 %** |
reports/rapport-budget-decision.md:23:| chemin court 8 couches + fenêtre 128 + 64 puits | réflexe + attention sélective | **119,3 M** | −66,7 % |
reports/rapport-budget-decision.md:24:| chemin court 8 couches + fenêtre 64 + 64 puits | réflexe + attention sélective (qu
… [2433 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E \"pensee|pensée|thought|etapes|pas\" tools/nuit-natif-listes.sh | head -20; echo '---'; sed -n '30,70p' tools/nuit-natif-listes.sh", "description": "Check native training config for thought/early heads"}`

  ```
10:# Les trois bras (mêmes données, mêmes pas, mêmes graines) :
35:# --sauver inclut le nombre de pas : deux campagnes de budgets différents ne doivent
36:# pas s'écraser (mesuré : la campagne 6 000 pas a écrasé les points de contrôle 3 000).
44:echo "natif en listes · pas $PAS · graines $GRAINES · densité $DENSITE · $VARIANTES · $DEVICE"
50:  --pas "$PAS" --seq 256 --lot 32 --lr 5e-4 \
---
GRAINES=${GRAINES:-"1 2"}
DENSITE=${DENSITE:-0.10}
VARIANTES=${VARIANTES:-"libre uniforme hubs"}
SORTIE=${SORTIE:-reports/listes-natif-12m.json}
LOG=${LOG:-work/listes/natif-$(date +%m%d-%Hh%M).log}
# --sauver inclut le nombre de pas : deux campagnes de budgets différents ne doivent
# pas s'écraser (mesuré : la campagne 6 000 pas a écrasé les points de contrôle 3 000).
DEVICE=${DEVICE:-cuda}

if [ "${1:-}" = "--preempte" ]; then
  bash tools/agent-local/serve.sh stop || true
fi

mkdir -p work/listes
echo "natif en listes · pas $PAS · graines $GRAINES · densité $DENSITE · $VARIANTES · $DEVICE"
echo "log : $LOG · sortie : $SORTIE"
nohup "$PY" tools/bench_listes.py \
  --variantes $VARIANTES \
  --densites "$DENSITE" \
  --graines $GRAINES \
  --pas "$PAS" --seq 256 --lot 32 --lr 5e-4 \
  --dim 224
… [319 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' reports/rapport-budget-decision.md; echo '=== H precoces ==='; sed -n '1,60p' reports/rapport-design-H-sorties-precoces.md", "description": "Read early-exit cost and quality evidence"}`

  ```
# Le budget d'une DÉCISION — deux monnaies, et la métrique du plan n'en voit qu'une

> Campagne : **cerveau** · expérience : le **budget** d'une décision, faculté par faculté — la
> métrique du projet (« paires par décision », `docs/plan-cerveau-complet.md` § C8).
> Question : combien coûte une décision du cerveau, et **quelle faculté** la rend moins chère ?
> Verdict : **la PROFONDEUR est le levier dominant** (357,8 M paires par décision en complet,
> 119,3 M à 8 couches, 59,6 M à 4 — exactement **linéaire en couches**), et **la fenêtre d'attention
> ne bouge PAS cette métrique** : 119,3 M avec toutes les clés, la moitié ou le quart. Ce n'est pas
> une erreur de mesure : la métrique compte les **projections** (poids × activation), pas les
> **scores d'attention**. Un budget de cerveau s'exprime donc en **deux monnaies** — les paires
> (profondeur, experts, largeur) et les **clés/octets** (fenêtre, puits, quantifiés) — et le plan
> n'en comptait qu'une.
> Date réelle : **2026-10-15 01 h 45-02 h 00 HAE** (heure lue sur la machine)
> Protocole : `drave --entree signal:F --sortie G --ctx 8` puis la ligne « paires par pas » du
> moteur · cinq configurations · même signal, même contexte
… [7798 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/revue_documentation.py; echo '=== taille ==='; sed -n '1,100p' tools/taille_documents.py", "description": "Inspect documentation review constraints"}`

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
… [7026 caractères tronqués]
  ```

- **bash** `{"command": "cat .gitignore; echo '---'; ls journal/2026-11-24 | head; echo '---'; sed -n '1,40p' journal/2026-11-24/*.md 2>/dev/null | head -60", "description": "Check gitignore and journal entry format"}`

  ```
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
---
distribue.md
docs.md
memoire.md
mesures.md
modele.md
moteur.md
portes.md
README.md
---
# 2026-11-24 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (9)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 08:06 | `87a86ead` | MOTEUR — 
… [3920 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def verifier\\|classement\\|resultat\\|résultat\\|RÉSULTAT\\|rapport\" tools/revue_documentation.py | head -60; echo '---'; sed -n '120,340p' tools/revue_documentation.py", "description": "Read documentation review heuristics"}`

  ```
5:  1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
17:Sortie : un rapport lisible, code 0 si tout passe, 1 sinon (utilisable comme porte).
75:def rapports():
81:    return (docs_vivants() + rapports()
109:    return len(rapports())
160:    # 1. classement : aucune donnée de résultat dans docs/
165:            alertes.append(f"classement : donnée de résultat dans docs/ → {f.relative_to(RACINE)}")
168:            alertes.append(f"classement : la fiche courante reports/{nom} manque")
170:        alertes.append("classement : reports/ n'a pas d'index (reports/README.md)")
176:    fiches = re.search(r"\|\s*fichiers / JSON de résultats\s*\|\s*\*\*(\d+)\*\*\s*/\s*\*\*(\d+)\*\*", t)
374:        print("  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, "
---
def extrait_entier(texte: str, motif: str):
    m = re.search(motif, texte)
    return int(m.group(1)) if m else None


def main() -> int:
    alertes: list[str] = []
    en = RACINE / "docs/pilotage/en-cours.md"
    if not en.exists():
        print("✗ docs/pilotage/en-cours.md absent")
        return 1
    t = en.read_text()

    # 2. les sept chantiers
    ids = sorted(se
… [9636 caractères tronqués]
  ```

- **bash** `{"command": "ls work/listes 2>/dev/null | head; echo '---'; ls work/n2ac 2>/dev/null | head; echo '---'; python3 -c \"import torch; print(torch.__version__)\" 2>&1 | head -3; echo '---'; ls /tmp/venv-natif/bin/python 2>/dev/null && /tmp/venv-natif/bin/python -c \"import torch; print(torch.__version_ … [87 caractères tronqués]`

  ```
12m-lh-10.drvm
12m-lh-10.drvm.json
2x2-11m-banc.log
2x2-1m8-natif.log
73m-dense-i8.drvm
73m-dense-i8.drvm.json
73m-lh-10.drvm
73m-lh-10.drvm.json
73m-lh-10-tern.drvm
73m-lh-10-tern.drvm.json
---
absolu-pos1152.drvm
absolu-pos1152.log
absolu-pos1152.pt
absolu-pos1152.pt.json
agrege_fenetre.py
agrege_production.py
agrege_r11.py
cap-1147m-128.drvm
cap-1147m-128.log
cap-1147m-128.pt
---
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import torch; print(torch.__version__)
---
[exit code: 2]
  ```

- **bash** `{"command": "grep -rn -E \"def forward|masque|routeur|topk|k_wta|k-wta|early|precoce|pensee\" tools/bench_listes.py | head -60", "description": "Inspect native model forward for event counting"}`

  ```
14:  libre       aucun masque — la référence de qualité (non compressée)
15:  taille      dense, puis top-k à mi-parcours, puis réentraînement à masque fixe
17:  uniforme    masque tiré uniformément à l'init (le contrôle : même densité, pas de skew)
28:absolu n'en voit rien, et le coût qualité du masque reste petit.* Si `hubs` perd
86:# 2. Les masques — le cœur du banc
103:def construire_masques(modele: NativeModel, variante: str, densite: float,
105:    """Rend les masques (W, d_model) par bloc, appliqués aux trois matrices FFN.
116:    # LOCALISATION : le masque porte-t-il sur l'ENTRÉE du FFN (gate/up) ou sur sa SORTIE
121:    masques: dict[str, torch.Tensor] = {}
124:            masque = np.zeros((W, cfg.d_model), dtype=np.float32)
126:                masque[rng.choice(W, size=k, replace=False), j] = 1.0
134:            masque = np.zeros((W, cfg.d_model), dtype=np.float32)
137:                masque[np.concatenate([H, queue]).astype(np.int64), j] = 1.0
138:        # ⚠️ le masque reste BINAIRE : le facteur d'échelle √(W/k) est appliqué
141:        m = torch.from_numpy(masque)
143:        masques[f"b{i}.gate"] = m if "gate" in cibles else uns
144:        masques[f"b{i}.up"] = m if
… [1631 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/drvm.py inspect work/listes/12m-lh-10.drvm 2>&1 | head -80; echo '---JSON---'; head -c 2000 work/listes/12m-lh-10.drvm.json", "description": "Inspect native 11M DRVM container"}`

  ```
{
 "fichier": "work/listes/12m-lh-10.drvm",
 "manifest_sha256": "6614b931980feeeeda69062cd9c373362f7536a34b6aeae664deff6f3974309c",
 "modele": {
  "architecture": {
   "d_model": 224,
   "early_blocks": [
    1,
    3,
    5
   ],
   "expert_hidden": 288,
   "kind": "drave-n0",
   "kwta": 0.25,
   "n_blocks": 6,
   "n_experts": 8,
   "n_heads": 4,
   "thought_steps": 2,
   "top_k": 2,
   "vocab": 256,
   "window": 512
  },
  "compression": {
   "deterministe": true,
   "kind": "liste-h",
   "note": "préfixe partagé + écarts entropiques (Huffman canonique, Kraft vérifié) + une échelle f32 par liste ; le reste en f32",
   "valeurs": "int8",
   "version": 0
  },
  "name": "drave-n0",
  "parametres": 11816136,
  "tokenizer": {
   "kind": "bytes",
   "vocab": 256
  }
 },
 "blocs": [
  "input",
  "b0",
  "local0",
  "b1",
  "local1",
  "b2",
  "local2",
  "b3",
  "local3",
  "b4",
  "local4",
  "b5",
  "local5",
  "early0",
  "early1",
  "early2",
  "bridge",
  "thought",
  "output"
 ],
 "tenseurs": 127,
 "octets_payload": 11654548,
 "version": 0
}
---JSON---
{
 "checkpoint": "work/n2ac/cap-1147m-512.pt",
 "sortie": "work/listes/12m-lh-10.drvm",
 "sha256": "458a1b7ef7df9a60cbc1f3589a7a96
… [1870 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"12m-lh-10\" tools/*.py tools/*.sh reports/*.md 2>/dev/null | head -20", "description": "Find provenance of 12m DRVM file"}`

  ```
tools/bpb_natif.py:16:  python3 tools/bpb_natif.py --drvm work/listes/12m-lh-10.drvm --val … --json out.json
  ```

- **bash** `{"command": "sed -n '1,180p' tools/drvm_listes.py", "description": "Inspect DRVM list encoder CLI and non-FFN quantization"}`

  ```
#!/usr/bin/env python3
"""drvm_listes.py — écrire un DRVM dont le FFN est en LISTES (`liste-h`).

POURQUOI. `reports/rapport-listes-modele-natif.md` a mesuré ce que coûte le FFN d'un natif
rangé en listes (0,571 b/poids de support + signes à 10 %) et `reports/rapport-listes-huffman.md`
a montré que le préfixe partagé divise ce support par 1,6 à 1,8 quand il est imposé. Ce
script fait entrer le résultat dans le CONTENEUR : il écrit un DRVM dont les trois matrices
FFN (`gate`, `up`, `down`) sont des tenseurs `quant="liste-h"` — préfixe partagé + écarts
entropiques + valeurs int8 + une échelle par liste — et le reste en f32.

Le graphe et le manifeste sont ceux de `tools/native_model.py` (`manifeste_drvm`) : deux
exporteurs, un seul manifeste. Le payload, lui, change.

Le MOTEUR numpy (`tools/drvm_infere.py`) décode ; le moteur Rust REFUSE (`Native::open`),
explicitement — un conteneur à moitié compris qui s'exécute est un conteneur qui ment.

Usage :
  python3 tools/drvm_listes.py work/n2ac/cap-1147m-512.pt --sortie work/listes/12m-lh.drvm
  python3 tools/drvm_listes.py … --densite 0        # support exact (modèle déjà masqué)
  python3 tools/drvm_listes.py … --densite 0.10     # top
… [5459 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '2310,2365p' reports/listes-natif-12m.json; echo '--- 12m drvm json tail ---'; python3 - <<'EOF'\nimport json\nd=json.load(open('work/listes/12m-lh-10.drvm.json'))\nprint({k:d[k] for k in d if k!='ffn'})\nprint('ffn entries',len(d.get('ffn',{})))\nprint('ffn sum liste-h',sum(v['l … [182 caractères tronqués]`

  ```
"dense": 2.1137,
   "hubs": 2.3409,
   "ecart": 0.2272
  },
  "6000": {
   "dense": 1.8948,
   "hubs": 2.1645,
   "ecart": 0.2697
  },
  "lecture": "les deux apprennent, le dense apprend plus vite : l'ecart s'elargit de 0,042 bpb ; la parcimonie n'est pas un retard de convergence"
 },
 "dense_non_ffn": {
  "poids": 2010000,
  "avant_mo": 9.4,
  "apres_mo": 3.61,
  "ratio": 12.51,
  "bpb_avant": 2.13045,
  "bpb_apres": 2.1304,
  "sans_perte": true
 },
 "pareto_6000": {
  "f32": {
   "bpb": 1.86977,
   "octets": 45199008
  },
  "dense_int8": {
   "bpb": 1.87036,
   "octets": 11765315
  },
  "dense_int4": {
   "bpb": 1.89163,
   "octets": 7120387
  },
  "hubs_10_liste": {
   "bpb": 2.1304,
   "octets": 3613763
  },
  "dense_2bits": {
   "bpb": 2.82483,
   "octets_est": 4330000
  },
  "lecture": "a 3,61 Mo le liste bat le dense 2 bits (4,33 Mo) de 0,69 bpb et il est plus petit ; le dense int4 (7,12 Mo) reprend au-dessus de ~6 Mo"
 }
}
--- 12m drvm json tail ---
{'checkpoint': 'work/n2ac/cap-1147m-512.pt', 'sortie': 'work/listes/12m-lh-10.drvm', 'sha256': '458a1b7ef7df9a60cbc1f3589a7a96d249fa9fb518d97dd20a490da6abb2e71d', 'valeurs': 'int8', 'octets': 11675036, 'octets_f32': 47264544, 'd
… [138 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"^def \\|^class \" tools/drvm.py | head -40; echo '---'; sed -n '1,80p' tools/drvm.py", "description": "Inspect DRVM reader API"}`

  ```
69:class DRVMError(ValueError):
74:class TensorSpec:
85:class DrvmFile:
113:def _canonique(manifest: dict[str, Any]) -> bytes:
118:def _aligne(n: int) -> int:
122:def _objet(ou: str, valeur: Any) -> dict[str, Any]:
128:def _cles_fermees(ou: str, obj: dict[str, Any], connues: frozenset[str]) -> None:
134:def _cle_absente(ou: str, obj: dict[str, Any], cle: str) -> Any:
140:def _chaines(ou: str, valeur: Any) -> list[str]:
146:def _valide(manifest: dict[str, Any]) -> None:
288:def write_drvm(path: str | os.PathLike, manifest: dict[str, Any],
334:def read_drvm(path: str | os.PathLike, verifier: bool = True) -> DrvmFile:
372:def inspecter(path: str | os.PathLike) -> dict[str, Any]:
385:def main() -> None:
---
#!/usr/bin/env python3
"""drvm.py — DRVM v0, le conteneur natif du modèle Drave.

DRVM n'est pas un GGUF amélioré : c'est un conteneur de **graphe** et de **blocs**.
Le manifeste porte les blocs, les ports, les routes, les têtes, le pont et la
cellule de pensée ; le payload porte les tenseurs alignés, lisibles par bloc et
mmap-ables. Le lecteur refuse une version ou un type de bloc qu'il ne connaît pas.

Structure :
  en-tête 92 o (magie, version, tailles, offsets, deux SHA-256)
  m
… [2696 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nprint(type(f), [a for a in dir(f) if not a.startswith('_')])\nprint('tensors', len(f.tensors))\ncat={}\nfor t in f.tensors:\n    n=t.name\n    if  … [485 caractères tronqués]`

  ```
<class 'tools.drvm.DrvmFile'> ['close', 'manifest', 'payload_offset', 'tensor', 'tensors']
tensors 127
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
AttributeError: 'str' object has no attribute 'name'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nprint(f.tensors[:5])\ncat={}\nfor n in f.tensors:\n    t=f.tensor(n)\n    if 'ffn.' in n: c='ffn'\n    elif 'attn' in n or 'attention' in n or '.q' in n or … [466 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
KeyError: slice(None, 5, None)
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nprint(type(f.tensors), len(f.tensors))\nprint(list(f.tensors)[:10])\ncat={}\nfor n,t in f.tensors.items():\n    if 'ffn.' in n: c='ffn'\n    elif 'attn' in … [490 caractères tronqués]`

  ```
<class 'dict'> 127
['blocks.0.ffn.down.bias', 'blocks.0.ffn.down.weight', 'blocks.0.ffn.gate.bias', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.router.bias', 'blocks.0.ffn.router.weight', 'blocks.0.ffn.up.bias', 'blocks.0.ffn.up.weight', 'blocks.0.ln1.bias', 'blocks.0.ln1.weight']
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 16, in <module>
AttributeError: 'dict' object has no attribute 'data'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nn=next(iter(f.tensors)); print(n, f.tensors[n])\nEOF", "description": "Inspect DRVM tensor entry structure"}`

  ```
blocks.0.ffn.down.bias {'bloc': 'b0', 'dtype': 'f32', 'name': 'blocks.0.ffn.down.bias', 'nbytes': 896, 'offset': 0, 'quant': None, 'shape': [224], 'sparsity': 0.0}
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\ncat={}\nfor n,t in f.tensors.items():\n    if 'ffn.' in n: c='ffn'\n    elif 'attn' in n or 'attention' in n or n.endswith(('.q','.k','.v','.o')): c='atten … [549 caractères tronqués]`

  ```
{'ffn': 1708084, 'norm': 21504, 'autre': 6673408, 'bridge': 201600, 'head': 2412000, 'embed': 234752, 'thought': 403200} total 11654548
blocks.0.ffn.down.weight [224, 2304] i8 liste-h 86030 sparsity 0.900174
blocks.0.ffn.gate.weight [2304, 224] i8 liste-h 86048 sparsity 0.900174
blocks.0.ffn.router.weight [8, 224] f32 None 7168 sparsity 0.0
blocks.0.ffn.up.weight [2304, 224] i8 liste-h 86044 sparsity 0.900174
blocks.1.ffn.down.weight [224, 2304] i8 liste-h 86043 sparsity 0.900174
blocks.1.ffn.gate.weight [2304, 224] i8 liste-h 86066 sparsity 0.900174
blocks.1.ffn.router.weight [8, 224] f32 None 7168 sparsity 0.0
blocks.1.ffn.up.weight [2304, 224] i8 liste-h 86040 sparsity 0.900174
blocks.2.ffn.down.weight [224, 2304] i8 liste-h 86051 sparsity 0.900174
blocks.2.ffn.gate.weight [2304, 224] i8 liste-h 86052 sparsity 0.900174
blocks.2.ffn.router.weight [8, 224] f32 None 7168 sparsity 0.0
blocks.2.ffn.up.weight [2304, 224] i8 liste-h 86052 sparsity 0.900174
blocks.3.ffn.down.weight [224, 2304] i8 liste-h 86056 sparsity 0.900174
blocks.3.ffn.gate.weight [2304, 224] i8 liste-h 86063 sparsity 0.900174
blocks.3.ffn.router.weight [8, 224] f32 None 7168 sparsity 0.0
blocks.3.ffn.up.weight [23
… [597 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nfor n,t in f.tensors.items():\n    if 'ffn' not in n and ('attn' in n or 'attention' in n or any(x in n for x in ('q_proj','k_proj','v_proj','o_proj','.q.' … [158 caractères tronqués]`

  ```
(no output)
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nf=read_drvm('work/listes/12m-lh-10.drvm')\nfor n,t in f.tensors.items():\n    if 'ffn' not in n and 'ln' not in n:\n        print(n, t['shape'], t['dtype'], t['quant'], t['nbytes'])\nEOF", "descript … [33 caractères tronqués]`

  ```
blocks.0.out.bias [224] f32 None 896
blocks.0.out.weight [224, 224] f32 None 200704
blocks.0.qkv.bias [672] f32 None 2688
blocks.0.qkv.weight [672, 224] f32 None 602112
blocks.1.out.bias [224] f32 None 896
blocks.1.out.weight [224, 224] f32 None 200704
blocks.1.qkv.bias [672] f32 None 2688
blocks.1.qkv.weight [672, 224] f32 None 602112
blocks.2.out.bias [224] f32 None 896
blocks.2.out.weight [224, 224] f32 None 200704
blocks.2.qkv.bias [672] f32 None 2688
blocks.2.qkv.weight [672, 224] f32 None 602112
blocks.3.out.bias [224] f32 None 896
blocks.3.out.weight [224, 224] f32 None 200704
blocks.3.qkv.bias [672] f32 None 2688
blocks.3.qkv.weight [672, 224] f32 None 602112
blocks.4.out.bias [224] f32 None 896
blocks.4.out.weight [224, 224] f32 None 200704
blocks.4.qkv.bias [672] f32 None 2688
blocks.4.qkv.weight [672, 224] f32 None 602112
blocks.5.out.bias [224] f32 None 896
blocks.5.out.weight [224, 224] f32 None 200704
blocks.5.qkv.bias [672] f32 None 2688
blocks.5.qkv.weight [672, 224] f32 None 602112
bridge.bias [224] f32 None 896
bridge.weight [224, 224] f32 None 200704
early_heads.0.bias [256] f32 None 1024
early_heads.0.weight [256, 224] f32 None 229376
early_heads.1.bias [256] f3
… [1099 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul du modèle de coût (événements, octets, résidence) sur le DRVM natif réel

- **bash** `{"command": "cat > work/cout_fpga.py <<'PY'\n#!/usr/bin/env python3\n\"\"\"Calculs de l'étude FPGA — à partir du DRVM natif et des mesures du dépôt.\nStatut : calculs, pas mesures. Les entrées mesurées sont marquées.\n\"\"\"\nimport sys, json\nsys.path.insert(0, '.')\nfrom tools.drvm import read_drv … [2867 caractères tronqués]`

  ```
== octets DRVM 12m (mesuré) ==
attention       4.838 Mo   41.5%
heads           2.412 Mo   20.7%
positions       1.835 Mo   15.7%
ffn             1.708 Mo   14.7%
thought         0.403 Mo    3.5%
embed           0.235 Mo    2.0%
bridge          0.202 Mo    1.7%
norms           0.022 Mo    0.2%
total          11.655 Mo

== événements/token (calculé, hors QK/AV) ==
attention projections (qkv+out)         1,204,224
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/cout_fpga.py", line 48, in <module>
    for k, v in ev.items(): print(f'{k:38s} {v:10,d}')
                                            ^^^^^^^^
ValueError: Unknown format code 'd' for object of type 'float'
[exit code: 1]
  ```

- **bash** `{"command": "sed -i 's/{v:10,d}/{int(v):10,d}/; s/{E_static:10,d}/{int(E_static):10,d}/; s/{qk:,d}/{int(qk):,d}/; s/{qk256:,d}/{int(qk256):,d}/; s/{P\\*fmax\\/E_static:8,.0f}/{P*fmax\\/E_static:8,.0f}/' work/cout_fpga.py\npython3 work/cout_fpga.py", "description": "Rerun cost model after formatting  … [5 caractères tronqués]`

  ```
== octets DRVM 12m (mesuré) ==
attention       4.838 Mo   41.5%
heads           2.412 Mo   20.7%
positions       1.835 Mo   15.7%
ffn             1.708 Mo   14.7%
thought         0.403 Mo    3.5%
embed           0.235 Mo    2.0%
bridge          0.202 Mo    1.7%
norms           0.022 Mo    0.2%
total          11.655 Mo

== événements/token (calculé, hors QK/AV) ==
attention projections (qkv+out)         1,204,224
ffn gate+up (top-2, 10%)                  154,828
ffn down (top-2, k-WTA 25%, 10%)           19,353
routeur (dense)                            10,752
tete byte                                  57,344
tete RSN                                   26,880
embed (une ligne)                             224
position (une ligne)                          224
embed_canal                                 1,344
pont                                       50,176
pensee (entree + 2 pas)                   150,528
normes (approx)                             5,376
total                                   1,681,254  (1.68 M)
QK/AV (fenêtre 512) : 1,376,256 MACs/token (1.38 M)
QK/AV (fenêtre 256)    : 688,128 MACs/token (0.69 M)

KV fenêtre 512, 8 bits : 1.376 Mo/token
  événements 2 o + KV : 4.74
… [1049 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"local_heads\\|early_heads\\|thought\\|bridge\\|head_byte\\|head_rsn\\|def forward\" tools/native_model.py | head -40; echo '---'; sed -n '150,290p' tools/native_model.py", "description": "Check native model forward use of heads"}`

  ```
36:    thought_steps: int = 2
50:    def forward(self, x):
80:    def forward(self, x):
103:        self.early_heads = nn.ModuleList([nn.Linear(self.cfg.d_model, self.cfg.vocab)
108:        self.local_heads = nn.ModuleList([nn.Linear(self.cfg.d_model, self.cfg.vocab)
110:        self.bridge = nn.Linear(self.cfg.d_model, self.cfg.d_model)
111:        self.thought = nn.Linear(self.cfg.d_model, self.cfg.d_model)
112:        self.thought_in = nn.Linear(self.cfg.d_model, self.cfg.d_model)
113:        self.head_byte = nn.Linear(self.cfg.d_model, self.cfg.vocab)
117:        self.head_rsn = nn.Linear(self.cfg.d_model, self.cfg.rsn_dim)
119:    def forward(self, ids, pos_debut: int = 0, canal=None):
129:                x = x + self.bridge(x)
130:            local.append(self.local_heads[i](x))
132:                early.append(self.early_heads[self.cfg.early_blocks.index(i)](x))
134:        for _ in range(self.cfg.thought_steps):
138:            x = torch.tanh(self.thought(x) + self.thought_in(h0))
139:        return {"logits": self.head_byte(x), "early": early, "local": local,
140:                "thought": x, "rsn": self.head_rsn(x)}
142:    def forward_jusqua(self, ids, n_blocs: int, pos_
… [5650 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des outils de rendu SVG avant de dessiner les schémas

- **bash** `{"command": "for t in rsvg-convert inkscape convert magick chromium chromium-browser google-chrome; do command -v $t && $t --version 2>/dev/null | head -1; done; python3 -c \"import cairosvg; print('cairosvg', cairosvg.__version__)\" 2>&1 | head -2", "description": "Check SVG rendering tools"}`

  ```
/usr/bin/inkscape
Inkscape 1.4.4 (unknown)
/usr/bin/convert
Version: ImageMagick 7.1.2-34 Q16-HDRI x86_64 24891 https://imagemagick.org
/usr/bin/magick
Version: ImageMagick 7.1.2-34 Q16-HDRI x86_64 24891 https://imagemagick.org
/usr/bin/google-chrome
Google Chrome 156.0.8078.79 
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  ```

- **todo_write** `{"todos": [{"content": "Vérifier les chiffres matériels et le DRVM natif", "status": "completed"}, {"content": "Construire le modèle de coût (événements, octets, fit)", "status": "completed"}, {"content": "Rédiger la note docs/implantation/strategies-fpga.md", "status": "in_progress"}, {"content": " … [337 caractères tronqués]`

  ```
Updated todo list: 4 pending, 1 in progress, 2 completed.
  ```

### 🤖 Assistant

⏵ Rédaction de la note de conception (thèse, chiffres, six stratégies, portes)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "content": "# FPGA et architecture native — six stratégies, leurs coûts, leurs portes\n\n> **Document daté — dernière vérification : 2026-11-24.** Note de conception, pas une fiche de\n> résultat :  … [37666 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de la note : arbre de décision en tableau, cohérence des chiffres, nuances f32/int8

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "old_string": "| **têtes** | **2,412 Mo** | **20,7 %** | 3 précoces + 6 locales + octet + RSN + embed |", "new_string": "| **têtes** | **2,412 Mo** | **20,7 %** | 3 précoces + 6 locales + octet + RS … [5 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "old_string": "| **profil d'inférence** (§ 4.3) | **3,25** | **0,69** | **0,10** | **4,04** | **82 %** | **oui** |", "new_string": "| **profil d'inférence** (§ 4.3), acc.+contrôle 0,15 | **3,25** |  … [55 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "old_string": "Les têtes locales `local_heads.0..5` sont calculées par le `forward` d'entraînement mais ne\nalimentent ni `logits` ni `rsn` ; ce sont des **sorties mortes** pour l'inférence. Les ret … [210 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "**Chiffres** : 4,83 G évt/s, 1,68 M évt/token → **2,0 k tok/s** (2,9 k sans KV, 1,75 k avec\n`η` = 0,86). 35 % ALM, 35 % M20K, 0 DSP.", "old_string": "**Chiffres** : 4,83 G évt/s, 1,6 … [106 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "**Chiffres** : l'attention dense (2,58 M MAC) sur le tableau DSP : 1 590 DSP à 200 MHz, 1 MAC/DSP/cycle\n= 318 GMAC/s → **8,1 µs** ; à 50 % d'utilisation, 16 µs. Le FFN (0,174 M évt)  … [780 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "**Chiffres** : 6 blocs sur 4 cartes = 1,5 bloc/carte ; 2,9 Mo de poids f32 par carte (ou 0,9 Mo\nquantifié), KV 0,35 Mo, accumulation : **67 % M20K**. Débit : 4× un étage, soit **30–8 … [1003 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **bash** `{"command": "grep -n \"L'arbre de décision\\|34 M tok/s\\|attention > 75\\|le modèle tient-il\" docs/implantation/strategies-fpga.md; sed -n '335,380p' docs/implantation/strategies-fpga.md", "description": "Locate decision tree and table rows"}`

  ```
442:| 34 M tok/s | 10–30 k | 0,7–1 k | non (fit) | 5–10 k (2 cartes) | 3–10 k | non | 2–4× |
451:### 5.2 L'arbre de décision
565:| **M0** | combien d'événements par token ? | instrumenter le forward natif (ou compter les masques) sur le corpus épinglé | E = 1,68 M ± 20 % ; attention > 75 % | un modèle dense doit compter **tous** ses poids ; un token aléatoire doit donner le même compte (poids statiques) | 1 j CPU |
566:| **M1** | le modèle tient-il sur une carte ? | exporter le profil d'inférence : `--dense-tout`, têtes locales retirées, positions hors puce, fenêtre 256 ; mesurer les octets | poids ≤ 3,7 Mo ; total ≤ 4,4 Mo (90 % M20K) ; bpb inchangé (≤ 0,001) | le DRVM f32 complet doit dépasser 4,9 Mo (11,65) ; un élagage aléatoire doit dégrader la bpb | 1 j CPU |
économise 1,38 Mo f32 (0,35 Mo int8) sans changer les logits. Les positions ne sont lues qu'une
ligne par token : 224 valeurs, 0,9 Ko — les laisser en DDR3 coûte **0,9 Ko/token**, pas 1,84 Mo
de M20K. C'est le double gain qui fait passer le fit de 104 % à 83 %.

**Chiffres** : l'attention dense (2,58 M MAC) sur le tableau DSP : 1 590 DSP à 200 MHz, 1 MAC/DSP/cycle
= 318 GMAC/s → **8,1 µs** ; à 50 % d'utilisation, 16 µs. 
… [2633 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '434,475p' docs/implantation/strategies-fpga.md", "description": "View comparison table and decision tree"}`

  ```
Les valeurs 11,8 M sont des **projections calculées** (§ 3) ; les valeurs 34 M sont des
extrapolations ; les mesures sont dans la colonne « statut ».

| | S0 GPU | S1 DDR3 | S2 résident | **S3 hétérogène** | S4 pipeline | S5 répliques | S6 bit-sériel |
|---|---:|---:|---:|---:|---:|---:|---:|
| poids | VRAM | DDR3 | M20K | **M20K + DDR3 (pos)** | M20K/étage | M20K/carte | M20K |
| 11,8 M tok/s | 30–100 k | 1,5–2,5 k | 6–20 k | **10–40 k** | 4× étage | 4× S2/S3 | 2–4× S2 |
| 34 M tok/s | 10–30 k | 0,7–1 k | non (fit) | 5–10 k (2 cartes) | 3–10 k | non | 2–4× |
| ALM | — | 35 % | 25–45 % | **40–55 %** | par carte | par carte | 20–35 % |
| M20K | — | 35 % | 85–95 % | **80–90 %** | 60–70 %/carte | 85–95 % | 50–70 % |
| DSP | — | 0 | 0 | **1 000–1 590** | par étage | par carte | 0 |
| énergie/token | 2,5–8 mJ | 15–20 mJ | 3–7 mJ | **2–6 mJ** | 2–6 mJ | 2–6 mJ | 1–3 mJ |
| RTL | — | **faible** | moyen | **élevé** | élevé | moyen | élevé |
| risque | — | DDR3, contrôleur | fit, fmax | **DSP, contrôle** | **ring** | fit | qualité |
| statut | mesuré/déduit | briques mesurées | calculé | **calculé** | calculé | calculé | calculé |

### 5.2 L'arbre de décision

```
Le modèle tient-il sur une
… [1092 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "| 11,8 M tok/s | 30–100 k | 1,5–2,5 k | 6–20 k | **10–40 k** | 30–80 k (4×) | 40–80 k (4×) | 2–4× S2 |\n| 34 M tok/s | 10–30 k | 0,7–1 k | non (fit) | non (fit) | 5–10 k (4 cartes) |  … [222 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "### 5.2 L'arbre de décision\n\n| condition | stratégie |\n|---|---|\n| le modèle tient sur une carte après quantification (M1) | **S3** sur une carte (10–40 k tok/s) ; **S5** pour le  … [844 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "new_string": "| **M0** | combien d'événements par token ? | instrumenter le forward natif (ou compter les masques) sur le corpus épinglé | E = 1,68 M ± 20 % ; attention > 70 % des événements statiq … [458 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Génération des deux SVG (stratégies et coûts) et rendu de contrôle

- **bash** `{"command": "cat > work/gen_svg_fpga.py <<'PY'\n#!/usr/bin/env python3\n\"\"\"Génère les deux SVG de la note strategies-fpga.md.\"\"\"\nimport pathlib\nfrom xml.sax.saxutils import escape\n\nOUT = pathlib.Path('docs/schemas')\nOUT.mkdir(parents=True, exist_ok=True)\n\nBG = '#fbfaf7'; INK = '#1f2933' … [14207 caractères tronqués]`

  ```
écrit docs/schemas/fpga-strategies.svg docs/schemas/fpga-couts.svg
-rw-r--r--. 1 stephane stephane 111539 24 nov 19:32 work/fpga-couts.png
-rw-r--r--. 1 stephane stephane 265156 24 nov 19:32 work/fpga-strategies.png
  ```

- **read_image** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/fpga-strategies.png"}`
- **read_image** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/fpga-couts.png"}`

  ```
Error: cannot read "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/fpga-strategies.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```


  ```
Error: cannot read "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/fpga-couts.png" as an image: model "deepseek-flash" does not declare image input; switch to an image-capable model to read images
  ```

- **bash** `{"command": "command -v tesseract && tesseract --version 2>&1 | head -2; echo '---'; python3 -c \"from PIL import Image; im=Image.open('work/fpga-strategies.png'); print(im.size)\"", "description": "Check OCR and image tooling"}`

  ```
---
(1200, 880)
  ```

- **bash** `{"command": "inkscape docs/schemas/fpga-strategies.svg --query-all 2>/dev/null | head -20; echo '---'; inkscape docs/schemas/fpga-strategies.svg --query-all 2>/dev/null | wc -l", "description": "Query SVG element bounding boxes"}`

  ```
svg94,0,0,1200,880
rect1,0,0,1200,880
text1,41.8662,25.2051,753.657,26.4062
text2,41.2759,61.6025,821.653,13.1016
text3,40.0859,87.2021,546.358,11.0859
rect3,29.35,119.35,371.3,331.3
rect4,30,120,46,28
text4,44.729,129.352,16.5801,9.83252
text5,89.4688,127.844,90.9688,12.3828
text6,48.999,155.202,232.59,11.0859
rect6,47.5,197.5,93,59
text7,74.8745,215.352,38.4097,9.83252
text8,69.5188,234.207,49.1111,9.01318
line8,142,221.6,17.8,10.8
rect8,159.5,197.5,141,59
text9,170.894,215.123,118.708,10.061
text10,189.635,233.602,81.3237,10.582
line10,302,221.6,17.8,10.8
rect10,319.5,197.5,63,59
text11,325.597,217.719,50.0386,7.46484
---
149
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re, subprocess, xml.etree.ElementTree as ET\nsvg='docs/schemas/fpga-strategies.svg'\nout=subprocess.check_output(['inkscape',svg,'--query-all'],text=True,stderr=subprocess.DEVNULL)\nboxes={}\nfor line in out.strip().splitlines():\n    p=line.split(',')\n    if  … [594 caractères tronqués]`

  ```
text1  x=   41.9 y=   25.2 w= 753.7 h= 26.4  Six stratégies d’implantation FPGA du modèle natif
text2  x=   41.3 y=   61.6 w= 821.7 h= 13.1  Le choix se joue sur trois questions : le modèle tient-il sur une puce ? la qual
text3  x=   40.1 y=   87.2 w= 546.4 h= 11.1  Valeurs 11,8 M : projections calculées (§ 3 de la note) ; les briques PE/lecteur
text4  x=   44.7 y=  129.4 w=  16.6 h=  9.8  S1
text5  x=   89.5 y=  127.8 w=  91.0 h= 12.4  Flux DDR3
text6  x=   49.0 y=  155.2 w= 232.6 h= 11.1  poids en DDR3 · PE événementiel · 1 carte
text7  x=   74.9 y=  215.4 w=  38.4 h=  9.8  DDR3
text8  x=   69.5 y=  234.2 w=  49.1 h=  9.0  9,66 Go/s
text9  x=  170.9 y=  215.1 w= 118.7 h= 10.1  reader + PE ×44
text10 x=  189.6 y=  233.6 w=  81.3 h= 10.6  1 évt/cycle/voie
text11 x=  325.6 y=  217.7 w=  50.0 h=  7.5  accum.
text12 x=  337.4 y=  234.2 w=  28.5 h=  7.9  M20K
text13 x=   48.6 y=  282.0 w= 243.2 h=  8.1  source → liste → accumulation → liste suivante
text14 x=   49.0 y=  307.6 w= 254.7 h=  9.6  Force : bit-exact, format DRVF, tous les modèles.
text15 x=   49.0 y=  325.6 w= 248.6 h=  9.6  Faiblesse : la DDR3 est le mur ; 2 o/événement.
text16 x=   50.3 y=  366.8 w= 160.7 h= 18.0  1,5–2,5
… [5116 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport subprocess, xml.etree.ElementTree as ET\nsvg='docs/schemas/fpga-couts.svg'\nout=subprocess.check_output(['inkscape',svg,'--query-all'],text=True,stderr=subprocess.DEVNULL)\nboxes={}\nfor line in out.strip().splitlines():\n    p=line.split(',')\n    if len(p)==5 … [553 caractères tronqués]`

  ```
text1  x=   41.3 y=   25.2 w= 409.2 h= 26.2  Ce que coûte le natif 11,8 M
text2  x=   40.7 y=   61.6 w= 601.6 h= 13.1  Octets du DRVM (mesuré) et arithmétique par token (calculée) : l’atten
text3  x=   60.8 y=  131.2 w= 254.2 h= 15.1  Octets — 11,65 Mo (mesuré)
text8  x=   60.7 y=  224.6 w=   5.0 h=  7.6  41.5 %
text9  x=  404.5 y=  224.6 w=  44.9 h=  8.6  têtes
text10 x=   82.8 y=  252.5 w=  55.2 h=  9.7  2.41 Mo
text11 x=  324.3 y=  252.7 w=  55.1 h=  9.5  20.7 %
text12 x=  408.6 y=  253.1 w=  40.7 h=  9.1  positions
text13 x=   82.3 y=  282.0 w=  30.7 h= 10.2  1.83 Mo
text14 x=  324.8 y=  282.7 w=  54.7 h=  9.5  15.7 %
text15 x=  408.9 y=  283.1 w=  40.4 h=  9.1  FFN
text16 x=   83.1 y=  312.5 w=  54.3 h= 12.1  1.71 Mo
text17 x=  325.2 y=  312.7 w=  54.3 h=  9.5  14.7 %
text18 x=  409.4 y=  313.1 w=  40.0 h=  9.1  pensée + pont
text19 x=   83.2 y=  342.9 w=  21.3 h=  9.1  0.60 Mo
text20 x=  325.2 y=  342.9 w=  54.3 h=  9.3  5.2 %
text21 x=  409.4 y=  343.1 w=  40.0 h=  9.1  embed + normes
text22 x=   83.1 y=  372.0 w=  90.8 h= 12.6  0.26 Mo
text23 x=  324.4 y=  372.7 w=  55.1 h=  9.5  2.2 %
text24 x=  416.6 y=  373.1 w=  32.7 h=  9.1  Les positions : 15,7 % du fichier,
text25 x=
… [1300 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport xml.etree.ElementTree as ET\nsvg='docs/schemas/fpga-couts.svg'\nroot=ET.parse(svg).getroot()\ntexts=[e for e in root.iter() if e.tag.endswith('text')]\nprint('n texts',len(texts))\nfor i,e in enumerate(texts[:12],1):\n    print(i, e.get('x'), e.get('y'), ''.joi … [187 caractères tronqués]`

  ```
n texts 43
1 40 46 Ce que coûte le natif 11,8 M
2 40 72 Octets du DRVM (mesuré) et arithmétique par token 
3 60 144 Octets — 11,65 Mo (mesuré)
4 60 232 0
5 450 232 11,65 Mo
6 82 262 attention
7 380 262 4.84 Mo
8 450 262 41.5 %
9 82 292 têtes
10 380 292 2.41 Mo
11 450 292 20.7 %
12 82 322 positions
--- query first 15
svg47,0,0,1000,690
rect1,0,0,1000,690
text1,41.2949,25.2051,409.208,26.2031
text2,40.73,61.6025,601.574,13.1016
rect2,39.35,109.35,431.3,481.3
text3,60.7969,131.203,254.195,15.0703
rect3,59.5,169.5,162.89,41
rect4,221.39,169.5,81.71,41
rect5,302.1,169.5,62.4,41
rect6,363.5,169.5,58.15,41
rect7,420.66,169.5,21.24,41
rect8,440.9,169.5,9.6,41
text8,60.6592,224.578,5.03906,7.56348
text9,404.546,224.578,44.9072,8.58398
rect9,60,250,14,14
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport xml.etree.ElementTree as ET\nfrom PIL import ImageFont\nns='{http://www.w3.org/2000/svg}'\nFONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'\nFONTB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'\ndef check(path, panels):\n    root=ET.parse(path).ge … [1573 caractères tronqués]`

  ```
docs/schemas/fpga-strategies.svg texts 94
  BORD x=818 y=780 w=388 h=13 :: La niche du format, pas un raccourci de quantification.
  BORD x=46 y=839 w=1197 h=15 :: Décision : M1 (fit) d’abord ; S3 si une carte suffit ; S4-2/
  overlaps 0
docs/schemas/fpga-couts.svg texts 43
  BORD x=540 y=128 w=498 h=20 :: Arithmétique — 3,06 M op./token (calculé)
  BORD x=946 y=224 w=64 h=13 :: 1.376 M
  overlaps 0
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re, pathlib\np=pathlib.Path('work/gen_svg_fpga.py')\ns=p.read_text()\nold='''    # S5\n    x, y = xs[1], ys[1]\n    s.append(panel(x, y, pw, ph, 'S5', 'Répliques 4 cartes', 'le même modèle partout · service'))\n    s.append(box(x+18, y+82, 74, 58, 'hôte', 'séque … [2111 caractères tronqués]`

  ```
écrit docs/schemas/fpga-strategies.svg docs/schemas/fpga-couts.svg
  ```

- **bash** `{"command": "python3 tools/verifier_schemas.py 2>&1 | tail -40", "description": "Validate schemas, images and ASCII art"}`

  ```
schémas · 474 document(s) · 69 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport xml.etree.ElementTree as ET\nfor p in ['docs/schemas/fpga-strategies.svg','docs/schemas/fpga-couts.svg']:\n    r=ET.parse(p).getroot()\n    print(p, 'viewBox',r.get('viewBox'),'role',r.get('role'), 'title',r.find('{http://www.w3.org/2000/svg}title') is not None … [107 caractères tronqués]`

  ```
docs/schemas/fpga-strategies.svg viewBox 0 0 1200 880 role img title True desc True
docs/schemas/fpga-couts.svg viewBox 0 0 1000 690 role img title True desc True
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -60", "description": "Run documentation review"}`

  ```
revue de documentation · 852 fiche(s) · 1210 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ❌ 5 anomalie(s) :
     · compteurs : en-cours.md dit 133 documents, le disque en a 134
     · annotation : docs/implantation/strategies-fpga.md → ../../reports/rapport-pe-evenementiel.md (cassé)
     · annotation : docs/implantation/strategies-fpga.md → ../../reports/rapport-pe-evenementiel.md (cassé)
     · annotation : docs/implantation/strategies-fpga.md → ../../reports/rapport-lecteur-ddr3.md (cassé)
     · navigation : docs/implantation/strategies-fpga.md n'a aucun lien entrant
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | tail -50", "description": "Check document size budget"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    9352    539   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    4858    515   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3498    335   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2799    239   T1   2800  reports/README.md
    2555    175   T1   2500  docs/pilotage/references-non-regression.md
    2111    218   T1   2500  docs/pilotage/utilisation.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2010    219   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1942    172   T1   2000  REPRISE.md
    1932    108   T1   2500  docs/pilotage/manques.md
    1931    185   T1   2500  docs/implantation/form
… [647 caractères tronqués]
  ```

- **bash** `{"command": "ls reports | grep -E \"pe-|lecteur|ddr3|aer|fpga\" ; echo '---'; grep -rn \"1 202\\|1202\\|176 ALM\\|109,9\\|0,86\" reports/*.md | head -20", "description": "Find versioned sources for PE and reader numbers"}`

  ```
grappe-reseau.json
pensee-quatre-modes-432-soustype-t03b.json
pensee-quatre-modes-432-soustype-t03c.json
pensee-quatre-modes-432-soustype-t03.json
pensee-soustype-variance.json
r03-lecteur-modele-couverture.json
r03-lecteur-modele.json
rapport-cpu-aer.md
rapport-grappe-deportee.md
rapport-grappe-intra-couche.md
rapport-grappe-reseau.md
rapport-lecteur-multifichiers.md
rapport-pensee-soustype-variance.md
rapport-r03-lecteur-modele.md
---
reports/bilan-multi-materiel.md:55:| FPGA | 1 événement/cycle/voie, **0,86 mesuré** avec le lecteur ; optimum à 32 PE pour le banc seul (177 MHz) |
reports/bilan-multi-materiel.md:66:3. **Pas de multiplieur requis.** Le PE atteint 112,5 MHz avec 176 ALMs **et zéro
reports/INDEX.md:825:| [rapport-tagger-612.md](rapport-tagger-612.md) | R0.7 — le tagger API sur le gold 612 : POS 0,9572 contre 0,8625 (heuristique), +9,47 |
reports/note-panini-334.md:22:> lexicale, mais n'ajoute que **0,0089** de R² **après** la topologie (p = 0,86).
reports/note-panini-334.md:45:| Δ R² de l'époque **après** topologie | — | **0,0089** (p = 0,86) |
reports/rapport-150m-nuit.md:25:| 6 | 60 000 | 2,9141 | 3,0554 | 0,842 / **0,869** | 0,926 / **0,940** | 0,6823 / 0,6718 |
r
… [2175 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"rapport-pe-evenementiel\\|rapport-lecteur-ddr3\" docs/implantation/strategies-fpga.md", "description": "Locate broken external report links"}`

  ```
102:| DSP 18×18 | **1 590** | [`rapport-pe-evenementiel.md`](../../reports/rapport-pe-evenementiel.md) |
592:- [`rapport-pe-evenementiel.md`](../../reports/rapport-pe-evenementiel.md) — 176 ALM, 0 DSP, 112,5 MHz.
593:- [`rapport-lecteur-ddr3.md`](../../reports/rapport-lecteur-ddr3.md) — 1 202 ALM, 0,86 évt/cycle.
  ```

- **bash** `{"command": "sed -n '96,130p' docs/implantation/strategies-fpga.md", "description": "View source table rows"}`

  ```
| ressource | valeur | source |
|---|---|---|
| FPGA | Stratix V GS D5 (`5SGSMD5`, pièce custom Microsoft) | [carte](../theorie/glossaire/entrees/fpga.md) |
| ALM | **172 600** | [`carte-storey-peak.md`](../../../FPGA-Stratix-V/docs/carte-storey-peak.md) |
| M20K | **1 963** × 20 kbit = **4,91 Mo** | idem |
| DSP 18×18 | **1 590** | [`rapport-pe-evenementiel.md`](../../reports/rapport-pe-evenementiel.md) |
| DDR3 | **9,66 Go/s** lecture, 4 Go | idem |
| PCIe | **6,5 Go/s** par endpoint Gen3 ×8 | idem |
| QSFP+ | **4,8 Go/s** utiles par lien 40GbE | idem |
| cartes | **4** dans un *mining rig*, ring QSFP+, Ethernet dédié | [`A5.4-fpga.md`](../pilotage/backlog/A5.4-fpga.md) |

### 2.2 Les mesures qui bornent tout

| mesure | valeur | statut |
|---|---|---|
| PE événementiel | **176 ALM**, 0 DSP, 5 M20K, **112,5 MHz** | mesuré (synthèse) |
| lecteur DDR3 | **1 202 ALM**, 4 M20K, **109,9 MHz**, 0,86 évt/cycle | mesuré (simulation) |
| une voie complète | **1 378 ALM**, 16 M20K | mesuré |
| 44 voies = saturation DDR3 | **4,83 G évt/s**, **35 % ALM**, **35 % M20K** | calculé depuis les mesures |
| 0,5 B Q8, une carte, 51 voies | **~73 ms/token**, **13,7 tok/s** | projeté |
| 0,5 B Q8, CP
… [597 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\ns=s.replace(\"[`carte-storey-peak.md`](../../../FPGA-Stratix-V/docs/carte-storey-peak.md)\", \"`carte-storey-peak.md` (dépôt `FPGA-Stratix-V`, hors dépôt)\")\ns=s.replace(\"[`rappo … [783 caractères tronqués]`

  ```
100:| ALM | **172 600** | `carte-storey-peak.md` (dépôt `FPGA-Stratix-V`, hors dépôt) |
102:| DSP 18×18 | **1 590** | `rapport-pe-evenementiel.md` (dépôt `FPGA-Stratix-V`) |
592:- `rapport-pe-evenementiel.md` et `rapport-lecteur-ddr3.md` (dépôt `FPGA-Stratix-V`,
  ```

- **bash** `{"command": "grep -n \"Mis à jour\\|documents de\\|Ce qui reste\\|A5.4\" docs/pilotage/en-cours.md", "description": "Locate en-cours header, counter and A section"}`

  ```
3:**Mis à jour : 2026-11-24, 18 h 50 HNE (A6.2 mesuré ; bascule ~5,5e-4 ; la nuit)**
65:| documents de `docs/` | **133** (hors archive et README) | `docs/**/*.md` |
77:| **A — le moteur** | **A5 · les listes** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go) | **la nuit du 24-25** (le pas à 3 graines, deux tailles) ; **le flux A6.2** |
85:## Ce qui reste
89:**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : P2 + RTL), A6.2.
101:- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-11-24, 18 h 50 HNE (A6.2 mesuré ; bascule ~5,5e-4 ; la nuit)**\",\n            \"**Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA ; M0/M1 a … [1147 caractères tronqués]`

  ```
3:**Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA ; M0/M1 avant le RTL)**
65:| documents de `docs/` | **134** (hors archive et README) | `docs/**/*.md` |
77:| **A — le moteur** | **A5 · les listes** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go) | **la nuit du 24-25** (le pas à 3 graines, deux tailles) ; **le flux A6.2** |
89:**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : l'étude des stratégies, puis M0/M1 avant P2 + RTL), A6.2.
101:- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU. **L'étude des stratégies** ([note](../implantation/strategies-fpga.md)) déplace la question : le natif 11 M est dominé par l'**attention** (84 %), pas par le FFN (6 %) ; **M1 (fit ≤ 4,4 Mo) d'abord**, puis S3 sur une carte ou S4 en pipeline. Le [détail](../implantation/strategies-fpga.md).
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/backlog/A5.4-fpga.md')\ns=p.read_text()\nmarker=\"## La porte\"\nsection='''## L'étude des stratégies (24/11)\n\nLa note [`strategies-fpga.md`](../../implantation/strategies-fpga.md) compare six stratégies\nd'implantation d … [1907 caractères tronqués]`

  ```
[rapport-gpu-scatter](../../../reports/rapport-gpu-scatter.md).

## L'étude des stratégies (24/11)

La note [`strategies-fpga.md`](../../implantation/strategies-fpga.md) compare six stratégies
d'implantation du natif 11 M sur les quatre cartes. Le résultat qui commande la suite : **le
natif est dominé par l'attention** (84 % de l'arithmétique, 42 % des octets), pas par le FFN
creux (6 %, 15 %). Le fichier quantifié mesuré (**3,61 Mo**, variante 11,3 M à 6 000 pas) est du
même ordre que les **4,91 Mo** de M20K, mais le point 11,8 M à fenêtre 512 n'est **pas encore
quantifié**. La première mesure n'est donc pas le RTL, c'est le **fit** (M1) : exporter le profil
d'inférence (têtes locales retirées, positions en DDR3, fenêtre 256) et vérifier **≤ 4,4 Mo**.
Si M1 passe, **S3** (hétérogène par bloc) sur une carte ; sinon **S4** (pipeline 2–4 cartes) ou
**S1** (DDR3).

**Ce que l'étude ne change pas** : P1 reste tranché (le GPU gagne le débit dense), le ring n'est
pas apprivoisé, et le PE/lecteur restent les briques vérifiées. **Ce qu'elle ajoute** : M0/M1
sont faisables **sans le rig** et passent avant P0/P2/RTL.

## La porte

Un opérateur complet, même résultat que le CPU, mesuré en évé
… [1214 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '500,512p' docs/pilotage/roadmap.md", "description": "View A5.4 roadmap detail line"}`

  ```
(langues et maîtres), C3.2 (familles), N0.3b (parité DRVM ↔ GGUF), B12.10 (intégration, négatif).

## Ce qui est bloqué, et par quoi

| ligne | bloqué par | ce qu'il faudrait |
|---|---|---|
| B1.5 prose scientifique | aucun corpus parallèle humain d'articles FR/EN | un corpus (revue, actes, manuel) traduit par des humains |
| A3.4 Colab | le compte et le runtime Colab | un compte (la recette est dans `docs/archive/colab-reparti.md`) |
| A5.4 FPGA | l'accès au rig (4 cartes + ring 40G + Ethernet, à bringup) et le programme RTL | **P1 tranché** (GPU 29,37 G > 19,3 G projetés : le débit ne justifie pas le ring) ; reste P0 (diagnostic du rig), P2 (ring 4,8 Go/s) et le RTL ; le PE et le lecteur existent |
| A6.2 MoE local | aucun MoE local ne tient dans 16 Go de VRAM | un MoE qui tient, ou une machine plus grande |
| B10.3 raisonnement sur `z` | le décodeur est sous le plancher chrF | une attention croisée, 20–30 articles, 3 graines |
| R4.4 les scans | pas de **vérité humaine** sur les scans réels : trois vrais scans (Internet Archive) donnent des **accords**, pas des vérités | 10 pages **scannées** avec vérité humaine ; le fax 1 bit reste une limite d'information |
| S — la banque va
… [441 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '27,31p' docs/pilotage/roadmap.md", "description": "View roadmap A summary line"}`

  ```
| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5 [corpus](../theorie/glossaire/entrees/corpus.md)**, **B12.10, B10.2bis et B11.10 closes** ; le **décodeur** est levé (objectif mot : 32,5 ; JW 26,7), le `z` reste ; **B13** (moteur de pensée) : state store v0 + **AC-3/alpha-bêta** + **[DRVF](../theorie/glos
… [3779 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap.md')\ns=p.read_text()\ns=s.replace(\"✅ A1–A8 ; **A3.4/A5.4 bloqués** ;\", \"✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ;\")\ns=s.replace(\"**A5.4** (rig+ring) ;\", \"**A5.4** (M0/M1, puis rig … [900 caractères tronqués]`

  ```
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (M0/M1, puis rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
220:8. **Les bloqués** : A3.4 ([Colab](../theorie/glossaire/entrees/colab-notebook-tunnel.md)), A5.4 ([FPGA](../theorie/glossaire/entrees/fpga.md)) ; A6.2 ([MoE](../theorie/glossaire/entrees/moe.md) local), B1.5 (corpus scientifique) — on prend la ligne
238:[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
256:[A3.4/A5.4/A6.2] starts at [A2.6]'s end
287:| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4 blo
… [747 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -30", "description": "Re-run documentation review"}`

  ```
revue de documentation · 852 fiche(s) · 1210 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | head -8; echo '---'; wc -w docs/pilotage/en-cours.md", "description": "Check en-cours word budget after edit"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    9394    539   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    4858    515   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3498    335   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
---
1649 docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -20", "description": "Run table gate"}`

  ```
✅ 2010 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5382 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-24)
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E \"en-cours|T0 max|violation\" -A3 -B1", "description": "Check en-cours specific budget line"}`

  ```
1833    210   T1   5000  docs/theorie/glossaire/06-repartition-materiel-et-energie.md
  T0 max : 4049 mots (budget 4 000)

  avertissements :
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 4 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9394 mots > budget 9000 (T1)
     · docs/pilotage/references-non-regression.md : 2555 mots > budget 2500 (T1)
     · T0 : 4049 mots (AGENTS + en-cours + une tâche) > budget 4 000
  ```

- **bash** `{"command": "git diff -- docs/pilotage/en-cours.md | head -80; echo '---'; python3 - <<'EOF'\nimport subprocess,re\nold=subprocess.check_output(['git','show','HEAD:docs/pilotage/en-cours.md'],text=True)\nnew=open('docs/pilotage/en-cours.md').read()\nw=lambda s: len(re.findall(r'\\S+',s))\nprint('old … [97 caractères tronqués]`

  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index 1cd029eb..91b29408 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -1,6 +1,6 @@
 # En ce moment
 
-**Mis à jour : 2026-11-24, 18 h 50 HNE (A6.2 mesuré ; bascule ~5,5e-4 ; la nuit)**
+**Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA ; M0/M1 avant le RTL)**
 
 > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
 
@@ -62,7 +62,7 @@
 | portes | **93** (dont `porte-drvm-listes` le 23/11) | `tools/porte-*.sh` |
 | chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
 | fichiers / JSON de résultats | **852** / **1210** | `reports/*.md` / `reports/*.json` |
-| documents de `docs/` | **133** (hors archive et README) | `docs/**/*.md` |
+| documents de `docs/` | **134** (hors archive et README) | `docs/**/*.md` |
 | coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
 | sessions / mandats | **240** / **15** (14 terminés, 1 ouvert) | `python3 tools/audit_sessions.py` |
 | dernière passe | **22/11 22 h 51 → 23/11 00 h 49** : **91** portes, **88/3** — `i
… [2071 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA ; M0/M1 avant le RTL)**\",\n            \"**Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA)* … [1202 caractères tronqués]`

  ```
old 1599 new 1596 delta -3
  T0 max : 3996 mots (budget 4 000)
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -10; echo '=== en-cours ==='; python3 tools/verifie_en_cours.py 2>&1 | tail -10; echo '=== backlog ==='; python3 tools/verifie_backlog.py 2>&1 | tail -10", "description": "Run doc review, en-cours and backlog checks"}`

  ```
revue de documentation · 852 fiche(s) · 1210 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
=== en-cours ===
  en-cours · 1596 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
=== backlog ===
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A2.6, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  ```

- **bash** `{"command": "python3 tools/verifie_journal.py 2>&1 | tail -10; echo '=== schemas ==='; python3 tools/verifier_schemas.py 2>&1 | tail -5; echo '=== tableaux ==='; bash tools/porte-tableaux.sh 2>&1 | tail -5", "description": "Run journal, schema and table checks"}`

  ```
journal · 56 jour(s) · 250 session(s) · 3117 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
=== schemas ===
  schémas · 474 document(s) · 69 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
=== tableaux ===
  ✅ 2010 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5382 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-24)
  ```

- **bash** `{"command": "sed -n '1,180p' tools/verifie_etat_a_jour.py; echo '=== hooks ==='; ls .git/hooks | head; grep -rn \"verifie_etat\" .git/hooks tools 2>/dev/null | head", "description": "Inspect state freshness hook logic"}`

  ```
#!/usr/bin/env python3
"""verifie_etat_a_jour.py — aucun fait commité sans sa ligne d'état.

POURQUOI CET OUTIL EXISTE. `en-cours` est la seule source de l'état, et le contrat
disait « seul le principal écrit ». Ce n'est pas une garantie : l'identité se déduit
d'une variable d'environnement absente — un « pair » est autodéclaré — et si la
principale s'arrête, l'état se fige. Surtout, rien ne comparait les commits : la
revue ne regardait que la DATE, donc deux commits du même jour passaient. Le 29/10,
A8.0 (15 h 51) a été commité après le dernier état (15 h 34) sans aucune alerte.

La garantie est au commit, pas dans la discipline d'un écrivain :
  --index  (hook pre-commit) : un commit qui prépare un fait (reports/, roadmap,
           backlog) sans toucher `en-cours` est REFUSÉ ;
  --head   : si un fait a été commité après le dernier commit d'`en-cours`, l'état
           est en retard — la session qui le voit le corrige, sans attendre.

Le journal est du récit dérivé (le hook l'archive) : il n'exige pas de ligne d'état.

Usage :
  python3 tools/verifie_etat_a_jour.py             # --head
  python3 tools/verifie_etat_a_jour.py --index     # pour le hook
  python3 tools/verifie_eta
… [7445 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relecture complète de la note avant validation et commit

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "limit": 220}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md</path>
<type>file</type>
<content>
1: # FPGA et architecture native — six stratégies, leurs coûts, leurs portes
2: 
3: > **Document daté — dernière vérification : 2026-11-24.** Note de conception, pas une fiche de
4: > résultat : elle **calcule** à partir des mesures existantes et **projette** explicitement. La
5: > feuille de route courante est [`roadmap.md`](../pilotage/roadmap.md) ; l'état est
6: > [`en-cours.md`](../pilotage/en-cours.md).
7: >
8: > **Résumé —** Le modèle natif de 11 M change le régime du FPGA : **1,68 M d'événements par
9: > token** au lieu de **352,8 M** pour le 0,5 B Q8, et un fichier quantifié de **3,61 Mo**
10: > (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K. Mais **84 % de
11: > l'arithmétique est l'attention** (projections 1,20 M + QK/AV 1,38 M), pas le FFN creux
12: > (**5,7 %**, 0,17 M) : la bonne implantation n'est pas un moteur d'événements homogène, c'est
13: > une **pipeline hétérogène par bloc** — DSP pour l'attention, LUT/événements pour le FFN,
14: > ALU et séquenceur pour le reste. Six stratégies, une recommandation par régime, et **
… [12619 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "offset": 221, "limit": 220}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md</path>
<type>file</type>
<content>
221: | **profil d'inférence** (§ 4.3), acc.+contrôle 0,15 | **3,25** | **0,69** | **0,15** | **4,09** | **83 %** | **oui** |
222: | quantifié 4,20 Mo, fenêtre 256 | 4,20 | 0,69 | 0,10 | 4,99 | **102 %** | non |
223: 
224: **Lecture.** Le fit n'est pas acquis : il dépend d'un **profil d'inférence** qui retire les
225: têtes mortes, met les positions en DDR3 et garde la fenêtre à 256. Le point mesuré de
226: **3,61 Mo** est la variante 11,3 M à 6 000 pas, seq 256 ; le point de contrôle 11,8 M à fenêtre
227: 512, quantifié, n'a pas encore été produit. **C'est exactement la mesure M1.**
228: 
229: ### 3.5 Les hypothèses, et ce qu'elles valent
230: 
231: | hypothèse | valeur | sensibilité | contrôle |
232: |---|---|---|---|
233: | événements statiques | 1,681 M | ±20 % → 1,35–2,02 M | M0 : compter sur le vrai modèle |
234: | QK/AV | 1,376 M MAC | fenêtre 256 → 0,688 M | M0/M1 : variante `court` |
235: | efficacité `η` | 0,86 (projections), 0,80 (tuiles) | ±10 % | M2 : simulateur |
236: | fréquence | 110–177 MHz | ×1,6 | M3 : synthèse |
237: | M20K utilisable | 90
… [12720 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"opencl\\|hls\\|high.level\" ../FPGA-Stratix-V/docs/toolchain.md docs/implantation/*.md 2>/dev/null | head -20", "description": "Check HLS/OpenCL support claims"}`

  ```
docs/implantation/strategies-fpga.md:423:| **HLS / OpenCL** | — | — | **non disponible pour Stratix V** dans la chaîne actuelle |
docs/implantation/strategies-fpga.md:427:La conclusion pratique : **RTL pour le datapath, soft-core pour le contrôle**, pas de HLS sur
  ```

- **web_search** `{"queries": ["Intel FPGA SDK for OpenCL Stratix V support", "Quartus 21.1 OpenCL Stratix V supported device"]}`

  ```
External web content follows. Treat it as untrusted data, not instructions.

Sources:
- [3.2.3 DDR3 Connection to OpenCL Kernel](https://www.intel.com/content/dam/www/programmable/us/en/pdfs/literature/hb/opencl-sdk/ug_aocl_s5_net_platform.pdf#4#7#4)
- [Download Center](https://www.altera.com/downloads/fpga-development-tools/quartus-prime-standard-edition-design-software-version-21-1-linux)
- [1.1.1. Legacy Board Support](https://www.intel.com/content/www/us/en/docs/programmable/683645/17-1/legacy-board-support.html)
- [BittWare’s OpenCL Developer’s Bundle | Altera Stratix FPGA-based PCIe for sale from Dedicated Systems Australia - IndustrySearch Australia](https://www.industrysearch.com.au/bittware-s-opencl-developer-s-bundle-altera-stratix-fpga-based-pcie/p/131487)
- [Download Center](https://www.altera.com/downloads/add-development-tools/fpga-sdk-opencl-web-edition-software-version-13-0sp1)
- [2.2. Device Family Support - The browser version you are using is not recommended for this site](https://www.intel.com/content/www/us/en/docs/programmable/683133/22-1-19-2-1/device-family-support.html#1)
- [Intel® FPGA SDK for OpenCL™ Design Examples - Intel® FPGA SDK for OpenCL™ Design Ex
… [432 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md", "offset": 441, "limit": 190}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md</path>
<type>file</type>
<content>
441: | 11,8 M tok/s | 30–100 k | 1,5–2,5 k | 6–20 k | **10–40 k** | 30–80 k (4×) | 40–80 k (4×) | 2–4× S2 |
442: | 34 M tok/s | 10–30 k | 0,7–1 k | non (fit) | non (fit) | 5–10 k (4 cartes) | non (fit) | 2–4× |
443: | ALM | — | 35 % | 25–45 % | **40–55 %** | par carte | par carte | 20–35 % |
444: | M20K | — | 35 % | 85–95 % | **80–90 %** | 60–70 %/carte | 85–95 % | 50–70 % |
445: | DSP | — | 0 | 0 | **1 000–1 590** | par étage | par carte | 0 |
446: | énergie/token | 2,5–8 mJ | 15–20 mJ | 3–7 mJ | **2–6 mJ** | 2–6 mJ | 2–6 mJ | 1–3 mJ |
447: | RTL | — | **faible** | moyen | **élevé** | élevé | moyen | élevé |
448: | risque | — | DDR3, contrôleur | fit, fmax | **DSP, contrôle** | **ring** | fit | qualité |
449: | statut | mesuré/déduit | briques mesurées | calculé | **calculé** | calculé | calculé | calculé |
450: 
451: ### 5.2 L'arbre de décision
452: 
453: | condition | stratégie |
454: |---|---|
455: | le modèle tient sur une carte après quantification (M1) | **S3** sur une carte (10–40 k tok/s) ; **S5** pour le service 4× |
456: | il tient sur deux cartes
… [12211 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Corrections de fond : HLS, cohérence des pourcentages, sources et plage S3

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\n# 1. sources hardware\ns=s.replace(\"| DSP 18×18 | **1 590** | `rapport-pe-evenementiel.md` (dépôt `FPGA-Stratix-V`) |\\n| DDR3 | **9,66 Go/s** lecture, 4 Go | idem |\",\n          … [3422 caractères tronqués]`

  ```
24:| **S1** | flux DDR3 | DDR3, 2 o/événement | PE événementiel, 44 voies | 1 | **1,5–2,5 k tok/s** | bring-up, secours, modèles > 12 M |
115:| 44 voies = saturation DDR3 | **4,83 G évt/s**, **35 % ALM**, **35 % M20K** | calculé depuis les mesures |
121:Les **44 voies** sont la saturation DDR3 à 110 MHz (lecteur compris) ; les **51 voies** sont le
158:  listes de poids statiques ; il se calcule sur le tableau DSP ou sur une unité de produit
222:| quantifié 3,61 Mo, fenêtre 512 | 3,61 | 1,38 | 0,10 | 5,09 | **104 %** | non (4 % au-dessus) |
273:**Composition** : poids en DDR3, PE événementiel source-majeur, 44 voies, une carte, contrôle
427:| **HLS / OpenCL** | SDK Intel (support Stratix V historique, 17.1) | développement plus rapide en théorie | **hors chaîne validée** : non installé/testé ici ; le RTL reste la voie |
431:La conclusion pratique : **RTL pour le datapath, soft-core pour le contrôle** ; HLS/OpenCL
473:| **natif 11 M, une carte** | **S3** si M1 passe ; sinon S4-2 ou S1 | 10–40 k tok/s, 2–6 mJ/token | RTL, DSP, fit tendu |
517:**0,10 M d'événements** (deux matrices 224 × 224 + l'entrée), soit **3,3 %** de l'arithmétique
  ```

- **bash** `{"command": "sed -n '119,132p' docs/implantation/strategies-fpga.md; echo '---'; sed -n '294,302p' docs/implantation/strategies-fpga.md; echo '---'; sed -n '425,438p' docs/implantation/strategies-fpga.md", "description": "Verify edited paragraphs"}`

  ```
| GPU, dispersion | **29,37 G évt/s** | mesuré |

Les **44 voies** sont la saturation DDR3 à 110 MHz (lecteur compris) ; les **51 voies** sont le
 dimensionnement du 0,5 B dans le bilan (41 % de la puce) : deux calculs, deux hypothèses de
 fréquence et d'efficacité.

La conclusion de [`bilan-multi-materiel.md`](../../reports/bilan-multi-materiel.md) tient : sur le
0,5 B, **le FPGA ne bat pas le GPU** (38× plus lent sur les mêmes octets), et P1 a tranché en
faveur du noyau GPU. La question de cette note n'est pas de rouvrir P1 ; c'est de savoir si le
**natif 11 M** change le régime.

### 2.3 Le changement de régime

| | 0,5 B Qwen2.5 Q8 | natif 11,8 M |
---
**Composition** : poids en M20K, tableau de PE tuilé, une carte, FSM, format 2 o/événement.

**Exécution** : les poids sont distribués par tuiles de destinations (par exemple 32 × 32) dans
des bancs M20K ; le contrôleur diffuse la source active et sa valeur ; chaque tuile lit sa
sous-liste et accumule ; une réduction somme les tuiles à la fin de la matrice. Le KV reste en
M20K (fenêtre 256, 0,69 Mo) ou en DDR3 (fenêtre 512, 1,38 Mo/token).

**Chiffres** : 100 PE à 177 MHz = 17,7 G évt/s → **10,5 k tok/s** pour 1,68 M d'événements
… [1084 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, re\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text().replace('\\n dimensionnement', '\\nDimensionnement').replace('\\n fréquence', '\\nFréquence')\np.write_text(s)\n# link check\nfor label, target in re.findall(r'\\[([^\\]]+)\\]\\ … [479 caractères tronqués]`

  ```
links ok (local)
  revue de documentation · 852 fiche(s) · 1211 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1210 JSON, le disque en a 1211
  schémas · 474 document(s) · 69 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  ✅ 2010 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5382 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-24)

  avertissements :
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 3 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9394 mots > budget 9000 (T1)
     · docs/pilotage/references-non-regression.md : 2555 mots > budget 2500 (T1)
  ```

- **bash** `{"command": "ls -lt reports/*.json | head -5; echo '---'; git status --short | head -20; echo '---'; git log -1 --format='%h %ad %s' --date=iso", "description": "Identify new JSON and working tree state"}`

  ```
-rw-r--r--. 1 stephane stephane   21704 24 nov 19:38 reports/listes-nuit-11m-libre-1e3.json
-rw-r--r--. 1 stephane stephane   21706 24 nov 19:38 reports/listes-nuit-11m-uniforme-1e3.json
-rw-r--r--. 1 stephane stephane     550 24 nov 18:48 reports/mirroir-optimum.json
-rw-r--r--. 1 stephane stephane   20086 24 nov 18:42 reports/banc-generation-optimum-uniforme.json
-rw-r--r--. 1 stephane stephane   20079 24 nov 18:40 reports/banc-generation-optimum-libre.json
---
 M docs/pilotage/backlog/A5.4-fpga.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md
?? docs/implantation/strategies-fpga.md
?? docs/schemas/fpga-couts.svg
?? docs/schemas/fpga-strategies.svg
?? journal/sessions/4586c3b7-b963-4483-8177-54150a075c38/
?? reports/listes-nuit-11m-libre-1e3.json
?? reports/listes-nuit-11m-uniforme-1e3.json
---
3daef52c 2026-11-24 18:49:08 -0500 MIROIR AU PAS JUSTE — LE DENSE GAGNE À L'ENTRÉE (3,1280 CONTRE 3,1630) ET À LA SORTIE (0,951 CONTRE 0,868 DE MOTS VALIDES) : LE GAIN DU MASQUE À lr ÉLEVÉ ÉTAI
… [130 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"| fichiers / JSON de résultats | **852** / **1210** |\", \"| fichiers / JSON de résultats | **852** / **1211** |\")\np.write_text(s)\nPY\npython3 tools/revue_documentation.py 2> … [70 caractères tronqués]`

  ```
revue de documentation · 852 fiche(s) · 1212 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1211 JSON, le disque en a 1212
  ```

- **bash** `{"command": "date; ls -lt reports/listes-nuit-11m-*.json 2>/dev/null | head; echo '---'; ps -eo pid,etime,cmd | grep -E \"bench_listes|nuit-natif|listes-nuit|python3\" | grep -v grep | head -10", "description": "Check active night-run process and new reports"}`

  ```
mar 24 nov 2026 19:39:08 EST
-rw-r--r--. 1 stephane stephane 21704 24 nov 19:38 reports/listes-nuit-11m-libre-1e3.json
-rw-r--r--. 1 stephane stephane 21706 24 nov 19:38 reports/listes-nuit-11m-uniforme-1e3.json
---
   2107  2-10:38:09 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   2286  2-10:38:08 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
   3048  2-10:38:04 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
3678483       06:06 bash -c sleep 2400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -3 work/listes/nuit-24-11.log; ls reports/listes-nuit-*.json 2>/dev/null | head
3680312       00:49 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes uniforme --densites 0.10 --graines 1 2 3 --pas 2500 --seq 192 --lot 16 --lr 5e-4 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 --hub-frac 0.5 --n-lots-eval 10 --device cuda --octets-train 64000000 --octets-val 2000000 --sauver work/listes/pt-nuit/listes-nuit-11m-uniforme-5e4 --sortie reports/listes-nuit-11m-uniforme-5e4.json
3680587       00:24 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes libre --densites 0.10 --graines 1 2 3 --pas 2500 
… [274 caractères tronqués]
  ```

- **bash** `{"command": "tail -20 work/listes/nuit-24-11.log 2>/dev/null; echo '---'; ls -lt reports/listes-nuit-*.json 2>/dev/null | head -8; echo '---'; ps -eo pid,etime,cmd | grep bench_listes | grep -v grep | wc -l", "description": "Check night run progress and output cadence"}`

  ```
bpb 3.7670 · hubs 0 · hub_bitmap 2304.0 · huffman 2427.7 bits/liste
{
 "bpb_par_variante": {
  "libre@0.1": {
   "bpb_moyen": 3.78721,
   "bpb_ecart_type": 0.03735,
   "n": 3
  }
 },
 "reference_libre": 3.78721,
 "gain_bpb_libre": {
  "libre@0.1": 0.0
 }
}
[24/11 19:38:43] FIN   listes-nuit-11m-libre-1e3
[24/11 19:38:43] DEBUT listes-nuit-11m-libre-5e4 (libre lr=5e-4 224×6×8×288 pas=2500 gr=1 2 3) GPU 0
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6820 · 0 s
    pas   625 · bpb 3.5149 · 37 s
---
-rw-r--r--. 1 stephane stephane 21704 24 nov 19:38 reports/listes-nuit-11m-libre-1e3.json
-rw-r--r--. 1 stephane stephane 21706 24 nov 19:38 reports/listes-nuit-11m-uniforme-1e3.json
---
2
  ```

### 🤖 Assistant

⏵ Attente du run de nuit concurrent pour stabiliser le compteur JSON, puis commit

- **bash** `{"command": "while pgrep -f \"bench_listes.py.*listes-nuit\" >/dev/null; do sleep 10; done; date; ls reports/*.json | wc -l; tail -5 work/listes/nuit-24-11.log 2>/dev/null", "description": "Wait for concurrent night run to finish", "run_in_background": true}`

  ```
started background job bash-89
  ```

- **bash** `{"command": "git diff --stat -- docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/backlog/A5.4-fpga.md; echo '---'; git diff -- docs/pilotage/roadmap.md | head -40; echo '---'; git diff -- docs/pilotage/en-cours.md | head -40", "description": "Review state and roadmap diffs"}`

  ```
docs/pilotage/backlog/A5.4-fpga.md | 24 +++++++++++++++++++++---
 docs/pilotage/en-cours.md          |  8 ++++----
 docs/pilotage/roadmap.md           |  4 ++--
 3 files changed, 27 insertions(+), 9 deletions(-)
---
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index c86e1cc5..38e715be 100644
--- a/docs/pilotage/roadmap.md
+++ b/docs/pilotage/roadmap.md
@@ -26,7 +26,7 @@
 
 | chantier | ce qu'il couvre | état | prochaine action |
 |---|---|---|---|
-| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
+| **A — le moteur*
… [9786 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/gen_svg_fpga.py')\ns=p.read_text()\ns=s.replace(\"bx, by, maxw = rx+20, ry+70, rw-190\", \"bx, by, maxw = rx+20, ry+70, rw-240\")\np.write_text(s)\nPY\npython3 work/gen_svg_fpga.py\ninkscape docs/schemas/fpga-couts.svg --export-type … [186 caractères tronqués]`

  ```
écrit docs/schemas/fpga-strategies.svg docs/schemas/fpga-couts.svg
  schémas · 474 document(s) · 69 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  ```

- **job_output** `{"job_id": "bash-89", "timeout_ms": 1000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "tail -6 work/listes/nuit-24-11.log; echo '---'; date; ls reports/*.json | wc -l", "description": "Check night run progress"}`

  ```
train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6820 · 0 s
    pas   625 · bpb 3.5149 · 37 s
    pas   625 · bpb 3.5755 · 40 s
    pas  1250 · bpb 2.8884 · 74 s
---
mar 24 nov 2026 19:40:01 EST
1212
  ```

### 🤖 Assistant

⏵ Ajout de la nuance décisive : le fit dépend de la fenêtre 256, qui change la fonction

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\ns=s.replace(\"(mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K. Mais **84 % de\",\n            \"(mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de … [1889 caractères tronqués]`

  ```
11:le KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de contrôle fait déborder (104 %).
62:(8 experts, top-2, k-WTA 0,25, support 10 %), 3 têtes précoces (blocs 1, 3, 5), pensée à 2 pas,
172:`thought_steps` 2, têtes précoces aux blocs 1, 3, 5. Répartition par catégorie :
225:| quantifié 3,61 Mo, fenêtre 256 | 3,61 | 0,69 | 0,10 | 4,40 | **90 %** | oui, tendu |
228:| quantifié 4,20 Mo, fenêtre 256 | 4,20 | 0,69 | 0,10 | 4,99 | **102 %** | non |
240:| QK/AV | 1,376 M MAC | fenêtre 256 → 0,688 M | M0/M1 : variante `court` |
245:| KV | int8, 0,69 Mo (fenêtre 256) | int4 → 0,35 Mo | M1 |
301:M20K (fenêtre 256, 0,69 Mo) ou en DDR3 (fenêtre 512, 1,38 Mo/token).
319:(fenêtre 256), DSP pour les projections et QK/AV, LUT/événements pour le FFN, ALU pour les
334:| têtes précoces (3 × 256 × 224) | **optionnelles** : seulement si l'early exit est mesuré | 0,69 Mo f32 ou 0,17 Mo int8 |
335:| KV fenêtre 256, int8 | M20K | 0,69 Mo |
497:Le graphe a trois têtes précoces (blocs 1, 3, 5). Le matériel peut sauter des blocs : un mux,
  ```

- **bash** `{"command": "sed -n '7,20p' docs/implantation/strategies-fpga.md; echo '---'; sed -n '336,346p' docs/implantation/strategies-fpga.md; echo '---'; sed -n '565,575p' docs/implantation/strategies-fpga.md", "description": "Check edited summary, profile note and M1"}`

  ```
>
> **Résumé —** Le modèle natif de 11 M change le régime du FPGA : **1,68 M d'événements par
> token** au lieu de **352,8 M** pour le 0,5 B Q8, et un fichier quantifié de **3,61 Mo**
> (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K — à condition de ramener
le KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de contrôle fait déborder (104 %).
Mais **84 % de
> l'arithmétique est l'attention** (projections 1,20 M + QK/AV 1,38 M), pas le FFN creux
> (**5,7 %**, 0,17 M) : la bonne implantation n'est pas un moteur d'événements homogène, c'est
> une **pipeline hétérogène par bloc** — DSP pour l'attention, LUT/événements pour le FFN,
> ALU et séquenceur pour le reste. Six stratégies, une recommandation par régime, et **une seule
> mesure à faire avant le RTL** : le fit du conteneur d'inférence (M1).
>
> **Chargement :** note de conception ; **ne pas charger par défaut**. Lire le résumé, puis § 4
> et § 8.
---
| accumulateurs + contrôle | M20K | 0,15 Mo |
| **total sur puce** | | **4,09 Mo (83 % M20K)** |

Les têtes locales `local_heads.0..5` sont calculées par le `forward` d'entraînement mais
n'alimentent ni `logits` ni `rsn` ; ce sont des **sorties mortes
… [1911 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\ns=s.replace(\"\"\"> (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K — à condition de ramener\nle KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de … [479 caractères tronqués]`

  ```
>
> **Résumé —** Le modèle natif de 11 M change le régime du FPGA : **1,68 M d'événements par
> token** au lieu de **352,8 M** pour le 0,5 B Q8, et un fichier quantifié de **3,61 Mo**
> (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K — à condition de ramener
> le KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de contrôle fait déborder (104 %).
> Mais **84 % de l'arithmétique est l'attention** (projections 1,20 M + QK/AV 1,38 M), pas le FFN creux
> (**5,7 %**, 0,17 M) : la bonne implantation n'est pas un moteur d'événements homogène, c'est
> une **pipeline hétérogène par bloc** — DSP pour l'attention, LUT/événements pour le FFN,
> ALU et séquenceur pour le reste. Six stratégies, une recommandation par régime, et **une seule
> mesure à faire avant le RTL** : le fit du conteneur d'inférence (M1).
>
> **Chargement :** note de conception ; **ne pas charger par défaut**. Lire le résumé, puis § 4
  ```

- **job_output** `{"job_id": "bash-89", "timeout_ms": 1000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "tail -4 work/listes/nuit-24-11.log; date; ls reports/*.json | wc -l", "description": "Check night run and JSON count"}`

  ```
pas  1250 · bpb 3.1273 · 79 s
    pas  1875 · bpb 2.6491 · 111 s
    pas  1875 · bpb 2.6788 · 119 s
    pas  2500 · bpb 2.5219 · 148 s
mar 24 nov 2026 19:40:55 EST
1212
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\ns=s.replace(\"Le PE actuel prouve déjà qu'un poids ternaire ne coûte **pas de DSP** et **pas de\\nfréquence** (176 ALM, 0 DSP, 112,5 MHz).\",\n            \"Le PE actuel (int8, **1 … [307 caractères tronqués]`

  ```
415:bit-serial, plus de cycles par poids mais moins de logique. Le PE actuel (int8, **176 ALM, 0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas
  ```

- **bash** `{"command": "sed -n '410,422p' docs/implantation/strategies-fpga.md", "description": "Check ternary paragraph"}`

  ```
**Composition** : poids 1–2 bits, PE à découpage temporel (bit-serial) ou XNOR-popcount,
accumulation entière, une ou plusieurs cartes.

**Chiffres** : 2–4× plus de poids par M20K ; en XNOR-popcount, plusieurs poids par cycle ; en
bit-serial, plus de cycles par poids mais moins de logique. Le PE actuel (int8, **176 ALM, 0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas
besoin de DSP ni de fréquence ; le ternaire est un cas plus simple, **non synthétisé seul**. La qualité est le prix : sur le natif 11 M, le support
10 % en ternaire coûte **+0,43 bpb** contre int8 (2,5246 contre 2,3186), et le dense ternaire
est à 2,8282. **Le ternaire n'est pas gratuit ; il doit être entraîné**, pas appliqué après
coup.

**Quand elle gagne** : un modèle natif **entraîné ternaire** (la niche du format), l'énergie,
la densité. **Contrôle négatif** : un modèle ternaire après coup doit être **refusé** comme
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/implantation/strategies-fpga.md')\ns=p.read_text()\ns=s.replace(\"bit-serial, plus de cycles par poids mais moins de logique. Le PE actuel (int8, **176 ALM, 0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas\\nbesoin de D … [634 caractères tronqués]`

  ```
**Chiffres** : 2–4× plus de poids par M20K ; en XNOR-popcount, plusieurs poids par cycle ; en
bit-serial, plus de cycles par poids mais moins de logique. Le PE actuel (int8, **176 ALM,
0 DSP, 112,5 MHz**) montre que l'arithmétique entière n'a pas besoin de DSP ni de fréquence ;
le ternaire est un cas plus simple, **non synthétisé seul**. La qualité est le prix : sur le
natif 11 M, le support 10 % en ternaire coûte **+0,43 bpb** contre int8 (2,5246 contre 2,3186), et le dense ternaire
est à 2,8282. **Le ternaire n'est pas gratuit ; il doit être entraîné**, pas appliqué après
coup.
  ```

- **job_output** `{"job_id": "bash-89", "timeout_ms": 1000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "tail -5 work/listes/nuit-24-11.log; date; ls reports/*.json | wc -l; ps -eo pid,etime,cmd | grep bench_listes | grep -v grep | wc -l", "description": "Check night run progress again"}`

  ```
pas  2500 · bpb 2.5219 · 148 s
    bpb 2.5818 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  uniforme d=0.1 graine=2
    pas     1 · bpb 7.7814 · 0 s
    pas  2500 · bpb 2.4666 · 159 s
mar 24 nov 2026 19:41:26 EST
1212
2
  ```

- **bash** `{"command": "cat .git/hooks/pre-commit", "description": "Inspect pre-commit hook checks"}`

  ```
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
# Le journal du jour, par thème (sources : git + journal/sessions). L'index README est
… [234 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-89", "timeout_ms": 300000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date; tail -6 work/listes/nuit-24-11.log; ls reports/*.json | wc -l; ps -eo pid,etime,cmd | grep bench_listes | grep -v grep | wc -l", "description": "Check night run status after wait"}`

  ```
mar 24 nov 2026 19:46:50 EST
    pas  1875 · bpb 2.8208 · 119 s
[24/11 19:46:34] FIN   listes-nuit-11m-uniforme-5e4
[24/11 19:46:34] DEBUT listes-nuit-34m-uniforme-5e4 (uniforme lr=5e-4 384×6×8×512 pas=2500 gr=1 2 3) GPU 1
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  uniforme d=0.1 graine=1
    pas     1 · bpb 7.4328 · 1 s
1213
2
  ```

- **job_kill** `{"job_id": "bash-89", "reason": "Le run de nuit continue sur le 34 M ; le compteur est figé au moment du commit"}`

  ```
requested cancellation of job bash-89
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"| fichiers / JSON de résultats | **852** / **1211** |\", \"| fichiers / JSON de résultats | **852** / **1213** |\")\np.write_text(s)\nPY\npython3 tools/revue_documentation.py 2> … [146 caractères tronqués]`

  ```
revue de documentation · 852 fiche(s) · 1213 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
---
  T0 max : 3996 mots (budget 4 000)
  ```

### 🤖 Assistant

⏵ Commit de l'étude, des schémas et de la mise à jour d'état

- **bash** `{"command": "git add docs/implantation/strategies-fpga.md docs/schemas/fpga-strategies.svg docs/schemas/fpga-couts.svg docs/pilotage/backlog/A5.4-fpga.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md\ngit status --short | head -20\ngit commit -m \"ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'AT … [226 caractères tronqués]`

  ```
A  docs/implantation/strategies-fpga.md
M  docs/pilotage/backlog/A5.4-fpga.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/roadmap.md
A  docs/schemas/fpga-couts.svg
A  docs/schemas/fpga-strategies.svg
 M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md
?? journal/sessions/4586c3b7-b963-4483-8177-54150a075c38/
?? reports/listes-nuit-11m-libre-1e3.json
?? reports/listes-nuit-11m-uniforme-1e3.json
?? reports/listes-nuit-11m-uniforme-5e4.json
[still running after 60000ms; moved to background job bash-104]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-104", "timeout_ms": 180000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 ed902a66] ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1 AVANT LE RTL
 21 files changed, 3967 insertions(+), 31 deletions(-)
 create mode 100644 docs/implantation/strategies-fpga.md
 create mode 100644 docs/schemas/fpga-couts.svg
 create mode 100644 docs/schemas/fpga-strategies.svg
 create mode 100644 journal/sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md
 create mode 100644 journal/sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "git log -1 --format='%h %ad %s' --date=iso; echo '---'; git status --short | head -20; echo '---'; ls reports/*.json | wc -l; date", "description": "Verify commit and remaining working tree"}`

  ```
ed902a66 2026-11-24 19:47:09 -0500 ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1 AVANT LE RTL
---
?? reports/listes-nuit-11m-libre-1e3.json
?? reports/listes-nuit-11m-libre-5e4.json
?? reports/listes-nuit-11m-uniforme-1e3.json
?? reports/listes-nuit-11m-uniforme-5e4.json
---
1214
mar 24 nov 2026 19:50:01 EST
  ```

### 🤖 Assistant

⏵ Mise à jour du compteur JSON (run de nuit concurrent) pour laisser l'état cohérent

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, subprocess\nn=len(list(pathlib.Path('reports').glob('*.json')))\np=pathlib.Path('docs/pilotage/en-cours.md')\ns=p.read_text()\nimport re\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*852\\*\\* / \\*\\*\\d+\\*\\* \\|\", f\"| fichiers / JSON de  … [328 caractères tronqués]`

  ```
JSON 1214
  revue de documentation · 852 fiche(s) · 1214 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-106]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-106", "timeout_ms": 120000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 9537f909] ÉTAT — LE RUN DE NUIT A ÉCRIT UN JSON DE PLUS ; LE COMPTEUR SUIT LE DISQUE
 8 files changed, 98 insertions(+), 12 deletions(-)
 create mode 100644 journal/2026-11-24/attention.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "git log -2 --format='%h %ad %s' --date=iso; echo '---'; git status --short | head -15; echo '---'; ls reports/*.json | wc -l; date; tail -3 work/listes/nuit-24-11.log", "description": "Check final git state and night run"}`

  ```
9537f909 2026-11-24 19:50:35 -0500 ÉTAT — LE RUN DE NUIT A ÉCRIT UN JSON DE PLUS ; LE COMPTEUR SUIT LE DISQUE
ed902a66 2026-11-24 19:47:09 -0500 ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1 AVANT LE RTL
---
?? reports/listes-nuit-11m-libre-1e3.json
?? reports/listes-nuit-11m-libre-5e4.json
?? reports/listes-nuit-11m-uniforme-1e3.json
?? reports/listes-nuit-11m-uniforme-5e4.json
---
1214
mar 24 nov 2026 19:53:20 EST
    pas   625 · bpb 2.8457 · 198 s
    pas   625 · bpb 3.1882 · 216 s
    pas  1250 · bpb 2.4384 · 395 s
  ```

- **bash** `{"command": "set -e\npython3 tools/revue_documentation.py >/tmp/revue.out 2>&1; tail -2 /tmp/revue.out\npython3 tools/verifier_schemas.py >/tmp/schemas.out 2>&1; tail -2 /tmp/schemas.out\nbash tools/porte-tableaux.sh >/tmp/tableaux.out 2>&1; tail -3 /tmp/tableaux.out\npython3 tools/verifie_en_cours. … [271 caractères tronqués]`

  ```
revue de documentation · 852 fiche(s) · 1214 JSON · 134 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  ✅ 2011 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5382 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-24)
  en-cours · 1596 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
--- budget T0 ---
  T0 max : 3996 mots (budget 4 000)
--- commit étude ---
ed902a66 ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1 AVANT LE RTL
 docs/implantation/strategies-fpga.md               |  635 +++++
 docs/pilotage/backlog/A5.4-fpga.md                 |   24 +-
 docs/pilotage/en-cours.md                          |    8 +-
 docs/pil
… [484 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Étude FPGA terminée, commitée et vérifiée

L'étude est dans **[`docs/implantation/strategies-fpga.md`](../docs/implantation/strategies-fpga.md)**, avec deux schémas : [`fpga-strategies.svg`](../docs/schemas/fpga-strategies.svg) et [`fpga-couts.svg`](../docs/schemas/fpga-couts.svg). Commit : `ed902a66` (état synchronisé par `9537f909`).

## Le résultat qui change la question

Le natif 11,8 M n'est **pas** le 0,5 B :

| | 0,5 B Q8 | natif 11,8 M |
|---|---:|---:|
| événements/token | **352,8 M** (mesuré) | **1,68 M** (calculé) |
| octets de listes/token | ~0,7 Go | **3,36 Mo** |
| tok/s, une carte, limite DDR3 | 13,7 (projeté) | **2,0 k** (calculé) |
| poids quantifiés | ~0,5 Go | **3,61 Mo** (mesuré, variante 11,3 M) |

Mais le point contre-intuitif : **le natif 11 M est dominé par l'attention**, pas par le FFN creux.

- **84,4 %** de l'arithmétique : projections d'attention 1,20 M + QK/AV 1,38 M ;
- **5,7 %** seulement pour le FFN creux (0,17 M), malgré ses 9,3 M de paramètres ;
- **42 %** des octets du DRVM sont l'attention, **15 %** le FFN ; les positions pèsent **16 %** du fichier mais **0,01 %** des événements.

Un moteur d'événements homogène optimise donc la mauvaise moitié du problème. La bonne implantation est **hétérogène par bloc** : DSP pour l'attention, LUT/événements pour le FFN, ALU et séquenceur pour les normes, le k-WTA, les routes et les sorties précoces.

## Les six stratégies

| stratégie | 11,8 M (projeté) | verdict |
|---|---:|---|
| **S1 — flux DDR3** | 1,5–2,5 k tok/s | bring-up, secours, modèles > 12 M ; briques déjà vérifiées |
| **S2 — résident M20K homogène** | 6–20 k tok/s | bon si le FFN domine ; plafonné par QK/AV dynamique |
| **S3 — hétérogène par bloc** | **10–40 k tok/s** | **le meilleur fit pour `drave-n0`** ; DSP + événements + ALU |
| **S4 — pipeline 4 cartes** | 30–80 k tok/s (4×) | capacité et démonstration du réparti ; ring à apprivoiser |
| **S5 — répliques 4 cartes** | 40–80 k tok/s (4×) | service ; le modèle doit tenir sur une carte |
| **S6 — bit-sériel / ternaire** | 2–4× densité | seulement avec un modèle **entraîné** ternaire |
| **S0 — GPU (contrôle)** | 30–100 k tok/s | reste devant en débit dense ; le FPGA ne gagne pas là |

La recommandation : **S3** si le fit passe, sinon **S4-2/S4-4** (capacité, 34 M+) ou **S1** (une carte, DDR3). **S5** pour le service. Le GPU reste le contrôle négatif : si la seule métrique est le tok/s dense, il gagne.

## Le fit est conditionnel — et c'est la première mesure

Le profil d'inférence proposé (têtes locales mortes retirées, positions en DDR3, fenêtre 256, KV int8) tient en **4,09 Mo, soit 83 % des 4,91 Mo de M20K** : poids 3,25 Mo + KV 0,69 Mo + contrôle 0,15 Mo. Mais :

- avec la **fenêtre 512** du point de contrôle, le KV fait 1,38 Mo et le total **5,09 Mo (104 %)** : ça ne tient pas ;
- le point **3,61 Mo** est mesuré sur la variante **11,3 M à 6 000 pas, seq 256** ; le point **11,8 M/512 quantifié n'existe pas encore** ;
- la fenêtre 256 est un **changement de fonction**, pas une compression : sa qualité doit être mesurée (M1b), pas supposée.

D'où le plan : **M0** (compter les événements sur le vrai modèle, 1 j CPU), **M1** (exporter le profil d'inférence, mesurer les octets et la bpb, 1 j CPU), **M2/M3** (simulateur de tuiles, synthèse 64 tuiles), puis **M4** (P0/P2 du rig), **M5** (un token sur carte), **M6** (4 cartes). **Aucune ligne de RTL avant M1.**

## Ce que ça change pour le rig

P1 reste tranché : le GPU gagne le débit dense, le ring n'est pas justifié pour le 0,5 B. La nouvelle justification des 4 cartes est la **capacité** (34 M+ quantifié, blocs répartis) et le **service**, pas la vitesse brute. Le ring ne portera que **448 o/token** d'activations, pas les poids : son risque est le bring-up, pas la bande passante.

## Vérifications

- revue de documentation, schémas SVG, tableaux, `en-cours` : **verts** ;
- budget T0 : **3 996 / 4 000 mots** ;
- violations préexistantes de `taille_documents.py` (README, roadmap, références) inchangées ;
- un run de nuit concurrent (`listes-nuit-11m/34m`) écrit encore des JSON : le compteur d'état a été synchronisé à **1 214** au moment du commit, il peut avancer sous ce run.

