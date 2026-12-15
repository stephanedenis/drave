# Session DSH — relecture

- identifiant : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-14 17:27:34
- agent : standard


## Tour 1

### 👤 Utilisateur

avance sur les travaux ne nécessitant pas de FPGA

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

⏵ Lecture de l'état courant et de la roadmap

- **bash** `{"command": "git status --short | head -50; echo \"---\"; git log --oneline -5", "description": "Check git status and recent commits"}`

  ```
M journal/sessions/MANIFEST.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md
 m tools/structures
---
14749a2a4 journal — régénération après les essais A5.4
b44dce54e A5.4 — troisième retest : 1-3.1 débloquée, les 3 cartes joignables saines (0xA5A501E6), lien down (carrier 0)
2e36b2469 A5.4 — deuxième retest : 3/4 USB, 1-3.3 oscillante (FPGA 0xFFFFFFFF), 1-3.2 port 2 ; la voie optique éteinte suit le câblage
f69481f31 A5.4 — retest des 4 USB : 3/4 (1-3.2 câble/port hub), 1-3.3/1-3.4 saines, 1-3.1 TX arrêté ; NIC 4/4 avant, 2-3/4 après, lien down
2384166c6 A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 %
  ```

- **read** `{"file_path": "docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "docs/pilotage/roadmap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-14, 13 h 50 HNE (nuit close : Listes et Mémoire & pont **closes** ; A6.2 **clos** ; passe **96/98** ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 066 f. / 1 550 JSON**)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: >
9: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
10: > rendent un **diff** (voir [continuité](../methode/continuite.md)).
11: 
12: ## Sessions en cours
13: 
14: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17: > le ho
… [12717 caractères tronqués]
  ```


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
… [46376 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des sessions actives et du contexte récent

- **bash** `{"command": "python3 tools/sessions.py --status 2>&1 | head -80; echo \"---\"; ls journal/ | tail -10; echo \"---\"; ls journal/2026-12-14/ 2>/dev/null | head -30", "description": "Check active sessions and recent journal"}`

  ```
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 56586 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 62453 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
    0b69f616-5c75-4c34 · terminé  · 64527 min · R0.4, R0.5, R13, R4.1–R4.3, en-cours, roadmap, backlog
      → clôture reprise par la session `22e518ee` — commit, archives, état.
    1e7ef596-93e6-45f1 · terminé  · 57093 min · docs/pilotage/` (en-cours, roadmap, chantiers, plan-travail, références), journal/` (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, tools/sessions.py, tools/ressources.py, tools/index_reports.py, tools/surveille_sessions.py, l'index git.
      → aucune — session close ; la passe du 04/11 est livrée et les runs N2 sont portés par `0733c5bb` et `N2-GPU`.
    1fb7c4cb-e22a-
… [3825 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo \"---\"; git diff --stat | tail -20; echo \"---\"; git branch -vv | head -5", "description": "Inspect working tree and branch state"}`

  ```
M journal/sessions/MANIFEST.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md
 m tools/structures
---
 journal/sessions/MANIFEST.md                       |  2 +-
 .../c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md | 55 ++++++++++++++++++++++
 .../rapport.md                                     | 35 +++++++++++++-
 tools/structures                                   |  0
 4 files changed, 89 insertions(+), 3 deletions(-)
---
  backup/pre-scrub-20261101-133055 5d5c1ee93 DONNÉES — LES DIX LANGUES SONT LÀ : 21,6 M ARTICLES, 31,4 G CARACTÈRES, 38,8 GO, 0 FUITE
  master                           f80a173b4 [origin/master] Dernier lot du 01/12 — les 9 grammaticalité du banc de nuit et la courbe PPL wikitext2 (16), les sessions des sous-agents (palier 1, porte, OCR) ; état à 899 fiches / 1 370 JSON
  s/close                          1d2cd6af4 ÉTAT — HEURE 16 H 33 ; B13 165/165 (CANDIDATS VERBES), D RESTAURÉ 62, 2 048 À 3 950 PAS
* s/v7                             14749a2a4 [origin/s/v7: ahead 236] journal — régénération après les essais A5.4
  ```

### 🤖 Assistant

⏵ Examen de la session récente et du journal du jour

- **bash** `{"command": "ls journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/; echo \"---\"; cat journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md | tail -70; echo \"---RAPPORT---\"; tail -50 journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md", "description": "Inspect modified s … [14 caractères tronqués]`

  ```
digest.md
rapport.md
session.v4.jsonl.zstd
---
 journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md | 2 +-
 tools/structures                                                 | 0
 9 files changed, 13 insertions(+), 11 deletions(-)
---
 journal/2026-12-14/README.md                                     | 7 ++++---
 journal/2026-12-14/distribue.md                                  | 5 +++--
 journal/2026-12-14/mesures.md                                    | 2 +-
 journal/2026-12-14/modele.md                                     | 2 +-
 journal/2026-12-14/moteur.md                                     | 2 +-
 journal/2026-12-14/portes.md                                     | 2 +-
 journal/README.md          
… [169 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git commit -m \"journal — régénération après les essais A5.4\" 2>&1 | tail -4; echo ---; git status --short | head; git log --oneline -3", "description": "Commit regenerated journal files"}`

  ```
[still running after 60000ms; moved to background job bash-382]
The command keeps running in the background. You will be notified when it finishes; read newer output w
… [8976 caractères tronqués]
  ```

- **bash** `{"command": "cat journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/plan.md 2>/dev/null | head -60; echo \"---\"; tail -30 journal/sessions/MANIFEST.md; echo \"---\"; git diff journal/sessions/MANIFEST.md", "description": "Read session plan and manifest diff"}`

  ```
---
| `session-` | 2026-11-16 03:01 | 0.7 Mo | 162 Ko | 1 | 128 | 173 | 6 | 0 |
| `session-` | 2026-11-07 10:46 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |
| `session-` | 2026-11-16 01:31 | 1.0 Mo | 229 Ko | 1 | 189 | 214 | 0 | 0 |
| `session-` | 2026-11-16 05:21 | 0.7 Mo | 145 Ko | 1 | 149 | 162 | 1 | 0 |
| `session-` | 2026-11-16 03:27 | 0.9 Mo | 201 Ko | 1 | 190 | 244 | 5 | 0 |
| `session-` | 2026-11-15 09:44 | 0.7 Mo | 140 Ko | 1 | 141 | 156 | 1 | 0 |
| `session-` | 2026-11-14 00:41 | 0.6 Mo | 138 Ko | 1 | 99 | 126 | 0 | 0 |
| `session-` | 2026-11-15 11:05 | 1.1 Mo | 226 Ko | 1 | 186 | 230 | 1 | 0 |
| `session-` | 2026-11-14 05:43 | 0.7 Mo | 147 Ko | 1 | 121 | 138 | 1 | 0 |
| `session-` | 2026-11-15 12:40 | 0.7 Mo | 113 Ko | 1 | 97 | 102 | 0 | 0 |
| `session-` | 2026-11-15 22:35 | 1.0 Mo | 179 Ko | 1 | 148 | 177 | 1 | 0 |
| `session-` | 2026-11-15 23:43 | 1.0 Mo | 248 Ko | 1 | 257 | 287 | 2 | 0 |
| `session-` | 2026-11-23 11:34 | 0.0 Mo | 13 Ko | 1 | 6 | 1 | 0 | 0 |
| `session-` | 2026-11-14 03:46 | 0.7 Mo | 134 Ko | 1 | 81 | 114 | 1 | 0 |
| `session-` | 2026-11-14 03:18 | 0.7 Mo | 162 Ko | 1 | 131 | 155 | 2 | 0 |
| `session-` | 2026-11-15 02:15 | 0.7 Mo | 160 Ko | 1 | 92 | 156 | 3 
… [1834 caractères tronqués]
  ```

- **bash** `{"command": "for f in journal/2026-12-14/*.md; do echo \"=== $f ===\"; head -40 \"$f\"; done", "description": "Read today's journal entries"}`

  ```
=== journal/2026-12-14/distribue.md ===
# 2026-12-14 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (6)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:22 | `4fddf1822` | A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:30 | `27ccfb438` | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:38 | `53e548c25` | Roadmap — A6.2 clos pour le matériel actuel : chrono, compteur, frontières et trace v3 mesurés ; HC nommé | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:43 | `b648a89da` | A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL | `en-cours.md`, `roadmap.md`, `README.md` (+8) |
| 13:39 | `f69481f31
… [10471 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Choix du chantier non-FPGA et vérification des ressources

- **bash** `{"command": "date; echo \"---\"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv 2>&1 | head; echo \"---\"; ps aux | grep -E \"drave|llama|python3.*train|kd2|rope\" | grep -v grep | head -20", "description": "Check time, GPU and running jobs"}`

  ```
lun 14 déc 2026 17:28:12 EST
---
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 1434 MiB, 16384 MiB, 10 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %
---
stephane 1408621  0.2  0.0   7692  4148 ?        Ss   17:27   0:00 bash -c set -euo pipefail umask 077 STAGE=/home/stephane/Data13TB/stephane/backup-staging/dsh-home-2026-12-14 if [ -e "$STAGE" ]; then echo "STAGE already exists: $STAGE"; exit 1; fi mkdir -p "$STAGE" echo "=== rsync ~/.dsh -> $STAGE (exclude backups) ===" rsync -a --exclude='/backups/' /home/stephane/.dsh/ "$STAGE/" du -sh "$STAGE" echo "=== sauve-drave.sh ===" /home/stephane/Data13TB/stephane/backups/sauve-drave.sh "$STAGE" dsh-home 2026-12-14 echo "=== done ==="
stephane 1408769  0.0  0.0   7692  4152 ?        S    17:27   0:00 /bin/bash /home/stephane/Data13TB/stephane/backups/sauve-drave.sh /home/stephane/Data13TB/stephane/backup-staging/dsh-home-2026-12-14 dsh-home 2026-12-14
  ```

- **bash** `{"command": "sed -n '1,200p' docs/pilotage/backlog/dependances.md", "description": "Read dependency graph"}`

  ```
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> quatre chantiers (A, B, N, R), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-11-25.** 37 fiches, 1 ligne ouverte **sans fiche**, 43 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrai
… [13136 caractères tronqués]
  ```

- **bash** `{"command": "head -120 docs/pilotage/backlog/index.md", "description": "Read backlog index"}`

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
… [6729 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/sessions.py --status 2>&1 | grep -E \"en cours|en pause|actif\" | head -10; echo \"---\"; cat docs/methode/continuite.md | head -120", "description": "Check active sessions and continuity rules"}`

  ```
→ **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    a9775987-49a7-4c03 · en pause · 29313 min · tools/cout_api.py, reports/rapport-cout-deux-usages.md, reports/cout-api.json, docs/pilotage/plans-tarif.md, AGENTS.md` (règle 12), docs/methode/ressources.md, docs/pilotage/en-cours.md`.
---
# Continuité — cycles longs, sous-agents, état unique

> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni
> résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
>
> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
> porte sa **prochaine action**, et que la roadmap est à jour — jamais « le temps est écoulé ».

## 1. Les cycles DSH

| réglage | valeur | pourquoi |
|---|---|---|
| `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif |
| goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
| reprise | `update_goal resume` | on reprend le **
… [5203 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fiche N2 et de la porte propre

- **bash** `{"command": "cat docs/pilotage/backlog/N2-distillation.md; echo \"=== N4 ===\"; cat docs/pilotage/backlog/N4-usage-sft.md", "description": "Read N2 and N4 backlog fiches"}`

  ```
# N2 — Distillation native (50 000 séquences)

> **Statut** : en cours · **Priorité** : P1 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N2 · **Fiches de résultat** : `rapport-n2-200k`, `rapport-n2-r11`, `rapport-n2-fenetre`, `rapport-n2-production-fenetre`, `rapport-n2-distillation-native`
> **Résumé** : Faire tenir le natif sans professeur, sur 50 000 séquences, avec la porte < 2,5 de PPL.
> **Glossaire** : [distillation](../../theorie/glossaire/entrees/distillation.md) · [professeur / élève](../../theorie/glossaire/entrees/professeur-eleve.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [BPE](../../theorie/glossaire/entrees/bpe.md).

## Le besoin

Le student plafonne à 2,708 et la porte < 2,5 n'est pas atteinte. Les 130–256 de contexte sont négatifs ; il faut décider si le levier est la donnée, la capacité ou la hiérarchie.

La **hiérarchie** (l'état de section) a été **écartée** : R11 ne la retient pas. Le levier mesuré le **03/11** est la **fenêtre entraînée** (RoPE) — 1 024 est la recette de production.

## L'état

Le budget est mesuré (N2.d) : 2,9355 → 2,8527, mais **sur un jeu contaminé à 32,8 %**. N2.h a
refait le mètre : corpus dédu
… [3724 caractères tronqués]
  ```

- **bash** `{"command": "ls -lt reports/ | head -40; echo \"---\"; grep -rl \"porte propre\" reports/*.md docs | head -20", "description": "List recent reports and search porte propre"}`

  ```
total 43100
-rw-r--r--. 1 stephane stephane  148400 14 déc 15:05 INDEX.md
-rw-------. 1 stephane stephane    7181 14 déc 15:05 rapport-usb-4-liens.md
-rw-r--r--. 1 stephane stephane    6761 14 déc 15:05 usb-4-liens.json
-rw-------. 1 stephane stephane   15337 14 déc 10:30 rapport-chrono-couches.md
-rw-r--r--. 1 stephane stephane   77447 14 déc 10:30 chrono-couches.json
-rw-r--r--. 1 stephane stephane    4577 14 déc 04:47 placement-lot.json
-rw-------. 1 stephane stephane    8307 14 déc 02:48 rapport-frontiere-coupe.md
-rw-r--r--. 1 stephane stephane    6960 14 déc 02:48 frontiere-coupe.json
-rw-------. 1 stephane stephane    7554 14 déc 02:47 rapport-placement-lot.md
-rw-------. 1 stephane stephane    6070 14 déc 02:29 rapport-trace-v3.md
-rw-r--r--. 1 stephane stephane    3351 14 déc 02:29 trace-v3.json
-rw-------. 1 stephane stephane    7036 14 déc 00:17 rapport-compteur-experts.md
-rw-r--r--. 1 stephane stephane    4282 14 déc 00:16 compteur-experts.json
-rw-r--r--. 1 stephane stephane    1613 13 déc 17:42 rapport-connecteurs-carte.md
-rw-r--r--. 1 stephane stephane    1258 13 déc 17:42 connecteurs-carte.json
-rw-r--r--. 1 stephane stephane    1401 13 déc 12:13 rapport-ring-chan
… [2341 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-*.sh | head -60; echo \"---\"; cat REPRISE.md 2>/dev/null | head -80", "description": "List gates and read REPRISE"}`

  ```
tools/porte-a2.6-experts.sh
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
tools/porte-flux.sh
tools/porte-fusion.sh
tools/porte-gain.sh
tools/porte-greffe.sh
tools/porte-harnais-invariants.sh
tools/porte-homeostasie.sh
tools/porte-horloge.sh
tools/porte-indice.sh
tools/porte-jeux.sh
tools/porte-jumeaux.sh
tools/porte-lecteur.sh
tools/porte-lecture.sh
tools/porte-lexique.sh
tools/porte-m5-brouillon.sh
tools/porte-melange.sh
tools/porte-memoire.sh
tools/porte-miroir-blocs.sh
tools/porte-m
… [5967 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du plan natif et des rapports N2/palier 1

- **bash** `{"command": "cat docs/pilotage/natif-plan.md | head -160", "description": "Read native plan"}`

  ```
# Le plan du natif — de 34 M (collages) à un modèle qui écrit

> **Ce que ce document est.** Le **plan de travail** du modèle natif : les paliers, leur coût, leur
> critère de sortie, l'ordre des chantiers. Il part du diagnostic du 16/11
> ([`rapport-natif-exploitable.md`](../../reports/rapport-natif-exploitable.md)) : le 34 M
> **modélise** (PPL 2,40) mais **ne compose pas** (le banc de génération). Il ne promet pas de
> dates : il nomme les **critères** et les **dépendances**.

## 1. Le diagnostic, en une ligne

**La plomberie est faite** (entraînement, génération, service HTTP/Rust, DRVM, distillation, SFT) ;
**la qualité manque** — et elle se paie en **échelle + données + alignement**, pas en jours.

## 2. Les paliers

| palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
|---|---|---|---|---|---|
| **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |
| **2 — le produit** | **300–600 M** | **10–20 Go** |
… [5469 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-porte-n2.md | head -140; echo \"=== ETAT ===\"; cat reports/rapport-etat-n2.md | head -100", "description": "Read N2 gate and state reports"}`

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
… [14568 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-corpus-epingle.md | head -140; echo \"===\"; grep -rn \"palier 1\" reports/*.md docs/pilotage/*.md | head -30", "description": "Read pinned corpus report and palier 1 references"}`

  ```
# N — le corpus d'entraînement est épinglé

> **Ligne de roadmap** : N (le palier 1, « la donnée d'abord ») · **Date** : 2026-11-18 ·
> **Verdict** : ✅ le corpus de `data/wiki_mix/propre` est **épinglé** — sha256 du train, du val et
> de leurs canaux, tailles, lignes, dates, empreinte du manifeste (`fae5bb73…`). Sans cette
> épingle, chaque perplexité est une rumeur : l'alerte du 16/11 a montré que le `ppl_val` 2,40
> annoncé **ne se reproduit pas** avec le `val.txt` actuel (17,3 à 22,6 selon le morceau lu).
>
> **Dispositif** : [`tools/epingle_corpus.py`](../tools/epingle_corpus.py) · le manifeste
> [`corpus-epingle.json`](corpus-epingle.json) · vérification `--verifie` (recalcule et compare).

## L'épingle

| fichier | sha256 | octets | lignes |
|---|---|---:|---:|
| `train.txt` | `0876b6089aaebb5d…` | 1 017 487 092 | 2 480 766 |
| `val.txt` | `fbddef918166f1d6…` | 10 330 112 | 24 498 |
| `train.canal` | `04efed3039f8398e…` | 1 017 487 092 | — (classes par octet) |
| `val.canal` | `f1abc5d1d63c3207…` | 10 330 112 | — |
| **manifeste** | `fae5bb7389c6c0a9…` | — | — |

Date des fichiers : **2026-11-02 12:25:22**. L'empreinte du manifeste est le sha256 du JSON
canonique des fichiers
… [5563 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des prochaines actions non-FPGA (N6.6f, 142 M, B13)

- **bash** `{"command": "grep -rn \"N6.6f\\|N6.6d\\|N6.6\" docs/ journal/2026-12-1* reports/ --include=\"*.md\" | tail -30", "description": "Search N6.6f references"}`

  ```
reports/rapport-bloc-preuve.md:77:   avec les autres mondes n'est pas testée ici — elle est l'objet du banc N6.6.
reports/rapport-bloc-preuve.md:110:- **Ce qui reste** : le banc N6.6 (les trois colonnes ensemble), et un fragment plus large pour dire
reports/rapport-chef-v14.md:94:| **N6.6 — le banc à trois colonnes** | la colonne N n'a pas de chef `v14` | la composition, avec ce qui existe |
reports/rapport-chef-v14-lectures.md:138:| **N6.6 — le banc à trois colonnes** | la colonne N a maintenant une lecture candidate | la composition |
reports/rapport-banc-trois-mondes.md:3:> **Ligne de roadmap** : **N6.6** (les trois mondes) · **Date** : 2026-11-27
reports/rapport-banc-trois-mondes.md:11:> manquante est **N6.6c : la porte du moteur**.
reports/rapport-banc-trois-mondes.md:45:| **le banc N6.6** | ✅ ce document | `banc_trois_mondes.py` |
reports/rapport-banc-trois-mondes.md:49:est invalide, et un banc qui compare la composition aux mondes seuls. C'est **N6.6c**, et c'est une
reports/rapport-banc-trois-mondes.md:117:- **Elle n'est pas exécutée** : la porte du moteur (N6.6c) manque. La règle de Pareto n'est pas
reports/rapport-porte-rsn.md:3:> **Ligne de roadmap** : **N6.6c** (les tro
… [2989 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-palier1-banc.md | head -120; echo \"=== 110k ===\"; head -80 reports/rapport-nuit-palier1-110k.md", "description": "Read palier 1 bench and night reports"}`

  ```
# Le banc du palier 1 — 50 octets sur trois prompts

> **Ligne de roadmap** : N2 (le natif) · **Date** : 2026-12-01 · **Verdict** : ⚠️ **le critère
> n'est pas atteint au sens strict, il est approché.** Le 73 M du palier 1
> (`work/n2ac/mix1024-100m-palier1.drvm`, PPL val 3,0209) écrit du **français local** sur les
> trois prompts ; 2 des 3 sorties **greedy bouclent** avant 50 octets et les 3 échantillonnées
> contiennent une faute (mot inventé, sémantique). Le 34 M de référence
> (`work/n2ac/mix1024-60k.drvm`, PPL val 2,4038) produit du **bruit numérique** sur les 3 : le
> palier 1 le bat nettement, malgré une PPL **pire** — mots pleins V14 sur la génération
> **0,715 / 0,539** contre **0,188 / 0,067**, et **0,000** pour les deux contrôles. La clause
> « répétition ≤ 3 » est satisfaite par **les deux** modèles (max 2) : à 50 octets, elle ne sépare
> pas le français du bruit.

## 1. Ce que les restes de session contenaient — et ne contenaient pas

Les fichiers non committés `reports/banc-generation-q11…q28.json` et
`reports/banc-grammaticalite-q11…q28.json` (32 fichiers, 26–27/11) sont des **checkpoints d'une
autre série** :

| fait | valeur |
|---|---|
| modèle | `work/nuit-26-11/
… [10712 caractères tronqués]
  ```

- **bash** `{"command": "head -100 reports/rapport-150m-nuit.md; echo \"=== q28 ===\"; grep -rln \"q28\" reports/*.md | head; echo \"---\"; ls -lt reports/ | grep -E \"150m|palier|q28|gold|j4\" | head -20", "description": "Read 150m night report and locate q28"}`

  ```
# Le palier 1 : deux 142 M, deux corpus, 110 000 pas — v1 garde la PPL, v2 gagne l'échantillonnage

> **Ligne de roadmap** : N (le palier 1) · **Date** : 18-19/11 · **Verdict** : ✅ mesuré — à **pas
> égal** (110 000 pas, 11 tranches de 10 000, lr 1e-4, même architecture, même val épinglé), le
> corpus **v1** (1,017 Go) converge à **PPL 2,844** et le corpus **v2** (6,90 Go dédupliqué) à
> **3,038** : **v1 est 6,4 % meilleur sur la PPL**, mais **v2 gagne le top-20 final** (0,948 contre
> 0,900) et les deux courbes **plafonnent** après ~60 000 pas.
>
> **Dispositif** : deux chaînes `entrainer_native.py` (GPU 0 = v2, GPU 1 = v1), 11 × 10 000 pas
> chacune (~0,42 s/pas), `--dim 896 --expert-hidden 896` (**141 935 400 paramètres**), AMP, graine 1,
> val **`data/wiki_mix/propre/val.txt`** (épinglé `fbddef91…`) · banc complet
> ([`checkpoint_bench.sh`](../bench/checkpoint_bench.sh), 20 prompts, 128 octets) après chaque
> tranche · données [`courbe-150m.json`](courbe-150m.json) · lr choisie par
> [la sonde](rapport-150m-lr.md).

## La courbe

| tranche | pas | PPL v1 | PPL v2 | top-40 v1 / v2 | top-20 v1 / v2 | précision v1 / v2 |
|---:|---:|---:|---:|---|---|---|
| 1 | 10 000 | 3,5088 | 3,
… [5849 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du goal actif et des scripts N2/N4 disponibles

- **get_goal** `{}`

  ```
{"goal":null}
  ```

- **bash** `{"command": "ls tools/ | grep -E \"natif|n2|n4|sft|rsn|compteur|entrain\" | head -40; echo \"---\"; ls work/ 2>/dev/null | head -40; echo \"---\"; cat reports/rapport-rejeu-des-fenetres.md | head -100", "description": "Locate native training tools and window replay report"}`

  ```
bpb_natif.py
c8_entrainer_tete.py
corpus_natif.py
cycle_entraine.py
distiller_natif.py
ecart_natif_nipada.py
entrainer_moteur.py
entrainer_native.py
entrainer_native_tokens.py
entrainer_section.py
eval_n2_budget.py
eval_n2_propre.py
eval_n2.py
evaluer_sft.py
generer_natif.py
n4_dessin_b.py
nuit-natif-listes.sh
plan_entrainement_bilingue.py
plan_entrainement.py
porte_n2.py
porte-n2.sh
porte-rsn.sh
raisonnement_entrainement.py
rsn_atomes.py
rsn_codec.py
rsn_interface.py
rsn.py
serveur_natif.py
sft_natif.py
xnli_entrainement.py
---
agent-local
atomes_cohortes.py
attente_portes.sh
banc-contenu-run1.log
banc-contenu-run3b.log
banc-contenu-run3c.log
banc-contenu-run3.log
banc-contenu-verif.json
banc-performance
bge-m3-build.log
bge-m3.log
bge-test.log
bilan-nuit-1213.md
chantier
chrono-couches
clean
coalescence
corpus-commun
corpus-wiki-langues.log
corpus-wiki.log
corpus-wiki-reste.log
cout_fpga.py
dedup
dossier-vivant
dr
echantillon-seuil.log
echantillon_seuil.py
entete-references.txt
essai-banc-contenu.json
essai-banc-contenu-llm2.json
essai-banc-contenu-llm.json
etat-final.err
etat-final.json
finaliser_ocr.py
flux-a6.2
fpga-couts.png
fpga-strategies.png
frontiere
gen_svg_fpga.py
hub-n
… [3624 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"prochaine action\\|Prochaine action\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -20; echo \"---\"; sed -n '1,120p' docs/methode/mission.md", "description": "Review mission and next actions"}`

  ```
docs/pilotage/en-cours.md:31:- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**, **routeur**, **préemption**.
docs/pilotage/en-cours.md:90:externes** et la **prochaine action**.
docs/pilotage/en-cours.md:92:| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
docs/pilotage/roadmap.md:6:> contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
docs/pilotage/roadmap.md:19:- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
docs/pilotage/roadmap.md:48:| chantier | ce qu'il couvre | état | prochaine action |
docs/pilotage/roadmap.md:60:[le journal](../../journal/). Ici : l'**état** et la **prochaine action**.
docs/pilotage/roadmap.md:142:| # | chantier | état | prochaine action |
docs/pilotage/roadmap.md:164:| # | chantier | état | prochaine action |
docs/pilotage/roadmap.md:193:| # | chantier | état | prochaine action |
---
# La mission, la stratégie et l'ordre des priorités

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). Il développe **la mission** ; les règles
>
… [4667 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des rapports RSN (N6.6d/e/f) et de la porte-rsn

- **bash** `{"command": "cat reports/rapport-parite-rust.md | head -140; echo \"=== PORTE RSN ===\"; cat reports/rapport-porte-rsn.md | head -140", "description": "Read Rust parity and RSN gate reports"}`

  ```
# La parité Rust de la porte RSN — les trois briques sont bit-exactes

> **Ligne de roadmap** : **N6.6d** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le codec Rust est à parité avec le codec Python : 12/12 cas identiques.** `drave-core`
> est **std-seul** (aucune crate) ; il porte désormais un **SHA-256** (FIPS 180-4, **4/4** vecteurs
> NIST), un **JSON canonique** du corps RSN (clés triées, échappement standard, **identique** à
> `json.dumps` sur un vrai document), et un **grand entier** (le produit de premiers, base 10⁹,
> **identique** à Python sur 11 et **32** chiffres). Le CLI gagne `--sha256` et `--rsn-corps`.
> **Le codec Rust a ses refus de document** : le parseur JSON pur std, les six clés, le format, la
> version, la fuite d'annotation, et le hash/produit recalculés. Sur les **12 cas** de l'autotest du
> codec Python, `drave --rsn-doc` rend **les mêmes codes, 12/12**, code 3. **Il reste l'intégration
> au chemin du moteur** (l'option `--rsn` sur l'inférence, comme `drvm_infere.py`) et la porte
> `porte-rsn` couvrant le Rust.
> **Dispositif** : `cargo build --release` (**~54 s**) ; `cargo test --release rsn` (**4/4**) ;
> `drave --rsn-corps FICHIER [--ca
… [11986 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-composition-sens.md | head -140; echo \"=== PORTE ===\"; cat tools/porte-rsn.sh", "description": "Read composition report and RSN gate script"}`

  ```
# La composition exécutée — un texte traverse les trois mondes

> **Ligne de roadmap** : **N6.6e** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **la composition n'est plus seulement spécifiée : elle s'exécute.** Sur 3 articles
> de la DUDH, le pipeline **M → F → N** produit le corps exact (produit de premiers, hash), les
> degrés et le statut Ł3 (τ_haut = 0,01), et la **porte** valide le document : **8/8 contrôles** —
> tous les documents sont **valides** et **cohérents**, le mélange donne le **même produit** et un
> **hash différent**, la **corruption est refusée** (`RSN_HASH`), et le non-sens a un `inconnu` ≥ 0,9
> et un produit différent.
> **Dispositif** : `tools/compose_sens.py` ; le décomposeur à graphe de Panini (7 542 mots) comme
> instrument de surface ; le corps/annotation de `rsn_atomes.py` ; le codec `rsn_codec.py` (encodeur +
> vérificateur) ; τ_haut **0,01** (calibré, [fiche](rapport-flou-calibration.md)).
> **Contrôles** : mélange (sac/hash/degrés), corruption du document, non-sens, et la cohérence
> interne (atomes du corps ⊆ degrés, produit et hash recalculés, statuts conformes).
> **Ce qui pourrait le rendre faux** : l'instrument est le **décompose
… [9448 caractères tronqués]
  ```

- **bash** `{"command": "ls drave-core/ 2>/dev/null; echo \"---\"; ls drave-core/src 2>/dev/null; echo \"---\"; cat drave-core/Cargo.toml 2>/dev/null; echo \"---\"; git -C drave-core status --short 2>/dev/null | head", "description": "Inspect drave-core crate"}`

  ```
Cargo.lock
Cargo.toml
gpu
README.md
src
target
tests
---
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
rsn.rs
sha256.rs
tokenizer.rs
topologie.rs
trace_globale.rs
---
[package]
name = "drave-core"
version = "0.1.0"
edition = "2021"
description = "Drave — moteur d'exécution par listes d'activation (stream of logs) pour modèles quantifiés"

[[bin]]
name = "drave"
path = "src/main.rs"

[dependencies]
# aucune : std seul, pour rester sans dépendance réseau

[profile.release]
opt-level = 3
lto = true
codegen-units = 1
panic = "abort"
---
 M ../journal/sessions/MANIFEST.md
 M ../journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md
 M ../journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md
 m ../tools/structures
  ```

### 🤖 Assistant

⏵ Inspection des corpus N2 et des checkpoints disponibles

- **bash** `{"command": "ls -lh data/corpus_propre/ 2>/dev/null; echo \"---\"; ls -lh data/wiki_mix/propre/ 2>/dev/null; echo \"---\"; ls -lh data/corpus_wiki_fr_palier1/ 2>/dev/null; echo \"--- work/n2ac ---\"; ls -lh work/n2ac/ 2>/dev/null | head -40; echo \"--- work/nuit-26-11 ---\"; ls -lh work/nuit-26-11/  … [77 caractères tronqués]`

  ```
total 7,2M
-rw-r--r--. 1 stephane stephane 313K 31 oct 22:21 dev.txt
-rw-r--r--. 1 stephane stephane 176K  3 nov 02:03 test.canal
-rw-r--r--. 1 stephane stephane 176K 31 oct 22:20 test.txt
-rw-r--r--. 1 stephane stephane 3,1M  2 nov 23:07 train.canal
-rw-r--r--. 1 stephane stephane 3,1M 31 oct 22:20 train.txt
-rw-r--r--. 1 stephane stephane 176K  2 nov 23:07 val.canal
-rw-r--r--. 1 stephane stephane 176K 31 oct 22:20 val.txt
---
total 2,0G
-rw-r--r--. 1 stephane stephane 971M  2 nov 12:25 train.canal
-rw-r--r--. 1 stephane stephane 971M  2 nov 12:25 train.txt
-rw-r--r--. 1 stephane stephane 9,9M  2 nov 12:25 val.canal
-rw-r--r--. 1 stephane stephane 9,9M  2 nov 12:25 val.txt
---
total 3,6G
-rw-r--r--. 1 stephane stephane  37M 20 nov 09:40 test.txt
-rw-r--r--. 1 stephane stephane 3,5G 20 nov 09:40 train.txt
-rw-r--r--. 1 stephane stephane  73M 20 nov 09:40 val.txt
--- work/n2ac ---
total 11G
-rw-r--r--. 1 stephane stephane 131M  2 nov 17:31 absolu-pos1152.drvm
-rw-r--r--. 1 stephane stephane  22K  2 nov 17:31 absolu-pos1152.log
-rw-r--r--. 1 stephane stephane 131M  2 nov 17:30 absolu-pos1152.pt
-rw-r--r--. 1 stephane stephane  561  2 nov 17:31 absolu-pos1152.pt.json
-rw-------. 1 st
… [3613 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,160p' reports/rapport-n2-porte-propre.md 2>/dev/null || ls reports/ | grep -i \"porte-propre\"", "description": "Read N2 clean gate report"}`

  ```
# N2 — La porte < 2,5 sur le corpus propre, attaquée avec la fenêtre

> **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-11-03 · **Verdict** :
> la porte **< 2,5 n'est pas atteinte** : le meilleur point est **2,7856** en
> validation et **2,8566** en test (fenêtre 512, contexte 1 024) — il manque **0,29**. Mais la
> fenêtre est le **seul bras dont la courbe descend avec la longueur** : à octets égaux (33 Mo),
> la fenêtre 512 fait **2,9726 → 2,8443 → 2,7856** de 128 à 1 024 octets, quand la fenêtre 128
> fait **2,9027 → 3,0464 → 3,1107** : elle gagne à courte longueur, puis elle est **0,33
> derrière** à 1 024.
> Les deux bras battent la chaîne honnête de N2.h (val **3,0904**, test **3,1960**). Et la
> **capacité ne ferme pas la porte** : à fenêtre 512, init aléatoire et 33 Mo vus, 11,47 M donne
> 2,8960 à 1 024 octets, 21,65 M 2,8688, 34,3 M **2,8662** — elle **sature** à 21,65 M et laisse
> encore **0,37**.

## La question

La porte de N2 est **PPL < 2,5 sur le corpus propre**, tenu à l'écart par construction (N2.h :
corpus dédupliqué, split par chunks, **0 % de fuite**). La chaîne honnête y valait **3,0904** avec
la recette à fenêtre 128 ; la porte était à **
… [5489 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"N6.6f\\|N6.6e\\|N6.6d\" -r docs/theorie docs/implantation | head -20; echo \"---\"; sed -n '1,140p' docs/theorie/trois-mondes.md", "description": "Read three-worlds theory doc"}`

  ```
---
# Les trois mondes — neuronal, flou, mathématique — et le contrat qui les compose

> **Ce que cette page est.** La **théorie** du programme qui fait de Drave le **meilleur des trois
> mondes** : le **neuronal** (apprendre, prédire, couvrir l'ouvert), le **flou** (les degrés,
> l'ambiguïté, l'inconnu) et le **mathématique** (l'identité exacte, la preuve, le rejeu). Elle dit
> **ce que chaque monde garantit**, **où il échoue**, et **comment le contrat RSN les compose** sans
> les confondre. Les **mesures** sont dans [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md)
> (l'écart mesuré), [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md) (le corps
> exact à deux identités) et [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md)
> (la sonde cross-lingue des atomes). La **ligne de roadmap** est **N6**.

## 1. La demande, et ce qu'elle exige

La demande est : *Drave doit pouvoir devenir le meilleur des trois mondes, et le modèle natif doit
intégrer les notions de Nipada et les aspects linguistiques et généalogiques de Panini.* Elle a une
conséquence précise : **« le meilleur » ne peut pas être un score uniqu
… [8714 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration des chantiers non-FPGA restants (N6.6f, B13, S/L/D)

- **bash** `{"command": "python3 - <<'PY'\nimport re\ntxt = open('docs/pilotage/roadmap.md').read()\nfor line in txt.splitlines():\n    if line.startswith('| **N6**') or line.startswith('| **B13**') or line.startswith('| **L —') or line.startswith('| **S —') or line.startswith('| **D —'):\n        print(line[:3 … [93 caractères tronqués]`

  ```
| **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types, 56 tests ; **19/19 verdicts `/paragraphes`** (11 acceptés, 8 exclus) ; **migration `/` faite** (324/369 à profondeur) ; **rétro-traduction** 9/9 | les **référents** ; l'alignement de la rétro-traduction |
---
| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309/0,8226/0,8784**, fusion réparée **0,9954** ; **UDHR 418/438** ; **J3.2** Panini 5/21 langues, Glottolog 21/21 ; **J7.1** famille 66,1 %, sœurs 0,619 vs 0,0445 ([fiche](../../reports/rapport-retrieval-familles.md)) | la **pragmatique neuronale** ; le **refus r353** ; la **signature V14** des 21 langues |
---
| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ;
… [3791 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"N6.6f\" . --include=\"*.md\" --include=\"*.py\" --include=\"*.rs\" --include=\"*.sh\" 2>/dev/null | head -20; echo \"---\"; sed -n '1,160p' reports/rapport-banc-trois-mondes.md", "description": "Search N6.6f and read three-worlds bench report"}`

  ```
./reports/rapport-composition-sens.md:65:**moteur DRVM** qui exécute les blocs (N6.6f), mais c'est la chaîne complète **exécutée** et
./reports/rapport-composition-sens.md:78:   n'exécute pas les blocs `identite`/`flou` (N6.6f). La porte `porte-rsn` est dans le moteur ; les
./reports/rapport-composition-sens.md:109:- **Ce qui reste** : le moteur exécute les blocs (N6.6f), et le chef `v14` remplace l'instrument
./journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:34364:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ngrep -rn \"N6.6f\\|porte propre\" docs/pilotage/natif-plan.md docs/theorie/trois-mondes.md reports/*.md 2>/dev/null | head -12\necho \"=== natif-plan ===\"; ls docs/pilotage/natif-plan.md 2>/dev/null && grep -n \"palier 1\\|0,29\\|port … [103 caractères tronqués]`
./journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:34372:reports/rapport-composition-sens.md:65:**moteur DRVM** qui exécute les blocs (N6.6f), mais c'est la chaîne complète **exécutée** et
./journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:34373:reports/rapport-composition-sens.md:78:   n'exécute pas les blocs `identite`/`flou` (N6.6f). La 
… [4453 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/sessions.py --status 2>&1 | grep -B1 -A2 \"c6ec667f\\|en cours\\|en pause\"; echo \"---\"; ls journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/; cat journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/plan.md 2>/dev/null | head -80", "description": "Check session st … [15 caractères tronqués]`

  ```
0733c5bb-f90b-4f58 · terminé  · 56588 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 62455 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
--
      → N2 — la **hiérarchie** (état de section), porte **< 2,5** (meilleur **2,6998**, plateau **2,708**) ; **N5 gelé**.
    a9775987-49a7-4c03 · en pause · 29315 min · tools/cout_api.py, reports/rapport-cout-deux-usages.md, reports/cout-api.json, docs/pilotage/plans-tarif.md, AGENTS.md` (règle 12), docs/methode/ressources.md, docs/pilotage/en-cours.md`.
      → **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**, **routeur**, **préemption**.
    aeafe951-9c3d-4bb5 · terminé  · 57675 min · OCR des 8 `.PDF` du fonds CEGEP, qualification au texte natif, déduplication, manifeste et fiche de résultat.
---
digest.md
rapport.md
se
… [19 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/pilotage/backlog/ | head -50; echo \"---\"; find . -path ./target -prune -o -name \"*B13*\" -print 2>/dev/null | head; find docs -name \"*pensee*\" -o -name \"*pensée*\" | head", "description": "Locate B13 documentation"}`

  ```
A2.6-ordonnanceur.md
A3.2-granularite.md
A3.3-seuil.md
A3.4-colab.md
A5.4-fpga.md
A6.2-moe-local.md
A8.0-portes-ppl.md
A8.3-defaut.md
B10.2bis-decodeur-attention-croisee.md
B10.3-raisonnement-z.md
B11.10-cartes-ambiguites.md
B12.10-pipeline-m1-m4-m8.md
B1.5-prose-scientifique.md
dependances.md
index.md
_modele.md
N0.3b-parite-ppl.md
N2-distillation.md
N3-operations-natives.md
N4-usage-sft.md
R01-graphe-document.md
R02-controleur-lecture.md
R03-banc-lecture-rapide.md
R04-tete-survol.md
R05-tete-balayage.md
R06-tete-relecture.md
R07-routeur-extractif-generatif.md
R11-contexte-hierarchique.md
R12-curriculum-contexte.md
R13-tokenisation-bpe.md
R21-memoire-travail-gist.md
R22-memoire-episodique.md
R31-restitution-sft.md
R32-citations-provenance.md
R41-bloc-tableaux.md
R42-bloc-code.md
R43-bloc-maths.md
R44-encodeur-visuel.md
R51-lecture-croisee.md
R52-multilingue-decodeur.md
---
docs/schemas/pensee-rsn-plurielle.svg
docs/schemas/pensee-arbre.svg
docs/schemas/pensee-cycle.svg
docs/schemas/pensee-portefeuille.svg
docs/schemas/pensee-contrat.svg
docs/schemas/pensee-anytime.svg
docs/schemas/pensee-meta.svg
docs/schemas/pensee-memoire.svg
docs/schemas/pensee-mesure.svg
docs/theorie/synthese/
… [31 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-29 (bash: grep -rn "N6.6f" . --include="*.md" --include="*.py" --include="*.rs" --include="*.sh" 2>/dev/null | head -20; echo "---"; sed -n '1,160p' reports/rapport-banc-trois-mondes.md) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Lecture du résultat du rapport banc-trois-mondes et de l'historique N6.6f

- **job_output** `{"job_id": "bash-29"}`

  ```
---
# Le banc à trois colonnes — les trois mondes mesurés, la composition spécifiée

> **Ligne de roadmap** : **N6.6** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **les trois colonnes existent, et chacune a sa meilleure pièce mesurée** : le
> **neuronal** (PPL **2,40**, **0,87** mot valide, la lecture `mots` **0,0190**), le **flou** (degré
> calibré τ_haut **0,01**, lexique 30 k : couverture **90,4 %**, **p 0,010**), le **mathématique**
> (sac **8/8**, ordre **8/8**, format **12/12** refus, preuve **42/42**). ⚠️ **La composition n'est pas
> encore exécutée** : elle a un **contrat** (RSN v0) et **trois blocs** (identité, flou, preuve), mais
> le moteur ne les exécute pas — le format est un **sidecar**. La règle de Pareto (« aucune régression
> sur N/F/M, un gain là où la composition apporte ») n'est donc **pas encore évaluable**. La pièce
> manquante est **N6.6c : la porte du moteur**.
> **Dispositif** : `tools/banc_trois_mondes.py` lit **11** JSON de résultats déjà committés (génération,
> sonde, lectures, flou, lexique 30 k, RSN, format, preuve, modèle) et les assemble ; il ne mesure rien
> de neuf. Le JSON est [`banc-trois-mondes.json`](banc-trois-mondes.json).
>
… [7129 caractères tronqués]
  ```

- **bash** `{"command": "tail -80 journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md | head -80; echo \"=== plan? ===\"; ls journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/", "description": "Read end of previous session digest"}`

  ```
en-tête ajouté
commit: b25d4f8 tools — FTDI_LOCATION dans les scripts JTAG, patch 2e HIP versionné (preload_me.c, attribution amont), work/ ignoré
=== publication ===
To github.com:stephanedenis/FPGA-Stratix-V.git
 * [new branch]      HEAD -> main
branch 'main' set up to track 'origin/main'.
origin	git@github.com:stephanedenis/FPGA-Stratix-V.git (fetch)
origin	git@github.com:stephanedenis/FPGA-Stratix-V.git (push)
lien rig → URL
rig: 675c529 docs — lien vers FPGA-Stratix-V désormais public
  ```

### 🤖 Assistant

## `FPGA-Stratix-V` est public — et les deux points en attente sont faits

**Nouveau dépôt public :** **https://github.com/stephanedenis/FPGA-Stratix-V** (branche `main`, commit `b25d4f8`).

**Ce qui a été fait avant publication :**
- **`work/` retiré du suivi** et ajouté au `.gitignore` — les logs de compilation (chemins personnels, bruit) ne partent pas. Les `references/`, `output_files/`, `db/`, `*.sof`, `*.jic` restent ignorés ; seuls les `backups/SHA256SUMS` (empreintes des images d'usine) sont publiés.
- **`FTDI_LOCATION` ajouté** à `tools/jtag_scan.sh` et `tools/jtag_program_svf.sh` :
  ```bash
  FTDI_LOCATION=1-3.2 bash tools/jtag_program_svf.sh otma_bringup.svf
  
… [3886 caractères tronqués]
  ```

- **bash** `{"command": "git log --oneline --all --grep=\"N6.6f\" | head; echo \"---\"; git log --oneline -30 | cat", "description": "Search git history for N6.6f commits"}`

  ```
6697b9063 roadmap + en-cours — N6.3a/b sont faits (lexique consolidé, chef v14 négatif) : la suite est le palier 1, la porte propre et N6.6f
---
14749a2a4 journal — régénération après les essais A5.4
b44dce54e A5.4 — troisième retest : 1-3.1 débloquée, les 3 cartes joignables saines (0xA5A501E6), lien down (carrier 0)
2e36b2469 A5.4 — deuxième retest : 3/4 USB, 1-3.3 oscillante (FPGA 0xFFFFFFFF), 1-3.2 port 2 ; la voie optique éteinte suit le câblage
f69481f31 A5.4 — retest des 4 USB : 3/4 (1-3.2 câble/port hub), 1-3.3/1-3.4 saines, 1-3.1 TX arrêté ; NIC 4/4 avant, 2-3/4 après, lien down
2384166c6 A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 %
8ccd0643a A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton)
6b8ad913a Portes — passe finale 98 portes : 96 vertes, 2 tolérées ; R2.1 corrigé au rapport de session ; corrélations du placement au JSON
591b0816e A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4)
b648a89da A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03
… [2274 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la spécification RSN et du moteur pour cadrer N6.6f

- **bash** `{"command": "grep -rn \"identite\\|flou\" docs/implantation/*.md docs/theorie/trois-mondes.md | head -50; echo \"---\"; ls docs/implantation/ | head -40", "description": "Search RSN block specs in docs"}`

  ```
docs/implantation/encodeur-visuel.md:89:| **page dégradée** | une **photo simulée** (définition réduite, flou, JPEG de mauvaise qualité, rotation légère) : le WER doit **monter** et la parité **baisser**. Une dégradation qui ne change rien ne prouve rien |
docs/implantation/encodeur-visuel.md:100:gradient, flou). Ils sont mesurés dans la fiche, pas certifiés par la porte.
docs/implantation/encodeur-visuel.md:189:- **Pas de déconvolution** : un flou σ=4 n'est pas réparé (49,6 % brut → 53,2 % après
docs/implantation/encodeur-visuel.md:190:  prétraitement) — une photo floue ne se répare pas ici, et le prétraitement l'aggrave un peu.
docs/implantation/format-rsn.md:1:# Le format RSN v0 — le corps exact, l'annotation floue, deux identités
docs/implantation/format-rsn.md:4:> blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
docs/implantation/format-rsn.md:12:> blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.
docs/implantation/format-rsn.md:37:  "identites": {"produit": "6", "hash": "…"},
docs/implantation/format-rsn.md:43:recalculées et vérifiées ; **sha256** est le hash du corps canonique (le même
… [2987 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,200p' docs/implantation/format-rsn.md", "description": "Read RSN format spec"}`

  ```
# Le format RSN v0 — le corps exact, l'annotation floue, deux identités

> **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
> blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
> (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
> du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
> **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
> [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
> [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
>
> **Statut** : **v0, proposition implémentée en sidecar.** Le moteur DRVM ne connaît pas encore les
> blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.

## 1. Pourquoi un format, et pas une structure en mémoire

Une structure en mémoire ne se **rejoue** pas, ne se **refuse** pas, ne se **compare** pas entre deux
machines. Le format RSN existe pour trois raisons :

1. **l'identité est calculable** : le produit et le hash sont des fonctions du corps,
… [7594 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/compose_sens.py tools/drvm_infere.py tools/rsn_codec.py tools/rsn_atomes.py tools/flou_calibration.py tools/bloc_preuve.py 2>/dev/null; echo \"---\"; sed -n '1,120p' tools/compose_sens.py", "description": "Inspect composition tool and sizes"}`

  ```
141 tools/compose_sens.py
  222 tools/drvm_infere.py
  206 tools/rsn_codec.py
  245 tools/rsn_atomes.py
  188 tools/flou_calibration.py
  138 tools/bloc_preuve.py
 1140 total
---
#!/usr/bin/env python3
"""compose_sens.py — N6.6e : la composition des trois mondes EXÉCUTÉE sur un texte.

POURQUOI. Le banc à trois colonnes (N6.6) a dit la pièce manquante : les trois mondes sont mesurés,
la composition a un contrat et trois blocs, mais rien ne les **exécute ensemble sur un texte**. Ce
pipeline le fait, dans l'ordre des guaranties :

  M (le mathématique) : le corps exact (comptes, ordre, niveaux) → le produit de premiers, le hash ;
  F (le flou)         : les degrés V14 (annotation), l'inconnu, le statut Ł3 (τ_haut mesuré) ;
  N (le neuronal)     : l'instrument qui lit la surface (le décomposeur à graphe) et la porte RSN
                        (le codec) qui VÉRIFIE le document avant de le rendre.

CE QUI EST MESURÉ. Par texte : les identités (produit, hash), les degrés, les statuts, l'inconnu, la
validation du codec, et la **cohérence** entre les trois (les atomes du corps ⊆ les degrés ; le
produit et le hash recalculés ; les statuts conformes à la règle τ/coverage).

CONTRÔLES. Le m
… [5661 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du moteur DRVM et des outils SFT N4

- **bash** `{"command": "sed -n '1,240p' tools/drvm_infere.py", "description": "Read DRVM inference engine"}`

  ```
#!/usr/bin/env python3
"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.

POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.

LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
texte généré (et les ids). `--parite` compare à torch (si torch est là).

Usage :
  python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
      --prompt "La France est un pays" --n 16
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.drvm import IMPLS_MOTEUR_NUMPY, read_drvm  # noqa: E402

F32 = np.float32


def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.

    REFUS
… [8447 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,260p' tools/rsn_atomes.py", "description": "Read RSN atoms block"}`

  ```
#!/usr/bin/env python3
"""rsn_atomes.py — le corps RSN à deux identités : le sac exact et l'ordre exact.

POURQUOI. La confrontation du natif et de Nipada a montré que les deux « sens » déclarés
manquent chacun la moitié de l'objet : la signature V14 est un **sac** (0,000 sur l'ordre),
et `z` ne sépare pas l'ordre du contenu. Ce banc construit le corps qui les réunit, et il
le teste :

  - **le sac** : les comptes d'atomes (entiers) → le **produit de premiers**
    `∏ p_a^{compte_a}` — exact, unique (théorème fondamental de l'arithmétique) ;
  - **l'ordre** : un atome (ou `·` pour un mot fonction) par token → le **hash** du corps —
    exact, et sensible à l'ordre ;
  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
    généalogie — **hors du hash** : c'est le chemin, pas l'invariant.

LES TESTS (contrôles négatifs compris).
  1. même texte **mélangé** : le produit est **identique** (le sac), le hash est
     **différent** (l'ordre), l'annotation est **identique** (les degrés sont un sac) ;
  2. **texte différent** : produit et hash différents ;
  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
  4. **annotation h
… [10534 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,220p' tools/rsn_codec.py; echo \"=== flou ===\"; sed -n '1,200p' tools/flou_calibration.py", "description": "Read RSN codec and fuzzy calibration"}`

  ```
#!/usr/bin/env python3
"""rsn_codec.py — le format RSN v0 : encoder, refuser, rejouer.

POURQUOI. Le corps à deux identités existait en mémoire (`tools/rsn_atomes.py`) ; un format
existe quand il se **sérialise**, se **vérifie** et se **refuse**. Ce codec est la référence
de [`docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) :

  - `encoder(corps, annotation)` → un document à six clés, canonicalisé, avec `produit`,
    `hash` et `sha256` ;
  - `verifier(doc)` → la liste des refus (format, version, clé, atome, compte, flottant,
    ordre, niveaux, hash, produit, fuite d'annotation) ;
  - `autotest()` → les 11 refus nommés + un aller-retour valide (le contrôle négatif) ;
  - `--articles N` → construit N documents depuis la DUDH, mesure le coût, écrit le JSON.

SORTIE. `reports/format-rsn.json` et un tableau markdown.

USAGE.
  python3 tools/rsn_codec.py --autotest
  python3 tools/rsn_codec.py --articles 8
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

# les produits de premiers des livres dépassent la limite de 4 300 chiffres de Python 3.11+
sys.set_int_max_str_digits(0)
import time

RACINE = pathlib.
… [16901 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n4 2>/dev/null | head -20; find . -maxdepth 3 -iname \"*n4*\" -o -iname \"*sft*\" | grep -v target | head -30; echo \"=== sft_natif ===\"; sed -n '1,160p' tools/sft_natif.py", "description": "Inspect N4 SFT artefacts and script"}`

  ```
total 91G
-rw-r--r--. 1 stephane stephane 1,9K 21 nov 01:38 bilan-notes.md
-rwxr-xr-x. 1 stephane stephane 1,4K 18 nov 17:23 chaine.sh
-rw-r--r--. 1 stephane stephane 542M 19 nov 09:04 cl1.drvm
-rw-r--r--. 1 stephane stephane 542M 19 nov 09:04 cl1.pt
-rw-r--r--. 1 stephane stephane  729 19 nov 09:04 cl1.pt.json
-rw-r--r--. 1 stephane stephane 542M 19 nov 10:16 cl2.drvm
-rw-r--r--. 1 stephane stephane 542M 19 nov 10:16 cl2.pt
-rw-r--r--. 1 stephane stephane  728 19 nov 10:16 cl2.pt.json
-rw-r--r--. 1 stephane stephane 542M 19 nov 11:30 cl3.drvm
-rw-r--r--. 1 stephane stephane 542M 19 nov 11:30 cl3.pt
-rw-r--r--. 1 stephane stephane  726 19 nov 11:30 cl3.pt.json
-rw-r--r--. 1 stephane stephane  48K 19 nov 11:32 cl.chaine.log
-rw-r--r--. 1 stephane stephane  277 20 nov 23:14 epoques.md
-rw-r--r--. 1 stephane stephane 542M 20 nov 10:27 g21.drvm
-rw-r--r--. 1 stephane stephane 542M 20 nov 10:27 g21.pt
-rw-r--r--. 1 stephane stephane  734 20 nov 10:27 g21.pt.json
-rw-r--r--. 1 stephane stephane 542M 20 nov 11:40 g22.drvm
-rw-r--r--. 1 stephane stephane 542M 20 nov 11:40 g22.pt
-rw-r--r--. 1 stephane stephane  735 20 nov 11:40 g22.pt.json
./reports/rapport-n4-dessin-b.md
./reports/rapport
… [3413 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du manifeste DRVM et recherche des portes RSN/composition

- **bash** `{"command": "ls tools/porte-*.sh | grep -iE \"rsn|composition|preuve|bloc|sens\"; echo \"---\"; grep -rn \"rsn\" tools/porte-*.sh tools/toutes-les-portes.sh | head -20; echo \"---\"; sed -n '1,120p' tools/drvm.py", "description": "Locate RSN gates and read DRVM reader"}`

  ```
tools/porte-bloc-code.sh
tools/porte-bloc-linguistique.sh
tools/porte-bloc-maths.sh
tools/porte-bloc-tableaux.sh
tools/porte-miroir-blocs.sh
tools/porte-n3-composition.sh
tools/porte-rsn.sh
---
tools/porte-b1110-hybride.sh:24:    print(f"  ✅ {texte!r} → {l.jeu} · lu={l.ok} · {l.erreurs[:1] or l.rsn.corps}")
tools/porte-n3-cache.sh:28:                   thought_steps=1, early_blocks=(3,), rsn_dim=8)
tools/porte-n3-composition.sh:25:            early_blocks=(0,), rsn_dim=8)
tools/porte-n3-court.sh:43:            thought_steps=1, early_blocks=(0,), rsn_dim=8)
tools/porte-n3-deux-processus.sh:25:                   thought_steps=1, early_blocks=(1,), rsn_dim=8)
tools/porte-n3-deux-regions.sh:24:                   thought_steps=1, early_blocks=(1,), rsn_dim=8)
tools/porte-n3-generation.sh:22:                   thought_steps=1, early_blocks=(1,), rsn_dim=8)
tools/porte-n3-moteurs.sh:37:            thought_steps=1, early_blocks=(0,), rsn_dim=8)
tools/porte-n3-placement.sh:24:            thought_steps=1, early_blocks=(1,), rsn_dim=8)
tools/porte-n3-pont.sh:23:            thought_steps=1, early_blocks=(1,), rsn_dim=8)
tools/porte-n3-positions.sh:20:                   thought_steps=1, early_b
… [5034 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '110,160p' tools/compose_sens.py; echo \"=== manifest sample ===\"; python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.drvm import read_drvm\nimport json\nwith read_drvm('work/n2ac/mix1024-60k.drvm') as d:\n    m = d.manifest\n    print(json.dumps({k:v for k,v in m. … [130 caractères tronqués]`

  ```
f"statuts {r['statuts_compte']} · valide {not r['refus']} · cohérent {r['coherent']}", file=sys.stderr, flush=True)
    controles = {
        "tous_coherents": all(l["coherent"] for l in lignes),
        "tous_valides": all(l["valide"] for l in lignes),
        "melange_meme_produit": all(l["melange_meme_produit"] for l in lignes),
        "melange_hash_different": all(l["melange_hash_different"] for l in lignes),
        "melange_memes_degres": all(l["melange_memes_degres"] for l in lignes),
        "corruption_refusee": all(l["corruption_refusee"] for l in lignes),
        "non_sens_inconnu_eleve": all(l["non_sens_inconnu"] >= 0.9 for l in lignes),
        "non_sens_produit_different": all(l["non_sens_produit_different"] for l in lignes),
    }
    res = {"schema": "drave.composition-sens", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "pipeline": ["M — le corps exact, le produit, le hash", "F — les degrés, l'inconnu, le statut Ł3",
                         "N — l'instrument qui lit la surface, la porte qui vérifie"],
           "tau_haut": TAU_HAUT, "corpus": {"source": "data/udhr/articles.jsonl", "langue": "eng"},
           "texte
… [4052 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-n4-porte-execution.md | head -100; echo \"=== native-sft ===\"; head -80 reports/rapport-native-sft.md; echo \"=== data ===\"; ls -lh data/instructions_fr.jsonl data/ | grep -iE \"instruction|n4\" | head; wc -l data/instructions_fr.jsonl 2>/dev/null", "description":  … [41 caractères tronqués]`

  ```
# N4 — la porte d'exécution : le chemin court entraîné est mesuré par le MOTEUR (÷1,47 et ÷1,24)

> Campagne : **cerveau** · expérience : rendre le dessin B **exécutable** par `drave` — écriture
> d'un GGUF dense (Qwen2), pose du lecteur appris sur un chemin tronqué, et mesure par le moteur.
> Question : les chiffres du dessin B, mesurés en torch le 14/10 (`reports/rapport-n4-dessin-b.md`),
> sont-ils ceux du **moteur** ? Un chiffre que le moteur ne reproduit pas n'est pas encore un
> chiffre du dépôt.
> Verdict : **oui, à 2 % près, et le verdict du moteur est plus net que celui de torch.**
> À profondeur 8, sur les deux morceaux de test jamais vus : l'adaptateur seul rend **272,45**
> (m32) et **168,85** (m20) ; le même adaptateur sur un modèle dont les **8 premières couches ont
> été entraînées** rend **185,67** et **136,33** — soit **÷1,47** et **÷1,24**, mesurés par
> `drave` sur un fichier écrit ici. Sur trois entraînements à graine fixée, le rapport vaut
> ÷1,32 · ÷1,46 · ÷1,43 (m32) et ÷1,01 · ÷1,25 · ÷1,22 (m20) : **le signe est stable, la taille
> varie de ±10 %** (§ 4 — la graine ne suffit pas dès qu'on rétropropage à travers les couches).
> La tête **empruntée** du modèl
… [7606 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des blocs DRVM côté Rust et des portes existantes

- **bash** `{"command": "sed -n '1,120p' tools/porte-n3-composition.sh; echo \"=== drvm root keys rust ===\"; grep -n \"blocks\\|kinds\\|kind\\|rsn\\|manifest\" drave-core/src/drvm.rs | head -60; echo \"=== main.rs rsn ===\"; grep -n \"rsn\\|--rsn\" drave-core/src/main.rs | head -40", "description": "Inspect bl … [30 caractères tronqués]`

  ```
#!/bin/bash
# porte-n3-composition.sh — N3.4a : les briques natives composent-elles sur UN modèle ?
#
# N3.2a (service), N3.2b0 (profondeur), N3.3a (routage) et N3.3c (comptage) ont
# chacun leur porte. Ici tout tourne sur les MÊMES deux modèles (A/B, mêmes poids,
# top_k différent) : le service, la profondeur 1, la génération et les compteurs.
# Ce n'est pas encore la composition avec seuil de confiance (N3.2b) ni avec le
# pont/placement ; c'est N3.4a, la composition des briques déjà branchées.
set -u
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
PY=${PY:-/home/stephane/gpu-env/bin/python}
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-n3-composition-XXXXXX")
trap 'kill ${SRV:-} 2>/dev/null; wait ${SRV:-} 2>/dev/null; rm -rf "$T"' EXIT
[ -x "$D" ] || { echo "  ❌ $D absent"; exit 2; }
"$PY" -c "import torch" 2>/dev/null || { echo "  ❌ $PY n'a pas torch"; exit 2; }

echo "=== 1. deux modèles à 2 blocs, mêmes poids ==="
"$PY" - "$T" <<'PY' || exit 2
import sys, torch
sys.path.insert(0, ".")
from tools.native_model import NativeConfig, NativeModel, exporter_drvm
base = dict(vocab=256, d_model=32, n_blocks=2, n_heads=2, expert_hidden=16,
            n_experts=4, window=16, m
… [8809 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"rsn\\|RSN\" drave-core/src/drvm.rs drave-core/src/engine.rs drave-core/src/bus.rs | head -40; echo \"---\"; grep -rn \"CLES_RACINE\\|rsn\" tools/drvm.py tools/*.py | grep -v \"rsn_atomes\\|rsn_codec\" | head -30", "description": "Search RSN integration points in engines"}`

  ```
---
tools/drvm.py:45:CLES_RACINE = frozenset({"format", "version", *SECTIONS})
tools/drvm.py:149:    _cles_fermees("le manifeste", manifest, CLES_RACINE)
tools/banc_trois_mondes.py:37:    rsn = lit("rsn-atomes.json")
tools/banc_trois_mondes.py:38:    fmt = lit("format-rsn.json")
tools/banc_trois_mondes.py:49:    ctrl_rsn = (rsn or {}).get("controles", {})
tools/banc_trois_mondes.py:76:            "identites": {"sac": ctrl_rsn.get("tous_sacs_identiques"), "ordre": ctrl_rsn.get("tous_hash_changent"),
tools/banc_trois_mondes.py:77:                           "annotation_hors_hash": ctrl_rsn.get("toutes_annotations_identiques")},
tools/banc_trois_mondes.py:86:        "contrat": "RSN v0 (docs/implantation/format-rsn.md)",
tools/banc_trois_mondes.py:98:                        "flou-calibration.json", "v14-francais-30k.json", "rsn-atomes.json",
tools/banc_trois_mondes.py:99:                        "format-rsn.json", "bloc-preuve.json", "work/n2ac/mix1024-60k.pt.json"]}
tools/drave_lot.py:9:SORTIE. `work/lot-100/docs/*.rsn.json` et `reports/lot-100.json`.
tools/drave_lot.py:63:        chemin = out / "docs" / (d["id"] + ".rsn.json")
tools/drave_lot.py:67:            r = subprocess.run([str(r
… [1615 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"rsn\" tools/porte-*.sh | grep -v \"porte-n3\\|jsons\\|json\" | head; echo \"---\"; sed -n '1,140p' tools/toutes-les-portes.sh | grep -n \"PORTES\\|porte\" | head -30; echo \"---\"; grep -n \"n2\\|rsn\\|chrono\" docs/pilotage/references-non-regression.md | head -20", "descript … [43 caractères tronqués]`

  ```
tools/porte-b1110-hybride.sh:24:    print(f"  ✅ {texte!r} → {l.jeu} · lu={l.ok} · {l.erreurs[:1] or l.rsn.corps}")
tools/porte-rsn.sh:2:# porte-rsn.sh — N6.6c : le MOTEUR refuse un RSN invalide, avant de calculer.
tools/porte-rsn.sh:10:#   5. le codec RUST (`--rsn-doc`) : le valide passe (code 0) et le hash faux est refusé
tools/porte-rsn.sh:15:T=$(mktemp -d "${TMPDIR:-/tmp}/porte-rsn-XXXXXX")
tools/porte-rsn.sh:59:echo "=== 6. le moteur Rust : --rsn refuse AVANT le chargement ==="
---
2:# toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait.
4:# POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS
6:# trois réglages dans la trame (`main.rs:4432`). La porte ne pouvait donc plus passer — et
7:# personne ne l'a vu, parce que les portes étaient lancées **une par une**, à la main, quand
8:# on touchait la fonctionnalité du jour. Une porte qu'on croit verte et qui n'a pas tourné est
13:#   1. il lance **TOUTES** les `tools/porte-*.sh`, séquentiellement ;
15:#   3. il borne chaque porte dans le temps (`DELAI`, 1800 s par défaut) : une porte qui pend
16:#      est une porte ROUGE, pas une porte qu'on attend ;
17:#   4. il garde le journa
… [1552 caractères tronqués]
  ```

### 🤖 Assistant

⏵ État exact de la « porte propre » N2 et du palier 1

- **bash** `{"command": "grep -rn \"0,29\\|0.29\\|porte propre\\|palier 1\" docs/pilotage/*.md | head -40; echo \"---\"; ls reports/ | grep -iE \"n2-|palier|q28|142\" | head -40", "description": "Find clean gate plans in pilotage docs"}`

  ```
docs/pilotage/en-cours.md:30:- **Ce que font les autres** : A6.2 (le flux) ; N (le palier 1) ; R (J4).
docs/pilotage/en-cours.md:60:**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.
docs/pilotage/en-cours.md:96:| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
docs/pilotage/en-cours.md:108:**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4.
docs/pilotage/en-cours.md:121:- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; N6.3a **fait** (lexique consolidé), N6.3b4 **négatif** ; la suite : le **palier 1**, la **porte propre**.
docs/pilotage/natif-plan.md:23:**Le critère du palier 1 est le premier vrai test** : le banc de génération
docs/pilotage/natif-plan.md:38:2. **Le modèle** : le palier 1 (100–150 M) sur la donnée nouvelle, avec **le banc
… [9750 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/pilotage/plan-travail.md; echo \"=== semaine 2 ===\"; sed -n '1,120p' docs/pilotage/semaine-2.md", "description": "Read plan-travail and semaine-2"}`

  ```
# Le plan de travail — plusieurs sessions sur une même machine

> **Ce que ce document est.** Le **pont** entre l'état ([`en-cours.md`](en-cours.md), ce qui se
> passe maintenant) et l'ordre ([`roadmap.md`](roadmap.md), ce qu'il faut faire et dans quel
> ordre) : **qui fait quoi, dans quel territoire, à quelle cadence, et comment on surveille les
> fichiers qui bougent**. Il ne remplace ni l'un ni l'autre : l'état reste la source du présent,
> la roadmap la source de l'ordre.
>
> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
> territoires, cadence, surveillance ; les mandats ont changé depuis. **Ne pas charger par défaut** — les
> sessions actives sont dans [`en-cours.md`](en-cours.md).
>
> **Machine** : une seule — 40 cœurs, 125 Go de RAM, 2 GPU de 16 Go, 2,0 To libres sur `Data13TB`, 34 Go sur
> `IA`. **Capacité** : voir [`chantiers.md`](chantiers.md) § 8 (4 sessions, 4 à 6 chantiers, 2 à 4 sous-agents).
>
> **Chargement** : pour l'histoire des mandats et des territoires, pas pour l'état du jour.

## 1. Où ce plan se situe

```
en-cours.md          ce qui se passe maintenant (état court, une section par session active)
plan-tra
… [23398 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-n2-production-fenetre.md | head -120; echo \"=== rejeu suite in scripts ===\"; grep -rn \"compteur-suite\" tools/*.py tools/*.sh bench/*.sh work/**/*.sh 2>/dev/null | head -20", "description": "Read N2 production window report and compteur-suite usage"}`

  ```
# N2 — La production à fenêtre entraînée (512 / 1 024 / 2 048) et le compute qui va avec

> **Ligne de roadmap** : N2 (le modèle de production) · **Date** : 2026-11-03 · **Verdict** :
> à **octets ajoutés constants** (61,4 Mo, le budget de N2.ac), les trois fenêtres écrasent N2.ac
> et le run de 200 000 pas ; **1 024 est la meilleure au long** (2,7342 à 2 000 octets) et **512 la
> meilleure hors domaine** (anglais 7,05, wikitext2 7,90), **2 048 ne paie pas** (3 750 pas
> seulement). En poussant la fenêtre 1 024 à **30 000 pas (307 Mo)**, le modèle de production
> atteint **2,9121** en domaine à 128 octets (60 000 pas, 552 Mo), **2,5276** à 1 000, **2,4761** à
> 2 000, et il passe
> **sous 2,5 sur la validation du grand corpus** (2,3911 à 1 000, 2,3522 à 2 000) — une première
> pour un modèle natif, **obtenue par la fenêtre et non en rabotant la longueur**. Le même compute
> à fenêtre 128 (200 k pas, 205 Mo) donne 3,1591 à 128 et **8,2262** à 1 000 : la fenêtre n'est pas
> un raffinement, c'est la condition pour que le compute serve au-delà de 128 octets.

## La question

La fiche [`rapport-n2-fenetre`](rapport-n2-fenetre.md) a montré qu'à **octets ajoutés constants**
(61,4 Mo, le b
… [7239 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'outillage sessions et des options A8.3/B13

- **bash** `{"command": "python3 tools/sessions.py --help 2>&1 | head -60; echo \"---\"; env | grep -i \"DSH\\|SESSION\" | head -20; echo \"---\"; whoami; hostname", "description": "Inspect session tooling and environment"}`

  ```
usage: sessions.py [-h] [--racine RACINE] [--status] [--check] [--strict]
                   [--modele] [--autotest] [--depuis-en-cours]

sessions.py — plans de session : qui fait quoi, avant d'écrire `en-cours`.
Chaque session active expose son mandat dans `journal/sessions/<id>/plan.md` :
périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
sessions consultent `--status` avant de claim, et `--check --strict` refuse
les mandats incomplets, les identifiants dupliqués, les périmètres qui se
recouvrent et les heartbeats périmés (le `--check` seul les signale). Les
**fichiers proches** (une réservation imbriquée dans une autre, `data/` ⊃
`data/structures/`) restent des **avertissements**, même en strict :
l'imbrication est le régime normal d'un territoire partagé, et une porte qui
échoue sur toute imbrication est rouge dès qu'une session réserve un sous-
dossier — mesuré le 02/11, le strict sortait en 1 avec **0 erreur et 4
avertissements**. `en-cours` reste la seule source de l'état : ce plan est le
**contrat de travail** qui le précède. Une session arrêtée (reboot, panne)
passe à `État : en pause` : elle reste dans l'état, son heartbeat n'est plus
exigé, et la
… [1246 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/pilotage/backlog/A8.3-defaut.md; echo \"=== gold B13 ===\"; grep -rln \"gold B13\\|gold de pensée\\|B13\" reports/*.md | head -20", "description": "Read A8.3 fiche and locate B13 gold reports"}`

  ```
# A8.3 — Passer la règle place+perte par défaut

> **Statut** : mesurée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A8.0
> **Ligne de roadmap** : A8.3 · **Fiches de résultat** :
> [`a83-defaut`](../../../reports/rapport-a83-defaut.md) et
> [`a83b-regimes`](../../../reports/rapport-a83b-regimes.md).
> **Résumé** : décider si `DRAVE_PERTE_MAX` devient le défaut ; la mesure dit **non**, pas
> encore.

## Le besoin

La règle choisit la précision du KV par couche selon la perte mesurée. Elle payait (+0,03 %
sur les dernières couches) et rendait le choix de la main. La passer par défaut ferait
bénéficier tout le monde de l'int8 tardif — à condition de ne pas déplacer les chiffres.

## L'état

**Mesurée négative** — le défaut déplace les portes épinglées de **−5,9 % à +19,5 %** ; trois
régimes sont reproductibles (f32, mélange tardif 1 %, int8 partout), et le **mélange** est un
troisième point : il **améliore deux mesures sur trois** et dégrade le mode de lot. La cause du
signe (le lot) n'est pas isolée. **A8.3 reste opt-in.**

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un budget de perte en %, la profondeur du modèle |
| **sortie** | une précision de KV p
… [1859 caractères tronqués]
  ```

- **bash** `{"command": "ls work/n4/ | tail -30; echo \"---\"; cat work/n4/nuit.sh 2>/dev/null; echo \"---\"; tail -50 work/n4/bilan-notes.md 2>/dev/null", "description": "Inspect N4 night script and notes"}`

  ```
v27.drvm
v27.pt
v27.pt.json
v28.drvm
v28.pt
v28.pt.json
v29.drvm
v29.pt
v29.pt.json
v2.chaine.log
wb1.drvm
wb1.pt
wb1.pt.json
wb2.drvm
wb2.pt
wb2.pt.json
wb3.drvm
wb3.pt
wb3.pt.json
wb.chaine.log
wf1.drvm
wf1.pt
wf1.pt.json
wf2.drvm
wf2.pt
wf2.pt.json
wf3.drvm
wf3.pt
wf3.pt.json
wf.chaine.log
---
#!/bin/bash
# nuit.sh — la chaîne de la nuit : 10 000 pas, banc, grammaticalité, PPL wikitext2.
#   bash work/n4/nuit.sh <gpu> <corpus> <prefixe> <n_tranches>
set -u
GPU=$1; CORPUS=$2; PREFIX=$3; N=${4:-11}
PY=/home/stephane/gpu-env/bin/python
CK=""
for i in $(seq 1 "$N"); do
  INIT=""
  [ -n "$CK" ] && INIT="--init $CK"
  echo "=== tranche $i/$N $(date +%H:%M) ===" >> "work/n4/${PREFIX}.chaine.log"
  PYTHONPATH=. $PY -m tools.entrainer_native --corpus "$CORPUS" \
     --val data/wiki_mix/propre/val.txt --pas 10000 --seq 1024 --lot 8 --lr 1e-4 \
     --dim 896 --expert-hidden 896 --no-tetes --amp --device "cuda:$GPU" --graine 1 --compteur-suite $INIT \
     --sortie "work/n4/${PREFIX}${i}.pt" --drvm "work/n4/${PREFIX}${i}.drvm" \
     >> "work/n4/${PREFIX}.chaine.log" 2>&1 || break
  CK="work/n4/${PREFIX}${i}.pt"
  PYTHONPATH=. $PY tools/banc_generation.py --modele "$CK" --n 128 --device "
… [2550 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du modèle de plan de session et d'un exemple

- **bash** `{"command": "ls journal/sessions/_modele/ 2>/dev/null; echo \"---\"; cat journal/sessions/_modele/plan.md 2>/dev/null; echo \"=== example ===\"; cat journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md | head -120", "description": "Read session plan template and example"}`

  ```
plan.md
---
# Plan de session — <id>

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `<id>`
- **Rôle** : <chantier / programme>
- **Périmètre** : <A8.0, R13, ...>
- **Fichiers réservés** : `tools/...`, `reports/...`
- **Heartbeat** : <AAAA-MM-JJ HH:MM HAE>
- **Prochaine action** : <une action nommée>
- **État** : actif
=== example ===
# Plan de session — le coût des deux usages de DeepSeek

> **Mandat du 2026-11-22 10 h 15 HNE**, après la clôture des cinq mandats (commit `d916d591`) :
> l'humain demande d'optimiser la consommation de **nuit à plein tarif** et de séparer deux
> usages confondus — **DeepSeek dans DSH** (l'agent) et **DeepSeek comme professeur** (les
> scripts de `tools/llm/`).

- **Session** : `a9775987-49a7-4c03-82b1-375e8f0c5e03`
- **Rôle** : **Coût** — mesurer les deux usages de l'API, nommer la confusion, poser la règle
  de la fenêtre pleine et les leviers chiffrés.
- **Périmètre** : `tools/cout_api.py`, `reports/rapport-cout-deux-usages.md`,
  `reports/cout-api.json`, `docs/pilotage/plans-tarif.md`, `AGENTS.md` (règle 12),
  `docs/methode/ressour
… [1952 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/sessions.py --status 2>&1 | tail -25; echo \"---\"; grep -n \"plan.md\\|heartbeat\\|reserve\\|périmètre\\|Perimetre\" tools/sessions.py | head -40", "description": "Understand session discovery format"}`

  ```
→ **aucune — session close le 2026-12-13.** Campagne de nuit faite (45 courses, `reports/listes-huffman.json`), `quant: "liste-h"` dans DRVM, décodeur Rust, parité **1,4·10⁻⁴** ; portes `codec-listes` et `drvm-listes` **vertes** (rejouées le 13/12).
    22e518ee-81b8-4081 · terminé  · 63701 min · archives de sessions, journal, en-cours, roadmap, backlog, outillage d'archivage
      → clôture committée (`eff8d8e4`) — session close ; la suite est **N2** (la hiérarchie), portée par la session à ouvrir
    29ad180d-38a5-4481 · terminé  · 32681 min · S (structures) — S-analyseur rôles/subordonnées · S-banque · S-export au corpus.
      → aucune — session close ; le « 8 restants » était faux (9/9 paragraphes, 19/19 verdicts) et la migration `/` est faite.
    536cd5d6-94ac-4057 · terminé  · 59269 min · pilotage (en-cours, roadmap, chantiers, plan-travail, références), backlog, journal (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, outillage de pilotage.
      → aucune — relais pris par `1e7ef596` (hub du 04/11), puis par les sessions N2 ; session close.
    71d57f53-8b41-4220 · terminé  · 65034 min · docs/pilotage/en-cours.md, docs/methode/continuite.md, tools/sessions.py,
… [4979 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche du contexte N6.6f dans la session précédente

- **bash** `{"command": "grep -n \"N6.6f\" journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md | head; echo \"---\"; sed -n '34350,34520p' journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md", "description": "Read prior session N6.6f planning context"}`

  ```
34364:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ngrep -rn \"N6.6f\\|porte propre\" docs/pilotage/natif-plan.md docs/theorie/trois-mondes.md reports/*.md 2>/dev/null | head -12\necho \"=== natif-plan ===\"; ls docs/pilotage/natif-plan.md 2>/dev/null && grep -n \"palier 1\\|0,29\\|port … [103 caractères tronqués]`
34372:reports/rapport-composition-sens.md:65:**moteur DRVM** qui exécute les blocs (N6.6f), mais c'est la chaîne complète **exécutée** et
34373:reports/rapport-composition-sens.md:78:   n'exécute pas les blocs `identite`/`flou` (N6.6f). La porte `porte-rsn
34379:⏵ La file suivante : **N6.6f — le moteur exécute les blocs de composition** ; je lis l'état de la composition
34755:**Reste dans la file** : palier 1 / porte propre (autre session), A6.2 le flux, N6.6f (le moteur exécute les blocs), les 11 livres D, et un serveur d'embeddings stable pour rouvrir le FR/DE.
35063:c4ecbdfef roadmap + en-cours — N6.3a/b sont faits (lexique consolidé, chef v14 négatif) : la suite est le palier 1, la porte propre et N6.6f
35071:8072aa637 roadmap + en-cours — N6.3a/b sont faits (lexique consolidé, chef v14 négatif) : la suite est le palier 1, la porte prop
… [10030 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/flou-calibration.json'))\nprint(json.dumps(d.get('calibration_degre',{}).get('tau_haut')), json.dumps(d.get('calibration_degre',{}).get('tau_bas')))\nprint(json.dumps(d.get('calibration_degre',{}).get('courbe',[]), indent=1)[:1200 … [338 caractères tronqués]`

  ```
0.01 null
[
 {
  "tranche": [
   0.0,
   0.005
  ],
  "bascule": 51,
  "total": 886,
  "taux": 0.0576
 },
 {
  "tranche": [
   0.005,
   0.01
  ],
  "bascule": 1,
  "total": 109,
  "taux": 0.0092
 },
 {
  "tranche": [
   0.01,
   0.02
  ],
  "bascule": 4,
  "total": 269,
  "taux": 0.0149
 },
 {
  "tranche": [
   0.02,
   0.05
  ],
  "bascule": 0,
  "total": 889,
  "taux": 0.0
 },
 {
  "tranche": [
   0.05,
   0.1
  ],
  "bascule": 0,
  "total": 1277,
  "taux": 0.0
 },
 {
  "tranche": [
   0.1,
   0.2
  ],
  "bascule": 0,
  "total": 467,
  "taux": 0.0
 },
 {
  "tranche": [
   0.2,
   1.01
  ],
  "bascule": 0,
  "total": 289,
  "taux": 0.0
 }
]
--- format-rsn sample annotation ---
{
 "degres": {
  "∃": 0.187228,
  "∆": 0.087631,
  "∼": 0.091798,
  "↗": 0.080691,
  "⊙": 0.149976,
  "⧖": 0.046505,
  "◇": 0.099331,
  "№": 0.054232,
  "⊕": 0.035379,
  "⊗": 0.058665,
  "λ": 0.036426,
  "⊞": 0.070958,
  "≍": 0.0,
  "≡": 0.00118
 },
 "confiance": 0.95,
 "inconnu": 0.0,
 "couverture": 1.0,
 "fonction": 0.5,
 "langue": "eng",
 "statut_l3": {
  "∃": "vrai",
  "∆": "vrai",
  "∼": "vrai",
  "↗": "vrai",
  "⊙": "vrai",
  "⧖": "faux",
  "◇": "vrai",
  "№": "vrai",
  "⊕": "faux",
  "⊗": "vrai",
  "
… [102 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '120,190p' tools/drvm.py; echo \"---\"; grep -n \"def verifier\\|def lire\\|refus\\|CLES\" tools/drvm.py | head -40", "description": "Read DRVM manifest validation"}`

  ```
def _objet(ou: str, valeur: Any) -> dict[str, Any]:
    if not isinstance(valeur, dict):
        raise DRVMError(f"{ou} n'est pas un objet")
    return valeur


def _cles_fermees(ou: str, obj: dict[str, Any], connues: frozenset[str]) -> None:
    inconnues = sorted(set(obj) - connues)
    if inconnues:
        raise DRVMError(f"clé inconnue dans {ou} : {', '.join(inconnues)}")


def _cle_absente(ou: str, obj: dict[str, Any], cle: str) -> Any:
    if cle not in obj:
        raise DRVMError(f"clé absente : {ou}.{cle}")
    return obj[cle]


def _chaines(ou: str, valeur: Any) -> list[str]:
    if not isinstance(valeur, list) or not all(isinstance(x, str) for x in valeur):
        raise DRVMError(f"{ou} doit être une liste de chaînes")
    return valeur


def _valide(manifest: dict[str, Any]) -> None:
    """Refuse ce que le lecteur ne sait pas exécuter — il ne l'ignore jamais."""
    _objet("le manifeste", manifest)
    _cles_fermees("le manifeste", manifest, CLES_RACINE)
    for section in SECTIONS:
        if section not in manifest:
            raise DRVMError(f"section absente : {section}")
    if manifest.get("format") != "DRVM":
        raise DRVMError("format != DRVM")
    if m
… [3094 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de drave_quotidien et du bloc preuve pour éviter les doublons

- **bash** `{"command": "sed -n '1,120p' tools/drave_quotidien.py; echo \"=== bloc_preuve ===\"; sed -n '1,80p' tools/bloc_preuve.py", "description": "Read daily driver and proof block"}`

  ```
#!/usr/bin/env python3
"""drave_quotidien.py — LE CLI DU QUOTIDIEN : signer, vérifier, composer, chercher, parler, servir.

L'assemblage de l'existant (la phase 0 du plan d'usage, `docs/pilotage/utilisation.md`) : ce script
ne fait rien de neuf, il **relie** ce qui est mesuré — la RSN (le codec, les deux identités, les
12 refus), les trois mondes (la composition M→F→N), le lexique français consolidé (l'artefact,
0,86 Mo), la parité Rust, le chat, le serveur DRVM.

USAGE.
  python3 tools/drave_quotidien.py sign TEXTE.txt [--langue fr|en] [-o SORTIE.rsn.json]
  python3 tools/drave_quotidien.py verify FICHIER.rsn.json [--sans-rust]
  python3 tools/drave_quotidien.py compose TEXTE.txt [--json]
  python3 tools/drave_quotidien.py search DOSSIER "requête" [--top 5] [--langue fr|en]
  python3 tools/drave_quotidien.py index-livre            # l'index BM25 des 16 300 signés
  python3 tools/drave_quotidien.py search-livre "requête" [--top 5] [--json]
  python3 tools/drave_quotidien.py etat-biblio            # l'état du dossier vivant
  python3 tools/drave_quotidien.py serve-recherche [--port 8770]   # la bibliothèque par HTTP
  python3 tools/drave_quotidien.py chat-local ["question"] [--bibli
… [7835 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"rsn\\|bloc\" docs/implantation/moteur-de-pensee.md 2>/dev/null | head -30; echo \"---\"; ls reports/ | grep -E \"quotidien|lot-100|dossier-vivant|trois-mondes\" | head; echo \"---\"; tail -40 reports/rapport-lot-100.md 2>/dev/null", "description": "Check daily lot reports and … [14 caractères tronqués]`

  ```
6:> dans [`docs/schemas/`](../schemas/) ; le bloc impulsionnel dans [`diehl-cook.md`](diehl-cook.md).
10:> Le moteur est un bloc N3 `state → state` ou `state → decision` ; il ne lit jamais la surface.
60:Le store est un **bloc** `state ↔ store` : il persiste, indexe, compacte, rejoue et partage.
126:  classique ou matériel. C'est le seul point d'entrée d'un bloc dans le moteur.
297:| **T125** | le bloc répond-il juste ? | 0/19 (bloc et extraction) | la première mesure de correction |
369:| **4 quater** | `tools/pensee/` (`operateurs.py`, `courbe.py`, `audit.py`, `graines.py`) | genres, politiques, DRVM, cadenas, labyrinthe, porte, Q-learning, courbe, politique seule, bruit, portes, transfert, minute, shaping, réseau, MLP, professeur, sans None, correction, audit, curriculum, graines, mobile, bruit variable, porte qui bouge, période, phase, aléatoire, hasard, partielle, croyance, curiosité, observatrice, bruitée, votante, trois looks, bayésien, dérive, adaptative, glisse, rupture, alternance, chaotique, fréquent, rapide, limite, hasard2, intra, asym, rare, très rare, ultra-rare, un look, look tardif, oubli, oubli fort, oubli total, seuil, seuil fin, seuil graines, bord, seuil bas, c
… [3441 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def cmd_\\|compose\" tools/drave_quotidien.py | head -30; echo \"---\"; sed -n '150,260p' tools/drave_quotidien.py", "description": "Inspect compose command in daily CLI"}`

  ```
2:"""drave_quotidien.py — LE CLI DU QUOTIDIEN : signer, vérifier, composer, chercher, parler, servir.
12:  python3 tools/drave_quotidien.py compose TEXTE.txt [--json]
23:LES LANGUES. `en` : le décomposeur Panini (les atomes, l'ordre, **les rôles**) — le corps complet.
48:    from tools.rsn_atomes import charger_decomposeur, corps
50:        decomp, _ = charger_decomposeur()
110:def cmd_sign(a) -> int:
125:def cmd_verify(a) -> int:
144:def cmd_compose(a) -> int:
145:    from tools.compose_sens import composer
146:    from tools.rsn_atomes import charger_decomposeur
147:    decomp, _ = charger_decomposeur()
148:    r = composer(decomp, lire(a.fichier))
173:def cmd_search(a) -> int:
207:def cmd_chat_local(a) -> int:
217:def cmd_chat(a) -> int:
222:def cmd_serve(a) -> int:
231:def cmd_index_livre(a) -> int:
236:def cmd_search_livre(a) -> int:
244:def cmd_serve_recherche(a) -> int:
250:def cmd_etat_biblio(a) -> int:
275:def cmd_aide(a) -> int:
280:def cmd_version(a) -> int:
286:    ap = argparse.ArgumentParser(prog="drave", description="Le CLI du quotidien : signer, vérifier, composer, chercher, parler, servir.")
290:    p = sub.add_parser("compose", help="composer un texte (M→F→N)"); p
… [4272 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"compose_sens\\|composer(\" tools/*.py | head -20; echo \"---\"; grep -n \"rsn_blocs\\|executer_bloc\" -r . --include=\"*.py\" | head", "description": "Find composition call sites"}`

  ```
tools/compose_sens.py:2:"""compose_sens.py — N6.6e : la composition des trois mondes EXÉCUTÉE sur un texte.
tools/compose_sens.py:23:  python3 tools/compose_sens.py --articles 3
tools/compose_sens.py:37:def composer(decomp, texte: str) -> dict:
tools/compose_sens.py:88:        r = composer(decomp, texte)
tools/compose_sens.py:90:        m = composer(decomp, melange_mots(texte, 0))
tools/compose_sens.py:97:        ns = composer(decomp, melange_caracteres(texte, 0))
tools/drave_quotidien.py:145:    from tools.compose_sens import composer
tools/drave_quotidien.py:148:    r = composer(decomp, lire(a.fichier))
tools/ecart_natif_nipada.py:191:        self.d = MultiLevelDecomposer(str(graphe))
tools/rsn_atomes.py:69:    d = MultiLevelDecomposer(str(graphe))
tools/sonde_atomes.py:57:    d = MultiLevelDecomposer(str(graphe))
---
./tools/bloc_code.py:472:                signal = executer_bloc(fonction.corps, local)
./tools/bloc_code.py:539:    def executer_bloc(corps: list, env: dict):
./tools/bloc_code.py:575:            return executer_bloc(instruction.body if ev(instruction.test, env)
./tools/bloc_code.py:585:                signal = executer_bloc(instruction.body, env)
./tools/bloc_code.
… [535 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'outillage consignes N4 pour préparer la nuit

- **bash** `{"command": "sed -n '1,160p' tools/evaluer_consignes.py 2>/dev/null; echo \"===\"; grep -rln \"consigne\" reports/*.md tools/*.py | head -20; echo \"---\"; ls -lh data/ | grep -i \"consigne\\|instruction\"", "description": "Inspect short-instruction evaluation tooling"}`

  ```
#!/usr/bin/env python3
import json, pathlib, sys
from tools.generer_natif import charger, generer

def main():
    m,_=charger(sys.argv[1] if len(sys.argv)>1 else '/tmp/drave-n0-consignes.pt','cpu')
    ps=[json.loads(l) for l in pathlib.Path('data/consignes_val.jsonl').read_text().splitlines() if l.strip()]
    bons=[]; det=[]
    for p in ps:
        prompt=f"Q: {p['q']}\nR:"
        b=generer(m,prompt,32)
        txt=b[len(prompt.encode()):].decode('utf-8','replace').strip()
        ok=txt.startswith(p['r'])
        bons.append(ok); det.append({"q":p['q'],"attendu":p['r'],"obtenu":txt,"ok":ok})
    out={"tenus":f"{sum(bons)}/{len(ps)}","details":det}
    pathlib.Path('reports/native-consignes.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+"\n")
    print(json.dumps({"tenus":out["tenus"]},indent=1))
if __name__=='__main__': main()
===
reports/campagne-benefices.md
reports/fiche-modele-natif.md
reports/INDEX.md
reports/inventaire-donnees-entrainement.md
reports/rapport-a2.6-tete-q8.md
reports/rapport-audit-attachement.md
reports/rapport-c8-peripherie.md
reports/rapport-coherence-docs-2.md
reports/rapport-coherence-docs.md
reports/rapport-coherence-fiches.md
reports/
… [539 caractères tronqués]
  ```

- **bash** `{"command": "git show --stat b44dce54e | head -30; echo \"---\"; git show --stat 53e548c25 | head -25; echo \"---\"; python3 tools/taille_documents.py 2>&1 | tail -5", "description": "Inspect recent commit file patterns and doc budgets"}`

  ```
commit b44dce54e3535bf0d68d4bddb8c50d5d8e920c07
Author: Stéphane <stephane@localhost>
Date:   Mon Dec 14 15:04:16 2026 -0500

    A5.4 — troisième retest : 1-3.1 débloquée, les 3 cartes joignables saines (0xA5A501E6), lien down (carrier 0)

 docs/pilotage/en-cours.md                          |   4 +-
 journal/2026-12-14/README.md                       |   7 +-
 journal/2026-12-14/distribue.md                    |   2 +-
 journal/2026-12-14/mesures.md                      |   6 +-
 journal/2026-12-14/modele.md                       |   2 +-
 journal/2026-12-14/moteur.md                       |   2 +-
 journal/2026-12-14/portes.md                       |   2 +-
 journal/README.md                                  |   2 +-
 journal/sessions/MANIFEST.md                       |   4 +-
 .../c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md | 326 +++++++++++++++++++++
 .../rapport.md                                     |  69 ++++-
 reports/rapport-usb-4-liens.md                     |  19 ++
 reports/usb-4-liens.json                           |  41 +++
 13 files changed, 464 insertions(+), 22 deletions(-)
---
commit 53e548c2505115a585dcf53c11b370cabf3298ab
Author: Stéphane <stephane@localhost>
… [1244 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh drave-core/target/release/drave work/n2ac/mix1024-60k.drvm 2>/dev/null; python3 -c \"import sys; sys.path.insert(0,'.'); from tools.cs import *\" 2>/dev/null; echo \"---\"; grep -n \"class Refus\\|REFUS\\|sortie\" tools/drvm_infere.py | head", "description": "Check binaries neede … [12 caractères tronqués]`

  ```
-rwxr-xr-x. 2 stephane stephane 3,3M 14 déc 00:15 drave-core/target/release/drave
-rw-r--r--. 1 stephane stephane 131M  3 nov 17:22 work/n2ac/mix1024-60k.drvm
---
35:    REFUS EXPLICITE. Ce moteur n'implémente qu'un profil (`defaut`). Un manifeste
36:    qui demande `bloque` ou `flou` est REFUSÉ, pas exécuté autrement : un moteur
166:    # la pensée : `tanh(thought(x) + thought_in(h0))`, h0 = la sortie des blocs
202:            print(f"REFUS RSN : RSN_LISIBLE ({exc})", file=sys.stderr)
206:            print("REFUS RSN : " + ",".join(refus), file=sys.stderr)
212:        sortie = {"schema": "drave.generation", "version": 1, "moteur": "numpy",
215:            sortie["rsn"] = rsn_info
216:        print(json.dumps(sortie, ensure_ascii=False))
  ```

- **bash** `{"command": "ls reports/ | grep -iE \"n4|consigne|instruction|sft\"; echo \"---\"; for f in reports/rapport-n4*.md reports/rapport-consigne*.md reports/rapport-native-sft.md; do [ -f \"$f\" ] && echo \"=== $f ===\" && head -40 \"$f\"; done | head -200; echo \"---\"; grep -rn \"consignes_train\\|cons … [102 caractères tronqués]`

  ```
native-consignes.json
native-sft-eval.json
rapport-n4-dessin-b.md
rapport-n4-porte-execution.md
rapport-native-consignes.md
rapport-native-sft.md
---
=== reports/rapport-n4-dessin-b.md ===
# N4 — le chemin court entraîné (dessin B) : ÷1,2 à ÷1,9 selon la profondeur, et deux corrections de mesure

> Campagne : **cerveau** · expérience : dessin **B** de N4 (« les couches basses apprennent »), et
> vérification de la chaîne torch contre le moteur qui l'a rendue lisible.
> Question : (1) entraîner les **couches basses** (LoRA sur q/k/v/o) fait-il mieux lire leur état
> qu'un adaptateur de sortie posé sur des couches **gelées** — le dessin B vaut-il mieux que le
> dessin A ? (2) — questions nées en installant le banc — les chiffres publiés sur le morceau
> **m20** étaient-ils mesurés sur un morceau « jamais vu », et le repère « modèle complet »
> (14,2342) est-il comparable à un chiffre **par morceau** ?
> Verdict : **le dessin B paie, et d'autant plus qu'on sort tôt.** À profondeur 8, sur les deux
> morceaux réellement jamais vus et **deux graines** : `lora+adaptateur` rend **203,32 / 210,44**
> contre **268,13 / 249,79** pour l'adaptateur seul sur m32 (**÷1,19 à ÷1,32**) — et **rien**
… [7590 caractères tronqués]
  ```

- **bash** `{"command": "head -3 data/consignes_train.jsonl; wc -l data/consignes_train.jsonl data/consignes_val.jsonl; cat data/consignes_val.jsonl; echo \"---\"; python3 - <<'PY'\nimport json,collections\nrows=[json.loads(l) for l in open('data/consignes_train.jsonl')]\nprint(len(rows), rows[0].keys())\nprint … [151 caractères tronqués]`

  ```
{"q": "Répète : canard", "r": "canard"}
{"q": "Mets en majuscules : lait", "r": "LAIT"}
{"q": "Écris deux fois : mouton", "r": "mouton mouton"}
 2000 data/consignes_train.jsonl
   40 data/consignes_val.jsonl
 2040 total
{"q": "Écris deux fois : tour", "r": "tour tour"}
{"q": "Mets en majuscules : désert", "r": "DÉSERT"}
{"q": "Répète : forêt", "r": "forêt"}
{"q": "Écris deux fois : neige", "r": "neige neige"}
{"q": "Écris deux fois : nuage", "r": "nuage nuage"}
{"q": "Mets en minuscules : DÉSERT", "r": "désert"}
{"q": "Écris deux fois : vent", "r": "vent vent"}
{"q": "Mets en minuscules : ÎLE", "r": "île"}
{"q": "Écris deux fois : pont", "r": "pont pont"}
{"q": "Mets en minuscules : NUAGE", "r": "nuage"}
{"q": "Répète : plage", "r": "plage"}
{"q": "Mets en minuscules : FORÊT", "r": "forêt"}
{"q": "Mets en minuscules : NEIGE", "r": "neige"}
{"q": "Écris deux fois : orage", "r": "orage orage"}
{"q": "Répète : nuage", "r": "nuage"}
{"q": "Répète : tour", "r": "tour"}
{"q": "Mets en majuscules : pont", "r": "PONT"}
{"q": "Répète : île", "r": "île"}
{"q": "Mets en majuscules : neige", "r": "NEIGE"}
{"q": "Mets en majuscules : vent", "r": "VENT"}
{"q": "Répète : pont", "r": "pont"}
{"q":
… [939 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-native-consignes.md; echo \"===\"; head -c 1500 reports/native-consignes.json; echo; echo \"--- jeu_consignes ---\"; cat tools/jeu_consignes.py", "description": "Read short-instruction N4 result and dataset generator"}`

  ```
# N4.8 — consignes courtes : 0/40 sur des mots tenus

> **Objet.** Sortir du SFT à 24 paires : 2 000 consignes procédurales (majuscules, minuscules,
> répétition, doublement) sur **50 mots**, et 40 consignes sur **10 mots tenus à l'écart**.

## Dispositif

- Modèle : `/tmp/drave-n0-prof20k-5.pt`, PPL **2,708**, converti en SFT.
- 2 000 paires d'entraînement, **800 pas**, lr 2e-4, perte sur la réponse.
- 40 paires de validation sur des **mots jamais vus**.
- Génération greedy de 32 octets.

## Résultat

| ensemble | exactitude |
|---|---:|
| entraînement (2 000) | **mémorisé** (perte 0) |
| **mots tenus (40)** | **0/40** |

## Lecture

- Le modèle **n'apprend pas la règle** « majuscules », « minuscules », « répète » : il apprend les
  **40 mots** et leurs transformations.
- Sur un mot nouveau, **0/40**.
- Ce n'est pas un problème de format : le format `Q: … / R:` est appris.
- C'est un problème de **généralisation symbolique** : le natif ne factorise pas la consigne et le mot.

## Verdict

**N4.8 — négatif** : consignes courtes, **0/40** sur mots tenus. Le SFT mémorise, il ne généralise
pas.

## Limites

- **40** paires tenues, **10** mots.
- **800 pas**, un seul lr.
- **Pas de curr
… [3320 caractères tronqués]
  ```

- **bash** `{"command": "git log --oneline -- tools/jeu_consignes.py data/consignes_train.jsonl reports/rapport-native-consignes.md | head; echo \"---\"; git log --oneline -- tools/sft_natif.py | head; echo \"--- tracked? ---\"; git ls-files data/consignes_train.jsonl data/consignes_val.jsonl data/instructions_ … [75 caractères tronqués]`

  ```
1853a65b7 N4.8 — CONSIGNES COURTES : 0/40 SUR MOTS TENUS, MÉMORISATION
---
c43781362 N4.6 — SFT MINIMAL : 24/24 VUS, 0/4 TENUS, MÉMORISATION
--- tracked? ---
  ```

### 🤖 Assistant

⏵ Recherche du « gold B13 » et de l'état de la ligne B

- **bash** `{"command": "grep -rn \"gold B13\\|gold de pensée\\|gold pensée\\|politique DRVM\" reports/*.md docs/pilotage/*.md docs/implantation/*.md 2>/dev/null | head -20; echo \"---\"; ls reports/ | grep -iE \"gold|b13|pensee\" | tail -30", "description": "Locate B13 gold and policy references"}`

  ```
reports/INDEX.md:761:| [rapport-pensee-politique-llm.md](rapport-pensee-politique-llm.md) | B13 — la politique DRVM/native : le 7B ouvre le cadenas avec la règle, pas sans |
reports/rapport-atomes-prediction.md:312:   été évalués sur le gold B13 (POS **86–89 %**, F1 syntagmes **0,79**, attachement **238/239**), mais
reports/rapport-bilan-exploitable-2.md:139:| **B13** | **`g017`**, T132/T133, le gold de pensée | le span sans label et les deux tests restent | convention tranchée, gold 200+ |
reports/rapport-cloture-sessions.md:64:| **le gold de pensée** | annotable ou non — question ouverte | [`en-cours`](../docs/pilotage/en-cours.md) « Les questions ouvertes » |
reports/rapport-file-taches.md:57:| T15 | B13 | gold 200+ : définir l'objet (gold linguistique 432 ou gold de pensée) avant d'exécuter | tools/tests/linguistique/gold_reel.* ; docs/pilotage/roadmap.md | v12 | libellé ambigu, 13 occurrences, aucune définition | grep -rn 'gold 200+' docs/pilotage | P1 |
reports/rapport-gold-452.md:274:| gold de pensée de B13 | **gold de pensée (B13)** (noté `gold B13` dans la roadmap) | 12 |
reports/rapport-gold-452.md:281:| `docs/pilotage/chantiers.md` | 3 | 0 | gold réel 452 (L) ; gold de p
… [2421 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"v14.*21\\|signature V14\\|pragmatique neuronale\\|r353\" docs/pilotage/*.md reports/*.md 2>/dev/null | head -20; echo \"---\"; grep -rn \"référents\\|rétro-traduction\" docs/pilotage/roadmap.md reports/*.md 2>/dev/null | head -20", "description": "Locate L and S remaining act … [6 caractères tronqués]`

  ```
docs/pilotage/chantiers.md:91:| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc v0** : 9 niveaux, **398 langues à 0,9687**, **gold 432 réels + 160 synthétiques** (POS 0,7544 à 320 phrases, réel 0,7657, exact 0,194, tête 0,510), **attachement tête 1,0/0,966/0,932** ; **coréférence 116 liens, CV 0,847 ± 0,051** ; cascade **0,9415 / 0,7539 / 1,0** ; **pragmatique neuronale 130 : 1,0 / 1,0 / 0,9846 / 0,9769** — elle qualifie ; **gold 432 : acte 0,9954** ; **variance du sous-type : 0,9838** ; **tirages : 0,9838 ×3 (déterministe sur ces invites)** ; **attachement v2 : exact 0,9448, top-k strict 0,9724 (137 et 141 sur 145)** ; **cibles : 1863 segments, 1624 sans cible (87,2 %)** ; **cibles 500 : 294 GN / 206 GV** ; **relation GN → GV : 221/637** ; **rôles par position : 301/322, relation 0,8195 (522/637) surévaluée** ; **correctif `par` → agent (partiel)** ; **sans `par` : chunker 3/3, S ignore** ; **cible par proximité : exact ×13** ; **candidats verbes : top-k 0,4686** ; **échecs : 94 spans (48 REL/33 SUB/13 GP), 8 cibles** | **gold réel 452** ; **porte B13** (183/183) ; la cascade mesurée | D (corpus), 
… [14072 caractères tronqués]
  ```

- **bash** `{"command": "head -80 reports/rapport-150m-lr.md 2>/dev/null | tail -50; echo \"=== porte propre recent? ===\"; grep -rn \"2,7856\\|2.7856\" reports/*.md | grep -v \"rapport-n2-porte-propre\\|rapport-etat-n2\\|rapport-porte-n2\\|rapport-n2-production\" | head -20", "description": "Check latest menti … [19 caractères tronqués]`

  ```
| 1 | 185,50 | **185,50** | 129,89 |
| 500 | 12,18 | 12,09 | 12,14 |
| 1 000 | 12,07 | 11,88 | 11,88 |
| 1 500 | 12,15 | 11,56 | 11,69 |
| 1 600 | 12,20 | **11,18** | 10,72 |
| 1 800 | 12,23 | **9,05** | 8,88 |
| 2 000 | 12,21 | **7,60** | 7,98 |
| 4 000 | 12,66 | — | — |

## Lecture

1. **C'est une transition de phase, pas une pente** : entre 1 500 et 2 000 pas, la PPL du 1e-4
   tombe de 11,56 à 7,60 (facteur 1,5) — le modèle trouve la structure des octets d'un coup.
2. **Le lr décide de la transition** : à 3e-4 la même transition n'a pas lieu sur 4 000 pas ; le
   lr plus élevé maintient le modèle hors du bassin (la PPL dérive même à la hausse). Le 2e-4
   casse, mais plus tard et plus haut.
3. **Le 3e-4 ne se transpose pas du 73 M** : c'était la recette du 73 M (PPL 4,01 à 3 000 pas) ;
   à 142 M elle ne marche pas. La taille change le lr stable — c'est la leçon à porter au plan.
4. **La comparaison 1e-4 / 3e-4 est appariée** : la PPL au pas 1 est identique au chiffre près
   (185,496), donc même initialisation ; la 2e-4 a une autre initialisation (129,888) — elle
   confirme la transition, pas la comparaison exacte.

## Les contrôles

- **Même corpus, même val épinglé, mêmes f
… [4199 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du goal et du plan de session

- **create_goal** `{"objective": "Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).", "max_goal … [15 caractères tronqués]`

> **Objectif** (create) : Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).


  ```
{"goal":{"id":"goal-cbe00923-2bf2-4740-808d-e98017e16cdd","revision":1,"objective":"Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **bash** `{"command": "mkdir -p journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741 && cat > journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md <<'EOF'\n# Plan de session — travaux non-FPGA (N6.6f, puis la nuit N2/N4)\n\n> **Mandat demandé par l'humain le 2026-12-14** : « avance sur les travaux n … [1041 caractères tronqués]`

  ```
2026-12-14 17:32 EST
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 56590 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 62457 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
    0b69f616-5c75-4c34 · terminé  · 64531 min · R0.4, R0.5, R13, R4.1–R4.3, en-cours, roadmap, backlog
      → clôture reprise par la session `22e518ee` — commit, archives, état.
    1e7ef596-93e6-45f1 · terminé  · 57097 min · docs/pilotage/` (en-cours, roadmap, chantiers, plan-travail, références), journal/` (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, tools/sessions.py, tools/ressources.py, tools/index_reports.py, tools/surveille_sessions.py, l'index git.
  ```

### 🤖 Assistant

⏵ Instantané de référence et préparation de l'implémentation N6.6f

- **bash** `{"command": "python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.rsn_atomes import charger_decomposeur, corps\ndecomp,_ = charger_decomposeur()\narts={}\nfor l in open('data/udhr/articles.jsonl',encoding='utf-8'):\n    d=json.loads(l)\n    if d.get('iso3')=='eng' and isinstance(d. … [432 caractères tronqués]`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
1 30 f22fc9c6cd4dfce3 11 0.0
2 77 17263a6a60f1c3fd 32 0.2143
3 12 67005f695e7dbee1 4 0.5
  ```

- **bash** `{"command": "sed -n '160,230p' docs/theorie/trois-mondes.md; echo \"--- index tool ---\"; python3 tools/index_reports.py --help 2>&1 | head -20; echo \"---\"; grep -n \"rapport-usb-4-liens\\|rapport-composition-sens\" reports/README.md reports/INDEX.md | head", "description": "Check theory doc tail  … [26 caractères tronqués]`

  ```
« Le meilleur des trois mondes » se mesure sur un **banc à trois colonnes**, et la composition doit
battre (ou égaler) chaque monde seul **sur sa colonne**, sans reculer sur les autres :

| colonne | tâche | référence (le monde seul) | seuil de la composition |
|---|---|---|---|
| **N** | prédire le prochain octet ; robustesse au bruit ; ouverture | le natif seul (PPL, génération) | ≤ la PPL du natif + ε ; ≥ la robustesse |
| **F** | degrés d'atomes ; taux d'`inconnu` ; calibration | le projecteur lexical seul | l'`inconnu` doit **prédire l'erreur** (courbe de fiabilité) |
| **M** | identité du sac (produit) ; identité ordonnée (hash) ; preuve (CIC) | le codec seul | **exact** : même sac → même produit ; ordre différent → hash différent ; 42/42 |

**Le critère de victoire** n'est pas « un score plus haut » : c'est **aucune régression sur les trois
colonnes, et un gain là où la composition apporte**. Si la composition ne gagne nulle part, les trois
mondes sont un vocabulaire, pas une architecture.

## 10. Ce que cela impose à la roadmap (N6)

| # | étape | mesure | contrôle |
|---|---|---|---|
| **N6.1** | **le corps exact à deux identités** : comptes + ordre + niveaux, produit prem
… [5201 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ | grep -E \"journal|index|revue|verifie\" | head -20; python3 tools/journal_auto.py --help 2>&1 | head -20", "description": "Inspect journal and verification tools"}`

  ```
index_reports.py
index_spans.py
index_texte.py
index_wiki_en.py
journal_auto.py
revue_documentation.py
verifie_backlog.py
verifie_contamination.py
verifie_en_cours.py
verifie_etat_a_jour.py
verifie_exemples.py
verifie_journal.py
verifier_bilan.py
verifier_chaine_etat.py
verifier_ci.py
verifier_faq.py
verifier_formats.py
verifier_liens_faq.py
verifier_liens.py
verifier_ocr.py
usage: journal_auto.py [-h] [--jour JOUR] [--depuis DEPUIS] [--lister]
                       [--dry-run] [--quiet]

options:
  -h, --help       show this help message and exit
  --jour JOUR      AAAA-MM-JJ (défaut : aujourd'hui)
  --depuis DEPUIS  générer chaque jour depuis cette date
  --lister         montrer les thèmes et leurs mots-clés
  --dry-run
  --quiet
  ```

### 🤖 Assistant

⏵ Refactorisation de rsn_atomes (surface) et création des blocs RSN

- **edit** `{"file_path": "tools/rsn_atomes.py", "old_string": "def corps(decomp, texte: str) -> dict:\n    \"\"\"Le corps exact + l'annotation floue d'un texte.\"\"\"\n    r = decomp.decompose(texte)\n    sequence, roles = [], []\n    comptes = {s: 0 for s, _ in ATOMES}\n    degres = {s: 0.0 for s, _ in ATOMES … [6621 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_atomes.py": file has not been read — read the file, then retry
  ```

### 🤖 Assistant

⏵ Lecture du fichier rsn_atomes avant édition

- **read** `{"file_path": "tools/rsn_atomes.py", "offset": 70, "limit": 100}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_atomes.py</path>
<type>file</type>
<content>
70:     # Même contournement que dans `sonde_atomes.py` : la boucle MWE n'avance pas quand elle
71:     # trouve une expression (DUDH art. 26) — on désactive les 57 MWE, et on le déclare.
72:     d.v14_projector.mwe_lexicon = {}
73:     return d, graphe
74: 
75: 
76: def corps(decomp, texte: str) -> dict:
77:     """Le corps exact + l'annotation floue d'un texte."""
78:     r = decomp.decompose(texte)
79:     sequence, roles = [], []
80:     comptes = {s: 0 for s, _ in ATOMES}
81:     degres = {s: 0.0 for s, _ in ATOMES}
82:     inconnus = 0
83:     contenus = 0
84:     confiances = []
85:     for i, tok in enumerate(r.tokens):
86:         l1 = r.l1_morphology[i] if i < len(r.l1_morphology) else {}
87:         l2 = r.l2_syntax[i] if i < len(r.l2_syntax) else {}
88:         l3 = r.l3_v14[i] if i < len(r.l3_v14) else {}
89:         v14 = l3.get("v14") or {}
90:         fonction = bool(l1.get("is_function"))
91:         roles.append(l2.get("role") or "?")
92:         if fonction or not v14:
93:             sequence.append(GLU)
94:             if not fonction:
95:               
… [3468 caractères tronqués]
  ```

- **edit** `{"file_path": "tools/rsn_atomes.py", "old_string": "def corps(decomp, texte: str) -> dict:\n    \"\"\"Le corps exact + l'annotation floue d'un texte.\"\"\"\n    r = decomp.decompose(texte)\n    sequence, roles = [], []\n    comptes = {s: 0 for s, _ in ATOMES}\n    degres = {s: 0.0 for s, _ in ATOMES … [6571 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_atomes.py has been updated successfully.
  ```

- **write** `{"file_path": "tools/rsn_blocs.py", "content": "#!/usr/bin/env python3\n\"\"\"rsn_blocs.py — N6.6f : le moteur exécute les blocs `identite` et `flou` sur un texte.\n\nPOURQUOI. La composition des trois mondes (N6.6e) était **outillée** par `compose_sens.py`,\npas **exécutée par le moteur** : un scri … [22372 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "def _lancer_engine(texte_fichier: str, blocs: str = \"identite,flou\",\n                   rsn: str | None = None, drvm: str = \"work/n2ac/mix1024-60k.drvm\") -> tuple[int, dict | None, str]:\n    cmd = [sys.executable, str(RACINE / \"tools/drvm_inf … [1838 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "    lignes = []\n    controles_lignes = []\n    with tempfile.TemporaryDirectory(prefix=\"rsn-blocs-\") as tmp:\n        tmp = pathlib.Path(tmp)\n        for art, texte in sorted(textes.items()):\n            f_txt = tmp / f\"art{art}.txt\"\n        … [629 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "            f_mel.write_text(melange_mots(texte, 0), encoding=\"utf-8\")\n            cm, outm, errm = _lancer_engine(str(f_mel))", "new_string": "            f_mel.write_text(melange_mots(texte, 0), encoding=\"utf-8\")\n            cm, outm, errm,  … [32 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "                \"melange_memes_degres\": melange_memes_degres,\n                \"ms_blocs\": r_in[\"durees_ms\"],\n                \"ms_engine\": round((time.perf_counter() - 0.0) * 0, 3),  # rempli plus bas\n            })\n            controles_ … [3250 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lecture des fichiers à modifier (compose_sens, drvm_infere)

- **read** `{"file_path": "tools/compose_sens.py", "offset": 25, "limit": 55}`
- **read** `{"file_path": "tools/drvm_infere.py", "offset": 180, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/compose_sens.py</path>
<type>file</type>
<content>
25: from __future__ import annotations
26: 
27: import argparse, json, pathlib, random, sys
28: 
29: RACINE = pathlib.Path(__file__).resolve().parent.parent
30: sys.path.insert(0, str(RACINE))
31: from tools.rsn_atomes import ATOMES, charger_decomposeur, corps as construire, melange_mots, melange_caracteres
32: from tools.rsn_codec import encoder, verifier, canonique, sha, produit as recalculer_produit
33: 
34: TAU_HAUT = 0.01   # mesuré (flou-calibration) : 0/2 922 basculements au-dessus de 0,02, seuil 0,01
35: 
36: 
37: def composer(decomp, texte: str) -> dict:
38:     """Le pipeline N → F → M sur un texte ; rend le document, la validation et la cohérence."""
39:     c = construire(decomp, texte)
40:     doc = encoder(c["body"], c["annotation"])
41:     refus = verifier(doc)
42:     # la cohérence : le corps est un résumé des degrés ; les deux viennent du même instrument.
43:     atomes_corps = set(doc["corps"]["atomes"])
44:     atomes_degres = {a for a, v in doc["annotation"]["degres"].items() if v > 0}
45:     # le statut Ł3 : vrai si le degré atteint τ, inconnu si le
… [2022 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py</path>
<type>file</type>
<content>
180:         ids.append(int(np.argmax(lg[-1])))
181:     return bytes(ids).decode("utf-8", "replace")
182: 
183: 
184: def main() -> None:
185:     ap = argparse.ArgumentParser()
186:     ap.add_argument("--drvm", default="work/n2ac/mix1024-60k.drvm")
187:     ap.add_argument("--prompt", default="La France est un pays")
188:     ap.add_argument("--n", type=int, default=16)
189:     ap.add_argument("--rsn", default=None, help="un document RSN à vérifier AVANT de calculer")
190:     ap.add_argument("--json", action="store_true")
191:     a = ap.parse_args()
192:     # LA PORTE DU SENS (N6.6c). Si le moteur doit émettre un RSN, il le VÉRIFIE d'abord :
193:     # un document invalide est refusé, nommé, et rien n'est calculé. L'inconnu est une
194:     # erreur, pas une extension — la règle du format, appliquée par le moteur.
195:     rsn_info = None
196:     if a.rsn:
197:         import json as _json
198:         from tools.rsn_codec import verifier as _verifier_rsn
199:         try:
200:             doc = _json.load(open(a.rsn, encoding="utf-8"))
201:         except Exception
… [985 caractères tronqués]
  ```

- **edit** `{"file_path": "tools/compose_sens.py", "old_string": "def composer(decomp, texte: str) -> dict:\n    \"\"\"Le pipeline N → F → M sur un texte ; rend le document, la validation et la cohérence.\"\"\"\n    c = construire(decomp, texte)\n    doc = encoder(c[\"body\"], c[\"annotation\"])\n    refus = ve … [2471 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/compose_sens.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/drvm_infere.py", "old_string": "    ap.add_argument(\"--rsn\", default=None, help=\"un document RSN à vérifier AVANT de calculer\")\n    ap.add_argument(\"--json\", action=\"store_true\")\n    a = ap.parse_args()\n    # LA PORTE DU SENS (N6.6c). Si le moteur doit émettre un RSN, … [4643 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification de la refonte (identité rsn_atomes, composition, moteur)

- **bash** `{"command": "python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.rsn_atomes import charger_decomposeur, corps\ndecomp,_ = charger_decomposeur()\narts={}\nfor l in open('data/udhr/articles.jsonl',encoding='utf-8'):\n    d=json.loads(l)\n    if d.get('iso3')=='eng' and isinstance(d. … [378 caractères tronqués]`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
identique: True
  ```

- **bash** `{"command": "python3 tools/rsn_blocs.py --texte \"La France est un pays souverain.\" --json 2>&1 | head -40; echo \"exit: $?\"", "description": "Test block execution on a short sentence"}`

  ```
usage: rsn_blocs.py [-h] [--texte TEXTE] [--blocs BLOCS] [--mesure]
                    [--articles ARTICLES] [--json JSON]
rsn_blocs.py: error: argument --json: expected one argument
exit: 0
  ```

- **bash** `{"command": "python3 tools/drvm_infere.py --rsn-texte \"La France est un pays souverain.\" --rsn-blocs identite,flou --json > /tmp/e1.json 2>/tmp/e1.err; echo \"code=$?\"; head -c 500 /tmp/e1.json; echo; cat /tmp/e1.err; echo \"--- inconnu ---\"; python3 tools/drvm_infere.py --rsn-texte \"x\" --rsn- … [311 caractères tronqués]`

  ```
code=0
[V14Projector] Loaded 7542 EN words, 57 MWEs
{"schema": "drave.rsn-execution", "version": 1, "moteur": "numpy", "blocs": [{"id": "identite", "kind": "identite"}, {"id": "flou", "kind": "flou"}], "rsn": {"valide": true, "sha256": "43291ff6cf5b403ec2ee816216669456c07ef98f6f8114436de55f37b8adb868", "produit": "736", "statut_l3": {"∃": "vrai", "∆": "inconnu", "∼": "vrai", "↗": "inconnu", "⊙": "vrai", "⧖": "vrai", "◇": "inconnu", "№": "inconnu", "⊕": "vrai", "⊗": "vrai", "λ": "in
--- inconnu ---
code=3
REFUS RSN : RSN_BLOC (kind de bloc inconnu : inconnu)
--- manque ---
code=3
REFUS RSN : RSN_BLOC (composition incomplète, blocs manquants : flou)
  ```

- **bash** `{"command": "python3 tools/compose_sens.py --articles 3 --json /tmp/composition-test.json 2>&1 | tail -15; echo \"--- diff vs committed (hors date) ---\"; python3 - <<'PY'\nimport json\na=json.load(open('reports/composition-sens.json'))\nb=json.load(open('/tmp/composition-test.json'))\nprint('textes … [402 caractères tronqués]`

  ```
[compose] art 1 : 30 jetons · 7 atomes · statuts {'vrai': 12, 'inconnu': 1, 'faux': 1} · valide True · cohérent True
[compose] art 2 : 77 jetons · 8 atomes · statuts {'vrai': 11, 'inconnu': 3, 'faux': 0} · valide True · cohérent True
[compose] art 3 : 12 jetons · 3 atomes · statuts {'vrai': 9, 'inconnu': 5, 'faux': 0} · valide True · cohérent True
[V14Projector] Loaded 7542 EN words, 57 MWEs

| art | jetons | atomes | vrai | inconnu | faux | inconnu (couverture) | produit (ch.) | cohérent | mélange : sac = / hash ≠ | corruption refusée |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|
| 1 | 30 | 7 | 12 | 1 | 1 | 0.000 | 11 | oui | oui / oui | oui |
| 2 | 77 | 8 | 11 | 3 | 0 | 0.214 | 32 | oui | oui / oui | oui |
| 3 | 12 | 3 | 9 | 5 | 0 | 0.500 | 4 | oui | oui / oui | oui |

contrôles : 8/8
JSON : /tmp/composition-test.json
--- diff vs committed (hors date) ---
textes identiques: True
controles identiques: True
a date 2026-11-28 b date 2026-12-14
  ```

- **bash** `{"command": "python3 tools/rsn_blocs.py --mesure --articles 3 --json /tmp/rsn-blocs-test.json 2>&1 | tail -25; echo \"exit=$?\"", "description": "Run N6.6f measurement in test mode"}`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py", line 407, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py", line 379, in main
    res = mesurer(pathlib.Path(a.json), a.articles)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py", line 273, in mesurer
    raise RuntimeError(f"article {art} : le moteur a échoué ({code1}/{code2}) : {err1} {err2}")
RuntimeError: article 1 : le moteur a échoué (0/0) :  
exit=0
  ```

### 🤖 Assistant

⏵ Correction du bruit stdout du décomposeur et relance de la mesure

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "import argparse\nimport datetime\nimport json\nimport pathlib\nimport subprocess\nimport sys\nimport tempfile\nimport time", "new_string": "import argparse\nimport contextlib\nimport datetime\nimport io\nimport json\nimport pathlib\nimport subproces … [45 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "class RefusBloc(ValueError):\n    \"\"\"Un refus nommé du moteur de blocs — `code` suit la table de `format-rsn.md` § 6.\"\"\"\n\n    def __init__(self, code: str, message: str = \"\"):\n        self.code = code\n        self.message = message\n     … [1275 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "    if entree is None:\n        if decomp is None:\n            decomp, _ = charger_decomposeur()\n        entree = instrumenter(decomp, texte)", "new_string": "    if entree is None:\n        if decomp is None:\n            decomp, _ = charger_inst … [56 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "    \"\"\"Exécute le moteur (CLI) sur des articles de la DUDH, mesure et contrôle.\"\"\"\n    decomp, _ = charger_decomposeur()", "new_string": "    \"\"\"Exécute le moteur (CLI) sur des articles de la DUDH, mesure et contrôle.\"\"\"\n    decomp, _  … [24 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/rsn_blocs.py", "old_string": "USAGE.\n  python3 tools/rsn_blocs.py --texte \"La France est un pays\" --json\n  python3 tools/rsn_blocs.py --mesure --articles 3 --json reports/rsn-blocs.json\n\"\"\"", "new_string": "USAGE.\n  python3 tools/rsn_blocs.py --texte \"La France est un  … [98 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn_blocs.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/rsn_blocs.py --mesure --articles 3 --json /tmp/rsn-blocs-test.json 2>&1 | tail -25; echo \"exit=${PIPESTATUS[0]}\"", "description": "Run N6.6f measurement again"}`

  ```
| article | jetons | atomes | produit (ch.) | hash | statuts (v/i/f) | valide | déterm. | = format-rsn | mélange : sac = / hash ≠ |
|---:|---:|---:|---:|---|---|:---:|:---:|:---:|:---:|
| 1 | 30 | 7 | 11 | `4cfe5c1924e9406d` | 12/1/1 | oui | oui | oui | oui / oui |
| 2 | 77 | 8 | 32 | `47651c6ee79ca626` | 11/3/0 | oui | oui | oui | oui / oui |
| 3 | 12 | 3 | 4 | `c3b414545fb15a22` | 9/5/0 | oui | oui | oui | oui / oui |

contrôles : 11/11 · refus : {"kind_inconnu": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_BLOC (kind de bloc inconnu : inconnu)"}, "bloc_manquant": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_BLOC (composition incomplète, blocs manquants : flou)"}, "doc_corrompu": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_HASH"}}
JSON : /tmp/rsn-blocs-test.json
exit=0
  ```

- **bash** `{"command": "python3 tools/drvm_infere.py --rsn-texte \"La France est un pays souverain.\" --json > /tmp/e1.json 2>/tmp/e1.err; echo \"code=$?\"; python3 -c \"import json;d=json.load(open('/tmp/e1.json'));print(d['schema'],d['rsn']['valide'],d['rsn']['sha256'][:16],d['trace']['hash'][:16])\"; echo \ … [82 caractères tronqués]`

  ```
code=0
drave.rsn-execution True 43291ff6cf5b403e 43291ff6cf5b403e
stderr:
  ```

### 🤖 Assistant

⏵ Extension de la porte-rsn avec l'exécution des blocs (N6.6f)

- **read** `{"file_path": "tools/porte-rsn.sh", "offset": 50, "limit": 35}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-rsn.sh</path>
<type>file</type>
<content>
50: if [ -x "$RUST_BIN" ]; then
51:   "$RUST_BIN" --rsn-doc "$T/valide.json" > /dev/null 2>&1 || { echo "  ❌ le codec Rust refuse un document valide"; exit 1; }
52:   "$RUST_BIN" --rsn-doc "$T/faux.json" > /dev/null 2> "$T/rust.err"; code=$?
53:   [ "$code" -eq 3 ] && grep -q "RSN_HASH" "$T/rust.err" || { echo "  ❌ le codec Rust n'a pas refusé (code $code)"; cat "$T/rust.err"; exit 1; }
54:   echo "  ✅ Rust : valide (code 0) et hash faux (code 3, RSN_HASH)"
55: else
56:   echo "  ⚠️ binaire Rust absent : le cas Rust est sauté (construire drave-core)"
57: fi
58: 
59: echo "=== 6. le moteur Rust : --rsn refuse AVANT le chargement ==="
60: if [ -x "$RUST_BIN" ]; then
61:   "$RUST_BIN" /nonexistent.gguf --rsn "$T/faux.json" > /dev/null 2> "$T/rust2.err"; code=$?
62:   [ "$code" -eq 3 ] && grep -q "RSN_HASH" "$T/rust2.err" || { echo "  ❌ le moteur Rust n'a pas refusé avant le chargement (code $code)"; cat "$T/rust2.err"; exit 1; }
63:   "$RUST_BIN" /nonexistent.gguf --rsn "$T/valide.json" > /dev/null 2> "$T/rust3.err" || true
64:   grep -q "RSN VALIDE" "$T/rust3.err" || { echo "  
… [344 caractères tronqués]
  ```

- **edit** `{"file_path": "tools/porte-rsn.sh", "old_string": "echo \"PORTE TENUE : 6 cas — le moteur Python et le moteur Rust refusent un RSN invalide (code 3), rendent l'identité d'un valide\"", "new_string": "echo \"=== 7. le moteur EXÉCUTE les blocs identite et flou (N6.6f) ===\"\npython3 - \"$T\" <<'PY' || … [3950 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-rsn.sh has been updated successfully.
  ```

- **bash** `{"command": "time bash tools/porte-rsn.sh 2>&1 | tail -40; echo \"exit=${PIPESTATUS[0]}\"", "description": "Run extended RSN gate"}`

  ```
=== PORTE RSN — LE MOTEUR REFUSE UN SENS INVALIDE ===
=== 1. document valide ===
  ✅ valide : le moteur tourne et rend l'identité
=== 2. hash faux ===
  ✅ refus RSN_HASH (code 3), rien n'est calculé
=== 3. fichier absent ===
  ✅ refus RSN_LISIBLE (code 3)
=== 4. fichier illisible ===
  ✅ refus RSN_LISIBLE (code 3)
=== 5. le codec Rust (parité avec Python) ===
  ✅ Rust : valide (code 0) et hash faux (code 3, RSN_HASH)
=== 6. le moteur Rust : --rsn refuse AVANT le chargement ===
tools/porte-rsn.sh: line 66: 1414785 Aborted                    (core dumped) "$RUST_BIN" /nonexistent.gguf --rsn "$T/valide.json" > /dev/null 2> "$T/rust3.err"
  ✅ Rust : refus RSN_HASH (code 3) avant tout chargement, et RSN VALIDE pour le valide
=== 7. le moteur EXÉCUTE les blocs identite et flou (N6.6f) ===
  ❌ le moteur ne compose pas
tools/porte-rsn.sh: line 82: python3 tools/drvm_infere.py: No such file or directory
exit=1
[stderr]

real	0m1,751s
user	0m1,246s
sys	0m0,257s
  ```

### 🤖 Assistant

⏵ Correction de l'appel du moteur dans la porte

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/porte-rsn.sh')\nt=p.read_text()\nt=t.replace('ENGINE=\"python3 tools/drvm_infere.py\"\\n', 'engine() { python3 tools/drvm_infere.py \"$@\"; }\\n')\nt=t.replace('\"$ENGINE\" ', 'engine ')\np.write_text(t)\nPY\ngrep -n \"ENGINE\\|eng … [167 caractères tronqués]`

  ```
82:engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou --json > "$T/exec1.json" 2> "$T/exec1.err" \
84:engine --rsn-fichier "$T/art1.txt" --rsn-blocs identite,flou --json > "$T/exec2.json" 2> "$T/exec2.err" \
104:engine --rsn-fichier "$T/art1-melange.txt" --rsn-blocs identite,flou --json > "$T/melange.json" 2> "$T/melange.err" \
120:  engine --rsn-fichier "$T/art1.txt" --rsn-blocs "$blocs" --json > /dev/null 2> "$T/bloc.err"; code=$?
130:engine --rsn "$T/corrompu.json" > /dev/null 2> "$T/cor.err"; code=$?
=== PORTE RSN — LE MOTEUR REFUSE UN SENS INVALIDE ===
=== 1. document valide ===
  ✅ valide : le moteur tourne et rend l'identité
=== 2. hash faux ===
  ✅ refus RSN_HASH (code 3), rien n'est calculé
=== 3. fichier absent ===
  ✅ refus RSN_LISIBLE (code 3)
=== 4. fichier illisible ===
  ✅ refus RSN_LISIBLE (code 3)
=== 5. le codec Rust (parité avec Python) ===
  ✅ Rust : valide (code 0) et hash faux (code 3, RSN_HASH)
=== 6. le moteur Rust : --rsn refuse AVANT le chargement ===
tools/porte-rsn.sh: line 66: 1414861 Aborted                    (core dumped) "$RUST_BIN" /nonexistent.gguf --rsn "$T/valide.json" > /dev/null 2> "$T/rust3.err"
  ✅ Rust : refus RSN_HASH (code 3) av
… [598 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération de la mesure officielle N6.6f et inspection du JSON

- **bash** `{"command": "python3 tools/rsn_blocs.py --mesure --articles 3 --json reports/rsn-blocs.json 2>&1 | tail -12; echo \"exit=${PIPESTATUS[0]}\"; echo \"--- json ---\"; cat reports/rsn-blocs.json", "description": "Generate official N6.6f measurement JSON"}`

  ```
| article | jetons | atomes | produit (ch.) | hash | statuts (v/i/f) | valide | déterm. | = format-rsn | mélange : sac = / hash ≠ |
|---:|---:|---:|---:|---|---|:---:|:---:|:---:|:---:|
| 1 | 30 | 7 | 11 | `4cfe5c1924e9406d` | 12/1/1 | oui | oui | oui | oui / oui |
| 2 | 77 | 8 | 32 | `47651c6ee79ca626` | 11/3/0 | oui | oui | oui | oui / oui |
| 3 | 12 | 3 | 4 | `c3b414545fb15a22` | 9/5/0 | oui | oui | oui | oui / oui |

contrôles : 11/11 · refus : {"kind_inconnu": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_BLOC (kind de bloc inconnu : inconnu)"}, "bloc_manquant": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_BLOC (composition incomplète, blocs manquants : flou)"}, "doc_corrompu": {"code": 3, "nomme": true, "stderr": "REFUS RSN : RSN_HASH"}}
JSON : reports/rsn-blocs.json
exit=0
--- json ---
{
 "schema": "drave.rsn-blocs",
 "version": 1,
 "date": "2026-12-14",
 "ligne": "N6.6f",
 "dispositif": {
  "outil": "tools/rsn_blocs.py",
  "moteur": "tools/drvm_infere.py --rsn-texte/--rsn-fichier --rsn-blocs",
  "blocs": [
   "identite",
   "flou"
  ],
  "tau_haut": 0.01,
  "instrument": "décomposeur Panini à graphe (7 542 mots EN, anglais)",
  "corpus": "data/udhr/articles
… [4359 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"compose_sens\\|rsn_atomes\\|rsn_codec\\|drvm_infere\\|rsn_blocs\" tools/porte-*.sh batch/*.sh bench/*.sh 2>/dev/null | head; echo \"---\"; grep -rln \"compose_sens\\|rsn_codec\" tools/porte-*.sh 2>/dev/null", "description": "Find gates touching RSN/composition"}`

  ```
tools/porte-drvm-listes.sh
tools/porte-n3-court.sh
tools/porte-n3-moteurs.sh
tools/porte-n3-route.sh
tools/porte-n3-variante.sh
tools/porte-rsn.sh
---
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Lecture de format-rsn.md avant mise à jour

- **read** `{"file_path": "docs/implantation/format-rsn.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md</path>
<type>file</type>
<content>
1: # Le format RSN v0 — le corps exact, l'annotation floue, deux identités
2: 
3: > **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
4: > blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
5: > (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
6: > du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
7: > **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
8: > [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
9: > [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
10: >
11: > **Statut** : **v0, proposition implémentée en sidecar.** Le moteur DRVM ne connaît pas encore les
12: > blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.
13: 
14: ## 1. Pourquoi un format, et pas une structure en mémoire
15: 
16: Une structure en mémoire ne se **rejoue** pas, ne se **refuse** 
… [8466 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour de la spécification format-rsn.md (N6.6f)

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "> **Statut** : **v0, proposition implémentée en sidecar.** Le moteur DRVM ne connaît pas encore les\n> blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.", "new_string": "> **Statut** : **v0, im … [514 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "| annotation dans le corps | une clé d'annotation dans `corps` | `RSN_FUITE` |\n\nC'est la règle déjà écrite pour DRVM : **l'inconnu est une erreur, pas une extension**.", "new_string": "| annotation dans le corps | une clé d'annotation … [340 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "Les nouveaux **types de blocs** (proposition, non exécutés par le moteur actuel) :\n\n| kind | rôle | entrées | sorties | nature |\n|---|---|---|---|---|\n| `identite` | calcule le corps, le produit, le hash | `v14` (degrés), `ordre`, ` … [2960 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "4. **Le sidecar n'est pas le manifeste** : tant que le moteur ne refuse pas un `rsn` invalide, le\n   format est un outil, pas une porte. La porte est N6.6.", "new_string": "4. **Le sidecar n'est pas le manifeste** : le moteur refuse un … [225 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de résultat N6.6f

- **write** `{"file_path": "reports/rapport-rsn-blocs.md", "content": "# N6.6f — le moteur DRVM exécute les blocs `identite` et `flou` : document RSN valide, trace déterministe, 11/11 contrôles\n\n> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-14\n> **Verdict** : ✅ **le moteur exécute … [10080 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-blocs.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour des index et vérifications de documentation

- **read** `{"file_path": "reports/README.md", "offset": 45, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md</path>
<type>file</type>
<content>
45: | [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | **N6.2** — la sonde des atomes est **négative** (p **0,067 / 0,334**) : `z` ne décode pas les atomes ; il faut une cible V14 **française** |
46: | [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — le format RSN v0 : **12/12** refus, 8/8 documents, corps **2,5×** le texte, encodeur **0,036 ms** ; le sidecar, pas encore la porte |
47: | [`rapport-flou-calibration.md`](rapport-flou-calibration.md) | **N6.2c** — le degré est une confiance de **présence** (τ_haut **0,01**, 0/2 922 au-dessus de 0,02) ; l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité (ρ **0,19**) |
48: | [`rapport-v14-francais.md`](rapport-v14-francais.md) | **N6.3a** — la cible V14 **française** : **2 265** mots par projection parallèle, corr. **0,21**, MRR **0,044** contre 0,029, **p 0,013** ; ⧖ a appris le temps |
49: | [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — le lexique élargi : **22 999** mots, couverture **90,4 %** (contre 57,4 %), corr. **0,346** (contre 0,209), MRR **2,3×** le hasard, 
… [6634 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/index_reports.py && git diff --stat reports/INDEX.md | cat; echo \"---\"; python3 tools/revue_documentation.py 2>&1 | tail -30", "description": "Regenerate report index and run doc review"}`

  ```
1064 fiches → reports/INDEX.md
 reports/INDEX.md | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
---
  revue de documentation · 1067 fiche(s) · 1551 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1066 fichiers, le disque en a 1067
     · compteurs : en-cours.md dit 1550 JSON, le disque en a 1551
  ```

### 🤖 Assistant

⏵ Préparation des mises à jour d'état et de roadmap

- **bash** `{"command": "date '+%Y-%m-%d %H:%M %Z'; python3 - <<'PY'\ntxt=open('docs/pilotage/roadmap.md').read().splitlines()\nfor i,l in enumerate(txt):\n    if l.startswith('| **N6**'):\n        print('LINE',i+1,'LEN',len(l))\n        print('TAIL:', l[-900:])\n    if l.startswith('| **N — le natif**'):\n     … [130 caractères tronqués]`

  ```
2026-12-14 17:36 EST
LINE N 52 LEN 771
TAIL: les trois mondes (N6)** | 🔬 **N6.1** : le corps à deux identités (sac **8/8**, ordre **8/8**, `inconnu` → WER **ρ 1,0**) ; N0/N1 mesurés, **N0.3b close**, **N3 couvert** (22 portes) ; **N2** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** partiel (consigne courte **24/24 vus, 0/4 tenus**) ; **N5 est gelé** ; **session Mémoire & pont close le 13/12** (`9a4f27c3` : N5-k, pont FR, sonde 3B — trois fiches, trois JSON) | **le critère du palier 1 à réécrire** (banc mesuré : 0,715/0,539 contre 0,188/0,067 ; 0/3 de cohérence) ; la **porte propre est outillée** (`porte-n2.sh`, 2,7856) ; **N6.6f** ; le 142 M q28 candidat |
LINE 201 LEN 3640
TAIL: s/rapport-chef-v14-mots.md)) : le plafond est l'information, pas la lecture ; **N6.5** le port `langue` + généalogie ; **N6.6** le banc à trois colonnes est **assemblé** ([fiche](../../reports/rapport-banc-trois-mondes.md)) ; **N6.6c** : la **porte RSN** est **tenue** (4/4, code 3) ([fiche](../../reports/rapport-porte-rsn.md)) ; **N6.6e** : la **composition est exécutée** (M → F → N, **8/8** contrôles) ([fiche](../../reports/r
… [1016 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_en_cours.py 2>&1 | tail -10; echo \"---\"; grep -n \"N6.6d\\|N6.6f\\|1066\\|1550\" docs/pilotage/en-cours.md", "description": "Check state verification and lines to update"}`

  ```
en-cours · 1986 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
---
81:| fichiers / JSON de résultats | **1066** / **1550** | `reports/*.md` / `reports/*.json` |
106:OCR **français** (décomposeur anglais). **N6.6d** : la **parité Rust** de la porte RSN est un chantier à part — `drave-core` est **std-seul** (aucune dépendance, par choix) ; il faut y porter un **SHA-256** et un **grand entier** purs, plus le JSON canonique : multi-heures, à planifier.
  ```

### 🤖 Assistant

⏵ Ajout du résultat N6.6f dans les index, l'état et la roadmap

- **edit** `{"file_path": "reports/README.md", "old_string": "| [`rapport-composition-sens.md`](rapport-composition-sens.md) | **N6.6e** — la composition **exécutée** : un texte → M (produit, hash) → F (degrés, statut Ł3, inconnu) → N (la porte) ; **8/8** contrôles (mélange, corruption, non-sens) |", "new_strin … [523 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**Mis à jour : 2026-12-14, 13 h 50 HNE (nuit close : Listes et Mémoire & pont **closes** ; A6.2 **clos** ; passe **96/98** ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 carte … [2306 caractères tronqués]`

  ```
en-cours · 2051 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2051 mots > budget 2 000
---
3:**Mis à jour : 2026-12-14, 17 h 36 HNE (A6.2 **clos** ; **N6.6f** : le moteur exécute les blocs `identite`/`flou`, 11/11 ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 067 f. / 1 551 JSON**)**
41:**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` produit un document RSN **valide**, **identique au codec** (`4cfe5c19…` sur l'article 1) et à la composition N6.6e ; le mélange garde le produit et change le hash ; **11/11 contrôles** (`RSN_BLOC` pour kind inconnu ou bloc manquant, `RSN_HASH` pour un document corrompu, code 3) ; porte `porte-rsn` **8 cas** (8 s) ([fiche](../../reports/rapport-rsn-blocs.md)).
98:| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N6.6f fait** (le moteur exécute `identite`/`flou`, 11/11 ; reste la section `rsn` du manifeste, le moteur Rust, le chef `v14`) ; **le palier 1** (corpus épinglé) ; la porte propre (0,29) ; **N4** |
108:OCR **français** (d
… [223 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/roadmap.md')\nt=p.read_text()\nold=\" ; **N6.6f** ; le 142 M q28 candidat |\"\nnew=\" ; **N6.6f fait** (le moteur exécute `identite`/`flou`, 11/11) ; reste la section `rsn` du manifeste, le moteur Rust, le chef `v14` ; le … [1384 caractères tronqués]`

  ```
revue de documentation · 1067 fiche(s) · 1551 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "sed -n '39,47p' docs/pilotage/en-cours.md", "description": "Inspect en-cours lines to trim"}`

  ```
## Ce qui est en cours

**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` produit un document RSN **valide**, **identique au codec** (`4cfe5c19…` sur l'article 1) et à la composition N6.6e ; le mélange garde le produit et change le hash ; **11/11 contrôles** (`RSN_BLOC` pour kind inconnu ou bloc manquant, `RSN_HASH` pour un document corrompu, code 3) ; porte `porte-rsn` **8 cas** (8 s) ([fiche](../../reports/rapport-rsn-blocs.md)).

**A5.4 — 3/4 JTAG, 3 cartes saines, lien down (14/12).** **3/4** FT232H (`1-3.1`, `1-3.3`, `1-3.4`) ; `1-3.2` échoue sur le port 2 du hub (« câble ? »). Les **3 cartes joignables sont saines** : `1-3.1`, `1-3.3`, `1-3.4` = **0xA5A501E6** (TX stable ; `1-3.1` débloquée). NIC **carrier 0** (down/up, forçage 40G : rien) ; optique `p6p1` **2/4**, `p6p2` **3/4**. Reste : câble `1-3.2`, sens **NIC→FPGA**, **DAC/CDR**. [USB](../../reports/rapport-usb-4-liens.md) · [NIC](../../reports/rapport-nic-40g-hauru.md) · [40G](../../reports/rapport-ring-40g-phy.md).
[40G](../../reports/rapport-ring-40g-phy.md).
[NIC](../../reports/rapport-nic-40g-hauru.md) · [rig](../../reports/rapport-rig-acces-jta
… [379 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold=\"**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` produit un document RSN **valide**, **identique au codec** (` … [1098 caractères tronqués]`

  ```
en-cours · 2023 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2023 mots > budget 2 000
  ```

- **bash** `{"command": "sed -n '96,120p' docs/pilotage/en-cours.md", "description": "Inspect en-cours tail for trimming"}`

  ```
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N6.6f fait** (le moteur exécute `identite`/`flou`, 11/11 ; reste la section `rsn` du manifeste, le moteur Rust, le chef `v14`) ; **le palier 1** (corpus épinglé) ; la porte propre (0,29) ; **N4** |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : la table est **gelée et committée avant les runs** (sha256 `737a72d6…`) et le pont est
mesuré sur **7 textes OCR anglais** (0,511, p 0,0005) — reste la déclaration par un **tiers** et les
OCR **français** (décomposeur anglais). **N6.6d** close (parité Rust 12/12, porte 6/6).
**Listes** : clos — la qualité suit le **pas d'apprentissage** (~5,5e-4 ; au-dessus, le dense diverge) ; le format vit par le **bus**.
**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4 ; N6.6f **fait** (reste la section `rsn` du
… [972 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` rend un document **valide**, **identique au codec** ( … [1281 caractères tronqués]`

  ```
en-cours · 2002 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2002 mots > budget 2 000
  revue de documentation · 1067 fiche(s) · 1551 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     · AGENTS.md : 1212 mots > budget 1200 (T0)
     · docs/pilotage/en-cours.md : 2002 mots > budget 2000 (T0)
     · docs/README.md : 1093 mots > budget 1000 (T1)
     · docs/theorie/carte.md : 1117 mots > budget 1100 (T1)
     · reports/README.md : 4236 mots > budget 2800 (T1)
     · T0 : 4410 mots (AGENTS + en-cours + une tâche) > budget 4 000
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"(le moteur exécute `identite`/`flou`, 11/11 ; reste section `rsn`, moteur Rust, chef `v14`)\", \"(le moteur exécute `identite`/`flou`, 11/11 ; reste `rsn`, Rust, v14)\")\np.wr … [161 caractères tronqués]`

  ```
en-cours · 1999 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1067 fiche(s) · 1551 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Exécution des portes et tests liés (RSN, docs, état, sessions)

- **bash** `{"command": "for g in porte-rsn porte-etat porte-sessions; do echo \"=== $g ===\"; timeout 300 bash tools/$g.sh 2>&1 | tail -5; echo \"code=${PIPESTATUS[0]}\"; done", "description": "Run RSN, state and sessions gates"}`

  ```
=== porte-rsn ===
  ✅ identite et flou exécutés : document valide, déterministe, identique au codec (N6.1a)
  ✅ mélange : même produit, hash différent, mêmes degrés
=== 8. les refus des blocs (N6.6f) ===
  ✅ kind inconnu (RSN_BLOC) et bloc manquant (RSN_BLOC) refusés (code 3) ; document corrompu refusé (RSN_HASH)
PORTE TENUE : 8 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flou sur un texte et trace l'identité
code=0
=== porte-etat ===
  ✅ état court, structuré, multi-session et reprenable
  état · dernier fait b44dce54e · dernier état b44dce54e
  ✅ aucun fait commité après le dernier état
  ✅ autotest : 6 cas, dont 3 refus attendus et 3 passes
✅ porte état verte : aucun fait commité après le dernier état
code=0
=== porte-sessions ===
autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md : heartbeat illisible
  ❌ plan actif non listé dans en-cours : 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
code=1
  ```

- **bash** `{"command": "python3 tools/rsn_codec.py --autotest 2>&1 | tail -4; echo \"code=${PIPESTATUS[0]}\"; python3 tools/verifie_backlog.py 2>&1 | tail -3; echo \"code=${PIPESTATUS[0]}\"; python3 tools/verifier_schemas.py 2>&1 | tail -3; echo \"code=${PIPESTATUS[0]}\"; python3 tools/verifie_journal.py 2>&1  … [96 caractères tronqués]`

  ```
✅ fuite              attendu ['RSN_CLE', 'RSN_FUITE'] · obtenu ['RSN_CLE', 'RSN_FUITE']
  ✅ aller-retour canonique

autotest · 12/12 refus conformes · aller-retour ok
code=0
  ❌ A5.4 : l'index dit « bloquée », la fiche dit « en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) »

❌ 2 erreur(s) — le graphe ment.
code=1
  schémas · 479 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
code=0
  journal · 72 jour(s) · 299 session(s) · 3707 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
code=0
  ```

- **bash** `{"command": "grep -n \"drvm_infere\" tools/porte-drvm-listes.sh tools/porte-n3-court.sh tools/porte-n3-moteurs.sh tools/porte-n3-route.sh tools/porte-n3-variante.sh | head -20", "description": "Check how other gates use the engine"}`

  ```
tools/porte-drvm-listes.sh:53:from tools.drvm_infere import charger, logits as logits_np
tools/porte-drvm-listes.sh:123:from tools.drvm_infere import charger, logits
tools/porte-n3-court.sh:107:from tools.drvm_infere import charger, logits
tools/porte-n3-moteurs.sh:5:# service, avec cache KV) et le numpy (`drvm_infere.py`, le « 0 dépendance
tools/porte-n3-moteurs.sh:57:from tools.drvm_infere import charger, logits
tools/porte-n3-route.sh:133:from tools.drvm_infere import charger
tools/porte-n3-variante.sh:103:from tools.drvm_infere import charger, logits
  ```

### 🤖 Assistant

⏵ Correction du heartbeat et du lien session↔en-cours

- **bash** `{"command": "sed -n '65,90p' tools/sessions.py; echo \"---\"; sed -n '205,240p' tools/sessions.py; echo \"=== porte-sessions ===\"; cat tools/porte-sessions.sh | head -40", "description": "Inspect session heartbeat parsing and en-cours requirement"}`

  ```
("prochaine", "prochaine action"), ("etat", "état")):
        if cible not in champs and alias in champs:
            champs[cible] = champs[alias]
    sid = champs.get("session") or chemin.parent.name
    per = [x.strip().strip("`") for x in re.split(r"[,;]", champs.get("périmètre", "")) if x.strip()]
    fic = [x.strip().strip("`") for x in re.split(r"[,;]", champs.get("fichiers réservés", "")) if x.strip()]
    hb = champs.get("heartbeat", "")
    heartbeat = None
    age = None
    try:
        brut = re.sub(r"\s*(HAE|EDT|EST|UTC[−-]?[0-9]+)\s*$", "", hb).strip()
        if "T" in brut:
            heartbeat = datetime.fromisoformat(brut)
        else:
            heartbeat = datetime.strptime(brut, "%Y-%m-%d %H:%M")
        age = (datetime.now() - heartbeat).total_seconds() / 60.0
    except Exception:
        pass
    return {"id": sid, "chemin": chemin, "champs": champs, "perimetre": per,
            "fichiers": fic, "heartbeat": heartbeat, "age": age,
            "etat": _cle(champs.get("état", ""))}


def decouvrir(racine: Path) -> list[dict]:
    base = racine / SESSIONS
    plans = []
---
                    if fa == fb:
                        erreurs.append(f"fichier r
… [1896 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py 2>&1 | head -30", "description": "See full backlog validation output"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4
  ❌ A5.4 : statut « en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) » hors vocabulaire
  ❌ A5.4 : l'index dit « bloquée », la fiche dit « en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) »

❌ 2 erreur(s) — le graphe ment.
  ```

- **bash** `{"command": "grep -n \"def ids_en_cours\" -A25 tools/sessions.py; sed -i 's/2026-12-14 17:40 HNE/2026-12-14 17:36 EST/' journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md; grep Heartbeat journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md", "description": "Inspect en-cours sessi … [33 caractères tronqués]`

  ```
99:def ids_en_cours(racine: Path) -> list[str]:
100-    p = racine / ETAT
101-    if not p.exists():
102-        return []
103-    texte = p.read_text(encoding="utf-8")
104-    return re.findall(r"^###\s+Session\s+`?([A-Za-z0-9_.-]+)`?", texte, re.M)
105-
106-
107-def sections_en_cours(racine: Path) -> list[dict]:
108-    p = racine / ETAT
109-    if not p.exists():
110-        return []
111-    texte = p.read_text(encoding="utf-8")
112-    m = re.search(r"Mis à jour\s*:\s*(\d{4}-\d{2}-\d{2}),\s*(\d{1,2})\s*h\s*(\d{2})", texte)
113-    heartbeat = f"{m.group(1)} {int(m.group(2)):02d}:{m.group(3)} HAE" if m else ""
114-    morceaux = re.split(r"^###\s+Session\s+`?([A-Za-z0-9_.-]+)`?\s*—\s*(.*)$", texte, flags=re.M)
115-    out = []
116-    for i in range(1, len(morceaux), 3):
117-        sid, role, bloc = morceaux[i], morceaux[i + 1].strip(), morceaux[i + 2]
118-        champs = {}
119-        for mm in re.finditer(r"^-\s+\*\*(.+?)\*\*\s*:\s*(.*(?:\n(?![ \t]*(?:-\s+\*\*|#)).*)*)", bloc, re.M):
120-            champs[_cle(mm.group(1))] = " ".join(x.strip() for x in mm.group(2).splitlines()).strip()
121-        out.append({"id": sid, "role": role, "champs": champs,
122-               
… [214 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout de la session active dans en-cours et allègement de l'historique

- **bash** `{"command": "sed -n '12,40p' docs/pilotage/en-cours.md", "description": "View sessions block in en-cours"}`

  ```
## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût & agent local *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — les deux usages de DeepSeek, la règle de la fenêtre, l'agent local.
- **Plan** : la règle 12 et les deux compteurs ; l'agent local (Windows, session longue, routeur, préemption).
- **Ambition** : que le prix d'une tâche se lise en deux lignes, et que la nuit ne soit plus « gratuite » par convention.
- **Stratégie** : mesurer les fenêtres, corriger la règle, puis porter l'agent local sur Windows.
- **Objectif final** : deux compteurs séparés, une règle de nuit explicite
… [802 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '45,72p' docs/pilotage/en-cours.md", "description": "View old result lines in en-cours"}`

  ```
**N6.3 — le chef `v14` transfère (04/12).** Entraîné sur les états **anglais** d'un 3B, il prédit la signature V14 depuis les états **français** : **+0,390** (7 dhātu), **+0,357** (14 atomes), p 0,005 ; l'appariement mélangé tombe à −0,116 — c'est l'**article**, pas le thème ([fiche](../../reports/rapport-chef-v14-3b.md)).

**N5-contenu — la mémoire d'un jeton (04/12).** 16 classes : **0,725** (k=1), **0,156** (k=2), **0,075** (k=4) à 0,5B ; tampon **0,392** ; 3B **0,977** / **0,281** ; mots réels **0,818** / **0,193** ([fiche](../../reports/rapport-memoire-contenu.md)).

**N5-k — l'écho de la mémoire (04/12).** **r 0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; LoRA k=2 **0,791** ; tampon **0,945** ; le R² publié était l'**échelle**, pas le signal. **La taille n'achète pas la mémoire** : à gain calibré, le 3B lit **0,663** comme le 0,5B (0,618) ([fiche](../../reports/rapport-memoire-horizon.md) · [scala](../../reports/rapport-memoire-scala.md)).

**R2.1 — la désambiguïsation se joue sur la séparation des concurrents (04/12).** Concurrents **adjacents** **100 %**, **absents** **94,4 %**, **séparés** **4,4 %** (proche) / **83,4 %** (loin) ; un **filtre d'entités*
… [3614 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold_block = \"\"\"### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût & agent local *(en pause)*\n\n- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessi … [5641 caractères tronqués]`

  ```
❌ 2 anomalie(s) :
     · session « Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)* » ne dit pas « **Ambition** »
     · session « Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)* » ne dit pas « **Objectif final** »
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
code=0
  revue de documentation · 1067 fiche(s) · 1551 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"- **Ambition / objectif final** : le moteur exécute le contrat RSN, pas un script à côté ; un run de nuit lancé.\",\n \"- **Ambition** : que le moteur exécute le contrat RSN,  … [214 caractères tronqués]`

  ```
en-cours · 1965 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 🤖 Assistant

⏵ Vérification du diff et préparation du commit N6.6f

- **bash** `{"command": "git status --short; echo \"---\"; git diff --stat | tail -25", "description": "Review working tree before commit"}`

  ```
M docs/implantation/format-rsn.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M docs/theorie/trois-mondes.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md
 M journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md
 M reports/INDEX.md
 M reports/README.md
 M tools/compose_sens.py
 M tools/drvm_infere.py
 M tools/porte-rsn.sh
 M tools/rsn_atomes.py
 m tools/structures
?? journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/
?? reports/rapport-rsn-blocs.md
?? reports/rsn-blocs.json
?? tools/rsn_blocs.py
---
 docs/implantation/format-rsn.md                    | 47 +++++++++++----
 docs/pilotage/en-cours.md                          | 57 ++++++++++--------
 docs/pilotage/roadmap.md                           |  4 +-
 docs/theorie/trois-mondes.md                       |  1 +
 journal/sessions/MANIFEST.md                       |  2 +-
 .../c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md | 55 +++++++++++++++++
 .../rapport.md                                     | 35 ++++++++++-
 reports/INDEX.md                                   |  3 +-
 reports/README.md                                  |  1 +
 tools/compose_sens.py
… [382 caractères tronqués]
  ```

- **bash** `{"command": "git diff docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -120", "description": "Review state and roadmap diffs"}`

  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index d002a42de..5ae099fd4 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -1,6 +1,6 @@
 # En ce moment
 
-**Mis à jour : 2026-12-14, 13 h 50 HNE (nuit close : Listes et Mémoire & pont **closes** ; A6.2 **clos** ; passe **96/98** ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 066 f. / 1 550 JSON**)**
+**Mis à jour : 2026-12-14, 17 h 36 HNE (A6.2 **clos** ; **N6.6f** : le moteur exécute les blocs `identite`/`flou`, 11/11 ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 067 f. / 1 551 JSON**)**
 
 > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
 >
@@ -18,35 +18,45 @@
 >
 > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
 
+### Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)*
+
+- **Id** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — [`plan.md`](../../journal/session
… [10876 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit du résultat N6.6f

- **bash** `{"command": "git add docs/implantation/format-rsn.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/theorie/trois-mondes.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md reports/INDEX.md reports/README.md reports/rapport-rsn-blocs.md reports/rsn-blocs.json tools/compose_sens … [343 caractères tronqués]`

  ```
docs/implantation/format-rsn.md                    |  47 ++-
 docs/pilotage/en-cours.md                          |  57 +--
 docs/pilotage/roadmap.md                           |   4 +-
 docs/theorie/trois-mondes.md                       |   1 +
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md   |  13 +
 reports/INDEX.md                                   |   3 +-
 reports/README.md                                  |   1 +
 reports/rapport-rsn-blocs.md                       | 160 ++++++++
 reports/rsn-blocs.json                             | 213 +++++++++++
 tools/compose_sens.py                              |  42 +--
 tools/drvm_infere.py                               |  46 +++
 tools/porte-rsn.sh                                 |  69 +++-
 tools/rsn_atomes.py                                |  39 +-
 tools/rsn_blocs.py                                 | 416 +++++++++++++++++++++
 14 files changed, 1027 insertions(+), 84 deletions(-)
[still running after 60000ms; moved to background job bash-109]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit N6.6f

- **job_output** `{"job_id": "bash-109", "timeout_ms": 120000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 4b6242b09] N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas
 28 files changed, 4697 insertions(+), 89 deletions(-)
 create mode 100644 journal/2026-12-14/docs.md
 create mode 100644 journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 create mode 100644 journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 create mode 100644 journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 create mode 100644 reports/rapport-rsn-blocs.md
 create mode 100644 reports/rsn-blocs.json
 create mode 100644 tools/rsn_blocs.py
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Inspection du commit et des fichiers journal générés

- **bash** `{"command": "git show --stat --oneline 4b6242b09 | head -40; echo \"---\"; git status --short | head -20; echo \"---\"; git log --oneline -3", "description": "Inspect commit contents and working tree"}`

  ```
4b6242b09 N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas
 docs/implantation/format-rsn.md                    |   47 +-
 docs/pilotage/en-cours.md                          |   57 +-
 docs/pilotage/roadmap.md                           |    4 +-
 docs/theorie/trois-mondes.md                       |    1 +
 journal/2026-12-14/README.md                       |    5 +-
 journal/2026-12-14/distribue.md                    |    1 +
 journal/2026-12-14/docs.md                         |   20 +
 journal/2026-12-14/mesures.md                      |    1 +
 journal/2026-12-14/modele.md                       |    1 +
 journal/2026-12-14/moteur.md                       |    1 +
 journal/2026-12-14/portes.md                       |    1 +
 journal/README.md                                  |    1 +
 journal/THEMES.md                                  |    1 +
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md | 3301 ++++++++++++++++++++
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md   |   13 +
 .../rapport.md                                     |  247 ++
 journal/sessions/MANIFEST.md                       |  
… [1088 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation du run de nuit : analyse N2 porte propre et palier 1 q28

- **bash** `{"command": "sed -n '1,120p' reports/rapport-n2-propre.md; echo \"=== 1go ===\"; sed -n '1,100p' reports/rapport-n2-corpus-1go.md 2>/dev/null", "description": "Read clean corpus definition and 1GB corpus report"}`

  ```
# N2.h1 — Le corpus propre : la validation n'était pas tenue à l'écart, et la porte honnête vaut 3,09

> **Ligne de roadmap** : N2 · **Date** : 2026-11-01 · **Verdict** : le corpus de N2 se recopiait
> (**32,8 %** des fenêtres de validation étaient verbatim dans l'entraînement) ; dédupliqué, il
> perd **22,2 %** de son texte et la contamination tombe à **zéro**. La chaîne refaite vaut
> **3,0904** en domaine — pas 2,85 — et **16,70** sur de la littérature jamais vue : la
> porte < 2,5 est **redéfinie**, et elle est à **0,59**.

## La question

N2.d a montré que la PPL de N2 se mesurait sur un jeu où un tiers des fenêtres étaient
mémorisables (2,5862 sur les fenêtres contaminées contre 2,9795 sur les propres). La question
n'est plus « quel levier fait baisser la PPL » mais « **quel chiffre dit la vérité** ». Ce travail
construit le mètre, refait la chaîne dessus, et mesure ce que le mètre change.

## Le corpus propre — la méthode

`tools/corpus_propre.py` retire les passages répétés par **shingles de 96 octets** (hachage
roulant de Rabin-Karp, première occurrence gardée, runs ≥ 64 octets joints par `\n`), puis découpe
le texte nettoyé en **chunks contigus de 8 192 octets** dont un s
… [9040 caractères tronqués]
  ```

- **bash** `{"command": "tail -70 reports/rapport-palier1-banc.md; echo \"=== q28 sidecar ===\"; cat work/nuit-26-11/q28.pt.json 2>/dev/null; echo; ls -lh work/nuit-26-11/q28.* 2>/dev/null; echo \"=== palier1 sidecar ===\"; cat work/n2ac/mix1024-100m-palier1.pt.json 2>/dev/null | head -40", "description": "Read … [43 caractères tronqués]`

  ```
3. **Le lexique V14 n'est pas un dictionnaire général** : il ignore les mots-outils de 1–2
   lettres et beaucoup de formes fléchies (« chatte », « commune »). Le taux V14 sous-estime donc
   le français réel ; il ne vaut que pour comparer les bras.
4. **Le 50 k du corpus est contaminé** par les nombres et les fragments du wiki : il gonfle le
   34 M à 0,85 de « mots valides » alors que son texte est du bruit. La métrique historique du
   banc (`mots_valides`) ne doit plus être lue seule.
5. **Le greedy est un régime connu pour boucler** (voir [`rapport-decodage-r1.md`](rapport-decodage-r1.md)) :
   `tools/drvm_infere.py` n'implémente que lui. L'échantillonnage top-40/0,5 a été ajouté ici
   (une graine, 1 234) ; il n'est pas dans l'outil.
6. **La fenêtre du DRVM du palier 1 est 256 octets**, pas 1 024 : le sidecar dit `seq: 1024` mais
   le manifeste dit `window: 256`. À 50 octets, la fenêtre n'est pas sollicitée ; la ligne
   « fenêtre 1 024 » de la fiche du checkpoint est fausse pour ce DRVM.
7. **Le run palier 1 n'a peut-être pas vu le corpus en entier** : le sidecar (30 000 pas × lot 8 ×
   1 024) donne 245,8 M jetons, soit **0,067 époque** des 3,69 Go ; le rapport du 22/11 an
… [4758 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def main\\|add_argument\" tools/entrainer_native.py | head -50; echo \"---\"; grep -n \"compteur-suite\\|pas_cumules\\|--init\\|--decalage\" tools/entrainer_native.py | head -30; echo \"---\"; sed -n '1,80p' bench/chaine_nuit.sh 2>/dev/null", "description": "Inspect native tra … [28 caractères tronqués]`

  ```
59:def main() -> None:
61:    ap.add_argument("--corpus", default="data/corpus_fr.txt")
62:    ap.add_argument("--pas", type=int, default=200)
63:    ap.add_argument("--seq", type=int, default=128)
64:    ap.add_argument("--lot", type=int, default=8)
65:    ap.add_argument("--lr", type=float, default=3e-4)
66:    ap.add_argument("--device", default="cuda")
67:    ap.add_argument("--sortie", default="/tmp/drave-n0.pt")
68:    ap.add_argument("--drvm", default="/tmp/drave-n0.drvm")
69:    ap.add_argument("--graine", type=int, default=1)
70:    ap.add_argument("--dim", type=int, default=224, help="d_model (224 = 11,47 M ; 296 = 21,65 M)")
71:    ap.add_argument("--expert-hidden", type=int, default=288,
73:    ap.add_argument("--positions-aleatoires", type=int, default=0,
75:    ap.add_argument("--canal", default=None, help="fichier de classes de structure (1 par octet)")
76:    ap.add_argument("--val", default=None,
78:    ap.add_argument("--epingle", default="reports/corpus-epingle.json",
80:    ap.add_argument("--compteur-suite", action="store_true",
83:    ap.add_argument("--decalage", type=int, default=0,
85:    ap.add_argument("--init", default=None,
87:    ap.add_argument("--tet
… [2069 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'origine du corpus propre et du banc palier 1

- **bash** `{"command": "cat reports/corpus-propre.json 2>/dev/null | head -60; echo \"--- head corpus_propre ---\"; head -c 400 data/corpus_propre/train.txt; echo; echo \"--- head wiki_mix val ---\"; head -c 400 data/wiki_mix/propre/val.txt; echo; echo \"--- wiki_fr propre ---\"; ls -lh data/wiki_fr/propre/ 2> … [131 caractères tronqués]`

  ```
{
 "source": "data/corpus_fr.txt",
 "source_octets": 4633889,
 "source_sha256": "1e39f1a8aeac403d7b7ff5adc598fd8dd14233287707d5849a37c3e667f145d4",
 "methode": {
  "deduplication": "shingles de Rabin-Karp (base 257, mod 2^61−1), première occurrence gardée, runs gardés ≥ 64 octets, joints par \\n",
  "fenetre_shingle": 96,
  "chunk_octets": 8192,
  "split": "un chunk sur 20 en validation, le suivant sur 20 en test"
 },
 "propre_octets": 3605306,
 "deduplication": {
  "retires": 1029993,
  "runs": 1411,
  "plus_long_run": 540086,
  "retires_pct": 22.23
 },
 "train_octets": 3244858,
 "val_octets": 180224,
 "test_octets": 180224,
 "chunks": {
  "train": 397,
  "val": 22,
  "test": 22
 },
 "sha256": {
  "train": "8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71",
  "val": "d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57",
  "test": "566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531"
 },
 "contamination": {
  "validation": {
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "test": {
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  }
 },
 "plus_longue_repetition_val_train": 0,
 "licence": "corpus local, licence à vér
… [2055 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' work/palier1-banc/banc.py; echo \"---\"; grep -n \"def \\|prompts\\|PROMPT\\|200\\|50\" work/palier1-banc/banc.py | head -40", "description": "Inspect palier 1 bank script"}`

  ```
#!/usr/bin/env python3
"""banc.py — le banc du palier 1 : 50 octets sur 3 prompts, greedy et échantillonnage.

POURQUOI. Le critère du palier 1 (docs/pilotage/natif-plan.md § 2) est
« 50 octets cohérents sur 3 prompts ; répétition ≤ 3 ». Ce script le mesure sur
le DRVM du palier 1 (73,37 M) et sur le 34 M de référence (`drave-n0-rope`,
`mix1024-60k`), avec deux contrôles négatifs : mêmes architectures à poids
aléatoires, et un échantillonneur unigramme d'octets du corpus (aucune structure).

MOTEUR. `tools/drvm_infere.py` (numpy seul) : on réutilise `charger` et `logits`
tels quels ; le greedy est identique à `greedy()` du module. L'échantillonnage
top-k/température est ajouté ici (le module ne fait que le greedy) pour mesurer
le régime que le rapport r1 dit meilleur.

MESURES. UTF-8 (strict et octets invalides hors troncature finale), mots valides
(lexique V14 23 k et 50 k formes du corpus), répétition (trigrammes de mots,
comme tools/banc_generation.py ; plus long segment répété ; plus long cycle
consécutif ; n-grammes de mots), grammaticalité (GV, GN, ciment, attaches via
tools/banc_grammaticalite.py).

Usage :
  python3 work/palier1-banc/banc.py --sortie work/palier1-banc/mesur
… [4910 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/banc_generation.py; echo \"=== grammaticalite ===\"; sed -n '1,60p' tools/banc_grammaticalite.py", "description": "Inspect generation and grammaticality bench tools"}`

  ```
#!/usr/bin/env python3
"""banc_generation.py — le banc de génération du modèle natif (diagnostic, pas un produit).

POURQUOI. Le modèle natif (`drave-n0`, 34 M) a une PPL de 2,40 mais l'archive dit
« cohérent 12 octets puis dérive ». Ce banc mesure ce que la PPL ne dit pas : sur
20 prompts fixes et trois réglages, la **qualité du texte produit** (mots réels,
diversité, répétition), la **vitesse** et la **mémoire**, avec un **contrôle
aléatoire** (la même architecture, poids au hasard) — sans lui, aucun chiffre ne
se lit.

CE QU'IL MESURE, PAR RÉGLAGE.
  - `octets` / `secondes` / `octets_s` : le débit de génération (byte-level) ;
  - `mots` : les mots décodés (UTF-8 avec remplacement) ;
  - `mots_valides` : la fraction des mots présents dans le vocabulaire du corpus
    (`data/wiki_mix/propre/train.txt`, les 50 000 formes les plus fréquentes) —
    le proxy de « ce sont des mots français » ;
  - `distinct_2` : la diversité (les bigrammes de mots distincts / total) ;
  - `repetition` : le plus grand nombre d'occurrences d'un trigramme (la dérive) ;
  - `echo` : la fraction du prompt recopiée telle quelle (greedy la produit souvent).

LE CONTRÔLE NÉGATIF. `--aleatoire` : la même archi
… [4550 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des générateurs torch et du JSON palier 1

- **bash** `{"command": "sed -n '90,200p' tools/banc_generation.py; echo \"=== generer_natif ===\"; sed -n '1,160p' tools/generer_natif.py", "description": "Inspect torch generation loop and caching"}`

  ```
return m


def vocabulaires(limite: int = 50_000) -> set[str]:
    """Les `limite` formes les plus fréquentes du corpus (le vocabulaire de référence)."""
    if not CORPUS.exists():
        return set()
    c = collections.Counter()
    with CORPUS.open("r", encoding="utf-8", errors="replace") as f:
        for ligne in f:
            c.update(ligne.split())
    return {m for m, _ in c.most_common(limite)}


def normaliser(mot: str) -> str:
    return mot.strip(".,;:!?«»\"'()[]{}…").lower()


def mesurer(texte: str, prompt: str, vocab: set[str]) -> dict:
    """Le texte **entier** (prompt + génération) ; l'echo se mesure sur la partie générée."""
    mots = [normaliser(m) for m in texte.split() if m.strip()]
    mots = [m for m in mots if m]
    valides = sum(1 for m in mots if m in vocab) / max(1, len(mots))
    bigrammes = list(zip(mots, mots[1:]))
    distinct_2 = len(set(bigrammes)) / max(1, len(bigrammes))
    trigrammes = collections.Counter(zip(mots, mots[1:], mots[2:]))
    repetition = max(trigrammes.values()) if trigrammes else 0
    # l'écho : la fraction des mots **générés** qui recopient le prompt
    generes = texte[len(prompt):] if texte.startswith(prompt) else texte
… [6870 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-banc.json'))\nprint(list(d.keys()))\nprint(json.dumps(d.get('critere'),ensure_ascii=False))\nfor k,v in d.get('modeles',{}).items():\n    print(k, list(v.keys())[:20])\n    print(' agregat', json.dumps(v.get('agregat'),ens … [84 caractères tronqués]`

  ```
['schema', 'version', 'date', 'critere', 'dispositif', 'modeles', 'controle_moteur', 'restes_session', 'verdict']
"50 octets cohérents sur 3 prompts ; répétition ≤ 3"
palier1_73m ['drvm', 'role', 'chargement_s', 'parametres', 'ppl_val', 'architecture', 'impls', 'regimes']
 agregat null
reference_34m ['drvm', 'role', 'chargement_s', 'parametres', 'ppl_val', 'architecture', 'impls', 'regimes']
 agregat null
controle_aleatoire ['drvm', 'role', 'architecture', 'regimes']
 agregat null
controle_unigramme ['role', 'regimes']
 agregat null
  ```

- **bash** `{"command": "ls -lh data/corpus_repo.txt data/corpus_repo_propre/* data/corpus_fr_train.txt data/corpus_fr_val.txt 2>/dev/null | head -20; echo \"---\"; grep -rn \"corpus_repo\" reports/*.md | head -10; echo \"---\"; cat tools/porte-n2.sh | head -60", "description": "Check larger clean corpora and N … [15 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 4,2M 28 oct 12:45 data/corpus_fr_train.txt
-rw-r--r--. 1 stephane stephane 227K 28 oct 12:45 data/corpus_fr_val.txt
-rw-r--r--. 1 stephane stephane 472K  1 nov 07:11 data/corpus_repo_propre/dev.txt
-rw-r--r--. 1 stephane stephane 256K  1 nov 07:11 data/corpus_repo_propre/test.txt
-rw-r--r--. 1 stephane stephane 4,7M  1 nov 07:11 data/corpus_repo_propre/train.txt
-rw-r--r--. 1 stephane stephane 256K  1 nov 07:11 data/corpus_repo_propre/val.txt
-rw-r--r--. 1 stephane stephane 6,1M  1 nov 07:11 data/corpus_repo.txt
---
reports/inventaire-donnees-entrainement.md:33:| `data/` (corpus du dépôt) | 6,6 Go | `corpus_en.txt` 15,5 M mots ; `corpus_multi` 18,7 M ; `corpus_fr_litterature` 2,76 M ; `corpus_fr` 0,79 M ; `corpus_repo` 1,01 M | **prêt** |
reports/inventaire-donnees-entrainement.md:34:| `data/corpus_propre/`, `corpus_litt_propre/`, `corpus_repo_propre/` | 3,8 + 17 + 5,6 Mo | prose dédupliquée, splits train/val/test, **contamination 0/2 814** | **prêt** (fiches `corpus-*.json`) |
reports/inventaire-donnees-entrainement.md:63:- les splits **val/test** de `corpus_propre`, `corpus_litt_propre`, `corpus_repo_propre` ;
reports/rapport-donnees-inventaire.md:
… [5087 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse du corpus élargi N2 et des leviers restants pour la porte propre

- **bash** `{"command": "sed -n '1,140p' reports/rapport-n2-corpus-elargi.md; echo \"=== tail porte propre ===\"; tail -60 reports/rapport-n2-porte-propre.md", "description": "Read expanded clean corpus report"}`

  ```
# N2.i — Le corpus élargi : 4,84 Mo uniques au lieu de 3,24

> **Ligne de roadmap** : N2 · **Date** : 2026-11-01 · **Verdict** : élargir le corpus au dépôt
> courant (**+49 %** de texte unique, autres registres) ne fait pas baisser la PPL en domaine
> (**3,1278** sur son propre jeu ; **3,6996** sur l'ancien, contre **3,0904**) mais
> **améliore nettement la généralité** : littérature **12,93** contre **16,70**, anglais
> **33,83** contre **57,58**.

## La question

N2.h a laissé une question chiffrée : le corpus propre fait **3,24 Mo** d'entraînement, alors que
le dépôt courant en contient bien plus (recensement du 01/11 : 27,7 Mo avec les transcripts, mais
ceux-ci sont du méta-texte). La question testable sans changer de recette : **le corpus de prose
du dépôt, dédupliqué, est-il plus grand que celui du snapshot ?** Oui — 6,39 Mo bruts pour
docs+journal+rapports, 5,36 Mo uniques. Est-ce que cela fait baisser la PPL honnête ?

## Le dispositif

- **corpus** : `docs/` + `journal/` (hors `sessions/`) + `reports/`, 1 308 documents, 6,39 Mo
  bruts ; dédupliqué par les mêmes shingles de 96 octets (−16,2 %, 2 008 runs), split par chunks
  de 8 Ko → **4 836 314** octets d'entraînement, 2
… [6831 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n2ac/*.sh work/n2ac/entrainer_rope.py work/n2ac/chaine_porte.sh work/n2j/*.sh 2>/dev/null | head -30; echo \"---\"; cat work/n2ac/chaine_porte.sh 2>/dev/null; echo \"---\"; head -80 work/n2ac/entrainer_rope.py 2>/dev/null", "description": "Inspect clean gate training scripts … [2 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 1,5K  2 nov 19:56 work/n2ac/chaine_1024.sh
-rwxr-xr-x. 1 stephane stephane  661  3 nov 14:41 work/n2ac/chaine_2048_10k.sh
-rwxr-xr-x. 1 stephane stephane  669  3 nov 18:32 work/n2ac/chaine_2048_20k.sh
-rwxr-xr-x. 1 stephane stephane 1,2K  4 nov 15:26 work/n2ac/chaine_2048_2x10k.sh
-rwxr-xr-x. 1 stephane stephane  663  2 nov 21:26 work/n2ac/chaine_2048_mix.sh
-rw-------. 1 stephane stephane 1,7K  2 nov 20:30 work/n2ac/chaine_2048.sh
-rwxr-xr-x. 1 stephane stephane  944  2 nov 21:26 work/n2ac/chaine_2048_wiki.sh
-rwxr-xr-x. 1 stephane stephane  858  3 nov 13:36 work/n2ac/chaine_capacite_propre.sh
-rwxr-xr-x. 1 stephane stephane 1,3K  3 nov 03:04 work/n2ac/chaine_capacite.sh
-rwxr-xr-x. 1 stephane stephane  889  3 nov 18:22 work/n2ac/chaine_kd_60k.sh
-rwxr-xr-x. 1 stephane stephane  997  4 nov 09:44 work/n2ac/chaine_kd_controle.sh
-rwxr-xr-x. 1 stephane stephane 1,2K  4 nov 11:08 work/n2ac/chaine_kd_production_propre.sh
-rwxr-xr-x. 1 stephane stephane  865  3 nov 16:21 work/n2ac/chaine_kd_production.sh
-rwxr-xr-x. 1 stephane stephane  876  3 nov 14:45 work/n2ac/chaine_kd.sh
-rwxr-xr-x. 1 stephane stephane  656  2 nov 23:08 work/n2ac/chaine_mix2048_long.
… [6074 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/ | grep -E \"n2-(propre|corpus|capacite|fenetre|h)\" | head -30; echo \"---\"; grep -rln \"corpus_repo_propre\\|corpus_litt_propre\" reports/rapport-n2-*.md | head", "description": "List N2 corpus/capacity reports"}`

  ```
n2-capacite-fenetre.json
n2-fenetre.json
n2-hierarchie.json
n2-propre.json
rapport-n2-capacite-34m.md
rapport-n2-capacite.md
rapport-n2-capacite-reelle.md
rapport-n2-corpus-1go.md
rapport-n2-corpus-elargi.md
rapport-n2-corpus-reel.md
rapport-n2-fenetre.md
rapport-n2-fenetre-r1.md
rapport-n2-hierarchie.md
rapport-n2-propre.md
---
reports/rapport-n2-corpus-elargi.md
reports/rapport-n2-diversite.md
  ```

### 🤖 Assistant

⏵ Préparation du banc palier 1 (critère v2 + q28) et du test capacité N2

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-banc.json'))\nfor k in ('palier1_73m','reference_34m','controle_aleatoire'):\n    print(k, json.dumps(d['modeles'][k].get('architecture'), ensure_ascii=False))\nprint('dispositif', json.dumps(d.get('dispositif'), ensure_as … [187 caractères tronqués]`

  ```
palier1_73m {"d_model": 640, "early_blocks": [1, 3, 5], "expert_hidden": 640, "kind": "drave-n0", "kwta": 0.25, "n_blocks": 6, "n_experts": 8, "n_heads": 4, "thought_steps": 2, "top_k": 2, "vocab": 256, "window": 256}
reference_34m {"d_model": 384, "early_blocks": [1, 3, 5], "expert_hidden": 512, "kind": "drave-n0", "kwta": 0.25, "n_blocks": 6, "n_experts": 8, "n_heads": 4, "thought_steps": 2, "top_k": 2, "vocab": 256, "window": 1024}
controle_aleatoire {"d_model": 640, "early_blocks": [1, 3, 5], "expert_hidden": 640, "kind": "drave-n0", "kwta": 0.25, "n_blocks": 6, "n_experts": 8, "n_heads": 4, "thought_steps": 2, "top_k": 2, "vocab": 256, "window": 256}
dispositif {"moteur": "tools/drvm_infere.py (numpy, greedy) + top-k/température ajouté ici", "prompts": ["La France est", "Le chat", "Dans la ville"], "octets": 50, "graine_echantillonnage": 1234, "lexiques": {"v14": 22882, "corpus_50k": 50000}, "fenetre_max": 1024, "repetition": "trigrammes de mots (banc_generation) + plus long segment/cycle"}
--- NativeConfig ---
25:class NativeConfig:
26-    vocab: int = 256
27-    d_model: int = 224
28-    n_blocks: int = 6
29-    n_heads: int = 4
30-    expert_hidden: int = 288
31-    n_exper
… [1535 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '100,240p' work/palier1-banc/banc.py", "description": "Read palier 1 bench metric functions"}`

  ```
def plus_long_segment_repete(b: bytes) -> dict:
    """Le plus long segment (octets) qui reparaît au moins deux fois, sans chevauchement."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - L + 1):
            j = b.find(b[i:i + L], i + L)
            if j != -1:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "positions": [i, j]}
    return {"longueur": 0, "segment": "", "positions": []}


def plus_long_cycle_consecutif(b: bytes) -> dict:
    """Le plus long x tel que xx apparaisse (le cycle immédiat, la boucle du greedy)."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - 2 * L + 1):
            if b[i:i + L] == b[i + L:i + 2 * L]:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "position": i}
    return {"longueur": 0, "segment": "", "position": -1}


def occurrences_non_chevauchantes(b: bytes, seg: bytes) -> int:
    if not seg:
        return 0
    n, i = 0, 0
    while True:
        j = b.find(seg, i)
        if j < 0:
            return n
        n += 1
        i = j + len(seg)


def repetit
… [4736 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,200p' work/n2ac/entrainer_rope.py; echo \"--- q28 logs ---\"; ls work/nuit-26-11/*.log 2>/dev/null | head; ls work/n2ac/*palier1* 2>/dev/null", "description": "Read RoPE trainer tail and palier1 files"}`

  ```
pertes = [F.cross_entropy(sortie["logits"].reshape(-1, 256), y.reshape(-1))]
        if a.tetes:
            for e in sortie["early"]:
                pertes.append(F.cross_entropy(e.reshape(-1, 256), y.reshape(-1)))
        perte = sum(pertes) / len(pertes)
        opt.zero_grad()
        perte.backward()
        torch.nn.utils.clip_grad_norm_(modele.parameters(), 1.0)
        opt.step()
        pertes.append(float(perte))
        if pas % 50 == 0 or pas == 1:
            p, n = ppl(modele, val, a.seq, a.lot, a.device, n_lots=2, canal=canal_val)
            print(f"pas {pas:6d} · perte {float(perte):.4f} · PPL val {p:.3f} · "
                  f"{time.time() - t0:.0f} s", flush=True)
    p_val, n_tok = ppl(modele, val, a.seq, a.lot, a.device, n_lots=8, canal=canal_val)
    modele.eval()
    torch.save({"config": cfg.__dict__, "state": modele.state_dict()}, a.sortie)
    h = exporter_drvm(modele, a.drvm)
    res = {"modele": "drave-n0-rope", "parametres": modele.nb_parametres(),
           "corpus": a.corpus, "octets": len(data), "pas": a.pas, "seq": a.seq,
           "lot": a.lot, "lr": a.lr, "graine": a.graine, "window": a.window,
           "positions": "rope", "init": a.init,
 
… [721 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la compatibilité des poids palier 1/q28 avec RoPE et du mètre N2

- **bash** `{"command": "sed -n '1,120p' work/n2ac/rope_model.py; echo \"=== eval_longueurs.py ===\"; cat work/n2ac/eval_longueurs.py", "description": "Read RoPE model and eval script"}`

  ```
#!/usr/bin/env python3
"""rope_model.py — la variante **positions relatives** du modèle natif (R1.1/R1.2).

Le modèle de `tools/native_model.py` ajoute une **position apprise absolue** (`self.pos`) et
compte sur les positions aléatoires à l'entraînement (N2.j2) : le gain à 512 octets est réel
(÷2,1 à ÷2,4) mais c'est une **astuce d'entraînement**, pas une propriété de l'architecture.
Ce module remplace la position absolue par un **RoPE** (rotation des q/k, aucune position
apprise) : le score d'attention ne dépend plus que de l'**écart** entre positions, donc
l'extrapolation en longueur est acquise par construction.

Rien n'est modifié dans `tools/` : les blocs réutilisent les **mêmes noms de paramètres**
(`ln1`, `qkv`, `out`, `ln2`, `ffn`), ce qui permet de charger un point de contrôle absolu
comme initialisation (`strict=False`, `pos` reste inutilisé).

Usage :
  PYTHONPATH=. python3 -c "from work.n2ac.rope_model import charge_rope; ..."
"""
from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F

from tools.native_model import Block, NativeConfig, NativeModel, exporter_drvm


def rope(x: torch.Tensor, base: float = 10_00
… [5684 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"add_argument\\|mode\\|checkpoint\\|rope\" tools/porte_n2.py 2>/dev/null | head -60; echo \"---\"; ls tools/porte_n2.py; sed -n '1,80p' tools/porte-n2.sh | tail -20; grep -n \"eval_longueurs\\|--rope\\|mode\" tools/porte-n2.sh | head -30", "description": "Inspect N2 gate measur … [12 caractères tronqués]`

  ```
6:`work/n2ac/eval_longueurs.py --rope` — jamais `tools/eval_n2_propre.py`, qui charge l'architecture
7:à positions absolues et rend 8,02 sur le checkpoint de la porte (2,7856 au mètre RoPE).
30:# — la référence épinglée (le checkpoint de la porte publiée, 03/11 02:01) —
36:REF_POSITIONS = "rope"
40:TOL_REF = 0.01                 # dérive tolérée du chiffre publié (mètre ou checkpoint)
93:    cmd = [py, METER, point, "--longueurs", str(longueur), "--rope",
140:    ap.add_argument("point", nargs="?", default=REF_PT)
141:    ap.add_argument("--mode", choices=("non-regression", "chantier", "mesure"),
143:    ap.add_argument("--json", default=None)
144:    ap.add_argument("--longueur", type=int, default=1024)
145:    ap.add_argument("--seuil", type=float, default=SEUIL_CHANTIER)
146:    ap.add_argument("--non-regression", type=float, default=SEUIL_NR)
147:    ap.add_argument("--sans-controle", action="store_true")
156:        echec(f"checkpoint absent : {a.point}")
157:    if a.longueur != 1024 and a.mode != "mesure":
158:        echec(f"les seuils sont calibrés à 1 024 octets, pas à {a.longueur} : utiliser --mode mesure", 2)
181:    # — ce que la porte vérifie du checkpoint —
204:     
… [2952 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, torch\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom work.n2ac.rope_model import NativeModelRoPE\nfor nom, p in [('palier1','work/n2ac/mix1024-100m-palier1.pt'), ('q28','work/nuit-26-11/q28.pt'), ('ref', … [804 caractères tronqués]`

  ```
palier1 NativeConfig(vocab=256, d_model=640, n_blocks=6, n_heads=4, expert_hidden=640, n_experts=8, top_k=2, kwta=0.25, window=256, max_pos=2048, thought_steps=2, early_blocks=(1, 3, 5), rsn_dim=120)
  missing 0 [] unexpected 0 [] params 73366568
q28 NativeConfig(vocab=256, d_model=896, n_blocks=6, n_heads=4, expert_hidden=896, n_experts=8, top_k=2, kwta=0.25, window=256, max_pos=2048, thought_steps=2, early_blocks=(1, 3, 5), rsn_dim=120)
  missing 0 [] unexpected 0 [] params 141935400
ref NativeConfig(vocab=256, d_model=384, n_blocks=6, n_heads=4, expert_hidden=512, n_experts=8, top_k=2, kwta=0.25, window=1024, max_pos=2048, thought_steps=2, early_blocks=(1, 3, 5), rsn_dim=120)
  missing 0 [] unexpected 0 [] params 34301224
  ```

### 🤖 Assistant

⏵ Préparation des deux scripts de nuit et vérification du mode mesure de porte-n2

- **bash** `{"command": "sed -n '120,230p' tools/porte_n2.py; echo \"---\"; sed -n '230,360p' tools/porte_n2.py", "description": "Read porte-n2 measure mode internals"}`

  ```
Un mètre qui ne baisse pas sous cette entrée ne mesure pas l'ordre : c'est le contrôle
    négatif. On vérifie que c'est bien une permutation (histogramme identique) avant de mesurer.
    """
    d = tmp / "permute"
    d.mkdir()
    src = (RACINE / CORPUS / "val.txt").read_bytes()
    b = bytearray(src)
    if os.environ.get("N2_PERMUTATION") == "identite":   # auto-test du contrôle, jamais en passe
        pass
    else:
        random.Random(PERM_GRAINE).shuffle(b)
    assert sorted(b) == sorted(src), "la permutation a changé le multiensemble des octets"
    assert len(b) == len(src)
    (d / "val.txt").write_bytes(bytes(b))
    (d / "val.canal").write_bytes((RACINE / CORPUS / "val.canal").read_bytes())
    return d


def main() -> None:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("point", nargs="?", default=REF_PT)
    ap.add_argument("--mode", choices=("non-regression", "chantier", "mesure"),
                    default="non-regression")
    ap.add_argument("--json", default=None)
    ap.add_argument("--longueur", type=int, default=1024)
    ap.add_argument("--seuil", type=float, default=SEUIL_CHANTIER)
    ap.add_argument("--non-regression", type=floa
… [10831 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"analyseur\\|charger\" work/palier1-banc/banc.py | head -20; sed -n '260,420p' work/palier1-banc/banc.py", "description": "Read rest of palier 1 bench for analyser and controls"}`

  ```
10:MOTEUR. `tools/drvm_infere.py` (numpy seul) : on réutilise `charger` et `logits`
40:from tools.drvm_infere import charger, logits  # noqa: E402
69:def charger_vocab_50k(cache: pathlib.Path) -> set[str]:
83:def charger_vocab_v14() -> set[str]:
157:            vocab_50k: set[str], analyseur) -> dict:
179:    gram = mesurer_gram(complet, analyseur)
260:def run_modele(nom: str, spec: dict, vocab_v14, vocab_50k, analyseur,
264:    t, cfg, impls = charger(spec["drvm"])
280:            m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
321:    vocab_50k = charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
322:    vocab_v14 = charger_vocab_v14()
323:    analyseur = bl.Heuristique()
341:        sortie["modeles"][nom] = run_modele(nom, MODELES[nom], vocab_v14, vocab_50k, analyseur)
344:        t, cfg, impls = charger(MODELES["palier1_73m"]["drvm"])
351:                m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
378:            m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
def run_modele(nom: str, spec: dict, vocab_v14, vocab_50k, analyseur,
               regimes=("greedy", "top40_0.5")) -> dict:
    print(f"[{nom}] charg
… [7673 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '229,260p' work/palier1-banc/banc.py; echo \"---\"; python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-banc.json'))\nfor nom in ('palier1_73m','reference_34m'):\n    for reg in ('greedy','top40_0.5'):\n        ag=d['modeles'][nom]['regimes'][reg]['agregat']\n        … [318 caractères tronqués]`

  ```
def randomiser(t: dict, graine: int = 1234) -> dict:
    """Même architecture, poids au hasard (init non entraînée) : le contrôle négatif."""
    rng = np.random.default_rng(graine)
    tr = {}
    for nom, arr in t.items():
        if nom.endswith("ln1.weight") or nom.endswith("ln2.weight"):
            tr[nom] = np.ones_like(arr)
        elif nom.endswith(".bias"):
            tr[nom] = np.zeros_like(arr)
        else:
            tr[nom] = rng.normal(0.0, 0.02, arr.shape).astype(np.float32)
    return tr


def generer_unigramme(prompt: str, n: int, graine: int = GRAINE) -> bytes:
    """Contrôle sans structure : octets tirés à la fréquence du corpus (unigramme)."""
    if not hasattr(generer_unigramme, "_p"):
        freq = np.zeros(256, dtype=np.float64)
        corpus = RACINE / "data/corpus_wiki_fr_palier1/train.txt"
        with corpus.open("rb") as f:
            bloc = f.read(4 * 1024 * 1024)
        for b in range(256):
            freq[b] = bloc.count(bytes([b]))
        generer_unigramme._p = freq / freq.sum()
        generer_unigramme._rng = np.random.default_rng(graine)
    # `.astype(np.uint8).tobytes()` : `bytes(ndarray)` lirait le tampon int64
    # (8 octets par v
… [1446 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-banc.json'))\nfor nom in ('palier1_73m','reference_34m'):\n    for reg in ('greedy','top40_0.5'):\n        print('===',nom,reg)\n        for l in d['modeles'][nom]['regimes'][reg]['lignes']:\n            seg=l['plus_long_s … [312 caractères tronqués]`

  ```
=== palier1_73m greedy
' un film de Jean Bertrand et de Jean Bertrand et d'
   seg 20 ' de Jean Bertrand et' occs 2 cycle 20 ' de Jean Bertrand et'
'te de la commune de Berlin est un chanteur de la c'
   seg 8 ' de la c' occs 2 cycle 1 'm'
' de Paris et de la commune de Paris et de la commu'
   seg 24 ' de Paris et de la commu' occs 2 cycle 1 'm'
=== palier1_73m top40_0.5
" créée en 1938 par le portrait de l'architecte C"
   seg 2 'é' occs 2 cycle 2 'é'
"ine de l'année 1969 est élu à l'année 1960 et "
   seg 13 " l'année 196" occs 2 cycle 1 'n'
', comme précisément à Marseille Pays et réalis'
   seg 3 'ré' occs 2 cycle 1 'm'
=== reference_34m greedy
'a dome e don d 2 da 20 20 201 201 201 20 20 la 201'
   seg 7 ' 20 20 ' occs 2 cycle 4 ' 201'
'in de en 1 1 de a 1 la da 1 1 1  1 19 1 1 19 1 19 '
   seg 7 ' 1 19 1' occs 2 cycle 7 ' 1 19 1'
'nes d de des d d de del de dest de 1  le dest ecel'
   seg 8 ' d de de' occs 2 cycle 3 ' de'
=== reference_34m top40_0.5
'i que dé a Fin pr B fa 2  1 adere Elesest é e e '
   seg 3 'é ' occs 2 cycle 2 'es'
'oit d  done ma a e 201 a Fre e 201 himen 102 1 20 '
   seg 7 ' e 201 ' occs 2 cycle 2 'a '
'la da 1 A desie la bud. dra dailetarie dat ba ena '
… [34 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du banc « critère palier 1 v2 » (q28 vs 73M vs 34M)

- **bash** `{"command": "ls work/palier1-banc/ | head; ls reports/lexique-v14-30k.npz 2>/dev/null; head -c 100 work/palier1-banc/vocab50k.json 2>/dev/null; echo; ls -lh work/nuit-26-11/q28.pt work/n2ac/mix1024-100m-palier1.pt work/n2ac/mix1024-60k.pt", "description": "Check vocab caches and model files for benc … [3 caractères tronqués]`

  ```
banc.log
banc.py
banc-reference.log
fix_unigramme.py
merge.py
mesures.json
mesures-reference.json
parite.py
__pycache__
rejeu.py
reports/lexique-v14-30k.npz
["!", "!!", "!)", "!,", "!.", "\"", "\"\"", "\",", "\".", "\"A", "\"El", "\"ExternalData\",", "\"I",
-rw-r--r--. 1 stephane stephane 280M 22 nov 04:40 work/n2ac/mix1024-100m-palier1.pt
-rw-r--r--. 1 stephane stephane 131M  3 nov 17:22 work/n2ac/mix1024-60k.pt
-rw-r--r--. 1 stephane stephane 542M 27 nov 06:39 work/nuit-26-11/q28.pt
  ```

- **write** `{"file_path": "tools/banc_palier1_critere.py", "content": "#!/usr/bin/env python3\n\"\"\"banc_palier1_critere.py — le critère du palier 1 réécrit (v2) et mesuré sur le 142 M q28.\n\nPOURQUOI. Le critère du palier 1 disait « 50 octets cohérents sur 3 prompts ; répétition\n≤ 3 » ([docs/pilotage/natif- … [20319 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/banc_palier1_critere.py')\nt=p.read_text()\nt=t.replace(\"\"\"PONCT = string.punctuation + \"«»…—–’‘“”\"\n\"\"\", \"\"\"PONCT = string.punctuation + \"«»…—–’‘“”\"\nVOCAB_V14: set[str] = set()\nVOCAB_50K: set[str] = set()\n\"\"\") … [6491 caractères tronqués]`

  ```
syntax ok
  ```

### 🤖 Assistant

⏵ Test à blanc du banc sur CPU (8 octets, 34 M)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/banc_palier1_critere.py --modeles reference_34m --n 8 --device cpu --sortie /tmp/test-critere.json 2>&1 | tail -25; echo \"code=${PIPESTATUS[0]}\"", "description": "Smoke test palier1 criterion … [15 caractères tronqués]`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere.py", line 326
    global N
    ^^^^^^^^
SyntaxError: name 'N' is used prior to global declaration
code=1
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/banc_palier1_critere.py')\nt=p.read_text()\nt=t.replace(\"\"\"def mesurer_modele(nom: str, m, cfg: NativeConfig, role: str, reglages, analyseur,\n                   avec_controle_determinisme: bool = True) -> dict:\n\"\"\", \"\"\ … [3562 caractères tronqués]`

  ```
syntax ok
[reference_34m] chargement work/n2ac/mix1024-60k.pt …
[reference_34m/greedy] 'La France est' → 'a dome e' (0.1 s, boucle=False)
[reference_34m/greedy] 'Le chat' → 'in de en' (0.1 s, boucle=False)
[reference_34m/greedy] 'Dans la ville' → 'nes d de' (0.1 s, boucle=False)
[reference_34m/top40_0.5] 'La France est' → 'e en 20 ' (0.4 s, boucle=False)
[reference_34m/top40_0.5] 'Le chat' → 'in a : d' (0.1 s, boucle=False)
[reference_34m/top40_0.5] 'Dans la ville' → 'nes fé ' (0.1 s, boucle=False)

écrit /tmp/test-critere.json en 1.8 s
| modèle | régime | V14 gén. (200 o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |
|---|---|---:|---:|---:|---:|---:|---|---|
| reference_34m | greedy | 0.222 | 0.222 | 0 | 1 | 0.556 | 3/3 | — |
| reference_34m | top40_0.5 | 0.000 | 0.000 | 0 | 1 | 0.361 | 3/3 | refusé |
code=0
  ```

### 🤖 Assistant

⏵ Préparation de la chaîne N2 (73M/142M RoPE sur corpus propre) et finalisation du banc

- **bash** `{"command": "mkdir -p work/n2-clean-nuit && cat > work/n2-clean-nuit/chaine.sh <<'EOF'\n#!/bin/bash\n# chaine.sh — la porte propre de N2 : un modèle RoPE plus grand, initialisé sur le palier 1 / q28.\n#   bash work/n2-clean-nuit/chaine.sh <gpu> <73m|142m>\n# 73m  : 73 366 568 params, init work/n2ac/ … [2148 caractères tronqués]`

  ```
bash ok
py ok
2026-12-14 17:44:00 EST
  ```

### 🤖 Assistant

⏵ Vérification du hook d'état avant le commit de préparation

- **bash** `{"command": "sed -n '1,140p' tools/verifie_etat_a_jour.py", "description": "Read state hook logic"}`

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
… [4239 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit de pré-enregistrement du banc palier 1, puis portes liées au moteur

- **bash** `{"command": "date '+%F %T %Z'; python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nimport re, datetime\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-14 17:50 EST\", t)\nt=t.replace(\"- **Proc … [643 caractères tronqués]`

  ```
2026-12-14 17:44:15 EST
[still running after 60000ms; moved to background job bash-139]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "for g in porte-drvm-listes porte-n3-court porte-n3-moteurs porte-n3-route porte-n3-variante; do echo \"=== $g ===\"; grep -c \"cuda\" tools/$g.sh; done; echo \"---\"; head -20 tools/porte-drvm-listes.sh", "description": "Check GPU usage of related gates"}`

  ```
=== porte-drvm-listes ===
0
=== porte-n3-court ===
0
=== porte-n3-moteurs ===
0
=== porte-n3-route ===
0
=== porte-n3-variante ===
0
---
#!/bin/bash
# porte-drvm-listes.sh — le payload `liste-h` est décodable par le moteur numpy, REFUSÉ par le Rust.
#
# POURQUOI CETTE PORTE EXISTE. Le 23/11, le format `liste-h` entre dans DRVM : les trois
# matrices FFN sont rangées en préfixe partagé + écarts entropiques + valeurs int8, le reste
# en f32. Un conteneur dont le payload n'est compris que par un moteur sur deux est exactement
# le défaut que le dépôt traque depuis le 17/11 : « un manifeste à moitié compris qui s'exécute
# est un manifeste qui ment ». La porte vérifie les DEUX côtés :
#   1. le codec : support exact, valeurs à un demi-LSB, Kraft respecté ;
#   2. le moteur numpy : support == top-k, logits == la référence quantifiée (≤ 1e-3),
#      et le f32 reste intact (≤ 1e-4) ;
#   3. le moteur Rust : REFUS explicite (code 3) qui NOMME le format, pas une lecture f32 ;
#   4. le manifeste : format et sparsité déclarés, pour que la trace et l'inspection les voient.
set -u
cd "$(dirname "$0")/.."
PY=${PY:-/home/stephane/gpu-env/bin/python}
D=${D:-./drave-core/target/release/drave}
"$P
… [117 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-139", "timeout_ms": 120000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Suivi du commit de préparation en arrière-plan

- **bash** `{"command": "ps -eo pid,ppid,etime,cmd | grep -E \"git|journal|python3 tools\" | grep -v grep | head -20", "description": "Inspect running commit hook processes"}`

  ```
1386       1  4-18:36:35 /usr/lib/systemd/systemd-journald
  ```

### 👤 Utilisateur

background job bash-139 (bash: date '+%F %T %Z'; python3 - <<'PY'
from pathlib import Path
p=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')
t=p.read_text()
import re, datetime
t=re.sub(r"- \*\*Heartbeat\*\* : .*", "- **Heartbeat** : 2026-12-14 17:50 EST", t)
t=t.replace("- **Prochaine action** : N6.6f — implémenter les blocs `identite`/`flou` dans le moteur, la porte et la fiche ; puis préparer le run de nuit.",
 "- **Prochaine action** : N6.6f **fait** (commit 4b6242b09) ; nuit préparée (banc critère palier 1 v2 pré-enregistré ; chaîne porte propre 73M/142M prête) — lancer à 19 h 30.")
p.write_text(t)
PY
git add tools/banc_palier1_critere.py journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md && git commit -m "N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête" 2>&1 | tail -4) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-139"}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 8667cc6c3] N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête
 13 files changed, 1259 insertions(+), 26 deletions(-)
 create mode 100644 tools/banc_palier1_critere.py
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "git log --oneline -3; git status --short | head -10", "description": "Verify preparation commit"}`

  ```
8667cc6c3 N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête
4b6242b09 N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas
14749a2a4 journal — régénération après les essais A5.4
 m tools/structures
  ```

### 🤖 Assistant

⏵ Lancement des portes liées au moteur et test à blanc q28 sur CPU

- **bash** `{"command": "for g in porte-drvm-listes porte-n3-court porte-n3-moteurs porte-n3-route porte-n3-variante; do echo \"=== $g ===\"; timeout 600 bash tools/$g.sh 2>&1 | tail -3; echo \"code=${PIPESTATUS[0]}\"; done", "description": "Run related engine gates", "run_in_background": true}`

  ```
started background job bash-143
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. timeout 600 ~/gpu-env/bin/python tools/banc_palier1_critere.py --modeles q28_142m --controles --n 3 --device cpu --sortie /tmp/test-critere-q28.json 2>&1 | tail -25; echo \"code=${PIPESTATUS[0]}\"", "description": "Smoke … [31 caractères tronqués]`

  ```
[q28_142m] chargement work/nuit-26-11/q28.pt …
[q28_142m/greedy] 'La France est' → ' un' (0.1 s, boucle=False)
[q28_142m/greedy] 'Le chat' → ' de' (0.1 s, boucle=False)
[q28_142m/greedy] 'Dans la ville' → ' de' (0.1 s, boucle=False)
[q28_142m/top40_0.5] 'La France est' → ' co' (0.1 s, boucle=False)
[q28_142m/top40_0.5] 'Le chat' → ' de' (0.1 s, boucle=False)
[q28_142m/top40_0.5] 'Dans la ville' → ' de' (0.1 s, boucle=False)
[controle_aleatoire/top40_0.5] 'La France est' → '��v' (0.2 s, boucle=False)
[controle_aleatoire/top40_0.5] 'Le chat' → '��v' (0.1 s, boucle=False)
[controle_aleatoire/top40_0.5] 'Dans la ville' → '��\x1d' (0.1 s, boucle=False)

écrit /tmp/test-critere-q28.json en 4.7 s
| modèle | régime | V14 gén. (3 o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |
|---|---|---:|---:|---:|---:|---:|---|---|
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere.py", line 408, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere.py", line 390, in main
    (n, cr["regimes"][CRITERE["regime_juge"]]) for n, cr in sortie["controles
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du tableau de lecture du banc et retest q28

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/banc_palier1_critere.py')\nt=p.read_text()\nold = \"\"\"    # le tableau de lecture\n    print(f\"| modèle | régime | V14 gén. ({a.n} o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |\")\n    print(\"|-- … [2847 caractères tronqués]`

  ```
[controle_aleatoire/top40_0.5] 'Le chat' → '��v' (0.1 s, boucle=False)
[controle_aleatoire/top40_0.5] 'Dans la ville' → '��\x1d' (0.1 s, boucle=False)

écrit /tmp/test-critere-q28.json en 4.6 s
| modèle | régime | V14 gén. (3 o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |
|---|---|---:|---:|---:|---:|---:|---|---|
| q28_142m | greedy | 1.000 | 1.000 | 0 | 0 | 1.000 | 0/3 | — |
| q28_142m | top40_0.5 | 0.667 | 0.667 | 0 | 0 | 0.667 | 1/3 | refusé |
| aleatoire | top40_0.5 | 0.000 | 0.000 | 0 | 0 | 0.445 | 2/3 | refusé |
| unigramme | unigramme_octets | 0.000 | — | 0 | 0 | 0.333 | 3/3 | refusé |
code=0
  ```

### 🤖 Assistant

⏵ Vérification des portes liées au moteur

- **job_output** `{"job_id": "bash-143", "timeout_ms": 180000, "wait": true}`

  ```
=== porte-drvm-listes ===
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
code=0
=== porte-n3-court ===
  numpy defaut vs court (128 o) : max|Δ| = 1.937e-02 > 0
  ✅ inspecteur : impl=court · numpy : court exécuté et différent au-delà de 64 o
PORTE TENUE : en deçà de la fenêtre bit-exact · au-delà non substituable · 0,69× le temps sur une charge d'attention · numpy exécute court
code=0
=== porte-n3-moteurs ===
  contrôle : Rust defaut vs flou = 3.730e-03 > 0.0001
  ✅ deux moteurs d'accord (defaut, bloque, court) · déterminisme des deux côtés · comparateur non vide · numpy refuse flou
PORTE TENUE : Rust et numpy rendent le même corps dans la tolérance (defaut, bloque, court) · le comparateur voit une différence réelle · les deux moteurs sont déterministes · numpy refuse ce qu'il n'exécute pas
code=0
=== porte-n3-route ===
=== 5. une route mal formée ne s'écrit pas ===
  ✅ 4 routes mal formées refusées, chacune nommée
PORTE TENUE : seuil 0 = flou bit-exact · seuil 10^9 = defaut bit-exact · mixte déterministe et différent · provenance lue · numpy refuse · routes invalides refusées
code=0
=== po
… [327 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Pré-enregistrement du critère v2 dans le plan natif

- **bash** `{"command": "grep -n \"50 octets\\|critère du palier 1\\|§ 2\\|La règle du jeu\\|## 6\" docs/pilotage/natif-plan.md | head -20; sed -n '14,35p' docs/pilotage/natif-plan.md; sed -n '60,70p' docs/pilotage/natif-plan.md", "description": "Locate criterion text in natif-plan"}`

  ```
19:| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |
23:**Le critère du palier 1 est le premier vrai test** : le banc de génération
62:## 6. La règle du jeu
64:**Chaque palier est jugé par le banc, pas par l'impression.** Le critère du palier 1
65:(50 octets cohérents, la répétition ≤ 3) est **falsifiable** ; s'il n'est pas atteint, on ne passe
69:## 6. La file de travail, par coût (2026-11-23)
73:celui du § 2 : chaque ligne rend un **critère** mesurable, pas une intention.
## 2. Les paliers

| palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
|---|---|---|---|---|---|
| **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |
| **2 — le produit** | **300–600 M** | **10–20 Go** | **~2–4 semaines GPU** | **une phrase sur deux sans faute** (le juge : notre analyseur) | de la prose courte |
|
… [1497 caractères tronqués]
  ```

- **bash** `{"command": "date '+%F %T %Z'; git status --short | head -10", "description": "Check time and working tree"}`

  ```
2026-12-14 17:48:08 EST
 M tools/banc_palier1_critere.py
 m tools/structures
  ```

- **read** `{"file_path": "docs/pilotage/natif-plan.md", "offset": 14, "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md</path>
<type>file</type>
<content>
14: ## 2. Les paliers
15: 
16: | palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
17: |---|---|---|---|---|---|
18: | **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
19: | **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |
20: | **2 — le produit** | **300–600 M** | **10–20 Go** | **~2–4 semaines GPU** | **une phrase sur deux sans faute** (le juge : notre analyseur) | de la prose courte |
21: | **3 — le service** | 1–3 Md | 20–60 Go | des mois GPU | un discours + le SFT (le refus, la consigne) | un assistant |
22: 
23: **Le critère du palier 1 est le premier vrai test** : le banc de génération
24: ([`tools/banc_generation.py`](../../tools/banc_generation.py)) le mesure déjà (la répétition, les
25: mots valides), le banc de grammaticalité
26: ([`tools/banc_grammaticalite.py`](../../tools/banc_grammaticalite.py)) le juge avec notre
27: anal
… [3111 caractères tronqués]
  ```

- **edit** `{"file_path": "docs/pilotage/natif-plan.md", "old_string": "| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |", "new_string": "| **1 — le pas suivant** | **100–150 M** | **3–6 G … [200 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/natif-plan.md", "old_string": "**Le critère du palier 1 est le premier vrai test** : le banc de génération\n([`tools/banc_generation.py`](../../tools/banc_generation.py)) le mesure déjà (la répétition, les\nmots valides), le banc de grammaticalité\n([`tools/banc_grammati … [2288 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/natif-plan.md", "old_string": "**Chaque palier est jugé par le banc, pas par l'impression.** Le critère du palier 1\n(50 octets cohérents, la répétition ≤ 3) est **falsifiable** ; s'il n'est pas atteint, on ne passe", "new_string": "**Chaque palier est jugé par le banc,  … [121 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/natif-plan.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Commit du critère v2 pré-enregistré dans le plan natif

- **bash** `{"command": "git add tools/banc_palier1_critere.py docs/pilotage/natif-plan.md && git commit -m \"N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé\" 2>&1 | tail -3", "description": "Commit criterion v2 pre-registration"}`

  ```
[still running after 60000ms; moved to background job bash-148]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Ajout du contrôle 73 M aléatoire et de la courbe de longueur à la chaîne de nuit

- **bash** `{"command": "cat > work/n2-clean-nuit/chaine.sh <<'EOF'\n#!/bin/bash\n# chaine.sh — la porte propre de N2 : un modèle RoPE plus grand, initialisé sur le palier 1 / q28.\n#   bash work/n2-clean-nuit/chaine.sh <gpu> <73m|73m_random|142m>\n# 73m        : 73 366 568 params, init work/n2ac/mix1024-100m-p … [3151 caractères tronqués]`

  ```
bash ok
nuit ok
  ```

- **bash** `{"command": "cat > work/n2-clean-nuit/nuit.sh <<'EOF'\n#!/bin/bash\n# nuit.sh — les travaux non-FPGA de la nuit (après 19 h 30) :\n#   GPU0 : banc critère palier 1 (q28/73m/34m + contrôles), puis 142m RoPE sur corpus propre\n#   GPU1 : 73m RoPE sur corpus propre (init palier 1), puis 73m aléatoire ( … [841 caractères tronqués]`

  ```
ok
2026-12-14 17:49:36 EST
  ```

### 🤖 Assistant

⏵ Recherche d'une petite tâche non-FPGA supplémentaire pour la remisée

- **bash** `{"command": "grep -rn \"T132\\|T133\" docs/ reports/*.md | head -20", "description": "Locate T132 and T133 tasks"}`

  ```
docs/archive/roadmap-chronique-2026-11-16.md:132:**Prochaine mesure** : **B13 — trancher `g017`**, T132/T133 et le
docs/pilotage/chantiers.md:93:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes** + **nécessaire** + **labyrinthe** + **porte** + **apprise** + **courbe** + **seule** + **stochastique** + **sto seule** + **ferme** + **minute** + **minute apprise** + **minute seule** + **minute entraînée** + **shaping** + **réseau** + **MLP** + **professeur** + **sans None** + **correction** + **audit** + **ouverte** + **graines** + **mobile** + **mobile graines** + **bruit** + **bouge** + **bouge graines** + **période** + **phase** + **phase graines** + **aléatoire** + **hasard** + **partielle** + **croyance** + **curiosité** + **observatrice** + **bruitée** + **votante** + **trois looks** + **bayésien** + **bayésien 2** + **vraisemblance** + **dérive** + **adaptative** + **glisse** + **rupture** + **alternance** + **chaotique** + **fréquent** + **rapide** + **limite** + **hasard 2** + **intra** + **asym** + **rare** + **très rare** + **ult
… [7643 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"r353\\|référents\\|retro-traduction\\|rétro-traduction\" reports/rapport-etat-s.md reports/rapport-s-retro-traduction.md docs/pilotage/roadmap.md 2>/dev/null | head -20; echo \"---\"; ls reports/ | grep -iE \"j4|role\" | head", "description": "Check S and L remaining tasks de … [7 caractères tronqués]`

  ```
reports/rapport-etat-s.md:1:# S — 9/9 paragraphes jugés (19/19), 150 verdicts de banque ; la page `/` sert encore l'ancien arbre plat et la rétro-traduction n'existe pas
reports/rapport-etat-s.md:10:> Les référents des 19 verdicts **ne sont pas un gold** : **12 des 28 mappings contredisent la
reports/rapport-etat-s.md:12:> résultat **côté traduction**, pas une validation humaine. La **rétro-traduction n'existe pas** :
reports/rapport-etat-s.md:15:> corpus de référents** : **0/71** testée par S.
reports/rapport-etat-s.md:23:| référents des 19 verdicts | **28** mappings, **16** justes, **12** faux, **2** manquants | audit source anglaise (§ 2) |
reports/rapport-etat-s.md:28:| rétro-traduction | **0/9**, 0 script, 0 mesure, clé absente | `grep`, environnement |
reports/rapport-etat-s.md:94:de référents. Une lecture de l'UDHR à 71 langues serait possible, mais ce serait un **nouveau
reports/rapport-etat-s.md:95:protocole d'annotation**, pas le test de référents promis par la fiche.
reports/rapport-etat-s.md:97:**Contrôle négatif.** Si les 71 langues étaient un corpus de référents, elles porteraient des
reports/rapport-etat-s.md:119:| id | candidats | verdicts | acceptés | exclus | réfé
… [1310 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/; tail -5 journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md; git log --oneline -2", "description": "Check commit completed and session files"}`

  ```
digest.md
plan.md
rapport.md
session.v4.jsonl.zstd
- **Périmètre** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.
- **Fichiers réservés** : les mêmes ; aucun autre écrivain.
- **Heartbeat** : 2026-12-14 17:50 EST
- **Prochaine action** : N6.6f **fait** (commit 4b6242b09) ; nuit préparée (banc critère palier 1 v2 pré-enregistré ; chaîne porte propre 73M/142M prête) — lancer à 19 h 30.
- **État** : actif
8667cc6c3 N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête
4b6242b09 N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas
  ```

### 🤖 Assistant

⏵ Vérification du commit de pré-enregistrement du critère

- **job_output** `{"job_id": "bash-148", "timeout_ms": 120000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 3dd10e161] N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé
 13 files changed, 327 insertions(+), 41 deletions(-)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Examen des petites tâches ouvertes T132/T133 et r353

- **bash** `{"command": "sed -n '1,140p' reports/rapport-b13-porte-140.md; echo \"=== T132/T133 in autotest ===\"; grep -n \"T132\\|T133\\|fidelite_lien_auto\" tools/pensee/autotest.py | head -20", "description": "Read B13 T132/T133 status and tests"}`

  ```
# B13 — la porte est à 140/140 : les six attendus du sous-module S 00d2a01 sont fixés ; T132/T133 alignés sur 2/5 (distracteurs r428–r432)

> **Ligne de roadmap** : **B13** (le moteur de pensée) · **Date** : 2026-11-02 ·
> **Verdict** : ✅ **les six attendus du sous-module S sont fixés** — T110, T111, T112, T113, T114 et T115
> comparent des valeurs **exactes** à celles de l'ancien sous-module `3b68143` ; le sous-module
> S `00d2a01` (l'analyseur rôles/subordonnées) a changé la segmentation, et les six valeurs
> sont passées à **0,4183 / 0,2833-0,5027 / 0,3135-0,4809 / 0,4548**. La porte passe de
> **132/140** à **140/140** ; les **deux** derniers rouges **T132/T133** (l'anaphore) sont
> **alignés sur le 2/5 mesuré** : les distracteurs r428–r432 partagent le sujet et sont plus
> proches que la réponse attendue ; le `fidelite_lien_auto` rend 2/5, la `fidelite_contextuelle`
> 5/5 — c'est la fonction « précédente la plus proche », pas une régression du modèle.
>
> **Dispositif** : [`autotest.py`](../tools/pensee/autotest.py) (les six attendus) ; JSON
> [`b13-porte-138.json`](b13-porte-138.json) ; le contrôle du sous-module est la fiche
> [`b13-porte-134`](rapport-b13-porte-134.md).

##
… [4821 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"r353\" reports/*.md docs/ | head -20; echo \"---\"; grep -rn \"r353\\|refus\" docs/implantation/moteur-de-pensee.md | head -20", "description": "Locate r353 pragmatics task"}`

  ```
reports/rapport-file-taches.md:39:| T04 | L | Refus r353 : la fusion par niveau refuse 1 phrase ; reproduire par l'API et corriger | tools/bloc_linguistique.py (_fusion) ; tools/tests/linguistique/qualifier_quatre_modes.py | clé API présente (36 o) | API non déterministe | DEEPSEEK_KEY_FILE=$HOME/.config/drave/deepseek.key python3 tools/tests/linguistique/qualifier_quatre_modes.py --sortie /tmp/qm.json | P2 |
reports/rapport-file-taches.md:150:| V2 | r353 | Reproduire le refus r353 par l'API (T04) ; qualifier la cause | note pour rapport-vague-2 | Pas de code ; documenter le coût de l'appel |
reports/rapport-file-taches.md:163:| **2** | 11 h 00–11 h 35 | 17 spans tranchés (4 GP corrigés ou actés), r353 qualifié, validations S inventoriées, INDEX planifié | `reports/rapport-vague-2.md` + JSON | `autotest`, `evaluer_gold`, `revue`, `liens` | 1 commit : décision spans + fiche + état + références 84 |
reports/rapport-pensee-defaut-niveau.md:49:2. **Le refus `r353`** : non reproductible sans l'API ; il reste ouvert.
reports/rapport-pensee-elision.md:4:> **Verdict** : ✅ **144/144 portes** : la cause du refus `r353` est corrigée. Le tokeniseur du
reports/rapport-pensee-elision.md:29:- **L
… [4785 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-backlog* 2>/dev/null; grep -n \"Statut\" docs/pilotage/backlog/A5.4-fpga.md | head -3; sed -n '1,15p' docs/pilotage/backlog/A5.4-fpga.md", "description": "Check A5.4 fiche status formatting"}`

  ```
3:> **Statut** : en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel
213:  Statut e40 : `0xA5A50004` (lf=1, tls=0) — à investiguer
221:- **Statut e40 lu** : 1-3.1 `0xA5A50004` (tls=0, lf=1), 1-3.2 `0xA5A50000` (tls=0) — les deux
# A5.4 — Opérateur FPGA complet

> **Statut** : en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel
> **Ligne de roadmap** : A5.4 · **Fiche de résultat attendue** : rapport-a54-fpga.md (à créer dans `reports/`)
> **Résumé** : Exécuter un opérateur complet sur FPGA, alimenté par le même format de flux.
> **Glossaire** : [FPGA](../../theorie/glossaire/entrees/fpga.md) · [PE](../../theorie/glossaire/entrees/pe.md) · [événement](../../theorie/glossaire/entrees/evenement.md).

## Le besoin

Le PE événementi
… [292 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du témoin 34 M à lr égale à la nuit N2

- **bash** `{"command": "ls -lh work/n2j/base-wiki-45m.pt work/n2ac/propre512-8k.pt; python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/n2-clean-nuit/chaine.sh')\nt=p.read_text()\nt=t.replace(\"\"\"# 142m       : 141 935 400 params, init work/nuit-26-11/q28.pt (PPL 2,760)\n# Recette : RoPE, seq 512, windo … [1625 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 131M  3 nov 02:01 work/n2ac/propre512-8k.pt
-rw-r--r--. 1 stephane stephane 131M  1 nov 22:51 work/n2j/base-wiki-45m.pt
scripts ok
  ```

### 🤖 Assistant

⏵ Examen des livres parallèles (D) pour une éventuelle tâche de remisée

- **bash** `{"command": "ls reports/ | grep -iE \"livre|parall|gutenberg|wikisource\" | head -20; echo \"---\"; grep -rln \"5 paires\\|paires sur 11\\|4 traductions\" reports/*.md docs/ | head", "description": "Locate parallel books reports"}`

  ```
corpus-epingle-wikisource.json
corpus-wikisource.json
livres-paralleles.json
livres-traductions.json
pensee-autotest-parallele.json
pensee-seuil-parallele.json
rapport-autotest-parallele.md
rapport-diversite-wikisource.md
rapport-livres-paralleles.md
rapport-livres-traductions.md
rapport-matvec-f32-parallele.md
rapport-pensee-seuil-parallele.md
---
reports/note-panini-334.md
reports/rapport-bilan-chantier.md
reports/rapport-genealogie-deux-faces.md
reports/rapport-inventaire-panini.md
reports/rapport-livres-paralleles.md
reports/rapport-livres-traductions.md
reports/rapport-multilingue.md
reports/rapport-panini-334.md
reports/rapport-panini-manifeste.md
reports/rapport-pensee-bonne-reponse-voisin.md
  ```

- **bash** `{"command": "sed -n '1,140p' reports/rapport-livres-traductions.md; echo \"=== json keys ===\"; python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-traductions.json'))\nprint(type(d), list(d)[:10] if isinstance(d,dict) else len(d))\nprint(json.dumps(d, ensure_ascii=False)[:1200])\nPY", " … [64 caractères tronqués]`

  ```
# Les traductions anglaises retrouvées — 13 paires de livres parallèles (D)

> **Statut** : ✅ **mesuré le 2026-12-01 à 16 h 15** : les **8 traductions anglaises** qui manquaient
> aux 11 fichiers français Wikisource ont été **retrouvées dans les bases locales** de Panini
> (`backlog_gutenberg_en.db`) — pas sur Gutenberg.org (503, `retry-after: 21600`). Avec les **5
> paires** du matin, le corpus compte **13 paires** (Monte-Cristo, Roméo, Crime et Châtiment, Alice,
> Tour du monde + les 8 ci-dessous), **26 volumes**, et **0 texte faux** parmi les nouveaux.
> **Verdict** : ✅ **les 8/8 sont trouvées**, la langue est **vérifiée** (mots-outils), l'UTF-8 est
> valide, les sha256 sont calculés ; les ratios FR/EN sont **plausibles (0,86–1,05)** sauf
> **Bovary (1,50)** et la **Mare au Diable (1,46)**, expliqués par l'édition (l'appareil critique
> de Bovary est exclu ; la Mare est une nouvelle, la préface et les notes pèsent).
> **Dispositif** : `work/livres_paralleles/collecter_traductions.py` ; les bases
> `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es}.db` (SQLite, `raw_text`) ; le
> contrôle de langue par mots-outils ; l'UTF-8 strict ; le sha256 ; le ratio **mots FR /
… [5064 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation de l'agrégateur des mesures de la nuit (N2 + critère)

- **bash** `{"command": "sed -n '360,430p' tools/porte_n2.py; echo \"---\"; ls work/porte-n2/ 2>/dev/null | head; ls reports/ | grep -i \"porte-n2\"", "description": "Inspect porte-n2 JSON schema"}`

  ```
"commande": " ".join(["tools/porte-n2.sh"] + sys.argv[1:]),
            "checkpoint": json_ck,
            "corpus": {
                "repertoire": CORPUS,
                "val": {"fichier": f"{CORPUS}/val.txt", "octets": OCTETS_VAL,
                        "sha256": sha_val, "sha256_attendu": SHA_VAL, "conforme": True},
                "test": {"fichier": f"{CORPUS}/test.txt", "octets": test_pt.stat().st_size,
                         "sha256": sha_test, "sha256_attendu": SHA_TEST, "conforme": True},
                "manifeste": "reports/corpus-propre.json",
                "contamination_val": 0.0,
            },
            "metre": {"script": METER, "positions": "rope", "longueur": a.longueur,
                      "n_lots": N_LOTS, "fenetres": FENETRES, "canal": "fourni"},
            "mesures": mesures,
            "durees_s": {k: round(v, 1) for k, v in durees.items()},
            "controles": {
                "determinisme": (mesures["val"] == mesures["val_bis"]
                                 if not a.sans_controle else None),
                "permutation": ({"graine": PERM_GRAINE, "ppl": mesures["permute"],
                                 "seuil": PERM_SEUIL,
       
… [1754 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor p in ('work/porte-n2/essai-nominal.json','work/porte-n2/palier1-mesure.json'):\n    d=json.load(open(p))\n    print(p, d.get('mesures'), d.get('checkpoint',{}).get('sidecar',{}).get('parametres'), d.get('verdict',{}).get('code'))\nPY", "description": " … [40 caractères tronqués]`

  ```
work/porte-n2/essai-nominal.json {'val': 2.7856, 'val_bis': 2.7856, 'test': 2.8566, 'permute': 1636.1104} 34301224 0
work/porte-n2/palier1-mesure.json {'val': 34.4472, 'val_bis': 34.4472, 'test': 33.0432, 'permute': 194.9952} 73366568 0
  ```

- **bash** `{"command": "cat > work/n2-clean-nuit/agrege.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"agrege.py — la synthèse des mesures N2 de la nuit (porte propre, 73M/142M/34M).\"\"\"\nfrom __future__ import annotations\nimport json, pathlib, sys\n\nD = pathlib.Path(__file__).resolve().parent\nCAS = [\"34m_lr1 … [3665 caractères tronqués]`

  ```
| cas | params | init | lr | pas | durée (s) | val 1024 | test 1024 | permuté | courbe 128/256/512/1024 | manque à 2,5 | val = val_bis |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| reference propre512-8k (34 M, lr 3e-4, init base-wiki) | 34301224 | aléatoire | 0.0003 | 8000 | — | — | — | — | 2.9726/2.8988/2.8443/2.7856 | — | — |
| 34m_lr1e4 | — | aléatoire | — | — | — | 2.7856 | 2.8566 | 1636.11 | — | 0.2856 | oui |
| 73m | — | aléatoire | — | — | — | — | — | — | — | — | — |
| 73m_random | — | aléatoire | — | — | — | — | — | — | — | — | — |
| 142m | — | aléatoire | — | — | — | — | — | — | — | — | — |

JSON : /tmp/tmp.yxPxRWOMN3/synthese.json
  ```

### 🤖 Assistant

⏵ Préparation du job N4 : SFT consignes sur le 142 M q28 + évaluation tenue à l'écart

- **bash** `{"command": "mkdir -p work/n4-sft-142m && cat > work/n4-sft-142m/eval_consignes.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"eval_consignes.py — N4.9 : les consignes courtes sur le 142 M (q28), avant/après SFT.\n\nÉvalue `data/consignes_val.jsonl` (40 paires, 10 mots tenus à l'écart) et un sous-échanti … [5332 caractères tronqués]`

  ```
scripts ok
[eval] tenus : 0/1
[eval] vus_echantillon : 0/0
  tenus: 0/1
  vus_echantillon: 0/0
code=0
  ```

### 🤖 Assistant

⏵ Vérification des prochaines actions L/B13 (docs possiblement périmées)

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/n4-sft-142m/chaine.sh')\nt=p.read_text().splitlines()\nt=[l for l in t if 'evaluer_consignes.py' not in l]\np.write_text('\\n'.join(t)+'\\n')\nPY\ngrep -n \"evaluer_consignes\" work/n4-sft-142m/chaine.sh || echo \"ligne retirée\"; … [326 caractères tronqués]`

  ```
ligne retirée
ok
# B13 — la pragmatique neuronale : 1,0 / 1,0 / 0,98 / 0,98 sur 130 phrases

> **Ligne de roadmap** : **B13** (moteur de pensée, règles 6 et 11) · **Date** : 2026-11-04 ·
> **Verdict** : ✅ **151/151 portes** : la **pragmatique neuronale** est branchée sur le composite
> (`NeuronalLLMPragmatique` → `NeuronalLLMCompose`) et mesurée sur les **130 premières phrases**
> du gold 432 : **acte 1,0**, **négation 1,0**, **modalité 0,9846**, **double sens 0,9769**. La
> sortie que le composite ne rendait pas (acte 0,0) est maintenant **la meilleure**.
>
> **Dispositif** : [`bloc_linguistique.py`](../tools/bloc_linguistique.py),
> [`qualifier_quatre_modes.py`](../tools/tests/linguistique/qualifier_quatre_modes.py),
> [`autotest.py`](../tools/pensee/autotest.py), JSON [`pensee-pragmatique-130.json`](pensee-pragmatique-130.json).

## 1. Les 130 phrases

| mesure | valeur |
|---|---:|
| POS | 0,9677 |
| syntagmes F1 | 0,8795 |
| tête F1 | 0,9202 |
| **acte** | **1,0000** |
| **négation** | **1,0000** |
| **modalité** | 0,9846 |
| **double sens** | 0,9769 |

**Ce que ça dit** :
=== run2 ===
# B13 — la confirmation (run 2) : refus 0, le niveau gagne encore

> **Ligne de roadmap** : 
… [3217 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"rsn_atomes\\|compose_sens\\|rsn_codec\\|rsn_blocs\" tools/porte-*.sh tools/toutes-les-portes.sh 2>/dev/null; echo \"---\"; date '+%F %T %Z'", "description": "Verify no other gates touch RSN modules"}`

  ```
tools/porte-rsn.sh
---
2026-12-14 17:53:06 EST
  ```

### 🤖 Assistant

⏵ Relecture de la règle 12 (deux files, fenêtres) avant de décider du lancement

- **bash** `{"command": "grep -n \"Remisée\\|remisée\\|pleine\\|19:30\\|19 h 30\\|GPU\" docs/pilotage/plans-tarif.md | head -40; echo \"---\"; sed -n '1,120p' docs/pilotage/plans-tarif.md | head -100", "description": "Read tariff windows rule details"}`

  ```
5:> la fenêtre remisée tombe **11:30 → 19:30** — c'est-à-dire **l'après-midi de travail** ; la
6:> fenêtre pleine couvre **19:30 → 11:30** (la nuit et le matin).
8:> **Quatre usages, quatre coûts.** L'**agent local** (`llama.cpp` sur un GPU dédié) ne paie pas de
9:> tokens : il consomme le GPU et le kWh — c'est le mode de la nuit. L'**agent DSH**
16:> **La règle.** Le **travail API lourd** va dans la fenêtre remisée ; la fenêtre pleine garde
17:> **le local** (GPU, tests, docs, agent local) **et l'agent DSH au minimum** (scripts, décisions
22:> | **agent local** | `llama.cpp`, GPU0 | **kWh** | les deux, priorité basse |
23:> | **agent DSH** | `deepseek-flash` | tokens | remisée de préférence |
24:> | **professeur** | `tools/llm/` | tokens | remisée |
25:| **Copilot** | BYOK DeepSeek | tokens | remisée |
31:| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les sorties |
32:| **pleine** | **19:30 → 11:30** | 08:30 → 00:30 | plein | **le local** : GPU/CPU, **agent local**, bancs, tests, docs ; l'agent DSH au minimum |
36:le dimanche, la fenêtre remisée couvre **toute la jou
… [9447 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la nuit non-FPGA (critère palier 1, N4.9 q28, porte propre N2)

- **bash** `{"command": "bash work/n2-clean-nuit/nuit.sh", "description": "Run night non-FPGA jobs (criterion, N4, N2)", "run_in_background": true}`

  ```
started background job bash-167
  ```

### 🤖 Assistant

⏵ Vérification du démarrage des jobs de nuit

- **bash** `{"command": "sleep 25; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>/dev/null; echo \"--- nuit.log ---\"; cat work/n2-clean-nuit/nuit.log; echo \"--- critere ---\"; tail -5 work/n2-clean-nuit/critere.log 2>/dev/null; echo \"--- 73m ---\"; tail -5 work/n2-clean-nuit/73m.log … [136 caractères tronqués]`

  ```
1435213, 504 MiB
1435217, 4374 MiB
--- nuit.log ---
=== nuit lancee 2026-12-14 17:53:25 ===
--- critere ---
[q28_142m/greedy] 'Dans la ville' → " de Barcelone, le chef-lieu de la commune est limitrophe de Barcelone, à l'est d" (2.5 s, boucle=True)
[q28_142m/top40_0.5] 'La France est' → " de forme et de noir de couleur vert ou bleu primaire. Dérivés L'avertissement d" (2.7 s, boucle=False)
[q28_142m/top40_0.5] 'Le chat' → " de Rouen est l'abbé et le chat de Rouen et procureur du roi du Mouvement de Rou" (2.4 s, boucle=False)
[q28_142m/top40_0.5] 'Dans la ville' → " de Rome, en Italie, de la côte du Monte Carpino et de la Corte d'Italie. Elle a" (2.4 s, boucle=True)
[palier1_73m] chargement work/n2ac/mix1024-100m-palier1.pt …
--- 73m ---
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py:89: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  pertes.append(float(perte))
pas      1 · perte 19.5552 · PPL val 34.101 · 1 s
pas     50 · perte 3.2122 · PPL val 15.125 · 17 s
--- n4
… [4 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi du banc critère et du démarrage N4

- **bash** `{"command": "sleep 45; echo \"--- critere tail ---\"; tail -12 work/n2-clean-nuit/critere.log; echo \"--- nuit.log ---\"; cat work/n2-clean-nuit/nuit.log; echo \"--- n4 ---\"; ls -l work/n4-sft-142m/ 2>/dev/null; tail -3 work/n4-sft-142m/*.log 2>/dev/null; echo \"--- gpumem ---\"; nvidia-smi --query … [125 caractères tronqués]`

  ```
--- critere tail ---

écrit reports/palier1-critere.json en 60.8 s
| modèle | régime | V14 gén. (200 o) | V14 gén. (50 o) | boucles | trigr. max | ciment | >= GV | critère v2 |
|---|---|---:|---:|---:|---:|---:|---|---|
| q28_142m | greedy | 0.609 | 0.635 | 2 | 4 | 0.600 | 3/3 | — |
| q28_142m | top40_0.5 | 0.681 | 0.715 | 1 | 3 | 0.595 | 3/3 | refusé |
| palier1_73m | greedy | 0.790 | 0.715 | 2 | 9 | 0.602 | 1/3 | — |
| palier1_73m | top40_0.5 | 0.615 | 0.585 | 2 | 5 | 0.652 | 3/3 | refusé |
| reference_34m | greedy | 0.064 | 0.188 | 1 | 5 | 0.180 | 3/3 | — |
| reference_34m | top40_0.5 | 0.038 | 0.112 | 0 | 1 | 0.271 | 3/3 | refusé |
| aleatoire | top40_0.5 | 0.000 | 0.000 | 0 | 1 | 0.817 | 3/3 | refusé |
| unigramme | unigramme_octets | 0.012 | — | 0 | 1 | 0.376 | 3/3 | refusé |
--- nuit.log ---
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
--- n4 ---
total 8
-rwxr-xr-x. 1 stephane stephane 1176 14 déc 17:53 chaine.sh
-rw-r--r--. 1 stephane stephane    0 14 déc 17:54 eval-base.log
-rw-r--r--. 1 stephane stephane 2991 14 déc 17:52 eval_consignes.py
--- gpumem ---
1435778, 754 MiB
1435217, 4374 MiB
  ```

### 🤖 Assistant

⏵ Analyse du résultat du critère v2 (boucles détectées sur q28 et 73 M)

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-critere.json'))\nfor nom in ('q28_142m','palier1_73m','reference_34m'):\n    print('='*20, nom)\n    r=d['modeles'][nom]\n    for reg in ('greedy','top40_0.5'):\n        rr=r['regimes'][reg]\n        print('---',reg,'jugem … [743 caractères tronqués]`

  ```
==================== q28_142m
--- greedy jugement {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False} agregat {'mots_valides_v14_generation': 0.6085, 'boucles': 2, 'repetition_trigrammes_generation_max': 4, 'ciment': 0.5995, 'sorties_avec_gv': 3, 'utf8_strict': 3, 'octets_invalides': 0}
 prompt 'La France est' boucle False cycle 1 'm' seg 50 ' située dans le département de la Charente-Marit' occ 2 GV 4 ciment 0.5333
   TEXTE: ' une commune française située dans le département de la Charente-Maritime, en région Grand Est. Géographie Localisation La commune de Bergues est située dans le département de la Charente-Marit'
 prompt 'Le chat' boucle True cycle 12 ' Bernhard de' seg 36 ' de la région de Maranheim-Barbara ' occ 2 GV 5 ciment 0.5833
   TEXTE: ' de la région de Maranheim est un chat de la région de Maranheim-Barbara dans le Nord de la région de Maranheim-Barbara en Allemagne. Il est constitué de deux villages : Bernhard de Bernhard de Be'
 prompt 'Dans la ville' boucle True cycle 39 "est de la commune de Barcelone, à l'ou" seg 46 "est de la commune de Barcelone, à l'ouest de " occ 2 GV 2 ciment 0.6818
   TEXTE: " de Barcelone, le chef-lieu de la com
… [6712 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche critère v2 et contrôle N4

- **bash** `{"command": "echo \"--- n4 logs ---\"; ls -l work/n4-sft-142m/; for f in work/n4-sft-142m/*.log; do echo \"== $f\"; tail -5 \"$f\"; done; echo \"--- nuit.log ---\"; cat work/n2-clean-nuit/nuit.log; echo \"--- 73m tail ---\"; tail -2 work/n2-clean-nuit/73m.log", "description": "Check N4 progress and  … [15 caractères tronqués]`

  ```
--- n4 logs ---
total 28
-rw-r--r--. 1 stephane stephane    32 14 déc 17:54 chaine.log
-rwxr-xr-x. 1 stephane stephane  1176 14 déc 17:53 chaine.sh
-rw-r--r--. 1 stephane stephane 11739 14 déc 17:54 eval-base.json
-rw-r--r--. 1 stephane stephane   129 14 déc 17:54 eval-base.log
-rw-r--r--. 1 stephane stephane  2991 14 déc 17:52 eval_consignes.py
-rw-r--r--. 1 stephane stephane     0 14 déc 17:54 sft.log
== work/n4-sft-142m/chaine.log
base code 0 2026-12-14 17:54:54
== work/n4-sft-142m/eval-base.log
[eval] tenus : 0/40
[eval] vus_echantillon : 0/40
écrit : work/n4-sft-142m/eval-base.json
  tenus: 0/40
  vus_echantillon: 0/40
== work/n4-sft-142m/sft.log
--- nuit.log ---
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
--- 73m tail ---
pas    200 · perte 2.2100 · PPL val 9.032 · 67 s
pas    250 · perte 2.1801 · PPL val 8.399 · 84 s
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-critere.json'))\nfor nom, r in d['controles'].items():\n    for reg, rr in r['regimes'].items():\n        print(nom, reg, rr['jugement'], {k:rr['agregat'][k] for k in ('utf8_strict','octets_invalides','mots_valides_v14_gen … [331 caractères tronqués]`

  ```
aleatoire top40_0.5 {'utf8': False, 'mots': False, 'boucle': True, 'syntaxe': True, 'passe': False} {'utf8_strict': 0, 'octets_invalides': 283, 'mots_valides_v14_generation': 0.0, 'boucles': 0, 'repetition_trigrammes_generation_max': 1, 'ciment': 0.8167, 'sorties_avec_gv': 3, 'textes': 3}
unigramme unigramme_octets {'utf8': False, 'mots': False, 'boucle': True, 'syntaxe': False, 'passe': False} {'utf8_strict': 0, 'octets_invalides': 39, 'mots_valides_v14_generation': 0.0123, 'boucles': 0, 'repetition_trigrammes_generation_max': 1, 'ciment': 0.3756, 'sorties_avec_gv': 3, 'textes': 3}
q28_142m greedy deterministe True jugement {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False}
q28_142m top40_0.5 deterministe True jugement {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False}
palier1_73m greedy deterministe True jugement {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': False, 'passe': False}
palier1_73m top40_0.5 deterministe True jugement {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False}
reference_34m greedy deterministe True jugement {'utf8': True, 'mots': False, 'boucle': False, 'syntaxe': Fal
… [151 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche du critère palier 1 v2

- **write** `{"file_path": "reports/rapport-palier1-critere.md", "content": "# N — le critère du palier 1 réécrit (v2) : le 142 M q28 échoue d'une seule règle (une boucle de 8 octets), le 73 M de deux, la référence 34 M sur les mots\n\n> **Ligne de roadmap** : **N** (le palier 1, le 142 M q28 candidat) · **Date* … [12309 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-critere.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Suivi des runs et préparation de l'état critère v2

- **bash** `{"command": "date '+%F %T %Z'; echo \"--- n4 ---\"; cat work/n4-sft-142m/chaine.log; tail -3 work/n4-sft-142m/sft.log; echo \"--- 73m ---\"; tail -2 work/n2-clean-nuit/73m.log; echo \"--- gpumem ---\"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader", "description": "Check nigh … [16 caractères tronqués]`

  ```
2026-12-14 17:55:35 EST
--- n4 ---
base code 0 2026-12-14 17:54:54
pas 300 · perte 0.0005
pas 400 · perte 0.0007
pas 500 · perte 0.0013
--- 73m ---
pas    300 · perte 2.0512 · PPL val 7.859 · 101 s
pas    350 · perte 2.0095 · PPL val 7.366 · 118 s
--- gpumem ---
1436045, 3124 MiB
1435217, 4374 MiB
  ```

- **bash** `{"command": "python3 tools/index_reports.py >/dev/null && python3 tools/revue_documentation.py 2>&1 | tail -5", "description": "Regenerate report index and run doc review"}`

  ```
revue de documentation · 1068 fiche(s) · 1552 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1067 fichiers, le disque en a 1068
     · compteurs : en-cours.md dit 1551 JSON, le disque en a 1552
  ```

### 🤖 Assistant

⏵ Mise à jour de l'état avec le critère v2 et commit

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**Mis à jour : 2026-12-14, 17 h 36 HNE (A6.2 **clos** ; **N6.6f** : le moteur exécute les blocs `identite`/`flou`, 11/11 ;\",\n            \"**Mis à jour : 2026-12-14, 17 h 56 … [1129 caractères tronqués]`

  ```
en-cours · 2011 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2011 mots > budget 2 000
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold=\"**N6.7 — le pont dhātu × V14 (29/11).** La table 14 → 7 tient en anglais (0,403 contre 0,143, p 0,0008) et sur 7 textes OCR (0,511 contre 0,150, p 0,0005) ; la table est **gelée** (sh … [1409 caractères tronqués]`

  ```
en-cours · 1991 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1068 fiche(s) · 1552 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
ok
  ```

### 🤖 Assistant

⏵ Commit du résultat critère palier 1 v2

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/roadmap.md')\nt=p.read_text()\nold=\" ; **N6.6f fait** (le moteur exécute `identite`/`flou`, 11/11) ; reste la section `rsn` du manifeste, le moteur Rust, le chef `v14` ; le 142 M q28 candidat |\"\nnew=\" ; **N6.6f fait** … [561 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-177]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Suivi N4 et 73 M pendant le commit

- **bash** `{"command": "echo \"--- n4 ---\"; cat work/n4-sft-142m/chaine.log; tail -4 work/n4-sft-142m/sft.log; tail -4 work/n4-sft-142m/eval-sft.log 2>/dev/null; echo \"--- 73m ---\"; tail -2 work/n2-clean-nuit/73m.log; echo \"--- 142m ---\"; ls work/n2-clean-nuit/; tail -2 work/n2-clean-nuit/142m.log 2>/dev/ … [81 caractères tronqués]`

  ```
--- n4 ---
base code 0 2026-12-14 17:54:54
sft code 0 2026-12-14 17:55:58
eval code 0 2026-12-14 17:56:24
 "sortie": "work/n4-sft-142m/q28-sft.pt",
 "pas": 800,
 "paires": 2000
}
[eval] vus_echantillon : 40/40
écrit : work/n4-sft-142m/eval-sft.json
  tenus: 35/40
  vus_echantillon: 40/40
--- 73m ---
pas    550 · perte 1.9217 · PPL val 6.310 · 186 s
pas    600 · perte 1.6899 · PPL val 6.012 · 203 s
--- 142m ---
142m.log
73m.log
agrege.py
chaine.sh
critere.log
nuit.log
nuit.sh
  pertes.append(float(perte))
pas      1 · perte 7.1882 · PPL val 31.587 · 1 s
2026-12-14 17:56:55
  ```

### 🤖 Assistant

⏵ Analyse du résultat N4.9 (35/40 sur mots tenus) et contrôle d'absence de fuite

- **bash** `{"command": "python3 - <<'PY'\nimport json, re\nbase=json.load(open('work/n4-sft-142m/eval-base.json'))\nsft=json.load(open('work/n4-sft-142m/eval-sft.json'))\ntrain=[json.loads(l) for l in open('data/consignes_train.jsonl') if l.strip()]\nval=[json.loads(l) for l in open('data/consignes_val.jsonl') … [1403 caractères tronqués]`

  ```
train 2000 val 40
overlap q 0 overlap qr 0
mots train 49 mots val 10 intersection set()
base 0/40 0/40
sft 35/40 40/40
--- échecs SFT (tenus) ---
'Mets en minuscules : DÉSERT' attendu 'désert' obtenu 'femin Désert Désert Désert D'
'Mets en minuscules : ÎLE' attendu 'île' obtenu 'émine Île Île émine Île é'
'Écris deux fois : île' attendu 'île île' obtenu 'île éle éle éle éle éle �'
'Mets en majuscules : forêt' attendu 'FORÊT' obtenu 'FORÈTRENORENORENORENORENORENOR'
'Mets en majuscules : île' attendu 'ÎLE' obtenu 'ÈLERERERERERERERERERERERERERER'
--- aperçu réussites ---
True 'Écris deux fois : tour' -> 'tour tour tour tour tour tour t'
True 'Mets en majuscules : désert' -> 'DÉSERTRERERERERERERERERERERERE'
True 'Répète : forêt' -> 'forêt forêt forêt forêt for'
True 'Écris deux fois : neige' -> 'neige neige neige neige neige n'
True 'Écris deux fois : nuage' -> 'nuage nuage nuage nuage nuage n'
False 'Mets en minuscules : DÉSERT' -> 'femin Désert Désert Désert D'
True 'Écris deux fois : vent' -> 'vent vent vent vent vent vent v'
False 'Mets en minuscules : ÎLE' -> 'émine Île Île émine Île é'
  ```

- **job_output** `{"job_id": "bash-177", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 ae2998116] N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés
 17 files changed, 2199 insertions(+), 29 deletions(-)
 create mode 100644 reports/palier1-critere.json
 create mode 100644 reports/rapport-palier1-critere.md
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Analyse fine du résultat N4.9 (préfixe vs exact, arrêt)

- **bash** `{"command": "python3 - <<'PY'\nimport json\nsft=json.load(open('work/n4-sft-142m/eval-sft.json'))\nfor nom in ('tenus','vus_echantillon'):\n    det=sft['resultats'][nom]['details']\n    prefix=sum(1 for d in det if d['obtenu'].startswith(d['attendu']))\n    exact=sum(1 for d in det if d['obtenu'].st … [516 caractères tronqués]`

  ```
tenus prefix 35/40 exact 0/40
vus_echantillon prefix 40/40 exact 0/40
--- 40 tenus ---
OK  'Écris deux fois : tour' | attendu 'tour tour' | obtenu 'tour tour tour tour tour tour t'
OK  'Mets en majuscules : désert' | attendu 'DÉSERT' | obtenu 'DÉSERTRERERERERERERERERERERERE'
OK  'Répète : forêt' | attendu 'forêt' | obtenu 'forêt forêt forêt forêt for'
OK  'Écris deux fois : neige' | attendu 'neige neige' | obtenu 'neige neige neige neige neige n'
OK  'Écris deux fois : nuage' | attendu 'nuage nuage' | obtenu 'nuage nuage nuage nuage nuage n'
KO  'Mets en minuscules : DÉSERT' | attendu 'désert' | obtenu 'femin Désert Désert Désert D'
OK  'Écris deux fois : vent' | attendu 'vent vent' | obtenu 'vent vent vent vent vent vent v'
KO  'Mets en minuscules : ÎLE' | attendu 'île' | obtenu 'émine Île Île émine Île é'
OK  'Écris deux fois : pont' | attendu 'pont pont' | obtenu 'pont pont pont pont pont pont p'
OK  'Mets en minuscules : NUAGE' | attendu 'nuage' | obtenu 'nuage au nuage au nuage au nuag'
OK  'Répète : plage' | attendu 'plage' | obtenu 'plage plage plage plage plage p'
OK  'Mets en minuscules : FORÊT' | attendu 'forêt' | obtenu 'forêt FORêtre FORêtre FORêt'
OK  'Mets en minuscul
… [2477 caractères tronqués]
  ```

- **bash** `{"command": "PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py --modele work/n4-sft-142m/q28-sft.pt --device cuda --sortie work/n4-sft-142m/eval-sft-bis.json > work/n4-sft-142m/eval-sft-bis.log 2>&1; echo \"code=$?\"; tail -4 work/n4-sft-142m/eval-sft-bis.lo … [263 caractères tronqués]`

  ```
code=0
[eval] vus_echantillon : 40/40
écrit : work/n4-sft-142m/eval-sft-bis.json
  tenus: 35/40
  vus_echantillon: 40/40
déterminisme: True
  ```

### 🤖 Assistant

⏵ Statistiques N4.9 par règle/mot et JSON de résultat

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections, pathlib, datetime\nbase=json.load(open('work/n4-sft-142m/eval-base.json'))\nsft=json.load(open('work/n4-sft-142m/eval-sft.json'))\nbis=json.load(open('work/n4-sft-142m/eval-sft-bis.json'))\ntrain=[json.loads(l) for l in open('data/consignes_tr … [3867 caractères tronqués]`

  ```
par règle {'Écris deux fois': '9/10', 'Mets en majuscules': '8/10', 'Répète': '10/10', 'Mets en minuscules': '8/10'}
par mot {'tour': '4/4', 'désert': '3/4', 'forêt': '3/4', 'neige': '4/4', 'nuage': '4/4', 'vent': '4/4', 'île': '1/4', 'pont': '4/4', 'plage': '4/4', 'orage': '4/4'}
écrit reports/n4-consignes-142m.json
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche N4.9 (consignes courtes sur 142 M)

- **write** `{"file_path": "reports/rapport-n4-consignes-142m.md", "content": "# N4.9 — consignes courtes sur le 142 M q28 : 35/40 sur mots tenus (contre 0/40 au 34 M), mais l'arrêt n'est pas appris (exact 0/40)\n\n> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-14\n> **Verdict** … [8886 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-consignes-142m.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour état/roadmap/backlog N4.9 et commit

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**Mis à jour : 2026-12-14, 17 h 56 HNE (A6.2 **clos** ; **N6.6f** : 11/11 ; **critère palier 1 v2** : q28 refusé d'une règle ;\",\n            \"**Mis à jour : 2026-12-14, 18  … [4388 caractères tronqués]`

  ```
en-cours · 2005 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2005 mots > budget 2 000
  revue de documentation · 1069 fiche(s) · 1553 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**N4.9 — consignes courtes sur 142 M (14/12).** Mots tenus : **35/40** préfixe (34 M : 0/40 ; base q28 : 0/40), **40/40** vus ; **exact 0/40** (pas de jeton de fin) ; échecs a … [956 caractères tronqués]`

  ```
en-cours · 2000 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1069 fiche(s) · 1553 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Commit du résultat N4.9 et suivi des entraînements N2

- **bash** `{"command": "git add reports/rapport-n4-consignes-142m.md reports/n4-consignes-142m.json reports/INDEX.md reports/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/backlog/N4-usage-sft.md && git commit -m \"N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfi … [140 caractères tronqués]`

  ```
started background job bash-185
  ```

- **bash** `{"command": "echo \"--- 73m ---\"; tail -3 work/n2-clean-nuit/73m.log; echo \"--- 142m ---\"; tail -3 work/n2-clean-nuit/142m.log 2>/dev/null; echo \"--- gpumem ---\"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; date '+%F %T'", "description": "Check N2 training progress"}`

  ```
--- 73m ---
pas   1050 · perte 1.5796 · PPL val 5.085 · 373 s
pas   1100 · perte 1.4499 · PPL val 5.066 · 393 s
pas   1150 · perte 1.5259 · PPL val 4.903 · 410 s
--- 142m ---
pas    200 · perte 1.7051 · PPL val 4.895 · 145 s
pas    250 · perte 1.6791 · PPL val 4.577 · 181 s
pas    300 · perte 1.5750 · PPL val 4.443 · 217 s
--- gpumem ---
1437581, 6662 MiB
1435217, 4374 MiB
2026-12-14 18:00:36
  ```

### 🤖 Assistant

⏵ Contrôle N4.9 : même SFT à lr égal sur un 34 M pré-entraîné

- **bash** `{"command": "ls -lh /tmp/drave-n0-prof20k-5.pt 2>/dev/null || echo \"prof20k absent\"; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/n2ac/mix1024-60k.pt --data data/consignes_train.jsonl --pas 800 --lot 4 … [217 caractères tronqués]`

  ```
prof20k absent
sft code=0
 "sortie": "work/n4-sft-142m/ref34m-sft.pt",
 "pas": 800,
 "paires": 2000
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py --modele work/n4-sft-142m/ref34m-sft.pt --device cuda --sortie work/n4-sft-142m/eval-ref34m-sft.json > work/n4-sft-142m/eval-ref34m-sft.log 2 … [423 caractères tronqués]`

  ```
code=0
[eval] tenus : 27/40
[eval] vus_echantillon : 40/40
écrit : work/n4-sft-142m/eval-ref34m-sft.json
  tenus: 27/40
  vus_echantillon: 40/40
tenus prefix 27/40
vus_echantillon prefix 40/40
  ```

### 🤖 Assistant

⏵ Contrôles complémentaires N4.9 : base 34 M et SFT lr 2e-4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1\n~/gpu-env/bin/python work/n4-sft-142m/eval_consignes.py --modele work/n2ac/mix1024-60k.pt --device cuda --sortie work/n4-sft-142m/eval-base-34m.json > work/n4-sft-142m/eval-base-34m.log 2>& … [733 caractères tronqués]`

  ```
base34 code=0
écrit : work/n4-sft-142m/eval-base-34m.json
  tenus: 0/40
  vus_echantillon: 0/40
[still running after 60000ms; moved to background job bash-189]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente des contrôles N4 et vérification du commit N4.9

- **bash** `{"command": "git log --oneline -3; echo \"---\"; cat work/n4-sft-142m/chaine.log; tail -2 work/n2-clean-nuit/73m.log; tail -2 work/n2-clean-nuit/142m.log", "description": "Check commit and run progress"}`

  ```
ae2998116 N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés
3dd10e161 N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé
8667cc6c3 N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête
---
base code 0 2026-12-14 17:54:54
sft code 0 2026-12-14 17:55:58
eval code 0 2026-12-14 17:56:24
pas   1500 · perte 1.4572 · PPL val 4.628 · 563 s
pas   1550 · perte 1.4925 · PPL val 4.652 · 586 s
pas    500 · perte 1.4216 · PPL val 4.001 · 362 s
pas    550 · perte 1.5470 · PPL val 3.948 · 398 s
  ```

- **job_output** `{"job_id": "bash-189", "timeout_ms": 180000, "wait": true}`

  ```
sft2 code=0
 "pas": 800,
 "paires": 2000
}
eval2 code=0
écrit : work/n4-sft-142m/eval-ref34m-sft-lr2e4.json
  tenus: 31/40
  vus_echantillon: 40/40
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-185 (bash: git add reports/rapport-n4-consignes-142m.md reports/n4-consignes-142m.json reports/INDEX.md reports/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/backlog/N4-usage-sft.md && git commit -m "N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris)" 2>&1 | tail -3) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Correction de la fiche N4.9 avec les contrôles 34 M (27–31/40)

- **bash** `{"command": "git log --oneline -4; git status --short | head; echo \"---\"; python3 - <<'PY'\nimport json\nfor f in ('eval-base-34m.json','eval-ref34m-sft.json','eval-ref34m-sft-lr2e4.json'):\n    d=json.load(open('work/n4-sft-142m/'+f))\n    print(f, d['resultats']['tenus']['tenus'], d['resultats'] … [96 caractères tronqués]`

  ```
f562e40ca N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris)
ae2998116 N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés
3dd10e161 N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé
8667cc6c3 N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête
 m tools/structures
---
eval-base-34m.json 0/40 0/40
eval-ref34m-sft.json 27/40 40/40
eval-ref34m-sft-lr2e4.json 31/40 40/40
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections, pathlib, datetime\nbase=json.load(open('work/n4-sft-142m/eval-base.json'))\nsft=json.load(open('work/n4-sft-142m/eval-sft.json'))\nbis=json.load(open('work/n4-sft-142m/eval-sft-bis.json'))\nb34=json.load(open('work/n4-sft-142m/eval-base-34m.js … [5066 caractères tronqués]`

  ```
JSON réécrit ; exacts 34m: 0 0
  ```

- **write** `{"file_path": "reports/rapport-n4-consignes-142m.md", "content": "# N4.9 — consignes courtes : 35/40 sur mots tenus au 142 M q28, mais un 34 M pré-entraîné en fait 27–31/40 — le 0/40 de N4.8 venait de l'init (absente)\n\n> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-1 … [10545 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-consignes-142m.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold=\"**N4.9 (14/12) — consignes courtes sur 142 M.** Mots tenus : **35/40** préfixe (34 M, base q28 : 0/40), **40/40** vus ; **exact 0/40** (sans jeton de fin) ; échecs accentués (`île`)\" … [2849 caractères tronqués]`

  ```
en-cours · 1999 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1069 fiche(s) · 1553 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Commit de la correction N4.9 et suivi des entraînements

- **bash** `{"command": "git add reports/rapport-n4-consignes-142m.md reports/n4-consignes-142m.json reports/INDEX.md reports/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/backlog/N4-usage-sft.md && git commit -m \"N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré … [160 caractères tronqués]`

  ```
started background job bash-194
  ```

- **bash** `{"command": "echo \"--- 73m ---\"; tail -2 work/n2-clean-nuit/73m.log; echo \"--- 142m ---\"; tail -2 work/n2-clean-nuit/142m.log; echo \"--- nuit.log ---\"; cat work/n2-clean-nuit/nuit.log; date '+%F %T'", "description": "Check N2 training progress"}`

  ```
--- 73m ---
pas   1750 · perte 1.4074 · PPL val 4.471 · 675 s
pas   1800 · perte 1.3262 · PPL val 4.432 · 692 s
--- 142m ---
pas    650 · perte 1.3507 · PPL val 3.863 · 470 s
pas    700 · perte 1.3800 · PPL val 3.823 · 506 s
--- nuit.log ---
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
2026-12-14 18:05:09
  ```

### 🤖 Assistant

⏵ Contrôle exploratoire multi-graines du critère v2 (q28 et 73 M)

- **bash** `{"command": "cat > work/n2-clean-nuit/critere_seeds.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"critere_seeds.py — robustnesse exploratoire du critère v2 : 3 graines, top-40/0,5, q28 et 73 M.\"\"\"\nimport json, pathlib, sys\nRACINE = pathlib.Path(__file__).resolve().parents[2]\nsys.path.insert(0, str … [1708 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-196]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente du contrôle multi-graines et du commit N4.9

- **job_output** `{"job_id": "bash-194", "timeout_ms": 120000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 faa5df791] N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40
 13 files changed, 303 insertions(+), 103 deletions(-)
[status: completed, exit code: 0]
  ```

- **job_output** `{"job_id": "bash-196", "timeout_ms": 180000, "wait": true}`

  ```
q28_142m 1234 {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False} {'boucles': 1, 'repetition_trigrammes_generation_max': 3}
q28_142m 7 {'utf8': True, 'mots': True, 'boucle': True, 'syntaxe': True, 'passe': True} {'boucles': 0, 'repetition_trigrammes_generation_max': 3}
q28_142m 42 {'utf8': True, 'mots': True, 'boucle': True, 'syntaxe': True, 'passe': True} {'boucles': 0, 'repetition_trigrammes_generation_max': 3}
palier1_73m 1234 {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False} {'boucles': 2, 'repetition_trigrammes_generation_max': 5}
palier1_73m 7 {'utf8': True, 'mots': True, 'boucle': False, 'syntaxe': True, 'passe': False} {'boucles': 2, 'repetition_trigrammes_generation_max': 5}
palier1_73m 42 {'utf8': True, 'mots': True, 'boucle': True, 'syntaxe': True, 'passe': True} {'boucles': 0, 'repetition_trigrammes_generation_max': 3}
code=0
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-196 (bash: cat > work/n2-clean-nuit/critere_seeds.py <<'EOF'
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
        print(nom, g, out["modeles"][nom][str(g)]["jugement"],
              {k: out["modeles"][nom][str(g)]["agregat"][k] for k in ("boucles", "repetition_trigrammes_generation_max")},
              flush=True)
    del m
    import torch; torch.cuda.empty_cache()
(RACINE / "work/n2-clean-nuit/critere-seeds.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
EOF
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 timeout 900 ~/gpu-env/bin/python work/n2-clean-nuit/critere_seeds.py 2>&1 | tail -10; echo "code=${PIPESTATUS[0]}") finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Intégration du contrôle multi-graines au rapport critère v2

- **bash** `{"command": "cp work/n2-clean-nuit/critere-seeds.json reports/palier1-critere-seeds.json; python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-critere-seeds.json'))\nfor nom,r in d['modeles'].items():\n    for g,v in r.items():\n        a=v['agregat']; j=v['jugement']\n        print(nom, … [368 caractères tronqués]`

  ```
q28_142m 1234 V14 0.6809 boucles 1 trigr 3 ciment 0.5951 GV 3 passe False
q28_142m 7 V14 0.6891 boucles 0 trigr 3 ciment 0.5442 GV 3 passe True
q28_142m 42 V14 0.6894 boucles 0 trigr 3 ciment 0.571 GV 3 passe True
palier1_73m 1234 V14 0.6154 boucles 2 trigr 5 ciment 0.6521 GV 3 passe False
palier1_73m 7 V14 0.6237 boucles 2 trigr 5 ciment 0.5458 GV 3 passe False
palier1_73m 42 V14 0.6198 boucles 0 trigr 3 ciment 0.5677 GV 3 passe True
--- training ---
pas   2200 · perte 1.3462 · PPL val 4.256 · 863 s
pas   2250 · perte 1.3469 · PPL val 4.246 · 880 s
pas    900 · perte 1.3822 · PPL val 3.680 · 650 s
pas    950 · perte 1.3598 · PPL val 3.634 · 685 s
2026-12-14 18:08:14
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-palier1-critere.md')\nt=p.read_text()\nold=\"(q28 : cycles 12 et 39 o ; 73 M : 80 et 78 o ; 34 M : 8 o) — le régime de production est bien le top-40.\\n\"\nnew=\"(q28 : cycles 12 et 39 o ; 73 M : 80 et 78 o ; 34 M : 8 o … [3664 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
AssertionError
  ```

- **bash** `{"command": "grep -n \"top-40\\|production est bien\\|6. Ce qui pourrait\" reports/rapport-palier1-critere.md | head; sed -n '10,22p' reports/rapport-palier1-critere.md", "description": "Locate exact text in criterion report"}`

  ```
5:> pourquoi.** Sur 3 prompts × 200 octets en **top-40 / T = 0,5** (graine 1 234) : le **142 M q28**
15:> (q28 : cycles 12 et 39 o ; 73 M : 80 et 78 o ; 34 M : 8 o) — le régime de production est bien le
16:> top-40.
49:Décodage **top-40 / T = 0,5**, graine **1 234**, 3 prompts fixes (« La France est », « Le chat »,
62:## 3. Les résultats (200 octets, top-40 / T = 0,5) — le tableau de jugement
77:| **q28 142 M** | **top-40/0,5** | oui | oui | **non** | oui | **non** |
79:| palier 1 73 M | top-40/0,5 | oui | oui | **non** | oui | non |
81:| référence 34 M | top-40/0,5 | **non** | **non** | oui | **non** | non |
88:## 4. Les sorties (verbatim, top-40 / T = 0,5)
117:refuse comme il doit. Son output 2 de top-40 finit sur un octet incomplet (UTF-8 strict 2/3, 0
> dont ` de la construction de la construction…`) et **trigrammes 5** (> 3), avec V14 **0,615** et
> ciment **0,652**. La **référence 34 M** échoue sur les **mots** (V14 **0,038**) et la **syntaxe**
> (ciment 0,271) ; son UTF-8 n'est strict que 2/3. Les **contrôles négatifs** échouent : poids au
> hasard (UTF-8 0/3, 283 octets invalides, V14 0,000) et unigramme d'octets (UTF-8 0/3, 39 octets
> invalides, V14 0,012). Le **greedy**,
… [695 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-palier1-critere.md')\nt=p.read_text()\nold=\"> (q28 : cycles 12 et 39 o ; 73 M : 80 et 78 o ; 34 M : 8 o) — le régime de production est bien le\\n> top-40.\\n\"\nnew=old+\"> **Robustesse exploratoire (3 graines, § 5 bis … [3573 caractères tronqués]`

  ```
17:> **Robustesse exploratoire (3 graines, § 5 bis)** : q28 passe le critère sur **2/3** graines (7 et 42 : 0 boucle, V14 0,689, 3/3 GV), pas sur la graine pré-enregistrée 1 234 (une boucle de 8 o) ; le 73 M passe **1/3** (graine 42) et échoue sur 1 234 et 7.
138:## 5 bis. Contrôle de robustesse (exploratoire, 3 graines)
164:   § 5 bis (q28 passe 2/3 graines, 73 M 1/3). Le verdict pré-enregistré porte sur la graine 1 234 ;
202:- **Robustesse** (exploratoire, 3 graines) : q28 passe **2/3** (7 et 42), le 73 M **1/3** (42) —
  ```

- **bash** `{"command": "grep -n \"critère palier 1 v2\\|N — critère\" docs/pilotage/en-cours.md; python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold=\"**N — critère palier 1 v2 (14/12).** Pré-enregistré ; **q28 142 M refusé d'une règle** (boucle 8 o, 1/3), **73 … [1730 caractères tronqués]`

  ```
53:**N — critère palier 1 v2 (14/12).** Pré-enregistré ; **q28 142 M refusé d'une règle** (boucle 8 o, 1/3), **73 M de deux**, **34 M de trois** ; contrôles refusés ; q28 V14 **0,681**, ciment **0,595**, 3/3 GV ([fiche](../../reports/rapport-palier1-critere.md)).
  en-cours · 2004 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2004 mots > budget 2 000
  revue de documentation · 1069 fiche(s) · 1554 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"q28 V14 **0,681**, ciment **0,595**, 3/3 GV ([fiche](../../reports/rapport-palier1-critere.md)).\",\n            \"q28 V14 **0,681** ([fiche](../../reports/rapport-palier1-cri … [261 caractères tronqués]`

  ```
en-cours · 2000 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
--- training ---
pas   2250 · perte 1.3469 · PPL val 4.246 · 880 s
pas   2300 · perte 1.3927 · PPL val 4.228 · 897 s
pas    950 · perte 1.3598 · PPL val 3.634 · 685 s
pas   1000 · perte 1.2219 · PPL val 3.622 · 721 s
2026-12-14 18:08:39
  ```

### 🤖 Assistant

⏵ Commit de la robustesse multi-graines du critère v2

- **bash** `{"command": "git add reports/rapport-palier1-critere.md reports/palier1-critere-seeds.json reports/INDEX.md reports/README.md docs/pilotage/en-cours.md && git commit -m \"N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un acci … [86 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-203]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Mise à jour du plan de session et attente des jobs N2

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nimport re\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-14 18:10 EST\", t)\nt=re.sub(r\"- \\*\\*Prochaine action\\*\\* : .*\", … [1304 caractères tronqués]`

  ```
- **Heartbeat** : 2026-12-14 18:10 EST
- **Prochaine action** : dépouiller les mesures N2 de la nuit (73m/142m/34m RoPE sur `data/corpus_propre`), écrire la fiche, mettre à jour l'état et committer.
- **État** : actif

- **Fait — N6.6f** (`4b6242b09`) : le moteur exécute les blocs `identite`/`flou` ; document RSN valide, identique au codec (`4cfe5c19…`), **11/11** contrôles, `RSN_BLOC`/`RSN_HASH` (code 3), porte `porte-rsn` **8 cas**.
- **Fait — critère palier 1 v2** (`ae2998116`, robustesse `203`-like) : pré-enregistré (`3dd10e161`) ; q28 142 M **refusé d'une règle** (boucle 8 o) à la graine 1 234 ; **2/3 graines** en robustesse ; 73 M de deux (**1/3** graines) ; 34 M de trois ; contrôles refusés.
- **Fait — N4.9** (`f562e40ca`, correction `faa5df791`) : consignes courtes **35/40** mots tenus au 142 M (préfixe), **27–31/40** au 34 M pré-entraîné (base 0/40) ; **exact 0/40** (arrêt non appris) ; N4.8 (0/40) init absente.
- **En cours — nuit N2** : `work/n2-clean-nuit/` — GPU1 : 73 M (init palier 1), 73 M aléatoire, 34 M lr 1e-4 ; GPU0 : 142 M (init q28) après critère et N4 ; mesures `porte-n2.sh --mode mesure` + courbes.
  ```

- **job_output** `{"job_id": "bash-203", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 a644bc0ca] N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un accident de tirage
 17 files changed, 339 insertions(+), 32 deletions(-)
 create mode 100644 reports/palier1-critere-seeds.json
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Correction du plan et vérification de l'avancement N2

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text().replace(\"(`ae2998116`, robustesse `203`-like)\", \"(`ae2998116`, robustesse `a644bc0ca`)\")\np.write_text(t)\nPY\ndate '+%F %T'; echo \"--- 73m ---\"; ta … [243 caractères tronqués]`

  ```
2026-12-14 18:11:44
--- 73m ---
pas   2800 · perte 1.2872 · PPL val 4.079 · 1067 s
pas   2850 · perte 1.2582 · PPL val 4.088 · 1084 s
--- 142m ---
pas   1200 · perte 1.3280 · PPL val 3.563 · 858 s
pas   1250 · perte 1.4127 · PPL val 3.515 · 891 s
--- git status ---
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 m tools/structures
--- log ---
a644bc0ca N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un accident de tirage
faa5df791 N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40
f562e40ca N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris)
ae2998116 N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés
3dd10e161 N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé
  ```

### 🤖 Assistant

⏵ Vérification du statut backlog A5.4 et de l'outil verifie_backlog

- **bash** `{"command": "sed -n '1,40p' docs/pilotage/backlog/A5.4-fpga.md; echo \"---\"; grep -n \"STATUTS\\|statut\" tools/verifie_backlog.py | head -20; echo \"---\"; grep -n \"A5.4\" docs/pilotage/backlog/index.md docs/pilotage/backlog/dependances.md | head", "description": "Inspect A5.4 backlog fiche and v … [16 caractères tronqués]`

  ```
# A5.4 — Opérateur FPGA complet

> **Statut** : en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel
> **Ligne de roadmap** : A5.4 · **Fiche de résultat attendue** : rapport-a54-fpga.md (à créer dans `reports/`)
> **Résumé** : Exécuter un opérateur complet sur FPGA, alimenté par le même format de flux.
> **Glossaire** : [FPGA](../../theorie/glossaire/entrees/fpga.md) · [PE](../../theorie/glossaire/entrees/pe.md) · [événement](../../theorie/glossaire/entrees/evenement.md).

## Le besoin

Le PE événementiel et le lecteur DDR3 existent et sont vérifiés ; il manque l'accès au matériel
Stratix V **et** les quatre pièces qui font un opérateur complet : contrôleur DDR3 réel, séquenceur
sur les 168 matrices, chemin retour accumulateur → liste, opérations non matricielles en RTL.

## L'état (17/11)

**Le matériel n'est plus le blocage principal** : Stéphane dispose de **4 cartes Stratix V** montées
dans un *mining rig*, reliées **en boucle QSFP+ 40 Gbps** (2 ports
… [3342 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du statut de la fiche backlog A5.4 (validation du graphe)

- **read** `{"file_path": "docs/pilotage/backlog/A5.4-fpga.md", "limit": 14}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md</path>
<type>file</type>
<content>
1: # A5.4 — Opérateur FPGA complet
2: 
3: > **Statut** : en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel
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
14: ## L'état (17/1
… [70 caractères tronqués]
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/A5.4-fpga.md", "old_string": "> **Statut** : en cours (licence 07/12 ; **NIC 2×40G installée 10/12**, x8 Gen3, câblée en B ; **accès rig opérationnel**, 4/4 cartes en JTAG) · **Priorité** : P3 · **Programme** : A · **Dépend de** : A5 · **Bloqué par** : le program … [510 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A5.4-fpga.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py 2>&1 | tail -4; echo \"code=${PIPESTATUS[0]}\"; python3 tools/revue_documentation.py 2>&1 | tail -2", "description": "Verify backlog graph is green now"}`

  ```
profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
code=0
  revue de documentation · 1069 fiche(s) · 1554 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Attente de la fin du 73 M et des mesures N2

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/73m.log; tail -2 work/n2-clean-nuit/142m.log; ls work/n2-clean-nuit/ | sort; cat work/n2-clean-nuit/nuit.log", "description": "Check current time and N2 progress"}`

  ```
2026-12-14 18:22:04
pas   4600 · perte 1.1715 · PPL val 3.749 · 1682 s
pas   4650 · perte 1.2034 · PPL val 3.751 · 1699 s
pas   2050 · perte 1.1602 · PPL val 3.331 · 1468 s
pas   2100 · perte 1.0816 · PPL val 3.392 · 1504 s
142m.log
73m.log
agrege.py
chaine.sh
critere.log
critere-seeds.json
critere_seeds.py
nuit.log
nuit.sh
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (10 min) de la fin du 73 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/73m.log; tail -2 work/n2-clean-nuit/142m.log; ls work/n2-clean-nuit/mesure-* 2>/dev/null; cat work/n2-clean-nuit/nuit.log", "description": "Check progress after 10 min wait"}`

  ```
2026-12-14 18:32:10
pas   6400 · perte 1.1697 · PPL val 3.619 · 2296 s
pas   6450 · perte 1.1212 · PPL val 3.647 · 2313 s
pas   2950 · perte 1.1040 · PPL val 3.306 · 2086 s
pas   3000 · perte 1.0725 · PPL val 3.292 · 2120 s
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (10 min) : le 73 M approche de la fin

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -4 work/n2-clean-nuit/73m.log; echo \"--- mesure 73m ---\"; cat work/n2-clean-nuit/mesure-73m.log 2>/dev/null | tail -20; echo \"--- 73m_random ---\"; tail -2 work/n2-clean-nuit/73m_random.log 2>/dev/null; echo \"--- 142m ---\"; tail -2 work/n2-clean-nuit/142m.log; c … [87 caractères tronqués]`

  ```
2026-12-14 18:42:15
 "sha256_drvm": "1507af48992dad19def6422bceb226ba5ed1cf1a28b3afa8c4f78ce05f166562",
 "duree_s": 2845.746481657028
}
=== entraînement 73m fini code 0 2026-12-14 18:40:57 ===
--- mesure 73m ---
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/73m_rope_8k.pt (293 509 717 o)
  sha256       : 2398730a50a0083b…fd5e  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 73 366 568 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,9303   (8.8 s)
  val   1 024 : 2,9303   (8.6 s, exécution 2)
  test  1 024 : 2,9484   (8.6 s)
  perm. 1 024 : 724,5840   (8.7 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,9303 ; aucun seuil appliqué
  json         : work/n2-clean-nuit/mesure-73m.json
=== mesure 73m finie code 0 2026-12-14 18:41:32 ===
--- 73m
… [301 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente : 73 M mesuré (2,9303) ; contrôle aléatoire et 142 M en cours

- **bash** `{"command": "sleep 5; cat work/n2-clean-nuit/courbe-73m.json 2>/dev/null; ls -l work/n2-clean-nuit/courbe-73m.log 2>/dev/null && tail -5 work/n2-clean-nuit/courbe-73m.log; echo \"--- 73m sidecar ---\"; python3 - <<'PY'\nimport json\ns=json.load(open('work/n2-clean-nuit/73m_rope_8k.pt.json'))\nprint( … [168 caractères tronqués]`

  ```
{
 "fichier": "73m_rope_8k.pt",
 "val": "data/corpus_propre",
 "positions": "rope",
 "L128": 3.1018,
 "L256": 3.0096,
 "L512": 2.9735,
 "L1024": 2.9303
}
-rw-r--r--. 1 stephane stephane 262 14 déc 18:41 work/n2-clean-nuit/courbe-73m.log
  L256 : 3.0096
  L512 : 2.9735
  L1024 : 2.9303
{"fichier": "73m_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 3.1018, "L256": 3.0096, "L512": 2.9735, "L1024": 2.9303}
=== courbe 73m finie code 0 2026-12-14 18:41:45 ===
--- 73m sidecar ---
{'parametres': 73366568, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'graine': 1, 'init': 'work/n2ac/mix1024-100m-palier1.pt', 'perte_finale': 1.0887227058410645, 'ppl_val': 3.3778981102795904, 'duree_s': 2845.746481657028}
  ```

### 🤖 Assistant

⏵ Attente (10 min) : contrôle aléatoire 73 M et 142 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/73m_random.log; tail -2 work/n2-clean-nuit/142m.log; ls work/n2-clean-nuit/*.json 2>/dev/null", "description": "Check progress of controls and 142M"}`

  ```
2026-12-14 18:52:30
pas   1800 · perte 1.1852 · PPL val 4.039 · 615 s
pas   1850 · perte 1.1968 · PPL val 3.997 · 632 s
pas   4800 · perte 1.0020 · PPL val 3.250 · 3325 s
pas   4850 · perte 0.9674 · PPL val 3.276 · 3358 s
work/n2-clean-nuit/73m_rope_8k.pt.json
work/n2-clean-nuit/courbe-73m.json
work/n2-clean-nuit/critere-seeds.json
work/n2-clean-nuit/mesure-73m.json
  ```

### 🤖 Assistant

⏵ Attente (10 min) des deux entraînements

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/73m_random.log; tail -2 work/n2-clean-nuit/142m.log; tail -2 work/n2-clean-nuit/142m.log", "description": "Check training progress after 10 min"}`

  ```
2026-12-14 19:02:35
pas   3550 · perte 1.0846 · PPL val 3.642 · 1212 s
pas   3600 · perte 1.1967 · PPL val 3.644 · 1229 s
pas   5700 · perte 0.9377 · PPL val 3.260 · 3928 s
pas   5750 · perte 0.9590 · PPL val 3.316 · 3961 s
pas   5700 · perte 0.9377 · PPL val 3.260 · 3928 s
pas   5750 · perte 0.9590 · PPL val 3.316 · 3961 s
  ```

### 🤖 Assistant

⏵ Attente (10 min) : fin attendue du 142 M et du contrôle 73 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/73m_random.log; tail -2 work/n2-clean-nuit/142m.log; cat work/n2-clean-nuit/nuit.log", "description": "Check progress at ~19:12"}`

  ```
2026-12-14 19:12:40
pas   5350 · perte 0.9636 · PPL val 3.527 · 1826 s
pas   5400 · perte 0.9742 · PPL val 3.567 · 1843 s
pas   6600 · perte 0.8831 · PPL val 3.331 · 4529 s
pas   6650 · perte 0.9075 · PPL val 3.341 · 4562 s
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (10 min) : les deux entraînements touchent à leur fin

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -3 work/n2-clean-nuit/73m_random.log; echo \"--- mesure random ---\"; cat work/n2-clean-nuit/mesure-73m_random.log 2>/dev/null | tail -15; echo \"--- 142m ---\"; tail -3 work/n2-clean-nuit/142m.log; echo \"--- 34m ---\"; tail -2 work/n2-clean-nuit/34m_lr1e4.log 2>/de … [83 caractères tronqués]`

  ```
2026-12-14 19:22:44
pas   7050 · perte 0.9886 · PPL val 3.617 · 2407 s
pas   7100 · perte 0.9154 · PPL val 3.562 · 2424 s
pas   7150 · perte 0.9442 · PPL val 3.511 · 2441 s
--- mesure random ---
--- 142m ---
pas   7450 · perte 0.8854 · PPL val 3.442 · 5099 s
pas   7500 · perte 0.9144 · PPL val 3.366 · 5133 s
pas   7550 · perte 0.9019 · PPL val 3.430 · 5167 s
--- 34m ---
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (10 min) : mesures de fin du 142 M et du contrôle 73 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; echo \"--- 73m_random mesure ---\"; cat work/n2-clean-nuit/mesure-73m_random.log 2>/dev/null | tail -15; echo \"--- 34m_lr1e4 ---\"; tail -2 work/n2-clean-nuit/34m_lr1e4.log 2>/dev/null; echo \"--- 142m ---\"; tail -4 work/n2-clean-nuit/142m.log; echo \"--- mesure 142m -- … [148 caractères tronqués]`

  ```
2026-12-14 19:32:48
--- 73m_random mesure ---
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/73m_random_rope_8k.pt (293 510 712 o)
  sha256       : 674a3a6cb8931b70…3720  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 73 366 568 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,8533   (9.3 s)
  val   1 024 : 2,8533   (8.7 s, exécution 2)
  test  1 024 : 2,8886   (9.1 s)
  perm. 1 024 : 907,7761   (8.5 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,8533 ; aucun seuil appliqué
  json         : work/n2-clean-nuit/mesure-73m_random.json
=== mesure 73m_random finie code 0 2026-12-14 19:28:01 ===
--- 34m_lr1e4 ---
pas   1350 · perte 1.1604 · PPL val 3.763 · 255 s
pas   1400 · perte 1.1626 · PPL val 3.734 · 265 s
--- 142m ---
 "sha256_drvm": "d57a
… [1237 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Résultats N2 : 142 M à 2,6835 (nouveau meilleur, seuil 2,5 manqué de 0,1835) ; courbes et témoin 34 M

- **bash** `{"command": "date '+%F %T'; for c in 73m 73m_random 142m; do echo \"== $c\"; python3 - <<PY\nimport json\ns=json.load(open('work/n2-clean-nuit/${c}_rope_8k.pt.json'))\nprint({k:s.get(k) for k in ('parametres','pas','seq','window','lr','graine','init','perte_finale','ppl_val','duree_s')})\ntry:\n     … [412 caractères tronqués]`

  ```
2026-12-14 19:32:53
== 73m
{'parametres': 73366568, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'graine': 1, 'init': 'work/n2ac/mix1024-100m-palier1.pt', 'perte_finale': 1.0887227058410645, 'ppl_val': 3.3778981102795904, 'duree_s': 2845.746481657028}
courbe {'L128': 3.1018, 'L256': 3.0096, 'L512': 2.9735, 'L1024': 2.9303}
mesures {'val': 2.9303, 'val_bis': 2.9303, 'test': 2.9484, 'permute': 724.584}
== 73m_random
{'parametres': 73366568, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'graine': 1, 'init': None, 'perte_finale': 0.9269740581512451, 'ppl_val': 3.4249017952085943, 'duree_s': 2734.8414466381073}
courbe {'L128': 3.0203, 'L256': 2.9389, 'L512': 2.8993, 'L1024': 2.8533}
mesures {'val': 2.8533, 'val_bis': 2.8533, 'test': 2.8886, 'permute': 907.7761}
== 142m
{'parametres': 141935400, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'graine': 1, 'init': 'work/nuit-26-11/q28.pt', 'perte_finale': 0.9032784104347229, 'ppl_val': 3.1779070517474564, 'duree_s': 5476.477614879608}
courbe {'L128': 2.861, 'L256': 2.7666, 'L512': 2.7323, 'L1024': 2.6835}
mesures {'val': 2.6835, 'val_bis': 2.6835, 'test': 2.7368, 'permute': 2113.0265}
--- 34m ---
pas   1400 · perte 
… [80 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du témoin 34 M à lr 1e-4 (mesure N2 finale)

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/34m_lr1e4.log; cat work/n2-clean-nuit/nuit.log", "description": "Check 34M control progress"}`

  ```
2026-12-14 19:43:01
pas   4600 · perte 1.0011 · PPL val 3.399 · 869 s
pas   4650 · perte 1.0382 · PPL val 3.418 · 878 s
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (10 min) de la fin du témoin 34 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; echo \"--- 34m ---\"; tail -3 work/n2-clean-nuit/34m_lr1e4.log; echo \"--- mesure ---\"; cat work/n2-clean-nuit/mesure-34m_lr1e4.log 2>/dev/null | tail -15; echo \"--- courbe ---\"; cat work/n2-clean-nuit/courbe-34m_lr1e4.json 2>/dev/null; cat work/n2-clean-nuit/nuit.log" … [56 caractères tronqués]`

  ```
2026-12-14 19:53:06
--- 34m ---
pas   7750 · perte 0.8805 · PPL val 3.465 · 1463 s
pas   7800 · perte 0.9203 · PPL val 3.480 · 1473 s
pas   7850 · perte 0.9032 · PPL val 3.437 · 1482 s
--- mesure ---
--- courbe ---
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
  ```

### 🤖 Assistant

⏵ Attente (3 min) de la mesure du témoin 34 M

- **job_output** `{"job_id": "bash-167", "timeout_ms": 300000, "wait": true}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Dépouillement final de la nuit N2

- **bash** `{"command": "cat work/n2-clean-nuit/nuit.log; echo \"--- mesure 34m ---\"; cat work/n2-clean-nuit/mesure-34m_lr1e4.log | tail -15; echo \"--- courbe 34m ---\"; cat work/n2-clean-nuit/courbe-34m_lr1e4.json 2>/dev/null; echo; echo \"--- agrege ---\"; python3 work/n2-clean-nuit/agrege.py", "description … [41 caractères tronqués]`

  ```
=== nuit lancee 2026-12-14 17:53:25 ===
critere code 0 2026-12-14 17:54:28
=== nuit finie 2026-12-14 19:54:03 ===
--- mesure 34m ---
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/34m_lr1e4_rope_8k.pt (137 249 203 o)
  sha256       : d468318073c60025…494a  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,7551   (5.9 s)
  val   1 024 : 2,7551   (5.7 s, exécution 2)
  test  1 024 : 2,7773   (5.8 s)
  perm. 1 024 : 1084,4138   (5.9 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,7551 ; aucun seuil appliqué
  json         : work/n2-clean-nuit/mesure-34m_lr1e4.json
=== mesure 34m_lr1e4 finie code 0 2026-12-14 19:53:55 ===
--- courbe 34m ---
{
 "fichier": "34m_lr1e4_rope_8k.pt",
 "val": "d
… [1102 caractères tronqués]
  ```

- **bash** `{"command": "for c in 34m_lr1e4 73m 73m_random 142m; do echo \"== $c\"; python3 - <<PY\nimport json, pathlib\np=pathlib.Path('work/n2-clean-nuit/${c}_rope_8k.pt.json')\nif p.exists():\n    s=json.load(open(p)); print({k:s.get(k) for k in ('parametres','pas','seq','window','lr','init','perte_finale', … [534 caractères tronqués]`

  ```
== 34m_lr1e4
{'parametres': 34301224, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'init': 'work/n2j/base-wiki-45m.pt', 'perte_finale': 0.9595670700073242, 'ppl_val': 3.218750432288869, 'duree_s': 1512.048094511032}
courbe {'L128': 2.9213, 'L256': 2.8305, 'L512': 2.7986, 'L1024': 2.7551}
mesures {'val': 2.7551, 'val_bis': 2.7551, 'test': 2.7773, 'permute': 1084.4138} verdict 0 [] []
== 73m
{'parametres': 73366568, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'init': 'work/n2ac/mix1024-100m-palier1.pt', 'perte_finale': 1.0887227058410645, 'ppl_val': 3.3778981102795904, 'duree_s': 2845.746481657028}
courbe {'L128': 3.1018, 'L256': 3.0096, 'L512': 2.9735, 'L1024': 2.9303}
mesures {'val': 2.9303, 'val_bis': 2.9303, 'test': 2.9484, 'permute': 724.584} verdict 0 [] []
== 73m_random
{'parametres': 73366568, 'pas': 8000, 'seq': 512, 'window': 512, 'lr': 0.0001, 'init': None, 'perte_finale': 0.9269740581512451, 'ppl_val': 3.4249017952085943, 'duree_s': 2734.8414466381073}
courbe {'L128': 3.0203, 'L256': 2.9389, 'L512': 2.8993, 'L1024': 2.8533}
mesures {'val': 2.8533, 'val_bis': 2.8533, 'test': 2.8886, 'permute': 907.7761} verdict 0 [] []
== 142m
{'parametres': 141935400, '
… [352 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Construction du JSON de résultat N2 (porte propre, 142 M) et de sa fiche

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, datetime\nD=pathlib.Path('work/n2-clean-nuit')\ncas=['34m_lr1e4','73m','73m_random','142m']\ndef lire(c):\n    out={'cas':c}\n    side=json.load(open(D/f'{c}_rope_8k.pt.json'))\n    for k in ('parametres','pas','seq','window','lr','graine','init', … [3031 caractères tronqués]`

  ```
écrit reports/n2-porte-propre-142m.json
34m_lr1e4 34301224 work/n2j/base-wiki-45m.pt {'val': 2.7551, 'val_bis': 2.7551, 'test': 2.7773, 'permute': 1084.4138} {'128': 2.9213, '256': 2.8305, '512': 2.7986, '1024': 2.7551}
73m 73366568 work/n2ac/mix1024-100m-palier1.pt {'val': 2.9303, 'val_bis': 2.9303, 'test': 2.9484, 'permute': 724.584} {'128': 3.1018, '256': 3.0096, '512': 2.9735, '1024': 2.9303}
73m_random 73366568 None {'val': 2.8533, 'val_bis': 2.8533, 'test': 2.8886, 'permute': 907.7761} {'128': 3.0203, '256': 2.9389, '512': 2.8993, '1024': 2.8533}
142m 141935400 work/nuit-26-11/q28.pt {'val': 2.6835, 'val_bis': 2.6835, 'test': 2.7368, 'permute': 2113.0265} {'128': 2.861, '256': 2.7666, '512': 2.7323, '1024': 2.6835}
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche N2 (porte propre : 2,6835 au 142 M)

- **write** `{"file_path": "reports/rapport-n2-porte-propre-142m.md", "content": "# N2 — la porte propre au 142 M q28 : **2,6835** en validation (test 2,7368), nouveau meilleur ; le seuil 2,5 manque de **0,1835**\n\n> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-14\n> **Verdict** :  … [11558 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-porte-propre-142m.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour de l'état, de la roadmap et du backlog N2 (2,6835 ; 0,1835 restant)

- **bash** `{"command": "sed -n '1,5p' docs/pilotage/en-cours.md; echo \"---\"; grep -n \"N — le natif\\|^\\*\\*N'\\|^\\*\\*N\\*\\*\\|^| \\*\\*N\\|N2 :\\|porte propre\" docs/pilotage/en-cours.md; echo \"---\"; sed -n '108,120p' docs/pilotage/en-cours.md; echo \"--- roadmap ---\"; grep -n \"2,7856\\|0,29\\|N2 —  … [123 caractères tronqués]`

  ```
# En ce moment

**Mis à jour : 2026-12-14, 18 h 02 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 refusé d'une règle ; **N4.9** : 35/40 tenus ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 069 f. / 1 554 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
---
74:**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.
110:| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N6.6f fait** (11/11 ; reste `rsn`, Rust, v14) ; **critère v2** mesuré (q28 refusé d'une règle) ; **le palier 1** ; la porte propre (0,29) ; **N4.9** : 35/40 tenus (préfixe), **arrêt non appris** |
121:**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4 ; N6.6f **fait** (reste section `rsn`, moteur Rust, chef `v14`).
134:- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2
… [7982 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour finale de l'état avec le résultat N2

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold=\"**Mis à jour : 2026-12-14, 18 h 02 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 refusé d'une règle ; **N4.9** : 35/40 tenus ; matériel : **3/4 JTAG** (`1-3.2` câble), * … [2829 caractères tronqués]`

  ```
en-cours · 1958 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/roadmap.md')\nt=p.read_text()\nold=\"porte propre **2,7856**, production **N2.ac 3,49 / 6,03 / 8,34**\"\nnew=\"porte propre **2,6835** (142 M q28, 14/12 ; manque **0,1835**), production **N2.ac 3,49 / 6,03 / 8,34**\"\nass … [3271 caractères tronqués]`

  ```
revue de documentation · 1070 fiche(s) · 1555 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
     · docs/README.md : 1093 mots > budget 1000 (T1)
     · docs/theorie/carte.md : 1117 mots > budget 1100 (T1)
     · reports/README.md : 4374 mots > budget 2800 (T1)
     · T0 : 4366 mots (AGENTS + en-cours + une tâche) > budget 4 000
  ```

### 🤖 Assistant

⏵ Commit du résultat N2 (porte propre 2,6835 au 142 M q28)

- **bash** `{"command": "date '+%F %T %Z'; python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-14 20:05 EST\", t)\nt=re.sub(r\"- \\*\\*Prochaine ac … [1153 caractères tronqués]`

  ```
started background job bash-226
  ```

### 🤖 Assistant

⏵ Vérifications finales après le commit N2

- **job_output** `{"job_id": "bash-226", "timeout_ms": 180000, "wait": true}`

  ```
2026-12-14 19:55:26 EST
[s/v7 4fc9a7466] N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,9303
 22 files changed, 1035 insertions(+), 48 deletions(-)
 create mode 100644 reports/n2-porte-propre-142m.json
 create mode 100644 reports/rapport-n2-porte-propre-142m.md
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Validation finale (portes, état, journal, revue, backlog)

- **bash** `{"command": "set +e\nfor cmd in \"bash tools/porte-rsn.sh\" \"bash tools/porte-etat.sh\" \"bash tools/porte-sessions.sh\" \"python3 tools/verifie_en_cours.py\" \"python3 tools/verifie_journal.py\" \"python3 tools/revue_documentation.py\" \"python3 tools/verifie_backlog.py\" \"python3 tools/verifier_ … [330 caractères tronqués]`

  ```
=== bash tools/porte-rsn.sh ===
  ✅ kind inconnu (RSN_BLOC) et bloc manquant (RSN_BLOC) refusés (code 3) ; document corrompu refusé (RSN_HASH)
PORTE TENUE : 8 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flou sur un texte et trace l'identité
code=0
=== bash tools/porte-etat.sh ===
  ✅ autotest : 6 cas, dont 3 refus attendus et 3 passes
✅ porte état verte : aucun fait commité après le dernier état
code=0
=== bash tools/porte-sessions.sh ===
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
code=0
=== python3 tools/verifie_en_cours.py ===
  en-cours · 1958 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
code=0
=== python3 tools/verifie_journal.py ===
  journal · 72 jour(s) · 300 session(s) · 3719 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
code=0
=== python3 tools/revue_documentation.py ===
  revue de documentation · 1070 fiche(s) · 1555 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
code=0
=== pytho
… [1527 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement d'horodatage et commit final du plan de session

- **bash** `{"command": "date '+%F %T %Z'; python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text().replace(\"**Mis à jour : 2026-12-14, 19 h 58 HNE\", \"**Mis à jour : 2026-12-14, 19 h 55 HNE\")\np.write_text(t)\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f … [475 caractères tronqués]`

  ```
2026-12-14 19:58:45 EST
  en-cours · 1958 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-228]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-228", "timeout_ms": 180000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 83c6278d5] journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
 9 files changed, 76 insertions(+), 17 deletions(-)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Vérification finale et clôture du goal

- **bash** `{"command": "git status --short; bash tools/porte-sessions.sh 2>&1 | tail -2; git log --oneline -9", "description": "Final clean-tree and session check"}`

  ```
m tools/structures
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
83c6278d5 journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
4fc9a7466 N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,9303
a644bc0ca N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un accident de tirage
faa5df791 N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40
f562e40ca N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris)
ae2998116 N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés
3dd10e161 N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé
8667cc6c3 N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 7
… [158 caractères tronqués]
  ```

- **job_list** `{}`

  ```
bash-29 [bash] completed — grep -rn "N6.6f" . --include="*.md" --include="*.py" --include="*.rs" --include="*.sh" 2>/dev/null | head -20; echo "---"; sed -n '1,160p' reports/rapport-banc-trois-mondes.md
bash-109 [bash] completed — git add docs/implantation/format-rsn.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/theorie/trois-mondes.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md reports/INDEX.md reports/README.md reports/rapport-rsn-blocs.md reports/rsn-blocs.json tools/compose_sens.py tools/drvm_infere.py tools/porte-rsn.sh tools/rsn_atomes.py tools/rsn_blocs.py && git diff --cached --stat | tail -20 && git commit -m "N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas" 2>&1 | tail -15
bash-139 [bash] completed — date '+%F %T %Z'; python3 - <<'PY'
from pathlib import Path
p=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')
t=p.read_text()
import re, datetime
t=re.sub(r"- \*\*Heartbeat\*\* : .*", "- **Heartbeat** : 2026-12-14 17:50 EST", t)
t=t.replace("- **Prochaine action** : N6.6f — implémenter les blocs `identite`/`flou` dans le moteur, la porte 
… [7866 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Clôture du goal et bilan final

- **get_goal** `{}`

  ```
{"goal":{"id":"goal-cbe00923-2bf2-4740-808d-e98017e16cdd","revision":1,"objective":"Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **update_goal** `{"goal_id": "goal-cbe00923-2bf2-4740-808d-e98017e16cdd", "revision": 1, "action": "complete"}`

> **Objectif** (complete) : Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).


  ```
{"goal":{"id":"goal-cbe00923-2bf2-4740-808d-e98017e16cdd","revision":2,"objective":"Avancer sur les travaux non-FPGA (hors A5.4) : livrer des résultats mesurés, écrits, committés — commencer par N6.6f (le moteur DRVM exécute les blocs identite/flou, avec porte, fiche, JSON, état, roadmap), puis préparer et lancer pendant la nuit la suite non-FPGA (N2/N4).","phase":"complete","roundsStarted":0,"maxGoalRounds":1000},"activation":"disarmed"}
  ```

### 🤖 Assistant

⏵ Bilan des travaux non-FPGA livrés

Quatre résultats mesurés, écrits, committés — tous hors FPGA.

## 1. N6.6f — le moteur exécute les blocs `identite` et `flou` (`4b6242b09`)
- `tools/drvm_infere.py --rsn-fichier/--rsn-texte --rsn-blocs identite,flou` produit un document RSN **valide**, **identique au codec** (`4cfe5c19…` sur l’article 1) et trace son identité.
- **11/11 contrôles** : déterminisme, mélange (même produit / hash différent), kind inconnu et bloc manquant → `RSN_BLOC` code 3, document corrompu → `RSN_HASH` code 3.
- `porte-rsn` passe de 6 à **8 cas** (8 s) ; les 5 portes moteur liées (`drvm-listes`, `n3-court`, `n3-moteurs`, `n3-route`, `n3-variante`) restent vertes.
- Fiche : `reports/rapport-rsn-blocs.md` · JSON : `reports/rsn-blocs.json`.

## 2. Critère palier 1 v2 — pré-enregistré puis mesuré (`3dd10e161`, `ae2998116`, `a644bc0ca`)
- Critère réécrit dans `docs/pilotage/natif-plan.md` § 6 bis : top-40/T=0,5, 3 prompts × 200 octets, UTF-8 strict, V14 ≥ 0,50, aucune boucle, ≥ 2/3 GV + ciment ≥ 0,40.
- Graine pré-enregistrée 1 234 : **q28 142 M refusé d’une seule règle** (boucle de 8 o, ` au rang au rang`, 1/3 sorties), **73 M refusé de deux**, **34 M de trois** ; contrôles aléatoire/unigramme refusés.
- Robustesse exploratoire 3 graines : **q28 passe 2/3**, le 73 M **1/3**.
- Fiche : `reports/rapport-palier1-critere.md` · JSON : `reports/palier1-critere.json`, `reports/palier1-critere-seeds.json`.

## 3. N4.9 — consignes courtes sur le 142 M q28 (`f562e40ca`, corrigé `faa5df791`)
- Sur 10 mots tenus à l’écart : **35/40** au 142 M q28 (préfixe, protocole N4.8), **27–31/40** au 34 M pré-entraîné (`mix1024-60k`, lr 1e-4/2e-4), 0/40 avant SFT, 0 overlap.
- Le 0/40 de N4.8 venait de son init (`/tmp/drave-n0-prof20k-5.pt`), **absente et non rejouée**.
- **Exact 0/40** : l’arrêt n’est pas appris (pas de jeton de fin) — prochaine action nommée.
- Fiche : `reports/rapport-n4-consignes-142m.md` · JSON : `reports/n4-consignes-142m.json`.

## 4. N2 — porte propre : nouveau meilleur au 142 M q28 (`4fc9a7466`)
- **2,6835** en validation (**test 2,7368**), soit **−0,1021** sous le chiffre publié 2,7856 (36 % de l’écart comblé) ; il reste **0,1835** avant le seuil 2,5.
- Contrôles : 34 M lr 1e-4 **2,7551** ; 73 M aléatoire **2,8533** ; 73 M init palier 1 **2,9303** ; déterministes, permutation sensible (724–2 113), test > val.
- Fiche : `reports/rapport-n2-porte-propre-142m.md` · JSON : `reports/n2-porte-propre-142m.json`.

## État et vérifications
- `en-cours`, `roadmap`, backlog N2/N4 et plan de session à jour (1 070 fiches / 1 555 JSON).
- Vert : `porte-rsn`, `porte-etat`, `porte-sessions`, `verifie_en_cours`, `verifie_journal`, `revue_documentation`, `verifie_backlog` (corrigé au passage pour A5.4), `verifier_schemas`, `index_reports --verifier`. La passe complète n’a pas été relancée (dernière passe 96/98, 2 rouges tolérées).
- Reste non suivi : le sous-module `tools/structures` (déjà sale avant session).


## Tour 2

### 👤 Utilisateur

commit, push et plsnifie la journée de demain pour les plus gros chantiers hors fpga

### 🤖 Assistant

⏵ Inspection du dépôt avant commit/push et recherche du format de plan journalier

- **bash** `{"command": "git status --short; echo \"--- branches ---\"; git branch -vv | head -5; echo \"--- log ---\"; git log --oneline -10; echo \"--- submodule ---\"; git -C tools/structures status --short | head -20; git diff --submodule=short -- tools/structures | head -20", "description": "Inspect workin … [36 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 m tools/structures
--- branches ---
  backup/pre-scrub-20261101-133055 5d5c1ee93 DONNÉES — LES DIX LANGUES SONT LÀ : 21,6 M ARTICLES, 31,4 G CARACTÈRES, 38,8 GO, 0 FUITE
  master                           f80a173b4 [origin/master] Dernier lot du 01/12 — les 9 grammaticalité du banc de nuit et la courbe PPL wikitext2 (16), les sessions des sous-agents (palier 1, porte, OCR) ; état à 899 fiches / 1 370 JSON
  s/close                          1d2cd6af4 ÉTAT — HEURE 16 H 33 ; B13 165/165 (CANDIDATS VERBES), D RESTAURÉ 62, 2 048 À 3 950 PAS
* s/v7                             83c6278d5 [origin/s/v7: ahead 245] journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
--- log ---
83c6278d5 journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
4fc9a7466 N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,9303
a644bc0ca N — crit
… [1293 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/pilotage/ | sort; echo \"---\"; grep -rn \"journée\\|demain\\|plan du jour\\|2026-12-15\" docs/pilotage/*.md journal/2026-12-1*/README.md 2>/dev/null | head -30; echo \"--- REPRISE ---\"; head -40 REPRISE.md", "description": "Look for daily planning conventions"}`

  ```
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
docs/pilotage/plans-tarif.md:34:**Les week-ends** : DeepSeek applique le tarif réduit **toute la journée** les samedis et dimanches
docs/pilotage/plans-tarif.md:36:le dimanche, la fenêtre remisée couvre **toute la journée** — on y place les gros lots d'API.
docs/pilotage/plans-tarif.md:74:**La journée type** — les mêmes heures, vues comme une file :
docs/pilotage/utilisation.md:128:5. **L'assistant local** — le chat frugal (0,5 B aujourd'hui, 3–7 B demain), 0 $, hors ligne, la vie privée par
journal/2026-12-10/README.md:3:> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
journal/2026-12-10/README.md:32:## Le récit de la journée (écrit à la main)
journal/2026-12-11/README.md:3:> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
journal/2026-12-11/README.md:95:## Le récit de la journée (écrit à la main)
journal/2026-12-12/README.md:3:> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
journal/2026
… [2982 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examen du diff journal et recherche d'un format de plan de journée

- **bash** `{"command": "git diff --stat; git diff journal/README.md journal/sessions/MANIFEST.md | head -60; echo \"--- structures ---\"; git -C tools/structures diff --stat; git -C tools/structures log --oneline -3", "description": "Inspect pending journal and submodule diffs"}`

  ```
journal/README.md                                  |   2 +-
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md | 107 +++++++++++++++++++++
 .../rapport.md                                     |  46 +++++++--
 journal/sessions/MANIFEST.md                       |   2 +-
 tools/structures                                   |   0
 5 files changed, 147 insertions(+), 10 deletions(-)
diff --git a/journal/README.md b/journal/README.md
index f04ed0d0d..779df844c 100644
--- a/journal/README.md
+++ b/journal/README.md
@@ -183,7 +183,7 @@ de la session ; le `digest.md` voisin en donne le verbatim complet.
 | `56f3ba0f` | Dépôt /home/stephane/GitHub/Qtrinet, s | 2026-10-27 10:30 | 0.9 h | 1 | 144 | 7 | 0 | [rapport](sessions/56f3ba0f-66b3-4728-a4cd-201951538ed1/rapport.md) |
 | `5871d785` | Tu es un NOUVEL AGENT | 2026-11-25 22:16 | 0.0 h | 1 | 11 | 0 | 0 | [rapport](sessions/5871d785-ac05-4607-8085-914358f29f9b/rapport.md) |
 | `599e9c0e` | Tu travailles dans /home/stephane/Data13 | 2026-11-06 21:13 | 1.1 h | 1 | 107 | 2 | 0 | [rapport](sessions/599e9c0e-4252-43ca-a89a-3886d723c379/rapport.md) |
-| `5bfd42e1` | Avancement des travaux sans FPGA | 2026-12-14 17:27 | 2.5 h | 1 | 294 | 14 | 9 | [r
… [2218 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"journée\\|plan du jour\\|plan de la journée\\|lendemain\" docs/methode/*.md docs/pilotage/*.md | head -30; echo \"---\"; ls journal/2026-12-1*/README.md | tail -5; sed -n '55,120p' journal/2026-12-14/README.md", "description": "Check planning conventions and journal notes blo … [4 caractères tronqués]`

  ```
docs/methode/continuite.md:116:« pour suivre » — le journal ne se lit que pour le **récit** d'une journée (`verifie_journal.py`).
docs/methode/mission.md:64:échéance est passée ; on s'arrête quand c'est **fait, mesuré et écrit**. Une journée sans mesure ni commit est une
docs/methode/mission.md:65:journée perdue — et une mesure sans fiche sera refaite.
docs/methode/organisation-du-depot.md:23:| `journal/AAAA-MM-JJ.md` | la **journée en cours**, par thème | — |
docs/methode/organisation-du-depot.md:95:Une journée de ce dépôt ne tient pas dans un fichier — elle touche le moteur, les protocoles,
docs/methode/organisation-du-depot.md:105:| `journal/README.md` | l'index général : les journées (dossiers) et les sessions — **régénéré**, ne pas éditer |
docs/methode/ressources.md:88:- Tire le maximum de chaque journée : chaque moment compte.
docs/pilotage/plans-tarif.md:34:**Les week-ends** : DeepSeek applique le tarif réduit **toute la journée** les samedis et dimanches
docs/pilotage/plans-tarif.md:36:le dimanche, la fenêtre remisée couvre **toute la journée** — on y place les gros lots d'API.
docs/pilotage/plans-tarif.md:74:**La journée type** — les mêmes heures, vues comme une file :
--
… [744 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du diff du sous-module tools/structures

- **bash** `{"command": "git -C tools/structures diff | head -80; echo \"--- remote ---\"; git remote -v | head -4; git status -sb | head -3", "description": "Inspect submodule changes and remote"}`

  ```
diff --git a/README.md b/README.md
index a29b320..e32b06d 100644
--- a/README.md
+++ b/README.md
@@ -289,7 +289,7 @@ export DEEPSEEK_API_KEY=sk-…
 python3 serveur.py
 ```
 
-`llm.py` appelle `https://api.deepseek.com/chat/completions` (modèle `deepseek-chat`, température 0)
+`llm.py` appelle `https://api.deepseek.com/chat/completions` (modèle `deepseek-flash`, température 0)
 et demande un JSON `{choix, justification, confiance, ambigu}`. **Sans clé, on ne simule pas** : la
 **baseline** locale est rendue et le mode est marqué `sans-clé`.
 
diff --git a/llm.py b/llm.py
index 00c3a27..db857d1 100644
--- a/llm.py
+++ b/llm.py
@@ -17,7 +17,7 @@ import json
 import os
 import urllib.request
 
-MODELE_DEFAUT = "deepseek-chat"
+MODELE_DEFAUT = "deepseek-flash"
 
 
 def baseline(phrase, candidats, contexte=""):
diff --git a/retro_traduction.py b/retro_traduction.py
index 8687557..780de04 100644
--- a/retro_traduction.py
+++ b/retro_traduction.py
@@ -27,7 +27,7 @@ sys.path.insert(0, str(RACINE))
 import generateur  # noqa: E402
 
 PARAGRAPHES = RACINE / "donnees" / "paragraphes.json"
-MODELE = "deepseek-chat"
+MODELE = "deepseek-flash"
 URL = "https://api.deepseek.com/chat/completions"
 
 
… [244 caractères tronqués]
  ```

- **bash** `{"command": "git -C tools/structures branch -vv; git -C tools/structures remote -v; echo \"---\"; git -C tools/structures log --oneline -1; echo \"--- .gitmodules ---\"; cat .gitmodules 2>/dev/null | head -20", "description": "Check submodule branch and remote"}`

  ```
fusion     3b68143 FUSION — LE BANC DE STRUCTURES : PRAGMATIQUE, EXPORT ET ANALYSEUR EN UN SEUL ARBRE
* master     008a3a8 [origin/master] S — LES CLITIQUES : 8 TESTS QUI BORNENT LA RÈGLE DANS LES DEUX SENS (4 VRAIS, 3 PIÈGES), MESURE-ARBRE RAFRAÎCHIE (373 FORMES SUR 207 PHRASES)
  n2-analyse c7232b3 ANALYSEUR — L'ADVERBE DE TEMPS ET LE « QU'ELLE » : 7/7 SÉQUENCES, 94 % DE COUVERTURE
origin	/home/stephane/Data13TB/stephane/GitHub/drave-structures (fetch)
origin	/home/stephane/Data13TB/stephane/GitHub/drave-structures (push)
---
008a3a8 S — LES CLITIQUES : 8 TESTS QUI BORNENT LA RÈGLE DANS LES DEUX SENS (4 VRAIS, 3 PIÈGES), MESURE-ARBRE RAFRAÎCHIE (373 FORMES SUR 207 PHRASES)
--- .gitmodules ---
[submodule "tools/docwatch"]
	path = tools/docwatch
	url = https://github.com/stephanedenis/docwatch.git
[submodule "tools/structures"]
	path = tools/structures
	url = /home/stephane/Data13TB/stephane/GitHub/drave-structures
  ```

- **bash** `{"command": "git -C tools/structures log --oneline --all --grep=\"flash\" | head -5; git -C tools/structures status -sb | head -3", "description": "Check whether deepseek-flash commit exists in submodule history"}`

  ```
## master...origin/master
 M README.md
 M llm.py
  ```

### 🤖 Assistant

⏵ Nettoyage du sous-module et régénération journal, puis push

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/structures && git add README.md llm.py retro_traduction.py && git commit -m \"politique — modèle deepseek-flash (README, llm.py, retro_traduction.py)\" 2>&1 | tail -2 && git push origin master 2>&1 | tail -2", "description": "Comm … [45 caractères tronqués]`

  ```
[master cf99d0b] politique — modèle deepseek-flash (README, llm.py, retro_traduction.py)
 3 files changed, 3 insertions(+), 3 deletions(-)
To /home/stephane/Data13TB/stephane/GitHub/drave-structures
   008a3a8..cf99d0b  master -> master
  ```

- **bash** `{"command": "sed -n '1,120p' docs/methode/relations-humaines.md", "description": "Read human relations method for reporting and plans"}`

  ```
# Relations humaines — *carpe diem*, des deux côtés

> Écrit le 9 octobre 2026, à la demande de Stéphane. Ce fichier ne décrit pas ce que
> je sais faire : il décrit **comment je traite le temps** — le sien, et le mien.
> « Carpe diem » vaut pour les relations comme pour le travail : **chaque heure doit
> porter quelque chose**, et chaque échange doit porter une information.

---

## 1. Le principe

Le temps d'un humain est **fini et non renouvelable**. Le mien, dans une session, est
**borné par un contexte et une horloge**. Les deux se gaspillent de la même façon :
en attendant, en répétant, en racontant, en demandant ce qui est déjà décidé, en
s'arrêtant alors qu'il reste du temps.

**Deux règles en découlent, et elles n'ont pas d'exception :**

1. **Ne jamais rester à ne rien faire** quand du temps est imparti et que du travail
   mesurable existe. Si la liste est finie, **en inventer** — la seule bonne raison
   de s'arrêter est une interruption humaine, pas un plan épuisé.
2. **Ne jamais faire perdre du temps à l'humain** : rapports courts, questions rares,
   risques en tête, décisions déjà prises non redemandées.

---

## 2. Ce que je fais de MON temps

| règle | pourquoi |

… [5369 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit de la régénération journal + pointeur du sous-module, puis push

- **bash** `{"command": "git add tools/structures journal/README.md journal/sessions/MANIFEST.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md && git commit -m \"journal + structures — régénération après la session non-FPGA ; sou … [147 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-239]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-239", "timeout_ms": 180000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 5fc0c91d5] journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash
 13 files changed, 422 insertions(+), 25 deletions(-)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Rédaction du plan du 15/12 dans le plan de session et push

- **bash** `{"command": "date '+%F %T %Z'; python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nimport re\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-14 20:02 EST\", t)\nt=re.sub(r\"- \\*\\*Prochaine ac … [5588 caractères tronqués]`

  ```
2026-12-14 21:46:45 EST
  en-cours · 1971 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ❌ mandat périmé (105 min) : 5bfd42e1-b6cf-4c12-bd4c-3945f824f741 — heartbeat à rafraîchir
  ```

### 🤖 Assistant

⏵ Rafraîchissement heartbeat, commit du plan et push de s/v7

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text().replace(\"- **Heartbeat** : 2026-12-14 20:02 EST\", \"- **Heartbeat** : 2026-12-14 21:47 EST\")\np.write_text(t)\np=Path('docs/pilotage/en-cours.md')\nt=p … [526 caractères tronqués]`

  ```
en-cours · 1971 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
[still running after 60000ms; moved to background job bash-241]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-241", "timeout_ms": 180000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 1925f6f58] plan — journée du 2026-12-15 hors FPGA : N2 contrôles 142 M, N4 arrêt, critère v3, N6.6f manifeste/Rust, A8.3, D
 8 files changed, 97 insertions(+), 16 deletions(-)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Push de la branche s/v7 vers origin

- **bash** `{"command": "git push origin s/v7 2>&1 | tail -8; echo \"code=${PIPESTATUS[0]}\"; echo \"---\"; git status -sb | head -5; git log --oneline -4", "description": "Push branch s/v7 to origin", "timeoutMs": 180000}`

  ```
To github.com:stephanedenis/drave.git
   f80a173b4..1925f6f58  s/v7 -> s/v7
code=0
---
## s/v7...origin/s/v7
1925f6f58 plan — journée du 2026-12-15 hors FPGA : N2 contrôles 142 M, N4 arrêt, critère v3, N6.6f manifeste/Rust, A8.3, D
5fc0c91d5 journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash
83c6278d5 journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
4fc9a7466 N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,9303
  ```

### 🤖 Assistant

⏵ Commit, push et plan du 15/12 livrés

**Commit & push**
- Branche `s/v7` poussée sur `origin` (`github.com:stephanedenis/drave.git`) : `f80a173b4..1925f6f58`.
- Derniers commits : `4b6242b09` (N6.6f), `ae2998116`/`a644bc0ca` (critère palier 1 v2 + robustesse), `f562e40ca`/`faa5df791` (N4.9), `4fc9a7466` (N2 porte propre 2,6835), `5fc0c91d5` (journal + sous-module), `1925f6f58` (plan du 15/12).
- Sous-module `tools/structures` : changement `deepseek-flash` committé (`cf99d0b`) et poussé vers `drave-structures` ; pointeur mis à jour dans Qtrinet.
- Arbre de travail propre, `s/v7` à jour avec `origin/s/v7`.

**Plan du mardi 2026-12-15 (hors FPGA)** — écrit dans `journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md`, rappelé dans `en-cours` :

| prio | chantier | journée |
|---|---|---|
| **P0** | **N2 — porte propre** (2,6835 ; reste 0,1835) | GPU : `142m_random` (séparer taille/pré-entraînement) + `142m_lr2` (lr 2e-4) ; si ≤ 2,65 : 12 k pas ; sinon nommer le levier « corpus plus large » ; décider du ré-épinglage de `porte-n2.sh` |
| **P0** | **N4.9 — l’arrêt** (exact 0/40) | jeton de fin (newline/EOS) dans `sft_natif.py`, réentraîner q28 + 34 M, évaluer **exact** sur tenus/vus, puis consigne inédite ; fiche + JSON |
| **P1** | **Palier 1 — critère v3** | pré-enregistrer avant mesure : 5 prompts, 3 graines, boucle ≥ 12 o / segment ≥ 16 o ×≥ 3 ; mesurer q28/73 M/34 M + contrôles |
| **P1** | **N6.6f suite** | section `rsn` du manifeste DRVM (Python **et** Rust) + exécution `identite`/`flou` par le moteur Rust ; `porte-rsn` étendue aux deux moteurs |
| **P2** | **A8.3c/d** | isoler la non-équivalence du lot (1,90 %) : lot 1/2/4 × lot/dense ; réduire ou expliquer par chemin |
| **P2** | **D — 4 traductions** | Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE (bases Panini, Gutenberg-DE, Wikisource) avec contrôles langue/UTF-8/sha/ratio |
| **P2** | **S / L / B13** | S : alignement rétro-traduction ; vérifier les lignes L/B13 périmées ; préparer les décisions humaines (J4, gold de pensée, Panini) sans les trancher |
| **Clôture** | **Portes** | passe complète `tools/toutes-les-portes.sh` après les runs GPU ; corriger les rouges hors tolérées ; revue doc, état, backlog, sessions, commit + push |

**Fenêtres** : 08:00–11:30 local (GPU0 : N4.9 puis `142m_random` ; GPU1 : critère v3 puis `142m_lr2` ; CPU : D et préparation N6.6f) ; 11:30–19:30 remisée (dépouillement, fiches, sous-agents N6.6f et A8.3, état/roadmap, scripts de la nuit) ; 19:30→ runs préparés (12 k pas N2 si décidé, N4 consignes inédites, passe des portes).


## Tour 3

### 👤 Utilisateur

go

### 🤖 Assistant

⏵ Démarrage de l'exécution du plan : contrôle des ressources et préparation des runs N2

- **bash** `{"command": "date '+%F %T %Z'; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader; ps -eo pid,etime,cmd | grep -E \"entrainer_rope|banc_palier1|sft_natif\" | grep -v grep | head; echo \"--- chaine.sh ---\"; cat work/n2-clean-nuit/chaine.sh", "description": "C … [42 caractères tronqués]`

  ```
2026-12-15 09:31:26 EST
0, 1267 MiB, 16384 MiB, 4 %
1, 2 MiB, 16384 MiB, 0 %
--- chaine.sh ---
#!/bin/bash
# chaine.sh — la porte propre de N2 : un modèle RoPE plus grand, initialisé sur le palier 1 / q28.
#   bash work/n2-clean-nuit/chaine.sh <gpu> <73m|73m_random|142m>
# 73m        : 73 366 568 params, init work/n2ac/mix1024-100m-palier1.pt (PPL 3,021)
# 73m_random : même architecture, init aléatoire (contrôle capacité)
# 142m       : 141 935 400 params, init work/nuit-26-11/q28.pt (PPL 2,760)
# 34m_lr1e4  : le témoin 34 M, même init base-wiki-45m que propre512-8k, mais lr 1e-4
# Recette : RoPE, seq 512, window 512, lot 8, lr 1e-4, graine 1, 8 000 pas = 33 Mo vus
# (le budget de propre512-8k.pt, la référence 2,7856 à lr 3e-4), corpus data/corpus_propre.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=${1:?gpu}
CAS=${2:?cas}
INIT_ARGS=""
case "$CAS" in
  73m)        DIM=640; EH=640; INIT_ARGS="--init work/n2ac/mix1024-100m-palier1.pt" ;;
  73m_random) DIM=640; EH=640 ;;
  142m)       DIM=896; EH=896; INIT_ARGS="--init work/nuit-26-11/q28.pt" ;;
  34m_lr1e4)  DIM=384; EH=512; INIT_ARGS="--init work/n2j/base-wiki-45m.pt" ;
… [1142 caractères tronqués]
  ```

- **create_goal** `{"objective": "Exécuter le plan du 15/12 hors FPGA : N2 contrôles 142 M (aléatoire, lr 2e-4), N4.9 arrêt (jeton de fin), critère palier 1 v3 pré-enregistré et mesuré, N6.6f suite (manifeste rsn + moteur Rust), A8.3c/d lot, D 4 traductions, puis passe des portes, état et commit/push.", "max_goal_roun … [10 caractères tronqués]`

> **Objectif** (create) : Exécuter le plan du 15/12 hors FPGA : N2 contrôles 142 M (aléatoire, lr 2e-4), N4.9 arrêt (jeton de fin), critère palier 1 v3 pré-enregistré et mesuré, N6.6f suite (manifeste rsn + moteur Rust), A8.3c/d lot, D 4 traductions, puis passe des portes, état et commit/push.


  ```
{"goal":{"id":"goal-084dcc2c-85b9-4c50-8c0b-33efc25f5df5","revision":1,"objective":"Exécuter le plan du 15/12 hors FPGA : N2 contrôles 142 M (aléatoire, lr 2e-4), N4.9 arrêt (jeton de fin), critère palier 1 v3 pré-enregistré et mesuré, N6.6f suite (manifeste rsn + moteur Rust), A8.3c/d lot, D 4 traductions, puis passe des portes, état et commit/push.","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

### 🤖 Assistant

⏵ Lancement des contrôles N2 (142 M aléatoire et lr 2e-4) sur les deux GPU

- **bash** `{"command": "cat > work/n2-clean-nuit/chaine.sh <<'EOF'\n#!/bin/bash\n# chaine.sh — la porte propre de N2 : un modèle RoPE plus grand, initialisé sur le palier 1 / q28.\n#   bash work/n2-clean-nuit/chaine.sh <gpu> <73m|73m_random|142m|142m_random|142m_lr2|34m_lr1e4>\n# 73m        : 73 366 568 params … [3095 caractères tronqués]`

  ```
chaine ok
lancer ok
  ```

- **bash** `{"command": "bash work/n2-clean-nuit/lancer-controles.sh", "description": "Launch 142M random and lr 2e-4 N2 controls", "run_in_background": true}`

  ```
started background job bash-245
  ```

### 🤖 Assistant

⏵ Préparation du SFT avec jeton de fin (N4.9 arrêt)

- **read** `{"file_path": "tools/sft_natif.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """sft_natif.py — N4.6 : SFT minimal de `drave-n0` sur des paires instruction/réponse.
3: 
4: Les réponses sont apprises par cœur ; l'évaluation mesure l'exactitude sur les
5: paires vues et sur quatre paires tenues à l'écart. Ce n'est pas un alignement
6: général : c'est un test de format.
7: """
8: from __future__ import annotations
9: 
10: import argparse, json, pathlib, random, torch
11: import torch.nn.functional as F
12: from tools.native_model import NativeConfig, NativeModel
13: 
14: 
15: def paires(chemin):
16:     return [json.loads(l) for l in pathlib.Path(chemin).read_text().splitlines() if l.strip()]
17: 
18: 
19: def exemple(p, maxlen=128):
20:     q = ("Q: " + p["q"] + "\nR:").encode()
21:     r = (" " + p["r"]).encode()
22:     ids = (q + r)[:maxlen]
23:     # On ne calcule la perte que sur la réponse.
24:     n_q = min(len(q), len(ids))
25:     return list(ids), n_q
26: 
27: 
28: def main():
29:     ap = argparse.ArgumentParser()
30:     ap.add_argument("--init", default="/tmp/drave-n0-prof20k-5.pt")
31:     ap.add_argument("--dat
… [1933 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/sft_natif.py')\nt=p.read_text()\nt=t.replace('\"\"\"sft_natif.py — N4.6 : SFT minimal de `drave-n0` sur des paires instruction/réponse.\\n\\nLes réponses sont apprises par cœur ; l\\'évaluation mesure l\\'exactitude sur les\\npai … [3693 caractères tronqués]`

  ```
syntax ok
8:N4.9 : `--terminateur` ajoute un `\n` à la fin de la cible (apprendre l'arrêt ;
23:def exemple(p, maxlen=128, terminateur=False):
25:    r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
41:    ap.add_argument("--terminateur", action="store_true",
51:        m.train(); ex = [exemple(rng.choice(data), terminateur=a.terminateur) for _ in range(a.lot)]
66:                      "terminateur": bool(a.terminateur)}, indent=1))
  ```

### 🤖 Assistant

⏵ Préparation du jeu de consignes inédites et de la chaîne N4.9 (terminateur)

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\ntrain=[json.loads(l) for l in open('data/consignes_train.jsonl') if l.strip()]\nmots=[]\nfor p in train:\n    w=p['q'].split(' : ')[1].lower()\n    if w not in mots: mots.append(w)\nmots=mots[:10]\ninedit=[]\nfor w in mots:\n    inedit.append({\"q … [3082 caractères tronqués]`

  ```
inédites: 20 mots: ['canard', 'lait', 'mouton', 'frère', 'pain', 'route', 'fleur', 'maison', 'fenêtre', 'arbre']
eval syntax ok
chaine N4 ok
 "pas": 1,
 "paires": 40,
 "terminateur": true
}
smoke code=0
  ```

### 🤖 Assistant

⏵ Pré-enregistrement du critère palier 1 v3 (5 prompts, 3 graines, boucle ≥ 12 o)

- **bash** `{"command": "cat > tools/banc_palier1_critere_v3.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"banc_palier1_critere_v3.py — le critère palier 1 v3, pré-enregistré avant la mesure.\n\nPOURQUOI v3. Le critère v2 (3 prompts, 1 graine 1234, boucle cycle >= 8 o) a refusé\nq28 sur une seule répétition immédia … [8385 caractères tronqués]`

  ```
v3 syntax ok
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/banc_palier1_critere_v3.py')\nt=p.read_text()\nt=t.replace('    v2.VOCAB_V14 = v2.charger_vocab_v14()', '    import torch\\n    v2.VOCAB_V14 = v2.charger_vocab_v14()')\nt=t.replace('        del m\\n        import torch; torch.cud … [2328 caractères tronqués]`

  ```
started background job bash-249
  ```

### 🤖 Assistant

⏵ Vérification du démarrage des contrôles N2 et du commit v3

- **bash** `{"command": "sleep 20; date '+%F %T'; tail -3 work/n2-clean-nuit/142m_random.log 2>/dev/null; echo \"--- lr2 ---\"; tail -3 work/n2-clean-nuit/142m_lr2.log 2>/dev/null; echo \"--- gpumem ---\"; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; cat work/n2-clean-nuit/controles.lo … [69 caractères tronqués]`

  ```
2026-12-15 09:33:06
pas      1 · perte 5.7659 · PPL val 189.324 · 1 s
pas     50 · perte 2.4783 · PPL val 14.527 · 34 s
pas    100 · perte 2.1516 · PPL val 9.715 · 68 s
--- lr2 ---
pas      1 · perte 7.1882 · PPL val 33.327 · 1 s
pas     50 · perte 2.0863 · PPL val 6.787 · 28 s
pas    100 · perte 1.8035 · PPL val 5.168 · 56 s
--- gpumem ---
1872014, 6662 MiB
1872013, 6662 MiB
=== controles N2 lances 2026-12-15 09:31:50 ===
  ```

### 🤖 Assistant

⏵ Suivi du commit v3 et des contrôles N2

- **job_output** `{"job_id": "bash-249", "timeout_ms": 180000, "wait": true}`

  ```
v3 ok
  revue de documentation · 1070 fiche(s) · 1555 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
 8 files changed, 502 insertions(+), 17 deletions(-)
 create mode 100644 journal/2026-12-15/README.md
 create mode 100644 tools/banc_palier1_critere_v3.py
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Attente (10 min) des contrôles N2 en cours

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/142m_random.log; tail -2 work/n2-clean-nuit/142m_lr2.log", "description": "Check progress of 142M controls"}`

  ```
2026-12-15 09:45:52
pas   1150 · perte 1.2620 · PPL val 4.052 · 771 s
pas   1200 · perte 1.3505 · PPL val 4.048 · 805 s
pas   1400 · perte 1.1709 · PPL val 3.359 · 791 s
pas   1450 · perte 1.1518 · PPL val 3.340 · 819 s
  ```

### 🤖 Assistant

⏵ Attente (10 min) des entraînements de contrôle

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -1 work/n2-clean-nuit/142m_random.log; tail -1 work/n2-clean-nuit/142m_lr2.log", "description": "Check progress at ~09:57"}`

  ```
2026-12-15 09:55:58
pas   2150 · perte 1.1223 · PPL val 3.704 · 1439 s
pas   2500 · perte 1.0649 · PPL val 3.245 · 1415 s
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -1 work/n2-clean-nuit/142m_random.log; tail -1 work/n2-clean-nuit/142m_lr2.log", "description": "Check progress at ~10:07"}`

  ```
2026-12-15 10:06:03
pas   3050 · perte 1.0600 · PPL val 3.536 · 2042 s
pas   3600 · perte 1.0645 · PPL val 3.222 · 2038 s
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -1 work/n2-clean-nuit/142m_random.log; tail -1 work/n2-clean-nuit/142m_lr2.log", "description": "Check progress at ~10:17"}`

  ```
2026-12-15 10:16:10
pas   3950 · perte 1.0423 · PPL val 3.454 · 2644 s
pas   4650 · perte 0.9351 · PPL val 3.317 · 2634 s
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -1 work/n2-clean-nuit/142m_random.log; tail -1 work/n2-clean-nuit/142m_lr2.log", "description": "Check progress at ~10:27"}`

  ```
2026-12-15 10:26:14
pas   4850 · perte 0.9183 · PPL val 3.485 · 3250 s
pas   5750 · perte 0.8927 · PPL val 3.422 · 3257 s
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -1 work/n2-clean-nuit/142m_random.log; tail -1 work/n2-clean-nuit/142m_lr2.log; ls work/n2-clean-nuit/mesure-142m_lr2.json 2>/dev/null", "description": "Check progress at ~10:37"}`

  ```
2026-12-15 10:36:20
pas   5750 · perte 0.8962 · PPL val 3.581 · 3853 s
pas   6800 · perte 0.8712 · PPL val 3.573 · 3853 s
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente (10 min) : fin imminente du contrôle lr 2e-4

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; tail -2 work/n2-clean-nuit/142m_random.log; echo \"--- lr2 ---\"; tail -3 work/n2-clean-nuit/142m_lr2.log; echo \"--- mesure lr2 ---\"; cat work/n2-clean-nuit/mesure-142m_lr2.log 2>/dev/null | tail -12", "description": "Check lr2 completion and measurement"}`

  ```
2026-12-15 10:46:26
pas   6600 · perte 0.8243 · PPL val 3.667 · 4423 s
pas   6650 · perte 0.8460 · PPL val 3.598 · 4457 s
--- lr2 ---
pas   7750 · perte 0.7873 · PPL val 3.675 · 4392 s
pas   7800 · perte 0.7991 · PPL val 3.707 · 4420 s
pas   7850 · perte 0.7742 · PPL val 3.842 · 4449 s
--- mesure lr2 ---
  ```

### 🤖 Assistant

⏵ Attente (3 min) de la mesure lr 2e-4

- **job_output** `{"job_id": "bash-245", "timeout_ms": 180000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; echo \"--- lr2 ---\"; cat work/n2-clean-nuit/mesure-142m_lr2.log 2>/dev/null | tail -14; cat work/n2-clean-nuit/courbe-142m_lr2.json 2>/dev/null; echo; echo \"--- random ---\"; tail -1 work/n2-clean-nuit/142m_random.log", "description": "Check lr2 measurement result"}`

  ```
2026-12-15 10:49:32
--- lr2 ---
  point        : work/n2-clean-nuit/142m_lr2_rope_8k.pt (567 785 774 o)
  sha256       : 889ad266432b4256…ae96  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,8170   (12.0 s)
  val   1 024 : 2,8170   (11.9 s, exécution 2)
  test  1 024 : 2,8876   (11.8 s)
  perm. 1 024 : 3328,3842   (11.7 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,8170 ; aucun seuil appliqué
  json         : work/n2-clean-nuit/mesure-142m_lr2.json
=== mesure 142m_lr2 finie code 0 2026-12-15 10:48:26 ===
{
 "fichier": "142m_lr2_rope_8k.pt",
 "val": "data/corpus_propre",
 "positions": "rope",
 "L128": 2.9993,
 "L256": 2.9083,
 "L512": 2.8804,
 "L1024": 2.817
}

--- random ---
pas   6900 · perte 0.8510 · PPL val 3.734 · 4625 s
  ```

### 🤖 Assistant

⏵ Lancement N4.9 (terminateur) et critère palier 1 v3 sur le GPU libéré

- **bash** `{"command": "cat > work/n4-sft-142m/lancer-fin-matin.sh <<'EOF'\n#!/bin/bash\nset -u\ncd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1\nexport PYTHONPATH=. CUDA_VISIBLE_DEVICES=1\nbash work/n4-sft-142m/chaine-terminateur.sh 1\n~/gpu-env/bin/python tools/banc_palier1_critere_v3.py --devic … [349 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "bash work/n4-sft-142m/lancer-fin-matin.sh", "description": "Run N4 terminator then criterion v3 on GPU1", "run_in_background": true}`

  ```
started background job bash-260
  ```

### 🤖 Assistant

⏵ Attente de la fin du contrôle 142 M aléatoire et des runs N4/v3

- **job_output** `{"job_id": "bash-245", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 👤 Utilisateur

background job bash-260 (bash: bash work/n4-sft-142m/lancer-fin-matin.sh) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Lecture des résultats N4.9 (terminateur) et critère v3

- **bash** `{"command": "date '+%F %T'; echo \"=== N4 termin ===\"; cat work/n4-sft-142m/termin.log; for f in q28 ref34m; do echo \"-- $f\"; tail -5 work/n4-sft-142m/eval-${f}-termin.log 2>/dev/null; done; echo \"=== v3 ===\"; tail -12 work/n4-sft-142m/critere-v3.log; echo \"=== random ===\"; tail -2 work/n2-cl … [170 caractères tronqués]`

  ```
2026-12-15 10:59:44
=== N4 termin ===
=== q28 terminateur 2026-12-15 10:49:40 ===
sft q28 code 0 2026-12-15 10:50:38
eval q28 code 0 2026-12-15 10:50:48
=== ref34m terminateur 2026-12-15 10:50:48 ===
sft ref34m code 0 2026-12-15 10:51:27
eval ref34m code 0 2026-12-15 10:51:37
critere v3 code 1 2026-12-15 10:51:52
-- q28
[eval] inedites : préfixe 0/20 · exact 0/20
écrit : work/n4-sft-142m/eval-q28-termin.json
  tenus: préfixe 35/40 · exact 35/40
  vus_echantillon: préfixe 40/40 · exact 40/40
  inedites: préfixe 0/20 · exact 0/20
-- ref34m
[eval] inedites : préfixe 0/20 · exact 0/20
écrit : work/n4-sft-142m/eval-ref34m-termin.json
  tenus: préfixe 29/40 · exact 28/40
  vus_echantillon: préfixe 40/40 · exact 40/40
  inedites: préfixe 0/20 · exact 0/20
=== v3 ===
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v3.py", line 120, in main
    r = mesurer_modele(nom, m, None, True)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v3.py", line 94, in mesurer_modele
    ag = agreger(lignes)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/banc_palier1_critere_v3.py", line 64, in agreger
    "repetiti
… [678 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du banc v3 (clé de trigrammes) et relance

- **bash** `{"command": "grep -n \"repetition_trigrammes\" tools/banc_palier1_critere.py tools/banc_palier1_critere_v3.py | head -20", "description": "Check trigram key names in v2/v3 benches"}`

  ```
tools/banc_palier1_critere.py:183:        "repetition_trigrammes_generation": rep_tri,
tools/banc_palier1_critere.py:255:        "repetition_trigrammes_generation_max": max(l["repetition_trigrammes_generation"] for l in lignes),
tools/banc_palier1_critere.py:273:        "boucle": ag["boucles"] == 0 and ag["repetition_trigrammes_generation_max"] <= 3,
tools/banc_palier1_critere.py:306:                "repetition_trigrammes_generation_max": ag50["repetition_trigrammes_generation_max"],
tools/banc_palier1_critere.py:402:              f"{ag['repetition_trigrammes_generation_max']} | {ag['ciment']:.3f} | "
tools/banc_palier1_critere_v3.py:64:        "repetition_trigrammes_generation_max": max(l["repetition_trigrammes_generation_max"] for l in lignes),
tools/banc_palier1_critere_v3.py:76:        "boucle": ag["boucles"] == 0 and ag["repetition_trigrammes_generation_max"] <= 3,
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/banc_palier1_critere_v3.py')\nt=p.read_text().replace('\"repetition_trigrammes_generation_max\": max(l[\"repetition_trigrammes_generation_max\"] for l in lignes),',\n                        '\"repetition_trigrammes_generation_max … [471 caractères tronqués]`

  ```
ok
v3 lancé pid 1915645
  ```

### 🤖 Assistant

⏵ Collecte des résultats N2 aléatoire et critère v3

- **bash** `{"command": "sleep 30; date '+%F %T'; echo \"=== random ===\"; tail -2 work/n2-clean-nuit/142m_random.log; cat work/n2-clean-nuit/mesure-142m_random.log 2>/dev/null | tail -12; cat work/n2-clean-nuit/courbe-142m_random.json 2>/dev/null; echo; echo \"=== v3 ===\"; tail -12 work/n4-sft-142m/critere-v3 … [131 caractères tronqués]`

  ```
2026-12-15 11:00:26
=== random ===
pas   7850 · perte 0.7639 · PPL val 3.997 · 5258 s
pas   7900 · perte 0.7390 · PPL val 4.031 · 5301 s

=== v3 ===
[q28_142m] chargement work/nuit-26-11/q28.pt …
[q28_142m/g1234] 'La France est' → " de forme et de noir de couleur vert ou bleu primaire. Dérivés L'avert" boucle=False
[q28_142m/g1234] 'Le chat' → " de Rouen est l'abbé et le chat de Rouen et procureur du roi du Mouvem" boucle=False
[q28_142m/g1234] 'Dans la ville' → " de Rome, en Italie, de la côte du Monte Carpino et de la Corte d'Ital" boucle=False
[q28_142m/g1234] 'Le gouvernement a décidé' → " de former des partisans de l'armée austro-hongroise. Déroulement de l" boucle=False
[q28_142m/g1234] 'Paris est' → ' de former des parcs de loisirs, ce qui lui permet de reçoir la constr' boucle=False
1915645       00:32 timeout 600 /home/stephane/gpu-env/bin/python tools/banc_palier1_critere_v3.py --device cuda --sortie reports/palier1-critere-v3.json
  ```

### 🤖 Assistant

⏵ Attente de la fin du critère v3 et de la mesure aléatoire

- **bash** `{"command": "timeout 420 tail --pid=1915645 -f /dev/null 2>/dev/null; echo \"v3 fini $(date '+%F %T')\"; tail -14 work/n4-sft-142m/critere-v3.log; echo \"=== random ===\"; cat work/n2-clean-nuit/mesure-142m_random.log 2>/dev/null | tail -12; cat work/n2-clean-nuit/courbe-142m_random.json 2>/dev/null … [124 caractères tronqués]`

  ```
v3 fini 2026-12-15 11:03:09
[reference_34m/g42] 'Le chat' → 'in a ra dopena : c dari 20 t d meste 201 20? 1 da Licona chtht. fora 1' boucle=False
[reference_34m/g42] 'Dans la ville' → 's la ra da ele da  d a e de dané e esporin lane enaile denest d pra en' boucle=False
[reference_34m/g42] 'Le gouvernement a décidé' → ' de dé dunele den dale 20 tril. celes onana en Sen l eches pen este e ' boucle=False
[reference_34m/g42] 'Paris est' → ' dionenana (lisa.c dabe Canesicatéra pocina en dena fec ca penarpranen' boucle=False
[reference_34m] refusé (0/3)

écrit reports/palier1-critere-v3.json en 192.5 s
| modèle | graines passées | décision |
|---|---:|---|
| q28_142m | 2/3 | PASSE |
| palier1_73m | 0/3 | refusé |
| reference_34m | 0/3 | refusé |
| contrôle aleatoire (g1234) | 0/1 | refusé |
| contrôle unigramme (g1234) | 0/1 | refusé |
=== random ===
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2-clean-nuit/142m_random_rope_8k.pt (567 786 173 o)
  sha256       : 53b6c345a164cbca…673e  (HORS RÉFÉRENCE)
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       :
… [276 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des résultats v3 et fin de la mesure 142 M aléatoire

- **bash** `{"command": "sleep 20; date '+%F %T'; cat work/n2-clean-nuit/mesure-142m_random.log | tail -12; cat work/n2-clean-nuit/courbe-142m_random.json 2>/dev/null; echo; cat work/n2-clean-nuit/controles.log; echo \"=== v3 détails ===\"; python3 - <<'PY'\nimport json\nd=json.load(open('reports/palier1-criter … [660 caractères tronqués]`

  ```
2026-12-15 11:03:35
  sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,9612   (19.0 s)
  val   1 024 : 2,9612   (22.2 s, exécution 2)
  test  1 024 : 3,0551   (13.6 s)
  perm. 1 024 : 1586,5662   (13.1 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ✅ porte-n2 : mesure établie : PPL 2,9612 ; aucun seuil appliqué
  json         : work/n2-clean-nuit/mesure-142m_random.json
=== mesure 142m_random finie code 0 2026-12-15 11:03:32 ===

=== controles N2 lances 2026-12-15 09:31:50 ===
=== v3 détails ===
q28_142m PASSE 2/3
  g 1234 passe True {'mots_valides_v14_generation': 0.682, 'boucles': 0, 'repetition_trigrammes_generation_max': 3, 'ciment': 0.6006, 'sorties_avec_gv': 4, 'utf8_strict': 5, 'octets_invalides': 0}
  g 7 passe True {'mots_valides_v14_generation': 0.6957, 'boucles': 0, 'repetition_trigr
… [1954 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecte des détails N4.9, v3 et courbe aléatoire avant les fiches

- **bash** `{"command": "sleep 15; cat work/n2-clean-nuit/courbe-142m_random.json 2>/dev/null; echo; cat work/n2-clean-nuit/controles.log; echo \"=== N4 q28 termin ===\"; python3 - <<'PY'\nimport json\nfor f in ('eval-q28-termin.json','eval-ref34m-termin.json'):\n    d=json.load(open('work/n4-sft-142m/'+f))\n   … [825 caractères tronqués]`

  ```
{
 "fichier": "142m_random_rope_8k.pt",
 "val": "data/corpus_propre",
 "positions": "rope",
 "L128": 3.081,
 "L256": 3.0078,
 "L512": 3.0059,
 "L1024": 2.9612
}

=== controles N2 lances 2026-12-15 09:31:50 ===
=== controles N2 finis 2026-12-15 11:03:52 ===
=== N4 q28 termin ===
== eval-q28-termin.json work/n4-sft-142m/q28-sft-termin.pt 141935400
  tenus 35/40 exact 35/40
   KO exact: 'Mets en minuscules : DÉSERT' attendu 'désert' obtenu 'mère'
   KO exact: 'Mets en minuscules : ÎLE' attendu 'île' obtenu 'Île'
   KO exact: 'Écris deux fois : île' attendu 'île île' obtenu 'éle éle'
   KO exact: 'Mets en majuscules : forêt' attendu 'FORÊT' obtenu 'FORÈT'
   KO exact: 'Mets en majuscules : île' attendu 'ÎLE' obtenu 'ÈLE'
  vus_echantillon 40/40 exact 40/40
  inedites 0/20 exact 0/20
   inédites exemples: [('Mets entre crochets : canard', 'canard'), ('Écris trois fois : canard', 'canard'), ('Mets entre crochets : lait', 'lait'), ('Écris trois fois : lait', 'lait lait')]
== eval-ref34m-termin.json work/n4-sft-142m/ref34m-sft-termin.pt 34301224
  tenus 29/40 exact 28/40
   KO exact: 'Mets en majuscules : désert' attendu 'DÉSERT' obtenu 'DÉSE'
   KO exact: 'Écris deux fois : neige' attendu
… [1258 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-245 (bash: bash work/n2-clean-nuit/lancer-controles.sh) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Préparation des briefs sous-agents (N6.6f manifeste/Rust, A8.3 lot, D traductions)

- **bash** `{"command": "ls work/livres_paralleles/ 2>/dev/null | head; echo \"---\"; head -40 work/livres_paralleles/collecter_traductions.py 2>/dev/null; echo \"--- D json ---\"; python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-traductions.json'))\nprint(list(d['oeuvres'].keys()))\nfor k in lis … [312 caractères tronqués]`

  ```
analyser_onze.py
cache_wikisource
collecter_traductions.py
controler_bases.py
extraire_livres_paralleles.py
index_traductions.json
mesurer_traductions.py
__pycache__
tableaux.md
---
#!/usr/bin/env python3
"""collecter_traductions.py — compléter les 8 traductions anglaises des livres FR Wikisource.

Sources locales d'abord (Panini/research/data/mass_ingestion/full_texts) :
  pg1257 (The Three Musketeers), pg2413 (Madame Bovary), pg164 (Twenty Thousand Leagues).
Sources réseau (en.wikisource.org, seul recours, Gutenberg étant en 503) :
  Germinal (Havelock Ellis, 1925), The Red and the Black (H. B. Samuel, 1916),
  Father Goriot (Ellen Marriage), Bel-Ami (The Life Work..., vol. 7, 1903),
  Devils Pool (Sedgwick, 1895).

ATTENTION : Bel-Ami collecté ici depuis en.wikisource.org est la version 1903, abrégée
(51 672 mots, ratio 0,50) ; le en.txt livré a été remplacé par l'édition Standard Ebooks
(Vizetelly, 108 259 mots) et l'ancien texte conservé dans en_wikisource_partiel.txt.
Le texte est extrait du rendu HTML de l'API MediaWiki (action=parse), nettoyé des
en-têtes de page, numéros de page et navigation. Les octets finaux sont de l'UTF-8
sans normalisation supplémentaire.

Usage : py
… [4274 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"rsn\\|CLES_RACINE\\|BLOCS_CONNUS\\|verifie_racine\" drave-core/src/drvm.rs | head -30; echo \"---\"; grep -n \"rsn\" drave-core/src/main.rs | head -20; echo \"--- tests ---\"; ls drave-core/tests 2>/dev/null; grep -n \"#\\[test\\]\" drave-core/src/rsn.rs | head", "description" … [49 caractères tronqués]`

  ```
18:pub const BLOCS_CONNUS: &[&str] = &[
59:const CLES_RACINE: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
83:fn verifie_racine(m: &Json) -> Result<(), ErreurDrvm> {
84:    cles_fermees("le manifeste", m, CLES_RACINE)?;
85:    for s in CLES_RACINE {
432:        verifie_racine(&manifeste)?;
449:            if !BLOCS_CONNUS.contains(&kind) {
---
95:mod rsn;
127:    if args.get(1).map(|s| s.as_str()) == Some("--rsn-doc") {
130:            None => { eprintln!("usage: drave --rsn-doc DOCUMENT.json"); std::process::exit(2); }
133:        match rsn::valider_document(&t) {
135:                let c = rsn::canonique(&atomes, &ordre, &niveaux);
137:                println!("{}", rsn::produit(&atomes).unwrap_or_default());
146:    if args.get(1).map(|s| s.as_str()) == Some("--rsn-corps") {
149:            None => { eprintln!("usage: drave --rsn-corps FICHIER [--canonique]"); std::process::exit(2); }
152:        let (atomes, ordre, niveaux) = rsn::lire(&t).unwrap_or_else(|e| { eprintln!("corps : {e}"); std::process::exit(2); });
158:        let refus = rsn::valider(&atomes, &ordre, &niveaux, attendu.as_deref(), produit_att.as_deref());
163:        let c = rsn::ca
… [686 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contexte A8.3c et fichiers D manquants pour les briefs

- **bash** `{"command": "head -80 reports/rapport-a83c-lot.md; echo \"=== a83d ===\"; head -60 reports/rapport-a83d-lot-threads.md; echo \"=== a83c json ===\"; python3 -c \"import json;d=json.load(open('reports/a83c-lot.json'));print(list(d.keys()));print(str(d)[:800])\"", "description": "Read A8.3c/d lot repor … [4 caractères tronqués]`

  ```
# A8.3c — le lot n'est pas neutre : la « non-monotonie » du KV était un effet de chemin

> **Ligne de roadmap** : A8.3 (suite d'A8.3b) · **Date** : 2026-10-29 · **Verdict** : ✅
> **expliqué** — le régime du KV a un effet **cohérent sur chaque chemin** : **−5,9 %** sur le
> chemin jeton par jeton, **+3,2 %** sur le chemin par lots. La « non-monotonie » d'A8.3b
> n'était pas la règle : c'étaient **deux chemins différents**, et le lot déplace à lui seul la
> PPL de **1,90 %** (61,9920 à lot 1 contre 60,8135 à lot ≥ 2, en f32).
>
> **Dispositif** : `porte-flux`, mode 3 (`--lot`), deux régimes de KV (f32 ; mélange 1 % par
> `DRAVE_PERTE_MAX=1`), trois lots (1, 2, 4) ; Qwen2.5-0.5B-Q8_0, GPU ; JSON
> [`a83c-lot.json`](a83c-lot.json) ; suite d'[A8.3](rapport-a83-defaut.md) et
> [A8.3b](rapport-a83b-regimes.md).

## La question

A8.3b a montré que le mélange KV « améliore » le mode 0 (−5,9 %) et « dégrade » le mode 3
(+3,2 %) — un signe qui n'est pas celui d'une quantification. D'où vient-il : de la règle, du
nombre de couches, ou du **chemin de calcul** ?

## Ce qui est mesuré

| lot | f32 | mélange 1 % | effet du mélange |
|---|---:|---:|---:|
| **1** (jeton par jeton) | **61,9920** | **
… [6865 caractères tronqués]
  ```

- **bash** `{"command": "ls data/wikisource/ | head -30; echo \"---\"; grep -rn \"Dracula\\|Métamorphose\\|Orgueil\\|Frankenstein\" reports/*.md docs/pilotage/*.md | head -20; echo \"---\"; ls data/livres_paralleles/ 2>/dev/null | head -20", "description": "Find missing D works and local files"}`

  ```
livre-balzac-le-p-re-goriot-1910-djvu.txt
livre-dumas-les-trois-mousquetaires-1849-pdf.txt
livre-flaubert-madame-bovary-conard-1910-djvu.txt
livre-hugo-les-mis-rables-tome-iv-1890-djvu.txt
livre-hugo-les-mis-rables-tome-v-1890-djvu.txt
livre-le-rouge-et-le-noir-djvu.txt
livre-maupassant-bel-ami-djvu.txt
livre-sand-la-mare-au-diable-djvu.txt
livre-verne-le-tour-du-monde-en-quatre-vingts-jours-djvu.txt
livre-verne-vingt-mille-lieues-sous-les-mers-djvu.txt
livre-zola-germinal-djvu.txt
---
reports/rapport-livres-paralleles.md:95:| `frankenstein/frankenstein_en.txt` | Frankenstein | en | en | 421 633 | vrai |
reports/rapport-livres-paralleles.md:96:| `metamorphosis/metamorphosis_en.txt` | La Métamorphose | en | en | 142 017 | vrai |
reports/rapport-livres-paralleles.md:97:| `dracula/dracula_en.txt` | Dracula | en | en | 870 683 | vrai |
reports/rapport-livres-paralleles.md:98:| `pride_prejudice/pride_prejudice_en.txt` | Orgueil et Préjugés | en | en | 752 583 | vrai |
reports/rapport-livres-paralleles.md:99:| `dracula/dracula_fr.txt` | Dracula | fr | **en** | 87 871 | **autre œuvre** |
reports/rapport-livres-paralleles.md:100:| `metamorphosis/metamorphosis_de.txt` | La Métamorphose | de
… [2407 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement des 3 sous-agents (N6.6f manifeste/Rust, A8.3 lot, D traductions)

- **subagent** `{"description": "N6.6f suite manifeste + Rust", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, ni aucun commit ; ne fais aucun git commit. … [3671 caractères tronqués]`
- **subagent** `{"description": "A8.3 non-équivalence du lot", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, docs/pilotage/backlog/, AGENTS.md, journal/, ni aucun commit.\n\n … [2464 caractères tronqués]`
- **subagent** `{"description": "D 4 traductions manquantes", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, ni aucun commit ; NE MODIFIE PAS `data/` (écr … [2850 caractères tronqués]`

  ```
started subagent f766fbc5-dd13-464f-b3ef-9f06723d8344
  ```


  ```
started subagent 4d291608-c11a-4f55-93f6-50448f421e4c
  ```


  ```
started subagent 37f448dc-8a74-4934-a28b-81e60c6982c5
  ```

### 🤖 Assistant

⏵ Collecte des données finales N2/N4.9/v3 et contrôle de déterminisme N4

- **bash** `{"command": "date '+%F %T'; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; python3 - <<'PY'\nimport json\nfor c in ('142m_random','142m_lr2'):\n    s=json.load(open(f'work/n2-clean-nuit/{c}_rope_8k.pt.json'))\n    m=json.load(open(f'work/n2-clean-nuit/mesure-{c}.json'))\n     … [1093 caractères tronqués]`

  ```
2026-12-15 11:05:11
142m_random params 141935400 init None lr 0.0001 pas 8000 duree_s 5425.9 perte 0.8034 ppl_val 3.6747 sha 53b6c345a164cbca {'val': 2.9612, 'val_bis': 2.9612, 'test': 3.0551, 'permute': 1586.5662} {'128': 3.081, '256': 3.0078, '512': 3.0059, '1024': 2.9612}
142m_lr2 params 141935400 init work/nuit-26-11/q28.pt lr 0.0002 pas 8000 duree_s 4540.0 perte 0.821 ppl_val 3.4312 sha 889ad266432b4256 {'val': 2.817, 'val_bis': 2.817, 'test': 2.8876, 'permute': 3328.3842} {'128': 2.9993, '256': 2.9083, '512': 2.8804, '1024': 2.817}
bis code=0
écrit : work/n4-sft-142m/eval-q28-termin-bis.json
  tenus: préfixe 35/40 · exact 35/40
  vus_echantillon: préfixe 40/40 · exact 40/40
  inedites: préfixe 0/20 · exact 0/20
déterminisme N4 termin: True
  ```

### 🤖 Assistant

⏵ Fiches et JSON des résultats du matin : N2 contrôles, N4.9 arrêt, critère v3

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, datetime\nD=pathlib.Path('work/n2-clean-nuit')\ncas=['34m_lr1e4','73m','73m_random','142m','142m_random','142m_lr2']\ndef lire(c):\n    out={'cas':c}\n    side=json.load(open(D/f'{c}_rope_8k.pt.json'))\n    for k in ('parametres','pas','seq','wind … [3407 caractères tronqués]`

  ```
JSON N2 mis à jour, 6 bras
  ```

- **write** `{"file_path": "reports/rapport-n2-porte-propre-142m.md", "content": "# N2 — la porte propre : **2,6835** au 142 M q28, le prior pré-entraîné porte le gain (aléatoire 2,9612, lr 2e-4 2,8170) ; le seuil 2,5 manque de **0,1835**\n\n> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 20 … [10174 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-porte-propre-142m.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, datetime\nq=json.load(open('work/n4-sft-142m/eval-q28-termin.json'))\nr=json.load(open('work/n4-sft-142m/eval-ref34m-termin.json'))\nqb=json.load(open('work/n4-sft-142m/eval-q28-termin-bis.json'))\nprev=json.load(open('reports/n4-consignes-142m.js … [3024 caractères tronqués]`

  ```
écrit reports/n4-9-terminateur.json
q28 tenus 35/40 35/40
34m tenus 29/40 28/40
  ```

- **write** `{"file_path": "reports/rapport-n4-9-terminateur.md", "content": "# N4.9 — l'arrêt s'apprend : jeton de fin `\\n` → **exact 35/40** au 142 M q28 (0/40 sans), 28/40 au 34 M ; les règles inédites restent 0/20\n\n> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15\n> **Ve … [7874 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-9-terminateur.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "git log --oneline -4; echo \"---\"; cat reports/palier1-critere-v3.json | python3 -c \"import json,sys; d=json.load(sys.stdin); print('date',d['date'],'duree',d['duree_s'])\"", "description": "Get pre-registration commit hash and v3 metadata"}`

  ```
61b8a2c44 N — critère palier 1 v3 pré-enregistré (5 prompts, 3 graines, boucle 12 o) ; N4.9 --terminateur dans sft_natif
1925f6f58 plan — journée du 2026-12-15 hors FPGA : N2 contrôles 142 M, N4 arrêt, critère v3, N6.6f manifeste/Rust, A8.3, D
5fc0c91d5 journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash
83c6278d5 journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés
---
date 2026-12-15T10:59:55 duree 192.5
  ```

- **write** `{"file_path": "reports/rapport-palier1-critere-v3.md", "content": "# N — critère palier 1 v3 : **q28 142 M PASSE (2/3 graines)**, 73 M et 34 M refusés (0/3), contrôles refusés\n\n> **Ligne de roadmap** : **N** (le palier 1, le 142 M q28 candidat) · **Date** : 2026-12-15\n> **Verdict** : ✅ **le critè … [8539 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-critere-v3.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour de l'état, roadmap et backlog pour les 3 résultats du matin

- **bash** `{"command": "date '+%F %T %Z'; python3 tools/index_reports.py >/dev/null; python3 tools/revue_documentation.py 2>&1 | tail -3", "description": "Check time and current counts"}`

  ```
2026-12-15 11:06:48 EST
     · fraîcheur : en-cours.md dit 2026-12-14, le dernier commit date du 2026-12-15
     · compteurs : en-cours.md dit 1070 fichiers, le disque en a 1072
     · compteurs : en-cours.md dit 1555 JSON, le disque en a 1557
  ```

- **bash** `{"command": "grep -n \"Mis à jour\\|^## Ce qui est en cours\\|^\\*\\*N2 —\\|^\\*\\*N4.9\\|^\\*\\*N —\\|^\\*\\*N6.6f\\|^\\*\\*A5.4\\|^| \\*\\*N —\\|^\\*\\*N\\*\\*\" docs/pilotage/en-cours.md | head -20; echo \"---\"; sed -n '40,70p' docs/pilotage/en-cours.md", "description": "Inspect en-cours lines t … [10 caractères tronqués]`

  ```
3:**Mis à jour : 2026-12-14, 21 h 47 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 2/3 graines ; **N4.9** : 35/40 tenus ; **N2** : porte propre **2,6835**, reste 0,1835 ; matériel : **3/4 JTAG**, **3 cartes saines**, **0/2 liens** ; **1 070 f. / 1 555 JSON**)**
49:## Ce qui est en cours
51:**N2 — la porte propre au 142 M q28 (14/12).** **2,6835** val (test 2,7368), **−0,1021** sous 2,7856 (**36 %** de l'écart), reste **0,1835** ; 34 M lr 1e-4 **2,7551** ; 73 M aléatoire **2,8533** ; 73 M init palier 1 **2,9303** ; déterministe, permutation sensible ([fiche](../../reports/rapport-n2-porte-propre-142m.md)).
53:**N4.9 (14/12) — consignes courtes.** Mots tenus : **35/40** préfixe au 142 M, **27–31/40** au 34 M pré-entraîné (base 0/40) ; **exact 0/40** (sans jeton de fin) ; échecs accentués (`île`) ([fiche](../../reports/rapport-n4-consignes-142m.md)).
55:**N — critère palier 1 v2 (14/12).** Pré-enregistré ; **q28 142 M refusé d'une règle** (boucle 8 o), **73 M de deux**, **34 M de trois** ; en robustesse q28 **2/3 graines**, 73 M **1/3** ; q28 V14 **0,681** ([fiche](../../reports/rapport-palier1-critere.md)).
57:**N6.6f — le moteur exécute les blocs RSN (14/12).** `drvm_i
… [5004 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nold_h=\"**Mis à jour : 2026-12-14, 21 h 47 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 2/3 graines ; **N4.9** : 35/40 tenus ; **N2** : porte propre **2,6835**, reste 0,1835  … [3470 caractères tronqués]`

  ```
en-cours · 1947 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1072 fiche(s) · 1557 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/roadmap.md')\nt=p.read_text()\nold=\"**N2** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,6835** (142 M q28, 14/12 ; manque **0,1835**), production **N2.ac 3,49 / 6,03 / 8,34** ; **N4** : consigne … [6540 caractères tronqués]`

  ```
revue de documentation · 1072 fiche(s) · 1557 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  en-cours · 1947 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 🤖 Assistant

⏵ Commit des résultats du matin (N2 contrôles, N4.9 arrêt, critère v3)

- **bash** `{"command": "date '+%F %T %Z'; python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-15 11:15 EST\", t)\nif \"**15/12 — N4.9 arrêt**\" no … [1593 caractères tronqués]`

  ```
started background job bash-359
  ```

### 🤖 Assistant

⏵ Suivi du commit et des sous-agents

- **job_output** `{"job_id": "bash-359", "timeout_ms": 180000, "wait": true}`

  ```
2026-12-15 11:07:29 EST
 create mode 100644 reports/palier1-critere-v3.json
 create mode 100644 reports/rapport-n4-9-terminateur.md
 create mode 100644 reports/rapport-palier1-critere-v3.md
[status: completed, exit code: 0]
  ```

- **list_agents** `{}`

  ```
f766fbc5-dd13-464f-b3ef-9f06723d8344 [running] — N6.6f suite manifeste + Rust
37f448dc-8a74-4934-a28b-81e60c6982c5 [running] — D 4 traductions manquantes
4d291608-c11a-4f55-93f6-50448f421e4c [running] — A8.3 non-équivalence du lot
  ```

### 🤖 Assistant

⏵ Préparation de la passe complète des portes (références et durée)

- **bash** `{"command": "cat docs/pilotage/references-non-regression.md | head -80; echo \"---\"; sed -n '1,45p' tools/toutes-les-portes.sh", "description": "Read non-regression references and gate pass usage"}`

  ```
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Passe finale du 14/12 (nuit, 2 h 50 → 4 h 46) :** **98 portes, 96 vertes, 2 rouges**
> tolérées (`indice` 845 s, `melange` 105 s) ; `porte-chrono-couches` **verte** (11 s),
> `sessions` et `vision` **vertes**. Journal `work/portes/nuit-finale/registre.txt`.
>
> **Passe du 14/12 (nuit, 0 h 25 → 2 h 20) :** **98 portes, 96 vertes, 2 rouges**
> tolérées (`indice` 839 s, `melange` 105 s) ; **`porte-chrono-couches` verte** (la 98e porte),
> `sessions` et `vision` **vertes**. Journal `work/portes/nuit-1213b/registre.txt`.
>
> **Passe du 13/12 (nuit, 21 h 51 → 23 h 52) :** **97 portes, 95 vertes, 2 rouges**
> tolérées (`indice` 846 s, `melange` 106 s) ; `sessions`, `vision` et `document` **vertes**.
> Journal `work/portes/nuit-1213/registre.txt`.
>
> **Dernière passe — 2026-12-04 (2 h 07, fin de nuit) :** **97 portes, 95 vertes, 2 rouges** —
> `indice` (8
… [5970 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation de N4.10 (split par règle) pendant les sous-agents

- **bash** `{"command": "date '+%F %T'; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; echo \"--- sous-agents ---\"; ls -la reports/ | grep -E \"a83e|livres-traductions-restantes|rsn-manifeste\" 2>/dev/null; git status --short | head -20", "description": "Check GPU and subagent outputs"}`

  ```
2026-12-15 11:10:53
1934727, 120 MiB
1934780, 120 MiB
--- sous-agents ---
 M drave-core/src/drvm.rs
 M drave-core/src/main.rs
 M drave-core/src/model.rs
 M drave-core/src/rsn.rs
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/rsn_blocs.py
?? drave-core/src/rsn_blocs.rs
  ```

### 🤖 Assistant

⏵ Lancement N4.10 : split par règle (2 règles vues, 2 tenues)

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, collections\ntrain=[json.loads(l) for l in open('data/consignes_train.jsonl') if l.strip()]\nval=[json.loads(l) for l in open('data/consignes_val.jsonl') if l.strip()]\ndef regle(q): return q.split(' : ')[0]\nR_VUES={'Répète','Écris deux fois'}\nR … [6557 caractères tronqués]`

  ```
train vues 1000 | val tenues/mots tenus 20 | vues/mots tenus 20 | tenues/mots vus 98 | vues/mots vus 98
ok
  ```

- **bash** `{"command": "bash work/n4-sft-142m/chaine-split-regles.sh", "description": "Run N4.10 rule-split experiment on GPU", "run_in_background": true}`

  ```
started background job bash-411
  ```

### 🤖 Assistant

⏵ Attente de N4.10 (split par règle) et des sous-agents

- **job_output** `{"job_id": "bash-411", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Résultats N4.10 et état des sous-agents

- **bash** `{"command": "date '+%F %T'; cat work/n4-sft-142m/split.log; for f in base regles23 toutes; do echo \"== $f\"; cat work/n4-sft-142m/eval-split-$f.log 2>/dev/null; done; echo \"--- rapports sous-agents ---\"; ls -l reports/ | grep -E \"a83e|livres-traductions-restantes|rsn-manifeste\" 2>/dev/null; git … [92 caractères tronqués]`

  ```
2026-12-15 11:14:10
=== split règles 2026-12-15 11:11:12 ===
sft regles23 code 0 2026-12-15 11:13:18
split fini 2026-12-15 11:14:08
== base
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 0/20 · exact 0/20
[tenues_mots_vus] préfixe 0/98 · exact 0/98
[vues_mots_vus] préfixe 0/98 · exact 0/98
== regles23
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 20/20 · exact 20/20
[tenues_mots_vus] préfixe 0/98 · exact 0/98
[vues_mots_vus] préfixe 98/98 · exact 98/98
== toutes
[tenues_mots_tenus] préfixe 16/20 · exact 16/20
[vues_mots_tenus] préfixe 19/20 · exact 19/20
[tenues_mots_vus] préfixe 98/98 · exact 98/98
[vues_mots_vus] préfixe 98/98 · exact 98/98
--- rapports sous-agents ---
-rw-------. 1 stephane stephane   11673 15 déc 11:13 rapport-rsn-manifeste-rust.md
-rw-r--r--. 1 stephane stephane    3505 15 déc 11:13 rsn-manifeste-rust.json
 M docs/implantation/format-rsn.md
 M drave-core/src/drvm.rs
 M drave-core/src/engine.rs
 M drave-core/src/main.rs
 M drave-core/src/model.rs
 M drave-core/src/rsn.rs
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/porte-flux.sh
 M tools/porte-rsn.sh
 M tools/rsn_blocs.py
?? drave-core/src/rsn_blocs.rs
?? 
… [72 caractères tronqués]
  ```

- **list_agents** `{}`

  ```
f766fbc5-dd13-464f-b3ef-9f06723d8344 [running] — N6.6f suite manifeste + Rust
37f448dc-8a74-4934-a28b-81e60c6982c5 [running] — D 4 traductions manquantes
4d291608-c11a-4f55-93f6-50448f421e4c [running] — A8.3 non-équivalence du lot
  ```

### 🤖 Assistant

⏵ Analyse N4.10 (split par règle) et préparation de la fiche

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in ('base','regles23','toutes'):\n    d=json.load(open(f'work/n4-sft-142m/eval-split-{f}.json'))\n    print('==',f, d['modele'], d['parametres'])\n    for nom,j in d['jeux'].items():\n        print(' ',nom,j['prefixe'],j['exact'])\n        if f=='reg … [376 caractères tronqués]`

  ```
== base work/nuit-26-11/q28.pt 141935400
  tenues_mots_tenus 0/20 0/20
  vues_mots_tenus 0/20 0/20
  tenues_mots_vus 0/98 0/98
  vues_mots_vus 0/98 0/98
== regles23 work/n4-sft-142m/q28-sft-regles23.pt 141935400
  tenues_mots_tenus 0/20 0/20
   exemples KO: [('Mets en majuscules : désert', 'désert'), ('Mets en minuscules : DÉSERT', 'Députe'), ('Mets en minuscules : ÎLE', 'ÎLE')]
  vues_mots_tenus 20/20 20/20
  tenues_mots_vus 0/98 0/98
  vues_mots_vus 98/98 98/98
== toutes work/n4-sft-142m/q28-sft-termin.pt 141935400
  tenues_mots_tenus 16/20 16/20
   KO: [('Mets en minuscules : DÉSERT', 'désert', 'mère'), ('Mets en minuscules : ÎLE', 'île', 'Île'), ('Mets en majuscules : forêt', 'FORÊT', 'FORÈT'), ('Mets en majuscules : île', 'ÎLE', 'ÈLE')]
  vues_mots_tenus 19/20 19/20
  tenues_mots_vus 98/98 98/98
  vues_mots_vus 98/98 98/98
  ```

### 👤 Utilisateur

Agent f766fbc5-dd13-464f-b3ef-9f06723d8344 sent a message: 
1. FAIT + CHIFFRES : section `rsn` optionnelle du manifeste DRVM lue/validée par Python et Rust (clés fermées schema/version/ports/blocs, kinds identite/flou, refus clé/schema/version/kind/id dupliqué) ; blocs du manifeste exécutés par drvm_infere.py sans --rsn-blocs (override explicite prioritaire, défaut identite,flou) ; moteur Rust `--rsn-entree` exécute identite/flou sur entrée structurée = document canonique Python octet pour octet sur 3 articles DUDH (1125/1720/866 o ; hashes 4cfe5c19…, 47651c6e…, c3b41454…), trace hash/produit égale ; 16/16 contrôles.
2. FICHIERS TOUCHÉS : tools/drvm.py, tools/drvm_infere.py, tools/rsn_blocs.py, tools/porte-rsn.sh, docs/implantation/format-rsn.md, drave-core/src/drvm.rs, drave-core/src/main.rs, drave-core/src/rsn.rs, drave-core/src/rsn_blocs.rs (nouveau), reports/rapport-rsn-manifeste-rust.md, reports/rsn-manifeste-rust.json ; aucun fichier interdit, aucun commit.
3. COMMANDES + PREUVES : `cd drave-core && cargo test --release && cargo build --release` → 167 tests verts, build OK ; `bash tools/porte-rsn.sh` → 11 cas verts (anciens 8 intacts) ; portes porte-drvm-listes, porte-n3-court, porte-n3-moteurs, porte-n3-route, porte-n3-variante → toutes RC=0.
4. CONTRÔLE NÉGATIF : manifeste rsn clé `extra` et kind `magique` refusés Python DRVMError et Rust code 3 nommé ; schema faux/version 1/id dupliqué refusés des 2 côtés ; manifeste sans rsn accepté ; --rsn-blocs identite,inconnu (même sur manifeste valide) → RSN_BLOC code 3 ; Rust input kind inconnu → RSN_BLOC code 3 ; entrée malformée → RSN_ENTREE code 3 Python et Rust.
5. CE QUI POURRAIT LE RENDRE FAUX : parité octet dépend de `python_float_repr` (rendu json.dumps Python arrondi/notation scientifique) vérifié sur 3 articles mais pas sur une distribution aléatoire de flottants limites ; le Rust ne lit pas le texte, il consomme l'entrée structurée de l'instrument Python.
6. LIMITES : texte = instrument Python (décomposeur Panini anglais, pas de lexique Rust) ; corpus 3 articles anglais, rôles heuristiques dans le hash ; la section rsn déclare des blocs, pas un document RSN (sidecar --rsn toujours à vérifier) ; bloc preuve reste séparé.
7. PROCHAINE ACTION : brancher le texte/chef v14 ou le bloc preuve dans le moteur, et le document RSN sidecar dans le manifeste si retenu.
8. DIFF D'ÉTAT SUGGÉRÉ : ajouter dans en-cours N6.6f suite : section rsn lue/validée 2 lecteurs, Rust --rsn-entree = Python octet pour octet (3 entrées, 16/16), porte-rsn 11 cas, fiche reports/rapport-rsn-manifeste-rust.md.
9. COMMIT : aucun (interdit).
10. BLOCAGE : aucun. Note : le test Rust rsn::tests_document::valide était déjà rouge au baseline (hash fictif) et a été réparé dans rsn.rs (fichier autorisé) pour rendre cargo test vert.

### 🤖 Assistant

⏵ Rédaction du JSON et de la fiche N4.10 (split par règle)

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, datetime\nbase=json.load(open('work/n4-sft-142m/eval-split-base.json'))\nr23=json.load(open('work/n4-sft-142m/eval-split-regles23.json'))\ntoutes=json.load(open('work/n4-sft-142m/eval-split-toutes.json'))\ndef slug(d):\n    return {nom:{\"n\":j[\" … [3191 caractères tronqués]`

  ```
écrit reports/n4-10-split-regles.json
  ```

### 👤 Utilisateur

Background subagent f766fbc5-dd13-464f-b3ef-9f06723d8344 finished and will do no further work unless you send it more.
Its closing message:
1. **Fait + chiffres** : section `rsn` optionnelle du manifeste DRVM lue/validée par Python et Rust (clés fermées, kinds `identite`/`flou`, refus clé/schema/version/kind/id dupliqué) ; blocs du manifeste exécutés par `drvm_infere.py` sans `--rsn-blocs` (override explicite prioritaire, défaut `identite,flou`) ; moteur Rust `--rsn-entree` exécute `identite`/`flou` sur entrée structurée = document canonique Python **octet pour octet** sur 3 articles DUDH (1 125 / 1 720 / 866 o ; hashes `4cfe5c19…`, `47651c6e…`, `c3b41454…`), trace hash/produit égale ; **16/16 contrôles**.
2. **Fichiers touchés** : `tools/drvm.py`, `tools/drvm_infere.py`, `tools/rsn_blocs.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `drave-core/src/drvm.rs`, `drave-core/src/main.rs`, `drave-core/src/rsn.rs`, `drave-core/src/rsn_blocs.rs` (nouveau), `reports/rapport-rsn-manifeste-rust.md`, `reports/rsn-manifeste-rust.json` ; aucun fichier interdit, aucun commit.
3. **Commandes + preuves** : `cd drave-core && cargo test --release && cargo build --release` → **167 tests verts**, build OK ; `bash tools/porte-rsn.sh` → **11 cas verts** (anciens 8 intacts) ; `porte-drvm-listes`, `porte-n3-court`, `porte-n3-moteurs`, `porte-n3-route`, `porte-n3-variante` → toutes **RC=0**.
4. **Contrôle négatif** : manifeste `rsn` clé `extra` et kind `magique` refusés Python `DRVMError` et Rust code 3 nommé ; schema faux/version 1/id dupliqué refusés des deux côtés ; manifeste sans `rsn` accepté ; `--rsn-blocs identite,inconnu` (même sur manifeste valide) → `RSN_BLOC` code 3 ; Rust input kind inconnu → `RSN_BLOC` code 3 ; entrée malformée → `RSN_ENTREE` code 3 Python et Rust.
5. **Ce qui pourrait le rendre faux** : la parité octet dépend de `python_float_repr` (rendu `json.dumps` Python : arrondi, notation scientifique/`.0`), vérifiée sur 3 articles mais pas sur une distribution aléatoire de flottants limites.
6. **Limites** : le texte reste lu par l'instrument Python (décomposeur Panini anglais, pas de lexique Rust) ; corpus 3 articles anglais, rôles heuristiques dans le hash ; la section `rsn` déclare des blocs, pas un document RSN (sidecar `--rsn` toujours à vérifier) ; bloc `preuve` séparé.
7. **Prochaine action** : brancher le texte/chef `v14` ou le bloc `preuve` dans le moteur, et le document RSN sidecar dans le manifeste si retenu.
8. **Diff d'état suggéré** : ajouter dans `en-cours` N6.6f suite : section `rsn` lue/validée 2 lecteurs, Rust `--rsn-entree` = Python octet pour octet (3 entrées, 16/16), porte-rsn 11 cas, fiche `reports/rapport-rsn-manifeste-rust.md`.
9. **Commit** : aucun (interdit).
10. **Blocage** : aucun. Note : le test Rust `rsn::tests_document::valide` était déjà rouge au baseline (hash fictif) et a été réparé dans `rsn.rs` (fichier autorisé) pour rendre `cargo test --release` vert.

- **write** `{"file_path": "reports/rapport-n4-10-split-regles.md", "content": "# N4.10 — split par règle : **0 transfert zéro-shot** — 2 règles vues → 20/20 et 98/98 sur elles, **0/20 et 0/98** sur les 2 règles tenues\n\n> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15\n> **Ve … [7332 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-10-split-regles.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Revue du travail N6.6f en attendant A8.3 et D

- **bash** `{"command": "sed -n '1,120p' reports/rapport-rsn-manifeste-rust.md; echo \"--- diff stat ---\"; git diff --stat | tail -25; echo \"--- untracked ---\"; git status --short | grep '??' | head -20", "description": "Review N6.6f report and current working tree"}`

  ```
# N6.6f suite — section `rsn` du manifeste DRVM et blocs `identite`/`flou` exécutés par le moteur Rust

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-15
> **Verdict** : ✅ **la section `rsn` du manifeste est LUE et VALIDÉE par les deux lecteurs
> (Python et Rust), et le moteur Rust EXÉCUTE les blocs `identite` et `flou` sur une entrée
> structurée — document canonique identique octet pour octet à `tools/rsn_blocs.py`.** Sur 3
> articles de la DUDH anglaise, les sorties Rust et Python sont **égales octet pour octet**
> (`1 125`, `1 720`, `866` octets canoniques ; hashes `4cfe5c19…`, `47651c6e…`, `c3b41454…`),
> la trace `{blocs, hash, produit}` est **égale** après parsing (hash et produit inclus), le
> document est valide et son identité est celle du codec de référence
> (`reports/format-rsn.json`). **16/16 contrôles**, dont les refus nommés (clé inconnue,
> `kind` inconnu, `schema`/`version` faux, `id` dupliqué, entrée malformée) **des deux côtés**.
> La porte [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) passe de **8 à 11 cas**, ses anciens
> cas intacts ; `cargo test --release` : **167 tests verts** ; les portes `porte-drvm-listes`,
> `porte-n3-cour
… [8955 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des sous-agents A8.3 et D

- **list_agents** `{}`

  ```
f766fbc5-dd13-464f-b3ef-9f06723d8344 [inactive] — N6.6f suite manifeste + Rust
37f448dc-8a74-4934-a28b-81e60c6982c5 [running] — D 4 traductions manquantes
4d291608-c11a-4f55-93f6-50448f421e4c [running] — A8.3 non-équivalence du lot
  ```

### 🤖 Assistant

⏵ Revue des diffs N6.6f (manifeste rsn) avant intégration

- **bash** `{"command": "git diff tools/drvm.py tools/drvm_infere.py | sed -n '1,260p'", "description": "Review N6.6f Python manifest diffs"}`

  ```
diff --git a/tools/drvm.py b/tools/drvm.py
index 2d744f296..3a6b296a2 100644
--- a/tools/drvm.py
+++ b/tools/drvm.py
@@ -42,7 +42,7 @@ SECTIONS = ("model", "graph", "tensors", "execution")
 # lecteur déclarait `routes`, `regions`, `heads`, `thought`, `bridge` et les
 # ignorait en silence ; une route est maintenant LUE, validée et exécutée par le
 # moteur Rust (le moteur numpy, lui, refuse les routes).
-CLES_RACINE = frozenset({"format", "version", *SECTIONS})
+CLES_RACINE = frozenset({"format", "version", *SECTIONS, "rsn"})
 CLES_GRAPHE = frozenset({"blocks", "regions", "routes", "heads", "thought", "bridge"})
 CLES_BLOC = frozenset({"id", "kind", "inputs", "outputs", "impl", "contrat"})
 CLES_EXECUTION = frozenset({"activation", "placement", "cache", "replay", "import"})
@@ -51,6 +51,13 @@ CLES_REGION = frozenset({"id", "blocks"})
 CLES_CONTRAT = frozenset({"version", "tolerance"})
 CLES_ROUTE = frozenset({"id", "bloc", "si", "alors", "sinon"})
 CLES_SI = frozenset({"kind", "seuil"})
+# Section OPTIONNELLE `rsn` (N6.6f suite) : le manifeste peut déclarer les blocs RSN
+# qu'il porte. Clés fermées, kinds `identite` et `flou` seulement ; un manifeste
+# sans `rsn` reste valide com
… [5363 caractères tronqués]
  ```

- **bash** `{"command": "git diff drave-core/src/drvm.rs | sed -n '1,220p'; echo \"=== rsn_blocs.rs head ===\"; sed -n '1,80p' drave-core/src/rsn_blocs.rs", "description": "Review N6.6f Rust manifest and blocks diffs"}`

  ```
diff --git a/drave-core/src/drvm.rs b/drave-core/src/drvm.rs
index a42f7f37f..e7c056435 100644
--- a/drave-core/src/drvm.rs
+++ b/drave-core/src/drvm.rs
@@ -56,7 +56,12 @@ impl Json {
 /// un manifeste à moitié compris qui s'exécute est un manifeste qui ment. Avant
 /// le 17/11, le lecteur DÉCLARAIT `routes`, `regions`, `heads`, `thought`,
 /// `bridge` dans son en-tête et les IGNORAIT en silence.
-const CLES_RACINE: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
+const CLES_RACINE: &[&str] = &[
+    "format", "version", "model", "graph", "tensors", "execution", "rsn",
+];
+/// Sections toujours requises. `rsn` est OPTIONNELLE : un manifeste sans section
+/// `rsn` reste valide comme avant ; une section `rsn` présente est lue et validée.
+const SECTIONS_REQUISES: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
 const CLES_GRAPHE: &[&str] = &["blocks", "regions", "routes", "heads", "thought", "bridge"];
 const CLES_BLOC: &[&str] = &["id", "kind", "inputs", "outputs", "impl", "contrat"];
 const CLES_EXECUTION: &[&str] = &["activation", "placement", "cache", "replay", "import"];
@@ -65,6 +70,10 @@ const CLES_REGION: &[&str] = &
… [9631 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration documentaire N4.10 et attente des sous-agents restants

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/README.md')\nt=p.read_text()\nold=\"| [`rapport-n4-9-terminateur.md`](rapport-n4-9-terminateur.md) |\"\nnew=\"| [`rapport-n4-10-split-regles.md`](rapport-n4-10-split-regles.md) | **N4.10** — split par règle : 2 règles vues → ** … [991 caractères tronqués]`

  ```
ok
2026-12-15 11:14:54
 M docs/implantation/format-rsn.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M drave-core/src/drvm.rs
 M drave-core/src/engine.rs
 M drave-core/src/main.rs
 M drave-core/src/model.rs
 M drave-core/src/rsn.rs
 M reports/INDEX.md
 M reports/README.md
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/porte-flux.sh
 M tools/porte-rsn.sh
 M tools/rsn_blocs.py
?? drave-core/src/rsn_blocs.rs
?? reports/n4-10-split-regles.json
?? reports/rapport-n4-10-split-regles.md
?? reports/rapport-rsn-manifeste-rust.md
?? reports/rsn-manifeste-rust.json
  ```

- **list_agents** `{}`

  ```
f766fbc5-dd13-464f-b3ef-9f06723d8344 [inactive] — N6.6f suite manifeste + Rust
37f448dc-8a74-4934-a28b-81e60c6982c5 [running] — D 4 traductions manquantes
4d291608-c11a-4f55-93f6-50448f421e4c [running] — A8.3 non-équivalence du lot
  ```

### 🤖 Assistant

⏵ Vérification de l'activité des sous-agents A8.3 et D

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E \"cargo|drave|porte-flux|python3.*livres|curl|wget\" | grep -v grep | head -20; echo \"--- D files ---\"; ls -lt work/livres_paralleles/ | head -10; ls reports/ | grep -E \"livres-traductions-restantes|a83e\"", "description": "Check A8.3 and D subagen … [23 caractères tronqués]`

  ```
1937538       03:16  3.2 python3 work/livres_paralleles/collecter_traductions_restantes.py
--- D files ---
total 108
drwxr-xr-x. 1 stephane stephane    56 15 déc 11:11 cache_pgde
drwxr-xr-x. 1 stephane stephane    40 15 déc 11:11 candidats
-rw-------. 1 stephane stephane 29931 15 déc 11:11 collecter_traductions_restantes.py
-rw-------. 1 stephane stephane  9533  1 déc 16:19 collecter_traductions.py
-rw-r--r--. 1 stephane stephane  1858  1 déc 16:19 index_traductions.json
-rw-------. 1 stephane stephane  4861  1 déc 16:16 mesurer_traductions.py
drwxr-xr-x. 1 stephane stephane 13232  1 déc 16:05 cache_wikisource
drwxr-xr-x. 1 stephane stephane   142  1 déc 16:00 __pycache__
-rw-r--r--. 1 stephane stephane 14517  1 déc 15:26 analyser_onze.py
[exit code: 1]
  ```

- **bash** `{"command": "date '+%F %T'; stat -c '%y %n' drave-core/src/engine.rs drave-core/src/model.rs tools/porte-flux.sh drave-core/src/drvm.rs drave-core/src/rsn_blocs.rs 2>/dev/null; echo \"---\"; git status --short | wc -l", "description": "Check file modification times for A8.3 activity"}`

  ```
2026-12-15 11:15:05
2026-12-15 11:14:03.670264540 -0500 drave-core/src/engine.rs
2026-12-15 11:07:35.582444304 -0500 drave-core/src/model.rs
2026-12-15 11:12:08.664282103 -0500 tools/porte-flux.sh
2026-12-15 11:07:42.058564344 -0500 drave-core/src/drvm.rs
2026-12-15 11:09:58.789044831 -0500 drave-core/src/rsn_blocs.rs
---
19
  ```

### 🤖 Assistant

⏵ Commit de N4.10 (split par règle)

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -3; python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\nt=p.read_text()\nt=t.replace(\"**1 072 f. / 1 557 JSON**\", \"**1 073 f. / 1 558 JSON**\")\nt=t.replace(\"| fichiers / JSON de résultats | **1072** / **1 … [2584 caractères tronqués]`

  ```
started background job bash-440
  ```

### 🤖 Assistant

⏵ Attente des sous-agents A8.3 et D (suite)

- **bash** `{"command": "sleep 30; date '+%F %T'; ps -eo pid,etime,pcpu,cmd | grep -E \"cargo|drave|porte-flux|python3.*livres|collecter\" | grep -v grep | head; echo \"--- fichiers D ---\"; ls -l reports/ | grep -E \"livres-traductions-restantes|a83e\" 2>/dev/null; echo \"--- git ---\"; git status --short | wc … [57 caractères tronqués]`

  ```
2026-12-15 11:15:48
1949881       00:03  658 ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --flux-serveur 49351 --ctx 64 --threads 8
1949956       00:02  679 ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl-reparti 127.0.0.1:49351 --couches-locales 12 --limit 24 --ctx 64 --threads 8 --lot 2
--- fichiers D ---
-rw-r--r--. 1 stephane stephane   61315 15 déc 11:15 livres-traductions-restantes.json
--- git ---
25
  ```

- **list_agents** `{}`

  ```
f766fbc5-dd13-464f-b3ef-9f06723d8344 [inactive] — N6.6f suite manifeste + Rust
37f448dc-8a74-4934-a28b-81e60c6982c5 [running] — D 4 traductions manquantes
4d291608-c11a-4f55-93f6-50448f421e4c [running] — A8.3 non-équivalence du lot
  ```

- **job_output** `{"job_id": "bash-440", "timeout_ms": 180000, "wait": true}`

  ```
❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1072 fichiers, le disque en a 1074
     · compteurs : en-cours.md dit 1557 JSON, le disque en a 1559
  en-cours · 1992 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
     · compteurs : en-cours.md dit 1073 fichiers, le disque en a 1074
     · compteurs : en-cours.md dit 1558 JSON, le disque en a 1559
 create mode 100644 journal/2026-12-15/mesures.md
 create mode 100644 reports/n4-10-split-regles.json
 create mode 100644 reports/rapport-n4-10-split-regles.md
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Attente courte des sous-agents A8.3 et D

- **bash** `{"command": "sleep 45; date '+%F %T'; ps -eo pid,etime,cmd | grep -E \"drave.*porte|drave .*ppl|collecter_traductions\" | grep -v grep | head; ls -l reports/rapport-livres-traductions-restantes.md reports/rapport-a83e-lot.md 2>/dev/null", "description": "Wait briefly and check subagent output files" … [1 caractères tronqués]`

  ```
2026-12-15 11:19:10
-rw-------. 1 stephane stephane 8350 15 déc 11:18 reports/rapport-a83e-lot.md
[exit code: 2]
  ```

### 👤 Utilisateur

Agent 4d291608-c11a-4f55-93f6-50448f421e4c sent a message: 
A8.3e — corrigé : l'écart lot 1/lot 4 (1,90 % sur Qwen2.5-0.5B-Q8_0 f32) venait de DEUX différences de chemin, toutes deux alignées sur le chemin jeton.

CAUSES LOCALISÉES
1) Attention : forward() utilise `point` = dot8_avx (AVX2+FMA) ; forward_lot utilisait `Self::dot8` (scalaire, 8 accumulateurs) sur les scores (drave-core/src/model.rs l. 6395/6429 vs 7818-7824). Corrigé : forward_lot définit et utilise le même `point`.
2) Parenthèse f32 pour Source8::Propre : le GEMM par lots (engine.rs, branche mode 5) faisait `(dot_chunked * scale) * sx` contre `dot_chunked * (scale * sx)` côté jeton (mode 3). Corrigé : expressions du mode 3 reprises à l'identique (Q8_0, PropreBloc, Propre).

CHIFFRES (porte-flux --ppl-reparti, 24 ids, ctx 64, coupe 12, threads 8)
- Q8_0 f32 : avant lot1 61,9920 / lot4 60,8135 (-1,90 %). Après : lots 1, 2, 4, 8 = 61,9920 ; deux nœuds mode 3 = 61,9920 (écart 0,00e0) ; déterminisme : deux mesures lot4 = 61,9920 ; t1 et t8 = 61,9920 ; coupes 6/12/18 = 61,9920.
- Q4_0 (Source8::Propre) : après le seul correctif attention, lot1 47,3769 vs lot4 48,6948 (+2,78 %) ; après correctif parenthèse, lots 1,2,4,8 = 47,3769 (0,00 %). C'est le contrôle négatif qui prouve la 2e cause.
- Régime DRAVE_PERTE_MAX=1 : modes 3/4 valent 58,3200 (et non 62,7357), mode 3 écart 0,00e0 ; mode 4 --flux-blocs = 64,9975, écart 1,14e-1 (identique mode 2 et lot1/lot4).
- Mode 4 f32 : référence 61,9920 (au lieu de 60,8135), deux nœuds 64,2535, écart 3,65e-2 = exactement mode 2 (l'ancien 4,45e-3 était un artefact de la divergence de chemin).

CONTRÔLE NÉGATIF
- Ce qui devait changer : lot4 Q8_0 60,8135→61,9920 (fait) ; lot4 Q4_0 48,6948→47,3769 (fait) ; réf mode4 60,8135→61,9920 (fait) ; perte1 62,7357→58,3200 (fait).
- Ce qui ne devait pas changer : mode 0/1 = 61,9920 avant/après ; mode 2 = 61,9920 + écart 3,65e-2 (64,2535) avant/après ; mode 3 à deux nœuds 0,00e0 avant/après.

FICHIERS MODIFIÉS (uniquement autorisés, aucun commit)
- drave-core/src/model.rs ; drave-core/src/engine.rs ; tools/porte-flux.sh
- reports/rapport-a83e-lot.md ; reports/a83e-lot.json (JSON validé)

PREUVES PORTES (après build release final)
- LOT=1 bash tools/porte-flux.sh : code 0, 5 modes verts (mode 3 réf 61,9920 / 0,00e0 ; mode 4 3,65e-2)
- LOT=4 bash tools/porte-flux.sh : code 0, idem
- DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh : code 0 (réfs 58,3200 ; mode 3 0,00e0 ; modes 2/4 1,14e-1)
- bash tools/porte-n3-moteurs.sh : code 0 (Rust vs numpy 2.980e-07/3.576e-07/2.980e-07 <= 1e-4 ; contrôle 3.730e-03)

CHANGEMENTS DE RÉFÉRENCE À SIGNALER / METTRE À JOUR (hors fichiers autorisés)
- tools/porte-flux.sh déjà mis à jour : mode 3/4 f32 60,8135→61,9920 ; perte1 62,7357→58,3200 ; plafond mode 4 1e-2→6e-2 (f32) et 4e-2→1,2e-1 (perte1), avec garde-fou relatif mode4≤mode2 conservé.
- tools/tests/documents/corpus/tableau/references-non-regression.md contient encore l'ancienne ligne mode 4 (4.45e-3, réf 60.8135 / 60.5427) : à régénérer.
- docs/pilotage/references-non-regression.md : aucune ligne numérique de ce type trouvée dans les sections lues, à vérifier par toi.
- docs/pilotage/backlog/A8.3-defaut.md : la réduction de la non-équivalence du lot est traitée par A8.3e ; A8.3 reste opt-in. Anciens rapports a83c/a83d conservés comme récits historiques (60,8135/62,7357).

LIMITES / CE QUI POURRAIT LE RENDRE FAUX
- 61,9920 dépend d'AVX2+FMA (chemin point) ; sans ces instructions les deux chemins restent alignés sur dot8 scalaire mais le chiffre absolu peut différer (non mesuré).
- Deux modèles seulement, 24 ids, ctx 64 ; pas testé MoE/MLA/hc, ni DRAVE_GPU_TETE/KV, ni DRAVE_Q8_BLOCS ; « seconde coupe » 6/18 non indépendante (référence = modèle complet, transport mode 3 exact).
- Plafond mode 4 élargi ; seule la suite requise de portes a été rejouée (pas toutes-les-portes.sh).

DIFF D'ÉTAT SUGGÉRÉ : en-cours/roadmap A8.3 : « A8.3e — lot aligné sur jeton : lots 1/2/4/8 = 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % ; références porte-flux unifiées à 61,9920 (58,3200 en perte 1 %) ; A8.3 reste opt-in » ; backlog A8.3-defaut : non-équivalence lot traitée, suite = décider le défaut avec références par chemin ou unique ; régénérer le corpus tableau references-non-regression.md. COMMIT : aucun. BLOCAGE : aucun.

### 👤 Utilisateur

Background subagent 4d291608-c11a-4f55-93f6-50448f421e4c finished and will do no further work unless you send it more.
Its closing message:
⏵ Terminé — rapport final A8.3e

1. **Fait + chiffres** : l'écart lot 1/lot 4 (1,90 % sur Qwen2.5-0.5B-Q8_0) venait de deux différences de chemin (attention `dot8` scalaire vs `dot8_avx` AVX2+FMA ; parenthèse f32 `Propre`) ; après correction, lots 1/2/4/8 = 61,9920 (Q8_0) et 47,3769 (Q4_0), écart 0,00 % à 1 et 8 threads.
2. **Fichiers** : `drave-core/src/model.rs`, `drave-core/src/engine.rs`, `tools/porte-flux.sh`, `reports/rapport-a83e-lot.md`, `reports/a83e-lot.json`.
3. **Commandes + preuves** : `LOT=1 bash tools/porte-flux.sh` code 0 (5 modes verts, mode 3 61,9920/0,00e0) ; `LOT=4 bash tools/porte-flux.sh` code 0 (idem) ; `DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh` code 0 (réfs 58,3200) ; `bash tools/porte-n3-moteurs.sh` code 0.
4. **Contrôle négatif** : lot 4 Q8_0 60,8135→61,9920 et Q4_0 48,6948→47,3769 attendus et obtenus ; modes 0/1/2 (61,9920, écart codec 3,65e-2 / 64,2535) inchangés ; le seul correctif attention laisse Q4_0 à +2,78 %, prouvant la seconde cause.
5. **Ce qui pourrait le rendre faux** : 61,9920 dépend d'AVX2+FMA ; seuls deux modèles denses testés sans MoE/MLA/hc ni options GPU/Q8_BLOCS.
6. **Limites** : 24 ids, ctx 64, coupes 6/18 non indépendantes (référence = modèle complet) ; plafond mode 4 élargi à 6e-2 (et 1,2e-1 en perte 1 %), garde-fou relatif mode 4 ≤ mode 2 conservé ; pas de `toutes-les-portes.sh`.
7. **Prochaine action** : mettre à jour `docs/pilotage/references-non-regression.md` si lieu, régénérer le corpus tableau (`tools/tests/documents/corpus/tableau/references-non-regression.md`), acter A8.3e dans backlog/en-cours et garder A8.3 opt-in.
8. **Diff d'état suggéré** : A8.3e = lot aligné sur jeton, une seule référence 61,9920 (58,3200 en perte 1 %), non-équivalence lot traitée.
9. **Commit** : aucun.
10. **Blocage** : aucun.

### 🤖 Assistant

⏵ Vérification du code intégré (N6.6f + A8.3e) : tests Rust, portes, références

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && timeout 420 cargo test --release 2>&1 | tail -8; echo \"test code=${PIPESTATUS[0]}\"; timeout 300 cargo build --release 2>&1 | tail -4; echo \"build code=${PIPESTATUS[0]}\"", "description": "Run Rust tests and release buil … [42 caractères tronqués]`

  ```
test episodique::tests::le_cout_annonce_est_le_cout_paye ... ok
test materiel::tests::detection_coherente ... ok
test materiel::tests::plan_dans_les_bornes ... ok
test engine::tests_gemm::gemm_bat_le_matvec ... ok
test episodique::tests::l_expansion_fait_eluder_l_index ... ok

test result: ok. 167 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.35s

test code=0
     = note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave") generated 73 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 0.01s
build code=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; grep -rn \"60[.,]8135\\|62[.,]7357\\|4[.,]45e-3\\|60[.,]5427\" docs tools reports/*.md reports/*.json 2>/dev/null | grep -v \"rapport-a83[c-d]\\|a83c-lot.json\\|a83d-lot\\|a83b\\|rapport-a83-defaut\\|a83-defaut.json\" | head -30; echo  … [226 caractères tronqués]`

  ```
docs/archive/etat-cerveau.md:295:changement, rend **exactement** ses valeurs de référence (61,9920 / 60,8135) : c'est elle qui a
docs/archive/plan-cerveau-complet.md:20:| **découpage à deux nœuds** (`--flux-serveur`, `--ppl-reparti`, modes 0-4) | écart **0,00e0** (modes 0, 1, 3), 3,65e-2 (mode 2), 4,45e-3 (mode 4) ; protocole TCP, exact à toute latence |
docs/archive/plan-cerveau-complet.md:274:  3,65e-2 / 0,00e0 / 4,45e-3**.
docs/archive/plan-kimi-k3.md:109:   plafonnée (3,65e-2 · 4,45e-3) ; la granularité **route** plus qu'elle ne
docs/archive/roadmap-drave.md:91:déjà : cinq modes sous porte, écarts nuls à 4,45e-3 (`tools/portes.sh`,
docs/archive/roadmap-detail-2026-10-29.md:125:| A7.4 | **La grappe déportée** : le flux ne transporte que les valeurs utiles | ✅ mesuré | le format v2 (masque + valeurs) coûte **4,22× moins** que le dense (1 704 o contre 7 196 o) et la porte du flux rend **60,8135 / 60,8135** — les mêmes chiffres, [`reports/rapport-grappe-deportee.md`](../../reports/rapport-grappe-deportee.md) |
docs/pilotage/backlog/A8.0-portes-ppl.md:23:| [`porte-flux`](../../../tools/porte-flux.sh) | **61,9920 / 60,8135** (modes dense et lot) |
docs/implantation/format-flux.md:111
… [4365 caractères tronqués]
  ```

### 👤 Utilisateur

Agent 37f448dc-8a74-4934-a28b-81e60c6982c5 sent a message: 
1/ 3/4 traductions retrouvées et vérifiées : Métamorphose DE 123 737 o / 19 158 mots (ratio mots/EN 0,7583, car. 0,8749, contrôle PG 22367 contenance 10-g 0,9597) ; Orgueil DE 662 639 o / 98 951 mots (0,7752, car. 0,8889, traduction libre Marezoll 1830, 61 ch.) ; Frankenstein DE 425 659 o / 66 481 mots (0,8845, car. 0,9967, Widtmann 1908) ; Dracula FR bloquée (aucun candidat).
2/ Fichiers : work/livres_paralleles/candidats/{metamorphosis_de,pride_prejudice_de,frankenstein_de}.txt ; work/livres_paralleles/collecter_traductions_restantes.py (+ cache_pgde/) ; reports/livres-traductions-restantes.json ; reports/rapport-livres-traductions-restantes.md.
3/ Preuves : `python3 work/livres_paralleles/collecter_traductions_restantes.py` ; sha256sum des 3 candidats (cités dans JSON/fiche) ; JSON valide ; 94/94 chapitres PG-DE égaux au mode lecture, 0 artefact HTML ; langue de 0,1738–0,2064, UTF-8 strict, 0 NUL/U+FFFD/mojibake/ctrl.
4/ Contrôles négatifs : 4/4 faux actuels échouent la langue attendue (tous détectés en ; ex. dracula_fr_faux en 0,2764 vs fr ≤0,0007) ; 3/3 tests croisés « œuvre différente » → "autre œuvre" (titre/auteur absents, <2 signatures ; règle stricte pour éviter l'homonyme isolé Elisabeth).
5/ Ce qui pourrait être faux : ratios en mots hors plage pour Kafka/Austen (expliqués par langue/édition libre 1830, ratios en caractères dans la plage) ; extraction HTML PG-DE sans 2e source pour Austen/Shelley (zeno timeout) ; Frankenstein inclut l'Einführung 1831 absente de l'EN PG84 ; en-tête synthétique de 2 lignes ajouté ; transcription PG-DE non contrôlée contre l'imprimé.
6/ Limites : Dracula FR introuvable dans les sources autorisées ; zeno.org ConnectTimeout ; contrôle de langue statistique ; le ratio n'établit pas la fidélité phrase à phrase ; originaux EN lus dans ../Panini/data/gutenberg_multilingual_verified/ (Qtrinet/data ne contient pas ce dossier).
7/ Prochaine action : propriétaire intègre les 3 candidats dans Panini/data/gutenberg_multilingual_verified/{metamorphosis/metamorphosis_de.txt, pride_prejudice/pride_prejudice_de.txt, frankenstein/frankenstein_de.txt} d'après le JSON (sha256/octets/mots), met à jour métadonnées et rapport D, et cherche une source FR libre de droits pour Dracula.
8/ Diff d'état suggéré : D — « 3 traductions DE vérifiées (Métamorphose, Orgueil, Frankenstein) ; Dracula FR bloqué ; prochaine action : intégration data/ + source FR ».
9/ Commit : aucun.
10/ Blocage nommé : Dracula FR — absente de backlog_gutenberg_fr/full_texts (2 269 fichiers, seuls pg345_en/pg19797_en), fr.wikisource (recherche 0, page Dracula missing, [[Dracula]] lien rouge Auteur:Bram Stoker), Gutenberg.org (4 éditions EN + Dracula's Guest + 1 HU, aucune FR).

### 👤 Utilisateur

Background subagent 37f448dc-8a74-4934-a28b-81e60c6982c5 finished and will do no further work unless you send it more.
Its closing message:
1/ 3/4 traductions retrouvées et vérifiées : Métamorphose DE 123 737 o / 19 158 mots (ratio mots/EN 0,7583, car. 0,8749, contrôle PG 22367 contenance 10-g 0,9597) ; Orgueil DE 662 639 o / 98 951 mots (0,7752, car. 0,8889, traduction libre Marezoll 1830, 61 chapitres) ; Frankenstein DE 425 659 o / 66 481 mots (0,8845, car. 0,9967, Widtmann 1908) ; Dracula FR bloquée (aucun candidat).
2/ Fichiers : `work/livres_paralleles/candidats/{metamorphosis_de,pride_prejudice_de,frankenstein_de}.txt` ; `work/livres_paralleles/collecter_traductions_restantes.py` (+ `cache_pgde/`) ; `reports/livres-traductions-restantes.json` ; `reports/rapport-livres-traductions-restantes.md`.
3/ Preuves : `python3 work/livres_paralleles/collecter_traductions_restantes.py` ; `sha256sum` des 3 candidats (cités dans JSON/fiche) ; JSON valide ; 94/94 chapitres PG-DE égaux au mode lecture, 0 artefact HTML ; langue 0,1738–0,2064, UTF-8 strict, 0 NUL/U+FFFD/mojibake/ctrl.
4/ Contrôles négatifs : 4/4 faux actuels échouent la langue attendue (tous détectés `en` ; ex. dracula_fr faux `en` 0,2764 vs `fr` ≤ 0,0007) ; 3/3 tests croisés « œuvre différente » → `autre œuvre` (règle stricte titre/auteur ou ≥ 2 signatures, homonyme isolé `Elisabeth` écarté).
5/ Ce qui pourrait être faux : ratios en mots hors plage pour Kafka/Austen (expliqués par langue/édition libre 1830 ; ratios en caractères dans la plage) ; extraction HTML PG-DE sans 2e source pour Austen/Shelley (zeno timeout) ; Frankenstein inclut l'Einführung 1831 absente de l'EN PG84 ; en-tête synthétique de 2 lignes ajouté ; transcription PG-DE non contrôlée contre l'imprimé.
6/ Limites : Dracula FR introuvable dans les sources autorisées ; zeno.org ConnectTimeout ; contrôle de langue statistique ; le ratio n'établit pas la fidélité phrase à phrase ; originaux EN lus dans `../Panini/data/gutenberg_multilingual_verified/` (Qtrinet/data ne contient pas ce dossier).
7/ Prochaine action : le propriétaire intègre les 3 candidats dans `Panini/data/gutenberg_multilingual_verified/{metamorphosis/metamorphosis_de.txt, pride_prejudice/pride_prejudice_de.txt, frankenstein/frankenstein_de.txt}` d'après le JSON (sha256/octets/mots), met à jour métadonnées et rapport D, et cherche une source FR libre de droits pour Dracula.
8/ Diff d'état suggéré : D — « 3 traductions DE vérifiées (Métamorphose, Orgueil, Frankenstein) ; Dracula FR bloqué ; prochaine action : intégration data/ + source FR ».
9/ Commit : aucun.
10/ Blocage nommé : Dracula FR — absente de `backlog_gutenberg_fr`/`full_texts` (2 269 fichiers, seuls `pg345_en`/`pg19797_en`), fr.wikisource (recherche 0, page `Dracula` missing, `[[Dracula]]` lien rouge sur Auteur:Bram Stoker), Gutenberg.org (4 éditions EN + Dracula's Guest + 1 HU, aucune FR).

### 🤖 Assistant

⏵ Vérification des portes et des références après intégration N6.6f/A8.3e

- **bash** `{"command": "for g in porte-rsn porte-flux porte-drvm-listes porte-n3-court porte-n3-moteurs porte-n3-route porte-n3-variante; do echo \"=== $g ===\"; timeout 600 bash tools/$g.sh > /tmp/gate-$g.log 2>&1; echo \"$g code=$? :: $(tail -1 /tmp/gate-$g.log)\"; done", "description": "Run integrated engin … [44 caractères tronqués]`

  ```
started background job bash-473
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; grep -rn \"tools/tests/documents/corpus/tableau/references-non-regression\\|corpus/tableau\" tools/*.py tools/*.sh | head -20; echo \"--- fixture ---\"; sed -n '1,40p' tools/tests/documents/corpus/tableau/references-non-regression.md;  … [317 caractères tronqués]`

  ```
--- fixture ---
# Références de non-régression

> **Dernière passe complète :**
> **49 portes, 47 vertes, 2 rouges, 1 h 40** (28/10 23 h 55). Depuis, **une porte ajoutée**
> (`porte-document`, R0.1, **verte** le 29/10 en 5 s) : le compte est **50**. Les deux rouges sont les
> structurelles connues (`porte-indice`, `porte-melange`) ; `porte-harnais-invariants` et
> `porte-audit-drapeaux`, rouges dans la passe complète, ont été corrigés (import VDC) et
> **rejoués verts** individuellement. L'historique des
> passes est dans [`reports/historique-passes-portes.md`](../../reports/historique-passes-portes.md).
> Les compteurs de la page d'état sont vérifiés par `tools/revue_documentation.py`.

> **Ce que ce fichier porte.** Les repères chiffrés qu'une passe complète imprime, et
> les invariants qui ne sont pas des chiffres. Les mesures de campagne (perplexités,
> budgets, latences) sont dans `reports/` — une fiche par expérience — et non ici :
> ce fichier ne porte que ce qu'une **porte** vérifie.

> **Passe du 2026-10-28 à 00 h 12** (**49 portes, 46 vertes, 3 rouges**, **1 h 40 min**) — la passe
> du programme N. Les deux rouges structurelles (`porte-indice`, `porte-melange`) et
> `port
… [6875 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des portes intégrées (RSN, flux, n3)

- **job_output** `{"job_id": "bash-473", "timeout_ms": 420000, "wait": true}`

  ```
=== porte-rsn ===
porte-rsn code=0 :: PORTE TENUE : 11 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flou sur un texte, lit/valide la section rsn du manifeste et exécute les blocs en Rust (parité octet pour octet)
=== porte-flux ===
porte-flux code=0 ::   mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
=== porte-drvm-listes ===
porte-drvm-listes code=0 ::   ✅ porte-drvm-listes : verte
=== porte-n3-court ===
porte-n3-court code=1 :: AssertionError: mesure instable pour court (CV 0.18)
=== porte-n3-moteurs ===
porte-n3-moteurs code=0 :: PORTE TENUE : Rust et numpy rendent le même corps dans la tolérance (defaut, bloque, court) · le comparateur voit une différence réelle · les deux moteurs sont déterministes · numpy refuse ce qu'il n'exécute pas
=== porte-n3-route ===
porte-n3-route code=0 :: PORTE TENUE : seuil 0 = flou bit-exact · seuil 10^9 = defaut bit-exact · mixte déterministe et différent · provenance lue · numpy refuse · routes invalides refusées
=== porte-n3-variante ===
porte-n3-variante code=0 :: PORTE TENUE : substitution indifférente dans le contrat · contrôle négatif vivant · provenance lue · numpy exécute def
… [78 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rejeu de porte-n3-court (échec de stabilité temporelle) et revue des rapports sous-agents

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E \"python3|drave|cargo\" | grep -v grep | head -10; echo \"--- rerun n3-court ---\"; timeout 300 bash tools/porte-n3-court.sh 2>&1 | tail -5; echo \"code=${PIPESTATUS[0]}\"", "description": "Rerun porte-n3-court alone", "timeoutMs": 330000}`

  ```
2277  5-12:10:30  0.0 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   2478  5-12:10:29  0.1 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
   3352  5-12:10:23  0.2 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
 558963  4-03:32:37  0.0 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqgui.py
1145605  1-02:11:11  0.0 /usr/bin/python3.14 /usr/bin/ebook-viewer --detach /home/stephane/Downloads/agileArchitecture.epub
1145631  1-02:11:07  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.utils.safe_atexit import main; main()
1145703  1-02:11:06  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.srv.render_book import viewer_main; viewer_main()
1146046  1-02:10:22  0.0 /usr/bin/python3.14 /usr/bin/ebook-viewer --detach /home/stephane/Downloads/agent_engineering_using_claude.epub
1146070  1-02:10:19  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.utils.safe_atexit import main; main()
1146131  1-02:10:18  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.srv.render_book import viewer_main; viewer_main()
--- rerun n3-court ---
  de
… [207 caractères tronqués]
  ```

- **bash** `{"command": "head -80 reports/rapport-livres-traductions-restantes.md; echo \"--- json keys ---\"; python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-traductions-restantes.json'))\nprint(list(d.keys()))\nfor k,v in d.get('oeuvres',d).items() if isinstance(d.get('oeuvres',None),dict) els … [146 caractères tronqués]`

  ```
# Traductions restantes de D — 3 œuvres allemandes retrouvées, Dracula FR bloqué

> **Statut** : ✅ **3/4 trouvées et vérifiées** (La Métamorphose DE, Orgueil et Préjugés DE,
> Frankenstein DE) ; ⛔ **1/4 bloquée** (Dracula FR, aucune source autorisée disponible).
> **Date** : 2026-12-15 · **Ligne de roadmap** : **D** (les livres parallèles).
> **Dispositif** : `work/livres_paralleles/collecter_traductions_restantes.py` ;
> candidats dans `work/livres_paralleles/candidats/` ; cache HTML dans
> `work/livres_paralleles/cache_pgde/` ; mesures dans
> [`livres-traductions-restantes.json`](livres-traductions-restantes.json).
> **Interdits respectés** : `data/` non modifié, aucun commit, aucun fichier de pilotage
> (`en-cours`, `roadmap`, `AGENTS.md`, `journal/`) touché. Les originaux EN sont lus en
> lecture seule dans `../Panini/data/gutenberg_multilingual_verified/` (le dossier
> `gutenberg_multilingual_verified` n'existe pas sous `Qtrinet/data/` dans ce workspace).

## 1. Résultat

| œuvre | statut | source | édition | octets | caractères | mots | ratio mots / EN | ratio car. / EN | sha256 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **La Métamorphose DE** | trouvée / vérifiée | 
… [5552 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostic de porte-n3-court (CV temporel) avant intégration

- **bash** `{"command": "cat /tmp/gate-porte-n3-court.log | tail -30; echo \"--- rerun 1 ---\"; timeout 300 bash tools/porte-n3-court.sh 2>&1 | tail -8; echo \"code=${PIPESTATUS[0]}\"; uptime", "description": "Inspect and retry porte-n3-court", "timeoutMs": 330000}`

  ```
=== 1. deux profils, même graine, fenêtre 256 ===
  defaut  132720 paramètres
  court   132720 paramètres
=== 2. en deçà de la fenêtre courte : bit-exact (la fenêtre ne mord pas) ===
  ✅ 32 octets : logits bit-exacts (seule la fenêtre diffère)
=== 3. au-delà : non substituable (et le désaccord est mesuré) ===
  1 024 octets : max|Δ| = 3.633e-02 > 0 → NON substituable
=== 4. le coût : médiane de 11 passes alternées ===
  defaut  médiane   83.3 ms  (CV 3 %)
  court   médiane   55.6 ms  (CV 18 %)
Traceback (most recent call last):
  File "<stdin>", line 16, in <module>
AssertionError: mesure instable pour court (CV 0.18)
--- rerun 1 ---
=== 4. le coût : médiane de 11 passes alternées ===
  defaut  médiane   82.2 ms  (CV 14 %)
  court   médiane   54.7 ms  (CV 5 %)
  rapport court / defaut : 0.666×
=== 5. provenance, et le moteur numpy exécute court ===
  numpy defaut vs court (128 o) : max|Δ| = 1.937e-02 > 0
  ✅ inspecteur : impl=court · numpy : court exécuté et différent au-delà de 64 o
PORTE TENUE : en deçà de la fenêtre bit-exact · au-delà non substituable · 0,69× le temps sur une charge d'attention · numpy exécute court
code=0
 11:21:39  up 5 days 12:10,  2 users,  load average: 7,
… [14 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation des mises à jour d'état/roadmap (N6.6f suite, A8.3e, D) et vérification porte-flux

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; (LOT=4 bash tools/porte-flux.sh > /tmp/porte-flux-L4.log 2>&1; echo \"flux L4 code=$? $(tail -1 /tmp/porte-flux-L4.log)\"; DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh > /tmp/porte-flux-P1.log 2>&1; echo \"flux P1 code=$? $(tail -1 … [124 caractères tronqués]`

  ```
flux lancé
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; sed -n '18,30p' docs/pilotage/backlog/A8.0-portes-ppl.md; echo \"--- roadmap A/A8/D/N6 ---\"; python3 - <<'PY'\nfrom pathlib import Path\ntxt=Path('docs/pilotage/roadmap.md').read_text().splitlines()\nfor l in txt:\n    if l.startswith … [394 caractères tronqués]`

  ```
**Mesurée** — les portes qui mesurent une PPL sont épinglées :

| porte | référence épinglée |
|---|---|
| [`porte-flux`](../../../tools/porte-flux.sh) | **61,9920 / 60,8135** (modes dense et lot) |
| [`porte-pont`](../../../tools/porte-pont.sh) | **113,0068 / 111,9225** ; falaise **+2,81 % / +25,35 %** |
| [`porte-topologie`](../../../tools/porte-topologie.sh) | **17,4702 / 30,4363 / 42,5477** |

**Ce qu'elle a immédiatement attrapé** : A8.3, le passage de `DRAVE_PERTE_MAX` par défaut,
déplace ces références de **−5,9 % à +19,5 %** ([fiche](../../../reports/rapport-a83-defaut.md)).
La condition n'était pas une formalité : elle bloque un défaut qui aurait changé les chiffres
du moteur en silence.
--- roadmap A/A8/D/N6 ---
| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
---
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consomm
… [7941 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des contrôles porte-flux (lot 4, perte 1 %) et préparation des docs

- **bash** `{"command": "sleep 15; ps -eo pid,etime,cmd | grep \"porte-flux\" | grep -v grep | head; tail -3 /tmp/porte-flux-L4.log 2>/dev/null; tail -3 /tmp/porte-flux-P1.log 2>/dev/null; echo \"---\"; date '+%F %T'", "description": "Check porte-flux controls progress"}`

  ```
1966422       00:38 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; (LOT=4 bash tools/porte-flux.sh > /tmp/porte-flux-L4.log 2>&1; echo "flux L4 code=$? $(tail -1 /tmp/porte-flux-L4.log)"; DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh > /tmp/porte-flux-P1.log 2>&1; echo "flux P1 code=$? $(tail -1 /tmp/porte-flux-P1.log)") & echo "flux lancé"
1968344       00:15 bash tools/porte-flux.sh
1969814       00:01 bash tools/porte-flux.sh
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 0 — f32 dense               0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 2 — listes par blocs        1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
---
2026-12-15 11:22:27
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\ntxt=Path('docs/pilotage/roadmap.md').read_text().splitlines()\nfor i,l in enumerate(txt):\n    if l.startswith('| **A —') or l.startswith('| **A8') or l.startswith('| **D —'):\n        print( … [97 caractères tronqués]`

  ```
50 de d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) ; **session Listes close le 13/12** (`1fb7c4cb`, portes `codec-listes` et `drvm-listes` vertes) | **A6.2** : chronomètre par couche **fait**, **compteur d'octets des experts fait** (1,097 Go/jeton mesuré, 0,773 au lot 4) ; **frontières pesées** (12+12 = 24 à +0,4 %, 3 584 o/jeton) , **trace v3** (2,12 %, +0,12 %) et **lot 32** (×1,64, ÷4,4, −0,03 %) ; reste le HC (négatif nommé) ; **A5.4** : M0/M1 puis rig+ring ; le **chemin de données** de la tête (ni mémoire ni calcul) ; le lot ≥ 2 **chiffré** (×1,64, ÷4,4, −0,03 %) |
---
56 | **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** | **l'OCR est clos** (seuil 50) ; **5 paires sur 11** : 4 traductions à corriger, puis Les Misérables et Vingt mille lieues |
---
151 | **A8** | l'ordonnanceur place **et** perte : `chois
… [576 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour documentaire : état, roadmap, backlog A8.3, format-flux, README

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\n# ---------- en-cours ----------\np=Path('docs/pilotage/en-cours.md'); t=p.read_text()\nold_h=\"**Mis à jour : 2026-12-15, 11 h 07 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v3** : q28 **PASSE 2/3** ; **N4.9** : arrêt **exact 35/40** ; * … [11873 caractères tronqués]`

  ```
en-cours · 2055 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ❌ 1 anomalie(s) :
     · 2055 mots > budget 2 000
  revue de documentation · 1076 fiche(s) · 1561 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 63, in <module>
AssertionError
  ```

### 🤖 Assistant

⏵ Correction des remplacements roadmap/backlog et allègement de l'état

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\ntxt=Path('docs/pilotage/roadmap.md').read_text().splitlines()\nfor l in txt:\n    if l.startswith('| **D — les données**'):\n        print(repr(l))\nPY\necho \"--- changed ---\"; git status - … [85 caractères tronqués]`

  ```
"| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** ; **3/4 traductions restantes** vérifiées (Métamorphose DE, Orgueil DE, Frankenstein DE ; candidates sous `work/`) ([fiche](../../reports/rapport-livres-traductions-restantes.md)) | **l'OCR est clos** (seuil 50) ; **intégrer les 3 candidats DE dans `data/`** (propriétaire) ; **Dracula FR bloquée** (aucune source libre) ; Les Misérables et Vingt mille lieues |"
--- changed ---
 M docs/implantation/format-rsn.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M drave-core/src/drvm.rs
 M drave-core/src/engine.rs
 M drave-core/src/main.rs
 M drave-core/src/model.rs
 M drave-core/src/rsn.rs
 M journal/README.md
 M reports/INDEX.md
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/porte-flux.sh
 M tools/porte-rsn.sh
 M tools/rsn_blocs.py
?? drave-core/src/rsn_blocs.rs
?? reports/a83
… [213 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; grep -n \"A8.3e\" docs/pilotage/backlog/A8.3-defaut.md docs/pilotage/backlog/A8.0-portes-ppl.md docs/implantation/format-flux.md reports/README.md docs/pilotage/roadmap.md | head -20; echo \"--- roadmap diff ---\"; git diff docs/pilota … [74 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:151:| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées ; **A8.3e** : le lot est aligné sur le jeton (**0,00 %**, 61,9920 unique, 47,3769 Q4_0) | **A8.3e fait** ; décider le défaut avec références unifiées ou garder opt-in |
--- roadmap diff ---
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index 8a34e056a..d78996cfc 100644
--- a/docs/pilotage/roadmap.md
+++ b/docs/pilotage/roadmap.md
@@ -49,11 +49,11 @@ dans [`reports/README.md`](../../reports/README.md).
 |---|---|---|---|
 | **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/je
… [18412 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\nfor f,needle in [('docs/pilotage/backlog/A8.3-defaut.md','L\\'état'),('docs/pilotage/backlog/A8.3-defaut.md','Prochain'),('docs/pilotage/backlog/A8.0-portes-ppl.md','porte-flux'),('docs/impla … [224 caractères tronqués]`

  ```
=== docs/pilotage/backlog/A8.3-defaut.md L'état ===
"ferait\nbénéficier tout le monde de l'int8 tardif — à condition de ne pas déplacer les chiffres.\n\n## L'état\n\n**Mesurée négative** — le défaut déplace les portes épinglées de **−5,9 % à +19,5 %** ; trois\nrégimes sont reproductibles (f32, mélange tardif 1 %, int8 partout), et le **mélange** est un\ntroisième point : il **améliore deux mesures sur trois** et dégrade le mode de lot. La cause du\nsigne (le lot) n'est pas isolée. **A8.3 reste opt-in.**\n\n## Le contrat\n\n| élément | contenu |\n|---|---|\n| **entrée** | un budget de perte en %, la profondeur du modèle |\n| **sortie** | une précision de KV par couche (f32 ou int8) |\n| **coût** | nul : une décision, pas un calcul |\n| **trace** | la règle impr"
=== docs/pilotage/backlog/A8.3-defaut.md Prochain ===
" modèle seulement ;\n- la PPL déplacée n'est pas une qualité ;\n- le mode de lot n'est pas isolé.\n\n## Prochain\n\n**A8.3c — fait** : le lot n'est pas neutre (**1,90 %** à lui seul) et l'effet du KV est\n**cohérent par chemin** (−5,9 % jeton par jeton, +3,2 % par lots). Prochain : réduire la\nnon-équivalence du lot, ou passer la règle par défaut **avec des références pa
… [1724 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Fin des mises à jour documentaires (A8.3e, D, README) et allègement de l'état

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\nimport re\n# en-cours trim\np=Path('docs/pilotage/en-cours.md'); t=p.read_text()\nfor prefixe in (\"**N6.3 (04/12).**\", \"**N6.7 — le pont tient en français (03/12).**\", \"**N6.2 (3B, 03/12 … [5297 caractères tronqués]`

  ```
README ancre non trouvée: | [`rapport-a83a-coupe.md`](rapport-a83a-coupe.md) |
README ancre non trouvée: | [`rapport-livres-traductions.md`](rapport-livres-traductio
  en-cours · 1969 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1076 fiche(s) · 1561 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; grep -n \"a83\\|livres-traductions\\|rsn-manifeste\\|rsn-blocs\" reports/README.md | head -20", "description": "Find README anchors for A8.3 and D rows"}`

  ```
55:| [`rapport-rsn-manifeste-rust.md`](rapport-rsn-manifeste-rust.md) | **N6.6f suite** — section `rsn` du manifeste lue/validée Python **et** Rust ; Rust `--rsn-entree` exécute `identite`/`flou` = document Python **octet pour octet** (3 articles, **16/16**), `porte-rsn` **11 cas**, `cargo test` 167 |
56:| [`rapport-rsn-blocs.md`](rapport-rsn-blocs.md) | **N6.6f** — le moteur **exécute** les blocs `identite`/`flou` : document RSN valide, trace déterministe, hash identique au codec (`4cfe5c19…`), **11/11** contrôles ; `RSN_BLOC` et `RSN_HASH` refusés (code 3), porte **8 cas** |
  ```

- **bash** `{"command": "sed -n '1,45p' reports/README.md; grep -n \"rapport-a2\\|rapport-a8\\|rapport-a26\\|rapport-a80\" reports/README.md | head", "description": "Inspect README top to place new rows"}`

  ```
# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par
> partie**, jamais en entier ; l'index exhaustif des fiches est [`INDEX.md`](INDEX.md).

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — l'écho de la mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; le LoRA porte k=2 à **0,791** ; le R² publié (−2,77) était l'échelle d'une sonde, pas le signal |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-
… [4664 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Finalisation README, vérification porte-flux et commit consolidé N6.6f/A8.3e/D

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; tail -3 /tmp/porte-flux-L4.log; tail -3 /tmp/porte-flux-P1.log; echo \"---\"; python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/README.md'); t=p.read_text()\nold=\"| [`rapport-rsn-manifeste-rust.md`](rapport-rsn-manifeste-rus … [851 caractères tronqués]`

  ```
mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 2 — listes par blocs        1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 4 — lot en listes           1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
---
40:PEREMPTION_MIN = 45
192:        if a["age"] is not None and a["age"] > PEREMPTION_MIN:
229:        marque = "⏰" if p["age"] is not None and p["age"] > PEREMPTION_MIN and p["etat"] in ACTIFS else " "
  revue de documentation · 1076 fiche(s) · 1561 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  en-cours · 1969 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
 M docs/implantation/format-flux.md
 M docs/implantation/format-rsn.md
 M docs/pilotage/backlog/A8.0-portes-ppl.md
 M docs/pilotage/backlog/A8.3-defaut.md
 M docs/pilotage
… [601 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit consolidé N6.6f suite + A8.3e + D, puis préparation de la passe complète

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/README.md'); t=p.read_text().replace(\"Orgeuil DE\",\"Orgueil DE\"); p.write_text(t)\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md'); t=p.read_text()\ … [2194 caractères tronqués]`

  ```
en-cours · 1969 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
  revue de documentation · 1076 fiche(s) · 1561 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-490]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-14, 13 h 50 HNE (nuit close : Listes et Mémoire & pont **closes** ; A6.2 **clos** ; passe **96/98** ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 066 f. / 1 550 JSON**)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: >
9: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
10: > rendent un **diff** (voir [continuité](../methode/continuite.md)).
11: 
12: ## Sessions en cours
13: 
14: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17: > le ho
… [3959 caractères tronqués]
  ```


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
… [3959 caractères tronqués]
  ```


  ```
digest.md
rapport.md
session.v4.jsonl.zstd
---
 journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md | 2 +-
 tools/structures                                                 | 0
 9 files changed, 13 insertions(+), 11 deletions(-)
---
 journal/2026-12-14/README.md                                     | 7 ++++---
 journal/2026-12-14/distribue.md                                  | 5 +++--
 journal/2026-12-14/mesures.md                                    | 2 +-
 journal/2026-12-14/modele.md                                     | 2 +-
 journal/2026-12-14/moteur.md                                     | 2 +-
 journal/2026-12-14/portes.md                                     | 2 +-
 journal/README.md          
… [169 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git commit -m \"journal — régénération après les essais A5.4\" 2>&1 | tail -4; echo ---; git status --short | head; git log --oneline -3", "description": "Commit regenerated journal files"}`

  ```
[still running after 60000ms; moved to background job bash-382]
The command keeps running in the background. You will be notified when it finishes; read newer output w
… [3957 caractères tronqués]
  ```


  ```
=== journal/2026-12-14/distribue.md ===
# 2026-12-14 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (6)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 00:22 | `4fddf1822` | A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:30 | `27ccfb438` | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:38 | `53e548c25` | Roadmap — A6.2 clos pour le matériel actuel : chrono, compteur, frontières et trace v3 mesurés ; HC nommé | `en-cours.md`, `roadmap.md`, `README.md` (+9) |
| 02:43 | `b648a89da` | A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL | `en-cours.md`, `roadmap.md`, `README.md` (+8) |
| 13:39 | `f69481f31
… [3958 caractères tronqués]
  ```


  ```
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> quatre chantiers (A, B, N, R), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-11-25.** 37 fiches, 1 ligne ouverte **sans fiche**, 43 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrai
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


  ```
# Le banc du palier 1 — 50 octets sur trois prompts

> **Ligne de roadmap** : N2 (le natif) · **Date** : 2026-12-01 · **Verdict** : ⚠️ **le critère
> n'est pas atteint au sens strict, il est approché.** Le 73 M du palier 1
> (`work/n2ac/mix1024-100m-palier1.drvm`, PPL val 3,0209) écrit du **français local** sur les
> trois prompts ; 2 des 3 sorties **greedy bouclent** avant 50 octets et les 3 échantillonnées
> contiennent une faute (mot inventé, sémantique). Le 34 M de référence
> (`work/n2ac/mix1024-60k.drvm`, PPL val 2,4038) produit du **bruit numérique** sur les 3 : le
> palier 1 le bat nettement, malgré une PPL **pire** — mots pleins V14 sur la génération
> **0,715 / 0,539** contre **0,188 / 0,067**, et **0,000** pour les deux contrôles. La clause
> « répétition ≤ 3 » est satisfaite par **les deux** modèles (max 2) : à 50 octets, elle ne sépare
> pas le français du bruit.

## 1. Ce que les restes de session contenaient — et ne contenaient pas

Les fichiers non committés `reports/banc-generation-q11…q28.json` et
`reports/banc-grammaticalite-q11…q28.json` (32 fichiers, 26–27/11) sont des **checkpoints d'une
autre série** :

| fait | valeur |
|---|---|
| modèle | `work/nuit-26-11/
… [3958 caractères tronqués]
  ```


  ```
# La parité Rust de la porte RSN — les trois briques sont bit-exactes

> **Ligne de roadmap** : **N6.6d** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le codec Rust est à parité avec le codec Python : 12/12 cas identiques.** `drave-core`
> est **std-seul** (aucune crate) ; il porte désormais un **SHA-256** (FIPS 180-4, **4/4** vecteurs
> NIST), un **JSON canonique** du corps RSN (clés triées, échappement standard, **identique** à
> `json.dumps` sur un vrai document), et un **grand entier** (le produit de premiers, base 10⁹,
> **identique** à Python sur 11 et **32** chiffres). Le CLI gagne `--sha256` et `--rsn-corps`.
> **Le codec Rust a ses refus de document** : le parseur JSON pur std, les six clés, le format, la
> version, la fuite d'annotation, et le hash/produit recalculés. Sur les **12 cas** de l'autotest du
> codec Python, `drave --rsn-doc` rend **les mêmes codes, 12/12**, code 3. **Il reste l'intégration
> au chemin du moteur** (l'option `--rsn` sur l'inférence, comme `drvm_infere.py`) et la porte
> `porte-rsn` couvrant le Rust.
> **Dispositif** : `cargo build --release` (**~54 s**) ; `cargo test --release rsn` (**4/4**) ;
> `drave --rsn-corps FICHIER [--ca
… [3958 caractères tronqués]
  ```


  ```
# La composition exécutée — un texte traverse les trois mondes

> **Ligne de roadmap** : **N6.6e** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **la composition n'est plus seulement spécifiée : elle s'exécute.** Sur 3 articles
> de la DUDH, le pipeline **M → F → N** produit le corps exact (produit de premiers, hash), les
> degrés et le statut Ł3 (τ_haut = 0,01), et la **porte** valide le document : **8/8 contrôles** —
> tous les documents sont **valides** et **cohérents**, le mélange donne le **même produit** et un
> **hash différent**, la **corruption est refusée** (`RSN_HASH`), et le non-sens a un `inconnu` ≥ 0,9
> et un produit différent.
> **Dispositif** : `tools/compose_sens.py` ; le décomposeur à graphe de Panini (7 542 mots) comme
> instrument de surface ; le corps/annotation de `rsn_atomes.py` ; le codec `rsn_codec.py` (encodeur +
> vérificateur) ; τ_haut **0,01** (calibré, [fiche](rapport-flou-calibration.md)).
> **Contrôles** : mélange (sac/hash/degrés), corruption du document, non-sens, et la cohérence
> interne (atomes du corps ⊆ degrés, produit et hash recalculés, statuts conformes).
> **Ce qui pourrait le rendre faux** : l'instrument est le **décompose
… [3958 caractères tronqués]
  ```


  ```
---
# Les trois mondes — neuronal, flou, mathématique — et le contrat qui les compose

> **Ce que cette page est.** La **théorie** du programme qui fait de Drave le **meilleur des trois
> mondes** : le **neuronal** (apprendre, prédire, couvrir l'ouvert), le **flou** (les degrés,
> l'ambiguïté, l'inconnu) et le **mathématique** (l'identité exacte, la preuve, le rejeu). Elle dit
> **ce que chaque monde garantit**, **où il échoue**, et **comment le contrat RSN les compose** sans
> les confondre. Les **mesures** sont dans [`reports/rapport-ecart-natif-nipada.md`](../../reports/rapport-ecart-natif-nipada.md)
> (l'écart mesuré), [`reports/rapport-rsn-atomes.md`](../../reports/rapport-rsn-atomes.md) (le corps
> exact à deux identités) et [`reports/rapport-sonde-atomes.md`](../../reports/rapport-sonde-atomes.md)
> (la sonde cross-lingue des atomes). La **ligne de roadmap** est **N6**.

## 1. La demande, et ce qu'elle exige

La demande est : *Drave doit pouvoir devenir le meilleur des trois mondes, et le modèle natif doit
intégrer les notions de Nipada et les aspects linguistiques et généalogiques de Panini.* Elle a une
conséquence précise : **« le meilleur » ne peut pas être un score uniqu
… [3958 caractères tronqués]
  ```


  ```
---
# Le banc à trois colonnes — les trois mondes mesurés, la composition spécifiée

> **Ligne de roadmap** : **N6.6** (les trois mondes) · **Date** : 2026-11-27
> **Verdict** : ✅ **les trois colonnes existent, et chacune a sa meilleure pièce mesurée** : le
> **neuronal** (PPL **2,40**, **0,87** mot valide, la lecture `mots` **0,0190**), le **flou** (degré
> calibré τ_haut **0,01**, lexique 30 k : couverture **90,4 %**, **p 0,010**), le **mathématique**
> (sac **8/8**, ordre **8/8**, format **12/12** refus, preuve **42/42**). ⚠️ **La composition n'est pas
> encore exécutée** : elle a un **contrat** (RSN v0) et **trois blocs** (identité, flou, preuve), mais
> le moteur ne les exécute pas — le format est un **sidecar**. La règle de Pareto (« aucune régression
> sur N/F/M, un gain là où la composition apporte ») n'est donc **pas encore évaluable**. La pièce
> manquante est **N6.6c : la porte du moteur**.
> **Dispositif** : `tools/banc_trois_mondes.py` lit **11** JSON de résultats déjà committés (génération,
> sonde, lectures, flou, lexique 30 k, RSN, format, preuve, modèle) et les assemble ; il ne mesure rien
> de neuf. Le JSON est [`banc-trois-mondes.json`](banc-trois-mondes.json).
>
… [3959 caractères tronqués]
  ```


  ```
# Le format RSN v0 — le corps exact, l'annotation floue, deux identités

> **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
> blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
> (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
> du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
> **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
> [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
> [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
>
> **Statut** : **v0, proposition implémentée en sidecar.** Le moteur DRVM ne connaît pas encore les
> blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.

## 1. Pourquoi un format, et pas une structure en mémoire

Une structure en mémoire ne se **rejoue** pas, ne se **refuse** pas, ne se **compare** pas entre deux
machines. Le format RSN existe pour trois raisons :

1. **l'identité est calculable** : le produit et le hash sont des fonctions du corps,
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.

POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.

LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
texte généré (et les ids). `--parite` compare à torch (si torch est là).

Usage :
  python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
      --prompt "La France est un pays" --n 16
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.drvm import IMPLS_MOTEUR_NUMPY, read_drvm  # noqa: E402

F32 = np.float32


def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.

    REFUS
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""rsn_atomes.py — le corps RSN à deux identités : le sac exact et l'ordre exact.

POURQUOI. La confrontation du natif et de Nipada a montré que les deux « sens » déclarés
manquent chacun la moitié de l'objet : la signature V14 est un **sac** (0,000 sur l'ordre),
et `z` ne sépare pas l'ordre du contenu. Ce banc construit le corps qui les réunit, et il
le teste :

  - **le sac** : les comptes d'atomes (entiers) → le **produit de premiers**
    `∏ p_a^{compte_a}` — exact, unique (théorème fondamental de l'arithmétique) ;
  - **l'ordre** : un atome (ou `·` pour un mot fonction) par token → le **hash** du corps —
    exact, et sensible à l'ordre ;
  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
    généalogie — **hors du hash** : c'est le chemin, pas l'invariant.

LES TESTS (contrôles négatifs compris).
  1. même texte **mélangé** : le produit est **identique** (le sac), le hash est
     **différent** (l'ordre), l'annotation est **identique** (les degrés sont un sac) ;
  2. **texte différent** : produit et hash différents ;
  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
  4. **annotation h
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""rsn_codec.py — le format RSN v0 : encoder, refuser, rejouer.

POURQUOI. Le corps à deux identités existait en mémoire (`tools/rsn_atomes.py`) ; un format
existe quand il se **sérialise**, se **vérifie** et se **refuse**. Ce codec est la référence
de [`docs/implantation/format-rsn.md`](../docs/implantation/format-rsn.md) :

  - `encoder(corps, annotation)` → un document à six clés, canonicalisé, avec `produit`,
    `hash` et `sha256` ;
  - `verifier(doc)` → la liste des refus (format, version, clé, atome, compte, flottant,
    ordre, niveaux, hash, produit, fuite d'annotation) ;
  - `autotest()` → les 11 refus nommés + un aller-retour valide (le contrôle négatif) ;
  - `--articles N` → construit N documents depuis la DUDH, mesure le coût, écrit le JSON.

SORTIE. `reports/format-rsn.json` et un tableau markdown.

USAGE.
  python3 tools/rsn_codec.py --autotest
  python3 tools/rsn_codec.py --articles 8
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

# les produits de premiers des livres dépassent la limite de 4 300 chiffres de Python 3.11+
sys.set_int_max_str_digits(0)
import time

RACINE = pathlib.
… [3958 caractères tronqués]
  ```


  ```
# N4 — la porte d'exécution : le chemin court entraîné est mesuré par le MOTEUR (÷1,47 et ÷1,24)

> Campagne : **cerveau** · expérience : rendre le dessin B **exécutable** par `drave` — écriture
> d'un GGUF dense (Qwen2), pose du lecteur appris sur un chemin tronqué, et mesure par le moteur.
> Question : les chiffres du dessin B, mesurés en torch le 14/10 (`reports/rapport-n4-dessin-b.md`),
> sont-ils ceux du **moteur** ? Un chiffre que le moteur ne reproduit pas n'est pas encore un
> chiffre du dépôt.
> Verdict : **oui, à 2 % près, et le verdict du moteur est plus net que celui de torch.**
> À profondeur 8, sur les deux morceaux de test jamais vus : l'adaptateur seul rend **272,45**
> (m32) et **168,85** (m20) ; le même adaptateur sur un modèle dont les **8 premières couches ont
> été entraînées** rend **185,67** et **136,33** — soit **÷1,47** et **÷1,24**, mesurés par
> `drave` sur un fichier écrit ici. Sur trois entraînements à graine fixée, le rapport vaut
> ÷1,32 · ÷1,46 · ÷1,43 (m32) et ÷1,01 · ÷1,25 · ÷1,22 (m20) : **le signe est stable, la taille
> varie de ±10 %** (§ 4 — la graine ne suffit pas dès qu'on rétropropage à travers les couches).
> La tête **empruntée** du modèl
… [3958 caractères tronqués]
  ```


  ```
#!/bin/bash
# porte-n3-composition.sh — N3.4a : les briques natives composent-elles sur UN modèle ?
#
# N3.2a (service), N3.2b0 (profondeur), N3.3a (routage) et N3.3c (comptage) ont
# chacun leur porte. Ici tout tourne sur les MÊMES deux modèles (A/B, mêmes poids,
# top_k différent) : le service, la profondeur 1, la génération et les compteurs.
# Ce n'est pas encore la composition avec seuil de confiance (N3.2b) ni avec le
# pont/placement ; c'est N3.4a, la composition des briques déjà branchées.
set -u
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
PY=${PY:-/home/stephane/gpu-env/bin/python}
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-n3-composition-XXXXXX")
trap 'kill ${SRV:-} 2>/dev/null; wait ${SRV:-} 2>/dev/null; rm -rf "$T"' EXIT
[ -x "$D" ] || { echo "  ❌ $D absent"; exit 2; }
"$PY" -c "import torch" 2>/dev/null || { echo "  ❌ $PY n'a pas torch"; exit 2; }

echo "=== 1. deux modèles à 2 blocs, mêmes poids ==="
"$PY" - "$T" <<'PY' || exit 2
import sys, torch
sys.path.insert(0, ".")
from tools.native_model import NativeConfig, NativeModel, exporter_drvm
base = dict(vocab=256, d_model=32, n_blocks=2, n_heads=2, expert_hidden=16,
            n_experts=4, window=16, m
… [3958 caractères tronqués]
  ```


  ```
docs/pilotage/en-cours.md:30:- **Ce que font les autres** : A6.2 (le flux) ; N (le palier 1) ; R (J4).
docs/pilotage/en-cours.md:60:**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.
docs/pilotage/en-cours.md:96:| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
docs/pilotage/en-cours.md:108:**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4.
docs/pilotage/en-cours.md:121:- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Natif × Nipada** : quelle lecture est **exacte** ET **ordonnée** ? → **N6** la réunit (sac + ordre, exacts) ; N6.3a **fait** (lexique consolidé), N6.3b4 **négatif** ; la suite : le **palier 1**, la **porte propre**.
docs/pilotage/natif-plan.md:23:**Le critère du palier 1 est le premier vrai test** : le banc de génération
docs/pilotage/natif-plan.md:38:2. **Le modèle** : le palier 1 (100–150 M) sur la donnée nouvelle, avec **le banc
… [3958 caractères tronqués]
  ```


  ```
# Le plan de travail — plusieurs sessions sur une même machine

> **Ce que ce document est.** Le **pont** entre l'état ([`en-cours.md`](en-cours.md), ce qui se
> passe maintenant) et l'ordre ([`roadmap.md`](roadmap.md), ce qu'il faut faire et dans quel
> ordre) : **qui fait quoi, dans quel territoire, à quelle cadence, et comment on surveille les
> fichiers qui bougent**. Il ne remplace ni l'un ni l'autre : l'état reste la source du présent,
> la roadmap la source de l'ordre.
>
> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
> territoires, cadence, surveillance ; les mandats ont changé depuis. **Ne pas charger par défaut** — les
> sessions actives sont dans [`en-cours.md`](en-cours.md).
>
> **Machine** : une seule — 40 cœurs, 125 Go de RAM, 2 GPU de 16 Go, 2,0 To libres sur `Data13TB`, 34 Go sur
> `IA`. **Capacité** : voir [`chantiers.md`](chantiers.md) § 8 (4 sessions, 4 à 6 chantiers, 2 à 4 sous-agents).
>
> **Chargement** : pour l'histoire des mandats et des territoires, pas pour l'état du jour.

## 1. Où ce plan se situe

```
en-cours.md          ce qui se passe maintenant (état court, une section par session active)
plan-tra
… [3958 caractères tronqués]
  ```


  ```
# N2 — La production à fenêtre entraînée (512 / 1 024 / 2 048) et le compute qui va avec

> **Ligne de roadmap** : N2 (le modèle de production) · **Date** : 2026-11-03 · **Verdict** :
> à **octets ajoutés constants** (61,4 Mo, le budget de N2.ac), les trois fenêtres écrasent N2.ac
> et le run de 200 000 pas ; **1 024 est la meilleure au long** (2,7342 à 2 000 octets) et **512 la
> meilleure hors domaine** (anglais 7,05, wikitext2 7,90), **2 048 ne paie pas** (3 750 pas
> seulement). En poussant la fenêtre 1 024 à **30 000 pas (307 Mo)**, le modèle de production
> atteint **2,9121** en domaine à 128 octets (60 000 pas, 552 Mo), **2,5276** à 1 000, **2,4761** à
> 2 000, et il passe
> **sous 2,5 sur la validation du grand corpus** (2,3911 à 1 000, 2,3522 à 2 000) — une première
> pour un modèle natif, **obtenue par la fenêtre et non en rabotant la longueur**. Le même compute
> à fenêtre 128 (200 k pas, 205 Mo) donne 3,1591 à 128 et **8,2262** à 1 000 : la fenêtre n'est pas
> un raffinement, c'est la condition pour que le compute serve au-delà de 128 octets.

## La question

La fiche [`rapport-n2-fenetre`](rapport-n2-fenetre.md) a montré qu'à **octets ajoutés constants**
(61,4 Mo, le b
… [3958 caractères tronqués]
  ```


  ```
34364:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ngrep -rn \"N6.6f\\|porte propre\" docs/pilotage/natif-plan.md docs/theorie/trois-mondes.md reports/*.md 2>/dev/null | head -12\necho \"=== natif-plan ===\"; ls docs/pilotage/natif-plan.md 2>/dev/null && grep -n \"palier 1\\|0,29\\|port … [103 caractères tronqués]`
34372:reports/rapport-composition-sens.md:65:**moteur DRVM** qui exécute les blocs (N6.6f), mais c'est la chaîne complète **exécutée** et
34373:reports/rapport-composition-sens.md:78:   n'exécute pas les blocs `identite`/`flou` (N6.6f). La porte `porte-rsn
34379:⏵ La file suivante : **N6.6f — le moteur exécute les blocs de composition** ; je lis l'état de la composition
34755:**Reste dans la file** : palier 1 / porte propre (autre session), A6.2 le flux, N6.6f (le moteur exécute les blocs), les 11 livres D, et un serveur d'embeddings stable pour rouvrir le FR/DE.
35063:c4ecbdfef roadmap + en-cours — N6.3a/b sont faits (lexique consolidé, chef v14 négatif) : la suite est le palier 1, la porte propre et N6.6f
35071:8072aa637 roadmap + en-cours — N6.3a/b sont faits (lexique consolidé, chef v14 négatif) : la suite est le palier 1, la porte prop
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""drave_quotidien.py — LE CLI DU QUOTIDIEN : signer, vérifier, composer, chercher, parler, servir.

L'assemblage de l'existant (la phase 0 du plan d'usage, `docs/pilotage/utilisation.md`) : ce script
ne fait rien de neuf, il **relie** ce qui est mesuré — la RSN (le codec, les deux identités, les
12 refus), les trois mondes (la composition M→F→N), le lexique français consolidé (l'artefact,
0,86 Mo), la parité Rust, le chat, le serveur DRVM.

USAGE.
  python3 tools/drave_quotidien.py sign TEXTE.txt [--langue fr|en] [-o SORTIE.rsn.json]
  python3 tools/drave_quotidien.py verify FICHIER.rsn.json [--sans-rust]
  python3 tools/drave_quotidien.py compose TEXTE.txt [--json]
  python3 tools/drave_quotidien.py search DOSSIER "requête" [--top 5] [--langue fr|en]
  python3 tools/drave_quotidien.py index-livre            # l'index BM25 des 16 300 signés
  python3 tools/drave_quotidien.py search-livre "requête" [--top 5] [--json]
  python3 tools/drave_quotidien.py etat-biblio            # l'état du dossier vivant
  python3 tools/drave_quotidien.py serve-recherche [--port 8770]   # la bibliothèque par HTTP
  python3 tools/drave_quotidien.py chat-local ["question"] [--bibli
… [3956 caractères tronqués]
  ```


  ```
native-consignes.json
native-sft-eval.json
rapport-n4-dessin-b.md
rapport-n4-porte-execution.md
rapport-native-consignes.md
rapport-native-sft.md
---
=== reports/rapport-n4-dessin-b.md ===
# N4 — le chemin court entraîné (dessin B) : ÷1,2 à ÷1,9 selon la profondeur, et deux corrections de mesure

> Campagne : **cerveau** · expérience : dessin **B** de N4 (« les couches basses apprennent »), et
> vérification de la chaîne torch contre le moteur qui l'a rendue lisible.
> Question : (1) entraîner les **couches basses** (LoRA sur q/k/v/o) fait-il mieux lire leur état
> qu'un adaptateur de sortie posé sur des couches **gelées** — le dessin B vaut-il mieux que le
> dessin A ? (2) — questions nées en installant le banc — les chiffres publiés sur le morceau
> **m20** étaient-ils mesurés sur un morceau « jamais vu », et le repère « modèle complet »
> (14,2342) est-il comparable à un chiffre **par morceau** ?
> Verdict : **le dessin B paie, et d'autant plus qu'on sort tôt.** À profondeur 8, sur les deux
> morceaux réellement jamais vus et **deux graines** : `lora+adaptateur` rend **203,32 / 210,44**
> contre **268,13 / 249,79** pour l'adaptateur seul sur m32 (**÷1,19 à ÷1,32**) — et **rien**
… [3958 caractères tronqués]
  ```


  ```
docs/pilotage/chantiers.md:91:| **L — le bloc langue** (nouveau) | le CPU peut-il étiqueter la surface et le réseau ne traiter que le résidu ? | ✅ **contrat + bloc v0** : 9 niveaux, **398 langues à 0,9687**, **gold 432 réels + 160 synthétiques** (POS 0,7544 à 320 phrases, réel 0,7657, exact 0,194, tête 0,510), **attachement tête 1,0/0,966/0,932** ; **coréférence 116 liens, CV 0,847 ± 0,051** ; cascade **0,9415 / 0,7539 / 1,0** ; **pragmatique neuronale 130 : 1,0 / 1,0 / 0,9846 / 0,9769** — elle qualifie ; **gold 432 : acte 0,9954** ; **variance du sous-type : 0,9838** ; **tirages : 0,9838 ×3 (déterministe sur ces invites)** ; **attachement v2 : exact 0,9448, top-k strict 0,9724 (137 et 141 sur 145)** ; **cibles : 1863 segments, 1624 sans cible (87,2 %)** ; **cibles 500 : 294 GN / 206 GV** ; **relation GN → GV : 221/637** ; **rôles par position : 301/322, relation 0,8195 (522/637) surévaluée** ; **correctif `par` → agent (partiel)** ; **sans `par` : chunker 3/3, S ignore** ; **cible par proximité : exact ×13** ; **candidats verbes : top-k 0,4686** ; **échecs : 94 spans (48 REL/33 SUB/13 GP), 8 cibles** | **gold réel 452** ; **porte B13** (183/183) ; la cascade mesurée | D (corpus), 
… [3958 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md</path>
<type>file</type>
<content>
1: # Le format RSN v0 — le corps exact, l'annotation floue, deux identités
2: 
3: > **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
4: > blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
5: > (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
6: > du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
7: > **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
8: > [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
9: > [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
10: >
11: > **Statut** : **v0, proposition implémentée en sidecar.** Le moteur DRVM ne connaît pas encore les
12: > blocs `identite` et `flou` (§ 7) ; le codec, lui, existe et refuse ce qu'il ne comprend pas.
13: 
14: ## 1. Pourquoi un format, et pas une structure en mémoire
15: 
16: Une structure en mémoire ne se **rejoue** pas, ne se **refuse** 
… [3959 caractères tronqués]
  ```


  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index d002a42de..5ae099fd4 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -1,6 +1,6 @@
 # En ce moment
 
-**Mis à jour : 2026-12-14, 13 h 50 HNE (nuit close : Listes et Mémoire & pont **closes** ; A6.2 **clos** ; passe **96/98** ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 066 f. / 1 550 JSON**)**
+**Mis à jour : 2026-12-14, 17 h 36 HNE (A6.2 **clos** ; **N6.6f** : le moteur exécute les blocs `identite`/`flou`, 11/11 ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 067 f. / 1 551 JSON**)**
 
 > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
 >
@@ -18,35 +18,45 @@
 >
 > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
 
+### Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)*
+
+- **Id** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — [`plan.md`](../../journal/session
… [3958 caractères tronqués]
  ```


  ```
# N2.h1 — Le corpus propre : la validation n'était pas tenue à l'écart, et la porte honnête vaut 3,09

> **Ligne de roadmap** : N2 · **Date** : 2026-11-01 · **Verdict** : le corpus de N2 se recopiait
> (**32,8 %** des fenêtres de validation étaient verbatim dans l'entraînement) ; dédupliqué, il
> perd **22,2 %** de son texte et la contamination tombe à **zéro**. La chaîne refaite vaut
> **3,0904** en domaine — pas 2,85 — et **16,70** sur de la littérature jamais vue : la
> porte < 2,5 est **redéfinie**, et elle est à **0,59**.

## La question

N2.d a montré que la PPL de N2 se mesurait sur un jeu où un tiers des fenêtres étaient
mémorisables (2,5862 sur les fenêtres contaminées contre 2,9795 sur les propres). La question
n'est plus « quel levier fait baisser la PPL » mais « **quel chiffre dit la vérité** ». Ce travail
construit le mètre, refait la chaîne dessus, et mesure ce que le mètre change.

## Le corpus propre — la méthode

`tools/corpus_propre.py` retire les passages répétés par **shingles de 96 octets** (hachage
roulant de Rabin-Karp, première occurrence gardée, runs ≥ 64 octets joints par `\n`), puis découpe
le texte nettoyé en **chunks contigus de 8 192 octets** dont un s
… [3958 caractères tronqués]
  ```


  ```
Un mètre qui ne baisse pas sous cette entrée ne mesure pas l'ordre : c'est le contrôle
    négatif. On vérifie que c'est bien une permutation (histogramme identique) avant de mesurer.
    """
    d = tmp / "permute"
    d.mkdir()
    src = (RACINE / CORPUS / "val.txt").read_bytes()
    b = bytearray(src)
    if os.environ.get("N2_PERMUTATION") == "identite":   # auto-test du contrôle, jamais en passe
        pass
    else:
        random.Random(PERM_GRAINE).shuffle(b)
    assert sorted(b) == sorted(src), "la permutation a changé le multiensemble des octets"
    assert len(b) == len(src)
    (d / "val.txt").write_bytes(bytes(b))
    (d / "val.canal").write_bytes((RACINE / CORPUS / "val.canal").read_bytes())
    return d


def main() -> None:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("point", nargs="?", default=REF_PT)
    ap.add_argument("--mode", choices=("non-regression", "chantier", "mesure"),
                    default="non-regression")
    ap.add_argument("--json", default=None)
    ap.add_argument("--longueur", type=int, default=1024)
    ap.add_argument("--seuil", type=float, default=SEUIL_CHANTIER)
    ap.add_argument("--non-regression", type=floa
… [3954 caractères tronqués]
  ```


  ```
10:MOTEUR. `tools/drvm_infere.py` (numpy seul) : on réutilise `charger` et `logits`
40:from tools.drvm_infere import charger, logits  # noqa: E402
69:def charger_vocab_50k(cache: pathlib.Path) -> set[str]:
83:def charger_vocab_v14() -> set[str]:
157:            vocab_50k: set[str], analyseur) -> dict:
179:    gram = mesurer_gram(complet, analyseur)
260:def run_modele(nom: str, spec: dict, vocab_v14, vocab_50k, analyseur,
264:    t, cfg, impls = charger(spec["drvm"])
280:            m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
321:    vocab_50k = charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
322:    vocab_v14 = charger_vocab_v14()
323:    analyseur = bl.Heuristique()
341:        sortie["modeles"][nom] = run_modele(nom, MODELES[nom], vocab_v14, vocab_50k, analyseur)
344:        t, cfg, impls = charger(MODELES["palier1_73m"]["drvm"])
351:                m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
378:            m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
def run_modele(nom: str, spec: dict, vocab_v14, vocab_50k, analyseur,
               regimes=("greedy", "top40_0.5")) -> dict:
    print(f"[{nom}] charg
… [3958 caractères tronqués]
  ```


  ```
docs/archive/roadmap-chronique-2026-11-16.md:132:**Prochaine mesure** : **B13 — trancher `g017`**, T132/T133 et le
docs/pilotage/chantiers.md:93:| **B13 — le moteur de pensée** | penser est-il une recherche tracée sur des états pluriels ? | ✅ state store v0 + AC-3/alpha-bêta + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes** + **nécessaire** + **labyrinthe** + **porte** + **apprise** + **courbe** + **seule** + **stochastique** + **sto seule** + **ferme** + **minute** + **minute apprise** + **minute seule** + **minute entraînée** + **shaping** + **réseau** + **MLP** + **professeur** + **sans None** + **correction** + **audit** + **ouverte** + **graines** + **mobile** + **mobile graines** + **bruit** + **bouge** + **bouge graines** + **période** + **phase** + **phase graines** + **aléatoire** + **hasard** + **partielle** + **croyance** + **curiosité** + **observatrice** + **bruitée** + **votante** + **trois looks** + **bayésien** + **bayésien 2** + **vraisemblance** + **dérive** + **adaptative** + **glisse** + **rupture** + **alternance** + **chaotique** + **fréquent** + **rapide** + **limite** + **hasard 2** + **intra** + **asym** + **rare** + **très rare** + **ult
… [3958 caractères tronqués]
  ```


  ```
5:> la fenêtre remisée tombe **11:30 → 19:30** — c'est-à-dire **l'après-midi de travail** ; la
6:> fenêtre pleine couvre **19:30 → 11:30** (la nuit et le matin).
8:> **Quatre usages, quatre coûts.** L'**agent local** (`llama.cpp` sur un GPU dédié) ne paie pas de
9:> tokens : il consomme le GPU et le kWh — c'est le mode de la nuit. L'**agent DSH**
16:> **La règle.** Le **travail API lourd** va dans la fenêtre remisée ; la fenêtre pleine garde
17:> **le local** (GPU, tests, docs, agent local) **et l'agent DSH au minimum** (scripts, décisions
22:> | **agent local** | `llama.cpp`, GPU0 | **kWh** | les deux, priorité basse |
23:> | **agent DSH** | `deepseek-flash` | tokens | remisée de préférence |
24:> | **professeur** | `tools/llm/` | tokens | remisée |
25:| **Copilot** | BYOK DeepSeek | tokens | remisée |
31:| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les sorties |
32:| **pleine** | **19:30 → 11:30** | 08:30 → 00:30 | plein | **le local** : GPU/CPU, **agent local**, bancs, tests, docs ; l'agent DSH au minimum |
36:le dimanche, la fenêtre remisée couvre **toute la jou
… [3958 caractères tronqués]
  ```


  ```
# En ce moment

**Mis à jour : 2026-12-14, 18 h 02 HNE (A6.2 **clos** ; **N6.6f** 11/11 ; **critère v2** : q28 refusé d'une règle ; **N4.9** : 35/40 tenus ; matériel : **3/4 JTAG** (`1-3.2` câble), **3 cartes saines** (`1-3.1`, `1-3.3`, `1-3.4` en 0xA5A501E6), **0/2 liens** ; NIC x8, 2 ports 40G ; **1 069 f. / 1 554 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
---
74:**Palier 1 (01/12).** Le 73,4 M **bat le 34 M** (V14 0,715/0,539 contre 0,188/0,067) mais **0/3 de cohérence** ; la **porte propre** est **2,7856** ; le corpus « vérifié » est **faux 3/11** ; **13 paires** de livres.
110:| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N6.6f fait** (11/11 ; reste `rsn`, Rust, v14) ; **critère v2** mesuré (q28 refusé d'une règle) ; **le palier 1** ; la porte propre (0,29) ; **N4.9** : 35/40 tenus (préfixe), **arrêt non appris** |
121:**N** : un run `--compteur-suite` ; la porte propre (0,29) ; N4 ; N6.6f **fait** (reste section `rsn`, moteur Rust, chef `v14`).
134:- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2
… [3958 caractères tronqués]
  ```


  ```
bash-29 [bash] completed — grep -rn "N6.6f" . --include="*.md" --include="*.py" --include="*.rs" --include="*.sh" 2>/dev/null | head -20; echo "---"; sed -n '1,160p' reports/rapport-banc-trois-mondes.md
bash-109 [bash] completed — git add docs/implantation/format-rsn.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/theorie/trois-mondes.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md reports/INDEX.md reports/README.md reports/rapport-rsn-blocs.md reports/rsn-blocs.json tools/compose_sens.py tools/drvm_infere.py tools/porte-rsn.sh tools/rsn_atomes.py tools/rsn_blocs.py && git diff --cached --stat | tail -20 && git commit -m "N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas" 2>&1 | tail -15
bash-139 [bash] completed — date '+%F %T %Z'; python3 - <<'PY'
from pathlib import Path
p=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')
t=p.read_text()
import re, datetime
t=re.sub(r"- \*\*Heartbeat\*\* : .*", "- **Heartbeat** : 2026-12-14 17:50 EST", t)
t=t.replace("- **Prochaine action** : N6.6f — implémenter les blocs `identite`/`flou` dans le moteur, la porte 
… [3959 caractères tronqués]
  ```


  ```
# N6.6f suite — section `rsn` du manifeste DRVM et blocs `identite`/`flou` exécutés par le moteur Rust

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-15
> **Verdict** : ✅ **la section `rsn` du manifeste est LUE et VALIDÉE par les deux lecteurs
> (Python et Rust), et le moteur Rust EXÉCUTE les blocs `identite` et `flou` sur une entrée
> structurée — document canonique identique octet pour octet à `tools/rsn_blocs.py`.** Sur 3
> articles de la DUDH anglaise, les sorties Rust et Python sont **égales octet pour octet**
> (`1 125`, `1 720`, `866` octets canoniques ; hashes `4cfe5c19…`, `47651c6e…`, `c3b41454…`),
> la trace `{blocs, hash, produit}` est **égale** après parsing (hash et produit inclus), le
> document est valide et son identité est celle du codec de référence
> (`reports/format-rsn.json`). **16/16 contrôles**, dont les refus nommés (clé inconnue,
> `kind` inconnu, `schema`/`version` faux, `id` dupliqué, entrée malformée) **des deux côtés**.
> La porte [`../tools/porte-rsn.sh`](../tools/porte-rsn.sh) passe de **8 à 11 cas**, ses anciens
> cas intacts ; `cargo test --release` : **167 tests verts** ; les portes `porte-drvm-listes`,
> `porte-n3-cour
… [3958 caractères tronqués]
  ```


  ```
diff --git a/drave-core/src/drvm.rs b/drave-core/src/drvm.rs
index a42f7f37f..e7c056435 100644
--- a/drave-core/src/drvm.rs
+++ b/drave-core/src/drvm.rs
@@ -56,7 +56,12 @@ impl Json {
 /// un manifeste à moitié compris qui s'exécute est un manifeste qui ment. Avant
 /// le 17/11, le lecteur DÉCLARAIT `routes`, `regions`, `heads`, `thought`,
 /// `bridge` dans son en-tête et les IGNORAIT en silence.
-const CLES_RACINE: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
+const CLES_RACINE: &[&str] = &[
+    "format", "version", "model", "graph", "tensors", "execution", "rsn",
+];
+/// Sections toujours requises. `rsn` est OPTIONNELLE : un manifeste sans section
+/// `rsn` reste valide comme avant ; une section `rsn` présente est lue et validée.
+const SECTIONS_REQUISES: &[&str] = &["format", "version", "model", "graph", "tensors", "execution"];
 const CLES_GRAPHE: &[&str] = &["blocks", "regions", "routes", "heads", "thought", "bridge"];
 const CLES_BLOC: &[&str] = &["id", "kind", "inputs", "outputs", "impl", "contrat"];
 const CLES_EXECUTION: &[&str] = &["activation", "placement", "cache", "replay", "import"];
@@ -65,6 +70,10 @@ const CLES_REGION: &[&str] = &
… [3958 caractères tronqués]
  ```


  ```
**Mesurée** — les portes qui mesurent une PPL sont épinglées :

| porte | référence épinglée |
|---|---|
| [`porte-flux`](../../../tools/porte-flux.sh) | **61,9920 / 60,8135** (modes dense et lot) |
| [`porte-pont`](../../../tools/porte-pont.sh) | **113,0068 / 111,9225** ; falaise **+2,81 % / +25,35 %** |
| [`porte-topologie`](../../../tools/porte-topologie.sh) | **17,4702 / 30,4363 / 42,5477** |

**Ce qu'elle a immédiatement attrapé** : A8.3, le passage de `DRAVE_PERTE_MAX` par défaut,
déplace ces références de **−5,9 % à +19,5 %** ([fiche](../../../reports/rapport-a83-defaut.md)).
La condition n'était pas une formalité : elle bloque un défaut qui aurait changé les chiffres
du moteur en silence.
--- roadmap A/A8/D/N6 ---
| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
---
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consomm
… [3957 caractères tronqués]
  ```


  ```
docs/pilotage/roadmap.md:151:| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées ; **A8.3e** : le lot est aligné sur le jeton (**0,00 %**, 61,9920 unique, 47,3769 Q4_0) | **A8.3e fait** ; décider le défaut avec références unifiées ou garder opt-in |
--- roadmap diff ---
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index 8a34e056a..d78996cfc 100644
--- a/docs/pilotage/roadmap.md
+++ b/docs/pilotage/roadmap.md
@@ -49,11 +49,11 @@ dans [`reports/README.md`](../../reports/README.md).
 |---|---|---|---|
 | **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/je
… [3956 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-490", "timeout_ms": 180000, "wait": true}`

  ```
create mode 100644 reports/rapport-a83e-lot.md
 create mode 100644 reports/rapport-livres-traductions-restantes.md
 create mode 100644 reports/rapport-rsn-manifeste-rust.md
 create mode 100644 reports/rsn-manifeste-rust.json
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Lancement de la passe complète des portes (journée 15/12) avec heartbeat maintenu

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; cat > /tmp/refresh_hb.py <<'PY'\nfrom pathlib import Path\nimport re, datetime\np=Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')\nt=p.read_text()\nnow=datetime.date … [543 caractères tronqués]`

  ```
started background job bash-491
  ```

### 🤖 Assistant

⏵ Suivi de la passe complète des portes

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
1975096
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; ls work/portes/jour-1215/ | wc -l; tail -5 work/portes/jour-1215/registre.txt 2>/dev/null; echo \"---\"; tail -5 /tmp/passe-1215.log", "description": "Check full gate pass progress"}`

  ```
2026-12-15 11:37:01
21
porte-cerveau 0 9
porte-chrono-couches 0 10
porte-cic 0 11
porte-coalescence 0 0
porte-codec-listes 0 1
---
  porte-cerveau          ✅                           9 s    ✅ porte tenue (quatre facultés composent, chacune reste active, le tout est déterministe)
  porte-chrono-couches   ✅                          10 s  ✅ porte-chrono-couches : 24 couches, PPL intacte, somme sous la passe, postes additifs au lot
  porte-cic              ✅                          11 s  ✅ porte CIC verte : 42/42 verdicts, empreintes, de Bruijn, sha256 2e implémentation,
  porte-coalescence      ✅                           0 s  ✅ porte coalescence verte : identité, somme, annulation, joint exact, consolidation
  porte-codec-listes     ✅                           1 s    ✅ porte-codec-listes : verte
  ```

### 🤖 Assistant

⏵ Vérification (lecture seule) des lignes L/B13 pendant la passe des portes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; grep -rn \"signature V14\\|21 langues\\|pragmatique neuronale\\|gold de pensée\\|gold B13\" docs/pilotage/roadmap.md reports/rapport-pensee-pragmatique-neuronale.md reports/rapport-genealogie-deux-faces.md reports/rapport-gold-reel-50. … [343 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:51:| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5** bloquée (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; le **décodeur** est levé (32,5 ; JW 26,7) mais le `z` ne porte que 1,5–2,6 points ; **B13** : **183/183 portes** (T0–T178 ; T132/T133 2/5), gold neuronal POS **0,9415**, cascade **0,6130/0,7574/1,0**, gold réel 432 **0,9065/0,4598/0,5633/0,9954** ([en-cours](en-cours.md)) | **B13** : le **gold B13** et la politique DRVM/native ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or de rôles) |
docs/pilotage/roadmap.md:55:| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309/0,8226/0,8784**, fusion réparée **0,9954** ; **UDHR 418/438** ; **J3.2** Panini 5/21 langues, Glottolog 21/21 ; **J7.1** famille 66,1 %, sœurs 0,619 vs 0,0445 ([fiche](../../reports/rapport-retrieval-familles.md)) | la **pragmatique neuronale** ; le **refus r353** ; la **signature V14** des 21 langues |
docs/pilotage/roadmap.md:74:3
… [7425 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi de la passe complète (état intermédiaire)

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt 2>/dev/null; grep -v \" 0 \" work/portes/jour-1215/registre.txt 2>/dev/null | head; tail -3 work/portes/jour-1215/registre.txt; echo \"---\"; ps -eo pid,etime,cmd | grep porte- | grep -v grep | head -3", "description": "Check gate  … [35 caractères tronqués]`

  ```
2026-12-15 11:37:18
19 work/portes/jour-1215/registre.txt
porte-cic 0 11
porte-coalescence 0 0
porte-codec-listes 0 1
---
2022072       00:47 timeout 1800 bash tools/porte-consolidation.sh
2022073       00:47 bash tools/porte-consolidation.sh
2022819       00:01 bash tools/porte-consolidation.sh
  ```

### 🤖 Assistant

⏵ Attente (10 min) de la passe des portes

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$3 != \"0\" {print}' work/portes/jour-1215/registre.txt 2>/dev/null | head; tail -3 work/portes/jour-1215/registre.txt", "description": "Check gate pass progress after 10 min"}`

  ```
2026-12-15 11:47:24
32 work/portes/jour-1215/registre.txt
porte-adaptateur-sortie 0 68
porte-audit-drapeaux 0 169
porte-banc-performance 0 14
porte-bloc-code 0 16
porte-bloc-linguistique 0 20
porte-bloc-tableaux 0 2
porte-budget 0 45
porte-bus 0 82
porte-bus-socket 0 100
porte-c4-retard 0 29
porte-etat 0 0
porte-flux 0 22
porte-fusion 0 8
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass failures at ~11:57"}`

  ```
2026-12-15 11:57:31
33 work/portes/jour-1215/registre.txt
porte-fusion 0 8
porte-gain 0 208
  ```

- **bash** `{"command": "ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -2; date '+%F %T'", "description": "See current long gate running"}`

  ```
2136414       07:14 timeout 1800 bash tools/porte-greffe.sh
2136415       07:14 bash tools/porte-greffe.sh
2026-12-15 11:57:34
  ```

### 🤖 Assistant

⏵ Attente (10 min) des portes longues

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:07:39
35 work/portes/jour-1215/registre.txt
2144350       04:45 timeout 1800 bash tools/porte-homeostasie.sh
porte-greffe 0 645
porte-harnais-invariants 0 109
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:17:45
37 work/portes/jour-1215/registre.txt
2233351       05:54 timeout 1800 bash tools/porte-indice.sh
porte-homeostasie 0 512
porte-horloge 0 25
  ```

### 🤖 Assistant

⏵ Attente (10 min) — porte-indice en cours

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -3 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:27:51
39 work/portes/jour-1215/registre.txt
porte-indice 1 850
2294807       00:05 timeout 1800 bash tools/porte-jumeaux.sh
porte-horloge 0 25
porte-indice 1 850
porte-jeux 0 104
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:37:56
73 work/portes/jour-1215/registre.txt
porte-indice 1 850
porte-melange 1 103
2321183       03:26 timeout 1800 bash tools/porte-ocr-scans.sh
porte-occupation-elagage 0 58
porte-occupation-moteur 0 53
  ```

### 🤖 Assistant

⏵ Attente (10 min) — portes OCR/scan en cours

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:48:01
77 work/portes/jour-1215/registre.txt
porte-indice 1 850
porte-melange 1 103
2332586       04:49 timeout 1800 bash tools/porte-poids-creux.sh
porte-pannes 0 46
porte-peripherie 0 13
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 12:58:07
81 work/portes/jour-1215/registre.txt
porte-indice 1 850
porte-melange 1 103
2371211       02:33 timeout 1800 bash tools/porte-profondeur-routee.sh
porte-prechargement 0 171
porte-produit 0 165
  ```

### 🤖 Assistant

⏵ Attente (10 min)

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -2 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 13:08:12
85 work/portes/jour-1215/registre.txt
porte-indice 1 850
porte-melange 1 103
2468114       02:11 timeout 1800 bash tools/porte-reflexe.sh
porte-r13-bpe 0 51
porte-recurrence 0 13
  ```

### 🤖 Assistant

⏵ Attente (10 min) — dernières portes

- **job_output** `{"job_id": "bash-491", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "date '+%F %T'; wc -l work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ && $2 != 0 {print}' work/portes/jour-1215/registre.txt; ps -eo pid,etime,cmd | grep \"bash tools/porte-\" | grep -v grep | head -1; tail -3 work/portes/jour-1215/registre.txt", "description": "Check gate pass p … [19 caractères tronqués]`

  ```
2026-12-15 13:18:19
97 work/portes/jour-1215/registre.txt
porte-indice 1 850
porte-melange 1 103
porte-tableaux 1 8
2530414       04:42 timeout 1800 bash tools/porte-vision.sh
porte-tokenizer-kimi 0 6
porte-topologie 0 104
porte-trace 0 26
  ```

### 🤖 Assistant

⏵ Fin de la passe (porte-vision) et diagnostic de porte-tableaux rouge

- **job_output** `{"job_id": "bash-491", "timeout_ms": 480000, "wait": true}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Bilan de la passe complète et diagnostic de porte-tableaux

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; kill $(cat /tmp/hb.pid) 2>/dev/null; pkill -f refresh_hb.py 2>/dev/null; date '+%F %T'; tail -15 /tmp/passe-1215.log; echo \"--- registre ---\"; awk '$1 ~ /^porte-/ {n++; if ($2==0) v++; else r++} END {print n\" portes, \"v\" vertes, \ … [292 caractères tronqués]`

  ```
(no output)
[killed by signal: SIGTERM]
  ```

### 🤖 Assistant

⏵ Bilan de la passe (sans tuer la commande)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; date '+%F %T'; tail -18 /tmp/passe-1215.log; echo \"--- registre ---\"; awk '$1 ~ /^porte-/ {n++; if ($2==0) v++; else r++} END {print n\" portes, \"v\" vertes, \"r\" rouges\"}' work/portes/jour-1215/registre.txt; awk '$1 ~ /^porte-/ & … [305 caractères tronqués]`

  ```
2026-12-15 13:23:43
      ✅ indice interne : écho (64/64) — la mesure ne prouve RIEN, et c'est pourquoi la porte exige un indice extérieur
      ❌ l'indice extérieur tombe à 482 jetons de l'aiguille et l'indice TÉMOIN (même invite, question qui ne la désigne pas) à 459 : l'écart est nul ou négatif, donc rien n'est établi sur ce texte (hasard 370 / témoin 370)
  --- porte-melange ---
    === 1. prélever l'état FINAL depuis l'INFÉRENCE (même numérotation) ===
        capture d'état    : position(s) [1470] (depuis la fin d'une invite de 1471 jetons) écrite(s) dans /tmp/tmp.pJ2eMtS8DK/etatA
        capture d'état    : position(s) [1470] (depuis la fin d'une invite de 1471 jetons) écrite(s) dans /tmp/tmp.pJ2eMtS8DK/etatB
    === 2. CALIBRATION : quelle position porte vraiment le contenu ? ===
      ❌ l'état de A ne rend pas le code de A dans une
         invite qui n'en contient aucun : le mélange ne pourrait rien dire
  --- porte-tableaux ---
         reports/rapport-livres-traductions-restantes.md:234 — en-tête 6 cellules ≠ séparateur 7
         reports/rapport-livres-traductions-restantes.md:236 — 6 cellules ≠ 7 attendues
         reports/rapport-livres-traductions-restantes.md:237 —
… [960 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du tableau de la fiche A8/D (porte-tableaux)

- **bash** `{"command": "sed -n '222,248p' reports/rapport-livres-traductions-restantes.md", "description": "Inspect malformed table in D report"}`

  ```
Explained*, anglais) reste en place tant que le propriétaire ne le remplace pas.

**Falsification** : la fiche serait réfutée si un candidat était détecté dans une autre
langue que `de`, si un contrôle négatif ne détectait pas la mauvaise langue/autre œuvre,
si le sha256 ne correspondait pas aux octets écrits, ou si le texte Kafka s'écartait
nettement de PG 22367.

## 7. Ce qu'il reste à intégrer dans `data/` par le propriétaire

Cibles naturelles dans le corpus « vérifié » Panini (remplacer les faux fichiers) ; les
fichiers candidats sont prêts, avec leurs empreintes :

| candidat (Qtrinet) | cible propriétaire | remplace | octets | mots | sha256 |
|---|---|---|---:|---:|---:|---|
| `work/livres_paralleles/candidats/metamorphosis_de.txt` | `Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis_de.txt` | faux *Library Work with Children* (809 302 o) | 123 737 | 19 158 | `739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b` |
| `work/livres_paralleles/candidats/pride_prejudice_de.txt` | `Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_de.txt` | faux anglais PG 42671 (705 378 o) | 662 639 | 98 951 | `91694e206cbe9a654b3ce5c04
… [964 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de porte-tableaux (séparateur du tableau D) et relevé des heures de passe

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-livres-traductions-restantes.md'); t=p.read_text()\nold=\"|---|---|---|---|---|---|---|\"\nnew=\"|---|---|---|---|---|---|\"\nassert old in t; t=t.replace(old,new,1)\n … [408 caractères tronqués]`

  ```
reports/rapport-livres-traductions-restantes.md:237 — 6 cellules ≠ 7 attendues
     reports/rapport-livres-traductions-restantes.md:238 — 6 cellules ≠ 7 attendues
     reports/rapport-livres-traductions-restantes.md:239 — 6 cellules ≠ 7 attendues
  2323 fichier(s) examiné(s)
tableaux code=1
--- heures ---
2026-12-15_11:26
2026-12-15_13:23
=== PASSE COMPLÈTE DES PORTES (98 portes, borne 1800 s) ===
    journaux : work/portes/jour-1215
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
AssertionError
  ```

### 🤖 Assistant

⏵ Inspection exacte de la ligne séparatrice du tableau D

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\nlines=Path('reports/rapport-livres-traductions-restantes.md').read_text().splitlines()\nfor i in range(231,241):\n    print(i+1, repr(lines[i]))\nPY", "description": "Print exact table lines  … [13 caractères tronqués]`

  ```
232 'fichiers candidats sont prêts, avec leurs empreintes :'
233 ''
234 '| candidat (Qtrinet) | cible propriétaire | remplace | octets | mots | sha256 |'
235 '|---|---|---|---:|---:|---:|---|'
236 '| `work/livres_paralleles/candidats/metamorphosis_de.txt` | `Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis_de.txt` | faux *Library Work with Children* (809 302 o) | 123 737 | 19 158 | `739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b` |'
237 '| `work/livres_paralleles/candidats/pride_prejudice_de.txt` | `Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_de.txt` | faux anglais PG 42671 (705 378 o) | 662 639 | 98 951 | `91694e206cbe9a654b3ce5c04237fc8b0c86f62633da19f65b231b0729a57251` |'
238 '| `work/livres_paralleles/candidats/frankenstein_de.txt` | `Panini/data/gutenberg_multilingual_verified/frankenstein/frankenstein_de.txt` (à créer ; actuellement seul `frankenstein_en.txt` est dans `verified`, le faux est dans `multilingual_corpus`) | faux *Bessie and Her Friends* (340 534 o) | 425 659 | 66 481 | `b3810026bea7b55acd31a5c780d6a7b5b33380bfca859899283787c0c4cb702d` |'
239 '| — | `Panini/data/gutenberg_multilingual_verifi
… [232 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-livres-traductions-restantes.md'); t=p.read_text()\nold=\"|---|---|---|---:|---:|---:|---|\"\nnew=\"|---|---|---|---:|---:|---:|\"\nassert old in t; t=t.replace(old,ne … [183 caractères tronqués]`

  ```
✅ 2323 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6245 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-15)
tableaux code=0
  ```

### 🤖 Assistant

⏵ Mise à jour des références de passe et nettoyage des prochaines actions L/B13

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; sed -n '70,80p' docs/pilotage/roadmap.md; sed -n '158,164p' docs/pilotage/roadmap.md; grep -n \"^\\*\\*B\\*\\*\\|^\\*\\*L\\*\\*\" docs/pilotage/en-cours.md", "description": "Inspect roadmap lines to clean L/B13 stale next actions"}`

  ```
1. **A — A6.2 : clos pour le matériel actuel** — le flux (**16,6 Mo**), le **chronomètre par couche**, le **compteur d'octets** (**1,097 Go/jeton**), les **frontières** (**3 584 o/jeton**) et la **trace v3** (**2,12 %**, +0,12 % de PPL) sont mesurés ; reste le **HC** (négatif nommé : pas de V4.1 local) ; **A5.4** :
   M0/M1 faits, **NIC installée (10/12, x8, 2 × 40G)** ; **G3 (PHY 40G)** puis le ring. **Listes** : clos — le pas décide, le format vit par le bus.
2. **N — le palier 1** : le **banc est mesuré** (0,715/0,539 contre 0,188/0,067 ; **critère non atteint**) ; la **porte propre** est **outillée** ; le 142 M q28.
3. **B — B13** : le **gold B13** et la **politique DRVM/native** ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or
   de rôles).
4. **R — J4** : l'**or de rôles** (second annotateur 0,71, adjudication) ; **Panini** si les 26 signatures arrivent ;
   R2/R3 attendent N5/N4.
5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; la **pragmatique neuronale** et
   r353 ; les **livres parallèles** (5 paires ; 4 traductions à corriger).
6. **Bloqués, nommés** : A3.4 (Colab), A5.4 (PHY 40G), B1.5 (corpus), **B10.3** (encodeur),
## Programme B — L'inte
… [467 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour références de passe, roadmap L/B13 et commit/push final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/references-non-regression.md'); t=p.read_text()\nanchor=\"> **Passe finale du 14/12 (nuit, 2 h 50 → 4 h 46) :**\"\nnew=\"\"\"> **Passe du 15/12 (jour, 11 h 26 → 13 h 23) … [5565 caractères tronqués]`

  ```
revue de documentation · 1076 fiche(s) · 1561 JSON · 138 doc(s) · 98 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  en-cours · 1977 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ✅ 6245 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-15)
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
tools/verifier_liens.py: line 67: unexpected EOF while looking for matching ``'
  journal · 73 jour(s) · 303 session(s) · 3749 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ```

### 🤖 Assistant

⏵ Commit de la passe complète et des mises à jour, puis push

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md'); t=p.read_text()\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : .*\", \"- **Heartbeat** : 2026-12-15 13:25 EST\", t) … [848 caractères tronqués]`
