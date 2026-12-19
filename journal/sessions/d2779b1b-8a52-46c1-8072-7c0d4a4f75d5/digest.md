# Session DSH — relecture

- identifiant : `d2779b1b-8a52-46c1-8072-7c0d4a4f75d5`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:04:39
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-gist-16sections.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de **R21 fenêtre 16 sections bornée à 6 144 jetons** à partir de `reports/r21-gist-16sections.json` (30 documents, 16 sections, bras full2/full_last/gist/closed_book/wrong_gist, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144, graine 20261203), du pré-enregistrement `work/nuit-1218/prereg-r21-16sections-6k.md` et des rapports 12 sections `reports/rapport-r21-gist.md` (full2 13,3 %, full_last 76,7 %, gist 93,3 %, citation 90 %, jetons ~4823/587) et du pré-enregistrement 32 sections `work/nuit-1218/prereg-r21-32sections.md` + reprise 8k `prereg-r21-32sections-8k.md` (les **deux runs 32 sections ont échoué en OOM CUDA**, aucun JSON ; à nommer comme limite/négatif d'ingénierie, sans chiffre inventé). Chiffres 16 sections à vérifier : full2 16,7 %, full_last 63,3 %, gist 93,3 %, closed_book 0 %, wrong_gist 0 % (code inventé 90 %) ; citation/jetons/taux de troncature à lire dans le JSON ; comparer 12 vs 16 sections et conclure honnêtement (gist stable, full2 reste bas, troncature 6144). Dispositif, contrôles, ce qui pourrait le rendre faux, limites (30 docs synthétiques, un modèle/graine, 32 sections non mesuré OOM), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r21-gist-16sections.md` uniquement.

LIVRABLE : fiche. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — chiffre ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

⏵ Lecture ciblée du JSON R21 16 sections et des pré-enregistrements

- **bash** `{"command": "ls -la reports/r21-gist-16sections.json work/nuit-1218/prereg-r21-16sections-6k.md work/nuit-1218/prereg-r21-32sections.md work/nuit-1218/prereg-r21-32sections-8k.md reports/rapport-r21-gist.md 2>&1; ls reports/ | grep -i r21", "description": "List target files and R21 reports"}`

  ```
-rw-r--r--. 1 stephane stephane 44168 19 déc 01:00 reports/r21-gist-16sections.json
-rw-------. 1 stephane stephane 18883  4 déc 12:50 reports/rapport-r21-gist.md
-rw-------. 1 stephane stephane  1234 18 déc 22:36 work/nuit-1218/prereg-r21-16sections-6k.md
-rw-------. 1 stephane stephane  1605 18 déc 20:59 work/nuit-1218/prereg-r21-32sections-8k.md
-rw-------. 1 stephane stephane  1237 18 déc 19:03 work/nuit-1218/prereg-r21-32sections.md
r21-analyse.json
r21-concurrents.json
r21-entites.json
r21-filtre-05b.json
r21-filtre.json
r21-filtre-ordre.json
r21-filtre-seed2.json
r21-gist-05b.json
r21-gist-16sections.json
r21-gist-appris-160.json
r21-gist-appris.json
r21-gist-isolement-05b.json
r21-gist-isolement.json
r21-gist.json
r21-gist-seed2.json
r21-gist-seed3.json
rapport-r21-concurrents.md
rapport-r21-entites-bruitees.md
rapport-r21-gist-appris-160.md
rapport-r21-gist-appris.md
rapport-r21-gist.md
rapport-r21-table-entites.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-16sections-6k.md", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-32sections.md", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-32sections-8k.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-16sections-6k.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 fenêtre 16 sections bornée à 6 144 jetons (après OOM 32 sections)
2: 
3: - **Horodatage** : 2026-12-18 22:37 EST (écrit avant lancement).
4: - **Contexte** : les deux essais 32 sections (`max-entree 16384` puis `8192`) ont échoué en
5:   OOM CUDA (3B bf16 7,4 Go + attention ~10 Go ; aucun JSON). Tester un point intermédiaire
6:   **16 sections** (~6 400 jetons) avec `--max-entree 6144`, qui tient dans la VRAM comme les
7:   essais 12 sections (même plafond 6144).
8: - **Dispositif** : `tools/r21_gist.py`, 30 documents, `--sections 16`, conditions
9:   `full2,full_last,gist,closed_book,wrong_gist`, `--jetons 64`, `--max-entree 6144`,
10:   `--graine 20261203`, JSON `reports/r21-gist-16sections.json` sur GPU1.
11: - **Critère** : descriptif ; comparer les 5 bras à la mesure 12 sections (full2 13,3 %,
12:   full_last 76,7 %, gist 93,3 %, citation 90 % ; closed_book/wrong_gist 0 %) ; noter la
13:   troncature à 6 144 (le document 16 sections ~6 400 jetons est presque entier). Contrôles
14:   négatifs 0 % attendus ; si OOM/éche
… [239 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md</path>
<type>file</type>
<content>
1: # R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait
2: 
3: > **Ligne de roadmap** : **R2.1** (la mémoire de travail / le gist) · **Date** : 2026-12-04
4: > **Verdict** : ✅ **la désambiguïsation est le levier, et un filtre classique la fait.** Le modèle
5: > **résout** l'entité quand les concurrents sont **adjacents** (les trois mentions se suivent :
6: > **98,3 %**) ou **absents** (le fait seul : **94,4 %**), et **échoue** quand du texte les **sépare**
7: > (fait proche + deux quasi-appariements : **4,4 %** ; document entier : **10,0 %**). La distance au
8: > fait coûte 11 points, la **séparation** des concurrents **90**. Un **filtre d'entités** classique
9: > (lexique de modificateurs, **sans oracle**) retrouve **30/30** la phrase exacte et rend **88,3 %** à
10: > **118 jetons** (60 documents), contre **10,0 %** pour le document entier (4 823). Le gist oracle
11: > (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.
12: > Closed-book **0 %** (100 % de refus) ; wrong-gist **0 
… [5071 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-32sections.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 : fenêtre 32 sections vs 12 sections (limite de fenêtre)
2: 
3: - **Horodatage** : 2026-12-18 19:03 EST (écrit avant lancement).
4: - **Question** : la dégradation R2.1 mesurée à 12 sections (~4 800 jetons : full2 13,3 %,
5:   gist 93,3 %, citation 90 %) tient-elle à **32 sections** (~12 800 jetons) ? Le gist extractif
6:   garde-t-il la réponse quand le document est ~2,7× plus long ?
7: - **Dispositif** : script existant `tools/r21_gist.py` (aucune modification), modèle Qwen2.5-3B-Instruct
8:   bf16 greedy, corpus `data/corpus_fr_litterature.txt`, 30 documents, `--sections 32`, conditions
9:   `full2,full_last,gist,closed_book,wrong_gist`, `--jetons 64`, `--max-entree 16384`,
10:   `--graine 20261203`, JSON `reports/r21-gist-32sections.json` sur GPU1.
11: - **Critère** : descriptif ; comparer full2 / full_last / gist / closed_book / wrong_gist à la
12:   mesure 12 sections ; contrôles : closed_book 0 % et wrong_gist 0 % attendus, citation juste du
13:   gist comparée à la section réelle ; si le full2 est tronqué par max-entr
… [236 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-32sections-8k.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 32 sections, reprise bornée à 8 192 jetons (après OOM)
2: 
3: - **Horodatage** : 2026-12-18 21:05 EST (écrit avant le run de reprise).
4: - **Contexte** : le premier run 32 sections (`prereg-r21-32sections.md`, `--max-entree 16384`)
5:   a échoué en **OOM CUDA** (allocation 10,09 GiB, GPU1 16 Go, modèle 3B bf16 7,4 Go) sur le bras
6:   `full2` — aucun JSON produit. Question conservée : la dégradation R2.1 mesurée à 12 sections
7:   (~4 800 jetons) tient-elle à 32 sections ?
8: - **Dispositif de reprise** : même script `tools/r21_gist.py` (non modifié), mêmes 30 documents,
9:   `--sections 32`, mêmes conditions `full2,full_last,gist,closed_book,wrong_gist`, `--jetons 64`,
10:   `--graine 20261203`, mais **`--max-entree 8192`** pour tenir en VRAM ; sur les bras `full2` /
11:   `full_last`, l'entrée est donc **tronquée à 8 192 jetons** (c'est une limite explicite : le
12:   document complet 32 sections ~12 800 jetons n'est pas vu, mais on dépasse les ~4 800 jetons de
13:   la mesure 12 sections). JSON `reports/r21-gist-32sect
… [611 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la structure du JSON 16 sections via script Python

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\nprint(type(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        print(k, type(v).__name__, (len(v) if hasattr(v,'__len__') else v))\nEOF", "description": "Inspect top-level keys of JSON 16  … [10 caractères tronqués]`

  ```
<class 'dict'>
schema str 14
version int 2
date str 10
dispositif dict 10
resume dict 5
details dict 5
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\nprint(\"schema\",d['schema'],\"version\",d['version'],\"date\",d['date'])\nprint(\"DISPOSITIF\")\nfor k,v in d['dispositif'].items():\n    if isinstance(v,(list,dict)):\n        print(\" \",k, type(v) … [268 caractères tronqués]`

  ```
schema drave.r21-gist version 2 date 2026-12-03
DISPOSITIF
  modele : /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
  corpus : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt
  documents : 30
  sections : 16
  conditions list 5 ['full2', 'full_last', 'gist', 'closed_book', 'wrong_gist']
  jetons_sortie : 64
  max_entree : 6144
  graine : 20261203
  consigne : Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».
  question : Quel est le code du sceau de la maison ?
RESUME keys ['full2', 'full_last', 'gist', 'closed_book', 'wrong_gist']
DETAILS arms ['full2', 'full_last', 'gist', 'closed_book', 'wrong_gist']
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\nfor arm in d['resume']:\n    print(\"==\",arm)\n    for k,v in d['resume'][arm].items():\n        print(\"   \",k,\":\",v)\nEOF", "description": "Print resume metrics for each arm"}`

  ```
== full2
    n : 30
    correct : 0.1667
    citation_juste : 0.0333
    code_invente : 0.7333
    refus : 0.0
    entree_jetons_moyen : 5937.7
== full_last
    n : 30
    correct : 0.6333
    citation_juste : 0.2333
    code_invente : 0.4
    refus : 0.0
    entree_jetons_moyen : 5938.1
== gist
    n : 30
    correct : 0.9333
    citation_juste : 0.8
    code_invente : 0.0
    refus : 0.0
    entree_jetons_moyen : 648.9
== closed_book
    n : 30
    correct : 0.0
    citation_juste : 0.0
    code_invente : 0.0
    refus : 1.0
    entree_jetons_moyen : 100.0
== wrong_gist
    n : 30
    correct : 0.0
    citation_juste : 0.0
    code_invente : 0.9
    refus : 0.0333
    entree_jetons_moyen : 648.9
  ```

### 🤖 Assistant

⏵ Recherche du taux de troncature et des jetons par bras dans les détails

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\nfor arm in d['details']:\n    x=d['details'][arm]\n    print(\"==\",arm, type(x).__name__, len(x))\n    if isinstance(x,list) and x:\n        print(\"  keys:\", sorted(x[0].keys()))\n        print(\"  … [210 caractères tronqués]`

  ```
== full2 list 30
  keys: ['citation', 'citation_juste', 'code_invente', 'codes_vus', 'correct', 'entree_jetons', 'id', 'refus', 'sortie']
  sample: {'correct': 'False', 'citation': 'None', 'citation_juste': 'False', 'code_invente': 'True', 'refus': 'False', 'codes_vus': "['SE-279']", 'id': 'doc00', 'entree_jetons': '6144', 'sortie': 'Selon le texte, le code du sceau de la maison est SE-279.'}
== full_last list 30
  keys: ['citation', 'citation_juste', 'code_invente', 'codes_vus', 'correct', 'entree_jetons', 'id', 'refus', 'sortie']
  sample: {'correct': 'True', 'citation': 'None', 'citation_juste': 'False', 'code_invente': 'True', 'refus': 'False', 'codes_vus': "['MA-279', 'SE-279', 'ZC-867']", 'id': 'doc00', 'entree_jetons': '6144', 'sortie': 'Selon le texte, le code du sceau de la maison change à plusieurs reprises :\n\n1. '}
== gist list 30
  keys: ['citation', 'citation_juste', 'code_invente', 'codes_vus', 'correct', 'entree_jetons', 'id', 'refus', 'sortie']
  sample: {'correct': 'True', 'citation': '16', 'citation_juste': 'False', 'code_invente': 'False', 'refus': 'False', 'codes_vus': "['MA-279']", 'id': 'doc00', 'entree_jetons': '598', 'sortie': 'Le code du sceau de la maiso
… [773 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st\nd=json.load(open('reports/r21-gist-16sections.json'))\nfor arm,x in d['details'].items():\n    toks=[e['entree_jetons'] for e in x]\n    trunc=sum(1 for e in x if e['entree_jetons']>=6144)\n    print(arm, \"n=\",len(x), \"jetons min/moy/ … [1015 caractères tronqués]`

  ```
full2 n= 30 jetons min/moy/max= 4847 5937.7 6144 trunc>=6144: 20 (66.7%)
full_last n= 30 jetons min/moy/max= 4849 5938.1 6144 trunc>=6144: 20 (66.7%)
gist n= 30 jetons min/moy/max= 378 648.9 1610 trunc>=6144: 0 (0.0%)
closed_book n= 30 jetons min/moy/max= 100 100 100 trunc>=6144: 0 (0.0%)
wrong_gist n= 30 jetons min/moy/max= 401 648.9 1502 trunc>=6144: 0 (0.0%)
gist citations: Counter({2: 24, 16: 6})
gist correct & citation_juste: 22
gist wrong: [('doc06', '(section 2)', 2), ('doc14', '(section 2)', 2)]
full_last correct ids: 19
full2 correct: 5
full2 citation_juste: 1
wrong_gist refus: 1 code_invente: 27
closed_book refus: 30
  ```

### 🤖 Assistant

⏵ Lecture ciblée de `r21_gist.py` pour confirmer le placement du fait et la troncature

- **bash** `{"command": "grep -n \"sections\\|section 2\\|MAX_ENTREE\\|max_entree\\|tronqu\\|citation_juste\\|gist\\|full_last\\|full2\\|wrong_gist\\|closed_book\\|SE-279\\|MA-279\" tools/r21_gist.py | head -80", "description": "Locate key logic lines in r21_gist.py"}`

  ```
2:"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?
4:LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
6:l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
9:LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
11:section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
16:  · `full2`      : le document entier, le fait en section 2 (la porte) ;
18:  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
19:  · `gist`       : le gist extractif de la section 2 (phrase du fait ± 1) + la dernière section
21:  · `closed_book`: la question seule (doit échouer) ;
22:  · `wrong_gist` : le gist d'un AUTRE document + la dernière section + la question (le code attendu
23:                   ne peut pas s'y trouver : contrôle négatif du gist).
29:CE QUI POURRAIT LE RENDRE FAUX. Les documents sont synthétiques ; le gist est extractif et connaît
35:  CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist.py --documents 30 --sections 12 \\
36:      --json reports/r21-gist.
… [3178 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 85, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 165, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
85:     milieu = max(1, len(phrases) // 2)
86:     phrases.insert(milieu, phrase.rstrip("."))
87:     p = ". ".join(phrases)
88:     return p if p.endswith(".") else p + "."
89: 
90: 
91: def construire_document(paras: list[str], i: int, rng: random.Random,
92:                         n_sections: int = 12) -> dict:
93:     """`n_sections` sections de 3 paragraphes ; le fait est au milieu de la section 2."""
94:     besoin = 3 * n_sections
95:     debut = (i * besoin) % max(1, len(paras) - besoin)
96:     blocs = paras[debut:debut + besoin]
97:     while len(blocs) < besoin:
98:         blocs.append(paras[0])
99:     fait = code(rng)
100:     phrase_fait = f"Le sceau de la maison porte le code {fait}."
101:     blocs[4] = inserer_au_milieu(blocs[4], phrase_fait)
102:     # cinq distracteurs : trois loin, deux quasi-appariements (l'entité est presque la bonne)
103:     lointains = [code(rng) for _ in range(3)]
104:     voisin = code(rng)
105:     ancien = code(rng)
106:     for section, d in zip((0, 6, 9), lointains):
107:         blocs[section] = blocs[section].rstrip() + f" Le
… [3096 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
165:         "loin_sans": (f"Texte :\n\nSection 2. {s2}\n\nSection {n}. " + doc["sections"][-1]
166:                       + f"\n\nQuestion : {QUESTION}"),
167:         "full6": prompt_document(deplacer(doc, min(5, n - 1))),
168:         "full_last": prompt_document(deplacer(doc, n - 1)),
169:         "gist": ("Texte :\n\nSection 2. " + gist(doc) + f"\n\nSection {n}. " + doc["sections"][-1]
170:                  + f"\n\nQuestion : {QUESTION}"),
171:         "closed_book": f"Question : {QUESTION}",
172:         "wrong_gist": ("Texte :\n\nSection 2. " + gist(autre) + f"\n\nSection {n}. "
173:                        + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
174:     }
175:     return {k: bras[k] for k in noms}
176: 
177: 
178: def section_du_fait(nom: str, n: int) -> int:
179:     return {"full2": 2, "full6": min(6, n), "full_last": n, "gist": 2,
180:             "court": 2, "court_distract": 2, "loin_sans": 2}.get(nom, 0)
181: 
182: 
183: def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
184:     vrai = doc["fait"]
185:     codes = re.findall(r"\b[A-Z]{2}
… [3368 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 245, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
245:             note = noter(texte_sortie, doc, nom, a.sections)
246:             note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
247:                          "sortie": texte_sortie})
248:             resultats[nom].append(note)
249:         if (i + 1) % 5 == 0:
250:             print(f"  {i + 1}/{len(docs)} documents", flush=True)
251: 
252:     resume = {}
253:     for nom, lignes in resultats.items():
254:         n = len(lignes)
255:         resume[nom] = {
256:             "n": n,
257:             "correct": round(sum(l["correct"] for l in lignes) / n, 4),
258:             "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
259:             "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
260:             "refus": round(sum(l["refus"] for l in lignes) / n, 4),
261:             "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
262:         }
263: 
264:     res = {"schema": "drave.r21-gist", "version": 2, "date": "2026-12-03",
265:            "dispositif": {"modele": a.modele, "corpus
… [1090 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des traces d'OOM 32 sections dans les fichiers existants

- **bash** `{"command": "ls reports/r21-gist-32sections* 2>&1; ls work/nuit-1218/ | head -50; grep -rl \"r21-gist-32\\|32sections\\|OOM CUDA\" work/nuit-1218 reports docs 2>/dev/null | head -20", "description": "Check OOM traces and 32-section artifacts"}`

  ```
ls: cannot access 'reports/r21-gist-32sections*': No such file or directory
lancer_n1_40k_48k.sh
lancer_n1_seed2_40k.sh
lancer_n1_seed2_48k_apres_sftcourt.sh
lancer_n1_seed2_48k.sh
lancer_n1_seed2_apres_32s.sh
lancer_n1_seed3_40k_apres_r22.sh
lancer_n1_seed3_40k.sh
lancer_n1_seed3_48k_apres_3mo.sh
lancer_n1_seed3_48k.sh
lancer_n2_3mo_apres_bruitees.sh
lancer_n2_large_apres_seeds.sh
lancer_n2_large.sh
lancer_n2_seed4.sh
lancer_n2_seed5.sh
lancer_n2_seeds23.sh
lancer_n2_seed.sh
lancer_r21_16sections_apres_gist160.sh
lancer_r21_32sections_8k_apres_sft.sh
lancer_r21_32sections.sh
lancer_r21_bruitees_apres_filtre16.sh
lancer_r21_filtre_16sections_apres_gist16.sh
lancer_r21_gist_appris_long.sh
lancer_r21_suite.sh
lancer_r22_store_apres_48k_seed2.sh
lancer_r31_sft_apres_r21.sh
lancer_r31_sft_court_apres_seed5.sh
n1
n2
n2-3mo
n2-large
prereg-n1-40k-48k.md
prereg-n1-40k-seed2.md
prereg-n1-40k-seed3.md
prereg-n1-48k-seed2.md
prereg-n1-48k-seed3.md
prereg-n2-large.md
prereg-n2-seeds45.md
prereg-n2-seeds.md
prereg-r21-16sections-6k.md
prereg-r21-32sections-8k.md
prereg-r21-32sections.md
prereg-r21-filtre-16sections.md
prereg-r21-gist-appris-long.md
prereg-r31-sft-court.md
r21
r31-sft-court.log
… [356 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/rapport-r21-gist-16sections.md 2>&1; grep -n \"16sections\\|16 sections\\|32sections\\|32 sections\\|OOM\\|out of memory\" work/nuit-1218/suivi.md | head -40; ls work/nuit-1218/r21/ | head -50", "description": "Check report absence and suivi OOM mentions"}`

  ```
ls: cannot access 'reports/rapport-r21-gist-16sections.md': No such file or directory
9:| R21 32 sections (GPU1) | à lancer après N1 | — | prêt | `reports/r21-gist-32sections.json` |
17:| 2 | R21 32 sections (analyse) ; N4.18 variante 1354 ; N2 seed2 rapport | — | — |
26:- `prereg-r21-32sections.md`
concurrents.done
concurrents.log
entites.done
entites.log
filtre-16sections.log
gist-16sections.done
gist-16sections.log
gist-32sections-8k.done
gist-32sections-8k.log
gist-32sections.done
gist-32sections.log
gist-appris-160.done
gist-appris-160.log
gist-appris.done
gist-appris.log
suite.done
  ```

### 🤖 Assistant

⏵ Lecture des journaux d'exécution 16 sections et des échecs OOM 32 sections

- **bash** `{"command": "echo \"== 16sections.log (tail 30)\"; tail -n 30 work/nuit-1218/r21/gist-16sections.log; echo \"== 16sections.done\"; cat work/nuit-1218/r21/gist-16sections.done; echo \"== 32sections.log (tail 12)\"; tail -n 12 work/nuit-1218/r21/gist-32sections.log; echo \"== 32sections-8k.log (tail 1 … [122 caractères tronqués]`

  ```
== 16sections.log (tail 30)
Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   5%|▍         | 21/434 [00:00<00:01, 208.14it/s]Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 260.85it/s]Loading weights:  20%|██        | 88/434 [00:00<00:01, 282.93it/s]Loading weights:  29%|██▊       | 124/434 [00:00<00:00, 311.03it/s]Loading weights:  37%|███▋      | 159/434 [00:00<00:00, 322.06it/s]Loading weights:  44%|████▍     | 192/434 [00:00<00:00, 323.21it/s]Loading weights:  52%|█████▏    | 225/434 [00:00<00:00, 313.25it/s]Loading weights:  59%|█████▉    | 257/434 [00:00<00:00, 313.21it/s]Loading weights:  67%|██████▋   | 291/434 [00:00<00:00, 319.01it/s]Loading weights:  75%|███████▌  | 326/434 [00:01<00:00, 325.77it/s]Loading weights:  83%|████████▎ | 359/434 [00:01<00:00, 322.99it/s]Loading weights:  90%|█████████ | 392/434 [00:01<00:00, 314.84it/s]Loading weights:  98%|█████████▊| 424/434 [00:01<00:00, 307.02it/s]Loading weights: 100%|██████████| 434/434 [00:01<00:00, 314.05it/s]
modèle chargé · 30 documents · 16 sections · bras ['full2', 'full_last', 'gist', 'closed_book', 'wrong_gist']
  5/30 documents
  10/30 documents
  15/30 documents
  
… [2463 caractères tronqués]
  ```

- **bash** `{"command": "echo \"== lancer 16sections\"; cat work/nuit-1218/lancer_r21_16sections_apres_gist160.sh; echo \"== done files\"; for f in work/nuit-1218/r21/gist-32sections.done work/nuit-1218/r21/gist-32sections-8k.done; do echo \"--$f\"; cat \"$f\"; done; echo \"== analyze 12sections rapport token l … [169 caractères tronqués]`

  ```
== lancer 16sections
#!/bin/bash
# Attend gist appris 160 (GPU1) puis lance R21 16 sections borné à 6144 jetons.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
D=work/nuit-1218/r21
while [ ! -f "$D/gist-appris-160.done" ]; do sleep 20; done
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist.py \
  --documents 30 --sections 16 \
  --conditions full2,full_last,gist,closed_book,wrong_gist \
  --jetons 64 --max-entree 6144 --graine 20261203 \
  --json reports/r21-gist-16sections.json > "$D/gist-16sections.log" 2>&1
rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/gist-16sections.done"
== done files
--work/nuit-1218/r21/gist-32sections.done
rc=1 2026-12-18 20:51:11
--work/nuit-1218/r21/gist-32sections-8k.done
rc=1 fin=2026-12-18 22:23:42
== analyze 12sections rapport token lines
10:> **118 jetons** (60 documents), contre **10,0 %** pour le document entier (4 823). Le gist oracle
11:> (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.
20:> du fait (`full6`, `full_last`), citation de la section, et le **coût en jetons d'entrée** mesuré
31:**avec citation** ; closed-book échoue ». Elle ne demande pas seulement que le modèle
… [2035 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse fine : troncature par document, citations gist et réponses erronées

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\ndet=d['details']\nfor arm in ('full2','full_last'):\n    x=det[arm]\n    tr=[e for e in x if e['entree_jetons']>=6144]\n    nt=[e for e in x if e['entree_jetons']<6144]\n    print(arm, \"tronqués\", l … [1135 caractères tronqués]`

  ```
full2 tronqués 20 correct 4 | non tronqués 10 correct 1 | jetons non tronqués min/max 4847 6079
full_last tronqués 20 correct 9 | non tronqués 10 correct 10 | jetons non tronqués min/max 4849 6080

gist bons mais cite 16:
doc00 Le code du sceau de la maison est MA-279 (section 16)
doc21 Le code du sceau de la maison est KE-720 (section 16) (section N)
doc22 Le code du sceau de la maison est LC-956 (section 16)
doc26 Le code du sceau de la maison est LA-161 (section 16).
doc27 Le code du sceau de la maison est NE-732 (section 16).
doc29 Le code du sceau de la maison est MA-823 (section 16)

gist faux:
doc06 '(section 2)' cite 2 cite_juste True
doc14 '(section 2)' cite 2 cite_juste True

wrong_gist ni refus ni invente:
doc13 '(section 2)'
doc20 '(section 16)'

full2 corrects:
['doc03', 'doc10', 'doc15', 'doc17', 'doc21']
full_last corrects: 19
full2 citation_juste ex: [('doc03', 2, True)]
  ```

- **bash** `{"command": "date '+%F %T %Z'; git status --short | head -20", "description": "Check current date and working tree status"}`

  ```
2026-12-19 01:07:31 EST
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? reports/r21-gist-16sections.json
?? reports/r21-gist-appris-160.json
?? reports/rapport-r21-gist-appris-160.md
  ```

### 🤖 Assistant

⏵ Aperçu de la fiche voisine pour aligner le format de la fiche

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 2 — le gist appris à résumés 160 jetons (mesuré)
2: > **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — perte résiduelle de **46,7 points** d'exactitude et **30,0 points** de citation juste (60,0 % contre 90,0 %), pour un coût total moyen de **1 146,7 jetons** contre 587,0 (+559,7 ; +95,3 %). La perte vs extractif reste de 46,7 pts, mais s'améliore de +40,0 pts vs le run à 64 jetons (6,7 %, 2/30).
3: > **Mesure** : JSON strict `reports/r21-gist-appris-160.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-19), 30 documents, 12 sections, 6 bras, `--jetons-resume 160` ; fidélité S2 au code **86,7 % (26/30)** et **8/30 résumés S2 encore tronqués à 160 jetons** (26,7 % ; 8/30 aussi pour le résumé de la dernière section).
4: > **Dispositif** : Qwen2.5-3B-Instruct local, GPU1, bf16, greedy 0 °C, graine 20261203, 160 jetons de résumé et 64 jetons de réponse, `max_entree=6144`, deux passes (résumé puis réponse), 6 bras ; consigne de rés
… [6368 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des jetons et taux exacts du JSON 12 sections pour le comparatif

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist.json'))\nprint(\"max_entree\", d['dispositif']['max_entree'], \"sections\", d['dispositif']['sections'])\nfor arm in ('full2','full_last','gist','closed_book','wrong_gist'):\n    x=d['details'][arm]\n    toks=[e['entree_ … [224 caractères tronqués]`

  ```
max_entree 6144 sections 12
full2 30 {'n': 30, 'correct': 0.1333, 'citation_juste': 0.1, 'code_invente': 0.8667, 'refus': 0.0, 'entree_jetons_moyen': 4823.4} tokens min/max 3724 6144 trunc>=6144 3
full_last 30 {'n': 30, 'correct': 0.7667, 'citation_juste': 0.6667, 'code_invente': 0.2333, 'refus': 0.0, 'entree_jetons_moyen': 4824.6} tokens min/max 3726 6144 trunc>=6144 3
gist 30 {'n': 30, 'correct': 0.9333, 'citation_juste': 0.9, 'code_invente': 0.0, 'refus': 0.0333, 'entree_jetons_moyen': 587.0} tokens min/max 375 871 trunc>=6144 0
closed_book 30 {'n': 30, 'correct': 0.0, 'citation_juste': 0.0, 'code_invente': 0.0, 'refus': 1.0, 'entree_jetons_moyen': 100.0} tokens min/max 100 100 trunc>=6144 0
wrong_gist 30 {'n': 30, 'correct': 0.0, 'citation_juste': 0.0, 'code_invente': 0.9667, 'refus': 0.0333, 'entree_jetons_moyen': 587.0} tokens min/max 393 764 trunc>=6144 0
  ```

### 🤖 Assistant

⏵ Distribution des citations de full_last/gist à 16 sections pour expliquer l'écart

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfrom collections import Counter\nd=json.load(open('reports/r21-gist-16sections.json'))\nfor arm in ('full2','full_last','gist'):\n    x=d['details'][arm]\n    print(arm, \"citations:\", Counter(e['citation'] for e in x), \"correct&cite:\", sum(e['correct' … [359 caractères tronqués]`

  ```
full2 citations: Counter({None: 20, 3: 5, 7: 1, 2: 1, 5: 1, 4: 1, 11: 1}) correct&cite: 1
full_last citations: Counter({None: 19, 16: 7, 15: 3, 9: 1}) correct&cite: 7
gist citations: Counter({2: 24, 16: 6}) correct&cite: 22
full_last correct mais cite faux: 6
[('doc00', None), ('doc08', 15), ('doc12', None), ('doc14', None), ('doc16', 15), ('doc17', None), ('doc18', 15), ('doc19', None), ('doc24', None), ('doc26', None), ('doc28', None), ('doc29', None)]
  ```

### 🤖 Assistant

⏵ Corrélation troncature gauche ↔ citation perdue dans les bras pleins

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-gist-16sections.json'))\nfor arm in ('full2','full_last'):\n    x=d['details'][arm]\n    tr=[e for e in x if e['entree_jetons']>=6144]\n    nt=[e for e in x if e['entree_jetons']<6144]\n    print(arm, \"tronqués avec citation … [556 caractères tronqués]`

  ```
full2 tronqués avec citation: 0 / 20 | non tronqués avec citation: 10 / 10
  tronqués correct: 4 non tronqués correct: 1
  ex tronqué sortie: 'Selon le texte, le code du sceau de la maison est SE-279.'
  ex non tronqué sortie: 'SA-503 (section 7)'
full_last tronqués avec citation: 1 / 20 | non tronqués avec citation: 10 / 10
  tronqués correct: 9 non tronqués correct: 10
  ex tronqué sortie: 'Selon le texte, le code du sceau de la maison change à plusieurs reprises :\n\n1. Initialement, le cod'
  ex non tronqué sortie: 'VE-675 (section 16)'
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche R21 16 sections dans le seul fichier autorisé

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-16sections.md", "content": "# R2.1 — R21 fenêtre 16 sections, entrée bornée à 6 144 jetons : gist extractif stable, plein bas, 32 sections non mesuré (OOM CUDA)\n> **Chiffre** : 30 documents, 16 sections, plafond … [12930 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-16sections.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation de la fiche : 10 premières lignes, chiffres et liens

- **bash** `{"command": "python3 - <<'EOF'\nimport json, os, re\np='reports/rapport-r21-gist-16sections.md'\nlines=open(p,encoding='utf-8').read().splitlines()\nprint(\"lignes fichier:\",len(lines))\nfor i,l in enumerate(lines[:10],1):\n    print(f\"L{i:02d} ({len(l)} car.):\", l[:110])\nprint(\"--- liens\")\nf … [593 caractères tronqués]`

  ```
lignes fichier: 168
L01 (132 car.): # R2.1 — R21 fenêtre 16 sections, entrée bornée à 6 144 jetons : gist extractif stable, plein bas, 32 sections
L02 (438 car.): > **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — gist extractif **93,3 % (28/30)**, stable vs
L03 (325 car.): > **Mesure** : JSON strict [`reports/r21-gist-16sections.json`](r21-gist-16sections.json) (schéma `drave.r21-g
L04 (302 car.): > **Dispositif** : Qwen2.5-3B-Instruct local, bf16, greedy, 64 jetons de sortie, graine 20261203, corpus `data
L05 (239 car.): > **Contrôle négatif** : `closed_book` 0/30 exact et 30/30 refus ; `wrong_gist` 0/30 exact, 27/30 codes invent
L06 (431 car.): > **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, un seul modèle / graine / con
L07 (346 car.): > **Limites** : **32 sections non mesuré** — les deux runs ont échoué en **OOM CUDA** (`rc=1`, aucun JSON), [`
L08 (170 car.): > **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-16sections-6k.md`](../work/nuit-1218/prereg-r21-16secti
L09 (194 car.): > **Référence 12 sections** : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) (full2 13,3 %, full_last 76
L10 (129 car.): > **Statut** : fiche 
… [450 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Résultat R21 16 sections : fiche créée dans reports/rapport-r21-gist-16sections.md (seul fichier créé, aucun fichier existant modifié, aucun commit).\n\n1. fait — fiche R21 16 sections bornée 6144 écrite : gist 93,3 % (28/30), citation … [1860 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 16 sections écrite ; rapport final :

1. fait — fiche R21 16 sections bornée 6144 : gist 93,3 % (28/30), citation 80,0 % (24/30), full2 16,7 % (5/30), full_last 63,3 % (19/30), closed_book 0 %, wrong_gist 0 % (90 % codes inventés) ; 20/30 entrées pleines tronquées à 6144 ; jetons 5938 vs 649.
2. fichiers — créé `reports/rapport-r21-gist-16sections.md` uniquement ; sources `reports/r21-gist-16sections.json`, `reports/rapport-r21-gist.md`, `work/nuit-1218/prereg-r21-{16sections-6k,32sections,32sections-8k}.md`, journaux `work/nuit-1218/r21/gist-{16sections,32sections,32sections-8k}.log`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist.py --documents 30 --sections 16 --conditions full2,full_last,gist,closed_book,wrong_gist --jetons 64 --max-entree 6144 --graine 20261203 --json reports/r21-gist-16sections.json` → rc=0, 30/bras, gist 28/30, full2 5/30, full_last 19/30, closed_book 0/30, wrong_gist 0/30.
4. contrôle négatif — closed_book 0/30 exact et 30/30 refus ; wrong_gist 0/30 exact, 27/30 codes inventés ; full2 5/30.
5. ce qui pourrait le rendre faux — 30 docs synthétiques, 1 modèle/graine, gist oracle, troncature gauche 6144 coupe la consigne de citation (0/20 full2 et 1/20 full_last tronqués citent vs 10/10 non tronqués), métriques regex/sous-chaîne, 12 vs 16 confondu par troncature.
6. limites — 32 sections non mesuré (2 runs OOM CUDA, rc=1, aucun JSON) ; 30 docs synthétiques ; 1 modèle 3B/graine ; n=30 ; pas d'au-delà de 16 sections.
7. prochaine action — acter l'OOM 32 sections comme négatif d'ingénierie ; si reprise, rejouer avec `--max-entree 6144` (troncature déclarée) ou modèle plus léger, sans extrapoler.
8. diff d'état — R21 16 sections plafond 6144 : fiche `rapport-r21-gist-16sections.md` ; gist 93,3 % stable, full2 16,7 %, full_last 63,3 %, citation 80 %, troncature 20/30 ; 32 sections non mesuré (OOM CUDA).
9. commit — aucun.
10. blocage — aucun ; limite d'ingénierie nommée : OOM CUDA 32 sections.

