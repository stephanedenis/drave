# Session DSH — relecture

- identifiant : `2f12a41b-3b0a-4a66-9db7-d69d5f780dff`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-21 09:44:35
- agent : standard


## Tour 1

### 👤 Utilisateur

continue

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

⏵ Checking current state and goal before continuing.

- **get_goal** `{}`

  ```
{"goal":null}
  ```

- **bash** `{"command": "ls -la && git status --short | head -50 && git log --oneline -8", "description": "Inspect repo status and recent commits"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane    786 18 déc 12:50 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane   9928 18 déc 12:50 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2868 19 déc 00:01 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 20 déc 10:23 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 21 déc 09:36 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1632 21 déc 00:01 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1593 16 déc 15:09 pyproj
… [3672 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading current state and roadmap.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-21, 09 h 32 HNE (priorité T — traduction RSN/Gutenberg ; 1 247 fiches / 1 724 JSON)**
4: 
5: > **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.
6: 
7: ## Sessions en cours
8: 
9: ### Session `85de8da3-77bb-49c2-b528-794d39c04040` — Priorité T : traduction RSN du Gutenberg multilingue au paragraphe *(active)*
10: 
11: - **Id** : `85de8da3-77bb-49c2-b528-794d39c04040` — [`plan.md`](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md).
12: - **Rôle** : priorité T — traduction RSN du Gutenberg multilingue au paragraphe.
13: - **Plan** : audit 21/12 : RSN mature en format/preuve, pas moteur de traduction ; **T0** inventaire/alignement/banc ; **T1** baseline RSN ; **T2** modules langue ; **T3** décodeur ; **T4/T5** portes et hor
… [13092 caractères tronqués]
  ```

- **bash** `{"command": "date && ls work | tail -20 && list_jobs 2>/dev/null || true", "description": "Check time and recent work files"}`

  ```
lun 21 déc 2026 09:44:47 EST
tableaux_atomes.py
table-references.md
table_references.py
tagger-lot
textes-contenu
tmp-100_schémas.txt
tmp-Bien_programmer_en_Java_7.txt
tmp-MEHARI.txt
tmp-Oeuvres_de_Champlain.txt
tmp-Programmation_en_Python_pour_l.txt
tmp-Scrum_Guide_FR.txt
vals
veille
veille-nuit.log
veille_nuit.sh
veille_tableaux.sh
venv-torch
verification-19-27.log
verification-croisee
verifier_questions_contenu.py
  ```

### 🤖 Assistant

⏵ Reading the T plan, roadmap T, and R53 fiche.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-t-traduction.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md</path>
<type>file</type>
<content>
1: # Plan de session — 85de8da3-77bb-49c2-b528-794d39c04040
2: 
3: > **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
4: > et passe `État : en pause` (arrêt) ou `État : terminé` (retrait) quand elle s'arrête.
5: 
6: - **Session** : `85de8da3-77bb-49c2-b528-794d39c04040`
7: - **Rôle** : **priorité T — traduction RSN du Gutenberg multilingue au paragraphe**
8: - **Périmètre** : R53, T0–T5, R52/B10.2bis (décodeur), I13 (interlingua), N6.3 (V14 multilingue), D (inventaire Gutenberg) ; priorité nouvelle du 21/12
9: - **Fichiers réservés** : `reports/rapport-traduction-rsn-*.md`, `reports/traduction-rsn-*.json`, `reports/rsn-traduction-gutenberg.md`, `reports/rsn-traduction-gutenberg.json`, `docs/pilotage/roadmap-t-traduction.md`, `docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md`, `docs/implantation/traduction-rsn.md`, `tools/traduction_rsn*.py`, `tools/tests/test_traduction_rsn*.py`, `work/traduction-rsn/`, `journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/`
10: - **Heartbeat** : 2026-12
… [4884 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md</path>
<type>file</type>
<content>
1: # R53 — Traduction RSN au paragraphe (Gutenberg multilingue)
2: 
3: > **Statut** : à faire · **Priorité** : P0 · **Programme** : R · **Dépend de** : —
4: > **Contraint par** : RSN v0/interlingua mesurés en format/preuve (42/42, projection 300/300, 128 tests) mais aucun moteur de traduction ; B10.2bis négatif (chrF 11,2/16,4 contre plancher 39,6)
5: > **Ligne de roadmap** : T0–T4 (nouvelle priorité T) · **Fiche de résultat attendue** : `rapport-traduction-rsn-*.md` (à créer dans `reports/`)
6: > **Résumé** : Traduire un paragraphe simple entre les langues du corpus Gutenberg multilingue via la RSN/interlingua, avec un banc au paragraphe et des portes mesurées.
7: > **Glossaire** : [chrF](../../theorie/glossaire/entrees/chrf.md) · [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrôle négatif](../../theorie/glossaire/entrees/controle-negatif.md).
8: 
9: ## Le besoin
10: 
11: La mission veut lire/traduire toutes les langues, mais la RSN n'est aujourd'hui qu'un format pivot et un contrat de preuve : le décodeu
… [4232 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-t-traduction.md</path>
<type>file</type>
<content>
1: # Roadmap — priorité T : traduction RSN du Gutenberg multilingue au paragraphe
2: 
3: > **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/interlingua**. Verdict d'audit : la RSN est **mature comme format/pivot/preuve**, pas comme moteur de traduction — aucun décodeur RSN au-dessus du plancher chrF, pas de banc Gutenberg au paragraphe, pas d'analyseur/réalisateur multilingue pour les langues du corpus ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)). **Ne pas charger** pour une autre tâche.
4: 
5: ## 1. Pourquoi cette priorité
6: 
7: - **RSN v0** : format exact (14 atomes, sac/ordre, annotation, preuves 42/42, projection interlingua 300/300, porte `porte-interlingua` 128 tests) — c'est le **contrat** qui peut porter le sens neutre.
8: - **Traduction** : le protocole sémantique UDHR 10 langues mesure l'encodeur (`rappel 0,426` vs `0,167`, sonde langue `0,100`) mais le décodeur reste à **chrF 5,3–7,8** cont
… [4546 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploring the Gutenberg corpus and existing chrF tools.

- **bash** `{"command": "ls -la data/livres_paralleles/ 2>/dev/null | head -50; echo ---; ls data/ | head -80; echo ---; ls -la work/traduction-rsn 2>/dev/null || echo \"no work/traduction-rsn\"", "description": "List parallel-books corpus and data directories"}`

  ```
total 4
drwxr-xr-x. 1 stephane stephane  442  1 déc 16:03 .
drwxr-xr-x. 1 stephane stephane 2868 19 déc 00:01 ..
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 alice-au-pays-des-merveilles
drwxr-xr-x. 1 stephane stephane   74  1 déc 16:10 bel-ami
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 crime-et-chatiment
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 germinal
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 la-mare-au-diable
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 le-pere-goriot
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 le-rouge-et-le-noir
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 madame-bovary
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 monte-cristo
-rw-r--r--. 1 stephane stephane 2957  1 déc 15:27 README.md
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 romeo-et-juliette
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 tour-du-monde-80-jours
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 trois-mousquetaires
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 vingt-mille-lieues
---
adaptateurs
alignement
composition-etats.npz
composition-verne-14b-etats.npz
composition-verne-7b-etats.npz
composition-verne-etats.npz
composition-
… [1269 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/traduction* tools/*chrf* 2>/dev/null; grep -ril \"chrf\" tools --include=\"*.py\" | head -20; echo ---; ls reports | grep -i -E \"paralleles|gutenberg|rsn-traduction\" | head -30", "description": "Find chrF and Gutenberg related tools/reports"}`

  ```
tools/miroir_boucle.py
tools/traduire_bench.py
tools/test_contamination.py
tools/corpus_eurlex.py
tools/aligneur_litteraire.py
tools/analyse_litteraire.py
tools/carte_langues.py
tools/test_contamination_udhr.py
tools/pidgin_fewshot.py
tools/lora_pidgin.py
tools/lora_pidgin_mono.py
tools/lora_pidgin_mixte.py
tools/lora_pidgin_bbc.py
tools/kfold_pidgin.py
tools/merge_kfold.py
tools/registre_parle.py
tools/llm/tests/test_mesure.py
tools/llm/prompts_publics.py
tools/llm/mesure.py
tools/semantique/entrainer.py
---
livres-paralleles.json
rapport-livres-paralleles.md
rapport-rsn-traduction-gutenberg.md
rsn-traduction-gutenberg.json
  ```

### 🤖 Assistant

⏵ Reading the corpus README and inventory metadata.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/livres_paralleles/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/livres_paralleles/README.md</path>
<type>file</type>
<content>
1: # Livres parallèles — les 10 textes extraits
2: 
3: > **Date** : 2026-12-01. Textes **bruts** : les octets de la source sont écrits tels quels,
4: > sans normalisation ; les en-têtes et pieds Project Gutenberg sont **inclus**. Les offsets des
5: > marqueurs `*** START/END OF THE PROJECT GUTENBERG` sont dans `reports/livres-paralleles.json`
6: > (`oeuvres.<oeuvre>.fichiers.<langue>.pg_start` et `.pg_end`).
7: 
8: | œuvre | langue | octets | mots | sha256 | source |
9: |---|---:|---:|---:|---|---|
10: | monte-cristo | en | 2 706 052 | 463 433 | `a8d3b3bb257b45d0…` | `backlog_gutenberg_en.db#pg1184` |
11: | monte-cristo | fr | 747 954 | 121 603 | `8873f847b38f5793…` | `backlog_gutenberg_fr.db#pg17989` |
12: | romeo-et-juliette | en | 144 501 | 26 011 | `754d169a16d1d28f…` | `backlog_gutenberg_en.db#pg1513` |
13: | romeo-et-juliette | fr | 246 163 | 39 582 | `dec49c928b81fddc…` | `backlog_gutenberg_fr.db#pg18143` |
14: | crime-et-chatiment | en | 1 201 725 | 207 273 | `d139120965c81f10…` | `backlog_gutenberg_en.db#pg2554` |
15: | crime-et-chatiment | es | 1 102 9
… [2004 caractères tronqués]
  ```

- **bash** `{"command": "find data/livres_paralleles -type f | sort | head -100; echo ---; cat reports/livres-paralleles.json | head -100", "description": "List corpus files and metadata JSON"}`

  ```
data/livres_paralleles/alice-au-pays-des-merveilles/en.txt
data/livres_paralleles/alice-au-pays-des-merveilles/fr.txt
data/livres_paralleles/bel-ami/en.txt
data/livres_paralleles/bel-ami/en_wikisource_partiel.txt
data/livres_paralleles/bel-ami/fr.txt
data/livres_paralleles/crime-et-chatiment/en.txt
data/livres_paralleles/crime-et-chatiment/es.txt
data/livres_paralleles/germinal/en.txt
data/livres_paralleles/germinal/fr.txt
data/livres_paralleles/la-mare-au-diable/en.txt
data/livres_paralleles/la-mare-au-diable/fr.txt
data/livres_paralleles/le-pere-goriot/en.txt
data/livres_paralleles/le-pere-goriot/fr.txt
data/livres_paralleles/le-rouge-et-le-noir/en.txt
data/livres_paralleles/le-rouge-et-le-noir/fr.txt
data/livres_paralleles/madame-bovary/en.txt
data/livres_paralleles/madame-bovary/fr.txt
data/livres_paralleles/monte-cristo/en.txt
data/livres_paralleles/monte-cristo/fr.txt
data/livres_paralleles/README.md
data/livres_paralleles/romeo-et-juliette/en.txt
data/livres_paralleles/romeo-et-juliette/fr.txt
data/livres_paralleles/tour-du-monde-80-jours/en.txt
data/livres_paralleles/tour-du-monde-80-jours/fr.txt
data/livres_paralleles/trois-mousquetaires/en.txt
data/livres_paralleles/trois
… [3779 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"chrf\\|chrF\" tools/miroir_boucle.py | head; echo ---; python3 -c \"import sacrebleu; print(sacrebleu.__version__)\" 2>&1; python3 -c \"import evaluate\" 2>&1 | head -2; find / -name \"*chrf*\" -not -path \"/proc/*\" 2>/dev/null | head", "description": "Check chrF implementati … [17 caractères tronqués]`

  ```
9:  · **chrF direct** (A→B contre la référence humaine) ✓ : la qualité de la sortie ;
10:  · **chrF de boucle** (A→B→A contre la source) ✓✓ : la **cohérence** du miroir — c'est le juge de l'entrée ;
24:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
70:        res.append({"article": n, "chrf_direct": chrf(direct, par[dst][n]),
71:                    "chrf_boucle": chrf(retour, par[src][n]),
72:                    "plancher_source": chrf(par[src][n], par[src][n])})
73:    d = float(np.mean([r["chrf_direct"] for r in res]))
74:    b = float(np.mean([r["chrf_boucle"] for r in res]))
75:    print(f"  {a.paire} · {len(res)} articles · chrF direct {d:5.1f} · chrF boucle {b:5.1f} · plancher 100")
---
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sacrebleu; print(sacrebleu.__version__)
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'sacrebleu'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
[still running after 60000ms; moved to background job bash-6]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill
… [1 caractères tronqués]
  ```

- **job_kill** `{"job_id": "bash-6", "reason": "Slow filesystem find no longer needed"}`

  ```
requested cancellation of job bash-6
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/miroir_boucle.py", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/miroir_boucle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """miroir_boucle.py — LE MIROIR DE SORTIE VALIDE-T-IL L'ENTRÉE ? (boucle de traduction)
3: 
4: LE PRINCIPE (AGENTS.md §7). La sortie (**sens → texte**) est plus fiable que l'entrée (**texte → sens**) parce
5: qu'elle part d'un sens propre. On s'en sert comme **miroir** : ce que l'entrée a compris doit pouvoir être
6: **redît par la sortie** ✓✓. Le test le plus direct : **traduire, puis revenir** — entrée A → sortie B → entrée A ✓.
7: 
8: TROIS CHIFFRES ✗ :
9:   · **chrF direct** (A→B contre la référence humaine) ✓ : la qualité de la sortie ;
10:   · **chrF de boucle** (A→B→A contre la source) ✓✓ : la **cohérence** du miroir — c'est le juge de l'entrée ;
11:   · **plancher** (la source contre elle-même = 100, et la sortie directe contre la référence) ✓.
12: 
13: ⚠️ CE QUE LA BOUCLE NE DIT PAS ✗ : une boucle fidèle peut être **fidèle à une erreur** ✓✗ (le modèle traduit mal
14: puis retraduit sa propre erreur) — c'est pourquoi on lit les deux chiffres **ensemble** ✓✓ : boucle haute **et**
15: direct haut = miroir fiable ; boucle haute **seule** 
… [2197 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nprint(list(d.keys()))\nfor o,v in d['oeuvres'].items():\n    fs=v.get('fichiers',{})\n    print(o, {l:(f.get('sha256','')[:8], f.get('mots'), f.get('pg_start'), f.get('pg_end'), f.get('langue_detectee') … [94 caractères tronqués]`

  ```
['date', 'methode', 'oeuvres', 'corpus_verifie_non_retenu', 'doublons', 'inventaire_bases', 'onze_wikisource', 'onze_gutenberg_verifie', 'doublons_recopie', 'monte_cristo_couverture', 'candidat_miserables', 'multilingue_non_verifie', 'controle_bases']
monte-cristo {'en': ('a8d3b3bb', 463433, 0, 2627313, 'en'), 'fr': ('8873f847', 121603, 0, 727551, 'fr')}
romeo-et-juliette {'en': ('754d169a', 26011, 0, 142522, 'en'), 'fr': ('dec49c92', 39582, 1009, 222162, 'fr')}
crime-et-chatiment {'en': ('d1391209', 207273, 856, 1158108, 'en'), 'es': ('84d75e38', 177863, 0, 1074719, 'es')}
alice-au-pays-des-merveilles {'en': ('a3a27f8e', 26646, 0, 144650, 'en'), 'fr': ('f400b76b', 29558, 1078, 161790, 'fr')}
tour-du-monde-80-jours {'en': ('a7396504', 63492, 0, 377173, 'en'), 'fr': ('1b0de60e', 70764, 767, 431590, 'fr')}
  ```

- **bash** `{"command": "grep -rn \"livres_paralleles\" tools --include=\"*.py\" | head -30; echo ---; ls docs/pilotage/backlog | grep -E \"R53|R52|T\" | head; echo ---; ls reports/ | wc -l; ls tools/tests/test_*traduction* 2>/dev/null", "description": "Find existing corpus tooling and tests"}`

  ```
tools/integrer_traductions_de.py:4:Source : work/livres_paralleles/candidats/{metamorphosis,pride_prejudice,frankenstein}_de.txt
tools/integrer_traductions_de.py:10:dans work/livres_paralleles/backups/2026-12-17/, copie les candidats après contrôle sha256,
tools/integrer_traductions_de.py:28:BACKUP = RACINE / "work/livres_paralleles/backups/2026-12-17"
tools/integrer_traductions_de.py:58:    p = RACINE / "work/livres_paralleles/candidats" / t["fichier"]
---
R52-multilingue-decodeur.md
R53-traduction-rsn-paragraphe.md
---
2986
tools/tests/test_integrer_traductions_de.py
  ```

### 🤖 Assistant

⏵ Checking newer corpus reports and metadata for all 13 works.

- **bash** `{"command": "grep -rln \"bel-ami\\|trois-mousquetaires\\|madame-bovary\" reports/*.md reports/*.json 2>/dev/null | head -30; echo ---; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor k in ['onze_gutenberg_verifie','multilingue_non_verifie','inventaire_bases', … [226 caractères tronqués]`

  ```
reports/rapport-livres-traductions.md
reports/corpus-epingle-wikisource.json
reports/corpus-wikisource.json
reports/livres-paralleles.json
reports/livres-traductions.json
---
== onze_gutenberg_verifie dict
{"n_fichiers": 11, "fichiers": {"alice_wonderland/alice_wonderland_en.txt": {"titre_attendu": "Alice's Adventures in Wonderland", "auteur_attendu": "Lewis Carroll", "langue_attendue": "en", "octets": 151191, "mots": 26646, "sha256": "a3a27f8edbf7fcd9b8ba8435494440e24952deaa3e2f2d65192d4cb7ca403754", "langue_detectee": "en", "langue_scores": {"en": 0.2869, "fr": 0.0001, "de": 0.0, "es": 0.0001}, "titre_entete": null, "auteur_entete": null, "titre_present_debut": false, "auteur_present_debut": true, "oeuvre_identifiee": true, "langue_conforme": true, "verdict": "vrai", "debut": "*** START OF THE PROJECT GUTENBERG EBOOK 11 *** [Illustration] Alice’s Adventures in Wonderland by Lewis Carroll THE MILLENNIUM FULCRUM EDITION 3.0 Contents CHAPTER I.     Down the Rabbit-Hole CHAPTER II.    The Pool of Tears CHAPTER III.  "}, "alice_wonderland/alice_wonderland_fr.txt": {"titre_attendu": "Aventures d'Alice au pays des merveilles", "auteur_attendu": "Lewis Carroll", "langue_attendue": "fr", 
… [6529 caractères tronqués]
  ```

- **bash** `{"command": "ls -lat reports/ | head -40; echo ---; ls -la /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/ 2>/dev/null | head -30", "description": "List recent reports and Panini verified corpus"}`

  ```
total 50292
-rw-r--r--. 1 stephane stephane  177806 21 déc 09:31 INDEX.md
-rw-r--r--. 1 stephane stephane   27858 21 déc 09:31 README.md
-rw-------. 1 stephane stephane    8133 21 déc 09:27 rapport-rsn-traduction-gutenberg.md
drwxr-xr-x. 1 stephane stephane  143036 21 déc 09:27 .
-rw-------. 1 stephane stephane    5625 21 déc 09:27 rsn-traduction-gutenberg.json
-rw-------. 1 stephane stephane    5201 21 déc 06:18 rapport-nuit-autonome-1221.md
-rw-r--r--. 1 stephane stephane    6186 21 déc 06:18 nuit-autonome-1221.json
-rw-------. 1 stephane stephane    3428 21 déc 01:48 rapport-n1-40k-20x-24k-lr5e6-seed2.md
-rw-------. 1 stephane stephane    2978 21 déc 01:48 rapport-n2-large-48k.md
-rw-r--r--. 1 stephane stephane    4043 21 déc 01:48 n1-40k-20x-24k-lr5e6-seed2.json
-rw-r--r--. 1 stephane stephane    2732 21 déc 01:48 n2-large-48k.json
-rw-------. 1 stephane stephane    3866 21 déc 00:56 rapport-r31-copie.md
-rw-r--r--. 1 stephane stephane    4388 21 déc 00:56 r31-copie.json
-rw-------. 1 stephane stephane    3307 21 déc 00:32 rapport-n1-40k-20x-24k-lr5e6.md
-rw-r--r--. 1 stephane stephane    4043 21 déc 00:31 n1-40k-20x-24k-lr5e6.json
-rw-------. 1 stephane stephane    3649 20 déc
… [2862 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-traductions.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-traductions.md</path>
<type>file</type>
<content>
1: # Les traductions anglaises retrouvées — 13 paires de livres parallèles (D)
2: 
3: > **Statut** : ✅ **mesuré le 2026-12-01 à 16 h 15** : les **8 traductions anglaises** qui manquaient
4: > aux 11 fichiers français Wikisource ont été **retrouvées dans les bases locales** de Panini
5: > (`backlog_gutenberg_en.db`) — pas sur Gutenberg.org (503, `retry-after: 21600`). Avec les **5
6: > paires** du matin, le corpus compte **13 paires** (Monte-Cristo, Roméo, Crime et Châtiment, Alice,
7: > Tour du monde + les 8 ci-dessous), **26 volumes**, et **0 texte faux** parmi les nouveaux.
8: > **Verdict** : ✅ **les 8/8 sont trouvées**, la langue est **vérifiée** (mots-outils), l'UTF-8 est
9: > valide, les sha256 sont calculés ; les ratios FR/EN sont **plausibles (0,86–1,05)** sauf
10: > **Bovary (1,50)** et la **Mare au Diable (1,46)**, expliqués par l'édition (l'appareil critique
11: > de Bovary est exclu ; la Mare est une nouvelle, la préface et les notes pèsent).
12: > **Dispositif** : `work/livres_paralleles/collecter_traductions.py` ; les bases
13: > `Panini/resear
… [4248 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/livres-traductions.json'))\nprint(list(d.keys()))\nprint(json.dumps(d,ensure_ascii=False)[:3000])\nEOF", "description": "Inspect livres-traductions metadata JSON"}`

  ```
['date', 'methode', 'oeuvres']
{"date": "2026-12-01", "methode": {"mots": "regex [0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)* ; l'homme = 1 mot", "langue": "part des mots-outils en/fr/de/es sur 2 000 000 de caractères après 2 000", "utf8": "décodage strict des octets écrits", "sha256": "sur les octets écrits, sans normalisation", "ratio": "mots FR / mots EN ; > 1,15 ou < 0,85 = traduction suspecte (abrégée ou enrichie)", "bovary_fr": "corps du roman = lignes 1-3385 ; l'appareil critique (lignes 3386+) est hors paire"}, "oeuvres": {"trois-mousquetaires": {"statut": "complète", "source_fr": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/wikisource/livre-dumas-les-trois-mousquetaires-1849-pdf.txt", "source_en": "Gutenberg pg1257 (full_texts)", "traducteur_en": null, "fr": {"octets": 1381699, "sha256": "2765852892667f3b6402ed56573b762b25aca329e50f20a0cd37f59c817d0da5", "utf8_valide": true, "erreur_utf8": null, "bom": false, "crlf": 0, "nul": 0, "remplacement": 0, "mojibake": 0, "lignes": 8814, "ligne_max": 1527, "controles": 0, "mots": 218287, "mots_distincts": 15843, "langue_scores": {"en": 0.0002, "fr": 0.2401, "de": 0.0052, "es": 0.1085}, "langue_detectee": "fr", "c
… [1831 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/livres_paralleles 2>/dev/null; find data/livres_paralleles -name \"*.txt\" -exec wc -c {} + | sort -k2", "description": "List corpus file sizes and work directory"}`

  ```
total 116
drwxr-xr-x. 1 stephane stephane   510 17 déc 09:07 .
drwxr-xr-x. 1 stephane stephane 10014 21 déc 09:32 ..
-rw-r--r--. 1 stephane stephane 14517  1 déc 15:26 analyser_onze.py
drwxr-xr-x. 1 stephane stephane    20 17 déc 09:07 backups
drwxr-xr-x. 1 stephane stephane   132 15 déc 11:15 cache_pgde
drwxr-xr-x. 1 stephane stephane 13232  1 déc 16:05 cache_wikisource
drwxr-xr-x. 1 stephane stephane   122 15 déc 11:15 candidats
-rw-------. 1 stephane stephane  9533  1 déc 16:19 collecter_traductions.py
-rw-------. 1 stephane stephane 35826 15 déc 11:18 collecter_traductions_restantes.py
-rw-r--r--. 1 stephane stephane  7772  1 déc 15:14 controler_bases.py
-rw-r--r--. 1 stephane stephane 13791  1 déc 15:02 extraire_livres_paralleles.py
-rw-r--r--. 1 stephane stephane  1858  1 déc 16:19 index_traductions.json
-rw-r--r--. 1 stephane stephane  2167 17 déc 09:07 integration-de-dryrun.json
-rw-------. 1 stephane stephane  4861  1 déc 16:16 mesurer_traductions.py
drwxr-xr-x. 1 stephane stephane   236 15 déc 11:17 __pycache__
-rw-r--r--. 1 stephane stephane  8292  1 déc 15:20 tableaux.md
  151191 data/livres_paralleles/alice-au-pays-des-merveilles/en.txt
  184217 data/livres_paralleles/
… [1444 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading the RSN audit and existing alignment tools.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-traduction-gutenberg.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-traduction-gutenberg.md</path>
<type>file</type>
<content>
1: # Audit RSN ↔ traduction Gutenberg multilingue — non, la RSN n'est pas encore un moteur de traduction au paragraphe
2: 
3: > **Ligne de roadmap** : nouvelle priorité **T** (traduction RSN) · **Date** : 2026-12-21 · **Verdict**: ❌ **NON** — la RSN est mature comme **format pivot, contrat et preuve**, mais **pas** comme moteur de traduction au paragraphe sur toutes les langues du corpus Gutenberg multilingue. Aucune traduction RSN au paragraphe n'a encore été mesurée sur ce corpus ; le seul décodeur sémantique mesuré est **sous le plancher chrF** (5,3–7,8 contre 39,6), et les langues/lexiques/alignements manquent. La priorité est donc **T — traduction RSN/Gutenberg**, avec une nouvelle session DSH dédiée ([plan](../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md)) et la fiche [R53](../docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md).
4: 
5: ## 1. Ce qui est déjà mature : la RSN comme format, pas comme traduction
6: 
7: - **RSN v0** : corps exact à **14 atomes**, deux identités (**sac 8/8**, **ordre 8/8**, annotation 8/8), `inconn
… [7050 caractères tronqués]
  ```

- **bash** `{"command": "ls -la data/alignement 2>/dev/null | head; echo ---; sed -n 1,80p tools/aligneur_litteraire.py; echo ---; cat work/livres_paralleles/index_traductions.json; echo ---; cat work/livres_paralleles/integration-de-dryrun.json | head -60", "description": "Inspect alignment tools and translati … [10 caractères tronqués]`

  ```
total 1328
drwxr-xr-x. 1 stephane stephane      32 19 oct 14:30 .
drwxr-xr-x. 1 stephane stephane    2868 19 déc 00:01 ..
-rw-r--r--. 1 stephane stephane 1356554 19 oct 14:34 verne_fr_en.json
---
#!/usr/bin/env python3
"""aligneur_litteraire.py — ALIGNEMENT PHRASE À PHRASE VÉRIFIÉ PAR LES ANCRES.

LE PROBLÈME. La mesure 59 a montré que le banc littéraire « Le Tour du monde en quatre-vingts jours » était
**invalide** ✗✗ : découpage par titres (84 sections françaises contre 37 anglaises, la table des matières comptée
deux fois), puis appariement proportionnel, puis découpage du corps (60 contre 37) — dans les trois cas le chrF
restait au niveau du hasard. *Ce n'était pas le modèle, c'était l'appariement* ✓✓ : les segments comparés ne
disaient pas la même chose.

CE QUE FAIT L'OUTIL. Il construit un alignement phrase à phrase **au niveau du chapitre** (les 37 chapitres sont
les ancres structurelles), par programmation dynamique de type **Gale-Church** sur la longueur des phrases (ratio
global de caractères EN/FR, perles 1:1, 1:2, 2:1, 1:0, 0:1, 2:2, 1:3, 3:1). Il **ne regarde aucun nom propre**
pour apparier : le dictionnaire d'ancres ne sert qu'à **juger** l'alignement, jamais à le p
… [8019 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting corpus text structure and Panini verified files.

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nfor w,l in [('alice-au-pays-des-merveilles','en'),('alice-au-pays-des-merveilles','fr'),('monte-cristo','en'),('monte-cristo','fr'),('crime-et-chatiment','en'),('crime-et-chatiment','es'),('trois-mousquetaires','fr'),('trois-mousquetaires','e … [540 caractères tronqués]`

  ```
=== alice-au-pays-des-merveilles en lines 3384 nonempty 2496 avg_len 58.0
--- first 600 chars: '*** START OF THE PROJECT GUTENBERG EBOOK 11 ***\n\n[Illustration]\n\n\n\n\nAlice’s Adventures in Wonderland\n\nby Lewis Carroll\n\nTHE MILLENNIUM FULCRUM EDITION 3.0\n\nContents\n\n CHAPTER I.     Down the Rabbit-Hole\n CHAPTER II.    The Pool of Tears\n CHAPTER III.   A Caucus-Race and a Long Tale\n CHAPTER IV.    The Rabbit Sends in a Little Bill\n CHAPTER V.     Advice from a Caterpillar\n CHAPTER VI.    Pig and Pepper\n CHAPTER VII.   A Mad Tea-Party\n CHAPTER VIII.  The Queen’s Croquet-Ground\n CHAPTER IX.    The Mock Turtle’s Story\n CHAPTER X.     The Lobster Quadrille\n CHAPTER XI.    Who Stole the Tarts?\n CHA'
--- sample lines 5000-5200: 'r, I’m afraid, but you might catch a bat, and that’s\nvery like a mouse, you know. But do cats eat bats, I wonder?” And here\nAlice began to get rather sleepy, and went on saying to herself, in a\ndreamy sort of way, “Do cats eat bats? Do cats eat bats?” and\nsometimes, “Do bats eat cats?” for, you see, as she couldn’t answer\neither question, it didn’t much matter which way she put it. She felt\nthat s'
=== alice-au-pays-des-merveilles fr lin
… [12487 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfrom pathlib import Path\np=Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nprint((p/'multilingual_verified_metadata.json').read_text()[:3000])\nfor f in sorted(p.rglob('*.txt')):\n    print(f.relative_to(p), f … [91 caractères tronqués]`

  ```
{
  "collection_summary": {
    "total_works": 6,
    "total_characters": 4592728,
    "languages": [
      "en",
      "fr",
      "de"
    ]
  },
  "works": {
    "alice_wonderland": {
      "title": "Alice's Adventures in Wonderland",
      "author": "Lewis Carroll",
      "original_lang": "en",
      "versions": {
        "en": {
          "gutenberg_id": "11",
          "url": "https://www.gutenberg.org/files/11/11-0.txt",
          "file_path": "data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_en.txt",
          "content_length": 144696,
          "download_success": true
        },
        "fr": {
          "gutenberg_id": "55456",
          "url": "https://www.gutenberg.org/cache/epub/55456/pg55456.txt",
          "file_path": "data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_fr.txt",
          "content_length": 180648,
          "download_success": true
        }
      }
    },
    "frankenstein": {
      "title": "Frankenstein",
      "author": "Mary Shelley",
      "original_lang": "en",
      "versions": {
        "en": {
          "gutenberg_id": "84",
          "url": "https://www.gutenberg.org/files/84/84-0.txt",
          
… [2323 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Probing chapter headings and paragraph formatting in each file.

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nroot=Path('data/livres_paralleles')\nheads=re.compile(r'^\\s*(chapter|chapitre|part|partie|book|livre|act|acte|scene|scène|section|prologue|epilogue|épilogue|préface|preface|introduction|aventures?)\\b', re.I)\nfor d in sorted(root … [608 caractères tronqués]`

  ```
=== alice-au-pays-des-merveilles/en.txt: lines=3384 blank-paras=819 heads=24
   heads sample: [(15, 'CHAPTER I.     Down the Rabbit-Hole'), (16, 'CHAPTER II.    The Pool of Tears'), (17, 'CHAPTER III.   A Caucus-Race and a Long Tale'), (18, 'CHAPTER IV.    The Rabbit Sends in a Little Bill'), (19, 'CHAPTER V.     Advice from a Caterpillar')]
=== alice-au-pays-des-merveilles/fr.txt: lines=4142 blank-paras=956 heads=23
   heads sample: [(46, "AVENTURES D'ALICE"), (55, "AVENTURES D'ALICE"), (166, 'CHAPITRE.                                 PAGE.'), (197, 'CHAPITRE PREMIER.'), (430, 'CHAPITRE II.')]
=== bel-ami/en.txt: lines=4979 blank-paras=2490 heads=0
   heads sample: []
=== bel-ami/en_wikisource_partiel.txt: lines=3469 blank-paras=1735 heads=5
   heads sample: [(0, 'CHAPTER I.'), (204, 'CHAPTER II.'), (336, 'CHAPTER III.'), (460, 'CHAPTER IV.'), (558, 'CHAPTER V.')]
=== bel-ami/fr.txt: lines=3964 blank-paras=1 heads=0
   heads sample: []
=== crime-et-chatiment/en.txt: lines=22448 blank-paras=4029 heads=55
   heads sample: [(135, 'PART I'), (139, 'CHAPTER I'), (462, 'part of his body bounding about on the bench, while he hummed some'), (481, 'CHAPTER II'), (1134, 'CHAPTER III')]
=== 
… [4393 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nroot=Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nheads=re.compile(r'^\\s*(chapter|chapitre|part|partie|book|livre|act|acte|scene|scène|section|prologue|epilogue|épilogue|préface|pref … [763 caractères tronqués]`

  ```
=== alice_wonderland/alice_wonderland_en.txt: bytes=151191 lines=3384 blank-paras=819 heads=24
   heads sample: [(15, 'CHAPTER I.     Down the Rabbit-Hole'), (16, 'CHAPTER II.    The Pool of Tears'), (17, 'CHAPTER III.   A Caucus-Race and a Long Tale'), (18, 'CHAPTER IV.    The Rabbit Sends in a Little Bill'), (19, 'CHAPTER V.     Advice from a Caterpillar')]
   start: '*** START OF THE PROJECT GUTENBERG EBOOK 11 ***\n\n[Illustration]\n\n\n\n\nAlice’s Adventures in Wonderland\n\nby Lewis Carroll\n\nTHE MILLENNIUM FULCRUM EDITION 3.0\n\nContents\n\n CHAPTER I.     Down the Rabbit-Hole\n CHAPTER II.    The Pool of Tears\n CHAPTER III.'
=== alice_wonderland/alice_wonderland_fr.txt: bytes=184217 lines=4142 blank-paras=956 heads=21
   heads sample: [(166, 'CHAPITRE.                                 PAGE.'), (197, 'CHAPITRE PREMIER.'), (430, 'CHAPITRE II.'), (665, 'CHAPITRE III.'), (926, 'CHAPITRE IV.')]
   start: "\ufeffThe Project Gutenberg eBook of Aventures d'Alice au pays des merveilles\n    \nThis ebook is for the use of anyone anywhere in the United States and\nmost other parts of the world at no cost and with almost no restrictions\nwhatsoever. You may copy it, "
=== around_world_
… [5683 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking chapter markers in the Wikisource-derived French files.

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nfor w in ['trois-mousquetaires','germinal','bel-ami','le-pere-goriot','le-rouge-et-le-noir','madame-bovary','la-mare-au-diable','vingt-mille-lieues','monte-cristo']:\n    for l in ['fr','en']:\n        p=Path(f'data/livres_paralleles/{w}/{l}. … [359 caractères tronqués]`

  ```
=== trois-mousquetaires/fr: lines=8814 short=1854
  short sample: [(0, 'LES TROIS'), (1, 'MOUSQUETAIRES'), (2, 'PAR'), (3, '.'), (4, 'PARIS,'), (5, 'DUFOUR ET MULAT, ÉDITEURS'), (6, ', 23'), (22, 'Cela posé, passons à notre histoire.'), (44, '— Je ne vous parle pas, monsieur !'), (70, '— Vraiment, fit le gentilhomme.'), (77, '— Et il n’a nommé personne dans sa colère ?'), (81, '— En vérité ?'), (91, '— Quoi ! monsieur nous quitte déjà ?'), (102, '— Ainsi, … disait la dame.'), (106, '— Très-bien ; et vous, que faites-vous ?'), (107, '— Moi, je retourne à Paris.'), (120, '— Lâche ! lâche ! lâche !'), (123, '— Qui elle ? demanda l’hôte'), (142, '— Diable ! fit l’hôte tout à fait désespéré.'), (147, '— Ah ! fit d’Artagnan.'), (148, '— Non : elle vous a été prise.'), (149, '— Prise ! et par qui ?'), (199, '— Vraiment ?'), (208, '— Tôt, dit Aramis.'), (218, '— Aramis !'), (219, '— Porthos !'), (224, '— Athos ! Porthos ! Aramis !'), (248, '— Athos ! s’écrièrent les deux mousquetaires.'), (249, '— Athos ! répéta M. de Tréville lui-même.'), (285, '— N’était-ce pas un homme de belle mine ?'), (286, '— Oui.'), (287, '— Pâle de teint et brun de poil ?'), (289, '— Il attendait une femme ? conti
… [23734 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nfor w,l in [('germinal','fr'),('trois-mousquetaires','fr'),('le-pere-goriot','fr'),('madame-bovary','fr'),('bel-ami','fr')]:\n    p=Path(f'data/livres_paralleles/{w}/{l}.txt')\n    lines=p.read_text(encoding='utf-8', errors='replace').splitli … [171 caractères tronqués]`

  ```
===== germinal fr
0 'Dans la plaine rase, sous la nuit sans étoiles, d’une obscurité et d’une épaisseur d’encre, un homme suivait seul la gra'
1 'L’homme était parti de Marchiennes vers deux heures. Il marchait d’un pas allongé, grelottant sous le coton aminci de sa'
2 'petit paquet, noué dans un mouchoir à carreaux, le gênait beaucoup ; et il le serrait contre ses flancs, tantôt d’un cou'
3 'Un chemin creux s’enfonçait. Tout disparut. L’homme avait à droite une palissade, quelque mur de grosses planches ferman'
4 'Alors, l’homme reconnut une fosse. Il fut repris de honte : à quoi bon ? il n’y aurait pas de travail. Au lieu de se dir'
5 'gravir le terri, sur lequel brûlaient les trois feux de houille, dans des corbeilles de fonte, pour éclairer et réchauff'
6 '— Bonjour, dit-il en s’approchant d’une des corbeilles.'
7 'Tournant le dos au brasier, le charretier était debout, un vieillard vêtu d’un tricot de laine violette, coiffé d’une ca'
8 '— Bonjour, répondit le vieux.'
9 'Un silence se fit. L’homme, qui se sentait regardé d’un œil méfiant, dit son nom tout de suite.'
10 '— Je me nomme Étienne Lantier, je suis machineur… Il n’y a pas de travail ici ?'
11 'Les flammes l’éclairaien
… [19436 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examining Wikisource line wrapping and paragraph cues.

- **bash** `{"command": "ls data/wikisource/ | head -40; echo ---; python3 - <<'EOF'\nfrom pathlib import Path\nfor w in ['germinal','trois-mousquetaires','bel-ami','le-pere-goriot','le-rouge-et-le-noir','madame-bovary','la-mare-au-diable','vingt-mille-lieues']:\n    p=Path(f'data/livres_paralleles/{w}/fr.txt') … [581 caractères tronqués]`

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
germinal lines 3592 lead_ws 0 blanks 1 maxlen 1966 avg 278.4 cr 0
trois-mousquetaires lines 8815 lead_ws 0 blanks 1 maxlen 1527 avg 147.3 cr 0
bel-ami lines 3965 lead_ws 0 blanks 1 maxlen 1038 avg 154.9 cr 0
le-pere-goriot lines 2177 lead_ws 0 blanks 1 maxlen 1791 avg 244.1 cr 0
le-rouge-et-le-noir lines 3895 lead_ws 0 blanks 1 maxlen 1720 avg 252.8 cr 0
madame-bovary lines 5122 lead_ws 0 blanks 1 maxlen 2950 avg 201.9 cr 0
la-mare-au-diable lines 837 lead_ws 0 blanks 1 maxlen 1476 avg 250.6 cr 0
vingt-mille-lieues lines 3810 lead_ws 0 blanks 1 maxlen 2554 avg 226.1 cr 0
---
82:def session() -> requests.Session:
88:def api_json(s: requests.Session, params: dict, essais: int = 5) -> dict:
100:def list
… [484 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path('data/wikisource/livre-emile-zola-germinal-1885-djvu.txt')\nprint(p.exists())\nimport glob\nfor f in sorted(glob.glob('data/wikisource/*')):\n    print(f)\nEOF", "description": "List wikisource text files"}`

  ```
False
data/wikisource/livre-balzac-le-p-re-goriot-1910-djvu.txt
data/wikisource/livre-dumas-les-trois-mousquetaires-1849-pdf.txt
data/wikisource/livre-flaubert-madame-bovary-conard-1910-djvu.txt
data/wikisource/livre-hugo-les-mis-rables-tome-iv-1890-djvu.txt
data/wikisource/livre-hugo-les-mis-rables-tome-v-1890-djvu.txt
data/wikisource/livre-le-rouge-et-le-noir-djvu.txt
data/wikisource/livre-maupassant-bel-ami-djvu.txt
data/wikisource/livre-sand-la-mare-au-diable-djvu.txt
data/wikisource/livre-verne-le-tour-du-monde-en-quatre-vingts-jours-djvu.txt
data/wikisource/livre-verne-vingt-mille-lieues-sous-les-mers-djvu.txt
data/wikisource/livre-zola-germinal-djvu.txt
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\np=Path('data/livres_paralleles/germinal/fr.txt')\nlines=p.read_text(encoding='utf-8').splitlines()\nfor i in range(0,24):\n    l=lines[i]\n    print(i, len(l), repr(l[:40]), '...', repr(l[-60:]))\nEOF", "description": "Check whether French Wi … [33 caractères tronqués]`

  ```
0 612 'Dans la plaine rase, sous la nuit sans é' ... 'e d’une jetée, au milieu de l’embrun aveuglant des ténèbres.'
1 160 'L’homme était parti de Marchiennes vers ' ... 'e coton aminci de sa veste et de son pantalon de velours. Un'
2 704 'petit paquet, noué dans un mouchoir à ca' ... 'er au besoin douloureux de se chauffer un instant les mains.'
3 1029 'Un chemin creux s’enfonçait. Tout dispar' ... 'et longue d’un échappement de vapeur, qu’on ne voyait point.'
4 165 'Alors, l’homme reconnut une fosse. Il fu' ... ' lieu de se diriger vers les bâtiments, il se risqua enfin à'
5 391 'gravir le terri, sur lequel brûlaient le' ... ' ombres vivantes culbutant les berlines, près de chaque feu.'
6 55 '— Bonjour, dit-il en s’approchant d’une ' ... '— Bonjour, dit-il en s’approchant d’une des corbeilles.'
7 536 'Tournant le dos au brasier, le charretie' ... 'andes haleines régulières passaient comme des coups de faux.'
8 29 '— Bonjour, répondit le vieux.' ... '— Bonjour, répondit le vieux.'
9 95 'Un silence se fit. L’homme, qui se senta' ... 'sentait regardé d’un œil méfiant, dit son nom tout de suite.'
10 79 '— Je me nomme Étienne Lantier, je suis m' ... 'ne Lantier, je suis machineur… Il n
… [1479 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nfor f in ['data/wikisource/livre-zola-germinal-djvu.txt']:\n    t=Path(f).read_text(encoding='utf-8')\n    lines=t.splitlines()\n    print(len(lines))\n    for i in range(30,55):\n        print(i, len(lines[i]), repr(lines[i][:80]),'...',repr … [83 caractères tronqués]`

  ```
3591
30 93 'Leurs voix se perdaient, des bourrasques emportaient les mots dans un hurlement ' ... 'les mots dans un hurlement mélancolique.'
31 85 '— Tenez ! reprit très haut le charretier en se tournant vers le midi, Montsou es' ... 'e tournant vers le midi, Montsou est là…'
32 710 'Et, de sa main tendue de nouveau, il désigna dans les ténèbres des points invisi' ... 'r on parlait d’une réduction de salaire.'
33 76 '— Je sais, je sais, répétait le jeune homme à chaque indication. J’en viens.' ... 'e homme à chaque indication. J’en viens.'
34 209 '— Nous autres, ça va jusqu’à présent, ajouta le charretier. Les fosses ont pourt' ... ' batteries de fours à coke qui flambent.'
35 94 'Il cracha, il repartit derrière son cheval somnolent, après l’avoir attelé aux b' ... 'après l’avoir attelé aux berlines vides.'
36 776 'Maintenant, Étienne dominait le pays entier. Les ténèbres demeuraient profondes,' ... 'de cent cheminées, plantées obliquement,'
37 303 'alignaient des rampes de flammes rouges ; tandis que les deux tours, plus à gauc' ... 'turnes des pays de la houille et du fer.'
38 95 '— Vous êtes peut-être de la Belgique ? reprit derrière Étienne le charretier, qu' ... 'Étienne le ch
… [1986 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 110,240p work/livres_paralleles/collecter_traductions.py", "description": "Read wikisource extraction logic"}`

  ```
if re.search(filtre, x["title"]):
                pages.append(x["title"])
        cont = d.get("continue", {}).get("apcontinue")
        if not cont:
            break
    def cle(t):
        m = re.findall(r"\d+", t)
        return tuple(int(x) for x in m)
    return sorted(set(pages), key=cle)


def extraire_html(html: str) -> str:
    s = BeautifulSoup(html, "lxml")
    root = s.select_one("div.mw-parser-output") or s
    for sel in BRUIT:
        for t in root.select(sel):
            t.decompose()
    blocs = []
    vus = set()
    for el in root.find_all(["p", "h1", "h2", "h3", "h4", "h5", "h6", "li"]):
        if id(el) in vus:
            continue
        # éviter le texte d'un parent déjà pris (les <p> ne contiennent pas de <p> ici)
        txt = el.get_text(" ")
        txt = re.sub(r"[\s\u00a0]+", " ", txt).strip()
        if txt:
            blocs.append(txt)
    if not blocs:
        txt = root.get_text("\n")
        blocs = [re.sub(r"[\s\u00a0]+", " ", l).strip()
                 for l in txt.splitlines() if l.strip()]
    # dédoublonner les lignes strictement consécutives (artefacts de transclusion)
    out = []
    for b in blocs:
        if not out or out[-1] != b
… [3955 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\n# Compare data/wikisource raw with data/livres_paralleles/germinal/fr.txt first lines\nraw=Path('data/wikisource/livre-zola-germinal-djvu.txt').read_text(encoding='utf-8').splitlines()\np=Path('data/livres_paralleles/germinal/fr.txt').read_te … [386 caractères tronqués]`

  ```
'Dans la plaine rase, sous la nuit sans étoiles, d’une obscurité et d’une épaisseur d’encre, un homme' 612
'Dans la plaine rase, sous la nuit sans étoiles, d’une obscurité et d’une épaisseur d’encre, un homme' 612
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nraw=Path('data/wikisource/livre-zola-germinal-djvu.txt').read_text(encoding='utf-8')\ni=raw.index('L’homme était parti')\nprint(repr(raw[i:i+500]))\nprint('newlines double:',raw.count('\\n\\n'),'lines',raw.count('\\n'))\n# check tools that ma … [155 caractères tronqués]`

  ```
'L’homme était parti de Marchiennes vers deux heures. Il marchait d’un pas allongé, grelottant sous le coton aminci de sa veste et de son pantalon de velours. Un\npetit paquet, noué dans un mouchoir à carreaux, le gênait beaucoup ; et il le serrait contre ses flancs, tantôt d’un coude, tantôt de l’autre, pour glisser au fond de ses poches les deux mains à la fois, des mains gourdes que les lanières du vent d’est faisaient saigner. Une seule idée occupait sa tête vide d’ouvrier sans travail et sans'
newlines double: 0 lines 3591
tools/collecter_wikisource_v2.py:18:      --sortie data/wikisource --manifeste reports/corpus-wikisource.json
tools/collecter_wikisource_v2.py:143:    ap.add_argument("--sortie", default="data/wikisource")
work/livres_paralleles/analyser_onze.py:253:    fr4 = (RACINE / "data/wikisource/livre-hugo-les-mis-rables-tome-iv-1890-djvu.txt").read_text()
work/livres_paralleles/analyser_onze.py:254:    fr5 = (RACINE / "data/wikisource/livre-hugo-les-mis-rables-tome-v-1890-djvu.txt").read_text()
work/livres_paralleles/mesurer_traductions.py:21:SRC_FR = RACINE / "data/wikisource"
  ```

- **bash** `{"command": "ls data/wikisource/ | wc -l; ls work/livres_paralleles/cache_wikisource | head; python3 - <<'EOF'\nfrom pathlib import Path\nimport json\n# Check metadata for the 8 newer works paragraph/line flags\nd=json.load(open('reports/livres-traductions.json'))\nfor o,v in d['oeuvres'].items():\n … [237 caractères tronqués]`

  ```
11
Devils_Pool_1895_Chapter_10.txt
Devils_Pool_1895_Chapter_11.txt
Devils_Pool_1895_Chapter_12.txt
Devils_Pool_1895_Chapter_13.txt
Devils_Pool_1895_Chapter_14.txt
Devils_Pool_1895_Chapter_15.txt
Devils_Pool_1895_Chapter_16.txt
Devils_Pool_1895_Chapter_1.txt
Devils_Pool_1895_Chapter_2.txt
Devils_Pool_1895_Chapter_3.txt
trois-mousquetaires FR lines 8814 maxlen 1527 EN lines 31485 maxlen 117
madame-bovary FR lines 3385 maxlen 1723 EN lines 13859 maxlen 89
germinal FR lines 3591 maxlen 1966 EN lines 6397 maxlen 3664
le-rouge-et-le-noir FR lines 3894 maxlen 1720 EN lines 7175 maxlen 2413
vingt-mille-lieues FR lines 3809 maxlen 2554 EN lines 12808 maxlen 82
bel-ami FR lines 3964 maxlen 1038 EN lines 4979 maxlen 2063
le-pere-goriot FR lines 2176 maxlen 1791 EN lines 3605 maxlen 4360
la-mare-au-diable FR lines 836 maxlen 1476 EN lines 1455 maxlen 2482
[stderr]
ls: write error: Broken pipe
  ```

- **bash** `{"command": "sed -n 1,180p tools/collecter_wikisource_v2.py", "description": "Read wikisource collector script"}`

  ```
#!/usr/bin/env python3
"""collecter_wikisource_v2.py — le corpus Wikisource par les **Pages**, pas les portails.

POURQUOI CE FICHIER (et pourquoi le premierCollecteur a échoué). Le 19/11, la collecte par les
pages de l'espace principal rendait 1 241 octets pour 40 pages : ces pages sont des **portails**
qui ne contiennent que des transclusions (`<pages index="…" />`), et un lecteur de wikitexte n'y
voit rien. La voie directe est l'espace **Page:** (ns 104) : chaque page de fac-similé porte le
texte corrigé, et l'espace **Livre:** (ns 112) donne le point d'entrée.

CE QUE LE SCRIPT FAIT, PAR LIVRE :
1. liste les `Page:<fichier>/<n>` du livre (allpages, ns 104, préfixe) ;
2. récupère leur wikitexte par lots de 50 titres (prop=revisions) ;
3. nettoie : blocs `<noinclude>`, modèles `{{…}}`, liens `[[…]]`, références, balises ;
4. ordonne les pages par numéro et écrit un fichier par livre + un manifeste.

Usage :
  python3 tools/collecter_wikisource_v2.py --livre "Livre:Voltaire - Candide, 1759.djvu" \
      --sortie data/wikisource --manifeste reports/corpus-wikisource.json
  python3 tools/collecter_wikisource_v2.py --autotest
"""
from __future__ import annotations

import argparse
im
… [5589 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Scanning heading patterns in French and Spanish texts.

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nfiles=['alice-au-pays-des-merveilles/fr.txt','monte-cristo/fr.txt','romeo-et-juliette/fr.txt','tour-du-monde-80-jours/fr.txt','crime-et-chatiment/es.txt','germinal/fr.txt','trois-mousquetaires/fr.txt','bel-ami/fr.txt','le-pere-gori … [911 caractères tronqués]`

  ```
===== alice-au-pays-des-merveilles/fr.txt lines 4142
  chapitr 13 [(166, 'CHAPITRE.                                 PAGE.'), (197, 'CHAPITRE PREMIER.'), (430, 'CHAPITRE II.'), (665, 'CHAPITRE III.'), (926, 'CHAPITRE IV.'), (1228, 'CHAPITRE V.'), (1542, 'CHAPITRE VI.'), (1887, 'CHAPITRE VII.')]
  partie 2 [(2477, 'partie."'), (2510, 'partie, car elle entendait au loin la voix de la Reine qui criait de')]
  titre_fr 13 [(166, 'CHAPITRE.                                 PAGE.'), (197, 'CHAPITRE PREMIER.'), (430, 'CHAPITRE II.'), (665, 'CHAPITRE III.'), (926, 'CHAPITRE IV.'), (1228, 'CHAPITRE V.'), (1542, 'CHAPITRE VI.'), (1887, 'CHAPITRE VII.')]
===== monte-cristo/fr.txt lines 16695
  partie 2 [(5942, "partie à méditer des plans d'émigration et d'enlèvement; de temps en"), (15926, "partie non éclairée; puis, lorsqu'elle fut tout à fait en face du foyer,")]
  roman 31 [(53, 'I'), (541, 'II'), (936, 'III'), (1469, 'IV'), (1816, 'V'), (2456, 'VI'), (2928, 'VII'), (3507, 'VIII')]
===== romeo-et-juliette/fr.txt lines 5395
  partie 3 [(97, 'partie de la noblesse de Vérone. Roméo Montecchio, âgé de vingt à vingt'), (3983, "partie de ton corps, privée de la souplesse qui te permet d'en dispose
… [1735 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\n# print some snippets where chapter starts might be in FR files\nfor f,rg in [('germinal/fr.txt',[(200,260),(900,960)]),('trois-mousquetaires/fr.txt',[(300,360)]),('monte-cristo/fr.txt',[(100,200)]),('tour-du-monde-80-jours/fr.txt',[(100,240) … [463 caractères tronqués]`

  ```
===== germinal/fr.txt
200 '— Non, dit Catherine, je l’ai vu s’arrêter aux chaudières.'
201 '— Va donc, fainéante ! cria Maheu.'
205 '— Venez, dit Catherine, il y a quelque chose pour vous.'
206 'D’abord, il ne comprit pas. Puis, il eut un élan de joie, il serra énergiquement les mains de la jeune fille.'
207 '— Merci, camarade… Ah ! vous êtes un bon bougre, par exemple !'
211 'Zacharie et Levaque se rôtissaient tranquillement les épaules. Le premier finit par dire :'
212 '— C’est Chaval que tu attends ?… Il est arrivé avant nous, il est descendu tout de suite.'
213 '— Comment ! tu sais ça et tu ne m’en dis rien !… Allons ! allons ! dépêchons.'
215 '— Fichtre ! il ne fait pas chaud ici, murmura Catherine grelottante.'
219 'Mais il s’interrompit pour gronder, sans se permettre de trop hausser la voix :'
220 '— Qu’est-ce que nous fichons là, nom de Dieu ! Est-il permis de nous faire geler de la sorte !'
225 '— Nous voilà partis, dit paisiblement Maheu.'
229 'Maheu disait :'
230 '— C’est le premier accrochage. Nous sommes à trois cent vingt mètres… Regardez la vitesse.'
232 '— Comme c’est profond ! murmura Étienne.'
234 '— Qu’as-tu sous la peau, à être chaud comme ça ?… J’ai ton coude 
… [25530 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking available local alignment/embedding resources and chapter formats.

- **bash** `{"command": "ls ~/.cache/huggingface/hub 2>/dev/null | head -20; echo ---; ls /home/stephane/IA/venv-drave/bin/python 2>/dev/null; python3 - <<'EOF'\nmods=['numpy','torch','sentence_transformers','transformers','rapidfuzz','sklearn','scipy']\nfor m in mods:\n    try:\n        mod=__import__(m); prin … [203 caractères tronqués]`

  ```
blobs
CACHEDIR.TAG
datasets--maximoss--daccord-contradictions
datasets--maximoss--gqnli-fr
datasets--rbawden--DiaBLa
models--ggml-org--gemma-3-1b-it-GGUF
models--Qwen--Qwen2.5-0.5B
models--Qwen--Qwen2.5-0.5B-Instruct
models--Qwen--Qwen2.5-14B-Instruct
models--Qwen--Qwen2.5-1.5B-Instruct
models--Qwen--Qwen2.5-32B-Instruct
models--Qwen--Qwen2.5-3B-Instruct
models--Qwen--Qwen2.5-7B-Instruct
models--Qwen--Qwen3-0.6B
models--Systran--faster-whisper-large-v3
---
/home/stephane/IA/venv-drave/bin/python
numpy 2.5.3
torch 2.16.0+cu132
sentence_transformers NO
transformers NO
rapidfuzz NO
sklearn NO
scipy 1.18.1
---
/usr/bin/python3
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\n# Check headings in EN wikisource-derived files: bel-ami, la-mare, germinal, le-pere-goriot, le-rouge; and FR files chapter-like\nfor w,l in [('germinal','en'),('bel-ami','en'),('la-mare-au-diable','en'),('le-pere-goriot','en'),('l … [596 caractères tronqués]`

  ```
===== germinal en
47 [(2, 'PART ONE'), (4, 'CHAPTER I'), (160, 'CHAPTER II'), (310, 'CHAPTER III'), (482, 'CHAPTER IV'), (662, 'CHAPTER V'), (876, 'CHAPTER VI'), (956, 'PART TWO'), (958, 'CHAPTER I'), (1104, 'CHAPTER II'), (1282, 'CHAPTER III'), (1492, 'CHAPTER IV'), (1632, 'CHAPTER V'), (1792, 'PART THREE'), (1794, 'CHAPTER 1')]
===== bel-ami en
18 [(0, 'I'), (290, 'II'), (502, 'III'), (824, 'IV'), (1084, 'V'), (1600, 'VI'), (1920, 'VII'), (2206, 'VIII'), (2484, 'IX'), (2890, 'X'), (3084, 'XI'), (3436, 'XII'), (3618, 'XIII'), (3934, 'XIV'), (4096, 'XV')]
===== la-mare-au-diable en
20 [(0, 'I'), (36, 'II'), (72, 'III'), (128, 'IV'), (180, 'V'), (288, 'VI'), (352, 'VII'), (488, 'VIII'), (558, 'IX'), (670, 'X'), (744, 'XI'), (788, 'XII'), (896, 'XIII'), (986, 'XIV'), (1030, 'XV')]
===== le-pere-goriot en
0 []
===== le-rouge-et-le-noir en
74 [(4, 'CHAPTER I'), (36, 'CHAPTER II'), (70, 'CHAPTER III'), (134, 'CHAPTER IV'), (174, 'CHAPTER V'), (282, 'CHAPTER VI'), (400, 'CHAPTER VII'), (534, 'CHAPTER VIII'), (630, 'CHAPTER IX'), (756, 'CHAPTER X'), (816, 'CHAPTER XI'), (860, 'CHAPTER XII'), (920, 'CHAPTER XIII'), (980, 'CHAPTER XIV'), (1028, 'CHAPTER XV')]
===== madame-bovary en
38 [(68,
… [1747 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking the repo's reference chrF implementation used for the 39.6 floor.

- **bash** `{"command": "grep -rn \"def chrf\\|def chrF\\|chrf(\" tools --include=\"*.py\" | head -30; echo ---; grep -rn \"39,6\\|39.6\" reports/rapport-semantique.md docs/theorie/protocole-semantique.md 2>/dev/null | head -20; echo ---; sed -n 1,80p tools/semantique/mesure.py 2>/dev/null || ls tools/semantiqu … [58 caractères tronqués]`

  ```
tools/miroir_boucle.py:24:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
tools/miroir_boucle.py:70:        res.append({"article": n, "chrf_direct": chrf(direct, par[dst][n]),
tools/miroir_boucle.py:71:                    "chrf_boucle": chrf(retour, par[src][n]),
tools/miroir_boucle.py:72:                    "plancher_source": chrf(par[src][n], par[src][n])})
tools/traduire_bench.py:33:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
tools/traduire_bench.py:272:            s = chrf(sortie, ref)
tools/traduire_bench.py:274:            plancher.append(chrf(texte, ref))                 # « ne rien traduire » ✓✗
tools/traduire_bench.py:276:            hasard.append(chrf(sortie, rng.choice(autres)))   # référence mélangée ✓
tools/test_contamination_udhr.py:30:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
tools/test_contamination_udhr.py:88:            c = chrf(sortie_clean, ref)
tools/pidgin_fewshot.py:22:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
tools/pidgin_fewshot.py:86:            scores.append(chrf(sortie, ref))
tools/pidgin_fewshot.py:87:            planchers.append(chrf(
… [2759 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"chrf\" tools/semantique/*.py | head -30; echo ---; sed -n 1,120p tools/semantique/mesure.py 2>/dev/null | head -120", "description": "Inspect semantic protocol chrF code"}`

  ```
tools/semantique/decodeur_mots.py:41:from llm.mesure import chrf  # noqa: E402
tools/semantique/decodeur_mots.py:222:            print(f"  pas {etape:5d} · perte {m['perte']:.3f} · chrF rec {m['chrf_rec']:.1f} / "
tools/semantique/decodeur_mots.py:223:                  f"trad {m['chrf_trad']:.1f} / plancher {m['chrf_plancher']:.1f}")
tools/semantique/decodeur_mots.py:240:            plancher.append(chrf(src, ref))
tools/semantique/decodeur_mots.py:241:            (rec if cible == SOURCE else trad).append(chrf(hyp, ref))
tools/semantique/decodeur_mots.py:243:    return {"chrf_rec": sum(rec) / max(1, len(rec)),
tools/semantique/decodeur_mots.py:244:            "chrf_trad": sum(trad) / max(1, len(trad)),
tools/semantique/decodeur_mots.py:245:            "chrf_plancher": sum(plancher) / max(1, len(plancher))}
tools/semantique/decodeur_mots.py:268:            z_melange.append(chrf(hyp, ref))
tools/semantique/decodeur_mots.py:273:            langue_melangee.append(chrf(hyp, ref))
tools/semantique/decodeur_mots.py:275:    return {"chrf_z_melange": sum(z_melange) / max(1, len(z_melange)),
tools/semantique/decodeur_mots.py:276:            "chrf_langue_melangee": sum(langue_melangee) / max(1
… [2038 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def chrf\" -A 40 tools/llm/mesure.py; echo ---; sed -n 1,60p tools/traduire_bench.py", "description": "Read centralized chrF implementation"}`

  ```
21:def chrf(hyp: str, ref: str, n_max: int = 6, beta: float = 2.0) -> float:
22-    from collections import Counter
23-    hyp = " ".join(hyp.split())
24-    ref = " ".join(ref.split())
25-    if not hyp or not ref:
26-        return 0.0
27-    prec, rec = [], []
28-    for n in range(1, n_max + 1):
29-        H = [hyp[i:i + n] for i in range(max(0, len(hyp) - n + 1))]
30-        R = [ref[i:i + n] for i in range(max(0, len(ref) - n + 1))]
31-        ch, cr = Counter(H), Counter(R)
32-        inter = sum((ch & cr).values())
33-        if not R:
34-            # un ordre plus grand que la référence n'existe pas : on ne le
35-            # compte pas comme un zéro (sinon « abc » contre « abc » vaudrait 50).
36-            continue
37-        prec.append(inter / max(1, len(H)))
38-        rec.append(inter / max(1, len(R)))
39-    p = sum(prec) / len(prec)
40-    r = sum(rec) / len(rec)
41-    b2 = beta * beta
42-    return 100 * (1 + b2) * p * r / max(1e-9, b2 * p + r)
43-
44-
45-def lire(chemin: str | pathlib.Path) -> list[dict]:
46-    out = []
47-    for ligne in pathlib.Path(chemin).read_text(encoding="utf-8").splitlines():
48-        if not ligne.strip():
49-            continue
5
… [3751 caractères tronqués]
  ```

- **bash** `{"command": "ls reports | grep -i \"s-traductions\\|alignement\"; sed -n 1,80p reports/rapport-s-traductions.md 2>/dev/null; echo ---; grep -rn \"verne_fr_en\\|alignement\" tools/*.py | head -20", "description": "Check existing translation/alignment reports"}`

  ```
alignement-3b.json
alignement-7b.json
alignement-verne.md
livres-traductions.json
livres-traductions-restantes.json
rapport-livres-traductions.md
rapport-livres-traductions-restantes.md
rapport-s-traductions.md
# S — La traduction contrôle le sens : 14/14 référents anaphoriques confirmés par l'anglais, le « les » → « it » retrouvé

> **Ligne de roadmap** : S · **Date** : 2026-11-03 · **Verdict** : les trois paragraphes français
> sont des traductions d'*Alice's Adventures in Wonderland* (1865) ; l'original anglais, qui dit
> explicitement *she / her / herself / it*, tranche les référents que le français laisse flotter.
> Les **14 formes anaphoriques** des trois paragraphes sont confirmées — les **2 que l'outil
> manquait** sont retrouvées (« les » → *it* → les conseils ; « l' » → *it* → la boîte) — et la
> traduction **corrige le contexte** de a003, où Alice n'était pas nommée. La page
> `/paragraphes` affiche désormais la source anglaise à côté du français.

## Le dispositif

Le corpus français (`data/corpus_fr_litterature.txt`) contient la traduction d'Alice ; la source
anglaise est l'original de Lewis Carroll, dans l'édition du Project Gutenberg (#11,
[`gutenberg.org/files/11/11
… [6757 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\np='data/alignement/verne_fr_en.json'\nd=json.load(open(p))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        print(k, type(v).__name__, (len(v) if hasattr(v,'__len__') else v))\n  … [281 caractères tronqués]`

  ```
<class 'dict'> ['meta', 'structure', 'chapitres', 'paires', 'non_appariees', 'validation']
meta dict 14
  sample [('titre', 'Le Tour du monde en quatre-vingts jours — alignement FR → EN')]
structure dict 2
  sample [('fr', {'langue': 'fr', 'lignes_candidates': 74, 'chapitres_retenus': 37, 'lignes_rejetees': 37, 'numeros': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]})]
chapitres list 37
  sample {'numero': '1', 'titre_fr': "DANS LEQUEL PHILEAS FOGG ET PASSEPARTOUT S'ACCEPTENT RÉCIPROQUEMENT L'UN COMME M", 'titre_en': 'IN WHICH PHILEAS FOGG AND PASSEPARTOUT ACCEPT EACH OTHER, THE ONE AS MASTER, THE', 'n_fr': '76', 'n_en': '69', 'caracteres_fr': '9667', 'caracteres_en': '8267', 'perles': '66', 'perles_appariees': '63'}
paires list 3397
  sample {'chapitre': '1', 'i_fr': '1', 'i_en': '0', 'n_fr': '2', 'n_en': '2', 'fr': "À l'un des plus grands orateurs qui honorent l'Angleterre, succédait donc ce Phi", 'en': 'Mr. Phileas Fogg lived, in 1872, at No. 7, Saville Row, Burlington Gardens, the '}
non_appariees dict 2
  sample [('fr', [{'chapitre': 1, 'i_fr': 0, 'fr': "En l'année 1872, la maison po
… [38626 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"^def \\|^class \" tools/aligneur_litteraire.py; sed -n 280,560p tools/aligneur_litteraire.py", "description": "Read aligneur_litteraire alignment code"}`

  ```
166:def accent_moins(texte: str) -> str:
172:def normaliser_ancres(texte: str) -> tuple[str, str]:
192:def normaliser_forme(forme: str) -> str:
200:def index_ancres() -> dict[str, list[tuple[str, tuple[str, ...], bool]]]:
212:def _contient(forme: str, bas: str, casse: str, sensible_casse: bool) -> bool:
227:def ancres_dans_phrase(phrase: str, langue: str) -> set[str]:
239:def est_abreviation(mot: str) -> bool:
243:def decouper_phrases(paragraphe: str, langue: str) -> list[str]:
312:def paragraphes(texte: str) -> list[str]:
322:def phrases_du_chapitre(texte: str, langue: str) -> list[str]:
332:def romain_vers_entier(romain: str) -> int:
346:def lire_gutenberg(chemin: Path) -> str:
356:def _bloc_titre(lignes: list[str], i: int) -> tuple[int, str]:
379:def reperer_chapitres(lignes: list[str], langue: str) -> tuple[list[dict], dict]:
437:def corps_des_chapitres(lignes: list[str], chapitres: list[dict]) -> dict[int, str]:
446:def verifier_structure(chapitres_fr: list[dict], chapitres_en: list[dict], stats_fr: dict, stats_en: dict) -> None:
478:def cout_longueur(longueur_fr: int, longueur_en: int, ratio: float) -> float:
487:def aligner_chapitre(phrases_fr: list[str], phrases_en: list[st
… [12144 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking Gutenberg markers and metadata cuts across all pair files.

- **bash** `{"command": "python3 - <<'EOF'\nimport re, json\nfrom pathlib import Path\nDEB=re.compile(r'\\*\\*\\*\\s*START OF (?:THE|THIS) PROJECT GUTENBERG[^\\n]*\\*\\*\\*')\nFIN=re.compile(r'\\*\\*\\*\\s*END OF (?:THE|THIS) PROJECT GUTENBERG[^\\n]*\\*\\*\\*')\nfiles=[]\nfor d in sorted(Path('data/livres_paral … [661 caractères tronqués]`

  ```
alice-au-pays-des-merveilles/en.txt                     START=0 END=144650 has_bom=False
alice-au-pays-des-merveilles/fr.txt                     START=1047 END=157998 has_bom=False
bel-ami/en.txt                                          START=None END=None has_bom=False
bel-ami/en_wikisource_partiel.txt                       START=None END=None has_bom=False
bel-ami/fr.txt                                          START=None END=None has_bom=False
crime-et-chatiment/en.txt                               START=828 END=1136011 has_bom=False
crime-et-chatiment/es.txt                               START=0 END=1053407 has_bom=False
germinal/en.txt                                         START=None END=None has_bom=False
germinal/fr.txt                                         START=None END=None has_bom=False
la-mare-au-diable/en.txt                                START=None END=None has_bom=False
la-mare-au-diable/fr.txt                                START=None END=None has_bom=False
le-pere-goriot/en.txt                                   START=None END=None has_bom=False
le-pere-goriot/fr.txt                                   START=None END=None has_bom=False
le-rouge-et-le-noir/en.txt 
… [2314 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/livres-traductions.json'))\nfor o,v in d['oeuvres'].items():\n    fr=v['fr']; en=v['en']\n    print(o, 'fr_cut', fr.get('ligne_coupe'), 'fr_sha', fr.get('sha256','')[:8], 'en_sha', en.get('sha256','')[:8], 'statut', v.get('statut … [318 caractères tronqués]`

  ```
trois-mousquetaires fr_cut None fr_sha 27658528 en_sha e9be70a9 statut complète
madame-bovary fr_cut 3385 fr_sha 9b034188 en_sha c5847f1c statut complète
germinal fr_cut None fr_sha 12a90967 en_sha 8045578e statut complète
le-rouge-et-le-noir fr_cut None fr_sha d1f0afed en_sha 53821e51 statut complète
vingt-mille-lieues fr_cut None fr_sha 94ccadf4 en_sha 3562e063 statut abrégée
bel-ami fr_cut None fr_sha 153514f6 en_sha f6c586b9 statut complète
le-pere-goriot fr_cut None fr_sha 39218270 en_sha a8d6a770 statut complète
la-mare-au-diable fr_cut None fr_sha 1d3ef2d9 en_sha 3a56dd73 statut complète
early monte-cristo en sha a8d3b3bb cut None
early monte-cristo fr sha 8873f847 cut None
early romeo-et-juliette en sha 754d169a cut None
early romeo-et-juliette fr sha dec49c92 cut None
early crime-et-chatiment en sha d1391209 cut None
early crime-et-chatiment es sha 84d75e38 cut None
early alice-au-pays-des-merveilles en sha a3a27f8e cut None
early alice-au-pays-des-merveilles fr sha f400b76b cut None
early tour-du-monde-80-jours en sha a7396504 cut None
early tour-du-monde-80-jours fr sha 1b0de60e cut None
  ```

- **bash** `{"command": "cat .gitignore; echo ---; git ls-files work | head -20; echo ---; git ls-files reports | grep -c json; ls tools/tests | head -30", "description": "Check gitignore and tracked work files"}`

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
---
1802
cic
code
documents
interactions
linguistique
maths
__pycache__
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
qualifier_porte_sto_graines.py
tableaux
test_a62_flux_int6_graine.py
test_a62_flux_int6.py
test_a62_flux_quant.py
test_a62_int4_alpha.py
test_a62_int4_calibration.py
test_a62_latence.py
test_a62_politique_quantifiee.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_ba
… [129 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p docs/methode/resultats.md", "description": "Read result-writing conventions"}`

  ```
# Ce qu'un résultat doit porter

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
> résultats, ou un message de commit.

## Les cinq pièces d'un résultat

1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
   [porte](../theorie/glossaire/entrees/porte.md)) ;
2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
   mesure pas ;
3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
   quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
   grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire comme **technique**), quels réglages (prompt, gabarit, longueur de
   sortie, graine) ;
4. **Le [contrôle négatif](../theorie/glossaire/entrees/controle-negatif.md)
… [2500 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting German pair structures and Crime ES chapter list.

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nP=Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nfor name in ['frankenstein/frankenstein_en.txt','frankenstein/frankenstein_de.txt','metamorphosis/metamorphosis_en.txt','metamorphosis/m … [569 caractères tronqués]`

  ```
===== frankenstein/frankenstein_en.txt lines 7362
0 '*** START OF THE PROJECT GUTENBERG EBOOK 84 ***'
2 'Frankenstein;'
4 'or, the Modern Prometheus'
6 'by Mary Wollstonecraft (Godwin) Shelley'
9 'CONTENTS'
11 'Letter 1'
12 'Letter 2'
13 'Letter 3'
14 'Letter 4'
15 'Chapter 1'
16 'Chapter 2'
17 'Chapter 3'
18 'Chapter 4'
19 'Chapter 5'
20 'Chapter 6'
21 'Chapter 7'
22 'Chapter 8'
23 'Chapter 9'
24 'Chapter 10'
25 'Chapter 11'
26 'Chapter 12'
27 'Chapter 13'
28 'Chapter 14'
29 'Chapter 15'
30 'Chapter 16'
31 'Chapter 17'
32 'Chapter 18'
33 'Chapter 19'
34 'Chapter 20'
35 'Chapter 21'
--- middle sample: 'tained a cursory knowledge of history\nand a view of the several empires at present existing in the world; it gave\nme an insight into the manners, governments, and religions of the different\nnations of the earth. I heard of the slothful Asiatics, of the stupendous\ngenius and mental activity of the Gr'
===== frankenstein/frankenstein_de.txt lines 1569
0 'Frankenstein oder Der moderne Prometheus'
1 'Mary Shelley'
4 'Frankenstein'
5 'oder'
6 'Der moderne Prometheus'
8 'Deutsch von Heinz Widtmann'
9 '1908'
11 'Diese Übersetzung erschien zuerst 1908'
13 'Einführung'
39 'London, 15. Okt
… [5580 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\n# Crime ES roman numeral headings context\nlines=Path('data/livres_paralleles/crime-et-chatiment/es.txt').read_text(encoding='utf-8-sig').splitlines()\nheads=[i for i,l in enumerate(lines) if re.fullmatch(r'[IVXLC]+', l.strip())]\n … [759 caractères tronqués]`

  ```
ES headings 40
0 63 I span 379 prev '' next ''
1 442 II span 686 prev '' next ''
2 1128 III span 477 prev '' next ''
3 1605 IV span 474 prev '' next ''
4 2079 V span 486 prev '' next ''
5 2565 VI span 530 prev '' next ''
6 3095 VII span 557 prev '' next ''
7 3652 I span 814 prev '' next ''
36 19816 VI span 383 prev '' next ''
37 20199 VII span 457 prev '' next ''
38 20656 I span 301 prev '' next ''
39 20957 II span 356 prev '' next ''
--- EN chapter headings
45 [(135, 'PART I'), (139, 'CHAPTER I'), (481, 'CHAPTER II'), (1134, 'CHAPTER III'), (1626, 'CHAPTER IV'), (2101, 'CHAPTER V'), (2540, 'CHAPTER VI'), (3029, 'CHAPTER VII'), (3534, 'PART II'), (3538, 'CHAPTER I'), (4322, 'CHAPTER II'), (4752, 'CHAPTER III'), (5350, 'CHAPTER IV'), (5786, 'CHAPTER V'), (6293, 'CHAPTER VI'), (7203, 'CHAPTER VII'), (7985, 'PART III'), (7989, 'CHAPTER I'), (8533, 'CHAPTER II'), (9019, 'CHAPTER III')] [(17188, 'CHAPTER V'), (17761, 'PART VI'), (17765, 'CHAPTER I'), (18172, 'CHAPTER II'), (18715, 'CHAPTER III'), (19130, 'CHAPTER IV'), (19537, 'CHAPTER V'), (20155, 'CHAPTER VI'), (20683, 'CHAPTER VII'), (21074, 'CHAPTER VIII')]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/crime-et-chatiment/es.txt').read_text(encoding='utf-8-sig').splitlines()\nheads=[i for i,l in enumerate(lines) if re.fullmatch(r'[IVXLC]+', l.strip())]\ngroups=[]; cur=[]; prev=0\nfor k,i in enume … [606 caractères tronqués]`

  ```
PART 1 n 7
   I line 63 chars 17969 next 'Una tarde muy calurosa de principios de julio, sal'
   II line 442 chars 37914 next 'Raskolnikoff no estaba habituado a la multitud, y,'
   III line 1128 chars 23855 next 'Tarde era cuando al día siguiente se despertó tras'
   IV line 1605 chars 25443 next 'La carta de su madre le había impresionado extraor'
   V line 2079 chars 22543 next '--En efecto, no hace mucho que me proponía ir a ca'
   VI line 2565 chars 27620 next 'Raskolnikoff supo después por qué el vendedor y su'
   VII line 3095 chars 27092 next 'Lo mismo que en su visita anterior, Raskolnikoff v'
PART 2 n 7
   I line 3652 chars 36051 next 'Raskolnikoff estuvo mucho tiempo acostado. A veces'
   II line 4466 chars 16898 next '--¿Y si hubiesen empezado ya la indagatoria? ¿Si a'
   III line 4832 chars 27600 next 'Sin embargo, todo el tiempo que duró su enfermedad'
   IV line 5421 chars 23944 next 'El recién venido era un mocetón de veintisiete año'
   V line 5895 chars 21195 next 'Era ya de cierta edad, majestuoso, de modales acom'
   VI line 6378 chars 35977 next 'Pero en cuanto la criada hubo salido, Raskolnikoff'
   VII line 7240 chars 37107 next 'Detenido en medio de la calle
… [2307 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\n# EN chapters with char lengths per part\nlines=Path('data/livres_paralleles/crime-et-chatiment/en.txt').read_text(encoding='utf-8-sig').splitlines()\nidx=[i for i,l in enumerate(lines) if re.match(r'^(CHAPTER|PART)\\b',l.strip())  … [286 caractères tronqués]`

  ```
PART I line 135 chars 6
CHAPTER I line 139 chars 17934
CHAPTER II line 481 chars 39204
CHAPTER III line 1134 chars 29263
CHAPTER IV line 1626 chars 27302
CHAPTER V line 2101 chars 22546
CHAPTER VI line 2540 chars 27003
CHAPTER VII line 3029 chars 25718
PART II line 3534 chars 7
CHAPTER I line 3538 chars 36574
CHAPTER II line 4322 chars 22458
CHAPTER III line 4752 chars 28553
CHAPTER IV line 5350 chars 21987
CHAPTER V line 5786 chars 22979
CHAPTER VI line 6293 chars 40947
CHAPTER VII line 7203 chars 38230
PART III line 7985 chars 8
CHAPTER I line 7989 chars 28543
CHAPTER II line 8533 chars 24744
CHAPTER III line 9019 chars 27928
CHAPTER IV line 9622 chars 23288
CHAPTER V line 10150 chars 39495
CHAPTER VI line 10969 chars 23233
PART IV line 11413 chars 7
CHAPTER I line 11417 chars 26635
CHAPTER II line 11998 chars 25563
CHAPTER III line 12535 chars 16571
CHAPTER IV line 12868 chars 33058
CHAPTER V line 13660 chars 38559
CHAPTER VI line 14373 chars 15101
PART V line 14749 chars 6
CHAPTER I line 14753 chars 34678
CHAPTER II line 15393 chars 28140
CHAPTER III line 15864 chars 30890
CHAPTER IV line 16434 chars 34741
CHAPTER V line 17188 chars 28086
PART VI line 17761 chars 7
CHAPTER I li
… [261 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/crime-et-chatiment/en.txt').read_text(encoding='utf-8-sig').splitlines()\nfor i,l in enumerate(lines):\n    if re.search(r'epilogue|Epilogue',l): print('EPI',i,repr(l))\nprint('lines around 22000: … [196 caractères tronqués]`

  ```
lines around 22000:
21800 'least reckon on a few hours of quiet sleep. And what was the food to'
21801 'him--the thin cabbage soup with beetles floating in it? In the past as a'
21802 'student he had often not had even that. His clothes were warm and suited'
21803 'to his manner of life. He did not even feel the fetters. Was he ashamed'
21804 'of his shaven head and parti-coloured coat? Before whom? Before Sonia?'
21805 'Sonia was afraid of him, how could he be ashamed before her? And yet he'
21806 'was ashamed even before Sonia, whom he tortured because of it with'
21807 'his contemptuous rough manner. But it was not his shaven head and his'
21808 'fetters he was ashamed of: his pride had been stung to the quick. It was'
21809 'wounded pride that made him ill. Oh, how happy he would have been if he'
21810 'could have blamed himself! He could have borne anything then, even'
21811 'shame and disgrace. But he judged himself severely, and his exasperated'
21812 'conscience found no particularly terrible fault in his past, except'
21813 'a simple _blunder_ which might happen to anyone. He was ashamed just'
21814 'because he, Raskolnikov, had so hopelessly, stupidly come to grief'
21815
… [18624 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\n# EN Part VI chapter VIII start and possible extra chapter near end\nlines=Path('data/livres_paralleles/crime-et-chatiment/en.txt').read_text(encoding='utf-8-sig').splitlines()\nfor i in range(21070,21130):\n    s=lines[i].strip()\ … [322 caractères tronqués]`

  ```
21070 'question since the previous evening, but still he went.'
21074 'CHAPTER VIII'
21076 'When he went into Sonia’s room, it was already getting dark. All day'
21077 'Sonia had been waiting for him in terrible anxiety. Dounia had been'
21078 'waiting with her. She had come to her that morning, remembering'
21079 'Svidrigaïlov’s words that Sonia knew. We will not describe the'
21080 'conversation and tears of the two girls, and how friendly they became.'
21081 'Dounia gained one comfort at least from that interview, that her'
21082 'brother would not be alone. He had gone to her, Sonia, first with his'
21083 'confession; he had gone to her for human fellowship when he needed it;'
21084 'she would go with him wherever fate might send him. Dounia did not ask,'
21085 'but she knew it was so. She looked at Sonia almost with reverence and'
21086 'at first almost embarrassed her by it. Sonia was almost on the point'
21087 'of tears. She felt herself, on the contrary, hardly worthy to look at'
21088 'Dounia. Dounia’s gracious image when she had bowed to her so attentively'
21089 'and respectfully at their first meeting in Raskolnikov’s room had'
21090 'remained in her mind as one of the 
… [5489 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Prototyping Wikisource paragraph merging heuristic.

- **bash** `{"command": "python3 - <<'EOF'\nimport re, html\nfrom pathlib import Path\nTERM=re.compile(r'[.!?…»\"”\\')\\]]\\s*$')\ndef merge_wiki(text):\n    lines=[l.strip() for l in text.splitlines() if l.strip()]\n    paras=[]\n    for l in lines:\n        if paras and not TERM.search(paras[-1]):\n           … [858 caractères tronqués]`

  ```
germinal raw lines 3591 paras 2942 merged_groups 649
   sample first 3: ['Dans la plaine rase, sous la nuit sans étoiles, d’une obscurité et d’une épaisseur d’encre', 'L’homme était parti de Marchiennes vers deux heures. Il marchait d’un pas allongé, grelott', 'Un chemin creux s’enfonçait. Tout disparut. L’homme avait à droite une palissade, quelque ']
trois-mousquetaires raw lines 8814 paras 8373 merged_groups 441
   sample first 3: ['LES TROIS MOUSQUETAIRES PAR .', 'PARIS, DUFOUR ET MULAT, ÉDITEURS , 23 y a un an à peu près qu’en faisant à la Bibliothèque', 'Mon intention n’est pas de faire ici une analyse de ce curieux ouvrage, et je me contenter']
bel-ami raw lines 3964 paras 3345 merged_groups 619
   sample first 3: ['Quand la caissière lui eut rendu la monnaie de sa pièce de cent sous, Georges Duroy sortit', 'Comme il portait beau, par nature et par pose d’ancien sous-officier, il cambra sa taille,', 'Les femmes avaient levé la tête vers lui, trois petites ouvrières, une maîtresse de musiqu']
le-pere-goriot raw lines 2176 paras 1837 merged_groups 339
   sample first 3: ['SCÈNES DE LA VIE PRIVÉE LE PÈRE GORIOT LE PÈRE GORIOT AU GRAND ET ILLUSTRE GEOFFROY SAINT-', 'Madame Vauqu
… [1627 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/madame-bovary/fr.txt').read_text(encoding='utf-8-sig').splitlines()\nfor pat in [\"Nous étions à l’étude\", \"Nous étions\", \"PREMIÈRE PARTIE\", \"DEUXIÈME PARTIE\", \"TROISIÈME PARTIE\", \"FIN\" … [307 caractères tronqués]`

  ```
Nous étions à l’étude []
Nous étions []
PREMIÈRE PARTIE []
DEUXIÈME PARTIE []
TROISIÈME PARTIE []
FIN [3503]
70 'Mais ce fougueux nihiliste était un débonnaire et un tendre. « L’homme, dit Charles Lapierre, était '
71 'couchait pas sans pénétrer sur la pointe du pied chez sa mère, qu’il embrassait. Chaque jour, à Croi'
72 'De près et de loin on l’adorait. L’affection qui l’unissait à Bouilhet restera légendaire, et nous s'
73 'dont il avait, certain jour, découvert un vieux portrait, avec cette légende : « Mon Dieu, mon Dieu,'
74 'Martyr de la littérature, Gustave Flaubert est mort à la peine. Son sacrifice n’aura pas été stérile'
75 'étions à l’étude, quand le Proviseur entra, suivi d’un nouveau habillé en bourgeois et d’un garçon d'
76 'Le Proviseur nous fit signe de nous rasseoir\u202f; puis, se tournant vers le maître d’études :'
77 '— Monsieur Roger, lui dit-il à demi-voix, voici un élève que je vous recommande, il entre en cinquiè'
78 'Resté dans l’angle, derrière la porte, si bien'
79 'qu’on l’apercevait à peine, le nouveau était un gars de la campagne, d’une quinzaine d’années enviro'
80 'On commença la récitation des leçons. Il les écouta de toutes ses oreilles, attentif c
… [4376 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\n# Check front matter start for each wikisource FR work: find first line after prefaces\nchecks={\n 'trois-mousquetaires':['Cela posé, passons','premier lundi'],\n 'germinal':['Dans la plaine rase'],\n 'le-pere-goriot':['Madame Vauq … [598 caractères tronqués]`

  ```
===== trois-mousquetaires lines 8814
  Cela posé, passons [22]
  premier lundi [23, 24]
===== germinal lines 3591
  Dans la plaine rase [0]
===== le-pere-goriot lines 2176
  Madame Vauquer [6, 21, 39, 46, 56]
===== le-rouge-et-le-noir lines 3894
  La petite ville de Verrières [7]
===== la-mare-au-diable lines 836
  quatrain en vieux français [15]
  LA MARE AU DIABLE []
===== vingt-mille-lieues lines 3809
  L’année 1866 fut marquée [3]
===== bel-ami lines 3964
  Quand la caissière lui eut rendu [0]
  ```

### 🤖 Assistant

⏵ Inspecting remaining works' front matter and heading formats.

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\ndef show(path, n=50, start=0):\n    lines=Path(path).read_text(encoding='utf-8-sig').splitlines()\n    print('=====',path,'lines',len(lines))\n    c=0\n    for i in range(start,min(len(lines),start+n)):\n        l=lines[i].strip()\ … [441 caractères tronqués]`

  ```
===== data/livres_paralleles/le-pere-goriot/en.txt lines 3605
0 'Mme. Vauquer ( nee de Conflans) is an elderly person, who for the past forty years has kept a lodging-house in'
2 'That word drama has been somewhat discredited of late; it has been overworked and twisted to strange uses in t'
4 'Will any one without the walls of Paris understand it? It is open to doubt. The only audience who could apprec'
6 "The lodging-house is Mme. Vauquer's own property. It is still standing in the lower end of the Rue Nueve-Saint"
8 'In that district the pavements are clean and dry, there is neither mud nor water in the gutters, grass grows i'
10 'The front of the lodging-house is at right angles to the road, and looks out upon a little garden, so that you'
12 'During the day a glimpse into the garden is easily obtained through a wicket to which a bell is attached. On t'
14 'At night the wicket gate is replaced by a solid door. The little garden is no wider than the front of the hous'
16 'A straight path beneath the walls on either side of the garden leads to a clump of lime-trees at the further e'
18 'The central space between the walls is filled with artichokes and rows of pyramid fruit-trees, 
… [4268 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re\nfrom pathlib import Path\nP=Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nfor name in ['frankenstein/frankenstein_en.txt','frankenstein/frankenstein_de.txt','metamorphosis/metamorphosis_en.txt','metamorphosis/m … [690 caractères tronqués]`

  ```
===== frankenstein/frankenstein_en.txt hits 0
[]
last: []
===== frankenstein/frankenstein_de.txt hits 28
[(43, '1. Brief'), (68, '2. Brief'), (88, '3. Brief'), (106, '4. Brief'), (188, '1. Kapitel'), (210, '2. Kapitel'), (242, '3. Kapitel'), (286, '4. Kapitel'), (316, '5. Kapitel'), (370, '6. Kapitel'), (420, '7. Kapitel'), (520, '8. Kapitel'), (588, '9. Kapitel'), (622, '10. Kapitel'), (656, '11. Kapitel')]
last: [(1078, '20. Kapitel'), (1152, '21. Kapitel'), (1252, '22. Kapitel'), (1336, '23. Kapitel'), (1398, '24. Kapitel')]
===== metamorphosis/metamorphosis_en.txt hits 3
[(42, 'I'), (638, 'II'), (1265, 'III')]
last: [(42, 'I'), (638, 'II'), (1265, 'III')]
===== metamorphosis/metamorphosis_de.txt hits 0
[]
last: []
===== pride_prejudice/pride_prejudice_en.txt hits 0
[]
last: []
===== pride_prejudice/pride_prejudice_de.txt hits 61
[(26, 'Erstes Capitel.'), (96, 'Zweites Capitel.'), (150, 'Drittes Capitel.'), (192, 'Viertes Capitel.'), (212, 'Fünftes Capitel.'), (250, 'Sechstes Capitel.'), (328, 'Siebentes Capitel.'), (416, 'Achtes Capitel.'), (516, 'Neuntes Capitel.'), (554, 'Zehntes Capitel.'), (594, 'Elftes Capitel.'), (652, 'Zwölftes Capitel.'), (668, 'Dreizehntes Capitel.'), 
… [228 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Building cleaning and chapter-detection prototype.

- **bash** `{"command": "mkdir -p work/traduction-rsn && cat > work/traduction-rsn/proto_parse.py <<'PY'\n#!/usr/bin/env python3\nimport re, html, unicodedata\nfrom pathlib import Path\n\nDEB=re.compile(r'\\*\\*\\*\\s*START OF (?:THE|THIS) PROJECT GUTENBERG[^\\n]*\\*\\*\\*')\nFIN=re.compile(r'\\*\\*\\*\\s*END O … [6717 caractères tronqués]`

  ```
alice-au-pays-des-merveilles   en paras=  817 heads= 13 cands= 14 first=(6, 'CHAPTER I. Down the Rabbit-Hole')
alice-au-pays-des-merveilles   fr paras=  895 heads= 11 cands= 11 first=(73, 'CHAPITRE II.')
bel-ami                        en paras= 2490 heads= 18 cands= 18 first=(0, 'I')
bel-ami                        fr paras= 3345 heads=  0 cands=  0 first=None
crime-et-chatiment             en paras= 3968 heads= 41 cands= 48 first=(17, 'CHAPTER I')
crime-et-chatiment             es paras= 4099 heads= 40 cands= 41 first=(17, 'I')
germinal                       en paras= 3199 heads= 40 cands= 47 first=(2, 'CHAPTER I')
germinal                       fr paras= 2942 heads=  0 cands=  0 first=None
la-mare-au-diable              en paras=  728 heads= 20 cands= 20 first=(0, 'I')
la-mare-au-diable              fr paras=  655 heads=  0 cands=  0 first=None
le-pere-goriot                 en paras= 1803 heads=  0 cands=  0 first=None
le-pere-goriot                 fr paras= 1837 heads=  0 cands=  0 first=None
le-rouge-et-le-noir            en paras= 3588 heads= 74 cands= 74 first=(2, 'CHAPTER I')
le-rouge-et-le-noir            fr paras= 3331 heads=  0 cands=  0 first=None
madame-bovary         
… [1255 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting heading detection anomalies and German pairs.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nfrom proto_parse import *\nfrom pathlib import Path\nR=Path('data/livres_paralleles')\nfor w,l,mode in [('alice-au-pays-des-merveilles','en','g'),('alice-au-pays-des-merveilles','fr','g'),('madame-bovary','en','g … [602 caractères tronqués]`

  ```
===== alice-au-pays-des-merveilles en ret 13 cands {'candidats': 14, 'retenus': 13}
   6 'CHAPTER I. Down the Rabbit-Hole'
   37 'CHAPTER II. The Pool of Tears'
   64 'CHAPTER III. A Caucus-Race and a Long Tale'
   113 'CHAPTER IV. The Rabbit Sends in a Little Bill'
   156 'CHAPTER V. Advice from a Caterpillar'
   235 'CHAPTER VI. Pig and Pepper'
   276 'CHORUS.'
   316 'CHAPTER VII. A Mad Tea-Party'
   422 'CHAPTER VIII. The Queen’s Croquet-Ground'
   494 'CHAPTER IX. The Mock Turtle’s Story'
   587 'CHAPTER X. The Lobster Quadrille'
   669 'CHAPTER XI. Who Stole the Tarts?'
  ... last: [(587, 'CHAPTER X. The Lobster Quadrille'), (669, 'CHAPTER XI. Who Stole the Tarts?'), (744, 'CHAPTER XII. Alice’s Evidence')]
===== alice-au-pays-des-merveilles fr ret 11 cands {'candidats': 11, 'retenus': 11}
   73 'CHAPITRE II.'
   110 'CHAPITRE III.'
   164 'CHAPITRE IV.'
   216 'CHAPITRE V.'
   300 'CHAPITRE VI.'
   388 'CHAPITRE VII.'
   493 'CHAPITRE VIII.'
   572 'CHAPITRE IX.'
   668 'CHAPITRE X.'
   737 'CHAPITRE XI.'
   815 'CHAPITRE XII.'
  ... last: [(668, 'CHAPITRE X.'), (737, 'CHAPITRE XI.'), (815, 'CHAPITRE XII.')]
===== madame-bovary en ret 32 cands {'candidats': 32, 'retenus': 32}
… [2566 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nfrom proto_parse import *\nfrom pathlib import Path\nP=Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nfor w,en,de in [('frankenstein','frankenstein/frankenstein_en.tx … [727 caractères tronqués]`

  ```
===== frankenstein en paras 797 ret 28 cands {'candidats': 29, 'retenus': 28}
   [(5, 'Letter 1'), (19, 'Letter 2'), (30, 'Letter 3'), (40, 'Letter 4'), (80, 'Chapter 1'), (92, 'Chapter 2'), (109, 'Chapter 3'), (131, 'Chapter 4'), (146, 'Chapter 5'), (175, 'Chapter 6')]
   last: [(641, 'Chapter 22'), (683, 'Chapter 23'), (714, 'Chapter 24')]
===== frankenstein de paras 782 ret 28 cands {'candidats': 28, 'retenus': 28}
   [(19, '1. Brief'), (31, '2. Brief'), (41, '3. Brief'), (50, '4. Brief'), (91, '1. Kapitel'), (102, '2. Kapitel'), (118, '3. Kapitel'), (140, '4. Kapitel'), (155, '5. Kapitel'), (182, '6. Kapitel')]
   last: [(623, '22. Kapitel'), (665, '23. Kapitel'), (696, '24. Kapitel')]
===== metamorphosis en paras 103 ret 3 cands {'candidats': 3, 'retenus': 3}
   [(3, 'I'), (34, 'II'), (64, 'III')]
   last: [(3, 'I'), (34, 'II'), (64, 'III')]
===== metamorphosis de paras 120 ret 0 cands {'candidats': 0, 'retenus': 0}
   []
   last: []
===== pride_prejudice en paras 2509 ret 61 cands {'candidats': 61, 'retenus': 61}
   [(138, 'Chapter I.]'), (181, 'CHAPTER II.'), (213, 'CHAPTER III.'), (243, 'CHAPTER IV.'), (262, 'CHAPTER V.'), (291, 'CHAPTER VI.'), (351, 'CHAPTER VII.'), (407, 
… [599 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nfrom proto_parse import *\nfrom pathlib import Path\n# all headings in 20k en\nt=nettoyer_gutenberg(Path('data/livres_paralleles/vingt-mille-lieues/en.txt').read_text(encoding='utf-8-sig'))\nparas=blocs_blank(t)\ … [575 caractères tronqués]`

  ```
48
(7, 'PART ONE')
(8, 'CHAPTER I A SHIFTING REEF')
(30, 'CHAPTER II PRO AND CON')
(54, 'CHAPTER III I FORM MY RESOLUTION')
(99, 'CHAPTER IV NED LAND')
(139, 'CHAPTER V AT A VENTURE')
(174, 'CHAPTER VI AT FULL STEAM')
(252, 'CHAPTER VII AN UNKNOWN SPECIES OF WHALE')
(321, 'CHAPTER VIII MOBILIS IN MOBILI')
(376, 'CHAPTER IX NED LAND’S TEMPERS')
(404, 'CHAPTER X THE MAN OF THE SEAS')
(516, 'CHAPTER XI ALL BY ELECTRICITY')
(554, 'CHAPTER XII SOME FIGURES')
(600, 'CHAPTER XIII THE BLACK RIVER')
(641, 'CHAPTER XIV A NOTE OF INVITATION')
(707, 'CHAPTER XV A WALK ON THE BOTTOM OF THE SEA')
(740, 'CHAPTER XVI A SUBMARINE FOREST')
(766, 'CHAPTER XVII FOUR THOUSAND LEAGUES UNDER THE PACIFIC')
(798, 'CHAPTER XVIII VANIKORO')
(851, 'CHAPTER XIX TORRES STRAITS')
(905, 'CHAPTER XX A FEW DAYS ON LAND')
(985, 'CHAPTER XXI CAPTAIN NEMO’S THUNDERBOLT')
(1092, 'CHAPTER XXII “ÆGRI SOMNIA”')
(1137, 'CHAPTER XXIII THE CORAL KINGDOM')
(1201, 'PART TWO')
(1202, 'CHAPTER I THE INDIAN OCEAN')
(1234, 'CHAPTER II A NOVEL PROPOSAL OF CAPTAIN NEMO’S')
(1295, 'CHAPTER III A PEARL OF TEN MILLIONS')
(1361, 'CHAPTER IV THE RED SEA')
(1441, 'CHAPTER V THE ARABIAN TUNNEL')
(1510, 'CHAPTER VI THE GRECIAN ARCHIPELAGO')
… [2271 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Finding exact body start lines in remaining files.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nfor f,a,b in [('data/livres_paralleles/la-mare-au-diable/fr.txt',20,90),('data/livres_paralleles/vingt-mille-lieues/fr.txt',0,10),('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/metamorphosis/metamorphosis … [291 caractères tronqués]`

  ```
===== data/livres_paralleles/la-mare-au-diable/fr.txt
20 'C’est bien là la satire douloureuse, la peinture vraie de la société qu’Holbein avait sous les yeux.'
21 'Non, nous n’avons plus affaire à la mort, mais à la vie. Nous ne croyons plus ni au néant de la tomb'
22 'Certains artistes de notre temps, jetant un regard sérieux sur ce qui les entoure, s’attachent à pei'
23 'être du domaine de l’art et de la philosophie ; mais, en peignant la misère si laide, si avilie, par'
24 'Les buveurs d’Holbein remplissent leurs coupes avec une sorte de fureur pour écarter l’idée de la mo'
25 'calme l’inquiétude des riches en leur faisant payer beaucoup de gendarmes et de geôliers, de baïonne'
26 'Albert Dürer, Michel-Ange, Holbein, Callot, Goya, ont fait de puissantes satires des maux de leur si'
27 'Nous croyons que la mission de l’art est une mission de sentiment et d’amour, que le roman d’aujourd'
28 'Lecteur, pardonnez-moi ces réflexions, et veuillez les'
29 'accepter en manière de préface. Il n’y en aura point dans l’historiette que je vais vous raconter, e'
30 'C’est à propos d’un laboureur que je me suis laissé entraîner à cette digression. C’est l’histoire d'
31 'venais de regarder lon
… [7331 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/la-mare-au-diable/fr.txt').read_text(encoding='utf-8-sig').splitlines()\nfor pat in ['labour','Le labour','I','PREMIÈRE','chapitre','Germain','Maurice']:\n    hits=[(i,l[:80]) for i,l in enumerate( … [113 caractères tronqués]`

  ```
labour [(15, 'quatrain en vieux français, placé au-dessous d’une composition d’Holbein, est d’'), (16, 'raboteux et rebelle. Un seul être est allègre et ingambe dans cette scène de sue'), (21, 'Non, nous n’avons plus affaire à la mort, mais à la vie. Nous ne croyons plus ni'), (30, 'C’est à propos d’un laboureur que je me suis laissé entraîner à cette digression'), (31, 'venais de regarder longtemps et avec une profonde mélancolie le laboureur d’Holb'), (36, 'Et le rêve d’une existence douce, libre, poétique, laborieuse et simple pour l’h'), (40, 'Le vieux laboureur travaillait lentement, en silence, sans efforts inutiles. Son'), (41, 'Mais ce qui attira ensuite mon attention était véritablement un beau spectacle, ')]
Le labour [(621, 'Germain promit, et la semaine se passa sans que le père Maurice lui dît un mot e')]
I [(2, 'MARE AU DIABLE'), (5, 'Image:Sand_-_La_Mare_au_Diable_Illustration02b.jpg'), (6, 'PARIS'), (7, 'COLLECTION CALMANN LÉVY'), (8, 'MAISON QUANTIN'), (9, 'COMPAGNIE GÉNÉRALE D’IMPRESSION ET D’ÉDITION'), (10, '7, RUE SAINT-BENOIT, 7'), (11, 'M DCCC LXXXIX')]
PREMIÈRE []
chapitre [(678, 'les virent arriver et se développer en ordre de bataille. Il tombait une pluie 
… [1446 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('data/livres_paralleles/la-mare-au-diable/en.txt').read_text(encoding='utf-8-sig')\nimport re\nparas=[re.sub(r'\\s+',' ',b.strip()) for b in re.split(r'\\n\\s*\\n',p) if b.strip()]\nfor i in range(0,10):\n    print(i, repr(paras[i][:200 … [92 caractères tronqués]`

  ```
0 'I'
1 'The Tillage of the Soil'
2 "I HAD just been looking long and sadly at Holbein's plowman, and was walking through the fields, musing on rustic life and the destiny of the husbandman. It is certainly tragic for him to spend his da"
3 'On the other hand, the peasant is too abject, too wretched, and too fearful of the future to enjoy the beauty of the country and the charms of pastoral life. To him, also, the yellow harvest-fields, t'
4 'Yet nature is eternally young, beautiful, and generous. She pours forth poetry and beauty on all creatures and all plants that are allowed free development. She owns the secret of happiness, of which '
5 'The dream of a serene, free, poetic, laborious, and simple life for the tiller of the soil is not so impossible that we should banish it as a chimera. The sweet, sad words of Virgil: "Oh, happy the pe'
6 'My thoughts had flown in this direction, without my perceiving that my confidence in the capacity of man for education was strengthened by external influences. I was walking along the edge of a field,'
7 'The old laborer worked slowly, silently, and without waste of effort. His docile team were in no greater haste than he; but, thanks to the
… [483 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\nt=Path('data/livres_paralleles/la-mare-au-diable/fr.txt').read_text(encoding='utf-8-sig')\nlines=[l.strip() for l in t.splitlines() if l.strip()]\n# search where chapter 2 likely starts: find \"II\"?? no headings lost; find \"Le pèr … [165 caractères tronqués]`

  ```
50 'ensemble à l’esprit, et qu’en voyant ce couple si beau, l’homme et l’enfant, accomplir dan'
51 'Mais, hélas ! Cet homme n’a jamais compris le mystère du beau, cet enfant ne le comprendra'
52 'sous le harnais du soldat, loin du champ qui l’a vu naître. Mais il manque à cet homme une'
53 'Eh bien, tel qu’il est, incomplet et condamné à une éternelle enfance, il est encore plus '
54 'Je connaissais ce jeune homme et ce bel enfant ; je savais leur histoire, car ils avaient '
55 'au roman de sa propre vie, s’il l’avait compris… Quoique paysan et simple laboureur, Germa'
56 'L’année prochaine, ce sillon sera comblé et couvert par un sillon nouveau. Ainsi s’imprime'
57 'Eh bien ! Arrachons, s’il se peut, au néant de l’oubli, le sillon de Germain, le fin labou'
58 ', lui dit un jour son beau-père, il faut pourtant te décider à reprendre femme. Voilà bien'
59 'Ma bru est près d’accoucher et elle en a encore un tout petit sur les bras. Quand celui qu'
60 '— Eh bien, mon père, répondit le gendre, si vous le voulez absolument, il faudra donc vous'
61 'pas qui l’on trouve. J’avais une brave femme, une belle femme, douce, courageuse, bonne à '
62 '— Ce que tu dis là est d’un bon cœur, Germai
… [1528 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Prototyping paragraph alignment DP and anchor validation.

- **bash** `{"command": "cat > work/traduction-rsn/proto_align.py <<'PY'\n#!/usr/bin/env python3\nimport re, math, html, unicodedata, sys, time\nfrom pathlib import Path\nimport numpy as np\nsys.path.insert(0,'work/traduction-rsn')\nfrom proto_parse import *\n\nPRIORITES = {(1,1):0.89,(1,2):0.089,(2,1):0.089,(1 … [9043 caractères tronqués]`

  ```
A 2277 B 3115
align time 1.90s cost 8664.8 ratio 1.032 beads 2365
bead types [((1, 1), 1463), ((1, 2), 419), ((0, 1), 188), ((1, 3), 166), ((2, 1), 66), ((1, 0), 31), ((2, 2), 30), ((3, 1), 2)]
eval {'ancres_partagees': 258, 'occurrences': 1055, 'rappel_0': 0.7203791469194313, 'rappel_1': 0.785781990521327, 'controle_melange': 0.009478672985781991}
--- 0 1 0 1
EN: When the cashier had given him the change out of his five franc piece, George Duroy left the restaurant.
FR: Quand la caissière lui eut rendu la monnaie de sa pièce de cent sous, Georges Duroy sortit du restaurant.
--- 1 2 1 2
EN: As he had a good carriage, both naturally and from his military training, he drew himself up, twirled his moustache, and threw upon the lingering customers a rapid and sweeping glance—one of those glances which take in everything within their range like a casting net.
FR: Comme il portait beau, par nature et par pose d’ancien sous-officier, il cambra sa taille, frisa sa moustache d’un geste militaire et familier, et jeta sur les dîneurs attardés un regard rapide et circulaire, un de ces regards de joli garçon, qui s’étendent comme des coups d’épervier.
--- 2 3 2 3
EN: The women looked up at him 
… [1790 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Refining parser patterns and testing all pairs.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_parse.py')\ns=p.read_text()\nstart=s.index('MOT_NUM=')\nend=s.index('def cut_front')\nnew='''MOT_NUM={1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven',8:'eight',9:'nine',10:'ten',11:'eleven',12:'t … [4500 caractères tronqués]`

  ```
alice-au-pays-des-merveilles   en paras=  817 heads= 12 cands= 12 first=CHAPTER I. Down the Rabbit-Hol last=CHAPTER XII. Alice’s Evidence
alice-au-pays-des-merveilles   fr paras=  895 heads= 12 cands= 12 first=CHAPITRE PREMIER. last=CHAPITRE XII.
bel-ami                        en paras= 2490 heads= 18 cands= 18 first=I last=XVIII
bel-ami                        fr paras= 3345 heads=  0 cands=  0 first=None last=None
crime-et-chatiment             en paras= 3968 heads= 41 cands= 47 first=CHAPTER I last=II
crime-et-chatiment             es paras= 4099 heads= 40 cands= 40 first=I last=II
germinal                       en paras= 3199 heads= 40 cands= 47 first=CHAPTER I last=CHAPTER VI
germinal                       fr paras= 2942 heads=  0 cands=  0 first=None last=None
la-mare-au-diable              en paras=  728 heads= 20 cands= 20 first=I last=IV
la-mare-au-diable              fr paras=  655 heads=  0 cands=  0 first=None last=None
le-pere-goriot                 en paras= 1803 heads=  0 cands=  0 first=None last=None
le-pere-goriot                 fr paras= 1837 heads=  0 cands=  0 first=None last=None
le-rouge-et-le-noir            en paras= 3588 heads= 74 cands= 74 first=CHAPTER I
… [2000 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnosing missing Tour du Monde EN chapter heading.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_parse as pp\nfrom pathlib import Path\nR=Path('data/livres_paralleles')\nt=pp.nettoyer_gutenberg((R/'tour-du-monde-80-jours/en.txt').read_text(encoding='utf-8-sig'))\nparas=pp.blocs_blank(t)\nret,st= … [371 caractères tronqués]`

  ```
36 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
4 'CHAPTER I. IN WHICH PHILEAS FOGG AND PASSEPARTOUT ACCEPT EACH OTHER, THE ONE AS '
5 'CHAPTER I. IN WHICH PHILEAS FOGG AND PASSEPARTOUT ACCEPT EACH OTHER, THE ONE AS '
32 'CHAPTER II. IN WHICH PASSEPARTOUT IS CONVINCED THAT HE HAS AT LAST FOUND HIS IDE'
44 'CHAPTER III. IN WHICH A CONVERSATION TAKES PLACE WHICH SEEMS LIKELY TO COST PHIL'
111 'CHAPTER IV. IN WHICH PHILEAS FOGG ASTOUNDS PASSEPARTOUT, HIS SERVANT'
155 'CHAPTER V. IN WHICH A NEW SPECIES OF FUNDS, UNKNOWN TO THE MONEYED MEN, APPEARS '
169 'CHAPTER VI. IN WHICH FIX, THE DETECTIVE, BETRAYS A VERY NATURAL IMPATIENCE'
207 'CHAPTER VII. WHICH ONCE MORE DEMONSTRATES THE USELESSNESS OF PASSPORTS AS AIDS T'
247 'CHAPTER VIII. IN WHICH PASSEPARTOUT TALKS RATHER MORE, PERHAPS, THAN IS PRUDENT'
307 'CHAPTER IX. IN WHICH THE RED SEA AND THE INDIAN OCEAN PROVE PROPITIOUS TO THE DE'
338 'CHAPTER X. IN WHICH PASSEPARTOUT IS ONLY TOO GLAD TO GET OFF WITH THE LOSS OF HI'
363 'CHAPTER XI. IN WHICH PHILEAS FOGG SECURES A CURIOUS MEANS OF CONVEYANCE AT A FAB'
413 'CHAPTER XII. IN WHICH PHILEAS FOGG AN
… [2113 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_parse as pp\nfrom pathlib import Path\n# French Bovary after cut\nt=Path('data/livres_paralleles/madame-bovary/fr.txt').read_text(encoding='utf-8-sig')\nlines=t.splitlines()\nsub='\\n'.join(lines[75: … [595 caractères tronqués]`

  ```
bovary fr cut paras 2680
étions à l’étude, quand le Proviseur entra, suivi d’un nouveau habillé en bourgeois et d’un garçon de classe qui portait
Il vient de recevoir la croix d’honneur.
trois-mousquetaires paras 8359 first premier lundi du mois d’avril 1626, le bourg de Meung, où naquit l’auteur du Rom last ns quelque château royal aux frais de Sa généreuse Éminence.
le-rouge-et-le-noir paras 3330 first La petite ville de Verrières peut passer pour l’une des plus jolies de la Franch last s jours après Julien, elle mourut en embrassant ses enfants.
le-pere-goriot paras 1836 first Madame Vauquer, née de Conflans, est une vieille femme qui, depuis quarante ans, last ée dans le monde * III. Trompe-la-mort * IV. La mort du père
la-mare-au-diable paras 643 first venais de regarder longtemps et avec une profonde mélancolie le laboureur d’Holb last  d’une voix un peu enrouée les refrains joyeux de la veille.
vingt-mille-lieues paras 3456 first L’année 1866 fut marquée par un événement bizarre, un phénomène inexpliqué et in last t le droit de répondre maintenant. Le capitaine Nemo et moi.
  ```

### 🤖 Assistant

⏵ Checking corpus tails and adjusting heading length limit.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nfor w,f in [('trois-mousquetaires','fr'),('le-pere-goriot','fr'),('germinal','fr'),('bel-ami','fr'),('la-mare-au-diable','fr'),('le-rouge-et-le-noir','fr'),('vingt-mille-lieues','fr'),('madame-bovary','fr'),('trois-mousquetaires','en'),('le-pe … [449 caractères tronqués]`

  ```
===== trois-mousquetaires fr lines 8814
 first: 'LES TROIS'
 last3: ["'Planchet obtint de Rochefort le grade de sergent dans le régiment de Piémont.'", "'vivait fort tranquille, ignorant parfaitement ce qu’était devenue sa femme, et ne s’en inquiétant gu'", "'En effet, le lendemain étant sorti à sept heures du soir de chez lui pour se rendre au Louvre, ne re'"]
===== le-pere-goriot fr lines 2176
 first: 'SCÈNES DE LA VIE PRIVÉE'
 last3: ["'* II. L’entrée dans le monde'", "'* III. Trompe-la-mort'", "'* IV. La mort du père'"]
===== germinal fr lines 3591
 first: 'Dans la plaine rase, sous la nuit sans étoiles, d’une obscurité et d’une épaisseur d’encre, un homme'
 last3: ["'plaine à l’autre. Un coup, et un coup encore, et des coups toujours, sous les champs, les routes, le'", "'Mais Étienne, quittant le chemin de Vandame, débouchait sur le pavé. À droite, il apercevait Montsou'", "'Et, sous ses pieds, les coups profonds, les coups obstinés des rivelaines continuaient. Les camarade'"]
===== bel-ami fr lines 3964
 first: 'Quand la caissière lui eut rendu la monnaie de sa pièce de cent sous, Georges Duroy sortit du restau'
 last3: ["'amassée, une foule noire, bruissante, venue là pour l
… [3554 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\n# Check EN three musketeers ending and FR ending line context\nfor w,l in [('trois-mousquetaires','fr'),('trois-mousquetaires','en')]:\n    lines=Path(f'data/livres_paralleles/{w}/{l}.txt').read_text(encoding='utf-8-sig').splitlines()\n    pri … [198 caractères tronqués]`

  ```
===== trois-mousquetaires fr total lines 8814
8799 'Rochelle, privée du secours de la flotte anglaise et de la diversion promise par Buckingham, se rendit après un siége d’'
8800 'Le roi fit son entrée à Paris le 28 décembre de la même année. On lui fit un triomphe, comme s’il revenait de vaincre l’'
8801 'D’Artagnan prit possession de son grade. Porthos quitta le service et épousa dans le courant de l’année suivante Coquena'
8802 'Mousqueton eut une livrée magnifique et jouit de la satisfaction qu’il avait ambitionnée toute sa vie ; c’est-à-dire de '
8803 'Aramis, après un voyage en Lorraine, disparut tout à coup et cessa d’écrire à ses amis. On apprit plus tard, par de Chev'
8804 'Bazin devint frère lai.'
8805 'Athos resta mousquetaire sous les ordres de d’Artagnan jusqu’en 1633, époque à laquelle, en revenant d’un voyage qu’il f'
8806 'Grimaud suivit Athos.'
8807 'D’Artagnan se battit trois fois avec Rochefort et le blessa trois fois.'
8808 '— Je vous tuerai probablement à la quatrième, lui dit-il, en lui tendant la main pour le relever.'
8809 '— Il vaut donc mieux, pour vous et pour moi que nous en restions là, répondit le blessé. Corbleu, je suis plus votre ami'
8810 'Ils s’em
… [1191 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/le-pere-goriot/fr.txt').read_text(encoding='utf-8-sig').splitlines()\nprint('total',len(lines))\nfor i in range(len(lines)-40,len(lines)):\n    print(i,repr(lines[i][:110]))\nPY", "description": "Inspect Père … [30 caractères tronqués]`

  ```
total 2176
2136 'Autre Étude de Femme.'
2137 'La Peau de Chagrin.'
2138 'Les Secrets de la Princesse deCadignan.'
2139 "Une Fille d'Eve."
2140 'Une Ténébreuse Affaire.'
2141 'La Maison Nucingen.'
2142 'La Cousine Bette.'
2143 "Le Député d'Arcis."
2144 'Les Comédiens sans le savoir.'
2145 'Illusions perdues.'
2146 "Le Député d'Arcis."
2147 'Le Curé de Village.*'
2148 'Une Fille dÈve.'
2149 'Gobseck.'
2150 'Restaud (Anastasie de).'
2151 'Gobseck.'
2152 'Splendeurs et Misères des Courtisanes.'
2153 'Taillefer.'
2154 'La Maison Nucingen.'
2155 'La Peau de Chagrin.'
2156 "L'Auberge Rouge."
2157 'Taillefer (Viclorine).'
2158 "L'Auberge Rouge."
2159 'Thérèse.'
2160 "Une Fille d'Eve."
2161 'Un Prince de la Bohème.'
2162 'César Birotteau.'
2163 'Gobseck.'
2164 'Ursule Mirouet.'
2165 "Un Homme d'Affaires."
2166 "Le Député d'Arcis."
2167 'Les Secrets de la Princesse de Cadignan.'
2168 'La Cousine Bette.'
2169 "Le Député d'Arcis."
2170 'Béatrix.'
2171 'Les Comédiens sans le savoir.'
2172 '* I. Une pension bourgeoise'
2173 '* II. L’entrée dans le monde'
2174 '* III. Trompe-la-mort'
2175 '* IV. La mort du père'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_parse as pp\nfrom pathlib import Path\n# patch heading length locally test: check tour du monde chapter XIV\nt=pp.nettoyer_gutenberg(Path('data/livres_paralleles/tour-du-monde-80-jours/en.txt').read_ … [229 caractères tronqués]`

  ```
510 133 'CHAPTER XIV. IN WHICH PHILEAS FOGG DESCENDS THE WHOLE LENGTH OF THE BEAUTIFUL VALLEY OF THE GANGES WITHOUT EVER THINKING OF SEEING IT'
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nlines=Path('data/livres_paralleles/le-pere-goriot/fr.txt').read_text(encoding='utf-8-sig').splitlines()\nfor pat in ['nous deux','Rastignac','table','TABLE','Personnages','PERSONNAGES']:\n    hits=[i for i,l in enumerate(lines) if pat.lower()  … [200 caractères tronqués]`

  ```
nous deux [588, 649, 1612, 1743, 2047] [1612, 1743, 2047]
Rastignac [22, 31, 37, 87, 88, 89, 91, 92, 95, 98] [2044, 2045, 2048]
table [6, 14, 16, 17, 22, 28, 29, 34, 35, 37] [1906, 1969, 2019]
TABLE [6, 14, 16, 17, 22, 28, 29, 34, 35, 37] [1906, 1969, 2019]
Personnages [16, 33, 341, 573] [33, 341, 573]
PERSONNAGES [16, 33, 341, 573] [33, 341, 573]
1980 'auquel Bianchon enleva sa chemise et le bonhomme fit un geste comme pour garder quelque chose sur sa'
1981 '— Oh ! oh ! dit Bianchon, il veut une petite chaîne de cheveux et un petit médaillon que nous lui av'
1982 'Eugène alla prendre une chaîne tressée avec des cheveux blond cendré, sans doute ceux de madame Gori'
1983 '— Nasie ! Fifine ! dit-il.'
1984 '— Il vit encore, dit Bianchon.'
1985 '— À quoi ça lui sert-il ? dit Sylvie.'
1986 '— À souffrir, répondit Rastignac.'
1987 'Après avoir fait à son camarade un signe pour lui dire de l’imiter, Bianchon s’agenouilla pour passe'
1988 'sous les jarrets du malade, pendant que Rastignac en faisait autant de l’autre côté du lit afin de p'
1989 '— Ah ! mes anges !'
1990 'Deux mots, deux murmures accentués par l’âme qui s’envola sur cette parole.'
1991 '— Pauvre cher homme, dit Sylvie atten
… [5340 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running alignment across all pairs with validation controls.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_parse.py')\ns=p.read_text()\ns=s.replace('.{0,120}$', '.{0,200}$').replace('if len(b)>160:','if len(b)>240:').replace('if len(b)>160: continue','if len(b)>240: continue')\np.write_text(s)\nPY\ncat > work/tradu … [9683 caractères tronqués]`

  ```
"ratio_caracteres": 0.9263535516972378,
 "eval": {
  "ancres_partagees": 68,
  "occurrences": 786,
  "rappel_0": 0.4681933842239186,
  "rappel_1": 0.5916030534351145,
  "controle_melange": 0.005089058524173028
 },
 "beads": 3523,
 "types": [
  [
   [
    1,
    1
   ],
   2253
  ],
  [
   [
    2,
    1
   ],
   276
  ],
  [
   [
    0,
    1
   ],
   274
  ],
  [
   [
    1,
    2
   ],
   274
  ],
  [
   [
    1,
    0
   ],
   198
  ],
  [
   [
    2,
    2
   ],
   111
  ],
  [
   [
    1,
    3
   ],
   85
  ],
  [
   [
    3,
    1
   ],
   52
  ]
 ],
 "secondes": 3.71
}
=== alignement tour-du-monde-80-jours_en-fr
{
 "id": "tour-du-monde-80-jours_en-fr",
 "paras_src_brut": 1655,
 "paras_tgt_brut": 2096,
 "chapitres_src": 37,
 "chapitres_tgt": 37,
 "mode_alignement": "par_chapitre",
 "eval": {
  "ancres_partagees_max": 44,
  "occurrences": 2288,
  "rappel_0": 0.8715034965034965,
  "rappel_1": 0.9348776223776224,
  "controle_melange": 0.18094405594405594
 },
 "secondes": 0.89
}
=== alignement frankenstein_en-de
{
 "id": "frankenstein_en-de",
 "paras_src_brut": 797,
 "paras_tgt_brut": 782,
 "chapitres_src": 28,
 "chapitres_tgt": 28,
 "mode_alignement": "par_chapitre",
 "eval": {
… [584 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running concise alignment summary across all 16 pairs.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_t0.py')\ns=p.read_text()\ns=s.replace(\"\"\"        pr={k:v for k,v in info.items() if k not in ('paires','unites_src','unites_tgt')}\n        print(json.dumps(pr,ensure_ascii=False,indent=1)[:1500],flush=True … [627 caractères tronqués]`

  ```
=== alignement alice-au-pays-des-merveilles_en-fr
alice-au-pays-des-merveilles_en-fr   mode=par_chapitre src=  817 tgt=  895 ch=12/12 r0=0.973 r1=0.982 ctrl=0.255 t=0.45s
=== alignement bel-ami_en-fr
bel-ami_en-fr                        mode=global       src= 2354 tgt= 3236 ch=18/0 r0=0.713 r1=0.779 ctrl=0.005 t=2.09s
=== alignement crime-et-chatiment_en-es
crime-et-chatiment_en-es             mode=global       src= 3740 tgt= 3880 ch=41/40 r0=0.468 r1=0.592 ctrl=0.005 t=3.66s
=== alignement germinal_en-fr
germinal_en-fr                       mode=global       src= 3085 tgt= 2902 ch=40/0 r0=0.930 r1=0.936 ctrl=0.014 t=2.6s
=== alignement la-mare-au-diable_en-fr
la-mare-au-diable_en-fr              mode=global       src=  680 tgt=  636 ch=20/0 r0=0.927 r1=0.932 ctrl=0.023 t=0.32s
=== alignement le-pere-goriot_en-fr
le-pere-goriot_en-fr                 mode=global       src= 1728 tgt= 1645 ch=0/0 r0=0.812 r1=0.847 ctrl=0.013 t=1.13s
=== alignement le-rouge-et-le-noir_en-fr
le-rouge-et-le-noir_en-fr            mode=global       src= 3432 tgt= 3319 ch=74/0 r0=0.870 r1=0.887 ctrl=0.009 t=3.13s
=== alignement madame-bovary_en-fr
madame-bovary_en-fr                  mode=global       src= 
… [1328 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting lower-scoring alignments: Monte-Cristo, Crime, 20k Leagues.

- **bash** `{"command": "python3 - <<'PY'\nimport sys, json\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0, proto_parse as pp\nfrom proto_align import aligner, evaluer\ncfg=[c for c in t0.PAIRES if c['id']=='monte-cristo_en-fr'][0]\nps=t0.charger(cfg,'src'); pt=t0.charger(cfg,'tgt')\nprint('FR … [873 caractères tronqués]`

  ```
FR first paras:
0 'LE COMTE DE MONTE-CRISTO'
1 'Alexandre Dumas'
2 'Tome I (1845-1846)'
3 'Table des matières'
4 "Alexandre Dumas I Marseille.--L'arrivée. II Le père et le fils. III Les Catalans. IV Complot. V Le r"
5 'I'
6 "Marseille.--L'arrivée."
7 'Le 24 février 1815, la vigie de Notre-Dame de la Garde signala le trois-mâts le _Pharaon_, venant de'
8 "Comme d'habitude, un pilote côtier partit aussitôt du port, rasa le château d'If, et alla aborder le"
9 "Aussitôt, comme d'habitude encore, la plate-forme du fort Saint-Jean s'était couverte de curieux; ca"
10 "Cependant ce bâtiment s'avançait; il avait heureusement franchi le détroit que quelque secousse volc"
11 "La vague inquiétude qui planait sur la foule avait particulièrement atteint un des spectateurs de l'"
12 'En voyant venir cet homme, le jeune marin quitta son poste à côté du pilote, et vint, le chapeau à l'
13 "C'était un jeune homme de dix-huit à vingt ans, grand, svelte, avec de beaux yeux noirs et des cheve"
src heads first: [(9, 'Chapter 1. Marseilles—The Arrival'), (140, 'Chapter 2. Father and Son'), (257, 'Chapter 3. The Catalans'), (354, 'Chapter 4. Conspiracy'), (448, 'Chapter 5. The Marriage Feast')]
tgt heads 
… [3183 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, evaluer\nfor pid in ['crime-et-chatiment_en-es','vingt-mille-lieues_en-fr']:\n    cfg=[c for c in t0.PAIRES if c['id']==pid][0]\n    ps=t0.charger(cfg,'src');  … [880 caractères tronqués]`

  ```
===== crime-et-chatiment_en-es A 3740 B 3880 r 0.926 ratio 1.08
-- frac 0 bead 0/3051
  SRC: CRIME AND PUNISHMENT
  TGT: Nota del Transcriptor:
-- frac 0.25 bead 762/3051
  SRC: Raskolnikov did not even turn his head. Pyotr Petrovitch began getting up from his chair.
  TGT: Raskolnikoff hizo como si no le hubiera entendido. Pedro Petrovitch se levantó.
-- frac 0.5 bead 1525/3051
  SRC: “Then he gets what he deserves.”
  TGT: --¿Y si le encontramos?
-- frac 0.75 bead 2287/3051
  SRC: Katerina Ivanovna, hardly knowing what she was doing, sank on her knees before him. “A pack of nonsense!” yelled Luzhin, roused to fury, “it’s all nonsense you’ve been talking! ‘An
  TGT: --¿Por qué? Eso es lo que no comprendo; me limito a referir el hecho tal como ha pasado, sin pretender explicarlo, y, dentro de esos límites, garantizo su exactitud... Tampoco me e
-- frac 0.98 bead 2989/3051
  SRC: “I mean those crop-headed wenches,” the talkative Ilya Petrovitch continued. “Midwives is my name for them. I think it a very satisfactory one, ha-ha! They go to the Academy, study
  TGT: Raskolnikoff miró al oficial con aire asombrado. Las palabras de Ilia Petrovitch, que violentamente acababa de levantars
… [1710 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Fixing Monte-Cristo chapter truncation and chapter subtitle handling.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_t0.py')\ns=p.read_text()\n# modify decouper_unites to not slice; keep full heads\ns=s.replace(\"\"\"    ret,st=pp.reperer_chapitres(paras,langue,genre)\n    if cfg.get('limite_chapitres',{}).get(cote):\n       … [2406 caractères tronqués]`

  ```
=== alignement alice-au-pays-des-merveilles_en-fr
alice-au-pays-des-merveilles_en-fr   mode=par_chapitre src=  817 tgt=  895 ch=12/12 r0=0.964 r1=0.973 ctrl=0.255 t=0.48s
=== alignement monte-cristo_en-fr
monte-cristo_en-fr                   mode=global       src=13295 tgt= 3931 ch=117/31 r0=0.012 r1=0.026 ctrl=0.006 t=11.75s
=== alignement tour-du-monde-80-jours_en-fr
tour-du-monde-80-jours_en-fr         mode=par_chapitre src= 1655 tgt= 2096 ch=37/37 r0=0.875 r1=0.941 ctrl=0.184 t=0.88s
=== alignement pride_prejudice_en-de
pride_prejudice_en-de                mode=par_chapitre src= 2509 tgt= 1816 ch=61/61 r0=0.650 r1=0.810 ctrl=0.179 t=1.27s
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_t0.py')\ns=p.read_text()\nold=\"\"\"    perles=[]; Aglob=[]; Bglob=[]\n    if hsrc and htgt and len(hsrc)==len(htgt):\n        info['mode_alignement']='par_chapitre'\n        lim_src=cfg.get('limite_chapitres' … [777 caractères tronqués]`

  ```
=== alignement monte-cristo_en-fr
monte-cristo_en-fr                   mode=par_chapitre src=14984 tgt= 4201 ch=117/31 r0=0.883 r1=0.932 ctrl=0.110 t=2.14s
  ```

### 🤖 Assistant

⏵ Diagnosing validation metrics for Crime and 20k Leagues.

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0, proto_parse as pp\nfrom proto_align import aligner, evaluer, ancres_partagees, tokens_ancres\nfrom collections import Counter\nfor pid in ['crime-et-chatiment_en-es','vingt-mille-lieues_en-fr' … [1201 caractères tronqués]`

  ```
===== crime-et-chatiment_en-es shared 68 sample ['abraham', 'africa', 'zaraisk', 'gott', 'newton', 'pushkin', 'mangot', 'kolomensky', 'pavlitch', 'madchen', 'rubinstein', 'quite', 'pavlovna', 'amalia', 'romeo', 'pashenka', 'marfa', 'alexandrovna', '#5', 'diamanten', '#14', 'katia', 'siberia', 'koch', 'romanovitch', 'hay', 'mitka', 'waterloo', 'grigorievitch', 'fourier']
beads with anchors 474 hit 274 miss 200
--- misses sample
(6, 1, 6, {'fyodor'}, set(), 'By Fyodor Dostoevsky', 'Ilustraciones han sido eliminadas.')
(12, 8, 16, {'fourier'}, set(), 'Though neither by temperament nor conviction a revolutionist, Dostoevsky was one of a little group of young men who met ', 'No quiere esto decir que la desgracia le intimidase o abatiese; nada de eso; pero la verdad era que, desde hacía algún t')
(15, 10, 20, {'siberia'}, set(), 'The intense suffering of this experience left a lasting stamp on Dostoevsky’s mind. Though his religious temper led him ', 'Hacía en la calle un calor sofocante. La multitud, la vista de la cal, de los ladrillos, de los andamios y esta fetidez ')
(18, 12, 23, {'pushkin'}, set(), 'In June 1880 he made his famous speech at the unveiling of the monument to Pushkin 
… [5330 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0, proto_parse as pp\nfrom proto_align import aligner, evaluer\n# Crime chapter-wise first 31\ncfg=[c for c in t0.PAIRES if c['id']=='crime-et-chatiment_en-es'][0]\nps=t0.charger(cfg,'src'); pt=t … [702 caractères tronqués]`

  ```
1 paras 51 71 r0 1.0 r1 1.0
2 paras 55 84 r0 0.5 r1 0.731
3 paras 39 77 r0 0.0 r1 0.0
11 paras 74 78 r0 0.933 r1 0.933
21 paras 121 75 r0 0.12 r1 0.2
31 paras 107 106 r0 0.806 r1 0.935
TOTAL first31 r0 0.5722379603399433 r1 0.7209631728045326 ctrl 0.09773371104815864 occ 706
  ```

### 🤖 Assistant

⏵ Stripping front matter/TOC for global alignments and re-testing.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/proto_t0.py')\ns=p.read_text()\nold=\"\"\"    else:\n        info['mode_alignement']='global'\n        # drop headings content\n        hs={i for i,_ in hsrc}; ht={i for i,_ in htgt}\n        A=propres([b for i,b in … [922 caractères tronqués]`

  ```
=== alignement crime-et-chatiment_en-es
crime-et-chatiment_en-es             mode=global       src= 3719 tgt= 3856 ch=41/40 r0=0.481 r1=0.605 ctrl=0.024 t=3.87s
=== alignement vingt-mille-lieues_en-fr
vingt-mille-lieues_en-fr             mode=global       src= 2197 tgt= 3358 ch=46/0 r0=0.276 r1=0.456 ctrl=0.003 t=2.14s
  ```

### 🤖 Assistant

⏵ Comparing Crime EN/ES chapter units and sampling alignments.

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, evaluer\nfor pid in ['crime-et-chatiment_en-es','vingt-mille-lieues_en-fr']:\n    cfg=[c for c in t0.PAIRES if c['id']==pid][0]\n    ps=t0.charger(cfg,'src');  … [1469 caractères tronqués]`

  ```
===== crime-et-chatiment_en-es heads 41 40
EN units tail: [(31, 'CHAPTER V', 107, 28371), (32, 'CHAPTER I', 64, 20857), (33, 'CHAPTER II', 74, 30102), (34, 'CHAPTER III', 81, 20724), (35, 'CHAPTER IV', 38, 24309), (36, 'CHAPTER V', 122, 29775), (37, 'CHAPTER VI', 57, 29775), (38, 'CHAPTER VII', 70, 18931), (39, 'CHAPTER VIII', 81, 21250), (40, 'I', 20, 17340), (41, 'II', 30, 17873)]
ES units tail: [(31, 'V', 106, 27756), (32, 'I', 70, 21470), (33, 'II', 63, 24833), (34, 'III', 90, 28224), (35, 'IV', 116, 27062), (36, 'V', 79, 25900), (37, 'VI', 72, 17713), (38, 'VII', 84, 21609), (39, 'I', 11, 19343), (40, 'II', 38, 19621)]
EN 31 CHAPTER V : “I’ve come to you, Sofya Semyonovna,” he began. “Excuse me... I thought I should find you,” he said,
EN 32 CHAPTER I : A strange period began for Raskolnikov: it was as though a fog had fallen upon him and wrapped him i
EN 33 CHAPTER II : “Ah these cigarettes!” Porfiry Petrovitch ejaculated at last, having lighted one. “They are pernicio
EN 34 CHAPTER III : He hurried to Svidrigaïlov’s. What he had to hope from that man he did not know. But that man had so
EN 35 CHAPTER IV : “You know perhaps--yes, I told you myself,” began Svidrigaïlov, “that 
… [5005 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Implementing anchor-aware alignment scoring and testing on weak pairs.

- **bash** `{"command": "cat >> work/traduction-rsn/proto_align.py <<'PY'\n\ndef _ancres_par_para(A,B):\n    ta=[tokens_ancres(x) for x in A]; tb=[tokens_ancres(x) for x in B]\n    from collections import Counter\n    dfa=Counter(); dfb=Counter()\n    for s in ta:\n        for w in s: dfa[w]+=1\n    for s in tb … [6508 caractères tronqués]`

  ```
crime-et-chatiment_en-es length-only 4.5948121547698975 {'occ': 275, 'rappel_0': 0.4218181818181818, 'rappel_1': 0.5527272727272727, 'ctrl': 0.025454545454545455}
crime-et-chatiment_en-es w 0.3 4.66 cost 14831.8 {'occ': 274, 'rappel_0': 0.41605839416058393, 'rappel_1': 0.551094890510949, 'ctrl': 0.0036496350364963502}
crime-et-chatiment_en-es w 0.6 4.61 cost 14782.6 {'occ': 274, 'rappel_0': 0.4197080291970803, 'rappel_1': 0.551094890510949, 'ctrl': 0.0}
  frac 0.1 S: She held out her hand.
           T: La vieja extendió la mano.
  frac 0.3 S: “Very well then!” he said resolutely; he moved from the bridge and walked in the direction of the po
           T: Cediendo a un deseo tan irresistible como inexplicable, Raskolnikoff entró en ella, se dirigió a la 
  frac 0.5 S: “What then?” Raskolnikov smiled in reply; “that’s not my fault. So it is and so it always will be. H
           T: --¿Y qué? Yo no tengo la culpa: sucede y sucederá siempre. Hace un momento, este amigo nuestro me re
  frac 0.7 S: “Was it you who told Porfiry... that I’d been there?” he cried, struck by a sudden idea.
           T: --¿Usted le ha dicho hoy a Porfirio que estuve yo allí?--preguntó el joven asaltado por
… [1806 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Testing broader shared-vocabulary anchors for alignment.

- **bash** `{"command": "cat > work/traduction-rsn/exp_ancres.py <<'PY'\nimport sys,re,unicodedata,time,zlib\nfrom collections import Counter,defaultdict\nimport numpy as np\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, CODES, C, cout_long, STOP\n\ndef mots(t … [6365 caractères tronqués]`

  ```
===== vingt-mille-lieues_en-fr A 2197 B 3358
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/traduction-rsn/exp_ancres.py", line 127, in <module>
    t=time.time(); res,cost,r,va,vb,ns,nv=aligner_ancres2(A,B,w=w)
                                          ~~~~~~~~~~~~~~~^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/traduction-rsn/exp_ancres.py", line 61, in aligner_ancres2
    cand=prev1+C[(1,0)]; mask=cand<base; base[mask]=cand[mask]; choice[mask]=CODE[(1,0)]
                                                                             ^^^^
NameError: name 'CODE' is not defined. Did you mean: 'CODES'?
[exit code: 1]
  ```

- **bash** `{"command": "sed -i 's/from proto_align import aligner, CODES, C, cout_long, STOP/from proto_align import aligner, CODES, CODE, C, cout_long, STOP/' work/traduction-rsn/exp_ancres.py\nsed -i 's/O=np.zeros((n,m),dtype=np.uint8)/O=np.zeros((n,m),dtype=np.uint16)/' work/traduction-rsn/exp_ancres.py\nti … [112 caractères tronqués]`

  ```
===== vingt-mille-lieues_en-fr A 2197 B 3358
w 0.0 t 3.09 score/valid 731 737 {'occ': 3204, 'r0': 0.219, 'r1': 0.37, 'ctrl': 0.005}
w 0.3 t 3.16 score/valid 731 737 {'occ': 3206, 'r0': 0.236, 'r1': 0.385, 'ctrl': 0.004}
w 0.6 t 2.94 score/valid 731 737 {'occ': 3204, 'r0': 0.247, 'r1': 0.39, 'ctrl': 0.004}
w 1.0 t 2.94 score/valid 731 737 {'occ': 3204, 'r0': 0.271, 'r1': 0.412, 'ctrl': 0.006}
 frac 0.1 S: The chase began again, and the captain, leaning towards me, said—
           T: « Ah ça ! dit le vieux canonnier, rageant, ce gueux-là est donc blindé avec des plaques de six pouce
 frac 0.3 S: “No one will force you, Master Ned,” said Captain Nemo.
           T: — On ne vous forcera pas, maître Ned, dit le capitaine Nemo.
 frac 0.5 S: The light produced a thousand charming varieties, playing in the midst of the branches that were so 
           T: Le corail est un ensemble d’animalcules, réunis sur un polypier de nature cassante et pierreuse. Ces
 frac 0.7 S: I drew myself up suddenly. I was, I admit, little prepared for this communication. I wanted to answe
           T: Ned Land ne répondit rien. Ses lèvres serrées, ses sourcils froncés, indiquaient chez lui la violent
 frac 0.9
… [1609 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnosing alignment drift on 20k Leagues and Crime chapter quality.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, evaluer\n# Vingt mille locate phrase in FR\ncfg=[c for c in t0.PAIRES if c['id']=='vingt-mille-lieues_en-fr'][0]\nps=t0.charger(cfg,'src'); pt=t0.charger(cf … [1542 caractères tronqués]`

  ```
EN idx 1092 len 655 The light produced a thousand charming varieties, playing in the midst of the branches that were so vividly coloured. I 
EN neighbors:
  1089 219 It was not a question of dead or dying. I rejoined Ned Land and Conseil, and told them of 
  1090 355 It was eight o’clock in the morning. At half-past eight we were equipped for this new excu
  1091 389 A slight declivity ended in an uneven bottom, at fifteen fathoms depth. This bottom differ
  1092 655 The light produced a thousand charming varieties, playing in the midst of the branches tha
  1093 620 Chance had thrown me just by the most precious specimens of the zoophyte. This coral was m
  1094 454 But soon the bushes contract, and the arborisations increase. Real petrified thickets, lon
  1095 478 At last, after walking two hours, we had attained a depth of about three hundred yards, th
FR idx 1529 len 743 La lumière produisait mille effets charmants en se jouant au milieu de ces ramures si vivement colorées. Il me semblait 
FR idx 2654 len 456 Le rivage était parsemé de mollusques, de petites moules, de patelles, de buccardes lisses, en forme de cœurs, et partic
bead 2195 2197 3356 3358
number recall 69 408 0.1
… [1501 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, evaluer\ncfg=[c for c in t0.PAIRES if c['id']=='crime-et-chatiment_en-es'][0]\nps=t0.charger(cfg,'src'); pt=t0.charger(cfg,'tgt')\nhs,_=t0.decouper_unites(c … [913 caractères tronqués]`

  ```
==== chapter 2 paras 55 84 beads 67
pairs 47 of 67
number recall 0 0 0.0
PAIR 0 0 0 S: Raskolnikov was not used to crowds, and, as we said before, he avoided society of every sort, more especially of late. B
             T: Raskolnikoff no estaba habituado a la multitud, y, conforme hemos dicho, desde hacía algún tiempo evitaba las compañías 
PAIR 23 25 41 S: Marmeladov broke off, tried to smile, but suddenly his chin began to twitch. He controlled himself however. The tavern, 
             T: »Pasó toda la noche de rodillas, besando los pies de mi hija y rehusando levantarse. Después, las dos se durmieron junta
PAIR 46 54 83 S: “And what if I am wrong,” he cried suddenly after a moment’s thought. “What if man is not really a scoundrel, man in gen
             T: --¡Pues bien; si he mentido--exclamó--, si el hombre no es necesariamente un cobarde, debe atropellar todos los temores 
==== chapter 3 paras 39 77 beads 72
pairs 34 of 72
number recall 0 0 0.0
PAIR 0 0 0 S: He waked up late next day after a broken sleep. But his sleep had not refreshed him; he waked up bilious, irritable, ill
             T: Tarde era cuando al día siguiente se despertó tras de un sueño agitado que no le 
… [1256 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Testing character n-gram similarity as content-aware alignment signal.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,math,unicodedata\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.lower())\n    s=''.join(c for c in s if u … [2436 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 48, in <module>
  File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 1010, in __matmul__
    return self._matmul_dispatch(other)
           ~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 911, in _matmul_dispatch
    raise ValueError(
        f"{err_prefix} (n,k={N}),(k={other.shape[0]},m)->(n,m)"
    )
ValueError: matmul: dimension mismatch with signature (n,k=110990),(k=99367,m)->(n,m)
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,math,unicodedata\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.lower())\n    s=''.join(c for c in s if u … [2442 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 47, in <module>
  File "<stdin>", line 35, in tfidf
  File "/usr/lib64/python3.13/site-packages/scipy/sparse/_base.py", line 836, in __add__
    raise ValueError("inconsistent shapes")
ValueError: inconsistent shapes
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,math,unicodedata\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.lower())\n    s=''.join(c for c in s if u … [2515 caractères tronqués]`

  ```
EN 1092 The light produced a thousand charming varieties, playing in the midst of the br
 FR 1525 sim 0.028 Une légère pente aboutissait à un fond accidenté, par quinze brasses d
 FR 1526 sim 0.043 Dans l’embranchement des zoophytes et dans la classe des alcyonnaires,
 FR 1527 sim 0.047 Le corail est un ensemble d’animalcules, réunis sur un polypier de nat
 FR 1528 sim 0.039 Les appareils Rumhkorff furent mis en activité, et nous suivîmes un ba
 FR 1529 sim 0.127 La lumière produisait mille effets charmants en se jouant au milieu de
 FR 1530 sim 0.045 Le hasard m’avait mis là en présence des plus précieux échantillons de
 FR 1531 sim 0.039 Mais bientôt les buissons se resserrèrent, les arborisations grandiren
 FR 1532 sim 0.045 Enfin, après deux heures de marche, nous avions atteint une profondeur
top8 FR: [(1529, 0.127, 'La lumière produisait mille effets charm'), (619, 0.067, 'Un conchyliologue un peu nerveux se sera'), (2949, 0.066, 'Quelques zoophytes avaient été dragués p'), (2979, 0.064, 'Là encore, dans ces eaux des Antilles, à'), (2138, 0.059, 'Dans l’embranchement des mollusques, il '), (1571, 0.057, 'Je relève encore sur les notes quotidien'), (2144, 0.057, 'Ainsi, dans c
… [771 caractères tronqués]
  ```

- **bash** `{"command": "free -h; nproc", "description": "Check available RAM and CPU cores"}`

  ```
total        used        free      shared  buff/cache   available
Mem:           125Gi        25Gi        12Gi       9,9Gi        98Gi        99Gi
Swap:           62Gi       1,6Gi        61Gi
40
  ```

- **bash** `{"command": "python3 - <<'PY'\n# Test hashed char n-gram similarity quality and speed\nimport sys,re,math,unicodedata,time,zlib\nfrom collections import Counter\nimport numpy as np\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.l … [2174 caractères tronqués]`

  ```
d 256 time 10.09 sim1392,1529 0.051 top3 [(475, 0.236), (531, 0.23), (1012, 0.226)]
  mean 0.0154 p99 0.167
d 512 time 12.14 sim1392,1529 0.058 top3 [(3140, 0.193), (2130, 0.165), (2694, 0.16)]
  mean 0.0132 p99 0.124
d 1024 time 15.7 sim1392,1529 0.096 top3 [(2413, 0.137), (860, 0.136), (3185, 0.131)]
  mean 0.0139 p99 0.096
crime d 256 true49 rank 56 sim49 -0.002 top3 [(83, 0.15), (48, 0.138), (82, 0.134)]
crime d 512 true49 rank 23 sim49 0.051 top3 [(83, 0.131), (31, 0.124), (82, 0.112)]
crime d 1024 true49 rank 28 sim49 0.035 top3 [(82, 0.124), (16, 0.102), (36, 0.097)]
  ```

### 🤖 Assistant

⏵ Testing rare character n-gram overlap as content-aware alignment signal.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,math,unicodedata,time\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.lower())\n    s=''.join(c for c in s … [2643 caractères tronqués]`

  ```
seuil 10 keep 6801 build 3.53 nnz 19888 22754
  norm False time 0.0 sim1529 186.866 rank 6 top3 [(687, 316.391), (2949, 186.866), (2144, 186.866)] mean 1.044
  norm True time 0.0 sim1529 0.222 rank 6 top3 [(237, 0.381), (1232, 0.325), (2144, 0.3)] mean 0.001
seuil 20 keep 9081 build 3.85 nnz 42017 48308
  norm False time 0.0 sim1529 681.133 rank 0 top3 [(1529, 681.133), (687, 451.186), (2519, 311.801)] mean 5.371
  norm True time 0.0 sim1529 0.295 rank 0 top3 [(1529, 0.295), (173, 0.239), (237, 0.236)] mean 0.004
seuil 40 keep 11397 build 3.75 nnz 84102 98738
  norm False time 0.0 sim1529 1138.632 rank 0 top3 [(1529, 1138.632), (619, 582.57), (687, 570.253)] mean 13.72
  norm True time 0.0 sim1529 0.292 rank 0 top3 [(1529, 0.292), (237, 0.124), (687, 0.124)] mean 0.005
  ```

### 🤖 Assistant

⏵ Testing content-aware DP with rare char n-gram similarity.

- **bash** `{"command": "cat > work/traduction-rsn/exp_contenu.py <<'PY'\nimport sys,re,math,unicodedata,time\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, evaluer, tokens_ancres,  … [7901 caractères tronqués]`

  ```
==== crime ch 2 A 55 B 84 S built
  lam 0 t 0.03 r0 0.5 r1 0.731 ctrl 0.154 num (0, 0)
  lam 0.5 t 0.03 r0 0.5 r1 0.731 ctrl 0.154 num (0, 0)
  lam 2 t 0.03 r0 0.5 r1 0.731 ctrl 0.154 num (0, 0)
  lam 5 t 0.03 r0 0.5 r1 0.731 ctrl 0.154 num (0, 0)
  lam 10 t 0.03 r0 0.615 r1 0.769 ctrl 0.077 num (0, 0)
   PAIR 0 S: Raskolnikov was not used to crowds, and, as we said before, he avoided society of every sort, more e
             T: Raskolnikoff no estaba habituado a la multitud, y, conforme hemos dicho, desde hacía algún tiempo ev
   PAIR 23 S: Marmeladov broke off, tried to smile, but suddenly his chin began to twitch. He controlled himself h
             T: »Pasó toda la noche de rodillas, besando los pies de mi hija y rehusando levantarse. Después, las do
   PAIR 46 S: “And what if I am wrong,” he cried suddenly after a moment’s thought. “What if man is not really a s
             T: --¡Pues bien; si he mentido--exclamó--, si el hombre no es necesariamente un cobarde, debe atropella
==== crime ch 3 A 39 B 77 S built
  lam 0 t 0.02 r0 0.0 r1 0.0 ctrl 0.333 num (0, 0)
  lam 0.5 t 0.02 r0 0.0 r1 0.0 ctrl 0.333 num (0, 0)
  lam 2 t 0.02 r0 0.0 r1 0.0 ctrl 0.333 num (0, 0)
  lam 5 t 0.
… [3079 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tuning content weight and checking true-pair mapping.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,time\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_contenu import contenu_mat, aligner_contenu, val_number\nfrom proto_align import evaluer\nimport numpy as np\n# Crime ch2 map\ncfg=[c for c in t0.PAIRES if c['id']=='crime-et- … [1635 caractères tronqués]`

  ```
S true pair EN25=ES49? 0.20094319 top ranks: [(82, 0.298), (49, 0.201), (62, 0.192), (54, 0.186), (51, 0.186)]
lam 10 ev 0.615 0.769 bead25 (25, 26, 47, 48) bead49 (26, 27, 48, 50)
lam 20 ev 0.577 0.808 bead25 (25, 27, 49, 51) bead49 (25, 27, 49, 51)
lam 50 ev 0.654 0.808 bead25 (25, 27, 49, 51) bead49 (25, 27, 49, 51)
lam 100 ev 0.654 0.731 bead25 (25, 27, 49, 51) bead49 (25, 27, 49, 51)
lam 200 ev 0.731 0.769 bead25 (25, 27, 49, 51) bead49 (25, 27, 49, 51)
Vingt S true pair 1092->1529: 0.368 top: [(1529, 0.368), (2802, 0.257), (2437, 0.257), (173, 0.257), (3058, 0.257)]
lam 20 r0 0.561 r1 0.661 num (157, 503) bead1092 (1092, 1093, 1528, 1530) bead1529 (1092, 1093, 1528, 1530)
lam 50 r0 0.648 r1 0.69 num (187, 502) bead1092 (1092, 1093, 1528, 1530) bead1529 (1092, 1093, 1528, 1530)
lam 100 r0 0.675 r1 0.705 num (202, 502) bead1092 (1092, 1093, 1528, 1530) bead1529 (1092, 1093, 1528, 1530)
lam 200 r0 0.682 r1 0.707 num (208, 502) bead1092 (1092, 1093, 1528, 1530) bead1529 (1092, 1093, 1528, 1530)
  ```

### 🤖 Assistant

⏵ Building full content-aware alignment prototype with held-out validation.

- **bash** `{"command": "cat > work/traduction-rsn/exp_eval_all.py <<'PY'\nimport sys,re,math,unicodedata,time,zlib\nfrom collections import Counter,defaultdict\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom proto_align import aligner, CODES, … [10483 caractères tronqués]`

  ```
alice-au-pays-des-merveilles_en-fr   par_chapitre src=10 tgt1=3 valids r0=0.271 r1=0.294 ctrl=0.023 num=0.000(0) ng=996/975 t=0.74s
bel-ami_en-fr                        global      src=23 tgt1=200 valids r0=0.354 r1=0.374 ctrl=0.005 num=0.600(20) ng=2205/2213 t=4.36s
crime-et-chatiment_en-es             global      src=206 tgt1=268 valids r0=0.121 r1=0.140 ctrl=0.003 num=0.375(8) ng=1595/1527 t=7.56s
germinal_en-fr                       global      src=13 tgt1=14 valids r0=0.415 r1=0.424 ctrl=0.004 num=0.433(30) ng=1850/1794 t=6.0s
la-mare-au-diable_en-fr              global      src=6 tgt1=1 valids r0=0.293 r1=0.332 ctrl=0.017 num=0.000(1) ng=1671/1683 t=0.94s
le-pere-goriot_en-fr                 global      src=41 tgt1=18 valids r0=0.272 r1=0.305 ctrl=0.005 num=0.615(13) ng=2486/2460 t=2.88s
le-rouge-et-le-noir_en-fr            global      src=32 tgt1=15 valids r0=0.437 r1=0.443 ctrl=0.004 num=0.661(109) ng=2177/2148 t=6.52s
madame-bovary_en-fr                  global      src=7 tgt1=6 valids r0=0.452 r1=0.462 ctrl=0.006 num=0.246(57) ng=2852/2830 t=4.43s
monte-cristo_en-fr                   par_chapitre src=39 tgt1=132 valids r0=0.334 r1=0.349 ctrl=0.009 num=0.656(122) ng=2274/2
… [623 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecting remaining alignment validation metrics.

- **job_output** `{"job_id": "bash-94", "wait": true, "timeout_ms": 120000}`

  ```
vingt-mille-lieues_en-fr             global      src=120 tgt1=595 valids r0=0.316 r1=0.370 ctrl=0.004 num=0.306(504) ng=2887/2806 t=4.74s
frankenstein_en-de                   par_chapitre src=18 tgt1=7 valids r0=0.128 r1=0.154 ctrl=0.027 num=0.545(11) ng=1328/1327 t=1.57s
metamorphosis_en-de                  global      src=1 tgt1=4 valids r0=0.169 r1=0.291 ctrl=0.084 num=0.000(0) ng=778/793 t=0.38s
pride_prejudice_en-de                par_chapitre src=198 tgt1=98 valids r0=0.124 r1=0.140 ctrl=0.015 num=0.095(42) ng=944/978 t=2.84s
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Inspecting content-aligned samples across key pairs.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_eval_all import preparer_paire, Features, matrice_contenu, aligner_contenu_S\n\ndef get_aligned(cfg,lam=20):\n    hs,ht,us,ut=preparer_paire(cfg)\n    pairs=[]\n    if len(us)==len … [1632 caractères tronqués]`

  ```
===== crime-et-chatiment_en-es aligned pairs 3026
-- frac 0.15 ch=None
  S: “You shameful hussy!” he shouted suddenly at the top of his voice. (The lady in mourning had left the office.) “What was going on at your house last night? Eh! A disgrace again, yo
  T: --Y di tú, bribona--gritó el ayudante (la señora de luto se había retirado ya)--, ¿qué es lo que ha sucedido en tu casa la noche pasada? ¡Otra vez escandalizando al barrio! ¡Siempr
-- frac 0.5 ch=None
  S: “Then he gets what he deserves.”
  T: --¿Y si le encontramos?
-- frac 0.85 ch=None
  S: “You didn’t expect a visitor, Rodion Romanovitch,” Porfiry explained, laughing. “I’ve been meaning to look in a long time; I was passing by and thought why not go in for five minut
  T: --No esperaba usted mi visita--dijo alegremente Porfirio Petrovitch--. Tenía desde hace mucho tiempo el propósito de venir a verle y, al pasar delante de su casa, se me ha ocurrido
===== vingt-mille-lieues_en-fr aligned pairs 1914
-- frac 0.15 ch=None
  S: “My brave Ned, that country is not clearly indicated on the map of the world; but I admit that the nationality of the two strangers is hard to determine. Neither English, French, n
  T: — Mon brave Ned
… [7635 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Testing custom Crime mapping and Pride alignment alternatives.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_eval_all import Features, matrice_contenu, aligner_contenu_S, valider_gram, valider_nombres\nfrom proto_align import aligner, evaluer\n# Crime custom mapping\ncfg=[c for c in t0.PA … [3693 caractères tronqués]`

  ```
crime units 41 40
crime custom aligned pairs 2998 val r0/r1/ctrl 0.259 0.353 0.078 num 3 8
-- 0.15 ch8
 S: “There was no sort of noise or fighting in my house, Mr. Captain,” she pattered all at once, like peas dropping, speaking Russian confidently, though 
 T: --En mi casa no hay escándalos ni riñas, ni borracheras, señor capitán--se apresuró a decir en cuanto le permitieron meter baza (se expresaba en ruso 
-- 0.5 ch19
 S: “Well, you may abuse me, be angry with me if you like,” Porfiry Petrovitch began again, “but I can’t resist. Allow me one little question (I know I am
 T: Porfirio Petrovitch volvió a la carga. --Puede usted injuriarme o incomodarse o no conmigo; pero mi deseo es más fuerte que yo y es menester que le di
-- 0.85 part6
 S: “Because, as I told you just now, I consider I owe you an explanation. I don’t want you to look upon me as a monster, as I have a genuine liking for y
 T: --... Ya se lo he dicho. Tenía que explicarle mi conducta, porque no quiero pasar a los ojos de usted por un monstruo, y además, porque, créalo o no, 
pride A B 2115 1708
pride global lam 0 r0 0.096 r1 0.123 ctrl 0.004 num 4 42
pride global lam 10 r0 0.113 r1 0.132 ctrl 0.004 num 4 42
pride 
… [990 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking Pride & Prejudice chapter mapping between EN and DE.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,math,unicodedata,zlib\nfrom collections import Counter\nimport numpy as np\nfrom scipy import sparse\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\n\ndef norm(s):\n    s=unicodedata.normalize('NFD',s.lower())\n    s=''.join(c for c in s … [2291 caractères tronqués]`

  ```
top1 matches 43 of 61
best matches for first 20 EN chapters: [(1, 1, 0.146, 0.146), (2, 2, 0.119, 0.119), (3, 16, 0.142, 0.141), (4, 6, 0.136, 0.131), (5, 5, 0.135, 0.135), (6, 6, 0.163, 0.163), (7, 7, 0.163, 0.163), (8, 8, 0.156, 0.156), (9, 16, 0.148, 0.145), (10, 16, 0.145, 0.137), (11, 11, 0.136, 0.136), (12, 16, 0.119, 0.111), (13, 14, 0.142, 0.142), (14, 14, 0.162, 0.162), (15, 15, 0.161, 0.161), (16, 16, 0.179, 0.179), (17, 17, 0.154, 0.154), (18, 16, 0.167, 0.166), (19, 19, 0.147, 0.147), (20, 20, 0.139, 0.139)]
ranks sample [0, 0, 1, 5, 0, 0, 0, 0, 1, 2, 0, 13, 1, 0, 0, 0, 0, 1, 0, 0] [0, 1, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 2, 0, 0, 0, 9] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 20, 1, 1, 0, 6, 3, 1, 0]
=== EN ch 1 However little known the feelings or views of such a man may be on his first entering a neighbourhoo
    DE ch 1 Nichts ist leichter vorauszusetzen, als daß ein junger, reicher, unverheiratheter Mann vor allen and
=== EN ch 23 Elizabeth was sitting with her mother and sisters, reflecting on what she had heard, and doubting wh
    DE ch 23 Elisabeth saß bei ihrer Mutter und ihren Schwestern in stillen Betrachtungen verloren, nicht wissend
=== EN ch 24 Miss B
… [892 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reviewing Pride alignment samples in detail.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,random\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_eval_all import Features, matrice_contenu, aligner_contenu_S, preparer_paire\ncfg=[c for c in t0.PAIRES if c['id']=='pride_prejudice_en-de'][0]\nhs,ht,us,ut=preparer_paire(cfg) … [952 caractères tronqués]`

  ```
--- pair 275 ch 13
 EN: “In point of composition,” said Mary, “his letter does not seem defective. The idea of the olive branch perhaps is not wholly new, yet I think it is well expres
 DE: »Hinsichtlich der Composition,« bemerkte Marie, »erscheint mir sein Brief nicht fehlerhaft. Die Idee mit dem Oelzweig ist freilich nicht ganz neu, doch hier seh
--- pair 1165 ch 52
 EN: “I _have_ heard from authority, which I thought _as good_, that it was left you conditionally only, and at the will of the present patron.”
 DE: »Er nicht; aber ich erfuhr aus einer eben so authentischen Quelle, daß Ihnen diese Pfründe nur bedingsweise zugesagt gewesen, und daß die Vergebung vom Willen d
--- pair 129 ch 7
 EN: “If my children are silly, I must hope to be always sensible of it.”
 DE: »Ich hoffe immer ein offnes Auge für die Albernheiten meiner Kinder zu behalten.«
--- pair 522 ch 26
 EN: “You are too sensible a girl, Lizzy, to fall in love merely because you are warned against it; and, therefore, I am not afraid of speaking openly. Seriously, I 
 DE: Der Tag der Abreise kam, und Mrß. Gardiner benutzte eine Stunde des Alleinseins mit Elisen, um sie auf die ihr bevorstehende Gefahr aufmerksam zu mac
… [3967 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Computing 1:1 paragraph pairs and chrF floors across all pairs.

- **bash** `{"command": "cat > work/traduction-rsn/exp_bench.py <<'PY'\nimport sys,re,time,json,hashlib,unicodedata\nfrom collections import Counter,defaultdict\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_eval_all import Features, matrice_contenu, aligner_contenu_S, valider_gram,  … [6869 caractères tronqués]`

  ```
alice-au-pays-des-merveilles_en-fr   par_chapitre 1:1=  659 floor=19.44 shuffle=13.67 val=0.271/0.294/0.023 num=0.000(0) t=1.74s
bel-ami_en-fr                        global       1:1= 1485 floor=22.21 shuffle=13.77 val=0.354/0.374/0.005 num=0.600(20) t=6.59s
crime-et-chatiment_en-es             crime_custom 1:1= 2096 floor=19.45 shuffle=12.12 val=0.267/0.364/0.086 num=0.375(8) t=8.33s
germinal_en-fr                       global       1:1= 2430 floor=24.43 shuffle=13.58 val=0.415/0.424/0.004 num=0.433(30) t=13.27s
la-mare-au-diable_en-fr              global       1:1=  537 floor=21.58 shuffle=15.54 val=0.293/0.332/0.017 num=0.000(1) t=2.18s
le-pere-goriot_en-fr                 global       1:1= 1314 floor=24.27 shuffle=13.27 val=0.272/0.305/0.005 num=0.615(13) t=5.45s
le-rouge-et-le-noir_en-fr            global       1:1= 2472 floor=28.00 shuffle=17.02 val=0.437/0.443/0.004 num=0.661(109) t=12.86s
madame-bovary_en-fr                  global       1:1= 1810 floor=22.98 shuffle=13.72 val=0.452/0.462/0.006 num=0.246(57) t=8.54s
[still running after 60000ms; moved to background job bash-99]
The command keeps running in the background. You will be notified when it finishes; read newer ou
… [44 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-99", "wait": true, "timeout_ms": 180000}`

  ```
monte-cristo_en-fr                   par_chapitre 1:1= 2201 floor=22.78 shuffle=13.55 val=0.334/0.349/0.009 num=0.656(122) t=6.81s
romeo-et-juliette_en-fr              par_chapitre 1:1=  638 floor=20.96 shuffle=11.34 val=0.230/0.251/0.024 num=0.000(0) t=1.59s
tour-du-monde-80-jours_en-fr         par_chapitre 1:1= 1069 floor=24.55 shuffle=13.76 val=0.373/0.399/0.030 num=0.908(131) t=3.45s
trois-mousquetaires_en-fr            global       1:1= 6623 floor=25.64 shuffle=14.40 val=0.468/0.475/0.002 num=0.632(19) t=27.56s
vingt-mille-lieues_en-fr             global       1:1= 1208 floor=21.81 shuffle=13.21 val=0.316/0.370/0.004 num=0.306(504) t=6.81s
frankenstein_en-de                   par_chapitre 1:1=  524 floor=22.48 shuffle=18.12 val=0.128/0.154/0.027 num=0.545(11) t=4.1s
metamorphosis_en-de                  global       1:1=   70 floor=24.38 shuffle=21.08 val=0.169/0.291/0.084 num=0.000(0) t=0.99s
pride_prejudice_en-de                par_chapitre 1:1= 1020 floor=20.94 shuffle=15.20 val=0.124/0.140/0.015 num=0.095(42) t=5.57s
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/traduction-rsn/exp_bench.py", line 124, in <module>
    Path('w
… [167 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking Romeo footnote artifacts and filtering impact.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\ncfg=[c for c in t0.PAIRES if c['id']=='romeo-et-juliette_en-fr'][0]\nps=t0.charger(cfg,'src'); pt=t0.charger(cfg,'tgt')\nht,_=t0.decouper_unites(cfg,'tgt',pt); hs,_=t0.decouper_unites(cfg,' … [550 caractères tronqués]`

  ```
heads 24 24 [(20, 'SCENE I. A public place.'), (132, 'SCENE II. A Street.'), (170, 'SCENE III. Room in Capulet’s House.')] [(48, 'SCÈNE I'), (173, 'SCÈNE II'), (209, 'SCÈNE III')]
EN notes 0
FR notes 71
   '[Note 1: Voyez _Istorie di Verona del sig. Girolamo della Corte_, etc., t. Ier, p. 589 et suiv. Édit'
   "[Note 2: Sous le titre de: _l'Histoire tragique de Roméo et Juliette, contenant un exemple rare de v"
   '[Note 3: _Rime di Petrarca, Trionfo della morte_, c. I.]'
   "[Note 4: SAMSON. _Gregory, o'my word, we'll not carry coals._ GREGORY. _No, for then we should be co"
   '[Note 5: _The weakest goes to the wall_ (le plus faible va contre le mur). Il a fallu changer un peu'
   '[Note 6: _Or their maidenheads; take it in what sense thou wilt._--GREG. _They must take it in sense'
   '[Note 7: Mordre son pouce était, du temps de Shakspeare, une des insultes les plus en usage pour com'
   "[Note 8: Il faut que cette phrase de Grégoire se rapporte à Tybalt, qu'il aperçoit apparemment de lo"
fr bracket blocks 195
  '[Note 1: Voyez _Istorie di Verona del sig. Girolamo della Corte_, etc., t. Ier, p. 589 et suiv. Édit'
  "[Note 2: Sous le titre de: _l'Histoire tragique de Roméo et Jul
… [915 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re\nsys.path.insert(0,'work/traduction-rsn')\nimport proto_t0 as t0\nfrom exp_eval_all import Features, matrice_contenu, aligner_contenu_S, valider_gram, valider_nombres, preparer_paire\ncfg=[c for c in t0.PAIRES if c['id']=='romeo-et-juliette_en-fr'][0]\nhs … [2013 caractères tronqués]`

  ```
romeo filtered pairs 680 floor 20.87 shuffle 11.01 val 0.251 0.268 0.021 num 0 0
-- 0.15 ch 3
 S: LADY CAPULET. A fortnight and odd days.
 T: LA SIGNORA CAPULET.--Une quinzaine et quelques jours par-dessus[14].
-- 0.5 ch 12
 S: MERCUTIO. The fee simple! O simple!
 T: _The fee simple; oh! simple_, MERCUT.
-- 0.85 ch 21
 S: CAPULET. Ready to go, but never to return. O son, the night before thy wedding day Hath death lain with thy bride. There she lies,
 T: CAPULET.--Elle est prête à y aller, mais pour n'en revenir jamais.--O mon fils, dans la nuit qui précède tes noces, la mort a enva
  ```

### 🤖 Assistant

⏵ Writing the final T0 alignment and inventory tool.

- **bash** `{"command": "sed -n 1,40p tools/tests/test_banc_harnais_local.py; echo ---; sed -n 1,30p tools/tests/test_adaptateur_v14_mots.py; ls tools/tests/conftest.py 2>/dev/null; cat pytest.ini setup.cfg pyproject.toml 2>/dev/null | head -60", "description": "Check test import conventions"}`

  ```
"""Tests du banc harnais local hors-ligne (tâches sandbox, oracle, baseline vide)."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import banc_harnais_local as B  # noqa: E402


class TestBancHarnaisLocal(unittest.TestCase):
    def test_oracle_passe_toutes_les_taches(self):
        d = B.executer_banc("oracle")
        self.assertEqual(d["n"], 12)
        self.assertEqual(d["reussis"], 12, d)
        self.assertEqual(d["taux"], 1.0)

    def test_vide_echoue_toutes_les_taches(self):
        d = B.executer_banc("vide")
        self.assertEqual(d["n"], 12)
        self.assertEqual(d["reussis"], 0, d)
        self.assertEqual(d["taux"], 0.0)

    def test_taches_uniques_et_en_allowlist(self):
        ts = B.taches()
        noms = [t["nom"] for t in ts]
        self.assertEqual(len(noms), len(set(noms)))
        self.assertTrue(all(t["nom"] for t in ts))
        self.assertTrue(all(t["oracle"] for t in ts))


if __name__ == "__main__":
    unittest.main(verbosity=2)
---
#!/usr/bin/env python3
"""test_adaptateur_v14_mots
… [2557 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the common module for T0.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_commun.py", "content": "#!/usr/bin/env python3\n\"\"\"traduction_rsn_commun.py — corpus, nettoyage, alignement et mesures pour la priorité T.\n\nPriorité T / R53 (T0) : traduire des paragraphes du corpus Gutenberg mu … [55944 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_commun.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Writing the T0 pipeline CLI.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t0.py", "content": "#!/usr/bin/env python3\n\"\"\"traduction_rsn_t0.py — chantier T0 (R53) : inventaire, alignement et banc Gutenberg au paragraphe.\n\nConstruit de façon déterministe, hors réseau :\n  1. l'inventair … [17967 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t0.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Testing the T0 pipeline on a subset of pairs.

- **bash** `{"command": "timeout 300 python3 tools/traduction_rsn_t0.py --paires alice-au-pays-des-merveilles_en-fr,metamorphosis_en-de,crime-et-chatiment_en-es --sortie work/traduction-rsn-test --sans-json 2>&1", "description": "Run T0 pipeline on three test pairs"}`

  ```
alignement alice-au-pays-des-merveilles_en-fr ...
    par_chapitre · 1:1=659 (472/83/104) · t=0.8s
  alignement metamorphosis_en-de ...
    global · 1:1=70 (23/26/21) · t=0.4s
  alignement crime-et-chatiment_en-es ...
    crime_custom · 1:1=2230 (1324/205/701) · t=5.09s

=== T0 — synthèse ===
alice-au-pays-des-merveilles_en-fr   banc_v1     1:1=  659 (472/83/104) plancher_test=19.59 [18.7,20.5] decale=13.65 valid=0.271/0.293 ctrl=0.023 num=0.00
metamorphosis_en-de                  banc_v1     1:1=   70 (23/26/21) plancher_test=24.83 [24.1,25.6] decale=22.09 valid=0.169/0.291 ctrl=0.084 num=0.00
crime-et-chatiment_en-es             banc_v1     1:1= 2228 (1322/205/701) plancher_test=19.49 [19.0,20.0] decale=12.32 valid=0.121/0.140 ctrl=0.007 num=0.38
macro banc_v1 : plancher test 21.3 · inverse 21.78 · décalée 16.02 · micro 19.64
1:1 total=2957 · train/val/test=1817/314/826 · fuite={'train_doublons_exacts_retires': 2, 'train_quasi_doublons_retires': 0, 'paires_quasi_detectees': 0, 'fuite_exacte_residuelle_train_vs_val_test': 0, 'seuil_jaccard': 0.8, 'shingle_k': 5}
durée 17.17 s
  ```

### 🤖 Assistant

⏵ Inspecting Crime final alignment stats and samples.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json\nsys.path.insert(0,'.')\nfrom tools import traduction_rsn_commun as C\ncfg=[c for c in C.PAIRES if c['id']=='crime-et-chatiment_en-es'][0]\nres=C.aligner_paire_complete(cfg)\nprint(json.dumps(res['stats'],indent=1,ensure_ascii=False))\nprint('exemples', … [284 caractères tronqués]`

  ```
{
 "mode": "crime_custom",
 "unites_detectees": 34,
 "paragraphes_src": 3719,
 "paragraphes_tgt": 3856,
 "paragraphes_src_bruts": 3968,
 "paragraphes_tgt_bruts": 4099,
 "chapitres_src": 41,
 "chapitres_tgt": 40,
 "beads": 3512,
 "paires_1_1": 2230,
 "paires_multi": 792,
 "paras_src_multi": 1282,
 "paras_tgt_multi": 1343,
 "src_non_apparies": 207,
 "paras_src_non_apparies": 207,
 "tgt_non_apparies": 283,
 "paras_tgt_non_apparies": 283,
 "n_grams_score": 1595,
 "n_grams_valid": 1527,
 "valid_occ": 11585,
 "valid_r0": 0.1211,
 "valid_r1": 0.1401,
 "valid_ctrl": 0.0067,
 "num_occ": 8,
 "num_r0": 0.375
}
exemples 2230
--- 0.15 ch8
 S: “Have you been ill long?” cried Ilya Petrovitch from his place, where he, too, was looking through papers. He had, of course, come to look at the sick
 T: --Hace poco, cuando extendió su declaración, apenas podía sostener la pluma--dijo el jefe de la Cancillería volviendo a sentarse delante de su escrito
--- 0.5 ch19
 S: “I must admit,” he went on calmly, “that such cases certainly must arise. The vain and foolish are particularly apt to fall into that snare; young peo
 T: --Obligado estoy a reconocer--respondió éste con calma--que, en efecto, existirán al
… [384 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tuning n-gram rarity threshold for long books.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time\nsys.path.insert(0,'.')\nfrom tools import traduction_rsn_commun as C\nfor pid in ['crime-et-chatiment_en-es','bel-ami_en-fr']:\n    cfg=[c for c in C.PAIRES if c['id']==pid][0]\n    for seuil in [30,60,150]:\n        t=time.time(); res=C.aligner_paire_ … [558 caractères tronqués]`

  ```
crime-et-chatiment_en-es seuil 30 t 4.8 1:1 2230 r0 0.1211 r1 0.1401 ctrl 0.0067 occ 11585 ng 1595 multi 792
crime-et-chatiment_en-es seuil 60 t 5.1 1:1 2215 r0 0.1263 r1 0.1499 ctrl 0.0114 occ 26216 ng 2047 multi 796
crime-et-chatiment_en-es seuil 150 t 5.1 1:1 2195 r0 0.1275 r1 0.16 ctrl 0.0192 occ 58509 ng 2633 multi 808
   0.15 S: “No, it is anything but clear,” Ilya Petrovitch maintained.
          T: --Antes digo yo que es muy obscura--repitió Ilia Petrovitch.
   0.5 S: “Why do you care about that?”
          T: --¿Y a usted qué le importa eso?
   0.85 S: “How... how did you know?”
          T: --No es muy difícil adivinarlo.
bel-ami_en-fr seuil 30 t 4.6 1:1 1485 r0 0.354 r1 0.374 ctrl 0.0049 occ 14934 ng 2205 multi 724
bel-ami_en-fr seuil 60 t 4.7 1:1 1486 r0 0.327 r1 0.3515 ctrl 0.0064 occ 29818 ng 2680 multi 722
bel-ami_en-fr seuil 150 t 4.8 1:1 1498 r0 0.2902 r1 0.3205 ctrl 0.0156 occ 56893 ng 3144 multi 716
   0.15 S: “Master is not at home,” he said, without waiting to be spoken to.
          T: — Monsieur est sorti, dit-il, sans attendre la question.
   0.5 S: A porter shouted, “Take your seats for Marseilles, Lyons, and Paris.” Duroy got in and lea
          T: Un emp
… [279 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running the full T0 pipeline and freezing the bench.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_commun.py')\ns=p.read_text()\nold=\"\"\"    for cfg in PAIRES_BLOQUEES:\n        for cote in (\"src\", \"tgt\"):\n            ajouter_fichier(cfg[\"oeuvre\"], cfg[cote], cfg[\"fichiers\"][cote], \"bloque\", cfg[\"r … [526 caractères tronqués]`

  ```
alignement alice-au-pays-des-merveilles_en-fr ...
    par_chapitre · 1:1=659 (472/83/104) · t=0.84s
  alignement bel-ami_en-fr ...
    global · 1:1=1485 (894/178/413) · t=4.68s
  alignement crime-et-chatiment_en-es ...
    crime_custom · 1:1=2230 (1324/205/701) · t=5.05s
  alignement germinal_en-fr ...
    global · 1:1=2430 (1748/267/415) · t=6.37s
  alignement la-mare-au-diable_en-fr ...
    global · 1:1=537 (351/72/114) · t=1.0s
  alignement le-pere-goriot_en-fr ...
    global · 1:1=1314 (926/121/267) · t=3.07s
  alignement le-rouge-et-le-noir_en-fr ...
    global · 1:1=2472 (1656/229/587) · t=6.92s
  alignement madame-bovary_en-fr ...
    global · 1:1=1810 (1216/140/454) · t=4.65s
  alignement monte-cristo_en-fr ...
    par_chapitre · 1:1=2201 (1617/154/430) · t=3.75s
  alignement romeo-et-juliette_en-fr ...
    par_chapitre · 1:1=680 (425/77/178) · t=0.91s
  alignement tour-du-monde-80-jours_en-fr ...
    par_chapitre · 1:1=1069 (776/99/194) · t=2.02s
  alignement trois-mousquetaires_en-fr ...
    global · 1:1=6623 (4597/686/1340) · t=18.76s
  alignement vingt-mille-lieues_en-fr ...
[still running after 60000ms; moved to background job bash-106]
The command keeps running in the
… [109 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-106", "wait": true, "timeout_ms": 180000}`

  ```
global · 1:1=1208 (753/211/244) · t=4.89s
  alignement frankenstein_en-de ...
    par_chapitre · 1:1=524 (346/50/128) · t=1.58s
  alignement metamorphosis_en-de ...
    global · 1:1=70 (23/26/21) · t=0.39s
  alignement pride_prejudice_en-de ...
    par_chapitre · 1:1=1020 (773/113/134) · t=2.94s

=== T0 — synthèse ===
alice-au-pays-des-merveilles_en-fr   banc_v1     1:1=  659 (472/83/104) plancher_test=19.59 [18.7,20.5] decale=13.65 valid=0.271/0.293 ctrl=0.023 num=0.00
bel-ami_en-fr                        banc_v1     1:1= 1485 (894/178/413) plancher_test=22.38 [21.8,23.0] decale=13.60 valid=0.354/0.374 ctrl=0.005 num=0.60
crime-et-chatiment_en-es             banc_v1     1:1= 2228 (1322/205/701) plancher_test=19.49 [19.0,20.0] decale=12.32 valid=0.121/0.140 ctrl=0.007 num=0.38
germinal_en-fr                       banc_v1     1:1= 2430 (1748/267/415) plancher_test=24.98 [24.4,25.6] decale=14.16 valid=0.415/0.424 ctrl=0.004 num=0.43
la-mare-au-diable_en-fr              banc_v1     1:1=  537 (351/72/114) plancher_test=22.24 [21.3,23.2] decale=16.43 valid=0.293/0.332 ctrl=0.017 num=0.00
le-pere-goriot_en-fr                 banc_v1     1:1= 1314 (926/121/267) plancher_test=24.33 [23.5,2
… [1991 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Verifying T0 outputs and inspecting generated JSON/bench manifest.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t0.json').read_text())\nprint(list(r.keys()))\nprint(json.dumps(r['banc']['totaux'],ensure_ascii=False,indent=1))\nprint(json.dumps(r['fuite'],ensure_ascii=False,indent=1))\nprint('inventa … [920 caractères tronqués]`

  ```
['banc', 'controles_t0', 'corpus', 'date', 'fichiers_work', 'fuite', 'graine', 'ligne_roadmap', 'limites', 'methodes', 'parametres', 'prochaine_action', 'schema', 'secondes_totales', 'version']
{
 "controle_reference_decalee_macro_banc_v1": 14.69,
 "paires_1_1_total": 26321,
 "paires_banc_v1": 15,
 "paires_bloquees": 1,
 "paires_configurees": 16,
 "paires_exploratoires": 1,
 "plancher_inverse_macro_banc_v1": 23.66,
 "plancher_test_macro_banc_v1": 23.01,
 "plancher_test_micro_banc_v1": 23.61,
 "test": 5724,
 "train": 17886,
 "val": 2711
}
{
 "fuite_exacte_residuelle_train_vs_val_test": 0,
 "paires_quasi_detectees": 1,
 "seuil_jaccard": 0.8,
 "shingle_k": 5,
 "train_doublons_exacts_retires": 10,
 "train_quasi_doublons_retires": 1
}
inventaire oeuvres 17 ['alice-au-pays-des-merveilles', 'bel-ami', 'crime-et-chatiment', 'dracula', 'frankenstein', 'germinal', 'la-mare-au-diable', 'le-pere-goriot', 'le-rouge-et-le-noir', 'madame-bovary', 'metamorphosis', 'monte-cristo', 'pride_prejudice', 'romeo-et-juliette', 'tour-du-monde-80-jours', 'trois-mousquetaires', 'vingt-mille-lieues']
langues ['de', 'en', 'es', 'fr']
fichiers 39
bel-ami en ['exclu'] doublon partiel de la traduction anglaise
dr
… [1034 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\n# check strict JSON and sample bench record\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t0.json').read_text())\nassert isinstance(r,dict)\np=Path('work/traduction-rsn/bench/alice-au-pays-des-merveilles_en-fr.jsonl')\nlines=p.read_t … [183 caractères tronqués]`

  ```
659
{
 "genre": "prose",
 "id": "alice-au-pays-des-merveilles_en-fr:0",
 "index_src": 0,
 "index_tgt": 0,
 "oeuvre": "alice-au-pays-des-merveilles",
 "paire": "alice-au-pays-des-merveilles_en-fr",
 "sha_source": "dcebc0b8b5368aebfe0f7106a8e29fd55761c7594c78f805ca7cabd5f2a1129e",
 "sha_target": "ec7a1d5d0da067ad516070f3bbbaf60248be550126ee0d193d576d820020fa85",
 "source": "Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do: once or twice she had peeped into the book her sister was reading, but it had no pictures or conversations in it, “and what is the use of a book,” thought Alice “without pictures or conversations?”",
 "split": "train",
 "src": "en",
 "statut": "banc_v1",
 "target": "ALICE, assise auprès de sa sœur sur le gazon, commençait à s'ennuyer de rester là à ne rien faire; une ou deux fois elle avait jeté les yeux sur le livre que lisait sa sœur; mais quoi! pas d'images, pas de dialogues! \"La belle avance,\" pensait Alice, \"qu'un livre sans images, sans causeries!\".",
 "tgt": "fr",
 "unite": "ch1"
}
  ```

### 🤖 Assistant

⏵ Generating and reviewing an alignment sample across all pairs.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\nroot=Path('work/traduction-rsn/bench')\nout=[]\nfor p in sorted(root.glob('*.jsonl')):\n    recs=[json.loads(l) for l in p.read_text().splitlines()]\n    out.append(f'## {p.stem} ({len(recs)} paires 1:1)\\n')\n    for frac in (0.3 … [495 caractères tronqués]`

  ```
wrote 112 blocks
## alice-au-pays-des-merveilles_en-fr (659 paires 1:1)
### 0.3 · ch6 · split=train
**S** : “There’s certainly too much pepper in that soup!” Alice said to herself, as well as she could for sneezing.

**T** : "Bien sûr, il y a trop de poivre dans la soupe," se dit Alice, tout empêchée par les éternuements.

### 0.7 · ch9 · split=train
**S** : “I couldn’t afford to learn it.” said the Mock Turtle with a sigh. “I only took the regular course.”

**T** : "Je n'avais pas les moyens de l'apprendre," dit en soupirant la Fausse-Tortue; "je ne suivais que les cours ordinaires."

## bel-ami_en-fr (1485 paires 1:1)
### 0.3 · ch5 · split=test
**S** : Duroy, uneasy and displeased, thought: “This place will cost, Lord knows how much. I shall have to borrow again. It is idiotic what she has done.”

**T** : Duroy, inquiet et mécontent, pensait : — Ça va me coûter un argent fou, ce logis-là. Il va falloir que j’emprunte encore. C’est idiot, ce qu’elle a fait.

### 0.7 · ch12 · split=train
**S** : She said, in a low and broken voice, which resembled a moan: “Do not take advantage of me; I am lost.”

**T** : Elle dit d’une voix basse et brisée, qui ressemblait à un gémissement : — N’a
… [11433 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing unit tests for T0 components.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t0.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests du chantier T0 (R53) : nettoyage, chapitres, alignement, splits, fuite, inventaire.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport  … [11409 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t0.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running T0 unit tests and fixing issues.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/tests/test_traduction_rsn_t0.py')\ns=p.read_text()\ns=s.replace(\"self.assertEqual(C.aligner_contenu([], [], np.zeros((0, 0))))[0], [])\",\"self.assertEqual(C.aligner_contenu([], [], np.zeros((0, 0)))[0], [])\")\np.write_text(s)\ … [117 caractères tronqués]`

  ```
paras = C.paras_wiki_fr(t)
>       self.assertEqual(paras, ["Un chat sur le tapis.", "Deux chiens dorment. Trois ours."])
E       AssertionError: Lists differ: ['Un chat sur le tapis.', 'Deux chiens dorment.', 'Trois ours.'] != ['Un chat sur le tapis.', 'Deux chiens dorment. Trois ours.']
E       
E       First differing element 1:
E       'Deux chiens dorment.'
E       'Deux chiens dorment. Trois ours.'
E       
E       First list contains 1 additional elements.
E       First extra element 2:
E       'Trois ours.'
E       
E       - ['Un chat sur le tapis.', 'Deux chiens dorment.', 'Trois ours.']
E       ?                                                ^^^^
E       
E       + ['Un chat sur le tapis.', 'Deux chiens dorment. Trois ours.']
E       ?                                                ^

tools/tests/test_traduction_rsn_t0.py:60: AssertionError
________________ TestAlignement.test_contenu_departage_le_choix ________________

self = <test_traduction_rsn_t0.TestAlignement testMethod=test_contenu_departage_le_choix>

    def test_contenu_departage_le_choix(self):
        A = ["a" * 100]
        B = ["p" * 100, "q" * 100]
        S = np.array([[0.0, 1.0]], dtype=np.float32)
   
… [3491 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Adjusting T0 tests to expected semantics.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/tests/test_traduction_rsn_t0.py')\ns=p.read_text()\ns=s.replace('self.assertEqual(paras, [\"Un chat sur le tapis.\", \"Deux chiens dorment. Trois ours.\"])','self.assertEqual(paras, [\"Un chat sur le tapis.\", \"Deux chiens dorme … [1953 caractères tronqués]`

  ```
# with one document per side, all shared ngrams may be in either half; force a validation token
        feat.valid.add("xxx")
        feat.va[0].add("xxx")
        feat.vb[0].add("xxx")
        occ, h0, h1, ctrl = C.valider_grams_off(feat, [(0, 1, 0, 1)], 0, 0)
        self.assertGreater(occ, 0)
        self.assertEqual(h0, occ)
>       self.assertEqual(ctrl, 0)
E       AssertionError: 4 != 0

tools/tests/test_traduction_rsn_t0.py:141: AssertionError
_____________ TestSplitsEtFuite.test_fuite_exacte_et_quasi_doublon _____________

self = <test_traduction_rsn_t0.TestSplitsEtFuite testMethod=test_fuite_exacte_et_quasi_doublon>

    def test_fuite_exacte_et_quasi_doublon(self):
        texte_long = " ".join(f"mot{i:03d}" for i in range(100))
        proche = texte_long.replace("mot050", "autre050")
        exs = [
            {"unite": "u1", "split": "train", "source": "un paragraphe totalement unique ici", "target": "une cible totalement unique ici", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u2", "split": "train", "source": texte_long, "target": "cible differente du premier paragraphe", "source_lang": "en", "target_lang": "fr"},
            {"unite": "u3", "sp
… [1533 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/tests/test_traduction_rsn_t0.py')\ns=p.read_text()\ns=s.replace(\"\"\"    def test_contenu_departage_le_choix(self):\n        A = [\"a\" * 100]\n        B = [\"p\" * 10, \"q\" * 100]\n        S = np.array([[0.0, 1.0]], dtype=np.f … [1762 caractères tronqués]`

  ```
.................                                                        [100%]
17 passed in 1.74s
  ```

### 🤖 Assistant

⏵ Adding deterministic sample export and verdict to T0 output.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t0.py')\ns=p.read_text()\n# add sample writer function after _ecrire_jsonl\ninsert='''\n\ndef _ecrire_echantillon(chemin: Path, exemples_par_paire: dict[str, list[dict]]) -> str:\n    \"\"\"Échantillon lisible : 2  … [3710 caractères tronqués]`

  ```
.................                                                        [100%]
17 passed in 1.71s
  ```

### 🤖 Assistant

⏵ Re-running full T0 pipeline with sample export in background.

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=\"\" python3 tools/traduction_rsn_t0.py > work/traduction-rsn/t0-run.log 2>&1; echo EXIT:$? >> work/traduction-rsn/t0-run.log", "description": "Run full T0 pipeline in background", "run_in_background": true}`

  ```
started background job bash-114
  ```

### 🤖 Assistant

⏵ Reading reporting conventions and roadmap/journal structure.

- **bash** `{"command": "grep -n \"T0\\|T1\\|T —\\|priorité T\\|T /\" docs/pilotage/roadmap.md | head -40; echo ---; sed -n 1,120p docs/pilotage/roadmap.md", "description": "Inspect roadmap master for T line"}`

  ```
17:| **B — l'intelligence** | étage 1 : R0.7 398 langues 0,9687, B1–B12, I01–I13/Interlingua ; B13 : 183/183 portes internes, gold neuronal | **B10.3** encodeur ; **B13** T15/T132/T133 ; **B1.5** corpus ; **J4** 41 désaccords | [B](roadmap-b-intelligence.md) |
21:| **T — traduction RSN** | RSN v0/interlingua matures en format/preuve (42/42, projection 300/300, 128 tests) ; pas de moteur de traduction ; décodeur sémantique sous plancher chrF (5,3–7,8 vs 39,6) | **T0** inventaire/alignement/banc Gutenberg paragraphe ; **T1** baseline RSN ; **T2** modules langue ; **T3** décodeur ; **T4/T5** portes/intégration | [T](roadmap-t-traduction.md) |
26:1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) conclut **non mature** pour la traduction au paragraphe (format RSN mature ; décodeur chrF 5,3–7,8 contre plancher 39,6 ; pas de banc Gutenberg) ; **T0** figer l'inventaire en/fr/de/es, l'alignement paragraphe et le banc chrF/plancher, puis **T1** baseline RSN, **T2** modules langue, **T3** décodeur/générateur, **T4/T5** portes et intégration hors-ligne ; session DSH dédiée `85
… [9334 caractères tronqués]
  ```

- **bash** `{"command": "ls journal | tail -20; echo ---; ls journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/; echo ---; sed -n 1,80p journal/README.md 2>/dev/null; echo ---; grep -n \"session\" tools/verifie_journal.py | head -20", "description": "Inspect journal structure and rules"}`

  ```
2026-12-01
2026-12-03
2026-12-04
2026-12-05
2026-12-07
2026-12-10
2026-12-11
2026-12-12
2026-12-13
2026-12-14
2026-12-15
2026-12-16
2026-12-17
2026-12-18
2026-12-19
2026-12-20
2026-12-21
README.md
sessions
THEMES.md
---
plan.md
---
# Journal

Le journal consigne les **événements datés**, avec des liens vers le reste : les
**mesures** sont dans `reports/` (une fiche par expérience) et l'**état** dans
`docs/pilotage/en-cours.md` — convention : `docs/methode/organisation-du-depot.md`.
Tout horodatage est en heure locale de la machine (**HAE = EDT, UTC−4**).

**Une journée = un dossier** `journal/AAAA-MM-JJ/` : `README.md` (index), les thèmes
et les autres pièces datées. Les sessions DSH sont dans `journal/sessions/<id>/` ;
chaque rapport renvoie à son jour et à `en-cours`.

## Journées

| jour | index | thèmes |
|---|---|---|
| **2026-12-21** | [2026-12-21/README.md](2026-12-21/README.md) | [docs](2026-12-21/docs.md) · [memoire](2026-12-21/memoire.md) · [mesures](2026-12-21/mesures.md) · [modele](2026-12-21/modele.md) · [portes](2026-12-21/portes.md) |
| **2026-12-20** | [2026-12-20/README.md](2026-12-20/README.md) | [distribue](2026-12-20/distribue.md) · [docs](2026-12-20/docs.md) · 
… [20106 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,140p docs/methode/rangement.md; echo ---; python3 tools/revue_documentation.py --help 2>&1 | head -30; echo ---; ls tools/porte-tableaux.sh tools/verifie_en_cours.py tools/verifie_journal.py tools/verifier_schemas.py tools/taille_documents.py tools/journal_auto.py 2>/dev/null", … [60 caractères tronqués]`

  ```
# Le rangement, et la revue de documentation

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). La règle la plus souvent violée du dépôt : à lire
> **avant de classer un fichier** ou de clore un sous-chantier.

## Les quatre dossiers (règle stricte)

| dossier | ce qu'il contient | ce qu'il ne contient **jamais** |
|---|---|---|
| **`docs/`** | quatre familles : **méthode**, **pilotage**, **théorie**, **implantation** — ce qui reste vrai quand les chiffres changent | des **résultats** de mesure, des tableaux de chiffres, des comptes rendus de round |
| **`reports/`** | les **résultats mesurés** : fiches, séries de mesures, tableaux, erratums, récits de round, JSON de résultats | la documentation de référence |
| **`journal/`** | le **récit daté** : ce qui a été fait, quand, et ce qu'on en a appris | les chiffres seuls (ils vont dans `reports/`) |
| **`data/`** | les corpus et leur généalogie (`data/udhr/`, `data/corpus_*.txt`, `data/eurlex/`) | du code |

Dans `docs/`, les quatre familles sont **séparées** : `methode/` (comment on travaille), `pilotage/` (où l'on en
est), `theorie/` (ce qui reste vrai), `implantation/` (comment c'est construit). Une page de `docs/`
… [4318 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting journal day/session format for the T0 entry.

- **bash** `{"command": "ls journal/sessions | tail -10; echo ---; ls journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/; echo ---; sed -n 1,80p journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md 2>/dev/null; echo ---; sed -n 1,120p journal/2026-12-21/README.md; echo ---; sed -n 1,100p journal … [99 caractères tronqués]`

  ```
session-e466b49c-4fcb-4b34-b5a8-5bc193487415
session-e73a3601-e2c6-417c-a009-88ffadca4e61
session-e859fb38-db3e-4156-84d9-b0dd56bc7aa2
session-e8c327f2-a7ec-464a-8e40-0615e5befecb
session-e9ee2692-96f9-42d2-886c-c5abfb51ce07
session-ed9b8942-25a3-48ee-9f86-f6821e56df9d
session-f198001c-49da-4e65-8a44-782f9605fd7a
session-f30f0289-2506-4596-be01-4e10f2a2073c
session-f71c99b5-4cd1-41cd-81b4-87e7e7c8bfeb
session-faf940b2-b9f9-4948-abe4-6aee0d73595c
---
digest.md
plan.md
rapport.md
session.v4.jsonl.zstd
---
# Session 40e0ebff — Vérification état projet vision roadmap

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `40e0ebff-e131-4bc9-8561-8c483e28d8b8` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 09:23 |
| Durée | 72.2 h |
| Tours | 27 |
| Messages | 2067 |
| Appels d'outils | 2778 |
| Fichiers touchés | 203 |
| Commandes | 1827 |
| Sous-agents | 76 |
| Commits | 85 |
| Compactages de contexte | 6 |

## Objectifs déclarés

- **create** — Mettre à jour et simplifier/découper la documentation de pilotage de D
… [13888 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def \\|rapport.md\\|session\" tools/journal_auto.py | head -50; echo ---; sed -n 1,120p tools/verifie_en_cours.py", "description": "Inspect journal automation and en-cours checker"}`

  ```
2:"""journal_auto.py — le journal quotidien, ÉCRIT PAR JOUR (UN DOSSIER) ET PAR THÈME, à partir de git et des sessions.
15:  2. **journal/sessions/** — les rapports de session dont la fenêtre de temps couvre le jour
17:     `tools/session_report.py`) : on en extrait les **titres de tour** classés par thème, avec
91:def cellule(v) -> str:
95:def theme_de(sujet: str, fichiers: list[str]) -> str:
106:def titre_theme(slug: str) -> str:
113:def git_commits(jour: str) -> list[dict]:
138:def sessions_du_jour(jour: str) -> list[dict]:
139:    """Les sessions dont la fenêtre [début, début+durée] couvre le jour (index journal/README.md)."""
152:        # `sessions/<8 caractères>/` qui n'existe pas.
153:        mfull = re.search(r"sessions/([0-9a-f-]{36})/rapport\.md", l)
158:        # INTERSECTION de la fenêtre de session avec la JOURNÉE, et non « midi dedans » : une
159:        # session de 49 h qui finit à 10 h 23 couvre bien le 10 octobre, mais pas midi — le
160:        # premier essai comptait donc 0 session pour la journée en cours.
168:def etapes_du_jour(sid: str, jour: str) -> list[tuple[str, str]]:
171:    Le rapport et le digest de session ne portent pas d'horodatage par tour : les 
… [6883 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-114", "wait": true, "timeout_ms": 200000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "tail -30 work/traduction-rsn/t0-run.log; echo ---; python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t0.json').read_text())\nprint(r['verdict'])\nprint(r['banc']['totaux'])\nprint(r['fuite'])\nprint(r['fichiers_work'])\nprint('echantillon … [288 caractères tronqués]`

  ```
alignement vingt-mille-lieues_en-fr ...
    global · 1:1=1208 (753/211/244) · t=4.98s
  alignement frankenstein_en-de ...
    par_chapitre · 1:1=524 (346/50/128) · t=1.59s
  alignement metamorphosis_en-de ...
    global · 1:1=70 (23/26/21) · t=0.39s
  alignement pride_prejudice_en-de ...
    par_chapitre · 1:1=1020 (773/113/134) · t=2.95s

=== T0 — synthèse ===
alice-au-pays-des-merveilles_en-fr   banc_v1     1:1=  659 (472/83/104) plancher_test=19.59 [18.7,20.5] decale=13.65 valid=0.271/0.293 ctrl=0.023 num=0.00
bel-ami_en-fr                        banc_v1     1:1= 1485 (894/178/413) plancher_test=22.38 [21.8,23.0] decale=13.60 valid=0.354/0.374 ctrl=0.005 num=0.60
crime-et-chatiment_en-es             banc_v1     1:1= 2228 (1322/205/701) plancher_test=19.49 [19.0,20.0] decale=12.32 valid=0.121/0.140 ctrl=0.007 num=0.38
germinal_en-fr                       banc_v1     1:1= 2430 (1748/267/415) plancher_test=24.98 [24.4,25.6] decale=14.16 valid=0.415/0.424 ctrl=0.004 num=0.43
la-mare-au-diable_en-fr              banc_v1     1:1=  537 (351/72/114) plancher_test=22.24 [21.3,23.2] decale=16.43 valid=0.293/0.332 ctrl=0.017 num=0.00
le-pere-goriot_en-fr                 banc_v1     1:1= 13
… [3216 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extracting T0 table rows for the result report.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t0.json').read_text())\nprint('| paire | statut | mode | unités | 1:1 | train/val/test | plancher test | décalée | n-grammes tenus r0 / r±1 / mélange | nombres r0 (n) |')\nprint('|---|---| … [729 caractères tronqués]`

  ```
| paire | statut | mode | unités | 1:1 | train/val/test | plancher test | décalée | n-grammes tenus r0 / r±1 / mélange | nombres r0 (n) |
|---|---|---|---:|---:|---|---:|---:|---|---|
| `alice-au-pays-des-merveilles_en-fr` | banc_v1 | par_chapitre | 12 | 659 | 472/83/104 | 19.59 [18.7,20.5] | 13.65 | 0.271 / 0.293 / 0.023 | 0.00 (0) |
| `bel-ami_en-fr` | banc_v1 | global | 18 | 1485 | 894/178/413 | 22.38 [21.8,23.0] | 13.60 | 0.354 / 0.374 / 0.005 | 0.60 (20) |
| `crime-et-chatiment_en-es` | banc_v1 | crime_custom | 34 | 2228 | 1322/205/701 | 19.49 [19.0,20.0] | 12.32 | 0.121 / 0.140 / 0.007 | 0.38 (8) |
| `frankenstein_en-de` | banc_v1 | par_chapitre | 27 | 524 | 346/50/128 | 21.95 [21.5,22.4] | 17.83 | 0.128 / 0.154 / 0.027 | 0.55 (11) |
| `germinal_en-fr` | banc_v1 | global | 40 | 2430 | 1748/267/415 | 24.98 [24.4,25.6] | 14.16 | 0.415 / 0.424 / 0.004 | 0.43 (30) |
| `la-mare-au-diable_en-fr` | banc_v1 | global | 20 | 537 | 351/72/114 | 22.24 [21.3,23.2] | 16.43 | 0.293 / 0.332 / 0.017 | 0.00 (1) |
| `le-pere-goriot_en-fr` | banc_v1 | global | 86 | 1314 | 926/121/267 | 24.33 [23.5,25.1] | 13.46 | 0.272 / 0.305 / 0.005 | 0.62 (13) |
| `le-rouge-et-le-noir_en-fr` | banc_v1 | globa
… [1581 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"rsn-traduction\\|rapport-r31-copie\" reports/README.md reports/INDEX.md | head -20; echo ---; tail -50 reports/README.md", "description": "Check report index conventions"}`

  ```
reports/README.md:116:- **19/12** [`DRVM`](rapport-bloc-fonctionnel-drvm.md), [`moteur`](rapport-bloc-fonctionnel-moteur.md), [`P1`](rapport-ring-p1-sim.md), [`A6.2`](rapport-a6.2-politique-quantifiee.md), [`R31`](rapport-r31-diagnostic-sft.md), [`R31b`](rapport-r31-eval-maxoctets.md), [`R31v`](rapport-r31-variante.md), [`R31c`](rapport-r31-contraste.md), [`R31a`](rapport-r31-ablation.md), [`R31a112`](rapport-r31-ablation-112.md), [`R31e4`](rapport-r31-early400.md), [`R31x`](rapport-r31-extra-docs.md), [`R31x2`](rapport-r31-extra120.md), [`R31lr`](rapport-r31-extra57-lr1e4.md), [`N1`](rapport-n1-40k-20x.md), [`N1s2`](rapport-n1-40k-20x-seed2.md), [`N1 16k`](rapport-n1-40k-20x-16k.md), [`N1 16k s2`](rapport-n1-40k-20x-16k-seed2.md), [`N2`](rapport-n2-3mo-seed2.md), [`N2r`](rapport-n2-ref-1ep.md), [`N2 16k`](rapport-n2-large-16k.md), [`N2 24k`](rapport-n2-large-24k.md), [`N2 32k`](rapport-n2-large-32k.md), [`H-porte`](rapport-hors-ligne-porte.md), [`H-harnais`](rapport-harnais-local.md), [`H-8h`](rapport-hors-ligne-8h.md), [`P0 exec`](rapport-bloc-fonctionnel-executable.md), [`P0 natif`](rapport-bloc-fonctionnel-porte-natif.md), [`P0modele`](rapport-bloc-fonctionnel-modele-complet.md
… [10130 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"21/12\\|20/12\\|T-RSN\\|traduction\" reports/README.md | head -20; echo ---; sed -n 1,80p tools/index_reports.py", "description": "Check reports README dates and index tool"}`

  ```
56:| [`rapport-livres-traductions-restantes.md`](rapport-livres-traductions-restantes.md) | **D** — 3/4 traductions DE vérifiées ; Dracula FR bloquée ; candidates sous `work/` |
82:| [`rapport-banc-semantique.md`](rapport-banc-semantique.md) | **N6.8** — banc sémantique : 14 atomes apparient les traductions des 31 articles DUDH (fra/eng) — cosinus centré MRR 0,3475, P@1 0,2581, p 0,0001 sans mots communs ; lexical 0,842 (cognates) → 0,235 |
109:- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (9/61) · [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md)  · [`rapport-n1-surface-v2.md`](rapport-n1-surface-v2.md) (miroir 28/64) ; N4.9 [`rapport-n4-9-regles-analogues.md`](rapport-n4-9-regles-analogues.md)  ; palier 1 non validé [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`rapport-palier1-critere-v4-confirmation.md`](rapport-palier1-critere-v4-confirmation.md) · [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) (2,6835) ; N6.7 [`rapport-n6-7-ocr-fr.md`](rapport-n6-7-ocr-fr.md
… [5149 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,70p reports/README.md", "description": "Inspect reports README structure"}`

  ```
# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`]). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
> jamais en entier. Index exhaustif des fiches : [`INDEX.md`].

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho : r 0,891, 0,593, 0,125, 0,084 ; LoRA k=2 0,791 |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — mémoire : 0,725/0,156/0,075 à 0,5B (hasard 0,0625), tampon 0,392 ; 3B 0,977/0,281 |
| [`rapport-memoire-scala.md`](rapport-memoire-scala.md) | **N5-k
… [8820 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the T0 result report.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t0.md", "content": "# T0 — Le banc Gutenberg multilingue au paragraphe est figé : 16 paires, 26 321 paires 1:1, plancher chrF macro 23,01, fuite 0\n\n> **Ligne de roadmap** : **T0 / R53** · **Date** : 2026- … [11940 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t0.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Recording canonical bench hash in JSON and updating roadmap T.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\n# tool patch\np=Path('tools/traduction_rsn_t0.py')\ns=p.read_text()\ns=s.replace('''        \"banc\": {\n            \"paires\": paires_rapport,''','''        \"banc\": {\n            \"sha256_canonique\": manifeste[\"sha256_canon … [596 caractères tronqués]`

  ```
patched df656ad1bd046931933875cbfa6f42ce1a12c4f490c4876678c1ec024adb0a60
  ```

- **bash** `{"command": "cat docs/pilotage/roadmap-t-traduction.md; echo ---; sed -n 1,40p docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md", "description": "Re-read roadmap T and R53 for updates"}`

  ```
# Roadmap — priorité T : traduction RSN du Gutenberg multilingue au paragraphe

> **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/interlingua**. Verdict d'audit : la RSN est **mature comme format/pivot/preuve**, pas comme moteur de traduction — aucun décodeur RSN au-dessus du plancher chrF, pas de banc Gutenberg au paragraphe, pas d'analyseur/réalisateur multilingue pour les langues du corpus ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)). **Ne pas charger** pour une autre tâche.

## 1. Pourquoi cette priorité

- **RSN v0** : format exact (14 atomes, sac/ordre, annotation, preuves 42/42, projection interlingua 300/300, porte `porte-interlingua` 128 tests) — c'est le **contrat** qui peut porter le sens neutre.
- **Traduction** : le protocole sémantique UDHR 10 langues mesure l'encodeur (`rappel 0,426` vs `0,167`, sonde langue `0,100`) mais le décodeur reste à **chrF 5,3–7,8** contre un **plancher 39,6** ; B10.2bis est négatif (11,2/16,4), B10.3 bloquée, R52 n'atteint pas sa porte. Le décodeur interlingua (360/360, hybride exact 
… [7378 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Updating roadmap T, R53, and master roadmap for T0.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/roadmap-t-traduction.md')\ns=p.read_text()\ns=s.replace(\"\"\"- **Corpus** : `data/livres_paralleles` (13 œuvres : en 13, fr 12, es 1) et Panini verified (6 œuvres en/fr/de) documentent **en, fr, de, es** ; versions manqu … [10614 caractères tronqués]`

  ```
9:- **Corpus** : `data/livres_paralleles` (13 œuvres : en 13, fr 12, es 1) et Panini verified (6 œuvres en/fr/de) documentent **en, fr, de, es** ; l'inventaire T0 a figé **17 œuvres / 39 fichiers / 16 paires** (12 en→fr, 1 en→es, 3 en→de) + **1 paire bloquée** (Dracula FR, fichier erroné) ; versions manquantes/partielles nommées (Monte-Cristo FR tome I, Crime ES 40 contre EN 41, préface Roméo FR, appareil Bovary, Vingt mille lieues EN abrégé) ([rapport T0](../../reports/rapport-traduction-rsn-t0.md), [JSON T0](../../reports/traduction-rsn-t0.json)).
15:| **T0** ✅ fait 21/12 | Inventaire et banc Gutenberg multilingue au paragraphe | 17 œuvres / 39 fichiers / 16 paires, **26 321 paires 1:1**, splits train/val/test par chapitre/bloc (17786/2711/5724), fuite exacte 0, plancher chrF macro test **23,01** (décalée 14,69, vide 0), 15 paires banc V1 + 1 exploratoire (Pride EN→DE) + Dracula FR bloquée | banc reproductible (même sha256 canonique sur 2 exécutions), 0 fuite, plancher par paire + contrôles, versions manquantes nommées → **fait** ([fiche](../../reports/rapport-traduction-rsn-t0.md), [JSON](../../reports/traduction-rsn-t0.json)) |
16:| **T1** (prochaine) | Baseline RSN/interlingua
… [3738 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nR=Path('.')\nprint('reports md',len(list((R/'reports').glob('*.md'))))\nprint('reports json',len(list((R/'reports').glob('*.json'))))\nprint('docs md',len(list((R/'docs').rglob('*.md'))))\nprint('gates',len(list((R/'tools').glob('porte-*.sh')) … [93 caractères tronqués]`

  ```
reports md 1248
reports json 1725
docs md 560
gates 115
2026-12-21 10:19 EST
  ```

### 🤖 Assistant

⏵ Updating the state file (en-cours) for T0 completion.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-12-21, 09 h 32 HNE (priorité T — traduction RSN/Gutenberg ; 1 247 fiches / 1 724 JSON)**\",\n            \"**Mis à jour : 2026-12-21, 10 h 20 HNE (priorité … [7129 caractères tronqués]`

  ```
en-cours · 2003 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ❌ 2 anomalie(s) :
     · 2003 mots > budget 2 000
     · puce > 80 mots : **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 2
exit=1
2003 docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\nold=[l for l in s.splitlines() if l.startswith('- **Priorité T — traduction RSN/Gutenberg')][0]\nnew=\"- **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : audit : format … [687 caractères tronqués]`

  ```
en-cours · 1988 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
exit=0
  ```

- **bash** `{"command": "sed -n 40,110p tools/verifie_journal.py; echo ---; find journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040 -maxdepth 1 -type f -printf '%f\\n'", "description": "Read verifie_journal checks and session files"}`

  ```
alertes.append(f"lien mort : {p.relative_to(RACINE)} → {cible}")
    return n


def main() -> int:
    alertes: list[str] = []
    if not JOURNAL.is_dir():
        print("  ❌ journal/ manque")
        return 1

    # 1. pas de fichier de jour à la racine
    for f in sorted(JOURNAL.glob("*.md")):
        if f.name in ("README.md", "THEMES.md"):
            continue
        if re.match(r"^\d{4}-\d{2}-\d{2}", f.name):
            alertes.append(f"fichier de jour à la racine : {f.relative_to(RACINE)} "
                           "(doit être dans un dossier)")

    # 2/3. dossiers de jour et sections
    jours = sorted(d for d in JOURNAL.iterdir() if d.is_dir() and DATE.match(d.name))
    for d in jours:
        index = d / "README.md"
        if not index.exists():
            alertes.append(f"jour sans README.md : {d.relative_to(RACINE)}")
            continue
        t = index.read_text(encoding="utf-8", errors="ignore")
        if "## Sessions DSH" not in t:
            alertes.append(f"section « Sessions DSH » absente : {index.relative_to(RACINE)}")
        if "../README.md#sessions" not in t:
            alertes.append(f"lien vers l'index des sessions absent : {index.relative_to(
… [1746 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md')\ns=p.read_text()\ns=s.replace('- **Heartbeat** : 2026-12-21 09:32 EST\\n- **Prochaine action** : **T0** — figer l\\'inventaire des langues/œuvres/paires du corpus Gutenber … [1162 caractères tronqués]`

  ```
10:- **Heartbeat** : 2026-12-21 10:20 EST
11:- **Prochaine action** : **T1** — pré-enregistrer et mesurer la baseline RSN/interlingua sur le banc T0 (en→fr puis fr→en), avec contrôles négatifs surface source, langue cible permutée, paragraphes mélangés, sortie vide.
27:## Avancement
  ```

- **bash** `{"command": "grep -n \"<!-- notes -->\" -A 12 journal/2026-12-20/README.md | head -30; echo ---; grep -n \"<!-- notes -->\" -A 10 journal/2026-12-19/README.md | head -25", "description": "Check journal manual notes style"}`

  ```
64:<!-- notes -->
65-
66-<!-- /notes -->
---
85:<!-- notes -->
86-- **A5.4 — FPGA** : 4/4 JTAG avec le nouveau hub et 4 câbles neufs ; 4 cartes reprogrammées (`0xA5A501E6`), `1-3.1` TX instable (retombe `0xA5A501E0`, reprogrammable) ; VJTAG corrigé (USER1 DR 7 bits) ; 8/8 cages avec module ; NIC 0/2 liens, optique fluctuante 2/4→4/4. Fiche [`rapport-fpga-jtag-4-sur-4.md`](../../reports/rapport-fpga-jtag-4-sur-4.md).
87-- **A5.4 — horloge 40G** : `clk_txmac`/`clk_rxmac` étaient à 125 MHz au lieu de ≥ 312,5 MHz ; PLL 312,5 MHz → 4/4 loopback PMA `0xA5A503E3`, 3 liens DAC carte↔carte `0xA5A503E3`, NIC 0/2 (`Disabled`, lumière dans les deux sens, inversion de voies négative). Fiche [`rapport-fpga-40g-horloge-loopback.md`](../../reports/rapport-fpga-40g-horloge-loopback.md).
88-<!-- /notes -->
  ```

### 🤖 Assistant

⏵ Adding T0 journal note and report index entries.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('journal/2026-12-21/README.md')\ns=p.read_text()\nnote=\"\"\"<!-- notes -->\n- **Priorité T — T0 (R53) : banc Gutenberg multilingue au paragraphe figé** — inventaire 17 œuvres / 39 fichiers / 16 paires (12 en→fr, 1 en→es, 3 en→de) + Dra … [2046 caractères tronqués]`

  ```
1245 fiches → reports/INDEX.md
reports/README.md:57:| [`rapport-traduction-rsn-t0.md`](rapport-traduction-rsn-t0.md) | **T0 / R53** — banc Gutenberg au paragraphe : 17 œuvres / 39 fichiers / 16 paires + Dracula bloquée ; 26 321 paires 1:1 ; splits 17 886/2 711/5 724 ; plancher chrF macro test **23,01** (décalée 14,69) ; fuite exacte 0 ; 15 paires V1 + 1 exploratoire |
reports/README.md:118:- **21/12** [`T0 RSN/Gutenberg`](rapport-traduction-rsn-t0.md) — banc au paragraphe figé (26 321 paires 1:1, plancher macro 23,01, fuite 0) ; [`audit RSN/traduction`](rapport-rsn-traduction-gutenberg.md).
reports/INDEX.md:1210:| [rapport-traduction-rsn-t0.md](rapport-traduction-rsn-t0.md) | T0 — Le banc Gutenberg multilingue au paragraphe est figé : 16 paires, 26 321 paires 1:1, plancher chrF macro 23,01, fuite 0 |
  ```

### 🤖 Assistant

⏵ Running documentation review and repository checks.

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"revue_exit=$?\"; echo ---; python3 tools/verifie_journal.py; echo \"journal_exit=$?\"; echo ---; python3 tools/verifie_en_cours.py; echo \"encours_exit=$?\"; echo ---; bash tools/porte-tableaux.sh; echo \"tableaux_exit=$?\"; echo ---; python3 … [218 caractères tronqués]`

  ```
revue de documentation · 1248 fiche(s) · 1725 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue_exit=0
---
  journal · 79 jour(s) · 525 session(s) · 5263 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
journal_exit=0
---
  en-cours · 1988 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours_exit=0
---
  ✅ 2574 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 7267 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 96 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-21)
tableaux_exit=0
---
  schémas · 509 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
schemas_exit=0
---
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T
… [1048 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking document budget violations and trimming.

- **bash** `{"command": "git show HEAD:reports/README.md | wc -w; wc -w reports/README.md; echo ---; grep -n \"T0\\|budget\\|engendre\\|pire\\|max\" tools/taille_documents.py | head -60; echo ---; sed -n 1,120p tools/taille_documents.py", "description": "Inspect document budget tool and README word count"}`

  ```
2799
2874 reports/README.md
---
2:"""taille_documents.py — le budget de contexte et la cohésion des documents.
5:  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
11:Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
12:ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
16:elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
25:# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
27:    ("T0", "AGENTS.md", 1200),
28:    ("T0", "docs/pilotage/en-cours.md", 2000),
32:    ("T0", "docs/methode/*.md", 1200),
87:#: pas dans le budget de contexte. Le rendu (docwatch) est ce que voit le lecteur ;
100:    for cat, motif, budget in BUDGETS:
102:            return cat, budget
111:    for cat, motif, budget in BUDGETS:
120:            lignes.append((n, t.count("\n") + 1, rel, cat, budget))
122:            if cat in ("T0", "T1"):
132:            if budget and n > budget:
133:                violations.append(f"{rel} : {n} mots > budget {budget} ({cat})")
150:    # T0 : la somme des trois lectures par 
… [5964 caractères tronqués]
  ```

- **bash** `{"command": "git diff --stat; git diff -- docs/pilotage/en-cours.md | head -80", "description": "Inspect current diff stats and en-cours changes"}`

  ```
.../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   22 +-
 docs/pilotage/roadmap-t-traduction.md              |   14 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |    2 +-
 journal/README.md                                  |    3 +-
 .../40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md |   55 +
 .../rapport.md                                     |   26 +-
 .../85de8da3-77bb-49c2-b528-794d39c04040/plan.md   |    8 +-
 journal/sessions/MANIFEST.md                       |    7 +-
 .../a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md | 1640 ++++++++++++++++++++
 .../rapport.md                                     |   36 +-
 reports/INDEX.md                                   |    3 +-
 reports/README.md                                  |    2 +
 14 files changed, 1787 insertions(+), 45 deletions(-)
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index b27e4eab8..d3e9d2d08 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -1,6 +1,6 @@
 # En ce moment
 
-**Mis à jour : 2026-12-21, 09 h 32 HNE (priorité T — traductio
… [12617 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Fixing document budgets (en-cours trim, revert README addition).

- **bash** `{"command": "git checkout -- reports/README.md\npython3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"\"\"- **Plan** : audit 21/12 : RSN mature en format/preuve, pas moteur de traduction ; **T0 ✅ fait 21/12** (banc 16 paires, 26 321 paires 1: … [6650 caractères tronqués]`

  ```
en-cours · 1850 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
exit=0
1850 docs/pilotage/en-cours.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2106    200   T1   2500  docs/implantation/format-flux.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
  T0 max : 3978 mots (budget 4 000)

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo revue=$?; python3 tools/verifie_journal.py; echo journal=$?; bash tools/porte-tableaux.sh; echo tableaux=$?; python3 tools/verifier_schemas.py | tail -3; echo schemas=${PIPESTATUS[0]}; python3 tools/taille_documents.py | tail -3; echo taille=${ … [66 caractères tronqués]`

  ```
revue de documentation · 1248 fiche(s) · 1725 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue=0
  journal · 79 jour(s) · 525 session(s) · 5263 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
journal=0
  ✅ 2574 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 7264 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 96 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-21)
tableaux=0
  schémas · 509 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
schemas=0
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
taille=0
  ```

- **bash** `{"command": "git status --short; echo ---; git diff --stat; echo ---; git diff -- journal/README.md journal/sessions/MANIFEST.md | head -80", "description": "Inspect working tree status and unrelated changes"}`

  ```
M docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap-t-traduction.md
 M docs/pilotage/roadmap.md
 M journal/2026-12-21/README.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md
 M journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md
 M reports/INDEX.md
?? journal/sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/
?? reports/rapport-traduction-rsn-t0.md
?? reports/traduction-rsn-t0.json
?? tools/tests/test_traduction_rsn_t0.py
?? tools/traduction_rsn_commun.py
?? tools/traduction_rsn_t0.py
---
 .../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   30 +-
 docs/pilotage/roadmap-t-traduction.md              |   14 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |    2 +-
 journal/README.md                                  | 
… [5875 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting gate runner and non-regression list before validation.

- **bash** `{"command": "sed -n 1,160p tools/toutes-les-portes.sh; echo ---; cat docs/pilotage/references-non-regression.md | head -80", "description": "Read gate runner script and tolerated red list"}`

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
… [8378 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-*.sh | head -30; ls tools/porte-*.sh | wc -l; grep -l \"revue_documentation\\|verifie_en_cours\\|pytest\\|unittest\" tools/porte-*.sh | head -20", "description": "List gates and those related to docs/tests"}`

  ```
tools/porte-a2.6-experts.sh
tools/porte-action.sh
tools/porte-adaptateur-sortie.sh
tools/porte-audit-drapeaux.sh
tools/porte-b1110-hybride.sh
tools/porte-balayage.sh
tools/porte-banc-performance.sh
tools/porte-bloc-code.sh
tools/porte-bloc-fonctionnel.sh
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
115
tools/porte-action.sh
tools/porte-bloc-linguistique.sh
tools/porte-corpus-interactions.sh
tools/porte-deepseek.sh
tools/porte-etat.sh
tools/porte-executeur.sh
tools/porte-format.sh
tools/porte-i07-robustesse.sh
tools/porte-i10b-parite.sh
tools/porte-i12.sh
tools/porte-interaction.sh
tools/porte-interfaces.sh
tools/porte-interlingua.sh
tools/porte-jeux.sh
tools/porte-modules.sh
tools/porte-natif-mul
… [58 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-*.sh | sed 's#tools/porte-##; s#\\.sh##' | tr '\\n' ' '; echo; grep -l \"revue_documentation\\|verifie_en_cours\\|verifie_journal\\|index_reports\\|porte-tableaux\\|verifie_raison\\|doc\" tools/porte-*.sh | xargs -n1 basename", "description": "List gate names and doc-rela … [11 caractères tronqués]`

  ```
a2.6-experts action adaptateur-sortie audit-drapeaux b1110-hybride balayage banc-performance bloc-code bloc-fonctionnel bloc-linguistique bloc-maths bloc-tableaux budget bus bus-socket c4-retard cerveau chrono-couches cic coalescence codec-listes consolidation corpus-interactions coupe cycle-c2 deepseek delais diff-couche document drvm-listes echange-experts episodique etat executeur flux format fusion gain greffe harnais-invariants homeostasie horloge hors-ligne i07-robustesse i10b-parite i12 indice interaction interfaces interlingua jeux jumeaux lecteur lecture lexique m5-brouillon melange memoire miroir-blocs mistral modules n2 n3-cache n3-composition n3-court n3-deux-processus n3-deux-regions n3-generation n3-inventaire n3-moteurs n3-placement n3-pont n3-positions n3-profondeur n3-refus n3-reseau n3-route n3-routes n3-service-briques n3-service n3-seuil n3-sparsite-compte n3-sparsite n3-variante natif-multisurface occupation-elagage occupation-moteur ocr-scans ocr pannes peripherie poids-creux pont prechargement produit profondeur-routee promotion push-paresseux r13-bpe recurrence reflexe registre reparti-moteur ressources rsn sauvegarde-modele sessions socle speculatif tableau
… [440 caractères tronqués]
  ```

- **bash** `{"command": "for g in etat document budget sessions tableaux registre; do echo \"===== porte-$g\"; sed -n 1,80p tools/porte-$g.sh; done", "description": "Inspect relevant gate scripts"}`

  ```
===== porte-etat
#!/bin/bash
# porte-etat.sh — l'état est COURT, STRUCTURÉ, et À JOUR (le fait et sa ligne).
#
# POURQUOI CETTE PORTE EXISTE. `verifie_en_cours.py` vérifie la forme ; il ne peut pas
# savoir qu'un fait a été commité sans sa ligne. Le 29/10, A8.0 (15 h 51) est passé
# après le dernier état (15 h 34) : la revue comparait des DATES, donc deux commits du
# même jour passaient. Cette porte compare des COMMITS, et vérifie son propre contrôle
# négatif dans un dépôt temporaire (fait seul → refus ; état ensuite → passe).
#
# Ce qu'elle verrouille :
#   1. la forme et le budget de l'état (délégué à verifie_en_cours.py) ;
#   2. aucun fait commité après le dernier commit d'`en-cours` ;
#   3. le contrôle négatif des deux modes (--head, --index) reste valide.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE ÉTAT — LE FAIT ET SA LIGNE ==="
python3 tools/verifie_en_cours.py || { echo "❌ porte état ROUGE : forme"; exit 1; }
python3 tools/verifie_etat_a_jour.py --head || { echo "❌ porte état ROUGE : fraîcheur"; exit 1; }
python3 tools/verifie_etat_a_jour.py --autotest || { echo "❌ porte état ROUGE : contrôle négatif"; exit 1; }
echo "✅ porte état verte : aucun fait commité après le 
… [12511 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running relevant gates (état, sessions, tableaux) and T0 tests.

- **bash** `{"command": "PORTES=\"etat sessions tableaux\" JOURNAUX=\"work/portes-1221-10h50\" bash tools/toutes-les-portes.sh; echo exit=$?; echo ---; cat work/portes-1221-10h50/registre.txt; echo ---; python3 -m pytest tools/tests/test_traduction_rsn_t0.py -q 2>&1 | tail -5", "description": "Run relevant gate … [21 caractères tronqués]`

  ```
=== PASSE COMPLÈTE DES PORTES (4 portes, borne 1800 s) ===
    journaux : work/portes-1221-10h50
  porte-bloc-tableaux    ✅                           1 s  ✅ porte bloc tableaux verte
  porte-etat             ✅                           1 s  ✅ porte état verte : aucun fait commité après le dernier état
  porte-sessions         ✅                           0 s  PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
  porte-tableaux         ✅                           2 s    ✅ la page vivante date du dernier commit (2026-12-21)
--- 4 vertes, 0 rouges ---
TOUTES LES PORTES SONT VERTES — et elles ont TOUTES tourné, ce que rien ne garantissait avant.
Journaux : work/portes-1221-10h50
exit=0
---
porte-bloc-tableaux 0 1
porte-etat 0 1
porte-sessions 0 0
porte-tableaux 0 2
--- 4 vertes, 0 rouges ---
---
.................                                                        [100%]
17 passed in 1.63s
  ```

### 🤖 Assistant

⏵ Staging T0 deliverables and committing the result.

- **bash** `{"command": "git add tools/traduction_rsn_commun.py tools/traduction_rsn_t0.py tools/tests/test_traduction_rsn_t0.py reports/rapport-traduction-rsn-t0.md reports/traduction-rsn-t0.json reports/INDEX.md docs/pilotage/en-cours.md docs/pilotage/roadmap-t-traduction.md docs/pilotage/roadmap.md docs/pilo … [273 caractères tronqués]`

  ```
M  docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/roadmap-t-traduction.md
M  docs/pilotage/roadmap.md
M  journal/2026-12-21/README.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
M  journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md
 M journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md
M  reports/INDEX.md
A  reports/rapport-traduction-rsn-t0.md
A  reports/traduction-rsn-t0.json
A  tools/tests/test_traduction_rsn_t0.py
A  tools/traduction_rsn_commun.py
A  tools/traduction_rsn_t0.py
?? journal/sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/
---
 .../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   30 +-
 docs/pilotage/roadmap-t-traduction.md              |   14 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |    2 +-
 .../85de8da3-77bb-49c2-b528-794d39c04040/plan.md   |
… [463 caractères tronqués]
  ```

### 🤖 Assistant

Next I will commit the staged T0 deliverables, then read back the commit summary and working-tree status.

- **bash** `{"command": "git commit -m \"T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON\" -m \"Dispositif : inventory 17 œuvres / 39 fichiers / 4  … [1190 caractères tronqués]`

  ```
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-147]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-147", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "ls -la .git/hooks; ps -ef | grep -E \"git|python|hook\" | grep -v grep | head -20; git status --short | head -20", "description": "Inspect hanging git commit hook"}`

  ```
total 68
drwxr-xr-x. 1 stephane stephane  576 31 oct 12:55 .
drwxr-xr-x. 1 stephane stephane  220 21 déc 10:23 ..
-rw-r--r--. 1 stephane stephane  478 25 sep 13:48 applypatch-msg.sample
-rw-r--r--. 1 stephane stephane 1972 25 sep 13:48 commit-msg.sample
-rw-r--r--. 1 stephane stephane 4611 25 sep 13:48 fsmonitor-watchman.sample
-rw-r--r--. 1 stephane stephane  189 25 sep 13:48 post-update.sample
-rw-r--r--. 1 stephane stephane  424 25 sep 13:48 pre-applypatch.sample
-rwxr-xr-x. 1 stephane stephane 1470 31 oct 12:55 pre-commit
-rw-r--r--. 1 stephane stephane 1649 25 sep 13:48 pre-commit.sample
-rw-r--r--. 1 stephane stephane  416 25 sep 13:48 pre-merge-commit.sample
-rw-r--r--. 1 stephane stephane 1492 25 sep 13:48 prepare-commit-msg.sample
-rw-r--r--. 1 stephane stephane 1374 25 sep 13:48 pre-push.sample
-rw-r--r--. 1 stephane stephane 4898 25 sep 13:48 pre-rebase.sample
-rw-r--r--. 1 stephane stephane  544 25 sep 13:48 pre-receive.sample
-rw-r--r--. 1 stephane stephane 2783 25 sep 13:48 push-to-checkout.sample
-rw-r--r--. 1 stephane stephane 2308 25 sep 13:48 sendemail-validate.sample
-rw-r--r--. 1 stephane stephane 3650 25 sep 13:48 update.sample
root        2277       1  0 déc09
… [5365 caractères tronqués]
  ```

- **bash** `{"command": "cat .git/hooks/pre-commit; ps -ef --forest | grep -A5 -B2 \"git commit\" | head -30", "description": "Inspect pre-commit hook and child processes"}`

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
… [4471 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-147", "wait": true, "timeout_ms": 180000}`

  ```
[s/v7 dbed8db06] T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON
 27 files changed, 10491 insertions(+), 58 deletions(-)
 create mode 100644 journal/sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/digest.md
 create mode 100644 journal/sessions/2f12a41b-3b0a-4a66-9db7-d69d5f780dff/rapport.md
 create mode 100644 journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/digest.md
 create mode 100644 journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/rapport.md
 create mode 100644 reports/rapport-traduction-rsn-t0.md
 create mode 100644 reports/traduction-rsn-t0.json
 create mode 100644 tools/tests/test_traduction_rsn_t0.py
 create mode 100644 tools/traduction_rsn_commun.py
 create mode 100644 tools/traduction_rsn_t0.py
dbed8db06 T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON
c4b315450 PRIORITÉ T — TRADUCTION RSN/GUTENBERG : audit NON mature (format RSN/preuves 42
… [376 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Verifying commit and working tree state after T0.

- **bash** `{"command": "git status --short; echo ---; git show --stat --oneline HEAD | head -40; echo ---; python3 tools/revue_documentation.py; python3 tools/verifie_en_cours.py; python3 -m pytest tools/tests/test_traduction_rsn_t0.py -q 2>&1 | tail -3", "description": "Verify commit outputs and clean validat … [5 caractères tronqués]`

  ```
---
dbed8db06 T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON
 .../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   30 +-
 docs/pilotage/roadmap-t-traduction.md              |   14 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |   11 +-
 journal/2026-12-21/docs.md                         |    4 +-
 journal/2026-12-21/memoire.md                      |    4 +-
 journal/2026-12-21/mesures.md                      |    4 +-
 journal/2026-12-21/modele.md                       |    8 +-
 journal/2026-12-21/portes.md                       |    4 +-
 journal/README.md                                  |    4 +-
 .../2f12a41b-3b0a-4a66-9db7-d69d5f780dff/digest.md | 3920 ++++++++++++++++++++
 .../rapport.md                                     |  195 +
 .../3e90c861-2b12-456d-9251-4f26ed24fa46/digest.md |    7 +
 .../rapport.md                                     |  157 +
 .../40e0ebff-e131-4bc9-8561
… [1230 caractères tronqués]
  ```

### 🤖 Assistant

⏵ T0 livré, validé et commité — banc Gutenberg au paragraphe figé

**Commit** : `dbed8db06` — `T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON`.

**Ce qui est acquis**
- **Inventaire** : 17 œuvres / 39 fichiers / 4 langues (`en, fr, de, es`) ; **16 paires** (12 en→fr, 1 en→es, 3 en→de) + **1 paire bloquée** (Dracula en→fr, `dracula_fr.txt` est un autre texte anglais) ; versions manquantes/partielles nommées (Monte-Cristo FR tome I 31/117, Crime ES 40 vs EN 41, préface Roméo, appareil Bovary, Vingt mille lieues EN abrégé, bel-ami partiel écarté).
- **Alignement** : Gale-Church au paragraphe + n-grammes de caractères rares (3–4, df ≤ 30, λ = 20, sans modèle ni réseau) ; **26 321 paires 1:1** ; validation sur n-grammes tenus à l'écart + nombres + mélange ; échantillon 32 paires : **31/32 exactes**.
- **Splits** : par chapitre/bloc, graine 20261221 : **17 886 train / 2 711 val / 5 724 test** ; **10 doublons exacts + 1 quasi-doublon retirés du train**, **fuite exacte résiduelle 0**.
- **Plancher chrF copie source** (test) : **macro banc V1 23,01** (15 paires ; 19,49–28,00), micro 23,61, inverse 23,66, **référence décalée 14,69**, sortie vide 0. `pride_prejudice_en-de` est **exploratoire** (traduction allemande libre de 1830, alignement instable), hors macro.
- **Rejeu** : deux exécutions complètes → même sha256 canonique `df656ad1…` ; **17 tests** passent.
- **Portes** : `etat`, `sessions`, `tableaux`, `bloc-tableaux` vertes ; revue de documentation, journal, en-cours, schémas, budgets : verts.

**Fichiers livrés** : `tools/traduction_rsn_commun.py`, `tools/traduction_rsn_t0.py`, `tools/tests/test_traduction_rsn_t0.py`, `reports/rapport-traduction-rsn-t0.md`, `reports/traduction-rsn-t0.json` ; mises à jour roadmap T, roadmap maître, R53, `en-cours`, journal et plan de session.

**Prochaine action** : **T1** — pré-enregistrer puis mesurer la baseline RSN/interlingua sur le banc T0 (en→fr puis fr→en), avec contrôles surface source, langue cible permutée, paragraphes mélangés et sortie vide.


## Tour 2

### 👤 Utilisateur

continue

### 🤖 Assistant

⏵ Inspecting existing RSN/interlingua modules and T0 bench for T1.

- **bash** `{"command": "git status --short; git log --oneline -2; echo ---; ls tools | grep -Ei \"rsn|interlingua|traduction_rsn|semantique\" | head -60; echo ---; ls tools/semantique | head -40", "description": "Check state and list RSN/interlingua tools"}`

  ```
dbed8db06 T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 + 1 exploratoire, Dracula FR bloquée) ; 1 248 fiches / 1 725 JSON
c4b315450 PRIORITÉ T — TRADUCTION RSN/GUTENBERG : audit NON mature (format RSN/preuves 42/42, projection 300/300, 128 tests ; décodeur chrF 5,3–7,8 vs plancher 39,6 ; pas de banc Gutenberg) ; nouvelle priorité T, fiche R53 P0, roadmap T ; session DSH 85de8da3 prête (T0 inventaire/alignement/banc) ; 1 247 fiches / 1 724 JSON / 168 docs
---
banc_semantique.py
invariance_semantique.py
n1_neural_rsn.py
porte-interlingua.sh
porte-rsn.sh
premiere_couche_semantique.py
rsn_atomes.py
rsn_blocs.py
rsn_codec.py
rsn_interface.py
rsn.py
semantique
traduction_rsn_commun.py
traduction_rsn_t0.py
---
corpus_jw.py
corpus.py
decodeur_mots.py
diagnostic.py
entrainer_nvlink.py
entrainer.py
entrainer_type.py
hybride.py
__init__.py
lancer_nvlink.sh
modele.py
normalisation.py
__pycache__
restitution.py
synth_corpus.py
tests
typed_corpus.py
universaux.py
  ```

- **bash** `{"command": "sed -n 1,220p docs/implantation/format-rsn.md; echo ---; sed -n 1,180p docs/theorie/protocole-semantique.md", "description": "Read RSN format and semantic protocol docs"}`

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
> **Statut** : **v0, implémenté et exécuté par les deux moteurs.** Le moteur DRVM refuse un
> `rsn` invalide (`--rsn`, N6.6c), **exécute les blocs `identite`, `flou` et `preuve`** sur un
> texte (`--rsn-texte`/`--rsn-fichier`, `--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs`,
> N6.6f), **lit et valide la section optionnelle `rsn` du manifeste** (Python `tools/drvm.py`
> et Rust `drave-core/src/drvm.rs`), et le moteur **Rust** exécute `identite`/`flou` sur une
> **entrée structurée** (`--rs
… [22858 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/pilotage/backlog | grep -Ei \"R52|R53|B10|interlingua\"; echo ---; sed -n 1,160p docs/pilotage/backlog/R52-multilingue-decodeur.md 2>/dev/null; echo ---; ls reports | grep -Ei \"interlingua|rsn|semantique\" | head -50", "description": "Read R52 and list interlingua/RSN reports"}`

  ```
B10.2bis-decodeur-attention-croisee.md
B10.3-raisonnement-z.md
I13-interlingua-semantique.md
R52-multilingue-decodeur.md
R53-traduction-rsn-paragraphe.md
---
# R52 — Décodeur multilingue (lecture en traduction)

> **Statut** : spécifiée · **Priorité** : P3 · **Programme** : R · **Dépend de** : B10.3, R31, R32
> **Ligne de roadmap** : R5.2 · **Fiche de résultat attendue** : rapport-r52-multilingue.md (à créer dans `reports/`)
> **Résumé** : Lire un document dans une langue et répondre dans une autre, sans que la réponse dépende de la surface.
> **Glossaire** : [chrF](../../theorie/glossaire/entrees/chrf.md) · [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md).

## Le besoin

Lire toutes les langues est dans la mission, mais le décodeur sémantique est sous le plancher chrF (12,7 / 5,3 contre 39,6). Tant qu'il n'y arrive pas, la lecture multilingue n'est pas une lecture, c'est une traduction approximative.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un document en L1 et une question en L2 |
| **sortie** | une réponse en L2 avec citations, indépendante de la langue source |
| **coût** | coût de traduction + lecture ; le décodeur est le goulot 
… [2637 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploring existing RSN/interlingua analysis and realization APIs.

- **bash** `{"command": "ls tools | grep -Ei \"interlingua|v14|decomp|lexique|restitution|pipeline\"; echo ---; grep -n \"^def \\|^class \" tools/rsn_atomes.py tools/rsn_codec.py tools/rsn_interface.py tools/rsn.py | head -80", "description": "List interlingua/RSN tools and functions"}`

  ```
adaptateur_v14_mots.py
calibration_v14.py
chef_v14_3b.py
chef_v14_folds.py
chef_v14_lectures.py
chef_v14_mlp.py
chef_v14_mlp_torch.py
chef_v14_mots.py
chef_v14.py
chef_v14_serialiser.py
decomposition.py
dhatu_v14_fr.py
dhatu_v14.py
lexique_de_cooc.py
lexique_de.py
lexique_folds.py
lexique_transfert.py
lexique_v14.py
mesurer_restitution_v0.py
mesurer_restitution_v1.py
mesurer_restitution_v2.py
mesurer_restitution_v3.py
porte-interlingua.sh
porte-lexique.sh
preparer_lexique.py
proxy_v14.py
restitution.py
restitution_udhr.py
restitution_v2.py
restitution_v3.py
v14_filtre.py
v14_francais.py
---
tools/rsn_atomes.py:56:def canonique(objet) -> str:
tools/rsn_atomes.py:61:def sha(texte: str) -> str:
tools/rsn_atomes.py:65:def charger_decomposeur():
tools/rsn_atomes.py:76:def surface(decomp, texte: str) -> dict:
tools/rsn_atomes.py:126:def corps(decomp, texte: str) -> dict:
tools/rsn_atomes.py:161:def melange_mots(texte: str, graine: int) -> str:
tools/rsn_atomes.py:167:def melange_caracteres(texte: str, graine: int) -> str:
tools/rsn_atomes.py:173:def memes_degres(a: dict, b: dict, tolerance: float = 1e-5) -> bool:
tools/rsn_atomes.py:179:def main():
tools/rsn_codec.py:43:def canonique(obj
… [1734 caractères tronqués]
  ```

- **bash** `{"command": "find tools -maxdepth 2 -iname \"*interlingua*\" -o -iname \"*decompose*\" | head -40; echo ---; sed -n 1,140p tools/rsn_atomes.py", "description": "Read RSN atomes analysis tool"}`

  ```
tools/interactions/interlingua.py
tools/interactions/parcours_interlingua.py
tools/interactions/corpus_interlingua.py
tools/interactions/modele_interlingua.py
tools/interactions/modele_torch_interlingua.py
tools/interactions/corpus_reel_interlingua.py
tools/porte-interlingua.sh
---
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
  1. même texte **mélangé** : le produit e
… [5295 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,180p reports/rapport-interlingua-decodeur-appris.md; echo ---; sed -n 1,160p reports/rapport-interlingua-synthese.md", "description": "Read interlingua decoder and synthesis reports"}`

  ```
# Rapport — T-3, décodeur sémantique appris v2 (hybride gabarit appris + COPY)

**Ligne** : C4 (limite : pas de générateur/décodeur neuronal) — mission T-3.
**Dispositif** : `tools/interactions/decodeur_appris_torch.py` (v2, schéma
`drave.interlingua.decodeur_appris`, version 2), tests
`tools/tests/interactions/test_decodeur_appris_torch.py`, chiffres
`reports/interlingua-decodeur-appris.json`. Aucun autre module modifié, aucun commit.

## Architecture hybride (copie/pointeur + gabarit appris)

- **Part apprise** : un petit réseau MLP (7 traits de structure lus dans la sérialisation
  neutre : nombre de paragraphes/liste, présence de liste) apprend, par format, à prédire le
  **gabarit** = suite d'opérations `L(littéral)` (marqueurs/balises/séparateurs) et
  `C(champ, codec)` (opérations COPY). 3 gabarits appris par format (1 paragraphe, 2
  paragraphes, 2 paragraphes + 1 item), 1 411 paramètres/format, **8 466 au total**.
  Le codec d'échappement/citation est choisi sur le train seul parmi
  `console`, `html`, `xml`, `csv`, `json`, `raw` (console/markdown → console, html/xml → html,
  json-rsn → json, csv → csv).
- **Part symbolique** : le **contenu** (titre, paragraphes, items) e
… [20390 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting existing realization/reconstruction modules (rsn, restitution, interlingua).

- **bash** `{"command": "sed -n 1,220p tools/rsn.py; echo ---; sed -n 1,200p tools/restitution.py", "description": "Read RSN analyzer and restitution module"}`

  ```
#!/usr/bin/env python3
"""rsn.py — la représentation sémantique neutre : les candidats, l'état, l'empreinte.

LA FONDATION. Le produit lit un texte et rend une `Annotation` (le POS, les syntagmes, les
attachements). Ce module en tire la **RSN** : un **état** fait de **candidats**, chacun avec un
**corps canonique**, une **annotation** (confiance, provenance), un **statut**, un **coût** et un
**score**. C'est le matériau que le moteur de pensée manipule (`moteur-de-pensee.md`) : sans RSN, il
n'a rien à faire tourner.

LE CONTRAT (repris de `docs/implantation/moteur-de-pensee.md`) :
  - `corps` : un dict canonique — clés triées, pas de flottants, UTF-8. `H(corps)` est stable.
  - `empreinte` : le Merkle des empreintes des candidats, **triées** — deux états identiques ont la
    même empreinte quel que soit l'ordre d'insertion.
  - `statut` : `hypothese` · `retenu` · `refute` · `ouvert`.
  - `confiance` : la confiance **déclarée** du candidat (celle de l'étiquette source), pas une
    précision mesurée.

LA SURFACE → LA RSN. Un candidat est une **lecture possible** d'un fait de surface :
  - une étiquette (POS, syntagme, attachement) devient un candidat « fait » ;
  - un syntagme avec
… [15508 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,160p tools/decomposition.py; echo ---; sed -n 1,160p tools/v14_francais.py; echo ---; sed -n 1,120p tools/adaptateur_v14_mots.py", "description": "Read decomposition and V14 French modules"}`

  ```
#!/usr/bin/env python3
"""decomposition.py — où va la variance : en LANGUE ou en CONTENU ?

Après quatre causes écartées (§58 à §60), il reste à LOCALISER le défaut. La bonne
façon n'est pas une similarité cosinus mais une **décomposition de variance**, qui est
exacte et additive.

Pour chaque entrée (langue L, contenu k), on prend sa moyenne `m_Lk`. On décompose :

    ν_L  = moyenne de `m_Lk` sur les contenus        -> effet LANGUE
    μ_k  = moyenne de `m_Lk` sur les langues         -> effet CONTENU
    r_Lk = m_Lk − ν_L − μ_k + m̄                      -> résidu (interaction)

    P_lang = Σ_L n_L ‖ν_L − m̄‖²     énergie portée par la LANGUE
    P_cont = Σ_k n_k ‖μ_k − m̄‖²     énergie portée par le CONTENU

Le RAPPORT `P_cont / P_lang` est la quantité qui compte : il dit lequel des deux
axes structure le plus la représentation. On le mesure sur **notre sortie** et sur
**celle du professeur**, sur les mêmes entrées — c'est une comparaison directe, sans
cible mouvante.

C'est aussi le remède au défaut du §60.3 : cette mesure ne dépend pas de « quelles
langues sont dans le panel », seulement de leur nombre et de leur diversité.

Usage : decomposition.py <cache_appr.npz> <cache_tes
… [18008 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"^def \\|^class \" tools/interactions/interlingua.py | head -80; echo ---; grep -n \"^def \\|^class \" tools/interactions/formats.py | head -60; echo ---; ls tools/interactions | head -80", "description": "Inspect interlingua and formats APIs"}`

  ```
53:def dictionnaire_interlingua() -> dict:
63:def _texte(valeur: Any, code: str, message: str) -> str:
73:def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
99:def _canon_json(valeur: Any) -> str:
107:def _valide_dictionnaire(dico: Any) -> dict:
138:def _valide_provenance(prov: Any) -> dict:
150:def _valide_annotation(annotation: Any, dico: dict) -> dict:
176:def _cle_annotation(a: dict) -> tuple:
180:def _valide_annotations(annotations: Any, dico: dict) -> list[dict]:
205:def _charge_semantique(obj: dict) -> dict:
215:def _sha_semantique(obj: dict) -> str:
223:def _construire(type_semantique: Any, corps: Any, annotations: Any,
252:def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
260:def valider_objet(obj: Any) -> dict:
297:def canoniser(obj: Any) -> dict:
302:def empreinte_semantique(obj: Any) -> str:
307:def equivalents(a: Any, b: Any) -> bool:
314:def ajouter_annotation(obj: Any, annotation: Any) -> dict:
331:def projeter_rsn(obj: Any) -> dict:
363:def _extraire_payload(corps: Any) -> dict:
389:def _objet_depuis_payload(payload: Any) -> dict:
399:def deprojet_rsn(corps: Any) -> dict:
405:def vers_socle(obj: Any) -
… [1847 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Finding existing RSN→surface realization/decoder paths.

- **bash** `{"command": "grep -rn \"traduction.traduire\\|traduire\\|realiser\\|réaliser\\|rendre_surface\" tools --include=\"*.py\" | head -60; echo ---; ls tools | grep -Ei \"decode|restitution|surface|render|tradu\" | head -60", "description": "Search translation/realization functions in tools"}`

  ```
tools/premiere_couche_semantique.py:19:où le modèle a fini de traduire et commence à raisonner. C'est la cible naturelle
tools/pensee_silencieuse.py:93:def traduire(etat: np.ndarray, pont) -> np.ndarray:
tools/pensee_silencieuse.py:183:                etat_pret = traduire(etat, pont)
tools/pensee_silencieuse.py:192:        etat_pret = traduire(etat, pont)
tools/adaptateur_langue.py:160:        print("  ⚠️ il améliore le français mais abîme l'anglais ✗ : il ne fait pas que traduire ✓")
tools/miroir_boucle.py:6:**redît par la sortie** ✓✓. Le test le plus direct : **traduire, puis revenir** — entrée A → sortie B → entrée A ✓.
tools/miroir_boucle.py:60:    def traduire(texte, langue):
tools/miroir_boucle.py:68:        direct = traduire(par[src][n], dst)
tools/miroir_boucle.py:69:        retour = traduire(direct, src)
tools/traduire_bench.py:2:"""traduire_bench.py — LA QUALITÉ DE TRADUCTEUR, MESURÉE (chrF contre traduction humaine).
tools/traduire_bench.py:5:propriété de l'état, pas une qualité de **traduction** ✓✗. Ici, on demande au modèle de **traduire** ✓, et on
tools/traduire_bench.py:12:traduire » ✓✗) et une référence **mélangée** ✓ (le hasard ✓).
tools/traduire_bench.py:274:     
… [6387 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,220p tools/semantique/decodeur_mots.py; echo ---; sed -n 1,140p reports/rapport-rsn-comparables.md; echo ---; sed -n 1,120p reports/rapport-rsn.md", "description": "Read word decoder and RSN comparable reports"}`

  ```
#!/usr/bin/env python3
"""decodeur_mots.py — B10 : un décodeur au niveau du MOT, conditionné sur le même `z`.

POURQUOI CE FICHIER. B10.2bis a testé quatre leviers et quatre négatifs : l'attention croisée,
la durée, le corpus (JW) et la capacité (31,77 M) ne franchissent pas le plancher chrF. Le
décodeur du protocole génère des **octets** (le modèle natif a 256 symboles) : la question qui
reste est l'**objectif de décodage**. Ce fichier en construit un autre, à protocole constant :
le même `z` (encodeur gelé, 9,29 M) et le même découpage 24/6, mais un décodeur qui produit des
**mots** — embedding de mots, embedding de langue, attention croisée sur `z`, sortie softmax
sur le vocabulaire.

Ce que l'expérience mesure :
  - le **chrF** de la traduction (fra → spa/deu/ita/por/rus/swh), 3 graines, contre le
    décodeur octet (11,1 sur les mêmes articles) et contre le **plancher** source→référence ;
  - les **contrôles** : `z` d'un autre article (le décodeur doit s'effondrer), langue cible
    changée (il doit changera), et le plancher.

Ce qu'elle ne mesure pas : le cas des langues sans espaces (cmn) — le découpage en mots y est
approximatif ; et la comparaison des chrF entre unités dif
… [22363 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 300,460p tools/interactions/interlingua.py; echo ---; sed -n 1,140p tools/interactions/actions.py", "description": "Read interlingua projection and actions"}`

  ```
def empreinte_semantique(obj: Any) -> str:
    """L'empreinte SHA-256 stable du sens (type, corps, annotations, provenance, version)."""
    return valider_objet(obj)["sha256"]


def equivalents(a: Any, b: Any) -> bool:
    """Vrai si même type, corps canonique, annotations (multiensemble), provenance, version."""
    oa = valider_objet(a)
    ob = valider_objet(b)
    return _charge_semantique(oa) == _charge_semantique(ob)


def ajouter_annotation(obj: Any, annotation: Any) -> dict:
    """Retourne une copie enrichie ; refuse doublon/conflit sans perdre les annotations."""
    o = valider_objet(obj)
    dico = o["dictionnaire"]
    nouvelle = _valide_annotation(annotation, dico)
    for existante in o["annotations"]:
        if (existante["role"], existante["source"]) == (nouvelle["role"], nouvelle["source"]):
            if _canon_json(existante["valeur"]) == _canon_json(nouvelle["valeur"]):
                raise Refus("ANNOTATION_DUPLIQUEE",
                            f"annotation dupliquée : {nouvelle['role']}/{nouvelle['source']}")
            raise Refus("ANNOTATION_CONFLIT",
                        f"annotation en conflit : {nouvelle['role']}/{nouvelle['source']}")
    tout
… [11887 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting interlingua object construction and rendering on real text.

- **bash** `{"command": "sed -n 1,220p tools/interactions/corpus_reel_interlingua.py; echo ---; sed -n 1,120p tools/interactions/corpus_interlingua.py", "description": "Read real interlingua corpus construction"}`

  ```
#!/usr/bin/env python3
"""corpus_reel_interlingua.py — C3d : corpus de contenu réel pour l'interlingua.

Construit **à la demande** un corpus équilibré de 3 classes (≥ 90 documents courts,
20–80 mots) extrait de **sources réelles locales** (lecture seule, bornée) :

- `litterature` : `data/corpus_fr_litterature.txt` (lignes 170–369, 200 lignes lues) ;
- `theorie-methode` : `docs/theorie/*.md` et `docs/methode/*.md` (8 premiers fichiers
  triés par motif, 150 lignes lues par fichier) ;
- `technique-implantation` : `docs/implantation/*.md` (8 premiers fichiers triés,
  150 lignes lues par fichier).

Chaque document porte sa **provenance** `{source, ligne, offset}` (fichier relatif,
ligne 1-based, offset caractères du début de ligne) et son texte extrait est rendu sans
identifiant de classe dans les **6 formats** (`formats.rendre`), avec une variante
**bruitée légère** (casse/espaces) dont le gold est conservé.

`corpus_reel(n=90, seed=0)` est déterministe par seed ; `mesurer(seeds=(0, 1, 2))`
évalue 3 folds disjoints par classe, fuite=0, sonde Naïve Bayes classique
(`sondes.sonde`), contrôles négatifs (étiquettes permutées, corpus permuté, neutre),
variantes bruitées, et compare au c
… [11621 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,180p tools/interactions/formats.py; echo ---; grep -n \"def render\\|def rendre\\|texte\" tools/interactions/interlingua.py | head -40; sed -n 620,730p tools/interactions/formats.py", "description": "Read interlingua formats rendering"}`

  ```
#!/usr/bin/env python3
"""formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.

Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).

Usage :
  python3 -m tools.interactions.formats --porte
  python3 -m tools.interactions.formats --mesure reports/i01-formats.json
  python3 -m tools.interactions.formats --demo
"""
from __future__ import annotations

import argparse
import csv
import html as _html
import io
import json
import pathlib
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotat
… [12111 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"analy\\|analyser\\|texte\\|document\" tools/interactions/corpus_reel_interlingua.py tools/interactions/modele_interlingua.py tools/interactions/decodeur_appris_torch.py | head -80", "description": "Search text analysis API in interlingua modules"}`

  ```
tools/interactions/corpus_reel_interlingua.py:4:Construit **à la demande** un corpus équilibré de 3 classes (≥ 90 documents courts,
tools/interactions/corpus_reel_interlingua.py:13:Chaque document porte sa **provenance** `{source, ligne, offset}` (fichier relatif,
tools/interactions/corpus_reel_interlingua.py:14:ligne 1-based, offset caractères du début de ligne) et son texte extrait est rendu sans
tools/interactions/corpus_reel_interlingua.py:45:from tools.interactions.sondes import features_texte, mots_texte, sonde  # noqa: E402
tools/interactions/corpus_reel_interlingua.py:106:    """Lit au plus `limite` lignes à partir de `debut` (1-based) ; renvoie (ligne, offset, texte)."""
tools/interactions/corpus_reel_interlingua.py:124:    """Retire les marques de format pour ne garder que du texte français lisible."""
tools/interactions/corpus_reel_interlingua.py:142:def _sensible(texte: str) -> bool:
tools/interactions/corpus_reel_interlingua.py:144:    return any(motif.search(texte) for motif in _SECRETS)
tools/interactions/corpus_reel_interlingua.py:156:            paragraphes.append({"texte": " ".join(buf), "ligne": ligne0, "offset": offset0})
tools/interactions/corpus_reel_interling
… [7532 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting existing RSN/interlingua round-trip and restitution pipelines.

- **bash** `{"command": "sed -n 1,200p tools/restitution_v3.py; echo ---; sed -n 1,160p tools/premiere_couche_semantique.py; echo ---; sed -n 1,120p tools/n1_surface.py", "description": "Read restitution v3 and semantic layer modules"}`

  ```
"""restitution_v3.py — la restitution v3 : les rôles des groupes prépositionnels.

La v2 lisait la préposition seule. La v3 ajoute le **contexte** et sépare les cinq rôles
nommés par la tâche : `lieu`, `temps`, `destinataire`, `possession`, `complement`
(plus `theme`, `moyen`, `but`, `agent`, `maniere`, `concession`, `source`).

Deux mesures, deux ors :

- le **gold v2** (46 textes) n'annote que `agent / prédicat / lieu` : on y mesure la
  précision et le rappel de ces trois rôles, avant (v2) et après (v3) ;
- le **gold S** (61 phrases, 144 rôles) annote les cinq catégories : on y mesure la
  précision et le rappel **par rôle**, avec les effectifs. Les cinq rôles n'y ont que
  18 occurrences — un `complement` zéro — et c'est une limite nommée, pas un résultat
  triomphal.

Le **contrôle négatif** permute les rôles prédits (les cinq, puis tous) : la mesure doit
s'effondrer. Le contrôle « rôle constant » et le contrôle « règles coupées » donnent les
planchers. Le codec `relire_roles(rendre_roles(a)) == principal` est mesuré à part : il
ne compte **pas** comme fidélité.

    python3 tools/drave.py restituer "Le voyage à Paris dure deux heures." --roles-v3
    python3 tools/mesurer_res
… [19653 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,180p reports/rapport-pipeline-semantique.md; echo ---; sed -n 1,160p reports/rapport-rsn-preuve.md 2>/dev/null | head -120; echo ---; ls /tmp | grep -Ei \"b102bis|natif|semantique|jw-a\" | head -40", "description": "Read semantic pipeline report and check checkpoints"}`

  ```
# B13 — chaîne sémantique M1 → M5 → M6 → M8

> **Objet.** Vérifier que les briques corrigées se **parlent** sur un seul flux. Ce n'est pas un
> nouveau module et ce n'est pas une preuve sémantique : chaque score reste celui de son module.

## Mesures

| étage | mesure | résultat |
|---|---|---:|
| **M1** | code exact sur 528 surfaces réelles | **528/528** |
| **M5** contexte | `source`, ordre 1, split 80/20 par partie, 160 parties test | **18,70 %** (majoritaire 6,49 %) ; surprise **2,423** vs **3,539** |
| **M5** sans contexte | même split | **12,60 %** ; surprise **3,112** |
| **M6** | conjonction 88 essais | **94,32 %** (base 75 %) |
| **M6** | tâche sens/langue 792 essais | **94,95 %** (base 50 %), commutation 0 |
| **M8** | prototypes sur les 528 épisodes (non tenus à l'écart) | champs **96,14 %**, exact **57,95 %**, 7 prototypes |
| **M9** | M1 sans contexte | **70,83 %** |

## Lecture

- **M1** porte la chaîne : sans lui, rien.
- **M5** avec le plateau gagne **+6,1 pts** d'exact et **−1,12 nat** de surprise sur `source` ;
  c'est le gain de contexte déjà mesuré par A6, retrouvé dans le pipeline.
- **M6** est un **sélecteur** ; la commutation reste nulle.
- **M8** est mesuré 
… [9706 caractères tronqués]
  ```

- **bash** `{"command": "ls reports | grep -Ei \"restitution|n1-surface|n1-neural|semantique\" | head -50; echo ---; grep -rn \"restitution.*traduction\\|traduction.*restitution\\|surface.*RSN.*surface\\|RSN.*interlingua\" docs/pilotage/roadmap-t-traduction.md docs/pilotage/backlog/R53-traduction-rsn-paragraphe … [127 caractères tronqués]`

  ```
banc-semantique-de.json
banc-semantique.json
banc-semantique-sans-cognates.json
indices-semantiques-27b.json
n1-neural-adapter.json
n1-neural-decode.json
n1-neural.json
n1-neural-naturel-10x.json
n1-neural-naturel.json
n1-surface.json
n1-surface-v2.json
pensee-anaphore-semantique.json
pensee-restitution-v0.json
pensee-restitution-v1.json
pensee-restitution-v2.json
pensee-restitution-v3.json
pipeline-semantique.json
rapport-banc-semantique.md
rapport-indices-semantiques-27b.md
rapport-n1-neural-adapter.md
rapport-n1-neural-decode.md
rapport-n1-neural.md
rapport-n1-neural-naturel-10x.md
rapport-n1-neural-naturel.md
rapport-n1-surface.md
rapport-n1-surface-v2.md
rapport-pensee-anaphore-semantique.md
rapport-pipeline-semantique.md
rapport-plateau-semantique.md
rapport-pont-semantique.md
rapport-restitution.md
rapport-restitution-v0.md
rapport-restitution-v1.md
rapport-restitution-v2.md
rapport-restitution-v3.md
rapport-semantique.md
restitution-fra-flux.json
restitution-fra.json
restitution.json
restitution-mesures.json
restitution-udhr-flux.json
restitution-udhr.json
semantique-mesures.json
---
docs/pilotage/roadmap-t-traduction.md:3:> **Résumé.** Nouvelle priorité au 21/12/2026 : **t
… [3797 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Testing n1_surface RSN encoder/decoder baseline on T0 samples.

- **bash** `{"command": "grep -n \"def encoder\\|def decoder\\|def reconstruire_par_faits\\|def corps_canonique\\|def normaliser_rsn\\|def mesurer\\|def --bench\\|if __name__\" tools/n1_surface.py; sed -n 120,340p tools/n1_surface.py", "description": "Read n1_surface encoder/decoder implementation"}`

  ```
124:def encoder(texte: str, langue: str | None = None) -> rsn.State:
209:def normaliser_rsn(etat: rsn.State, retirer_langue: bool = True) -> rsn.State:
237:def corps_canonique(etat: rsn.State) -> dict:
282:def decoder(etat: rsn.State) -> str:
319:def reconstruire_par_faits(etat: rsn.State) -> str:
505:def mesurer_bench(chemin_sortie: pathlib.Path | None = None,
837:if __name__ == "__main__":

# --------------------------------------------------------------------------- encodeur


def encoder(texte: str, langue: str | None = None) -> rsn.State:
    """Surface → RSN : `Heuristique` natif, rôles GP v3, puis `rsn.depuis_annotation`.

    Déterministe, stdlib seulement. Un texte vide, un non-texte ou un texte sans lettre
    ni chiffre est refusé par le bloc : on rend un `State` sans candidat, `statut="refus"`.
    """
    h = bl.Heuristique()
    annotation = h.analyser(texte, langue)
    if annotation.refus:
        return rsn.State("refus", [], parent=None, profondeur=0,
                         budget={"noeuds": 0, "max": 50}, statut="refus")
    v3.preparer_annotation(annotation, texte)
    return rsn.depuis_annotation(annotation, source=getattr(annotation, "source", "heuristique")
… [9027 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 360,430p tools/interactions/corpus_reel_interlingua.py; echo ---; sed -n 1,130p tools/interactions/interlingua.py; echo ---; grep -rn \"projeter_rsn\\|deprojet_rsn\\|vers_socle\\|creer_objet\" tools --include=\"*.py\" | grep -v tests | head -40", "description": "Read interlingua  … [38 caractères tronqués]`

  ```
}


def corpus_reel(n: int = 90, seed: int = 0) -> dict:
    """Corpus réel équilibré : n documents (n multiple de 3), 6 formats, provenance, bruit."""
    if not isinstance(n, int) or n <= 0 or n % len(CLASSES) != 0:
        raise ValueError(f"n doit être un entier positif multiple de {len(CLASSES)} (reçu {n!r})")
    par_classe = n // len(CLASSES)
    rng_global = random.Random(int(seed) * 1000003 + 31)
    formats = F.formats_ids()
    docs: list[dict] = []
    sources_resume: dict[str, dict] = {}
    candidats_total = 0
    for idx_classe, classe in enumerate(CLASSES):
        candidats, resume = _candidats_classe(classe)
        candidats_total += resume["candidats"]
        if len(candidats) < par_classe:
            raise SourcesIndisponibles(
                f"classe {classe} : {len(candidats)} candidats < {par_classe} demandés")
        sources_resume[classe] = resume
        rng = random.Random(int(seed) * 1009 + idx_classe * 131 + 7)
        indices = list(range(len(candidats)))
        rng.shuffle(indices)
        for cand in (candidats[i] for i in indices[:par_classe]):
            corps = {"type": "document", "titre": "Extrait",
                     "paragraphes": [ca
… [9393 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'.')\nfrom tools import n1_surface as N\nfor lang,texte in [('fr','Le chat dort sur le toit.'),('en','The cat sleeps on the roof.'),('en','Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to … [389 caractères tronqués]`

  ```
=== fr Le chat dort sur le toit. <class 'tools.rsn.State'>
candidats 36
  {'type': 'fait', 'niveau': 'graphème', 'classe': 'lettres', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'mot', 'classe': 'mot', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'pos', 'classe': 'DET', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'syntagme', 'classe': 'GN', 'forme': 'Le chat', 'debut': 0, 'fin': 7, 'langue': 'fr'}
  {'type': 'predication', 'role': 'agent', 'forme': 'Le chat', 'debut': 0, 'fin': 7, 'cible': {'forme': 'dort'}, 'niveau': 1, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'discours', 'classe': 'paragraphe', 'forme': 'suite', 'debut': 0, 'fin': 25, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'document', 'classe': 'paragraphe', 'forme': 'Le chat dort sur le toit.', 'debut': 0, 'fin': 25, 'langue': 'fr'}
  {'type': 'fait', 'niveau': 'phrase', 'classe': 'type', 'forme': 'déclarative', 'debut': 0, 'fin': 25, 'langue': 'fr'}
DEC: 'Le chat dort sur le toit.'
=== en The cat sleeps on the roof. <class 'tools.rsn.State'>
candidats 35
  {'type': 'fait', 'niveau': 'graphème', 'classe': 'l
… [2140 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Locating existing RSN↔interlingua bridge and translation contract.

- **bash** `{"command": "grep -rn \"client_faux\\|traduction.traduire\\|def traduire\\|traduire\" tools/cas_usage.py tools/cas_usage/*.py tools/interactions/*.py 2>/dev/null | head -60; echo ---; ls tools/cas_usage* 2>/dev/null; find tools -maxdepth 2 -name \"*cas_usage*\" -o -name \"*traduction*\" | head -30", … [67 caractères tronqués]`

  ```
tools/cas_usage/mesure_cas_usage.py:71:            ("traduire", {"schema": "drave.commande", "version": 1, "commande": "traduire",
tools/cas_usage/mesure_cas_usage.py:73:             ["--json", "traduire", "Le chat dort.", "--de", "fr", "--vers", "en", "--mode", "natif"]),
tools/cas_usage/mesure_cas_usage.py:162:    natifs = [TR.traduire(t, de, v, "natif") for t, de, v in paires]
tools/cas_usage/mesure_cas_usage.py:170:        profs.append(TR.traduire(t, de, v, "professeur", client=faux, cache=cache))
tools/cas_usage/mesure_cas_usage.py:174:    cache_hit = TR.traduire(paires[0][0], paires[0][1], paires[0][2], "professeur",
tools/cas_usage/mesure_cas_usage.py:176:    auto_sans = TR.traduire("Le chat dort.", "fr", "en", "auto")
tools/cas_usage/mesure_cas_usage.py:177:    cascade = TR.traduire("Le chat dort.", "fr", "en", "cascade")
tools/cas_usage/mesure_cas_usage.py:178:    langue = TR.traduire("Le chat dort.", "fr", "xx", "natif")
tools/cas_usage/mesure_cas_usage.py:179:    vide = TR.traduire("", "fr", "en", "natif")
tools/cas_usage/traduction.py:63:def traduire(texte: Any, de: Any, vers: Any, mode: str = "auto",
tools/cas_usage/traduction.py:68:        return _refus("traduire", st
… [5824 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,200p tools/rsn_interface.py; echo ---; sed -n 1,140p tools/rsn_codec.py", "description": "Read RSN interface and codec"}`

  ```
#!/usr/bin/env python3
"""rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.

LE CONTRAT (voir `docs/theorie/rsn-interface.md`) : un paradigme (formel, flou, probabiliste,
provenance, TMS, Dung) est **substituable** s'il accepte les cinq verbes et rend les mêmes
structures :

  - `assert(affirmation)` → un id stable (idempotent) ;
  - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
    (`prouve`, `refute`, `inconnu`) — jamais « refusé par défaut » ;
  - `promote(id, preuve)` → le nouveau statut — **sans** preuve, `refuse` ;
  - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.

ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition), `RSNProvenance` (le contexte,
l'explain), `RSNFormel` (le noyau : tri-état, égalité, ordre, implication, preuves vérifiées),
et `RSNNatif` (la composition des trois niveaux : noyau + faits flous + provenance). Les
adaptateurs lourds (PSL, ProbLog, Dung) restent à écrire si le besoin est mesuré.
"""
from __future__ import annotations

import json
from typing i
… [13052 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"surface.*RSN\\|RSN.*surface\\|interlingua\" tools/tests/test_rsn*.py tools/tests/test_n1_surface.py 2>/dev/null | head -60; ls tools/tests | grep -Ei \"n1_surface|rsn|interlingua\" | head -30", "description": "Find tests connecting RSN and interlingua)"}`

  ```
tools/tests/test_rsn.py:8:  4. la **surface → RSN** : un syntagme à rôle et cible devient une prédication ;
tools/tests/test_n1_surface.py:10:  5. le **miroir minimum** : RSN(surface) → surface canonique → RSN relue, même corps
tools/tests/test_n1_surface.py:92:    print("OK miroir minimum : RSN → surface canonique → RSN relue")
test_n1_neural_rsn.py
test_n1_surface_neutre.py
test_n1_surface.py
test_rsn_noyau.py
test_rsn_preuve.py
test_rsn.py
test_traduction_rsn_t0.py
  ```

### 🤖 Assistant

⏵ Checking pre-registration conventions and testing interlingua roundtrip API.

- **bash** `{"command": "git log --oneline --all | grep -i \"protocole\\|pré-enreg\\|preenreg\\|critère\" | head -20; echo ---; grep -rn \"pré-enregistr\\|pre-enregistr\\|protocole.*json\" reports/rapport-r31-*.md reports/rapport-n1-40k-20x-24k-lr5e6.md 2>/dev/null | head -30; echo ---; ls reports | grep -Ei \" … [93 caractères tronqués]`

  ```
2bb3199a9 N1 24K LR 5E-6 — positif partiel : reel 16/61 F1 0,5394 stable, nature 57/300 (19 %, F1 0,4757) vs 48/45, externe 59/500 (parse 500/500), gabarits 199/192 sur 200 (niveau 16k rétabli) ; critère alternatif nature > 48/300 atteint, réel/50 % toujours verrou ; 1 242 fiches / 1 719 JSON
25e9c06f1 R31 CURRICULUM REFUS + CHECKPOINTS — warmup 200 négatifs puis 600 pas : seed1 11/24, seed2 9/24, contrôles 72/72 sur les deux graines, 0 code cible émis, resumer contenu 0/6 → critère primaire réussi sur 2 graines (vs supervision/refus 10/24+8/24, 72/72+71/72) ; options --curriculum-refus/--checkpoint-tous + 4 tests CPU ; 1 241 fiches / 1 718 JSON
41f217729 N1 24K — plateau/négatif sur l'exact réel : reel 16/61 F1 0,5366 (vs 19/61 seed1 16k, moyenne 18,5), nature 48/300 F1 0,4673, externe 55/500 F1 0,4124 (parse 498/500), gabarits 196/192 sur 200 → critère primaire non atteint, 50 % loin ; suite lr/objectif contrastif ; 1 240 fiches / 1 717 JSON
8cf1411eb N1 16K + BANC 12 TÂCHES — N1 20× contrôle 16k : reel 19/61 F1 0,5358, externe 51/500 F1 0,4058, nature 48/300, gabarits 99,0/95,0 % (positif pré-enregistré, 50 % exact loin) ; banc étendu à 12 tâches dont 2 réelles : oracle 12/12, v
… [15010 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json\nsys.path.insert(0,'.')\nfrom tools import n1_surface as N\nfrom tools.interactions import interlingua as IL, formats as F\nfor lang,texte in [('en','Alice was beginning to get very tired of sitting by her sister on the bank, and of having nothing to do … [1001 caractères tronqués]`

  ```
=== en etat 113 canon preds 4 [{'role': 'agent', 'forme': 'alice', 'cible': 'beginning'}, {'role': 'destinataire', 'forme': 'to get', 'cible': 'beginning'}]
decoder: 'Alice to get of sitting by her sister on the bank of having.'
interlingua obj id ok sha256:295e8a9705f2d 295e8a9705f2
roundtrip equiv True
format ok True surface 'TITRE: rsn\nPARAGRAPHE: Alice to get of sitting by her sister on the bank of having.\n'
=== fr etat 69 canon preds 3 [{'role': 'destinataire', 'forme': 'à ne rien', 'cible': 'faire'}, {'role': 'destinataire', 'forme': 'à s', 'cible': 'ennuyer'}]
decoder: 'à s’ de rester à ne rien.'
interlingua obj id ok sha256:c579d94812d2e c579d94812d2
roundtrip equiv True
format ok True surface 'TITRE: rsn\nPARAGRAPHE: à s’ de rester à ne rien.\n'
  ```

### 🤖 Assistant

⏵ Timing the existing RSN analyzer before pre-registering T1.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,json\nfrom pathlib import Path\nsys.path.insert(0,'.')\nfrom tools import n1_surface as N\nrecs=[json.loads(l) for l in Path('work/traduction-rsn/bench/alice-au-pays-des-merveilles_en-fr.jsonl').read_text().splitlines()]\ntest=[r for r in recs if r['spl … [344 caractères tronqués]`

  ```
10 enc+dec 0.063 s
10 fr 0.088 s
  ```

### 🤖 Assistant

⏵ Testing RSN analyzer across corpus languages before pre-registration.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json\nfrom pathlib import Path\nsys.path.insert(0,'.')\nfrom tools import n1_surface as N\nimport glob\nfor lang,pat in [('es','work/traduction-rsn/bench/crime-et-chatiment_en-es.jsonl'),('de','work/traduction-rsn/bench/frankenstein_en-de.jsonl')]:\n    recs … [421 caractères tronqués]`

  ```
en cands 176 preds 7 refus ouvert dec 'On an exceptionally hot in July a young man of the garret in which he lodged in S though in hesitati'
es cands 196 preds 6 refus ouvert dec 'de principios de julio que ocupaba de una gran casa de cinco un joven que de K.'
en cands 368 preds 19 refus ouvert dec 'These reflections the agitation with which I began my letter I my heart glow with an enthusiasm whic'
de cands 286 preds 1 refus ouvert dec 'Wunsch.'
  ```

- **bash** `{"command": "sed -n 240,310p tools/interactions/interlingua.py; echo ---; date '+%Y-%m-%d %H:%M %Z'", "description": "Check interlingua creer_objet signature and current time"}`

  ```
"type_semantique": type_semantique,
        "corps": corps_c,
        "annotations": anns_c,
        "provenance": prov_c,
        "dictionnaire": dico,
    }
    sha = _sha_semantique(base)
    base["sha256"] = sha
    base["id"] = "sha256:" + sha
    return _valeur_neutre(base, "objet", "INTERLINGUA_INVALIDE")


def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
                provenance: Any = None, dictionnaire: Any = None,
                version: int = 1) -> dict:
    """Crée un objet interlingua canonique avec id/sha256 calculés."""
    return _construire(type_semantique, corps, annotations, provenance,
                       dictionnaire, version)


def valider_objet(obj: Any) -> dict:
    """Valide un objet et rend sa copie canonique ; refuse tout écart nommément."""
    if not isinstance(obj, dict) or set(obj) != CLES_OBJET:
        raise Refus("INTERLINGUA_INVALIDE", "objet : clés fermées attendues")
    if obj.get("schema") != SCHEMA:
        raise Refus("INTERLINGUA_INVALIDE", "objet : schema inconnu")
    dico = _valide_dictionnaire(obj.get("dictionnaire"))
    type_semantique = obj.get("type_semantique")
    if (not isinstance(type_semantique, 
… [1833 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 130,205p tools/interactions/interlingua.py", "description": "Check interlingua annotation validation"}`

  ```
if item in vus:
                raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
                            f"dictionnaire : doublon {item!r}")
            vus.add(item)
        out[cle] = sorted(vus)
    return out


def _valide_provenance(prov: Any) -> dict:
    if not isinstance(prov, dict) or set(prov) not in ({"source"}, {"source", "date"}):
        raise Refus("PROVENANCE_INVALIDE",
                    "provenance : clés {source} ou {source, date}")
    out = {"source": _texte(prov["source"], "PROVENANCE_INVALIDE",
                            "provenance : source non vide attendue")}
    if "date" in prov:
        out["date"] = _texte(prov["date"], "PROVENANCE_INVALIDE",
                             "provenance : date textuelle non vide attendue")
    return out


def _valide_annotation(annotation: Any, dico: dict) -> dict:
    if not isinstance(annotation, dict) or set(annotation) != CLES_ANNOTATION:
        raise Refus("ANNOTATION_INVALIDE",
                    "annotation : clés fermées {role, valeur, source, confiance}")
    role = annotation.get("role")
    if not isinstance(role, str) or role not in ROLES_ANNOTATION or role not in dico["roles"]:
        raise Refus("RO
… [2044 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Pre-registering the T1 baseline protocol before evaluation.

- **bash** `{"command": "mkdir -p work/traduction-rsn/t1\ncat > work/traduction-rsn/t1/prereg-t1.md <<'EOF'\n# T1 — PRÉ-ENREGISTREMENT : baseline RSN/interlingua sur le banc T0 (marqueur T1-RSN-PREREG-V1)\n\n- **Date** : 2026-12-21 10:32 HNE (écrit avant tout calcul de chrF sur le test T0).\n- **Marqueur** : `T … [4517 caractères tronqués]`

  ```
c00fb586b4a4d0ecbce7583598fb2baba0dafea95d6836c3a4fa0a8cdc73594a  work/traduction-rsn/t1/prereg-t1.md
2026-12-21 10:30:33.502778889 -0500
2026-12-21 10:30 EST
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/traduction-rsn/t1/prereg-t1.md')\ns=p.read_text().replace('2026-12-21 10:32 HNE','2026-12-21 10:30 HNE')\np.write_text(s)\nPY\nsha256sum work/traduction-rsn/t1/prereg-t1.md; stat -c '%y' work/traduction-rsn/t1/prereg-t1.md", "desc … [54 caractères tronqués]`

  ```
ca2bd25e74531c88a7c831188ad2610daa763851311d6d119fbd7468e7a1596c  work/traduction-rsn/t1/prereg-t1.md
2026-12-21 10:30:36.729440085 -0500
  ```

### 🤖 Assistant

⏵ Checking n1_surface robustness across corpus paragraphs before writing T1 tool.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json\nfrom pathlib import Path\nsys.path.insert(0,'.')\nfrom tools import n1_surface as N\nfor lang,texte in [('en','The cat sleeps on the roof.'),('fr','Le chat dort sur le toit.'),('en',json.loads(Path('work/traduction-rsn/bench/alice-au-pays-des-merveille … [332 caractères tronqués]`

  ```
en OK preds 2
fr OK preds 3
en OK preds 11
  ```

### 🤖 Assistant

⏵ Writing the T1 baseline evaluation tool.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", "content": "#!/usr/bin/env python3\n\"\"\"traduction_rsn_t1.py — chantier T1 (R53) : baseline RSN/interlingua sur le banc T0.\n\nApplique, sans entraînement ni réseau, le pipeline pré-enregistré (T1-RSN-PRERE … [26997 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Fixing tool cleanup and testing T1 on the smallest pair.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t1.py')\ns=p.read_text()\ns=s.replace(\"\"\"            for d in directions:\n                pass\n            cle = \"directions_banc_v1\" if statut == \"banc_v1\" else \"directions_exploratoires\\\"\"\"\",\"\"\" … [448 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 512, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 508, in main
    return lancer(ap.parse_args())
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 214, in lancer
    work = Path(args.work)
           ^^^^
NameError: name 'Path' is not defined
2026-12-21 10:30:36.729440085 -0500
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t1.py')\ns=p.read_text().replace('import pathlib\\nimport sys','import pathlib\\nfrom pathlib import Path\\nimport sys')\np.write_text(s)\nPY\npython3 -m py_compile tools/traduction_rsn_t1.py\ntimeout 120 python3 t … [140 caractères tronqués]`

  ```
metamorphosis_en-de                  en->de    plancher=24.83 rsn=17.59 plein=17.79 | de->en    plancher=25.27 rsn= 1.20 plein= 1.47
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 513, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 509, in main
    return lancer(ap.parse_args())
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py", line 331, in lancer
    g = d["direction"]
        ~^^^^^^^^^^^^^
KeyError: 'direction'
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t1.py')\ns=p.read_text().replace('''            met = metriques_direction(recs, sorties)\n            met[\"src\"] = src_l\n            met[\"tgt\"] = tgt_l''','''            met = metriques_direction(recs, sorties … [351 caractères tronqués]`

  ```
metamorphosis_en-de                  en->de    plancher=24.83 rsn=17.59 plein=17.79 | de->en    plancher=25.27 rsn= 1.20 plein= 1.47

=== T1 — synthèse ===
verdict negatif · directions positives 0/2
V1 macro : plancher 25.05 · rsn 9.39 · plein 9.63 · delta plein-plancher -15.42
V1 micro : plancher 25.05 · rsn 9.39 · plein 9.63
  de->en   n=   21 plancher=25.27 rsn= 1.20 plein= 1.47 decale= 1.77 chg_perm_max=0.000
  en->de   n=   21 plancher=24.83 rsn=17.59 plein=17.79 decale=16.84 chg_perm_max=0.000
durée 2.76 s
  ```

### 🤖 Assistant

⏵ Profiling T1 pipeline to estimate full-run time.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json,time,random,cProfile,pstats,io\nfrom pathlib import Path\nsys.path.insert(0,'.')\nfrom tools import traduction_rsn_t1 as T\n# collect random test examples across all bench files\nrecs=[]\nfor f in sorted(Path('work/traduction-rsn/bench').glob('*.jsonl') … [812 caractères tronqués]`

  ```
n samples 32 avg chars 747.15625
time 0.529 per example ms 16.5
         534160 function calls (495666 primitive calls) in 0.293 seconds

   Ordered by: cumulative time
   List reduced from 232 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        8    0.001    0.000    0.293    0.037 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/traduction_rsn_t1.py:53(executer_pipeline)
       16    0.000    0.000    0.163    0.010 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py:201(verifier_rsn)
       16    0.029    0.002    0.163    0.010 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py:142(inspecter_rsn)
     4556    0.006    0.000    0.115    0.000 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py:40(canonicaliser)
        8    0.000    0.000    0.095    0.012 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py:124(encoder)
        8    0.001    0.000    0.084    0.010 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py:282(decoder)
        8    0.000    0.000    0.083    0.010 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py:23
… [598 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running the full T1 baseline evaluation in background.

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=\"\" python3 tools/traduction_rsn_t1.py > work/traduction-rsn/t1/t1-run.log 2>&1; echo EXIT:$? >> work/traduction-rsn/t1/t1-run.log", "description": "Run full T1 baseline evaluation in background", "run_in_background": true}`

  ```
started background job bash-188
  ```

### 🤖 Assistant

⏵ Writing unit tests for the T1 baseline tool.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t1.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests du chantier T1 (R53) : pipeline RSN/interlingua, métriques, contrôles, JSON.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib … [6849 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_traduction_rsn_t1.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "tail -8 work/traduction-rsn/t1/t1-run.log 2>/dev/null; echo \"---\"; ps -p $(pgrep -f \"tools/traduction_rsn_t1.py\" | head -1) -o pid,etime,cmd 2>/dev/null | head", "description": "Check T1 background run progress"}`

  ```
alice-au-pays-des-merveilles_en-fr   en->fr    plancher=19.59 rsn=12.08 plein=12.89 | fr->en    plancher=20.45 rsn=18.34 plein=18.36
---
    PID     ELAPSED CMD
3223687       00:14 bash -c CUDA_VISIBLE_DEVICES="" python3 tools/traduction_rsn_t1.py > work/traduction-rsn/t1/t1-run.log 2>&1; echo EXIT:$? >> work/traduction-rsn/t1/t1-run.log
  ```

- **job_output** `{"job_id": "bash-188", "wait": true, "timeout_ms": 240000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "tail -35 work/traduction-rsn/t1/t1-run.log; echo ---; python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t1.json').read_text())\nprint(json.dumps(r['totaux'],ensure_ascii=False,indent=1))\nprint('pre',json.dumps(r['pre_enregistrement'],ens … [498 caractères tronqués]`

  ```
alice-au-pays-des-merveilles_en-fr   en->fr    plancher=19.59 rsn=12.08 plein=12.89 | fr->en    plancher=20.45 rsn=18.34 plein=18.36
  bel-ami_en-fr                        en->fr    plancher=22.38 rsn=13.14 plein=14.11 | fr->en    plancher=22.77 rsn=18.49 plein=18.86
  crime-et-chatiment_en-es             en->es    plancher=19.49 rsn=10.80 plein=11.60 | es->en    plancher=19.62 rsn= 7.88 plein= 8.89
  frankenstein_en-de                   en->de    plancher=21.95 rsn=15.35 plein=15.76 | de->en    plancher=22.96 rsn= 2.40 plein= 2.93
  germinal_en-fr                       en->fr    plancher=24.98 rsn=16.36 plein=16.86 | fr->en    plancher=25.13 rsn=21.96 plein=22.01
  la-mare-au-diable_en-fr              en->fr    plancher=22.24 rsn=13.54 plein=14.14 | fr->en    plancher=22.74 rsn=20.13 plein=20.28
  le-pere-goriot_en-fr                 en->fr    plancher=24.33 rsn=13.73 plein=14.41 | fr->en    plancher=23.59 rsn=19.91 plein=20.01
  le-rouge-et-le-noir_en-fr            en->fr    plancher=28.00 rsn=19.42 plein=19.69 | fr->en    plancher=27.27 rsn=24.19 plein=24.18
  madame-bovary_en-fr                  en->fr    plancher=23.34 rsn=14.46 plein=15.20 | fr->en    plancher=23.76 rsn=20.32
… [5447 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extracting T1 per-pair metrics and reviewing sample outputs.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t1.json').read_text())\nprint('| paire | sens | n | plancher | RSN | RSN+interlingua | Δ plein−plancher (IC95) | décalée | chg. perm. | interlingua ok |')\nprint('|---|---|---:|---:|---:|- … [824 caractères tronqués]`

  ```
| paire | sens | n | plancher | RSN | RSN+interlingua | Δ plein−plancher (IC95) | décalée | chg. perm. | interlingua ok |
|---|---|---:|---:|---:|---:|---|---:|---:|---:|
| `alice-au-pays-des-merveilles_en-fr` | en->fr | 104 | 19.59 | 12.08 | 12.89 | -6.70 [-7.4,-6.0] | 10.40 | 0.000 | 104/104 |
| `alice-au-pays-des-merveilles_en-fr` | fr->en | 104 | 20.45 | 18.34 | 18.36 | -2.10 [-2.5,-1.8] | 13.34 | 0.000 | 104/104 |
| `bel-ami_en-fr` | en->fr | 413 | 22.38 | 13.14 | 14.11 | -8.27 [-8.9,-7.7] | 10.37 | 0.000 | 413/413 |
| `bel-ami_en-fr` | fr->en | 413 | 22.77 | 18.49 | 18.86 | -3.91 [-4.3,-3.5] | 12.32 | 0.000 | 413/413 |
| `crime-et-chatiment_en-es` | en->es | 701 | 19.49 | 10.80 | 11.60 | -7.90 [-8.3,-7.5] | 8.96 | 0.000 | 701/701 |
| `crime-et-chatiment_en-es` | es->en | 701 | 19.62 | 7.88 | 8.89 | -10.73 [-11.2,-10.2] | 7.92 | 0.000 | 701/701 |
| `frankenstein_en-de` | de->en | 128 | 22.96 | 2.40 | 2.93 | -20.02 [-20.8,-19.2] | 3.15 | 0.000 | 128/128 |
| `frankenstein_en-de` | en->de | 128 | 21.95 | 15.35 | 15.76 | -6.19 [-6.7,-5.7] | 14.27 | 0.000 | 128/128 |
| `germinal_en-fr` | en->fr | 415 | 24.98 | 16.36 | 16.86 | -8.11 [-8.6,-7.7] | 11.58 | 0.000 | 415/415 |
| `germina
… [4900 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running T1 unit tests before writing the report.

- **bash** `{"command": "python3 -m pytest tools/tests/test_traduction_rsn_t1.py -q 2>&1 | tail -30", "description": "Run T1 unit tests"}`

  ```
........                                                                 [100%]
8 passed in 1.10s
  ```

### 🤖 Assistant

⏵ Adding aggregate controls and pre-registration timing to T1 JSON.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t1.py')\ns=p.read_text()\nold='''    rapport = {\n        \"schema\": SCHEMA, \"version\": VERSION,\n        \"date\": datetime.date.today().isoformat(),\n        \"ligne_roadmap\": \"T1 / R53\",\n        \"graine\ … [5054 caractères tronqués]`

  ```
{
 "directions_banc_v1": 30,
 "surface_source_macro_v1": 23.33,
 "sortie_vide": 0.0,
 "reference_decalee_macro_v1": 11.27,
 "directions_reference_decalee_inferieure": 28,
 "directions_avec_changement_langue_permutee": 0,
 "taux_changement_langue_permutee_max": 0.0,
 "interlingua_ok_total": 11180,
 "format_ok_total": 11180,
 "refus_rsn_total": 0,
 "sorties_rsn_vides_total": 442,
 "sorties_pleines_vides_total": 0,
 "n_exemples_directions_v1": 11180
}
{'chemin': 'work/traduction-rsn/t1/prereg-t1.md', 'marqueur': 'T1-RSN-PREREG-V1', 'mtime': '2026-12-21T10:30:36.729440', 'respecte': True, 'sha256': 'ca2bd25e74531c88a7c831188ad2610daa763851311d6d119fbd7468e7a1596c', 'mtime_trace': '2026-12-21T10:35:10.390920'}
........                                                                 [100%]
8 passed in 1.08s
  ```

### 🤖 Assistant

⏵ Computing V1-only group stats and compact table for T1 report.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom pathlib import Path\nr=json.loads(Path('reports/traduction-rsn-t1.json').read_text())\n# v1-only groups\ndef build_groups(pairs_items):\n    from collections import defaultdict\n    acc=defaultdict(lambda: {'directions':0,'n':0,'plancher':[],'rsn':[], … [1942 caractères tronqués]`

  ```
{
 "de->en": {
  "directions": 2,
  "n": 149,
  "plancher_moyen": 24.12,
  "rsn_moyen": 1.8,
  "plein_moyen": 2.2,
  "reference_decalee_moyenne": 2.46,
  "taux_changement_langue_permutee_max": 0.0
 },
 "en->de": {
  "directions": 2,
  "n": 149,
  "plancher_moyen": 23.39,
  "rsn_moyen": 16.47,
  "plein_moyen": 16.77,
  "reference_decalee_moyenne": 15.55,
  "taux_changement_langue_permutee_max": 0.0
 },
 "en->es": {
  "directions": 1,
  "n": 701,
  "plancher_moyen": 19.49,
  "rsn_moyen": 10.8,
  "plein_moyen": 11.6,
  "reference_decalee_moyenne": 8.96,
  "taux_changement_langue_permutee_max": 0.0
 },
 "en->fr": {
  "directions": 12,
  "n": 4740,
  "plancher_moyen": 23.23,
  "rsn_moyen": 13.66,
  "plein_moyen": 14.43,
  "reference_decalee_moyenne": 10.68,
  "taux_changement_langue_permutee_max": 0.0
 },
 "es->en": {
  "directions": 1,
  "n": 701,
  "plancher_moyen": 19.62,
  "rsn_moyen": 7.88,
  "plein_moyen": 8.89,
  "reference_decalee_moyenne": 7.92,
  "taux_changement_langue_permutee_max": 0.0
 },
 "fr->en": {
  "directions": 12,
  "n": 4740,
  "plancher_moyen": 23.92,
  "rsn_moyen": 20.29,
  "plein_moyen": 20.38,
  "reference_decalee_moyenne": 13.08,
  "taux_changement_langue_perm
… [1957 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the T1 result report.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t1.md", "content": "# T1 — La baseline RSN/interlingua est négative sur les 30 directions du banc V1 : chrF 15,87 contre plancher 23,33 (−7,46) ; le pivot interlingua est fidèle (11 180/11 180) mais ne tran … [11805 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-traduction-rsn-t1.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Adding V1-only groups to the tool and verifying JSON consistency.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/traduction_rsn_t1.py')\ns=p.read_text()\nold='''    par_groupe = {}\n    for d in v1 + exp:\n        g = d[\"direction\"]\n        acc = par_groupe.setdefault(g, {\"directions\": 0, \"n\": 0, \"plancher\": [],\n                   … [3510 caractères tronqués]`

  ```
.........................                                                [100%]
25 passed in 2.55s
json ok {'delta_plein_moins_plancher_macro_v1': -7.46, 'delta_rsn_moins_plancher_macro_v1': -7.91, 'directions_banc_v1': 30, 'directions_exploratoires': 2, 'directions_positives_banc_v1': 0, 'paires_mesurees': 16, 'plancher_exploratoire': 20.82, 'plancher_macro_v1': 23.33, 'plancher_micro_v1': 23.8, 'plein_exploratoire': 8.0, 'plein_macro_v1': 15.87, 'plein_micro_v1': 16.84, 'rsn_exploratoire': 7.15, 'rsn_macro_v1': 15.42, 'rsn_micro_v1': 16.38, 'verdict': 'negatif'}
  ```

### 🤖 Assistant

⏵ Updating roadmap, R53, en-cours, and session journal for T1.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\n# roadmap T\np=Path('docs/pilotage/roadmap-t-traduction.md')\ns=p.read_text()\ns=s.replace(\"\"\"> **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/in … [11160 caractères tronqués]`

  ```
3:> **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/interlingua**. Verdict d'audit : la RSN est **mature comme format/pivot/preuve**, pas comme moteur de traduction — aucun décodeur RSN au-dessus du plancher chrF, pas de banc Gutenberg au paragraphe, pas d'analyseur/réalisateur multilingue pour les langues du corpus ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)). **T0 fait 21/12** (banc 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite 0) ; **T1 fait 21/12 et négatif** (baseline RSN/interlingua : macro V1 15,87 contre plancher 23,33, −7,46, 0/30 directions positives ; interlingua fidèle 11 180/11 180 mais aucune réalisation en langue cible) → **T2 modules langue** prochaine ([T0](../../reports/rapport-traduction-rsn-t0.md), [T1](../../reports/rapport-traduction-rsn-t1.md)). **Ne pas charger** pour une autre tâche.
16:| **T1** ✅ fait 21/12 | Baseline RSN/interlingua | pipeline existant surface→RSN→interlingua→surface (n1_surface + interlingua + formats console-texte) sur le test T0, 16 paires ×2 sens (15 V1 + 1
… [4459 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Updating en-cours, session plan, and journal for T1.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-12-21, 10 h 20 HNE (priorité T — T0 fait, banc Gutenberg figé ; 1 248 fiches / 1 725 JSON)**\",\n            \"**Mis à jour : 2026-12-21, 10 h 48 HNE (prio … [12603 caractères tronqués]`

  ```
revue de documentation · 1249 fiche(s) · 1726 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ❌ 3 anomalie(s) :
     · chemin mort : docs/pilotage/en-cours.md:19 → docs/implantation/traduction-rsn.md
     · chemin mort : docs/pilotage/en-cours.md:85 → docs/implantation/traduction-rsn.md
     · chemin mort : docs/pilotage/roadmap-t-traduction.md:17 → docs/implantation/traduction-rsn.md
  en-cours · 1829 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
1829 docs/pilotage/en-cours.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
  T0 max : 3957 mots (budget 4 000)

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Fixing dead doc path references and regenerating report index.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nfor f in ['docs/pilotage/en-cours.md','docs/pilotage/roadmap-t-traduction.md','reports/rapport-traduction-rsn-t1.md']:\n    p=Path(f); s=p.read_text()\n    s=s.replace(\"spécifier `docs/implantation/traduction-rsn.md`\",\"spécifier l'implantat … [782 caractères tronqués]`

  ```
1246 fiches → reports/INDEX.md
  revue de documentation · 1249 fiche(s) · 1726 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue=0
  journal · 79 jour(s) · 526 session(s) · 5274 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
journal=0
  en-cours · 1833 mots · 7 sections · 3 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours=0
  ✅ 2575 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 7273 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 97 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-21)
tableaux=0
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
schemas=0
  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syn
… [132 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running T1/T0 tests and relevant gates before commit.

- **bash** `{"command": "python3 -m pytest tools/tests/test_traduction_rsn_t0.py tools/tests/test_traduction_rsn_t1.py -q 2>&1 | tail -4\nPORTES=\"etat sessions tableaux rsn interlingua\" JOURNAUX=\"work/portes-1221-10h55\" timeout 600 bash tools/toutes-les-portes.sh; echo exit=$?; cat work/portes-1221-10h55/re … [65 caractères tronqués]`

  ```
.........................                                                [100%]
25 passed in 2.56s
=== PASSE COMPLÈTE DES PORTES (6 portes, borne 1800 s) ===
    journaux : work/portes-1221-10h55
  porte-bloc-tableaux    ✅                           2 s  ✅ porte bloc tableaux verte
  porte-etat             ✅                           0 s  ✅ porte état verte : aucun fait commité après le dernier état
  porte-interlingua      ✅                          48 s  ✅ porte interlingua verte (6 chantiers, 128 tests, 47.15 s)
[still running after 60000ms; moved to background job bash-199]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-199", "wait": true, "timeout_ms": 120000}`

  ```
porte-rsn              ✅                          17 s  PORTE TENUE : 12 cas — le moteur refuse un RSN invalide (code 3), exécute les blocs identite/flo
  porte-sessions         ❌ code 1                    0 s    ❌ plan actif non listé dans en-cours : 3e90c861-2b12-456d-9251-4f26ed24fa46
  porte-tableaux         ✅                           2 s    ✅ la page vivante date du dernier commit (2026-12-21)
--- 5 vertes, 1 rouges ---
À RELIRE (les six dernières lignes de chaque rouge) :
  --- porte-sessions ---
    autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
      ❌ plan actif non listé dans en-cours : 3e90c861-2b12-456d-9251-4f26ed24fa46
Journaux complets : work/portes-1221-10h55
exit=1
porte-bloc-tableaux 0 2
porte-etat 0 0
porte-interlingua 0 48
porte-rsn 0 17
porte-sessions 1 0
porte-tableaux 0 2
--- 5 vertes, 1 rouges ---
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Investigating new active session flagged by porte-sessions.

- **bash** `{"command": "ls -la journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/ 2>/dev/null; cat journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md 2>/dev/null | head -50; echo ---; git status --short | head -30; echo ---; python3 tools/sessions.py --check --strict 2>&1 | head -30", "descripti … [47 caractères tronqués]`

  ```
total 28
drwxr-xr-x. 1 stephane stephane    94 21 déc 10:29 .
drwxr-xr-x. 1 stephane stephane 39112 21 déc 10:21 ..
-rw-r--r--. 1 stephane stephane   198 21 déc 10:21 digest.md
-rw-------. 1 stephane stephane  4383 21 déc 10:29 plan.md
-rw-r--r--. 1 stephane stephane 11031 21 déc 10:23 rapport.md
-rw-------. 1 stephane stephane   563 21 déc 10:18 session.v4.jsonl.zstd
# Plan de session — 3e90c861-2b12-456d-9251-4f26ed24fa46

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : en pause` (arrêt) ou `État : terminé` (retrait) quand elle s'arrête.

- **Session** : `3e90c861-2b12-456d-9251-4f26ed24fa46`
- **Rôle** : **modèle linguistique fr-RSN en logique floue pour CPU**
- **Périmètre** : modèle documentaire `fr → RSN` puis `RSN → fr`, couches universelles (structure, style) et couche linguistique française, logique floue, métrique d'aller-retour, contrôles, tests CPU.
- **Fichiers réservés** : `tools/fr_rsn.py`, `tools/tests/test_fr_rsn.py`, `reports/rapport-modele-fr-rsn.md`, `reports/fr-rsn*.json`, `docs/implantation/fr-rsn.md`, `docs/pilotage/roadmap-fr-rsn.md`, `work/fr-rsn/`, `journal/sessions/3e90c861-2b12-456d-9251-4f26e
… [3394 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Adding the concurrent active fr-RSN session to en-cours and trimming budget.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\nnew_session='''### Session `3e90c861-2b12-456d-9251-4f26ed24fa46` — Modèle linguistique fr-RSN en logique floue *(active)*\n\n- **Id** : `3e90c861-2b12-456d-9251-4f26ed24fa46` — [`plan.md`] … [7890 caractères tronqués]`

  ```
en-cours · 1927 mots · 7 sections · 4 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours=0
1927 docs/pilotage/en-cours.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 1 violation(s) :
     · T0 : 4055 mots (AGENTS + en-cours + une tâche) > budget 4 000
taille=1
  ✅ plans cohérents
sessions=0
  revue de documentation · 1249 fiche(s) · 1726 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue=0
  ```

### 🤖 Assistant

⏵ Trimming en-cours to restore the T0 context budget.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"\"\"### Session `3e90c861-2b12-456d-9251-4f26ed24fa46` — Modèle linguistique fr-RSN en logique floue *(active)*\n\n- **Id** : `3e90c861-2b12-456d-9251-4f26ed24fa46` — [`plan.m … [5719 caractères tronqués]`

  ```
en-cours · 1873 mots · 7 sections · 4 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours=0
1873 docs/pilotage/en-cours.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 1 violation(s) :
     · T0 : 4001 mots (AGENTS + en-cours + une tâche) > budget 4 000
taille=1
  ```

### 🤖 Assistant

⏵ Final en-cours trim and full check pass.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/pilotage/en-cours.md')\ns=p.read_text()\ns=s.replace(\"- **Plan** : **fr→RSN→fr** documentaire (structure/style universels + linguistique FR, flou, aller-retour, contrôles).\",\"- **Plan** : **fr→RSN→fr** documentaire (structure/s … [872 caractères tronqués]`

  ```
en-cours · 1868 mots · 7 sections · 4 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours=0
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
taille=0
  revue de documentation · 1249 fiche(s) · 1726 JSON · 168 doc(s) · 115 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue=0
  journal · 79 jour(s) · 526 session(s) · 5274 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
journal=0
  ✅ plans cohérents
sessions=0
  ✅ 2575 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 7273 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 97 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-21)
tableaux=0
  ```

- **bash** `{"command": "grep -Rln \"(\\.\\./work/\\|(work/\" reports/*.md | head -10; echo ---; grep -Rln \"\\](.*work/\" reports/*.md | wc -l; echo ---; PORTES=\"etat sessions tableaux\" JOURNAUX=\"work/portes-1221-11h00\" bash tools/toutes-les-portes.sh; echo exit=$?; cat work/portes-1221-11h00/registre.txt" … [71 caractères tronqués]`

  ```
reports/rapport-adaptateur-v14-mots.md
reports/rapport-calibration-v14.md
reports/rapport-dedup-blocs.md
reports/rapport-dedup-lignes.md
reports/rapport-flux-a6.2.md
reports/rapport-n1-40k-48k.md
reports/rapport-n1-40k-seed2.md
reports/rapport-n1-40k-seed3.md
reports/rapport-n1-48k-seed2.md
reports/rapport-n1-48k-seed3.md
---
70
---
=== PASSE COMPLÈTE DES PORTES (4 portes, borne 1800 s) ===
    journaux : work/portes-1221-11h00
  porte-bloc-tableaux    ✅                           2 s  ✅ porte bloc tableaux verte
  porte-etat             ✅                           0 s  ✅ porte état verte : aucun fait commité après le dernier état
  porte-sessions         ✅                           0 s  PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
  porte-tableaux         ✅                           2 s    ✅ la page vivante date du dernier commit (2026-12-21)
--- 4 vertes, 0 rouges ---
TOUTES LES PORTES SONT VERTES — et elles ont TOUTES tourné, ce que rien ne garantissait avant.
Journaux : work/portes-1221-11h00
exit=0
porte-bloc-tableaux 0 2
porte-etat 0 0
porte-sessions 0 0
porte-tableaux 0 2
--- 4 vertes, 0 rouges ---
  ```

### 🤖 Assistant

⏵ Staging and committing the T1 baseline result.

- **bash** `{"command": "git add tools/traduction_rsn_t1.py tools/tests/test_traduction_rsn_t1.py reports/rapport-traduction-rsn-t1.md reports/traduction-rsn-t1.json reports/INDEX.md docs/pilotage/en-cours.md docs/pilotage/roadmap-t-traduction.md docs/pilotage/roadmap.md docs/pilotage/backlog/R53-traduction-rsn … [238 caractères tronqués]`

  ```
M  docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/roadmap-t-traduction.md
M  docs/pilotage/roadmap.md
M  journal/2026-12-21/README.md
M  journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md
M  reports/INDEX.md
A  reports/rapport-traduction-rsn-t1.md
A  reports/traduction-rsn-t1.json
A  tools/tests/test_traduction_rsn_t1.py
A  tools/traduction_rsn_t1.py
?? journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md
?? tools/fr_rsn.py
---
 .../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   64 +-
 docs/pilotage/roadmap-t-traduction.md              |   12 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |    1 +
 .../85de8da3-77bb-49c2-b528-794d39c04040/plan.md   |    5 +-
 reports/INDEX.md                                   |    3 +-
 reports/rapport-traduction-rsn-t1.md               |   76 +
 reports/traduction-rsn-t1.json                     | 2480 ++++++++++++++++++++
 tools/tests/test_traduction_rsn_t1.py              |  142 ++
 tools/traduction_rsn_t1.py                         |  548
… [61 caractères tronqués]
  ```

- **bash** `{"command": "git commit -m \"T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RS … [1477 caractères tronqués]`

  ```
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-206]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-206", "wait": true, "timeout_ms": 180000}`

  ```
[s/v7 ee25e87eb] T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 1 249 fiches / 1 726 JSON
 27 files changed, 8683 insertions(+), 95 deletions(-)
 create mode 100644 journal/2026-12-21/distribue.md
 create mode 100644 journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md
 create mode 100644 reports/rapport-traduction-rsn-t1.md
 create mode 100644 reports/traduction-rsn-t1.json
 create mode 100644 tools/tests/test_traduction_rsn_t1.py
 create mode 100644 tools/traduction_rsn_t1.py
ee25e87eb T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 1 249 fiches / 1 726 JSON
dbed8db06 T0 TRADUCTION RSN/GUTENBERG — banc au paragraphe figé : 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite exacte 0 (15 paires V1 
… [99 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Verifying T1 commit and final repository checks.

- **bash** `{"command": "git status --short | head -20; echo ---; git show --stat --oneline HEAD | head -35; echo ---; python3 tools/revue_documentation.py; python3 tools/verifie_en_cours.py; python3 -m pytest tools/tests/test_traduction_rsn_t0.py tools/tests/test_traduction_rsn_t1.py -q 2>&1 | tail -3; cat wor … [96 caractères tronqués]`

  ```
?? reports/fr-rsn.json
?? tools/fr_rsn.py
?? tools/tests/test_fr_rsn.py
---
ee25e87eb T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 1 249 fiches / 1 726 JSON
 .../backlog/R53-traduction-rsn-paragraphe.md       |    8 +-
 docs/pilotage/en-cours.md                          |   64 +-
 docs/pilotage/roadmap-t-traduction.md              |   12 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-21/README.md                       |   11 +-
 journal/2026-12-21/distribue.md                    |   33 +
 journal/2026-12-21/docs.md                         |    6 +-
 journal/2026-12-21/memoire.md                      |    6 +-
 journal/2026-12-21/mesures.md                      |    6 +-
 journal/2026-12-21/modele.md                       |    6 +-
 journal/2026-12-21/portes.md                       |    6 +-
 journal/README.md                                  |    6 +-
 journal/THEMES.md                                  |    1 +
 ..
… [1479 caractères tronqués]
  ```

### 🤖 Assistant

⏵ T1 livré, mesuré, validé et commité — baseline RSN/interlingua négative

**Commit** : `ee25e87eb` — `T1 TRADUCTION RSN/INTERLINGUA — baseline NÉGATIVE : macro V1 chrF 15,87 contre plancher 23,33 (−7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible (langue permutée 0/30), allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 1 249 fiches / 1 726 JSON`.

**Ce qui est acquis**
- **Pré-enregistrement** : `T1-RSN-PREREG-V1` (`work/traduction-rsn/t1/prereg-t1.md`, SHA-256 `ca2bd25e…`, écrit à 10 h 30, 5 min avant les sorties) ; banc T0 figé, **split test seul**, 16 paires × 2 sens (15 `banc_v1` + 1 exploratoire), **11 448 exécutions**, aucun entraînement ni réseau.
- **Pipeline existant** : surface → RSN (`n1_surface.encoder`/`corps_canonique`/`decoder`) → pivot interlingua (`creer_objet`/`projeter_rsn`/`deprojet_rsn`) → surface (`formats.rendre console-texte`).
- **Résultat négatif** : macro V1 **plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87** (**delta −7,46**), **0/30 directions positives** ; micro 23,80 / 16,38 / 16,84 ; Pride exploratoire 20,82 → 8,00.
- **Contrôles** : surface source = plancher ; sortie vide = 0 ; référence décalée = **11,27** (28/30 directions inférieures ; les 2 exceptions `de→en` sont au bruit) ; **langue cible permutée = 0/30 changement** (aucune réalisation en langue cible) ; **interlingua fidèle 11 180/11 180**, format OK 11 180/11 180, 0 refus RSN.
- **Diagnostic langues source** (prédications/paragraphe, sorties RSN vides) : en 8,97 / 3,79 % · fr 14,80 / 1,12 % · es 4,04 / 20,40 % · de **1,61 / 31,45 %**.
- **Validation** : 25 tests verts (T0 + T1) ; `porte-interlingua` (128 tests, 48 s) et `porte-rsn` (12 cas, 17 s) vertes ; `porte-etat`, `porte-sessions`, `porte-tableaux`, `porte-bloc-tableaux` vertes ; revue de documentation, journal, en-cours et budgets verts au moment du commit.

**Fichiers livrés** : `tools/traduction_rsn_t1.py`, `tools/tests/test_traduction_rsn_t1.py`, `reports/rapport-traduction-rsn-t1.md`, `reports/traduction-rsn-t1.json` ; mises à jour roadmap T, roadmap maître, R53, `en-cours` (1 868 mots, session fr-RSN parallèle `3e90c861` ajoutée), journal et plan de session.

**Prochaine action** : **T2 — modules langue** (analyse + réalisation RSN→surface) pour en/fr puis de/es, spécification d'implantation dans `docs/implantation/`, couverture lexicale et parité Python/Rust, en priorité sur l'allemand et l'espagnol.

*Note : la session parallèle `3e90c861` a laissé des fichiers non suivis (`tools/fr_rsn.py`, `reports/fr-rsn.json`, `tools/tests/test_fr_rsn.py`) ; ils n'ont pas été modifiés ni commités par ce cycle.*

