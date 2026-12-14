# Session DSH — relecture

- identifiant : `c6ec667f-0ebb-46fc-bd50-1cc931237ffc`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-13 21:40:11
- agent : standard


## Tour 1

### 👤 Utilisateur

complète les sessions compâtible avec le régime de nuit. ne t'arrête pas jusqu'à 8h, travaille localement autant que possible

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

⏵ Lecture de l'état courant et recherche des sessions de nuit

- **bash** `{"command": "date && echo \"---\" && pwd && git status --short | head -50", "description": "Show date, time, and git status"}`

  ```
dim 13 déc 2026 21:41:09 EST
---
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
 M AGENTS.md
 M docs/methode/panini-nipada.md
 M journal/README.md
 M journal/sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md
 M journal/sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/docwatch
 m tools/structures
  ```

- **bash** `{"command": "ls && echo \"---\" && ls docs/pilotage/ 2>/dev/null", "description": "List root and pilotage directory"}`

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
  ```

- **bash** `{"command": "grep -ril \"nuit\" docs/pilotage/ docs/methode/ | head -30", "description": "Find docs mentioning night"}`

  ```
docs/pilotage/manques.md
docs/pilotage/backlog/R03-banc-lecture-rapide.md
docs/pilotage/backlog/R44-encodeur-visuel.md
docs/pilotage/chantiers.md
docs/pilotage/plan-travail.md
docs/pilotage/semaine-autonome.md
docs/pilotage/natif-plan.md
docs/pilotage/plans-tarif.md
docs/pilotage/references-non-regression.md
docs/pilotage/utilisation.md
docs/pilotage/en-cours.md
docs/methode/rangement.md
docs/methode/ressources.md
docs/methode/continuite.md
  ```

- **bash** `{"command": "ls journal/sessions/ 2>/dev/null | head -40; echo \"---\"; wc -l docs/pilotage/en-cours.md docs/pilotage/roadmap.md", "description": "List journal sessions and doc sizes"}`

  ```
00221850-90de-4287-90ee-324a35e504cd
0057eac2-1cb9-42bc-8450-d668f60ead8e
04ed1834-b0f8-42a1-aa21-75a75c19647e
0733c5bb-f90b-4f58-9241-3364fa32e46c
082fe8ca-3e1e-4454-b91b-12586843e880
0b0a6a0d-05f5-4308-800c-4792ddb9cbf2
0b2c86eb-7a8d-4eed-a3dd-fb165f1a8630
0b69f616-5c75-4c34-b97a-ae05564812af
0c631fa9-58cb-4d77-a7e0-fc77e5b3f93f
0f3b6070-57ce-4642-b9ec-3b3956f75978
11b2d312-9a7e-4a4e-814f-ed0384ed9d4d
12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6
13446299-79d8-497c-ba83-673c176a4637
14114f3d-ae0d-416e-ad8e-4d4eaa04c36c
1555bdd3-27e9-4779-b1e7-716e32399c11
15d4e6f4-b2ba-44c7-8c0e-03c141280f9b
15fd322f-7e9e-48c0-a970-f36335eb622a
163d631a-6528-4324-b7b3-6487d24feeb5
174fd5ef-1163-4983-85b5-9101752ad711
17ad3e92-53c8-42c1-a25b-38135a12adb7
1820cf6b-c8a4-411c-894c-31195b9ff7a8
18b8879c-f211-43b8-9908-cf65e509b21d
18c3f6d0-5bb1-45bb-9f94-ab0e7812218d
18df3d65-841b-40d9-94c4-756334f516a9
1966e052-ebc6-4f4b-b7f9-6d1c6cb4b445
1b0cf09a-a77a-443d-82e2-68a5d6cacdf0
1e7ef596-93e6-45f1-b7f2-2940044b6e3a
1f9394fb-6435-4928-9a03-2b258e5a28c5
1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7
206a4022-ab3c-497d-a5fa-0194931c7fa0
21961e36-5f63-404d-ad2b-b3a08f3fa7c1
22bcae27-254b-47b2-acda-87467dab060c
22e518ee-81b8-40
… [358 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-13, 0 h 20 HNE (matériel : **MAC/PCS 40G construit** — 18 366 cellules, **trois bitstreams**, **4/4** cartes programmées, **0/2 liens** ; NIC x8, 2 ports 40G ; 1 013 f. / 1 497 JSON)**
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
17: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pa
… [12697 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"nuit\" docs/pilotage/semaine-autonome.md docs/pilotage/plans-tarif.md docs/pilotage/plan-travail.md docs/pilotage/chantiers.md docs/methode/continuite.md docs/methode/ressources.md | head -60", "description": "Grep night mentions in pilotage docs"}`

  ```
docs/pilotage/semaine-autonome.md:290:**Ce que la nuit a appris** : l'intégration Panini est **bornée** — les atomes sont un gradient de
docs/pilotage/plans-tarif.md:6:> fenêtre pleine couvre **19:30 → 11:30** (la nuit et le matin).
docs/pilotage/plans-tarif.md:9:> tokens : il consomme le GPU et le kWh — c'est le mode de la nuit. L'**agent DSH**
docs/pilotage/plans-tarif.md:18:> courtes) ; deux files par chantier, et **la nuit n'est jamais « zéro API » par convention**.
docs/pilotage/plans-tarif.md:59:| **11:30 → 19:30** (remisée) | **penser et écrire** : le plan de la nuit, les scripts, les commandes exactes, les résultats attendus, le contrôle négatif, le budget, l'heure d'arrêt ; les lots API (tagger, distillation) | des tokens, **moitié prix** |
docs/pilotage/plans-tarif.md:61:| **11:30** (remisée) | **lire et décider** : les résultats de la nuit sont analysés au début de la remisée, pas à 08:00 | des tokens, moitié prix |
docs/pilotage/plans-tarif.md:63:**La préparation est le contrat de la nuit.** Avant 19:30, il faut :
docs/pilotage/plans-tarif.md:69:5. le **budget** de la nuit (`python3 tools/cout_api.py --seuil-nuit`) ;
docs/pilotage/plans-tarif.md:72:**Sans cette préparat
… [3040 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p tools/sessions.py", "description": "Read sessions tool header"}`

  ```
#!/usr/bin/env python3
"""sessions.py — plans de session : qui fait quoi, avant d'écrire `en-cours`.

Chaque session active expose son mandat dans `journal/sessions/<id>/plan.md` :
périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
sessions consultent `--status` avant de claim, et `--check --strict` refuse les
mandats incomplets, les identifiants dupliqués, les périmètres qui se recouvrent
et les heartbeats périmés (le `--check` seul les signale). Les **fichiers
proches** (une réservation imbriquée dans une autre, `data/` ⊃ `data/structures/`)
restent des **avertissements**, même en strict : l'imbrication est le régime
normal d'un territoire partagé, et une porte qui échoue sur toute imbrication
est rouge dès qu'une session réserve un sous-dossier — mesuré le 02/11, le
strict sortait en 1 avec **0 erreur et 4 avertissements**. `en-cours` reste la
seule source de l'état : ce plan est le **contrat de travail** qui le précède.
Une session arrêtée (reboot, panne) passe à `État : en pause` : elle reste dans
l'état, son heartbeat n'est plus exigé, et la reprise la remet `actif`.
Un **mandat long** (run GPU, OCR) est couvert par un **claim actif** dans
`work/resso
… [4181 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/sessions.py --status 2>&1 | head -80", "description": "Show session status"}`

  ```
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 55399 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 61266 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
    0b69f616-5c75-4c34 · terminé  · 63340 min · R0.4, R0.5, R13, R4.1–R4.3, en-cours, roadmap, backlog
      → clôture reprise par la session `22e518ee` — commit, archives, état.
    1e7ef596-93e6-45f1 · terminé  · 55906 min · docs/pilotage/` (en-cours, roadmap, chantiers, plan-travail, références), journal/` (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, tools/sessions.py, tools/ressources.py, tools/index_reports.py, tools/surveille_sessions.py, l'index git.
      → aucune — session close ; la passe du 04/11 est livrée et les runs N2 sont portés par `0733c5bb` et `N2-GPU`.
    1fb7c4cb-e22a-
… [3508 caractères tronqués]
  ```

- **bash** `{"command": "git log --oneline -25 --date=format:'%d/%m %H:%M' --pretty='%h %ad %s'", "description": "Show recent git history"}`

  ```
682f02c58 13/12 17:42 A5.4 — connecteurs de la carte : J5=JTAG, J3/CN1=USB interne/externe, U75 aiguille
ffc30b864 13/12 12:13 A5.4 — le ring_chan correspond exactement au l4 du MAC (integration directe)
ade63ab6f 13/12 12:07 A5.4 — reprogrammation des 2 cartes joignables : 1-3.4 saine, 1-3.1 TX arrete
0c1a8cf99 13/12 12:00 A5.4 — cablage v2 : 3/4 voies des deux cotes, meme voie 1 eteinte, 2 JTAG debranches
5be2aeb8d 13/12 09:37 A5.4 — roadmap : optique OK, la NIC ne verrouille pas, ring 2 ports impossible
73626718e 13/12 09:32 A5.4 — les ports l4_tx/l4_rx du MAC sont exportes (data path du ring)
569b13986 13/12 09:15 A5.4 — le client Avalon-ST du MAC n'est pas connecte (vide de design)
07195d543 13/12 09:11 A5.4 — inversion des voies : aucun changement ; le driver NIC est propre
da7f5254c 13/12 08:46 A5.4 — cablage optique corrige : p6p2 recoit maintenant 4 voies sur 4
9a0820f86 13/12 00:19 A5.4 — 2 ports : refclk N7 non-HSSI et canaux QSFP0/QSFP1 dans le meme triplet
c17c9bc0a 13/12 00:02 A5.4 — N7 est bonde et utilisable en single-ended (refclk de QSFP0)
784c2e62f 12/12 23:25 A5.4 — design 2 ports bloque par l'horloge : R5/R6 illegaux comme entree fabric
e8e7f1fed 12/12 22:59 A5
… [1233 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,130p docs/pilotage/plans-tarif.md", "description": "Read tariff plan doc"}`

  ```
# Les plans de travail par fenêtre tarifaire — quatre usages, et le local

> **Le principe.** DeepSeek applique un **tarif réduit** pendant la fenêtre **UTC 16:30 → 00:30**
> (la Chine 00:30 → 08:30), et un tarif plein le reste du temps. Pour le Canada (EST, UTC−5),
> la fenêtre remisée tombe **11:30 → 19:30** — c'est-à-dire **l'après-midi de travail** ; la
> fenêtre pleine couvre **19:30 → 11:30** (la nuit et le matin).
>
> **Quatre usages, quatre coûts.** L'**agent local** (`llama.cpp` sur un GPU dédié) ne paie pas de
> tokens : il consomme le GPU et le kWh — c'est le mode de la nuit. L'**agent DSH**
> (`deepseek-flash`) et le **professeur** (`tools/llm/` : tagger, distillation, juges) paient
> l'API ; **Copilot** (BYOK) est le troisième usage DeepSeek. Ils se mesurent séparément (`tools/cout_api.py`) et s'optimisent séparément : l'agent
> par la **durée de session** et la **fenêtre**, le professeur par le **lot** et le **cache**.
> Les fiches [`rapport-cout-deux-usages`](../../reports/rapport-cout-deux-usages.md), [`rapport-deepseek-v41`](../../reports/rapport-deepseek-v41.md) et
> [`rapport-agent-local-qwen3`](../../reports/rapport-agent-local-qwen3.md) portent les chiffres.
>

… [7025 caractères tronqués]
  ```

- **bash** `{"command": "cat journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md; echo ====; cat journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md", "description": "Read active and paused session plans"}`

  ```
# Plan de session — 9a4f27c3-962c-4b60-9791-7e76d8074ba6

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `9a4f27c3-962c-4b60-9791-7e76d8074ba6`
- **Rôle** : **Mémoire & pont** — l'usage (N5 → R2.1) et la profondeur du pont dhātu (N6.7, N6.2)
- **Périmètre** : N5-k (campagne cerveau), R2.1 (tampon en entrée, gist), N6.7 (pont français), N6.2 (sonde sur un 3B)
- **Fichiers réservés** : `tools/memoire_travail.py`, `tools/memoire_*.py`, `tools/sonde_atomes*.py`,
  `tools/dhatu_v14*.py`, `reports/rapport-memoire-*.md`, `reports/rapport-pont-*.md`,
  `reports/rapport-sonde-3b*.md`, `reports/memoire-*.json`, `reports/pont-*.json`, `reports/sonde-3b*.json`,
  `work/memoire/`
- **Heartbeat** : 2026-12-04 14:50
- **Prochaine action** : la **passe complète des portes** (en cours), puis la clôture.
  contrôle à cibles mélangées ; puis les couches du LoRA ; puis le pont français et la sonde 3B.
- **État** : actif

## Ambition

Écrire la premier résultat qui relie **ce que le réseau peut lire** et **ce qu'il utilise** : la courbe
en k de la mémoire de travail, et la profondeur du 
… [2799 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/nuit-* 2>/dev/null; echo ---; ls -la work/ | head -30; echo ---; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv 2>&1 | head", "description": "Check night scripts, work dir, GPU status"}`

  ```
tools/nuit-24-11.sh
tools/nuit-26-11.sh
tools/nuit-27-11.sh
tools/nuit-listes.sh
tools/nuit-natif-listes.sh
---
total 7092
drwxr-xr-x. 1 stephane stephane    7340  4 déc 12:53 .
drwxr-xr-x. 1 stephane stephane     786 11 déc 09:52 ..
drwxr-xr-x. 1 stephane stephane     242 23 nov 11:35 agent-local
-rw-r--r--. 1 stephane stephane    1040 15 nov 03:23 atomes_cohortes.py
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_portes.sh
-rw-r--r--. 1 stephane stephane    2748  1 déc 15:31 banc-contenu-run1.log
-rw-r--r--. 1 stephane stephane    2736  1 déc 15:35 banc-contenu-run3b.log
-rw-r--r--. 1 stephane stephane    2815  1 déc 15:41 banc-contenu-run3c.log
-rw-r--r--. 1 stephane stephane    2797  1 déc 15:33 banc-contenu-run3.log
-rw-r--r--. 1 stephane stephane   46857  1 déc 15:25 banc-contenu-verif.json
drwxr-xr-x. 1 stephane stephane     562  4 déc 12:57 banc-performance
-rw-r--r--. 1 stephane stephane 1949730 30 nov 12:54 bge-m3-build.log
-rw-r--r--. 1 stephane stephane  132235 30 nov 12:52 bge-m3.log
-rw-r--r--. 1 stephane stephane    1399 30 nov 12:56 bge-test.log
drwxr-xr-x. 1 stephane stephane     362 16 nov 03:27 chantier
drwxr-xr-x. 1 stephane stephane      84 19 nov 
… [1115 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/ | head; echo ---; cat journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/digest.md 2>/dev/null | head -60", "description": "Inspect journal and session digest"}`

  ```
2026-09-25
2026-09-26
2026-09-27
2026-09-28
2026-09-29
2026-09-30
2026-10-01
2026-10-02
2026-10-03
2026-10-04
---
  ```

- **bash** `{"command": "git diff --stat; echo ---; git diff AGENTS.md | head -60; echo ---; git diff docs/methode/panini-nipada.md | head -80", "description": "Show working tree diff"}`

  ```
AGENTS.md                                          |  1 +
 docs/methode/panini-nipada.md                      |  5 +-
 journal/README.md                                  |  2 +-
 .../7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md | 55 ++++++++++++++++++++++
 .../rapport.md                                     | 43 +++++++++++++++--
 journal/sessions/MANIFEST.md                       |  2 +-
 tools/docwatch                                     |  2 +-
 tools/structures                                   |  0
 8 files changed, 103 insertions(+), 7 deletions(-)
---
diff --git a/AGENTS.md b/AGENTS.md
index 9e558c61f..f5620c86d 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -34,6 +34,7 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
 5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
    [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
    test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/
… [1703 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/; echo ---; head -60 journal/sessions/MANIFEST.md", "description": "Inspect last session folder and manifest"}`

  ```
digest.md
rapport.md
session.v4.jsonl.zstd
---
# Sessions DSH archivées

Régénéré par `tools/archive_sessions.py`. Le digest est versionnable ; la
trace brute (`session*.jsonl.zstd`) reste sur disque et n'est pas suivie par git.

| Session | Début | Trace | Digest | Tours | Messages | Outils | Erreurs | Compactages |
|---|---|---|---|---|---|---|---|---|
| `00221850` | 2026-10-27 11:34 | 2.6 Mo | 558 Ko | 6 | 469 | 529 | 7 | 0 |
| `0057eac2` | 2026-12-01 15:03 | 0.8 Mo | 100 Ko | 1 | 71 | 73 | 0 | 0 |
| `04ed1834` | 2026-10-08 09:18 | 0.3 Mo | 67 Ko | 1 | 27 | 42 | 0 | 0 |
| `0733c5bb` | 2026-11-02 16:14 | 3.2 Mo | 567 Ko | 10 | 861 | 794 | 2 | 0 |
| `082fe8ca` | 2026-11-06 11:17 | 1.0 Mo | 154 Ko | 1 | 118 | 144 | 1 | 0 |
| `0b0a6a0d` | 2026-10-31 17:17 | 6.4 Mo | 1148 Ko | 20 | 1709 | 1565 | 5 | 4 |
| `0b2c86eb` | 2026-10-27 10:29 | 0.9 Mo | 148 Ko | 1 | 123 | 128 | 0 | 0 |
| `0b69f616` | 2026-10-30 21:46 | 0.8 Mo | 197 Ko | 1 | 180 | 200 | 0 | 0 |
| `0c631fa9` | 2026-10-27 14:55 | 0.2 Mo | 33 Ko | 1 | 16 | 15 | 0 | 0 |
| `0f3b6070` | 2026-10-31 18:02 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |
| `11b2d312` | 2026-10-01 02:50 | 0.5 Mo | 82 Ko | 1 | 42 | 60 | 0 | 0 |
| `12a9cd5a` | 202
… [3100 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"régime\" docs/ tools/ journal/sessions/*/plan.md 2>/dev/null | head -40", "description": "Grep regime mentions"}`

  ```
docs/archive/biologie-pour-drave.md:76:en dessous. Ce n'est pas un détail de réglage : c'est une **différence de régime**.
docs/archive/biologie-pour-drave.md:120:| taux de décharge **0,1-1 Hz**, ~1 % actif | densité mesurée **71 %** sur un modèle dense — et le croisement listes/dense est à **22-25 %** | un modèle dense ordinaire est **hors régime** : la sparsité doit être **apprise** (§ 5 ter de la campagne : à 25 % gardés, le témoin perd +118 %, le modèle entraîné s'améliore) |
docs/archive/biologie-pour-drave.md:128:| cerveau : 20 W pour ~10¹⁵ synapses | notre niche : un modèle **plus gros que la RAM** qui ruisselle (365 Go sur 125 Go) | le streaming n'est pas une concession : c'est **le régime biologique** (le poids n'est jamais « chargé ») |
docs/archive/etat-cerveau.md:43:| **C2 (cycle 2 régions)** | la validation du plan | ✅ **FAIT le 14/10 — et le cycle non entraîné DIVERGE** | le validateur accepte un cycle **si et seulement si** un de ses liens est `recurrent` avec `delai_ms` > 0 ; le pilote `tools/derouler.py` **déroule** les pas de temps (état brut transporté par `DRAVE_ETAT_ENTREE`, format REFD). Mesuré : deux régions enchaînées = le modèle d'un seul tenant (**14,6496 
… [7475 caractères tronqués]
  ```

- **bash** `{"command": "cat journal/sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md", "description": "Read last session digest"}`

  ```
`p6p2` reçoit **4 voies sur 4** (ch1 à **−4,7 dBm**), `p6p1` 3/4 (voie 2 éteinte). Côté FPGA (1-3.3) : `tx_stable = 1`, `local_fault = 1`, `deskewed = 0`. Côté NIC : `carrier 0`, `Link detected: no`.

**Ce que j'ai essayé sans succès** : inversion de l'ordre des voies, export du client Avalon-ST, `ethtool -s` (forçage 40G), bascule down/up.

**Ce que les mesures disent** : le driver `mlx4` est **propre** (aucune erreur, port bien en 40G) et le **self-test échoue uniquement sur le `Link Test`** — loopback, registre, speed et interrupt **passent**. La NIC **voit la lumière mais ne verrouille pas**. Les modules déclarent **`No CDR in TX/RX`**.

### Verrou 2 — le ring

Un nœud de ring a besoin de **2 ports 40G par carte** ; le design n'en a qu'un. J'ai monté le **design 2 ports** : la génération QSys passe, mais le **fit échoue** sur deux points que je ne peux pas contourner :

1. **les canaux QSFP0 et QSFP1 sont dans le même triplet de transceiver** → deux contrôleurs de reconfiguration sont **interdits** ;
2. **le refclk de QSFP0 n'est pas un refclk HSSI** : `R5/R6` n'est pas bondé (illégal même en donnée), `N7` est une `DIFFIO` ordinaire, et `N7/N6` en différentiel est refusé.

### 
… [48697 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p tools/nuit-listes.sh", "description": "Read night list campaign script"}`

  ```
#!/bin/bash
# nuit-listes.sh — la campagne de nuit de l'adressage des listes.
#
# Le banc (`tools/bench_listes.py`) rodé le jour sur CPU (config réduite, 2 graines)
# passe ici à sa config de mesure : W = 2 048, 3 densités, 3 graines, 5 variantes.
# 45 courses, GPU, données épinglées (`fae5bb73…`) — c'est la fiche qui sort.
#
# Règle 12 : le GPU appartient à Drave la nuit. `--preempte` arrête le serveur
# local de l'agent avant le run (il ne le relance PAS : c'est une décision
# humaine, et le relancer sans le demander coûterait la priorité basse).
#
# Usage :
#   tools/nuit-listes.sh                # la campagne complète
#   tools/nuit-listes.sh --preempte     # en arrêtant d'abord l'agent local
#   PAS=200 tools/nuit-listes.sh        # un essai court (rodage de la nuit)
#
# Sortie : reports/listes-huffman.json + work/listes/nuit-<date>.log
set -u
cd "$(dirname "$0")/.."
PY="$HOME/gpu-env/bin/python"
[ -x "$PY" ] || { echo "python GPU absent : $PY" >&2; exit 2; }

PAS=${PAS:-2500}
GRAINES=${GRAINES:-"1 2 3"}
DENSITES=${DENSITES:-"0.05 0.10 0.25"}
VARIANTES=${VARIANTES:-"libre taille uniforme hubs hubs_zipf"}
SORTIE=${SORTIE:-reports/listes-huffman.json}
LOG=${LOG:-work/listes/nuit
… [692 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"liste-h\" --include=*.py --include=*.rs --include=*.sh --include=*.md . 2>/dev/null | grep -v \"^./docs/archive\" | head -30", "description": "Search liste-h implementation"}`

  ```
./reports/rapport-listes-huffman.md:262:2. **Porter le code dans le moteur** : un `quant: "liste-h"` dans DRVM (préfixe + queue +
./reports/rapport-listes-modele-natif.md:18:imposée sur un modèle de 575 k. Avant de porter un format `liste-h` dans DRVM, il faut
./reports/rapport-listes-modele-natif.md:153:3. **`liste-h` dans DRVM** (format + décodeur numpy + refus explicite du moteur Rust), avec
./reports/rapport-drvm-listes.md:3:> **En une ligne** : `liste-h` v1 est dans le conteneur — préfixe partagé, écarts
./reports/rapport-drvm-listes.md:23:| [`format-liste-h.md`](../docs/implantation/format-liste-h.md) | la **spécification** du payload (octet-à-octet, décodage, règles de l'encodeur) |
./reports/rapport-drvm-listes.md:24:| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : magie, **version**, axe, mode de valeurs ; hubs (présents dans ≥ 95 % des listes) transmis **une fois** ; queue en écarts triés, **Huffman canonique** (codebook de longueurs compté, Kraft vérifié) ; valeurs int8 (échelle = max/127) ou **ternaires** (1 bit de signe, échelle = moyenne de \|v\|, l'échelle qui minimise l'erreur) ; une échelle f32 par 
… [3288 caractères tronqués]
  ```

- **bash** `{"command": "ls -la sprints/ | head -20; echo ---; ls journal/2026-12-13/ 2>/dev/null; echo ---; ls -t reports/*.md | head -15; echo ---; ls -t work/portes/ 2>/dev/null | head", "description": "Check sprints, today's journal, newest reports"}`

  ```
total 356
drwxr-xr-x. 1 stephane stephane  2624  3 oct 15:38 .
drwxr-xr-x. 1 stephane stephane   786 11 déc 09:52 ..
-rw-r--r--. 1 stephane stephane 11248 30 sep 19:41 01-premier-des-trois-noyaux-gpu-du-top-k-le.md
-rw-r--r--. 1 stephane stephane  8829 30 sep 21:49 02-fusionner-la-cha-ne-du-top-k-d-port-desc.md
-rw-r--r--. 1 stephane stephane 10153 30 sep 23:44 03-qualit-de-l-attention-creuse-long-contex.md
-rw-r--r--. 1 stephane stephane  7931  1 oct 01:37 04-le-k-de-l-attention-creuse-l-chec-au-mil.md
-rw-r--r--. 1 stephane stephane  7358  1 oct 03:37 05-refaire-la-grille-avec-de-vraies-fenetres.md
-rw-r--r--. 1 stephane stephane  6232  1 oct 05:39 06-le-taux-de-recuperation.md
-rw-r--r--. 1 stephane stephane 10564  1 oct 07:40 07-cloture-de-la-nuit.md
-rw-------. 1 stephane stephane 18635  1 oct 12:35 08-un-modele-eclate-se-lit-comme-un-seul.md
-rw-------. 1 stephane stephane  6233  1 oct 17:43 09-empreinte-memoire-ce-qui-reduit-vraiment.md
-rw-------. 1 stephane stephane 11649  2 oct 18:56 10-v41-la-chaine-retardee-et-le-compresseur.md
-rw-------. 1 stephane stephane  6396  2 oct 19:18 11-v41-la-passe-complete.md
-rw-------. 1 stephane stephane  8218  2 oct 20:33 12-la-rotation
… [1224 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/audit_sessions.py 2>&1 | tail -30", "description": "Audit sessions"}`

  ```
sessions · inventaire
  298 dossier(s) · 281 archive(s) · 17 mandat(s)
  mandat terminé : 14
  mandat ouvert : 3
  sans trace DSH : 1 — N2-GPU
  ⏵ 1fb7c4cb-e22a-4e83 · en pause · 2026-11-25 06:57 EST
      → **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits.
  ⏵ 9a4f27c3-962c-4b60 · actif    · 2026-12-04 14:50
      → la **passe complète des portes** (en cours), puis la clôture. contrôle à cibles mélangées ; puis les couches du LoRA ; puis le pont français et la sonde 3B.
  ⏵ a9775987-49a7-4c03 · en pause · 2026-11-24 08:55 EST
      → **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**, **routeur**, **préemption**.
  ❌ a9775987-49a7-4c03-82b1-375e8f0c5e03 : mandat ouvert (en pause) absent d'en-cours
  ```

- **bash** `{"command": "ls -la work/listes/ 2>/dev/null | head -20; echo ---; ls -la reports/listes-huffman*.json reports/rapport-drvm-listes.md 2>/dev/null; echo ---; tail -5 work/listes/nuit-*.log 2>/dev/null | tail -20", "description": "Check list campaign outputs"}`

  ```
total 392756
drwxr-xr-x. 1 stephane stephane      2896 25 nov 07:15 .
drwxr-xr-x. 1 stephane stephane      7340  4 déc 12:53 ..
-rw-r--r--. 1 stephane stephane        24 25 nov 01:15 10k-hubs-g123.log
-rw-r--r--. 1 stephane stephane         5 25 nov 01:21 10k-libre-g123.log
-rw-r--r--. 1 stephane stephane  11675036 23 nov 16:18 12m-lh-10.drvm
-rw-r--r--. 1 stephane stephane      2709 23 nov 16:18 12m-lh-10.drvm.json
-rw-r--r--. 1 stephane stephane         2 25 nov 07:38 20k-2m8.log
-rw-r--r--. 1 stephane stephane         2 25 nov 02:26 20k-hubs.log
-rw-r--r--. 1 stephane stephane         2 25 nov 02:30 20k-libre.log
-rw-r--r--. 1 stephane stephane       976 24 nov 09:01 2x2-11m-banc.log
-rw-r--r--. 1 stephane stephane       975 24 nov 09:00 2x2-1m8-natif.log
-rw-r--r--. 1 stephane stephane 117001180 23 nov 16:17 73m-dense-i8.drvm
-rw-r--r--. 1 stephane stephane      2757 23 nov 16:17 73m-dense-i8.drvm.json
-rw-r--r--. 1 stephane stephane  67113180 23 nov 16:16 73m-lh-10.drvm
-rw-r--r--. 1 stephane stephane      2752 23 nov 16:16 73m-lh-10.drvm.json
-rw-r--r--. 1 stephane stephane  61952220 23 nov 16:17 73m-lh-10-tern.drvm
-rw-r--r--. 1 stephane stephane      2831 23 nov 16:17 73m-l
… [414 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/; echo ---; cat journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/rapport.md 2>/dev/null | head -80", "description": "Inspect memoire session folder"}`

  ```
plan.md
---
  ```

- **bash** `{"command": "ps aux | grep -E \"python|llama|openocd|dsh\" | grep -v grep | head -20; echo ---; cat work/ressources.json 2>/dev/null | head -40", "description": "Check running processes and resource claims"}`

  ```
root        2277  0.0  0.0 146092 19240 ?        Ssl  déc09   0:01 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
root        2478  0.1  0.0 446960 21588 ?        Ssl  déc09   9:52 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
stephane    3349  0.1  0.0 1843732 59052 ?       Ssl  déc09   8:59 node /home/stephane/.local/bin/dsh web --no-open
stephane    3352  0.2  0.0 283252 14136 ?        Ssl  déc09  12:08 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
stephane  208625  0.1  0.0 535916 27944 ?        Ssl  déc10   9:52 /home/stephane/.local/share/pipx/venvs/docwatch/bin/python -E /home/stephane/.local/bin/docwatch --config /home/stephane/.config/docwatch/config.toml --no-browser
stephane  558963  0.0  0.0 663768 30080 ?        Ssl  déc11   1:12 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqgui.py
stephane 2888467 10.1  0.7 10842000 969260 pts/2 Sl+  09:24  74:51 node /home/stephane/.local/share/../bin/dsh --profile dsh-tui
stephane 3098604  0.0  0.0 178064 22544 ?        S    14:23   0:04 python3 -m http.server 8765
stephane 3305935 52.7  0.5 2258596 707772 pts/0  Sl+  21:40   1:07 node /home/stephane/.local/share/../bin/dsh --pr
… [51 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"palier 1\\|porte propre\\|N4\\|A6.2\\|A8.3b\" docs/pilotage/roadmap.md | head -40", "description": "Find roadmap lines for local tasks"}`

  ```
32:| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
35:| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/jeton** (11,4× le fichier) **en RAM** — le disque ne voit que le chargement ([A6.2](../../reports/rapport-flux-a6.2.md)) 
… [4452 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 355,400p docs/pilotage/plan-travail.md; echo =====; sed -n 160,200p docs/pilotage/chantiers.md", "description": "Read night roster and sessions doctrine"}`

  ```
## 11. La nuit du 03/11 → 04/11 — le plan, et les conflits qu'il évite

**L'état au 03/11 18 h 45.** **N2** a clos sa phase (60 000 pas à 1 024 : **2,9121** ; **2,3911 /
2,3522** au grand corpus ; distillation native **+0,10** à budget égal — **erratum 04/11** : pas de gain à parité stricte, le +0,14–0,18 était une repondération) mais **un run tourne
encore** (`kd2-mix512-30k`, les deux GPU à 100 %, fin vers 22 h 40). **S** a repris à 13 h 55 sur
l'**arbre des référents** ; **L/B13** publie (fusion réparée sur l'API, **/35**) ; **D/R/A** est
close. Le **roster** de la nuit : N2 (GPU), S (CPU), L/B13 (CPU + API), le hub (pilotage).

**Qui fait quoi, avec quoi, et quand il s'arrête.**

| session | territoire | tâche de la nuit | ressource | livrable | arrêt |
|---|---|---|---|---|---|
| **N2** `0733c5bb` | `reports/n2-*`, `work/n2ac/`, `data/` | finir `kd2`, mesurer et committer ; puis le **contrôle depuis zéro** et la **clôture** ; ensuite **la porte propre (0,29)** | `gpu0`+`gpu1` exclusifs (fin du run), `cpu0` 12, `ram` 60 | fiche + JSON + état + commit | run fini, fiche committée, ou limite nommée |
| **S** `29ad180d` | `tools/structures/`, `docs/schemas/arbre-referents.svg`, `re
… [6377 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,60p docs/methode/continuite.md", "description": "Read continuity doctrine"}`

  ```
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
| reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |

- **Un cycle = un sous-chantier**, pas un round.
- **Le cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ;
  l'agent lance, vérifie, note. [`plans-tarif`](../pilotage/plans-tarif.md) § 3.
- **On ne s'arrête pas sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), committer,
  puis `update_goal resume`.
- **Un cycle bloq
… [1680 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"porte propre\" reports/ tools/ docs/pilotage/ 2>/dev/null | head -20; echo ---; ls tools/porte-n2.sh 2>/dev/null && sed -n 1,50p tools/porte-n2.sh", "description": "Locate porte propre tooling"}`

  ```
reports/rapport-file-taches.md
reports/pensee-file-taches.json
reports/pensee-etat-n2.json
reports/rapport-etat-n2.md
reports/rapport-coordination-n2.md
reports/rapport-semaine.md
reports/rapport-semaine.json
reports/rapport-bilan-chantier.json
reports/rapport-bilan-chantier.md
reports/rapport-cloture-chantier.md
reports/rapport-cloture-chantier.json
reports/rapport-coordination-n2-v2.json
reports/INDEX.md
reports/rapport-semaine-2.json
reports/rapport-bilan-exploitable-2.md
reports/rapport-bilan-exploitable-2.json
reports/rapport-corpus-epingle.md
reports/cloture-sessions.json
reports/rapport-porte-n2.md
reports/verification-croisee.json
---
tools/porte-n2.sh
#!/bin/bash
# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
#
# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,
# contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre
# n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil suivi
# `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur le
# checkpoint de la porte il rend **8
… [3270 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/portes/nuit-full/ 2>/dev/null; echo ---; tail -5 work/portes/nuit-full/registre.txt 2>/dev/null; echo ---; awk '$1 ~ /^porte-/ && $2' work/portes/nuit-full/registre.txt 2>/dev/null | wc -l", "description": "Check last full gate run"}`

  ```
total 444
drwxr-xr-x. 1 stephane stephane  4000  4 déc 01:57 .
drwxr-xr-x. 1 stephane stephane  1326  4 déc 12:53 ..
drwxr-xr-x. 1 stephane stephane    64  4 déc 00:22 deepseek-porte
-rw-r--r--. 1 stephane stephane 26246  4 déc 01:10 jeux-mesures.json
-rw-r--r--. 1 stephane stephane  9218  4 déc 01:10 langues-mesures.json
-rw-r--r--. 1 stephane stephane  3310  4 déc 01:11 maitres-mesures.json
-rw-r--r--. 1 stephane stephane   232  4 déc 00:07 porte-a2.6-experts.log
-rw-r--r--. 1 stephane stephane   580  4 déc 00:08 porte-adaptateur-sortie.log
-rw-r--r--. 1 stephane stephane  1407  4 déc 00:11 porte-audit-drapeaux.log
-rw-r--r--. 1 stephane stephane   398  4 déc 00:11 porte-b1110-hybride.log
-rw-r--r--. 1 stephane stephane   413  4 déc 00:11 porte-balayage.log
-rw-r--r--. 1 stephane stephane   264  4 déc 00:11 porte-banc-performance.log
-rw-r--r--. 1 stephane stephane   866  4 déc 00:11 porte-bloc-code.log
-rw-r--r--. 1 stephane stephane  3021  4 déc 00:11 porte-bloc-linguistique.log
-rw-r--r--. 1 stephane stephane   877  4 déc 00:11 porte-bloc-maths.log
-rw-r--r--. 1 stephane stephane  1035  4 déc 00:11 porte-bloc-tableaux.log
-rw-r--r--. 1 stephane stephane  2083  4 déc 00:12 port
… [6340 caractères tronqués]
  ```

- **bash** `{"command": "git diff journal/README.md journal/sessions/MANIFEST.md tools/docwatch tools/structures | head -80", "description": "Show remaining working tree diffs"}`

  ```
diff --git a/journal/README.md b/journal/README.md
index 1e9ef11b5..3ae49c3ce 100644
--- a/journal/README.md
+++ b/journal/README.md
@@ -207,7 +207,7 @@ de la session ; le `digest.md` voisin en donne le verbatim complet.
 | `778e50a5` | Tu es un sous-agent du | 2026-12-01 14:50 | 0.4 h | 1 | 86 | 5 | 0 | [rapport](sessions/778e50a5-7bcc-4195-99e0-a16ec3d59c2f/rapport.md) |
 | `77d26bc7` | Tu travailles dans /home/stephane/Data13 | 2026-11-07 00:49 | 1.4 h | 1 | 94 | 6 | 0 | [rapport](sessions/77d26bc7-1657-4c96-83c9-bba7c25dd828/rapport.md) |
 | `7a63b441` | Dépôt /home/stephane/GitHub/Qtrinet, s | 2026-10-27 12:03 | 0.6 h | 1 | 81 | 3 | 0 | [rapport](sessions/7a63b441-9131-42c8-9f21-da97ea1dbaaa/rapport.md) |
-| `7a735ad3` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 77.1 h | 212 | 1349 | 15 | 260 | [rapport](sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) |
+| `7a735ad3` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 77.2 h | 212 | 1349 | 15 | 260 | [rapport](sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) |
 | `7b1200d5` | Dépôt /home/stephane/Data13TB/stephane | 2026-11-26 18:13 | 0.3 h | 1 | 63 | 3 | 0 | [rapport](sessions/7b1200d5-751
… [1751 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"session\" REPRISE.md Qtrinet-bootstrap.md 2>/dev/null | head -20; echo ---; head -50 REPRISE.md 2>/dev/null", "description": "Check reprise notes"}`

  ```
REPRISE.md:1:# Reprise — démarrer une session de travail
REPRISE.md:10:**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
REPRISE.md:34:6. **Goal en pause** : ouvrir la session qui le porte, demander « reprends le goal » ; l'agent fait `get_goal` puis `update_goal resume`. Si la pause vient de la limite, `edit max_goal_rounds=1000` avant.
REPRISE.md:46:| le journal | `python3 tools/verifie_journal.py` | ✅ un dossier par jour, sessions ancrées |
REPRISE.md:169:| `journal/` | les événements datés, par jour et par thème (+ `journal/sessions/`) |
---
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-histor
… [2815 caractères tronqués]
  ```

- **bash** `{"command": "head -40 reports/rapport-listes-huffman.md; echo ====; cat work/portes/nuit-full/porte-codec-listes.log; echo ====; cat work/portes/nuit-full/porte-drvm-listes.log", "description": "Inspect Listes reports and gates"}`

  ```
# Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale)

> **En une ligne** : sur un petit `drave-n0` (575 540 paramètres, octets, FFN en listes de
> 1 024 adresses à 10 % de densité), le support coûte **480 bits/liste** au code d'ensemble
> (1,2 % au-dessus du plancher de 474), **1 008 bits** à un Huffman sur les adresses absolues
> (**×2,10** : il est aveugle à la structure), et **294 bits** — **−38,4 %** — à un code à deux
> niveaux **une fois qu'un préfixe partagé a été imposé à l'init** ; avec une queue de Zipf, la
> queue tombe à **250 bits (−45,5 %)**. Le coût qualité de cette structure est **nul** :
> **+0,0073 à +0,0109 bpb** contre **+0,0125** pour un masque uniforme et **+0,0274** pour
> prune → réentraînement.
>
> **Ligne de roadmap** : **A5** (formats, la représentation) et **N** (« la structure s'impose
> dès l'init », [`deux-entropies.md`](../docs/theorie/deux-entropies.md) § 7) · **Date** : 2026-11-23.
> Données : [`listes-huffman-rodage.json`](listes-huffman-rodage.json) · porte
> [`porte-codec-listes`](../tools/porte-codec-listes.sh).

## 1. La question

A5 a clos la recherche de stru
… [3278 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\np='reports/listes-huffman.json'\nd=json.load(open(p))\nprint(type(d), list(d)[:10] if isinstance(d,dict) else len(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        if not isinstance(v,(list,dict)): print(k, v)\n        else: print(k, type(v) … [70 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'corpus', 'config', 'runs', 'conclusion']
schema drave.bench-listes
version 1
date 2026-11-23T22:17:01
corpus dict 7
config dict 11
runs list 45
conclusion dict 3
  ```

- **bash** `{"command": "sed -n 1,70p tools/toutes-les-portes.sh", "description": "Read full gates script header"}`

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
… [2132 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"dernières couches\\|premières couches\\|couches du LoRA\\|LoRA.*couche\" reports/*.md tools/*.py 2>/dev/null | head; echo ---; ls -la reports/rapport-memoire-horizon.md reports/rapport-memoire-scala.md reports/rapport-memoire-contenu.md reports/rapport-sonde-atomes-3b.md rep … [111 caractères tronqués]`

  ```
reports/rapport-a83b-regimes.md
reports/rapport-a83-defaut.md
reports/rapport-consolidation-balayage.md
reports/rapport-consolidation-c7.md
reports/rapport-consolidation-structure-partagee.md
reports/rapport-coordination-a.md
reports/rapport-cycle-c2.md
reports/rapport-cycle-entraine.md
reports/rapport-e5-distillation.md
reports/rapport-e9-homeostasie.md
---
-rw-------. 1 stephane stephane 10202  4 déc 12:45 reports/rapport-memoire-contenu.md
-rw-------. 1 stephane stephane 10115  4 déc 00:20 reports/rapport-memoire-horizon.md
-rw-------. 1 stephane stephane  7914  4 déc 00:44 reports/rapport-memoire-scala.md
-rw-------. 1 stephane stephane 10348  4 déc 00:20 reports/rapport-pont-dhatu-v14-fr.md
-rw-------. 1 stephane stephane 12950  4 déc 02:43 reports/rapport-sonde-atomes-3b.md
  ```

- **bash** `{"command": "ls -la tools/memoire* tools/sonde_atomes* tools/dhatu_v14* 2>/dev/null; echo ---; grep -n \"couche\\|layer\\|LoRA\\|lora\" tools/memoire_travail.py | head -30", "description": "Inspect memory tools for layer experiment"}`

  ```
-rw-------. 1 stephane stephane 34595  3 déc 22:57 tools/dhatu_v14_fr.py
-rw-------. 1 stephane stephane 19282  1 déc 11:52 tools/dhatu_v14.py
-rw-------. 1 stephane stephane 10901  4 déc 12:25 tools/memoire_contenu.py
-rw-------. 1 stephane stephane  5567  3 déc 22:59 tools/memoire_courbe.py
-rw-------. 1 stephane stephane 23339  3 déc 23:58 tools/memoire_travail.py
-rw-------. 1 stephane stephane 10291 27 nov 15:56 tools/sonde_atomes.py
-rw-------. 1 stephane stephane 23315  3 déc 22:46 tools/sonde_atomes_qwen.py
---
22:  * **entraîné** : LoRA (rang faible sur q/k/v/o) + sonde appris **ensemble** → le réseau a le
32:      --epoques 6 [--tampon] [--json f.json] [--sauver lora.pt]
67:def poser_lora(modele, couches: int, rang: int, alpha: float, debut: int = 0):
68:    """Pose le LoRA sur les couches [debut, debut + couches).
70:    `debut` a été ajouté le 03/12 pour la question des couches : la mémoire peut s'apprendre
71:    dans les premières couches (l'information circule) ou dans les dernières (la lecture se
75:    for i in range(debut, min(debut + couches, len(modele.model.layers))):
76:        attn = modele.model.layers[i].self_attn
79:            lora = LoraLineaire(base, ra
… [1598 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"n_layers\\|num_layers\\|couches\\|--.*couche\" tools/memoire_travail.py | head -30; echo ---; python3 tools/memoire_travail.py --help 2>&1 | head -40", "description": "Show memory tool options"}`

  ```
67:def poser_lora(modele, couches: int, rang: int, alpha: float, debut: int = 0):
68:    """Pose le LoRA sur les couches [debut, debut + couches).
70:    `debut` a été ajouté le 03/12 pour la question des couches : la mémoire peut s'apprendre
71:    dans les premières couches (l'information circule) ou dans les dernières (la lecture se
75:    for i in range(debut, min(debut + couches, len(modele.model.layers))):
141:    ap.add_argument("--couches-lora", type=int, default=24)
142:    ap.add_argument("--couches-debut", type=int, default=0,
180:    loras = poser_lora(m, a.couches_lora, a.rang, a.alpha, a.couches_debut)
370:        torch.save({"rang": a.rang, "alpha": a.alpha, "profondeur": a.couches_lora,
371:                    "debut": a.couches_debut,
377:                             for i in range(a.couches_debut,
378:                                            min(a.couches_debut + a.couches_lora,
386:             "couches_lora": a.couches_lora, "couches_debut": a.couches_debut,
---
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/memoire_travail.py", line 44, in <module>
    import torch
ModuleNotFoundError: No module named 'torch'
  ```

- **bash** `{"command": "sed -n 1,66p tools/memoire_travail.py; echo ====; sed -n 130,175p tools/memoire_travail.py", "description": "Read memory tool docstring and args"}`

  ```
#!/usr/bin/env python3
"""memoire_travail.py — N5 : le MODÈLE peut-il APPRENDRE à retenir ?

LE MANQUE, TEL QU'IL EST MESURÉ. `reports/rapport-c8-peripherie.md` § 2 bis, sur 4 096 pas d'un
signal de bruit injecté dans un canal (`drave --entree signal:F --recurent`) : une lecture — même
non linéaire — retrouve le signal **courant** (R² **+0,992**) mais **pas** celui d'il y a 8 pas
(R² **−0,681**) ; une **ligne à retard** le rend exactement (R² **1,000**, zéro paire). La
conclusion de la fiche est explicite : « le modèle n'a jamais été entraîné à retenir un scalaire
injecté, donc il ne le retient pas. La suite est un **entraînement** ». C'est ce fichier.

LE PROTOCOLE EST CELUI DE LA CAMPAGNE (sinon les chiffres ne se comparent pas) :

  · un **jeton de base** fixe, et `L` pas ; à chaque pas, le signal `v[t]` est posé sur UN canal de
    l'embarquement — c'est `--entree signal:F --entree-canal C --entree-gain G --recurent` ;
  · la sonde apprend sur la **première moitié** d'une séquence et se mesure sur la **seconde** ;
  · trois cibles, dont un **témoin** : `v[t]` (le présent, doit rester lisible), `v[t−k]` (la
    mémoire — c'est la question), `v[t+1]` (l'avenir, doit rester illisi
… [4811 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"memoire_travail.py\\|--couches\\|commande\\|graine\\|Qwen\" reports/rapport-memoire-horizon.md reports/rapport-memoire-scala.md | head -40", "description": "Find previous experiment commands in reports"}`

  ```
reports/rapport-memoire-horizon.md:15:> **Dispositif** : Qwen2.5-0.5B-Instruct (fp32), un jeton de base fixe, un signal `U(−2, 2)` posé sur
reports/rapport-memoire-horizon.md:17:> moitié et mesurée sur la **seconde** ; **5 graines** par k ; test **apparié** (mêmes données pour les
reports/rapport-memoire-horizon.md:19:> mélangée) ; graines 0–4.
reports/rapport-memoire-horizon.md:24:> [`memoire-horizon/`](memoire-horizon/) · **Outils** : [`../tools/memoire_travail.py`](../tools/memoire_travail.py),
reports/rapport-memoire-horizon.md:37:Cette passe fait la courbe, sur **5 graines** par k, avec un **nul du banc** et un test **apparié**.
reports/rapport-memoire-horizon.md:70:*Moyennes de 5 graines (0–4) ; le nul est la moyenne des 20 tirages du banc par graine ; z_r est la **moyenne des z par graine**, z = (r observé − r du nul) / écart-type du nul. Les R² sont ceux du même ajustement que les r : c'est
reports/rapport-memoire-horizon.md:91:Sur les 5 graines, le gain à k=2 est là dans **4 cas** (0,884 / 0,848 / 0,461 / 0,898 / 0,863 contre
reports/rapport-memoire-horizon.md:93:d'entraînement n'est pas encore réglé — le LoRA apprend, mais pas à chaque graine.
reports/rapport-memoire-hori
… [1572 caractères tronqués]
  ```

- **bash** `{"command": "head -50 reports/rapport-flux-a6.2.md; echo ====; grep -rn \"chronomètre\\|chrono\\|compteur HC\\|HC\" reports/rapport-flux-a6.2.md | head -20", "description": "Read A6.2 flow report"}`

  ```
# A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas

> **En une ligne** : sur le petit modèle (0,53 Go, 24 couches), une passe de 128 jetons
> **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**
> pour charger le modèle ; la trace ne change **ni la perplexité (22,7321) ni un seul octet
> lu**. Le flux est donc mesurable **à part** du chargement. Et le calcul sur le 30B montre
> pourquoi A6.2 s'est trompé de poste : ses **210,6 Go d'experts par passe** (11,4× le
> fichier de 18,56 Go) sont lus **en RAM**, jamais sur le disque — le disque ne peut voir
> que les 17,3 Go du chargement.
>
> **Ligne de roadmap** : A6.2 (les MoE locaux, le flux) · **Date** : 2026-12-01 · Données :
> [`flux-a6.2.json`](flux-a6.2.json) · Dispositif :
> [`work/flux-a6.2/mesure_flux.sh`](../work/flux-a6.2/mesure_flux.sh) et
> [`work/flux-a6.2/repetitions.sh`](../work/flux-a6.2/repetitions.sh) · Dépouillement :
> [`work/flux-a6.2/depouille.py`](../work/flux-a6.2/depouille.py).

## 1. Le dispositif

`Qwen2.5-0.5B-Q8_0.gguf` (531 068 480 o, **24 couches**, hidden **89
… [3281 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ | grep -iE \"flux|moe|expert|hc|chrono\" ; echo ---; grep -rln \"compteur.*HC\\|HC.*compteur\\|chronometre\\|chronomètre\" tools/ src/ 2>/dev/null | head", "description": "Find A6.2 instrumentation tools"}`

  ```
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_reutilisation_experts.py
analyse_union_experts.py
banc-experts.py
clusters_moe.py
coalescence_flux.py
diff_flux.py
flux_codec.py
granularite_flux.py
hc_synthetique.py
mesurer_lecture_experts.py
mhc_v41_synthetique.py
porte-a2.6-experts.sh
porte-echange-experts.sh
porte-flux.sh
profil_flux.py
v41_experts_reference.py
verifier_v41_mhc.py
---
tools/porte-pannes.sh
tools/__pycache__/mesurer_cout.cpython-313.pyc
tools/tests/documents/corpus/code/portes.md
tools/toutes-les-portes.sh
tools/mesurer_cout.py
  ```

- **bash** `{"command": "grep -n \"struct TraceFlux\\|impl TraceFlux\\|fn nouveau\\|fn ecrire\\|trace_flux\\|--trace-flux\\|prof\" drave-core/src/model.rs | head -40; echo ---; grep -n \"trace-flux\\|trace_flux\\|profil\" drave-core/src/main.rs | head -30", "description": "Locate trace and per-layer code in eng … [5 caractères tronqués]`

  ```
1611:    pub fn nouveau(budget: usize) -> Self {
2016:    pub fn nouveau(budget: usize) -> Self {
2467:/// groupée. Le profil publiait « somme pondérée + écriture KV » pour TOUT
2542:pub struct TraceFlux {
2557:impl TraceFlux {
2558:    pub fn nouveau(chemin: &str, couches: Vec<usize>, hidden: usize, n_layer: usize)
2584:    pub fn ecrire(&mut self, couche: usize, pos: usize, actifs: &[i32], echelle: f32) {
2889:    /// que le chemin par événements. `None` = profilage éteint.
2890:    pub profil_neurones: Option<(Vec<u64>, Vec<f64>)>,   // (tirs, somme des |a|)
2894:    pub profil_experts: Option<Vec<u64>>,
2895:    pub profil_jetons: u64,
2922:    pub prof: [f64; 6],
2984:    /// Trace du flux d'activation (`--trace-flux`).
3121:    /// C2/E4 : gains de la FFN, PAR COUCHE. Une LISTE et non un couple : le profil mesuré
3123:    /// appliquer un profil demande de pouvoir en poser plusieurs à la fois. La question que
3660:    pub fn ecrire(&mut self, kvh: usize, pos: usize, k: &[f32], v: &[f32]) {
5091:            profil_neurones: None,
5092:            profil_experts: None,
5103:            profil_jetons: 0,
5108:            stop_id: None, stop_id2: None, prof: [0.0; 6],
5468:    //
… [3545 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,40p tools/porte-sessions.sh; echo ====; sed -n 1,30p tools/porte-ressources.sh", "description": "Read sessions and resources gates"}`

  ```
#!/bin/bash
# porte-sessions.sh — les plans de session sont lisibles et le linter refuse un doublon.
set -u
cd "$(dirname "$0")/.."
python3 tools/sessions.py --autotest || exit 1
python3 tools/sessions.py --check --strict || exit 1
echo "PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict"
====
#!/bin/bash
# porte-ressources.sh — le registre des ressources tient : autotest et cohérence.
#
# POURQUOI CETTE PORTE EXISTE. Le registre `tools/ressources.py` est consultatif : il n'empêche
# pas un job de tourner, il rend le conflit visible. Une porte doit vérifier ce qui est
# vérifiable sans la machine : le code du registre (autotest des 9 cas : claim, conflit, file,
# admission, check) et la cohérence du registre courant (aucune ressource sur-réservée).
#
# CE QU'ELLE NE VÉRIFIE PAS : le réel (processus GPU non déclarés, charge CPU, espace disque) —
# c'est `--actual`, informatif, et le mapping processus→claim reste manuel. Les avertissements
# de stockage (RAID à 33 Gio) et de NUMA (un GPU avec des fils sur cpu1) restent VISIBLES mais
# ne font pas échouer la porte : ce sont des limites nommées, pas des régressions.
#
# Usage : tools/porte-ressources.sh
… [790 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/sessions.py --check --strict 2>&1 | tail -30; echo \"[exit $?]\"", "description": "Check session plans strict"}`

  ```
❌ mandat périmé (13373 min) : 9a4f27c3-962c-4b60-9791-7e76d8074ba6 — heartbeat à rafraîchir
[exit 0]
  ```

- **bash** `{"command": "python3 tools/verifie_en_cours.py 2>&1 | tail -10; echo \"---\"; python3 tools/revue_documentation.py 2>&1 | tail -8", "description": "Check state and docs review"}`

  ```
en-cours · 2000 mots · 7 sections · 2 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
---
  revue de documentation · 1060 fiche(s) · 1544 JSON · 138 doc(s) · 97 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "grep -rn \"clôture\\|clos\" journal/2026-12-*/[a-z]*.md 2>/dev/null | head -20; echo ---; cat journal/2026-12-13/README.md 2>/dev/null | head -30", "description": "Look at journal closure conventions"}`

  ```
---
# 2026-12-13

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-13/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**10 commits** · **1 session(s)** · **4 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 1 | [distribue.md](distribue.md) |
| docs | 1 | [docs.md](docs.md) |
| mesures | 7 | [mesures.md](mesures.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 77.1 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:02 | `c17c9bc0a` | A5.4 — N7 est bonde et utilisable en single-ended (refclk de QSFP0) |
| 00:19 | `9a0820f86` | A5.4 — 2 ports : refclk N7 non-HSSI et canaux QSFP0/QSFP1 dans le 
… [14 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,40p journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md 2>/dev/null | head -40; ls journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/", "description": "Check Listes session trace and digest"}`

  ```
# Session DSH — relecture

- identifiant : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-23 13:17:30
- agent : standard


## Tour 1

### 👤 Utilisateur

révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [
… [1297 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,80p docs/pilotage/references-non-regression.md", "description": "Read tolerated reds reference"}`

  ```
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Dernière passe — 2026-12-04 (2 h 07, fin de nuit) :** **97 portes, 95 vertes, 2 rouges** —
> `indice` (850 s) et `melange` (107 s), les deux **structurelles et tolérées**. `sessions`, `tableaux`,
> `document`, `vision` et `bloc-tableaux` sont **vertes** (la rouge de circonstance du 03/12 — tableaux à
> 7 cellules et timing sous charge — est **corrigée**). Journal `work/portes/nuit-full/registre.txt`.
>
> **Passe du 04/12 (jour, 12 h 54 → 14 h 52) :** **97 portes, 95 vertes, 2 rouges** tolérées
> (`indice` 865 s, `melange` 109 s) ; `sessions` **rouge de circonstance** (heartbeat à 99 min),
> **rejouée verte** après rafraîchissement ; `vision` 582 s verte. Journal
> `work/portes/jour-full/registre.txt`.
>
> **Sous-ensembles du 04/12 (jour) :** `etat`, `sessions`, `tableaux`, `bloc-tableaux`, `document`,
> `registre` — **6/6 vertes** (`work/portes/jou
… [3677 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"porte-\" work/portes/nuit-full/registre.txt | awk '$2!=0' ; echo ---; head -3 work/portes/nuit-full/registre.txt; tail -3 work/portes/nuit-full/registre.txt", "description": "Identify prior red gates"}`

  ```
37:porte-indice 1 850
44:porte-melange 1 107
---
porte-a2.6-experts 0 1
porte-adaptateur-sortie 0 67
porte-audit-drapeaux 0 169
porte-trace 0 26
porte-vision 0 574
--- 95 vertes, 2 rouges ---
  ```

### 🤖 Assistant

⏵ Création du goal de nuit et rafraîchissement de l'état des sessions

- **create_goal** `{"objective": "Compléter les sessions compatibles avec le régime de nuit, en local d'abord, jusqu'à 08:00 HNE : (1) clore 1fb7c4cb (Listes) — livrables et portes vérifiés, plan à terminé, état/roadmap/journal, commit ; (2) clore 9a4f27c3 (Mémoire & pont) après la passe complète des portes — mêmes pr … [268 caractères tronqués]`

> **Objectif** (create) : Compléter les sessions compatibles avec le régime de nuit, en local d'abord, jusqu'à 08:00 HNE : (1) clore 1fb7c4cb (Listes) — livrables et portes vérifiés, plan à terminé, état/roadmap/journal, commit ; (2) clore 9a4f27c3 (Mémoire & pont) après la passe complète des portes — mêmes preuves ; (3) avancer la file locale ensuite (A6.2 : chronomètre par couche + compteur de flux HC, fiche + JSON + commit ; puis la ligne suivante de la file). Chaque fait mesuré, écrit dans reports/ et journal/, committé ; bilan final à 08:00.


  ```
{"goal":{"id":"goal-f35c69b8-b0d7-4cdf-a195-41865f79b314","revision":1,"objective":"Compléter les sessions compatibles avec le régime de nuit, en local d'abord, jusqu'à 08:00 HNE : (1) clore 1fb7c4cb (Listes) — livrables et portes vérifiés, plan à terminé, état/roadmap/journal, commit ; (2) clore 9a4f27c3 (Mémoire & pont) après la passe complète des portes — mêmes preuves ; (3) avancer la file locale ensuite (A6.2 : chronomètre par couche + compteur de flux HC, fiche + JSON + commit ; puis la ligne suivante de la file). Chaque fait mesuré, écrit dans reports/ et journal/, committé ; bilan final à 08:00.","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nfrom pathlib import Path\np = Path('journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md')\nt = p.read_text()\nt = t.replace('- **Heartbeat** : 2026-12-04 14:50', '- **Heartbeat** : 2026-12-13 22:00')\np.w … [325 caractères tronqués]`

  ```
ok
  ✅ plans cohérents
[exit 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-codec-listes.sh > /tmp/p-codec.log 2>&1; echo \"codec: $?\"; tail -2 /tmp/p-codec.log; bash tools/porte-drvm-listes.sh > /tmp/p-drvm.log 2>&1; echo \"drvm: $?\"; tail -2 /tmp/p-drvm.log", "description": "Re-run Liste … [9 caractères tronqués]`

  ```
codec: 0
=== 4. l'autotest du codec est le même que celui de la porte (pas de dérive) ===
  ✅ porte-codec-listes : verte
drvm: 0
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nfrom pathlib import Path\n\n# 1. plan de la session Listes -> terminé\np = Path('journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md')\nt = p.read_text()\nt = t.replace('- **Heartbeat** : 2026-11-25 06:57 … [1314 caractères tronqués]`

  ```
ok
  en-cours · 1820 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md : heartbeat illisible
[sessions exit 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nfrom pathlib import Path\np = Path('journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md')\nt = p.read_text().replace('2026-12-13 22:10 HNE', '2026-12-13 22:10 EST')\np.write_text(t)\nEOF\npython3 tools/se … [173 caractères tronqués]`

  ```
✅ plans cohérents
[exit 0]
    1fb7c4cb-e22a-4e83 · terminé  · -26 min · le codec Huffman des listes (adressage des poids), son banc, la porte `porte-codec-listes, le rapport/JSON, quant: "liste-h"` dans DRVM, pas les autres lignes.
    9a4f27c3-962c-4b60 · actif    · -16 min · N5-k (campagne cerveau), R2.1 (tampon en entrée, gist), N6.7 (pont français), N6.2 (sonde sur un 3B)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git submodule status 2>&1 | head; echo ---; git -C tools/docwatch log --oneline -3 2>&1; echo ---; git -C tools/structures status --short 2>&1 | head; echo ---; git -C tools/structures log --oneline -2 2>&1", "description": "Inspect  … [18 caractères tronqués]`

  ```
+0ea516c2437be2129d53f52bc03540c8cc61f5fe tools/docwatch (v0.4.1-1-g0ea516c)
 008a3a847d95159048461e543b987b9af0e07650 tools/structures (heads/master)
---
0ea516c VEILLE DES DIAGRAMMES — DÉCOUVERTE TOUTES LES 60 S, SOURCES SUIVIES PAR STAT ; CPU 1,2 % → 0,12 %
95e94c4 VERSION 0.4.1 — CORRECTIF DE REDIRECTION DES DOSSIERS
9f735c7 URLS — REDIRECTION DES DOSSIERS SANS SLASH (/second → /second/)
---
 M README.md
 M llm.py
 M retro_traduction.py
---
008a3a8 S — LES CLITIQUES : 8 TESTS QUI BORNENT LA RÈGLE DANS LES DEUX SENS (4 VRAIS, 3 PIÈGES), MESURE-ARBRE RAFRAÎCHIE (373 FORMES SUR 207 PHRASES)
b70fd2a S — LES DEUX FORMES MANQUÉES SONT RETROUVÉES : « LES » ET « L' » DEVANT UN VERBE SONT DES CLITIQUES (14/16 → 16/16 SUR LE GOLD, 4 AJOUTS SUR 216 TEXTES, TOUS VRAIS)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/pilotage/en-cours.md journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md && git commit -m \"Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm  … [74 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-54]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-54", "wait": true, "timeout_ms": 180000}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 c09aca423] Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes
 14 files changed, 1681 insertions(+), 33 deletions(-)
 create mode 100644 journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md
 create mode 100644 journal/sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -20; echo ---; git show --stat --oneline HEAD | head -25", "description": "Inspect commit contents and remaining changes"}`

  ```
M AGENTS.md
 M docs/methode/panini-nipada.md
 M tools/docwatch
 m tools/structures
---
c09aca423 Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes
 docs/pilotage/en-cours.md                          |   16 +-
 journal/2026-12-13/README.md                       |    8 +-
 journal/2026-12-13/distribue.md                    |    3 +-
 journal/2026-12-13/docs.md                         |    3 +-
 journal/2026-12-13/mesures.md                      |    7 +-
 journal/2026-12-13/portes.md                       |    3 +-
 journal/README.md                                  |    3 +-
 .../1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md   |    9 +-
 .../7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md |   55 +
 .../rapport.md                                     |   43 +-
 .../9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md   |    2 +-
 journal/sessions/MANIFEST.md                       |    5 +-
 .../c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md | 1320 ++++++++++++++++++++
 .../rapport.md                                     |  237 ++++
 14 files changed, 1681 insertions(+), 33 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 12,40p docs/pilotage/en-cours.md", "description": "Read active session section"}`

  ```
## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `9a4f27c3-962c-4b60-9791-7e76d8074ba6` — Mémoire & pont *(actif)*

- **Id** : `9a4f27c3-962c-4b60-9791-7e76d8074ba6` — [`plan.md`](../../journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/plan.md).
- **Rôle** : **Mémoire & pont** — l'usage (N5 → R2.1) et la profondeur du pont dhātu (N6.7, N6.2).
- **Plan** : N5-k (la courbe en k), N6.7-fr (le pont français), N6.2-3B (la sonde des atomes), R2.1 (le gist).
- **Ambition** : relier **ce que le réseau peut lire** et **ce qu'il utilise** : la courbe en k de la mémoire
  de travail, et le pont sur une langue que le décomposeur ne couvre pas.
- **Stratégie** : N5-k (GPU0) ; le pont français (CPU) ; la sonde des atomes sur un 3B (GPU1) ; R2.1 si le tem
… [935 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nfrom pathlib import Path\np = Path('docs/pilotage/en-cours.md')\nt = p.read_text()\nt = t.replace(\"**Mis à jour : 2026-12-13, 22 h 00 HNE (matériel : **MAC/PCS 40G construit** — 18 366 cellules, **trois bitstreams … [1592 caractères tronqués]`

  ```
ok
  en-cours · 1865 mots · 7 sections · 1 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add AGENTS.md docs/methode/panini-nipada.md tools/docwatch && git commit -m \"docs — carte de l'écosystème Panini : source unique, lien depuis AGENTS et le document de confrontation\" 2>&1 | tail -8", "description": "Commit pendi … [17 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-58]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-58", "timeout_ms": 240000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 7c911fd30] docs — carte de l'écosystème Panini : source unique, lien depuis AGENTS et le document de confrontation
 10 files changed, 124 insertions(+), 12 deletions(-)
 create mode 100644 journal/2026-12-13/moteur.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/pilotage/en-cours.md && git commit -m \"état — nuit du 13/12 : Listes close, Mémoire & pont à la passe complète des portes\" 2>&1 | tail -8", "description": "Commit night state update"}`
