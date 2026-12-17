# Session DSH — relecture

- identifiant : `ba0bfc75-6e4f-4370-96ed-4e93ade5db41`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:59:03
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~40 min : préparer deux paquets concrets pour les décisions humaines — (1) l'inventaire des signatures V14 côté Panini (26 signatures et 21 langues pour L) et (2) la liste des pages/scans à vérité humaine pour R4.4.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/, ni le dépôt ../Panini (lecture seule strictement) ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py, tools/porte-n2*, tools/rsn_blocs.py, tools/drvm*.py, tools/n1_surface*.py, reports/README.md, reports/INDEX.md, ni les rapports existants. Tu peux créer work/decisions-2026-12-17/, reports/inventaire-panini-v14.md, reports/inventaire-panini-v14.json, reports/paquet-r44-verite-humaine.md, reports/paquet-r44-verite-humaine.csv/json. Ne tue aucun processus. CPU, pas de GPU.

OBJECTIF 1 — Panini V14 (26 signatures, 21 langues) :
- Inspecter en lecture seule `../Panini/ECOSYSTEME.md`, `../Panini/docs/`, `../Panini/research/data/`, `../Panini/research/spec/`, et les fichiers/références contenant « signature », « V14 », « 14 atomes », « langues », « 21 langues », en évitant les greps sur fichiers énormes (limite par noms d'extensions md/json/py et par taille). Chercher une liste canonique de 26 signatures et/ou des 21 langues ; si elle n'existe pas, inventorier ce qui existe (profils, lexiques, fichiers langues, signatures effectivement présentes) avec chemins, taille, sha256, format et nombre de langues couvertes.
- Écrire reports/inventaire-panini-v14.md + .json : ce qui existe, ce qui manque pour « 26 signatures » et « 21 langues », liste des fichiers candidats, questions précises à trancher par l'humain, et recommandation (p.ex. déclarer la liste dans Panini puis la référencer). Ne modifie aucun fichier Panini.

OBJECTIF 2 — R4.4 vérité humaine des scans :
- Lire `reports/rapport-r44-scans.md` (§ ce qui reste), les JSON `reports/r44-*.json`, et lister les scans réels utilisés (Verne 1/2, chemins réels dans data/ ou work/, pages disponibles, langue, nombre de pages, ce qui est déjà mesuré en WER et ce qui manque : la vérité humaine/parité). Construire un **paquet d'annotation minimal** : un CSV des pages à annoter (identifiant, œuvre, page, chemin image/PDF, nombre de mots approximatif, questions R0.3 concernées si présentes) et un mode d'emploi court (transcrire ou répondre aux questions ; format de rendu) ; si les images/pages ne sont pas accessibles/identifiables, le dire et lister ce qui manque avec chemins.
- Écrire reports/paquet-r44-verite-humaine.md, .json et .csv (sans inventer de pages : uniquement ce qui existe et est vérifiable).

Livrable final : fichiers créés, chemins/hashes, nombre de signatures/langues trouvées ou manquantes, liste des pages R4.4 prêtes ou bloquage, recommandations. Sois précis et concis.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Exploration initiale du dépôt et des sources Panini/R4.4

- **bash** `{"command": "pwd; ls -la; ls -la reports/ | head -60; ls -la ../Panini 2>/dev/null | head -60", "description": "List workspace, reports, and Panini directories"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
total 212
drwxr-xr-x. 1 stephane stephane    786 17 déc 08:50 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane   9916 17 déc 08:50 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 17 déc 09:15 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 17 déc 09:54 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1552 17 déc 08:52 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------
… [8454 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/r44-* reports/rapport-r44-scans.md 2>/dev/null; ls -la work/ 2>/dev/null | head -40; ls -la data/ 2>/dev/null | head -40", "description": "List R4.4 reports, work, and data directories"}`

  ```
-rw-r--r--. 1 stephane stephane 20138  1 nov 01:47 reports/r44-colonnes.json
-rw-r--r--. 1 stephane stephane  4169  1 nov 01:40 reports/r44-cout.json
-rw-r--r--. 1 stephane stephane 21559 31 oct 17:57 reports/r44-ocr-pilote.json
-rw-r--r--. 1 stephane stephane 28280  1 nov 01:04 reports/r44-petit.json
-rw-r--r--. 1 stephane stephane  3949  1 nov 00:56 reports/r44-reel.json
-rw-r--r--. 1 stephane stephane  4149  1 nov 00:56 reports/r44-reel-second.json
-rw-r--r--. 1 stephane stephane  4262  1 nov 01:48 reports/r44-reel-third.json
-rw-r--r--. 1 stephane stephane 35071  1 nov 01:25 reports/r44-rotation.json
-rw-r--r--. 1 stephane stephane 81517  1 nov 02:44 reports/r44-sans-exposants.json
-rw-r--r--. 1 stephane stephane 81397  1 nov 02:44 reports/r44-scans.json
-rw-r--r--. 1 stephane stephane 53168  1 nov 02:45 reports/r44-seed2.json
-rw-r--r--. 1 stephane stephane 53115  1 nov 02:45 reports/r44-seed3.json
-rw-r--r--. 1 stephane stephane 10694  1 nov 01:40 reports/r44-tableaux.json
-rw-------. 1 stephane stephane 23940  1 nov 11:13 reports/rapport-r44-scans.md
total 7104
drwxr-xr-x. 1 stephane stephane    7902 17 déc 09:56 .
drwxr-xr-x. 1 stephane stephane     786 17 déc 08:50 ..
drwx
… [5519 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport R4.4 et repérage des sources Panini

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r44-scans.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r44-scans.md</path>
<type>file</type>
<content>
1: # R4.4 — les scans : la photo passe de 55,9 % à 6,7 % de WER, les colonnes de 89 % à 0,5 %
2: 
3: > **Objet.** La ligne R4.4 était **partielle** : dix pages **rendues** lues, mais aucun scan.
4: > Ce programme fabrique cinq familles de dégradations, mesure ce qu'elles coûtent, ajoute le
5: > prétraitement, la récupération des exposants, l'ordre de lecture des colonnes et les cellules
6: > des tableaux — et valide la chaîne sur un **vrai scan** d'Internet Archive.
7: >
8: > **Ce que ce n'est pas.** Les scans sont **simulés** (il n'y a pas de scanner sur la machine) ;
9: > la validation réelle compare à la **couche OCR** d'Internet Archive, pas à une vérité humaine.
10: > Les deux limites sont dites, pas contournées.
11: 
12: ## Dispositif
13: 
14: - **100 scans simulés** : 10 pages de développement (9 portent les 30 questions du banc R0.3) et
15:   10 pages de test, × **5 familles** : `propre` (contrôle), `photocopie` (200 dpi, flou, 1,2°,
16:   mouchetures, JPEG q45), `photo` (180 dpi, perspective, éclairage inégal + ombre, flou de
17:   mouvement, bruit, JPEG q2
… [24088 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; ls -la ../Panini/docs ../Panini/research ../Panini/research/data ../Panini/research/spec ../Panini/data 2>/dev/null | head -160", "description": "List Panini docs and research directories"}`

  ```
../Panini/data:
total 49792
drwxr-xr-x. 1 stephane stephane     6202  8 sep 07:56 .
drwxr-xr-x. 1 stephane stephane      902 11 déc 22:41 ..
-rw-r--r--. 1 stephane stephane      225 27 jan  2026 acceleration_config.json
-rw-r--r--. 1 stephane stephane    16117 27 jan  2026 analyse_20250922_085336_en.json
-rw-r--r--. 1 stephane stephane    12390 27 jan  2026 analyse_20250922_085336_fr.json
-rw-r--r--. 1 stephane stephane     2737 27 jan  2026 ANALYSE_DETAILLEE_CONCEPTS_20250922.json
-rw-r--r--. 1 stephane stephane     3218 27 jan  2026 ANALYSE_FONCTIONS_LEXICALES_DHATU_20250922.json
-rw-r--r--. 1 stephane stephane     8339 27 jan  2026 analyse_litterature_pertinente.json
-rw-r--r--. 1 stephane stephane    17387 27 jan  2026 analyse_molecules_semantiques_conte.json
-rw-r--r--. 1 stephane stephane     3893 27 jan  2026 analyse_onomastique_20250922_090407_en.json
-rw-r--r--. 1 stephane stephane     5166 27 jan  2026 analyse_onomastique_20250922_090407_fr.json
drwxr-xr-x. 1 stephane stephane      106 27 jan  2026 archives
-rw-r--r--. 1 stephane stephane     8702 27 jan  2026 aspect_dhatu_phase2.json
-rw-r--r--. 1 stephane stephane     8996 27 jan  2026 audit_corpus_planification_extensi
… [11116 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 -c \"\nimport json,glob,os\nfor f in sorted(glob.glob('reports/r44-*.json')):\n    try:\n        d=json.load(open(f))\n    except Exception as e:\n        print(f,'ERR',e); continue\n    print('===',f,os.path.getsize(f))\n    i … [188 caractères tronqués]`

  ```
=== reports/r44-colonnes.json 20138
 keys: ['date', 'ligne', 'nature', 'source', 'familles', 'pages', 'seuils', 'agregat', 'mesures', 'dispositif', 'sonde_trois_colonnes']
=== reports/r44-cout.json 4169
 keys: ['date', 'ligne', 'nature', 'machine', 'agregat', 'pages', 'dispositif']
=== reports/r44-ocr-pilote.json 21559
 keys: ['date', 'ligne', 'dispositif', 'seuils', 'agregat', 'pages', 'questions']
=== reports/r44-petit.json 28280
 keys: ['date', 'ligne', 'corpus', 'nature', 'pipelines', 'exposants', 'colonnes', 'controle_noir', 'agregat', 'entrees', 'dispositif']
=== reports/r44-reel-second.json 4149
 keys: ['date', 'ligne', 'nature', 'reference', 'djvu', 'source', 'note_colonnes', 'agregat', 'pages', 'dispositif']
=== reports/r44-reel-third.json 4262
 keys: ['date', 'ligne', 'nature', 'reference', 'djvu', 'source', 'note_colonnes', 'agregat', 'pages', 'dispositif']
=== reports/r44-reel.json 3949
 keys: ['date', 'ligne', 'nature', 'reference', 'djvu', 'source', 'note_colonnes', 'agregat', 'pages', 'dispositif']
=== reports/r44-rotation.json 35071
 keys: ['date', 'ligne', 'corpus', 'nature', 'pipelines', 'exposants', 'colonnes', 'controle_noir', 'agregat', 'entrees', 'dispositif',
… [850 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des JSON R4.4 réels et recherche Panini V14/signatures/langues

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; for f in reports/r44-reel.json reports/r44-reel-second.json reports/r44-reel-third.json; do echo \"===== $f\"; python3 -m json.tool \"$f\"; done", "description": "Dump real-scan R4.4 JSON files"}`

  ```
===== reports/r44-reel.json
{
    "date": "2026-10-31",
    "ligne": "R4.4",
    "nature": "scan R\u00c9EL",
    "reference": "couche OCR du PDF (Internet Archive) \u2014 pas une v\u00e9rit\u00e9 humaine",
    "djvu": "work/r44/reel/livre_djvu.xml",
    "source": "Voyage au centre de la terre \u2014 Internet Archive voyageaucentrede00vernuoft, scan LuraDocument 300 dpi",
    "note_colonnes": "la r\u00e9f\u00e9rence d'ordre des colonnes ne s'applique qu'aux pages \u00e0 deux colonnes ; l'agr\u00e9gat wer_colonnes m\u00e9lange donc les deux mises en page \u2014 lire le d\u00e9tail page par page",
    "agregat": {
        "pages": 10,
        "mots_reference": 4494,
        "wer": 0.071,
        "wer_brut": 0.0705,
        "rappel": 0.9372,
        "confiance": 91.1,
        "wer_colonnes": 0.8996,
        "wer_colonnes_inverse": 0.9101
    },
    "pages": [
        {
            "page": 30,
            "mots_reference": 482,
            "mots_ocr": 476,
            "wer": 0.0768,
            "wer_brut": 0.0768,
            "rappel": 0.9253,
            "precision": 0.937,
            "confiance": 89.9,
            "trace": [
                "recadrage"
            ],
            "wer
… [16245 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; echo '--- research/data'; ls -la ../Panini/research/data | head -100; echo '--- research/spec'; ls -la ../Panini/research/spec 2>/dev/null; echo '--- research/docs'; ls -la ../Panini/research/docs | head -80; echo '--- Qtrinet docs gre … [230 caractères tronqués]`

  ```
--- research/data
total 104828
drwxr-xr-x. 1 stephane stephane     8154  5 aoû 14:37 .
drwxr-xr-x. 1 stephane stephane     2104 11 déc 18:55 ..
-rw-r--r--. 1 stephane stephane      225 27 jan  2026 acceleration_config.json
-rw-r--r--. 1 stephane stephane    16117 27 jan  2026 analyse_20250922_085336_en.json
-rw-r--r--. 1 stephane stephane    12390 27 jan  2026 analyse_20250922_085336_fr.json
-rw-r--r--. 1 stephane stephane     2737 27 jan  2026 ANALYSE_DETAILLEE_CONCEPTS_20250922.json
-rw-r--r--. 1 stephane stephane     3218 27 jan  2026 ANALYSE_FONCTIONS_LEXICALES_DHATU_20250922.json
-rw-r--r--. 1 stephane stephane     8339 27 jan  2026 analyse_litterature_pertinente.json
-rw-r--r--. 1 stephane stephane    17387 27 jan  2026 analyse_molecules_semantiques_conte.json
-rw-r--r--. 1 stephane stephane     3893 27 jan  2026 analyse_onomastique_20250922_090407_en.json
-rw-r--r--. 1 stephane stephane     5166 27 jan  2026 analyse_onomastique_20250922_090407_fr.json
drwxr-xr-x. 1 stephane stephane      106 27 jan  2026 archives
-rw-r--r--. 1 stephane stephane     8702 27 jan  2026 aspect_dhatu_phase2.json
-rw-r--r--. 1 stephane stephane     8996 27 jan  2026 audit_corpus_planification_exte
… [29243 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- md/json/py <=300KB matching signature/V14/21 langues/14 atomes'; find . -type f \\( -name '*.md' -o -name '*.json' -o -name '*.py' \\) -size -300k -not -path './.git/*' -not -path './.venv/*' -not -path './research/json/*' -pr … [207 caractères tronqués]`

  ```
--- md/json/py <=300KB matching signature/V14/21 langues/14 atomes
./.github/copilot-instructions.md
./docs/rapports/CALIBRATION_VOPT_V3_DENSIFIED_v0.4.0.md
./docs/rapports/PROPAGATION_V14_v0.4.0.md
./docs/rapports/VALIDATION_VOPT_V2_DENSIFIED_v0.4.0.md
./docs/journal-de-bord/2026-04-23.md
./docs/journal-de-bord/2026-04-25.md
./docs/journal-de-bord/2026-04-26.md
./docs/journal-de-bord/2026-04-27.md
./docs/journal-de-bord/2026-04-29.md
./docs/journal-de-bord/2026-04-30.md
./docs/journal-de-bord/2026-05-01.md
./docs/journal-de-bord/2026-05-02.md
./docs/journal-de-bord/README.md
./docs/journal-de-bord/2026-05-05.md
./docs/journal-de-bord/2026-05-06.md
./docs/journal-de-bord/2026-05-07.md
./docs/journal-de-bord/2025-09-07.md
./docs/journal-de-bord/2026-12-11.md
./docs/PLAN_ETUDE_PROTOATHEISTES_v0.1.0.md
./docs/ouvrage/FONDATION-UNIVERSEL-VS-ENCYCLOPEDIQUE.md
./modules/core/filesystem/.github/copilot-instructions.md
./modules/core/semantic/.github/copilot-instructions.md
./modules/core/knowledge/README.md
./modules/data/attribution/.github/copilot-instructions.md
./modules/data/ingestion/.github/copilot-instructions.md
./modules/missions/autonomous/.github/copilot-instructions.md
./modu
… [4338 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de l’inventaire Panini existant et des références aux 26 signatures / 21 langues

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; ls reports/ | grep -iE \"panini|protocole|date|v14|langue|genealog|signature|manifeste|common|commun\" | head -100; echo '--- grep reports for 26 signatures / manifest'; grep -rn -E \"26 signatures|26 textes|manifeste|protocole-date|21 … [155 caractères tronqués]`

  ```
07-mesures-couche-commune.md
banc-generation-v14.json
banc-grammaticalite-v14.json
carte-24langues-3b.json
carte-24langues.json
chef-v14-2k.json
chef-v14-3b.json
chef-v14-folds.json
chef-v14-lectures.json
chef-v14-mlp.json
chef-v14-mlp-torch.json
chef-v14-mots.json
corpus-commun.json
evaluer-langue.json
genealogie-deux-faces.json
jeux-langues-mesures.json
lexique-v14-30k.meta.json
lexique-v14-30k.npz
mif-protocole.json
note-panini-334.md
panini-334.json
panini-manifeste.json
pensee-inventaire-panini.json
pensee-par-langue.json
pont-dhatu-v14-fr.json
pont-dhatu-v14.json
pont-dhatu-v14-ocr.json
pont-dhatu-v14-ocr-pool.json
pont-dhatu-v14-predeclare.json
pont-dhatu-v14-table.json
protocole-date.json
rapport-c8-inter-langue.md
rapport-chef-v14-3b.md
rapport-chef-v14-lectures.md
rapport-chef-v14.md
rapport-chef-v14-mlp.md
rapport-chef-v14-mots.md
rapport-corpus-commun.md
rapport-evaluer-langue.md
rapport-genealogie-deux-faces.md
rapport-inventaire-panini.md
rapport-langues-maitres.md
rapport-mif-protocole.md
rapport-or-roles-protocole.json
rapport-or-roles-protocole.md
rapport-panini-334.md
rapport-panini-manifeste.md
rapport-pensee-par-langue.md
rapport-pont-dhatu-v14-fr.md
rapport-pon
… [16888 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- research/data top-level and relevant dirs'; ls -la research/data/author_profiles/ | head; echo; ls research/data/author_profiles/profiles | wc -l; ls research/spec/author_profiles | head; ls research/spec/author_profiles | wc  … [454 caractères tronqués]`

  ```
--- research/data top-level and relevant dirs
total 32
drwxr-xr-x. 1 stephane stephane   218  1 jui 15:58 .
drwxr-xr-x. 1 stephane stephane  8154  5 aoû 14:37 ..
-rw-r--r--. 1 stephane stephane 22195  1 jui 20:35 crawl_backlog.json
-rw-r--r--. 1 stephane stephane  1648  1 jui 20:35 deep_ingestion_report.json
drwxr-xr-x. 1 stephane stephane     0  1 jui 11:33 fingerprints
drwxr-xr-x. 1 stephane stephane  5784  1 jui 11:50 gutenberg_texts
drwxr-xr-x. 1 stephane stephane  2226  1 jui 11:50 profiles
-rw-r--r--. 1 stephane stephane  3855  1 jui 11:42 sprint1_validation_report.json

58
austen.json
balzac.json
baudelaire.json
brontë.json
carroll.json
chateaubriand.json
chaucer.json
conrad.json
corneille.json
defoe.json
57
--- author_v14_profiles.json head
{
  "herman_melville": {
    "total_words": 43,
    "profile": {
      "ÊTRE": {
        "little": 0.06451612903225806,
        "i": 0.06451612903225806,
        "the": 0.06451612903225806,
        "call": 0.03225806451612903,
        "ishmael": 0.03225806451612903,
        "years": 0.03225806451612903,
        "ago": 0.03225806451612903,
        "mind": 0.03225806451612903,
        "how": 0.03225806451612903,
        "long": 0.032258064
… [13517 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inventaire-panini.md", "limit": 520}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inventaire-panini.md</path>
<type>file</type>
<content>
1: # Inventaire Panini — état daté du 7 novembre 2026
2: 
3: > **Mission.** Inventaire complet et daté des 14 dépôts de l'écosystème Panini pour préparer le
4: > chantier autonome d'une semaine d'intégration avec Drave (`../Qtrinet/`, 7 → 14/11/2026).
5: > **Lecture seule** : aucun commit, aucun fichier de code, de doc ou de configuration modifié,
6: > `git status` lancé avec `--no-optional-locks`. Un seul effet de bord, documenté au §5.7 : un
7: > `sqlite3` de lecture a checkpointé le WAL d'une base de corpus. Les deux seuls fichiers écrits sont ce rapport et son JSON.
8: >
9: > **Méthode.** `git log` / `status` / `submodule status`, lecture des README, docs et journaux de
10: > bord, comptages (`find`, `du`, `wc`), lecture directe des artefacts JSON. **Aucune suite de tests
11: > n'a été exécutée** : les leurs coûtent de 45 min à 3 h 30. Les chiffres cités sont ceux que
12: > Panini **publie**, avec leur date et leur chemin — ils sont repris, pas re-mesurés.
13: 
14: ---
15: 
16: ## 0. Ce qu'il faut retenir
17: 
18: 1. **Un seul dépôt est vivant au sens fo
… [37516 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des 26 signatures (protocole B1) et des 21 langues du corpus commun

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; for f in reports/rapport-protocole-date.md reports/rapport-panini-manifeste.md reports/rapport-genealogie-deux-faces.md reports/rapport-corpus-commun.md; do echo \"######## $f\"; sed -n '1,220p' \"$f\"; done", "description": "Read B1 p … [54 caractères tronqués]`

  ```
######## reports/rapport-protocole-date.md
# B1 — le protocole Panini à date contrôlée : 60 paires, trois strates, et les 26 signatures qui manquent

> **Ligne de roadmap** : **R0.7** (le bloc linguistique) / **L** · **Tâche** : **B1**, suite de la
> note 4A · **Date** : 2026-11-15 · **HEAD mesuré** : `f926b5bc` · **Verdict** : ✅ **le protocole est
> gelé et rejouable ; le §334 seul ne peut pas fournir les 60 paires signées** — 60 paires
> (20 contemporaines / 20 même tradition / 20 même langue), **59 textes**, **27 paires déjà signées**
> (1 G1, 14 G2, 12 G3), **26 textes à signer** par Panini avec le même extracteur V14. Le test n'est
> **pas exécuté** : il attend ces signatures. Le manifeste est
> [`protocole-date.json`](protocole-date.json) ; le dispositif est
> [`../tools/protocole_date.py`](../tools/protocole_date.py).

**En trois lignes.** (1) La suite de 4A n'est pas « 20 paires contemporaines de traditions
différentes » à prendre dans les 44 signatures : le §334 n'en fournit **qu'une** dont les deux
signatures soient déjà mesurées (`book_of_enoch` × `sibylline_oracles`). (2) On peut néanmoins
**geler** les 60 paires : 77 candidates G1, 266 G2, 430 G3 dans les 107 sources d
… [48730 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json, os\nfor f in ['reports/protocole-date.json','reports/panini-manifeste.json','reports/genealogie-deux-faces.json','reports/corpus-commun.json','reports/toutes-langues.json','reports/evaluer-langue.json']:\ … [507 caractères tronqués]`

  ```
===== reports/protocole-date.json 79858 dict
keys: ['tache', 'version', 'titre', 'date', 'commit_drave', 'commit_panini', 'sources', 'protocole', 'pre_enregistrement', 'faisabilite', 'composition', 'paires', 'textes', 'a_signer', 'commande', 'limites']
  tache : "B1"
  version : "1.0"
  titre : "Protocole Panini à date contrôlée — 60 paires en trois groupes"
  date : "2026-11-15"
  commit_drave : "f926b5bc6d8da64ffb1c59a6dbc8a6fcfd1c9888"
  commit_panini : {"attendu_4a": "e10d695e65f52031222819cb1bdbb290d08f8e57", "lu": "9b80c323629be60c68696f5c5a21f37ad9420073", "identique": false, "note": "Le HEAD de Panini peut avancer ; les SHA-256 des artefacts §334 sont la référence."}
  sources : {"paires334": {"chemin": "Panini/research/nipada/falsification/pairs334_axes_v1.json", "sha256": "8de7a6797d5316293bd29c3e5ac070d2ef5582acdeb96b286397237540528777"}, "graphe334": {"chemin": "Panini/research/nipada/falsification/nipada_v334_graph_v35.json", "sha256": "9ddf050aa1699a3c345c6b9e8ad973b8
  protocole : {"question": "Après contrôle de la filiation (famille, topologie) et de la surface (langue source), l'écart de dates ajoute-t-il de la distance entre les signatures V14 ? C'est l'avertissem
… [5603 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- analytic sigs location'; find research -name 'analytic_sigs*' -o -name 'pairs334_axes_v1.json' -o -name 'nipada_v150_validation.json' 2>/dev/null | head -20; echo '--- data v14 files metadata'; ls -la research/data/v14_lexicon … [1154 caractères tronqués]`

  ```
--- analytic sigs location
research/nipada/falsification/analytic_sigs_v1.json
research/nipada/falsification/nipada_v150_validation.json
research/nipada/falsification/pairs334_axes_v1.json
--- data v14 files metadata
-rw-r--r--. 1 stephane stephane    5604  2 jui 11:18 research/data/author_v14_profiles.json
-rw-r--r--. 1 stephane stephane    6045  5 aoû 14:03 research/data/udhr_convergence_v14.json
-rw-r--r--. 1 stephane stephane    2409  5 aoû 14:03 research/data/udhr_decomposed_v14.json
-rw-r--r--. 1 stephane stephane 3869584  4 jui 13:04 research/data/v14_lexicon_enriched.json
-rw-r--r--. 1 stephane stephane 3869584  4 jui 13:04 research/spec/lexicon_enriched.json

=== research/data/v14_lexicon_enriched.json size 3869584 sha256 4cc1b9d9ebc8bc58e3182a5f0238053b49cba1cafd64dc3b3fbd5f2d6e8d5b21 type dict
 keys 1 ['en']
 sample en : {"ÊTRE": ["a", "abilities", "abolish", "acknowledged", "actual", "ago", "albedo", "algonkin", "all", "am", "amerika", "an", "anarchism", "angelika", "any", "appear", "are", "arrows", "astronomical", "authority", "baudykin", "be", "been", "being", "be

=== research/spec/lexicon_enriched.json size 3869584 sha256 4cc1b9d9ebc8bc58e3182a5f0238053b49cba1cafd64
… [1731 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des scans réels R4.4 et de l’état V14 actuel côté Panini

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; echo '--- work/r44'; find work/r44 -maxdepth 4 -printf '%y %s %p\\n' 2>/dev/null | sort -k3 | head -200; echo '--- data r44'; find data -maxdepth 3 -iname '*r44*' -o -iname '*verne*' -o -iname '*germinal*' 2>/dev/null | head -100; echo … [201 caractères tronqués]`

  ```
--- work/r44
d 2344 work/r44
d 854 work/r44/colonnes
f 5803 work/r44/colonnes/colonnes-deux-p10.pdf
f 5889 work/r44/colonnes/colonnes-deux-p1.pdf
f 5804 work/r44/colonnes/colonnes-deux-p2.pdf
f 5774 work/r44/colonnes/colonnes-deux-p3.pdf
f 5778 work/r44/colonnes/colonnes-deux-p4.pdf
f 5854 work/r44/colonnes/colonnes-deux-p5.pdf
f 5778 work/r44/colonnes/colonnes-deux-p6.pdf
f 5752 work/r44/colonnes/colonnes-deux-p7.pdf
f 5830 work/r44/colonnes/colonnes-deux-p8.pdf
f 5820 work/r44/colonnes/colonnes-deux-p9.pdf
f 5418 work/r44/colonnes/colonnes-mono-p10.pdf
f 5470 work/r44/colonnes/colonnes-mono-p1.pdf
f 5410 work/r44/colonnes/colonnes-mono-p2.pdf
f 5367 work/r44/colonnes/colonnes-mono-p3.pdf
f 5384 work/r44/colonnes/colonnes-mono-p4.pdf
f 5448 work/r44/colonnes/colonnes-mono-p5.pdf
f 5388 work/r44/colonnes/colonnes-mono-p6.pdf
f 5354 work/r44/colonnes/colonnes-mono-p7.pdf
f 5420 work/r44/colonnes/colonnes-mono-p8.pdf
f 5412 work/r44/colonnes/colonnes-mono-p9.pdf
f 19656 work/r44/colonnes.json
f 1808 work/r44/colonnes.log
f 119950 work/r44/colonnes/manifeste.json
f 9281 work/r44/colonnes-nouveau.json
f 1491 work/r44/colonnes-nouveau.log
d 804 work/r44/colonnes/rendus
f 681843 work/r44
… [11509 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; sed -n '1,260p' tools/mesurer_reel.py", "description": "Read real-scan measurement tool"}`

  ```
#!/usr/bin/env python3
"""mesurer_reel.py — R4.4 : un VRAI scan, et un jumeau qui n'est pas parfait.

POURQUOI CE FICHIER. Les scans de `simuler_scan.py` sont des dégradations **simulées** : ils
mesurent la robustesse, pas la réalité du papier. Il n'y a pas de scanner sur la machine, mais
il y a des scans publics : ce banc prend un PDF **réellement scanné** (Internet Archive, OCR
d'éditeur) et compare notre lecture à la **couche texte du PDF** — page par page, même page.

CE QUE LA MESURE VAUT, ET CE QU'ELLE NE VAUT PAS. La référence est la couche OCR d'Internet
Archive : ce n'est PAS une vérité humaine, c'est un **autre moteur**. Le WER mesure donc un
**accord entre moteurs** sur un vrai scan, pas une exactitude absolue — c'est écrit dans la
fiche. Ce que ce banc prouve : la chaîne tourne sur du papier réel, sans vérité terrain
fabriquée, et le prétraitement y fait (ou n'y fait pas) ce qu'il promet.

SOURCE UTILISÉE (domaine public) :
  https://archive.org/download/voyageaucentrede00vernuoft/voyageaucentrede00vernuoft.pdf
  Jules Verne, *Voyage au centre de la terre* — scan LuraDocument, 300 dpi, 244 pages.

Usage :
  python3 tools/mesurer_reel.py --pdf work/r44/reel/livre.pdf --p
… [8825 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- git log recent (no locks)'; git --no-optional-locks log -15 --date=short --format='%h %ad %s' 2>/dev/null; echo '--- research git log recent'; git --no-optional-locks -C research log -20 --date=short --format='%h %ad %s' 2>/de … [473 caractères tronqués]`

  ```
--- git log recent (no locks)
2f9860f3 2026-12-11 docs(archive): research publié — tag, branche et pointeur parent dans l'index
9fb25faa 2026-12-11 chore(submodule): bump research — archive de 50 092 fichiers
a142a6e9 2026-12-11 chore(archive): retire legacy/, docs/archive/ et docs/ouvrage — tag archive-2026-12-11
1709e5dc 2026-12-11 docs: committer les ensembles non suivis avant archivage
a166986f 2026-12-11 docs(archive): l'historique git est l'archive — tag, retrait, index
cacffc78 2026-12-11 docs(structure): préciser la phase 0 — poser la spec sans rien supprimer
d47c4286 2026-12-11 docs(structure): proposition de refonte — 9 dépôts actifs, archives et données séparées
3a74420b 2026-12-11 docs(ecosysteme): noyau à couches, universalité du domaine, refus des universaux nommés
65eb8214 2026-12-11 docs(ecosysteme): « natif » est une qualité de modèle, MoE et domaine de validité
89c01833 2026-12-11 docs(ecosysteme): le fait comme unité de promotion, Drave comme hôte
99e4c1a1 2026-12-11 docs(journal): réflexions après Drave-natif — auto-exploitation, divergence, test de la compréhension
8c741007 2026-12-11 docs(ecosysteme): Drave-natif, auto-exploitation du noyau, compression évolut
… [5861 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inventaire précis des fichiers V14 Panini et des scans réels R4.4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; echo '--- work/r44/reel'; find work/r44/reel -maxdepth 2 -printf '%y %s %TY-%Tm-%Td %p\\n' 2>/dev/null | sort -k4; echo '--- work/r44 top-level dirs and manifests'; ls -la work/r44 | grep -vE '^-.*(png|log)$' | head -80; echo '--- sear … [170 caractères tronqués]`

  ```
--- work/r44/reel
d 2988 2026-11-01 work/r44/reel
f 6034391 2026-11-01 work/r44/reel/germinal_djvu.xml
f 3796060 2026-11-01 work/r44/reel/germinal-p100-net.png
f 1133691 2026-11-01 work/r44/reel/germinal-p100.png
f 2509988 2026-11-01 work/r44/reel/germinal-p120-net.png
f 1104847 2026-11-01 work/r44/reel/germinal-p120.png
f 1665213 2026-11-01 work/r44/reel/germinal-p140-net.png
f 736454 2026-11-01 work/r44/reel/germinal-p140.png
f 2458535 2026-11-01 work/r44/reel/germinal-p160-net.png
f 1169237 2026-11-01 work/r44/reel/germinal-p160.png
f 2382603 2026-11-01 work/r44/reel/germinal-p180-net.png
f 1053169 2026-11-01 work/r44/reel/germinal-p180.png
f 2354713 2026-11-01 work/r44/reel/germinal-p200-net.png
f 1110211 2026-11-01 work/r44/reel/germinal-p200.png
f 3890187 2026-11-01 work/r44/reel/germinal-p220-net.png
f 1067433 2026-11-01 work/r44/reel/germinal-p220.png
f 2329728 2026-11-01 work/r44/reel/germinal-p40-net.png
f 1020986 2026-11-01 work/r44/reel/germinal-p40.png
f 2243580 2026-11-01 work/r44/reel/germinal-p60-net.png
f 1033667 2026-11-01 work/r44/reel/germinal-p60.png
f 1596620 2026-11-01 work/r44/reel/germinal-p80-net.png
f 692516 2026-11-01 work/r44/reel/germinal-p80.png
f 132
… [7863 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json, os, hashlib, glob\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef meta(rel):\n    p=base+rel\n    if not os.path.exists(p): return rel+' MISSING'\n    h=hashlib.sha256(open(p,'rb').read()).hex … [2255 caractères tronqués]`

  ```
ECOSYSTEME.md | 31592 o | sha256 6fae4615b9555837… | 1797028855.8375556
research/nipada/falsification/analytic_sigs_v1.json | 22381 o | sha256 8aa9c1d50d89e4dc… | 1792332223.3189955
research/nipada/falsification/pairs334_axes_v1.json | 203783 o | sha256 8de7a6797d531629… | 1792332223.3409958
research/nipada/falsification/nipada_v334_graph_v35.json | 3247193 o | sha256 9ddf050aa1699a3c… | 1779579398.9616504
research/src/nipada/core/hardware_mapping.py | 27304 o | sha256 89165fa33e5c5fd6… | 1792332223.3499959
research/src/nipada/signing/language_genealogy.py | 15731 o | sha256 89b025d273afdd15… | 1779657009.7486517
research/data/udhr_corpus.json | 235085 o | sha256 531bc75c4d926cab… | 1785853593.595525
research/data/udhr_decomposed_v14.json | 2409 o | sha256 8f38ebea9fb97631… | 1785953038.9812484
research/data/udhr_convergence_v14.json | 6045 o | sha256 2625911da45a9ac7… | 1785953038.9824262
research/data/v14_lexicon_enriched.json | 3869584 o | sha256 4cc1b9d9ebc8bc58… | 1783184679.1347735
research/spec/lexicon_enriched.json | 3869584 o | sha256 4cc1b9d9ebc8bc58… | 1783184679.177774
research/data/author_v14_profiles.json | 5604 o | sha256 1e163ff352a71947… | 1783005501.458667

--- an
… [3899 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- grep V14/signature-related in ECOSYSTEME and recent journals'; grep -n -iE \"V14|signature|21 langues|26 sign|Drave\" ECOSYSTEME.md | head -80; echo '--- journal 2026-12-11 keywords'; grep -n -iE \"V14|signature|21 langues|26| … [875 caractères tronqués]`

  ```
--- grep V14/signature-related in ECOSYSTEME and recent journals
1:# Écosystème Panini ↔ Drave — carte des projets
16:sémantique. **Drave** est le **substrat** : il fait tourner des modules, dans tous les régimes, et
37:geste d'exécution de la promotion — c'est le rôle de Drave. Domaine de validité : **Q25**.
59:> **L'universalité est une propriété du domaine, pas du vocabulaire.** Les universaux nommés — V14,
76:### 1.2 Drave — l'hôte, la colle et les modèles natifs
78:**Drave = moteur IA, et l'hôte.** Il n'**est** aucun des trois régimes : il fonctionne **dans tous**,
81:**« Natif » est une qualité du modèle, pas un second moteur.** Drave charge des modèles **standard**
82:(importés, non natifs) ; un modèle est **natif Drave** quand il est stocké dans le **format propre à
83:Drave** et exploite l'architecture par **flux d'événements**. Un modèle natif peut être **neuronal,
86:**NIPADA est une source pour Drave.** `nipada-public` porte le **savoir commun et public** ; des
93:  Dr["Drave — colle<br/>permutation de modules"] -.-> Ne
98:| Drave fournit | Panini fournit |
104:> **Conséquence sur D3 — Drave est l'hôte, toujours.** Les modules Panini s'exécutent **dans**
105:> Drave ; l
… [10541 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Clarification des scans réels (dont proces.pdf) et recensement exhaustif des fichiers V14 Panini

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,glob,os\nfor f in ['work/r44/reel.json','work/r44/reel2.json','work/r44/reel3.json','work/r44/reel4.json','work/r44/journal.md']:\n    if not os.path.exists(f): continue\n    print('=====',f)\n    if f.end … [683 caractères tronqués]`

  ```
===== work/r44/reel.json
{
 "date": "2026-10-31",
 "ligne": "R4.4",
 "nature": "scan RÉEL",
 "reference": "couche OCR du PDF (Internet Archive) — pas une vérité humaine",
 "djvu": "work/r44/reel/livre_djvu.xml",
 "source": "livre.pdf",
 "note_colonnes": "la référence d'ordre des colonnes ne s'applique qu'aux pages à deux colonnes ; l'agrégat wer_colonnes mélange donc les deux mises en page — lire le détail page par page",
 "agregat": {
  "pages": 10,
  "mots_reference": 4494,
  "wer": 0.071,
  "wer_brut": 0.0705,
  "rappel": 0.9372,
  "confiance": 91.1,
  "wer_colonnes": 0.8996,
  "wer_colonnes_inverse": 0.9101
 }
}
pages [30, 50, 70, 90, 110, 130, 150, 170, 190, 210] source livre.pdf
===== work/r44/reel2.json
{
 "date": "2026-10-31",
 "ligne": "R4.4",
 "nature": "scan RÉEL",
 "reference": "couche OCR du PDF (Internet Archive) — pas une vérité humaine",
 "djvu": "work/r44/reel/verne2_djvu.xml",
 "source": "verne2.pdf",
 "note_colonnes": "la référence d'ordre des colonnes ne s'applique qu'aux pages à deux colonnes ; l'agrégat wer_colonnes mélange donc les deux mises en page — lire le détail page par page",
 "agregat": {
  "pages": 10,
  "mots_reference": 2686,
  "wer": 0.3626,
  "we
… [8324 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,glob,hashlib\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\n# 1) author profiles sample\np=base+'research/data/author_profiles/profiles/jules_verne.json'\nprint('--- author profile sample', os. … [1111 caractères tronqués]`

  ```
--- author profile sample 13386
keys ['author_id', 'name', 'birth_year', 'death_year', 'age_at_peak', 'country', 'period', 'language', 'aggregate_v14', 'top_atoms', 'dominant_dhatus', 'atom_words', 'works', 'facts', 'words_processed', 'n_works']
{"author_id": "jules_verne", "name": "Jules Verne", "birth_year": 1828, "death_year": 1905, "age_at_peak": 1865, "country": "FR", "period": "Realist", "language": "fr", "aggregate_v14": {"ÊTRE": 0.046801872074883, "DIFFÉRENCE": 0.1606864274570983, "RAPPORT": 0.026521060842433702, "SUJET": 0.31201248049922, "TEMPS": 0.078003120124805, "MODALITÉ": 0.0015600624024961001, "NOMBRE": 0.265210608424337, "ESPACE": 0.093603744149766, "OPÉRATION": 0.015600624024960999}, "top_atoms": [["SUJET", 0.31201248049922], ["NOMBRE", 0.265210608424337], ["DIFFÉRENCE", 0.1606864274570983], ["ESPACE", 0.093603744149766], ["TEMPS", 0.078003120124805]], "dominant_dhatus": [["EXIST", 4.62962962962963], ["REL", 4.62962962962963], ["LOCATE", 1.984126984126984], ["FEEL", 1.3227513227513228], ["TRANS", 0.6613756613756614]], "atom_words": {"SUJET": [["tout", 700], ["cyrus", 600], ["son", 500], ["smith", 500], ["dix", 400], ["mars", 200], ["savant", 200], ["verne", 100], 
… [1592 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- philosophy-theory'; find research/philosophy-theory -maxdepth 2 -type f -printf '%s %p\\n' 2>/dev/null | sort -k2 | head -80; echo '--- research top dirs'; ls -la research | head -60; echo '--- grep V14/21 langues/26 signature … [515 caractères tronqués]`

  ```
--- philosophy-theory
13821 research/philosophy-theory/ANALYSE_INCOHERENCES_THEORIQUES_v0.1.md
4811 research/philosophy-theory/APPROCHE_NOYAU_REVERIFIEE_v1.0.md
6323 research/philosophy-theory/AUDIT_BIBLIOGRAPHIQUE_SYSTEMATIQUE_v0.1.md
18600 research/philosophy-theory/DOCUMENT_DE_CONTEXTE_v2.0.md
17725 research/philosophy-theory/DOCUMENT_DE_CONTEXTE_v3.0.md
8233 research/philosophy-theory/GRILLE_ABLATION_V14_v0.1.md
3158 research/philosophy-theory/LANGAGES_CONTENEURS_v1.0.md
12818 research/philosophy-theory/LEXIQUE_TRANSMISSION_V15_MULTILINGUE_v0.1.md
15983 research/philosophy-theory/PANINI_PHILOSOPHY_ANALYSIS.md
28624 research/philosophy-theory/PANINI_WHITEPAPER.md
17117 research/philosophy-theory/PORTEFEUILLE_CANDIDATS_NOYAU_v1.0.md
6732 research/philosophy-theory/PREDICTION_V16_CORPUS_334_v0.1.md
13209 research/philosophy-theory/PROPOSITION_CANDIDAT_ORIGINAL_V15_TRANSMISSION_v0.1.md
5651 research/philosophy-theory/RECHERCHE_INITIATIVES_NOYAU_DEDUCTIF_v1.0.md
7233 research/philosophy-theory/REVISION_FONDATIONS_CORE_CERTITUDES_v1.0.md
6088 research/philosophy-theory/REVISION_FONDATIONS_NOYAU_QUESTIONNEMENTS_v1.0.md
4990 research/philosophy-theory/REVISION_MODELE_ANALYTIQUE_GENERAT
… [6412 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recensement des signatures V14 existantes (44, 57, 58 profils) et contrôle de non-modification Panini

- **job_kill** `{"job_id": "bash-1590", "reason": "Grep trop large sur reports/tools/work ; recherche ciblée suffit"}`

  ```
requested cancellation of job bash-1590
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,glob,hashlib\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\n# author_profiles data\nprofdir=base+'research/data/author_profiles/profiles'\nfiles=sorted(glob.glob(profdir+'/*.json'))\nprint('dat … [1798 caractères tronqués]`

  ```
data author profile files: 58
aggregate_v14 key-count distribution: {9: 19, 0: 5, 14: 34}
languages: {'fr': 20, 'en': 37, None: 1}
n_works sum: 53 words_processed sum: 3731519
atoms present: {'ÊTRE': 53, 'DIFFÉRENCE': 53, 'RAPPORT': 53, 'SUJET': 53, 'TEMPS': 53, 'MODALITÉ': 53, 'NOMBRE': 53, 'ESPACE': 53, 'OPÉRATION': 53, 'ORIENTATION': 34, 'FONCTION': 34, 'STRUCTURE': 34, 'SYMÉTRIE': 34, 'ÉQUATION': 34}
research/data/author_profiles/profiles 58
research/spec/author_profiles 57
research/data/author_profiles/gutenberg_texts 151
spec profile austen.json keys ['@nipada', '@version', '@provenance', 'author', 'grammar_weights', 'dominant_rule', 'stylistic_fingerprint', 'stats']
spec profile balzac.json keys ['@nipada', '@version', '@provenance', 'author', 'grammar_weights', 'dominant_rule', 'stylistic_fingerprint', 'stats']
spec profile baudelaire.json keys ['@nipada', '@version', '@provenance', 'author', 'grammar_weights', 'dominant_rule', 'stylistic_fingerprint', 'stats']
author_v14_profiles: 5 keys: ['herman_melville', 'jane_austen', 'charles_dickens', 'william_shakespeare', 'mark_twain'] languages?
virtual_authors type dict len 5
 keys ['format', 'total', 'known_lexicons', 'traditio
… [53 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- falsification dir'; ls -la research/nipada/falsification | head -80; echo '--- signature-ish files anywhere in research (excluding caches/venv)'; find research -type f \\( -iname '*sig*' -o -iname '*v14*' -o -iname '*lexic*' - … [452 caractères tronqués]`

  ```
--- falsification dir
total 212144
drwxr-xr-x. 1 stephane stephane   21326 18 oct 10:03 .
drwxr-xr-x. 1 stephane stephane     650  4 jun  2026 ..
-rw-r--r--. 1 stephane stephane   22381 18 oct 10:03 analytic_sigs_v1.json
-rw-r--r--. 1 stephane stephane    7048 18 oct 10:03 axeA_p1_subset_v1.json
-rw-r--r--. 1 stephane stephane    1644 18 oct 10:03 benchmark_generatif_analytique_v1.json
-rw-r--r--. 1 stephane stephane    4228 18 oct 10:03 benchmark_generatif_clean_v1.json
-rw-r--r--. 1 stephane stephane    9358  8 sep 15:34 benchmark_generatif_contenu_v1.json
-rw-r--r--. 1 stephane stephane    6059 18 oct 10:03 benchmark_generatif_corpus_v1.json
-rw-r--r--. 1 stephane stephane    2200 18 oct 10:03 benchmark_generatif_v1.json
-rw-r--r--. 1 stephane stephane   25410 30 avr  2026 circular_translation_test.json
-rw-r--r--. 1 stephane stephane    1738 18 oct 10:03 container_profiles_v1.json
-rw-r--r--. 1 stephane stephane    7948 28 jun 19:53 context_q1_embedding.json
-rw-r--r--. 1 stephane stephane    3849 28 jun 19:48 context_q1_normalized.json
-rw-r--r--. 1 stephane stephane   11481 28 jun 19:32 context_q1_translation_drift.json
-rw-r--r--. 1 stephane stephane     773 28 jun 19:32 con
… [13187 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des artefacts de signatures Panini (44, 57, corpus signés multilingues) et couverture des 21 langues

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef load(rel):\n    p=base+rel\n    if not os.path.exists(p): return None\n    try: return json.load(open(p))\n    except Exception as e: return { … [2063 caractères tronqués]`

  ```
=== research/nipada/falsification/structured_sigs_v1.json 
  dict(39) keys=['2_esdras', 'aristotle_categories', 'aristotle_de_caelo', 'aristotle_nicomachean_ethics', 'aristotle_parts_of_animals', 'aristotle_posterior_analytics', 'aristotle_prior_analytics', 'bengio_2003']
    2_esdras -> dict(7) keys=['sig14', 'sig56', 'pos', 'dep', 'enriched', 'delta', 'layers']
       sample sig14 -> {"ÊTRE": 0.00517688, "DIFFÉRENCE": 0.13001696, "RAPPORT": 0.0, "ORIENTATION": 8.926e-05, "SUJET": 0.00687275, "TEMPS": 0.03921335, "MODALITÉ": 0.0, "NOMBRE": 0.49501651, "ESPACE": 0.0, "OPÉRATION": 0.09380857, "FONCTION"
    aristotle_categories -> dict(7) keys=['sig14', 'sig56', 'pos', 'dep', 'enriched', 'delta', 'layers']
       sample sig14 -> {"ÊTRE": 0.01732908, "DIFFÉRENCE": 0.13591689, "RAPPORT": 0.00788861, "ORIENTATION": 0.00732822, "SUJET": 0.02336408, "TEMPS": 0.18333477, "MODALITÉ": 0.00064661, "NOMBRE": 0.16768687, "ESPACE": 0.00025864, "OPÉRATION": 
    aristotle_de_caelo -> dict(7) keys=['sig14', 'sig56', 'pos', 'dep', 'enriched', 'delta', 'layers']
       sample sig14 -> {"ÊTRE": 0.02783577, "DIFFÉRENCE": 0.12140678, "RAPPORT": 0.00690541, "ORIENTATION": 0.00540656, "SUJET": 0.0381671
… [8248 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json\nd=json.load(open('reports/panini-manifeste.json'))\nm=d['manifeste']\nprint('manifest keys:',list(m.keys()))\nfor k,v in m.items():\n    if isinstance(v,list): print(k,'list',len(v), json.dumps(v[:2],ensu … [971 caractères tronqués]`

  ```
manifest keys: ['n_textes', 'n_deja_signes', 'n_a_signer', 'n_paires', 'a_signer', 'sources_courtes', 'doublons_sources', 'hors_protocole_sans_signature', 'reduction_effective', 'format', 'commandes']
n_textes 59
n_deja_signes 33
n_a_signer 26
n_paires 60
a_signer list 26 [{"id": "apastamba_grhya_sutra", "annee": -400, "langue": "san", "famille": "INDIAN", "source_url": "https://www.sacred-texts.com/hin/sbe30/", "fichier_source": "nipada/corpus/_cache/sources/apastamba_grhya_sutra.txt", "source_sha256": "f7443b99845c0bd7643d648fcc3323f51deed449166e869f2b627f3defdc4f8e", "mots": 770, "seuil_300": true, "usage": 1, "paires": ["G1-05"], "dans_655": false, "signature_graphe_v35": false, "doublon_de": ["hiranyakesi_grhya_sutra"], "signature_deja_disponible_via": []}, 
sources_courtes list 3 ["epicurus_letters", "sextus_pyrrho"]
doublons_sources list 6 [{"sha256": "f7443b99845c0bd7643d648fcc3323f51deed449166e869f2b627f3defdc4f8e", "ids": ["apastamba_grhya_sutra", "hiranyakesi_grhya_sutra"], "signes": [], "a_signer": ["apastamba_grhya_sutra", "hiranyakesi_grhya_sutra"], "mots": 770}, {"sha256": "62a07681bbbc311e807d2e488883557601bd7f48210fd9d1b6b092ddf65a4fcd", "ids": ["baudhayana_dharmas
… [4023 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; for f in tools/panini_signatures_26.py; do echo \"##### $f\"; sed -n '1,220p' \"$f\"; done", "description": "Read Panini 26-signature command script"}`

  ```
##### tools/panini_signatures_26.py
#!/usr/bin/env python3
"""panini_signatures_26.py — W4 : le signeur V14 à lancer côté Panini/NIPADA.

Ce script est **côté Panini** : il lit les sources du §334, re-extrait les 44
signatures de référence pour la calibration, puis signe les 26 textes du
manifeste W4 avec le **même** extracteur (`sign_analytic`). Il n'écrit jamais
dans l'arborescence Panini : `--sortie` doit être hors de `--panini`.

Usage (depuis un checkout de Panini, avec son venv) :
  cd /chemin/vers/Panini/research
  .venv/bin/python /chemin/vers/Qtrinet/tools/panini_signatures_26.py \
    --manifeste /chemin/vers/Qtrinet/reports/panini-manifeste.json \
    --sortie /tmp/panini-v14-26.json

Sortie : un JSON `{instrument, commit, calibration, signatures, sources}`.
Code de sortie : 0 = calibration et 26 signatures OK ; 2 = calibration
incomplète (le test ne doit pas être lancé) ; 3 = source absente ou signature
invalide. Le fichier est écrit dans tous les cas, pour que Panini voie le
diagnostic.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import math
import pathlib
import subprocess
import sys

sys.dont_write_bytecod
… [7726 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse détaillée des corpus signés multilingues Panini et recherche des 26 textes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,glob\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef load(rel):\n    p=base+rel\n    return json.load(open(p)) if os.path.exists(p) else None\nfor rel in ['research/nipada/corpus/signed_corp … [1417 caractères tronqués]`

  ```
=== research/nipada/corpus/signed_corpus_v295_multilingual.json keys ['version', 'section', 'description', 'date', 'n_docs', 'languages', 'signed']
  version : v295
  section : §295
  description : Corpus multilingue — ancres H_lang V14 §295
  date : 2026-05-21T21:16:43.873524+00:00
  n_docs : 32
  languages list 3
  sample "deu"
  signed list 32
  sample {"local_id": "plato_republic_jowett", "graph_node_id": "plato_republic_jowett", "catalog": "multilingual_v295", "tradition_label": "GRECO_PLATONIC", "lang": "eng", "n_chars": 1194443, "n_words": 217836, "v14_signature": {"ÊTRE": 0.17816989, "DIFFÉRENCE": 0.13343223, "RAPPORT": 0.04840725, "ORIENTATION": 0.04138039, "SUJET": 0.10118676, "TEMPS": 0.0537945, "MODALITÉ": 0.06144597, "NOMBRE": 0.05847908, "ESPACE": 0.07253279, "OPÉRATION": 0.042005, "FONCTION": 0.02318863, "STRUCTURE": 0.06527171, "SYMÉTRIE": 0.05598064, "ÉQUATION": 0.06472517}, "v14_top3": [["ÊTRE", 0.17816989], ["DIFFÉRENCE", 0.1
  signed first -> {"local_id": "plato_republic_jowett", "graph_node_id": "plato_republic_jowett", "catalog": "multilingual_v295", "tradition_label": "GRECO_PLATONIC", "lang": "eng", "n_chars": 1194443, "n_words": 217836, "v14_signature": {"Ê
… [3247 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nATOMS={'ÊTRE','DIFFÉRENCE','RAPPORT','ORIENTATION','SUJET','TEMPS','MODALITÉ','NOMBRE','ESPACE','OPÉRATION','FONCTION','STRUCTURE','SY … [2620 caractères tronqués]`

  ```
=== research/nipada/falsification/nipada_v334_graph_v35.json nodes 1753
 nodes with signature dict: 57 atom-count dist {14: 57}
 full>=8 atoms: 57 key forms {'v14_signature': 57}
 languages: [('eng', 20), ('grc', 13), ('lzh', 5), ('ara', 3), ('fra', 3), ('en', 3), ('lat', 3), ('san', 2), ('deu', 2), ('zho', 1), ('pli', 1), ('pol', 1)]
 sample sig node: ['epicurus_letters', 'lucretius_drn', 'sextus_pyrrho', 'carvaka_fragments', 'wang_chong_lunheng']

=== research/nipada/falsification/nipada_v243_graph_v14.json nodes 1764
 nodes with signature dict: 37 atom-count dist {14: 37}
 full>=8 atoms: 37 key forms {'v14_signature': 37}
 languages: [('eng', 17), ('lzh', 4), ('grc', 3), ('en', 3), ('san', 2), ('ara', 2), ('fra', 2), ('zho', 1), ('deu', 1), ('frm', 1), ('pli', 1)]
 sample sig node: ['democritus_fragments', 'epicurus_letters', 'lucretius_drn', 'sextus_pyrrho', 'carvaka_fragments']

=== research/nipada/falsification/nipada_v243c_graph_v14c.json nodes 1764
 nodes with signature dict: 37 atom-count dist {14: 37}
 full>=8 atoms: 37 key forms {'v14_signature': 37}
 languages: [('eng', 17), ('lzh', 4), ('grc', 3), ('en', 3), ('san', 2), ('ara', 2), ('fra', 2), ('zho', 1), ('deu', 1), (
… [140 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,collections,glob\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\n# signed_corpus files: scan only selected key structure across all signed_corpus_v*.json <= 300KB and merged >? use size threshol … [1763 caractères tronqués]`

  ```
signed_corpus files: 55
    37520 research/nipada/corpus/signed_corpus_v208.json | top=dict keys=['version', 'n_signed', 'n_matched', 'n_nomatch', 'v14_atoms'] docs=37 sig14+=37 langs=['ara', 'deu', 'eng', 'fra', 'grc', 'lzh', 'san', 'und'] (8)
    92082 research/nipada/corpus/signed_corpus_v212f.json | top=dict keys=['version', 'date', 'lexicon_version', 'lexicon_note', 'n_signed'] docs=75 sig14+=75 langs=['eng'] (1)
    13737 research/nipada/corpus/signed_corpus_v225_greco_latin.json | top=dict keys=['version', 'date', 'base', 'n_signed', 'v14_atoms'] docs=10 sig14+=10 langs=['eng'] (1)
    18627 research/nipada/corpus/signed_corpus_v225b_greco_latin.json | top=dict keys=['version', 'date', 'base', 'n_signed', 'author_distribution'] docs=13 sig14+=13 langs=['eng'] (1)
    12008 research/nipada/corpus/signed_corpus_v225c_greco_latin_curated.json | top=dict keys=['version', 'date', 'base', 'n_signed', 'author_distribution'] docs=8 sig14+=8 langs=['eng'] (1)
    15812 research/nipada/corpus/signed_corpus_v225d_greco_latin.json | top=dict keys=['version', 'description', 'base_corpus', 'n_new', 'n_total'] docs=11 sig14+=11 langs=['eng'] (1)
     8748 research/nipada/corpus/signed_corp
… [8996 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des sources des 26 textes, des artefacts multilingues et de l’absence de livraison Panini

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,hashlib,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nman=json.load(open('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/panini-manifeste.json'))\na=man['manifeste']['a_si … [1505 caractères tronqués]`

  ```
26 textes — presence source et hash
apastamba_grhya_sutra            src=True sha_ok=True mots=770 langue=san graphe_v35=False deja_via=[] doublon=['hiranyakesi_grhya_sutra']
baudhayana_dharmasutra           src=True sha_ok=True mots=626 langue=san graphe_v35=False deja_via=[] doublon=['vasistha_dharmasutra']
brihadaranyaka_upanishad         src=True sha_ok=True mots=596 langue=san graphe_v35=False deja_via=[] doublon=[]
burnet_early_greek_philosophy    src=True sha_ok=True mots=79972 langue=en graphe_v35=False deja_via=[] doublon=[]
chandogya_upanishad              src=True sha_ok=True mots=890 langue=san graphe_v35=False deja_via=[] doublon=['isa_upanishad']
daodejing                        src=True sha_ok=True mots=788 langue=lzh graphe_v35=False deja_via=['qiwulun'] doublon=['qiwulun', 'zhuangzi']
epicurus_letters                 src=True sha_ok=True mots=84 langue=grc graphe_v35=True deja_via=[] doublon=[]
hiranyakesi_grhya_sutra          src=True sha_ok=True mots=770 langue=san graphe_v35=False deja_via=[] doublon=['apastamba_grhya_sutra']
holbach_systeme_en               src=True sha_ok=True mots=123805 langue=eng graphe_v35=True deja_via=[] doublon=[]
hume_dialogues_nhr    
… [2929 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- GAP_ANALYSIS_V14 headlines'; sed -n '1,160p' research/nipada/corpus/GAP_ANALYSIS_V14_V272.md; echo '--- LEXIQUE_TRANSMISSION V15 head'; sed -n '1,120p' research/philosophy-theory/LEXIQUE_TRANSMISSION_V15_MULTILINGUE_v0.1.md; e … [927 caractères tronqués]`

  ```
--- GAP_ANALYSIS_V14 headlines
# Analyse des lacunes V14 — §272 (8 mai 2026)

> Corpus : **112 PDFs**, 634,280 tokens de contenu non couverts par V14  
> Termes distincts présents dans ≥5 docs : **7115**

## 1. Vue d'ensemble — Clusters candidats

Chaque cluster correspond à un cadre théorique reconnu absent de V14.
Le **score** agrège fréquence globale × ubiquité dans le corpus.

| Cluster candidat | Description | Termes | Score total | Docs max |
|-----------------|-------------|--------|-------------|---------|
| **POLYSEMY** | Polysémie, ambiguïté, extension de sens | 63 | 8099 | 100 |
| **LEXICAL_DECOMP** | Décomposition lexicale, primitifs sémantiques (NSM, Jackendoff...) | 65 | 6767 | 106 |
| **QUALIA** | Structure qualia (Pustejovsky), Generative Lexicon | 83 | 4688 | 100 |
| **AGENT_PATIENT** | Rôles sémantiques / thématiques (Agent, Patient, Thème...) | 70 | 4640 | 99 |
| **VALENCE** | Valence, structure argumentale, diathèse | 122 | 4363 | 85 |
| **ÉVÉNEMENT** | Événement, aspect, Aktionsart, structure événementielle | 73 | 2512 | 76 |
| **MANNER_PATH** | Manière, trajectoire (sémantique de mouvement) | 32 | 1659 | 111 |
| **MENTAL_STATE** | États mentaux, attitudes prop
… [17946 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- search 26 ids in signed corpora and other signature files'; python3 - <<'PY'\nimport json,os,glob\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nman=json.load(open('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/rep … [1381 caractères tronqués]`

  ```
--- search 26 ids in signed corpora and other signature files
signed_corpus_v270_merged.json hits: 22 ['apastamba_grhya_sutra', 'baudhayana_dharmasutra', 'brihadaranyaka_upanishad', 'burnet_early_greek_philosophy', 'chandogya_upanishad', 'daodejing', 'epicurus_letters', 'hiranyakesi_grhya_sutra', 'holbach_systeme_en', 'hume_dialogues_nhr']
signed_corpus_v271_merged.json hits: 23 ['apastamba_grhya_sutra', 'baudhayana_dharmasutra', 'brihadaranyaka_upanishad', 'burnet_early_greek_philosophy', 'chandogya_upanishad', 'daodejing', 'epicurus_letters', 'hiranyakesi_grhya_sutra', 'holbach_systeme_en', 'hume_dialogues_nhr']
signed_corpus_v295_multilingual.json hits: 1 ['plato_euthyphro_jowett']
signed_corpus_v303_multilingual.json hits: 0 []
signed_corpus_v260_fusion.json hits: 22 ['apastamba_grhya_sutra', 'baudhayana_dharmasutra', 'brihadaranyaka_upanishad', 'burnet_early_greek_philosophy', 'chandogya_upanishad', 'daodejing', 'epicurus_letters', 'hiranyakesi_grhya_sutra', 'holbach_systeme_en', 'hume_dialogues_nhr']
signed_corpus_v263_clean.json hits: 22 ['apastamba_grhya_sutra', 'baudhayana_dharmasutra', 'brihadaranyaka_upanishad', 'burnet_early_greek_philosophy', 'chandogya_upanishad', 'da
… [7721 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison des 23 signatures déjà présentes dans v271 avec l’instrument B1 et couverture exacte des 21 langues

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,math\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nV14=[\"ÊTRE\",\"DIFFÉRENCE\",\"RAPPORT\",\"ORIENTATION\",\"SUJET\",\"TEMPS\",\"MODALITÉ\",\"NOMBRE\",\"ESPACE\",\"OPÉRATION\",\"FONCTION\",\" … [2177 caractères tronqués]`

  ```
=== research/nipada/corpus/signed_corpus_v271_merged.json
keys ['version', 'section', 'date', 'n_texts', 'sources', 'methodology', 'signed']
  version : v271
  section : §271
  date : 2026-05-07
  n_texts : 149
  sources dict 2 keys ['base_corpus', 'greek_corpus']
  methodology dict 5 keys ['graph_intra_signed', 'graph_greek_signed', 'edge_type_new', 'cost_new_edges', 'motivation']
  signed list 149 sample {"local_id": "dn1_brahmajala", "graph_node_id": "dn1_brahmajala", "catalog": "buddhist_axial", "tradition_label": "BUDDHIST_AXIAL", "lang": "eng", "n_chars": 62474, "n_words": 10519, "v14_signature": {"ÊTRE": 0.12330456226880394, "DIFFÉRENCE": 0.0838
 records matching 26 ids: 23
 26 ids found with 14-atom sig: 23
  apastamba_grhya_sutra            lang=eng lexicon=v14 path=/signed[59] sum=1.0000
  baudhayana_dharmasutra           lang=eng lexicon=v14 path=/signed[48] sum=1.0000
  brihadaranyaka_upanishad         lang=eng lexicon=v14 path=/signed[30] sum=1.0000
  burnet_early_greek_philosophy    lang=en lexicon=v14 path=/signed[75] sum=1.0000
  chandogya_upanishad              lang=eng lexicon=v14 path=/signed[31] sum=1.0000
  daodejing                        lang=eng lexicon=v14 
… [4414 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,math,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nV14=[\"ÊTRE\",\"DIFFÉRENCE\",\"RAPPORT\",\"ORIENTATION\",\"SUJET\",\"TEMPS\",\"MODALITÉ\",\"NOMBRE\",\"ESPACE\",\"OPÉRATION\",\"F … [3013 caractères tronqués]`

  ```
unique docs with 14-atom sig: v271 149 v295 32
languages in v271 docs: Counter()
v295 langs: Counter({'eng': 28, 'fra': 3, 'deu': 1})
v303 langs: Counter({'eng': 3, 'fra': 1, 'deu': 1})
v271 ∩ analytic44 30
  cos min/mean/max 0.2903 0.6318 0.8373
    2_esdras 0.7568
    aristotle_categories 0.7313
    aristotle_de_caelo 0.5868
    aristotle_nicomachean_ethics 0.7463
    aristotle_parts_of_animals 0.7273
    aristotle_posterior_analytics 0.5942
v271 ∩ g35_57 8
  cos min/mean/max 1.0 1.0 1.0
    epicurus_letters 1.0
    holbach_systeme_en 1.0
    hume_dialogues_nhr 1.0
    ibn_rawandi_fragments 1.0
    ingersoll_works 1.0
    koran_rodwell_en 1.0
v271 ∩ v295 0

analytic ∩ g35 11 cos min/mean/max (0.4198, 0.7212)

v271 top non-doc keys: {'version': 'v271', 'section': '§271', 'date': '2026-05-07', 'n_texts': 149}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\n# 21 languages Drave\ncc=json.load(open('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/corpus-commun.json'))\ntexts=cc['text … [947 caractères tronqués]`

  ```
21 texts ids: ['udhr_eng', 'udhr_hin', 'udhr_bel', 'udhr_ell_monotonic', 'udhr_kin', 'udhr_ewe', 'udhr_ibo', 'udhr_fuf_adlm', 'udhr_ind', 'udhr_tgl', 'udhr_mly_arab', 'udhr_jav', 'udhr_mya', 'udhr_cmn_hant', 'udhr_cnh', 'udhr_ctd', 'udhr_arb', 'udhr_amh', 'udhr_heb', 'udhr_hau_NE', 'udhr_fra']
21 iso3: ['eng', 'hin', 'bel', 'ell', 'kin', 'ewe', 'ibo', 'fuf', 'ind', 'tgl', 'zlm', 'jav', 'mya', 'cmn', 'cnh', 'ctd', 'arb', 'amh', 'heb', 'hau', 'fra']

udhr_corpus keys: ['format', 'source', 'article', 'total_languages', 'families', 'languages'] total_languages 532
languages type dict len 532
sample keys ['007', '008', '009', '010', '011']
sample {"name": "Sãotomense", "iso": "007", "script": "Latn", "dir": "ltr", "text": "Tudu nguê di mundu ca nancê livli e igual ni dignidade e ni dirêtu. Punda nen ca pensá e nen tê cunxensa, selá nen fé tudu cuá cu tençón de lumón.", "family": "Other", "branch": "Unknown", "tradition": "other"}
  ```

### 🤖 Assistant

⏵ Couverture exacte des 21 langues (corpus/lexiques) et vérification des 30 pages R4.4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,re,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ncc=json.load(open('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/corpus-commun.json'))\ntexts=cc['textes']\nu=json.load(o … [2154 caractères tronqués]`

  ```
udhr_corpus language keys sample: ['007', '008', '009', '010', '011', '013', '014', '016', '017', '020', '021', '022', '023', '025', '026', '027', '028', '029', '030', '032']

matched by iso or exact name: 22
udhr_eng               iso=eng  famille_Drave=Indo-European    -> [('eng', 'English', 'eng', 'Indo-European', 'Latn')]
udhr_hin               iso=hin  famille_Drave=Indo-European    -> [('hin', 'Hindi', 'hin', 'Indo-European', 'Deva')]
udhr_bel               iso=bel  famille_Drave=Indo-European    -> [('bel', 'Belarusan', 'bel', 'Indo-European', 'Cyrl')]
udhr_ell_monotonic     iso=ell  famille_Drave=Indo-European    -> [('ell_monotonic', 'Greek (monotonic)', 'ell_monotonic', 'Indo-European', 'Grek')]
udhr_kin               iso=kin  famille_Drave=Atlantic-Congo   -> [('kin', 'Rwanda', 'kin', 'Niger-Congo', 'Latn')]
udhr_ewe               iso=ewe  famille_Drave=Atlantic-Congo   -> [('ewe', 'Éwé', 'ewe', 'Other', 'Latn')]
udhr_ibo               iso=ibo  famille_Drave=Atlantic-Congo   -> [('ibo', 'Igbo', 'ibo', 'Niger-Congo', 'Latn')]
udhr_fuf_adlm          iso=fuf  famille_Drave=Atlantic-Congo   -> [('fuf', 'Pular', 'fuf', 'Other', 'Latn')]
udhr_ind               iso=ind  famille
… [2560 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- analytical_projection head'; sed -n '1,240p' research/src/nipada/signing/analytical_projection.py; echo '--- grep v295/multilingual signing scripts'; grep -rn -l \"v295\\|v303\\|multilingual\" research/src/nipada research/scri … [389 caractères tronqués]`

  ```
--- analytical_projection head
#!/usr/bin/env python3
"""Projection analytique dynamique (doctrine 2026-09-08).

La signature 14-dim issue du chemin lexical actuel sature (phrases distinctes →
signatures identiques) faute de couverture. Cette projection est ANALYTIQUE et
DÉTERMINISTE : chaque token de contenu est projeté via la chaîne
  WordNet → supersense → sous-atomes E-V14 (§826) → atomes V14 (collapse_to_atoms),
c'est-à-dire par la structure sémantique du mot (modèle), PAS par co-occurrence,
PAS de statistique, PAS de lexique du texte. La somme est normalisée (moyenne).

Usage : sign_analytic(text) -> dict V14 (somme 1).
"""
from __future__ import annotations
import numpy as np

V14 = ["ÊTRE","DIFFÉRENCE","RAPPORT","ORIENTATION","SUJET","TEMPS","MODALITÉ",
       "NOMBRE","ESPACE","OPÉRATION","FONCTION","STRUCTURE","SYMÉTRIE","ÉQUATION"]
# POS Penn Treebank → POS WordNet (n/v/a/r)
_WN = {"NN": "n", "NNS": "n", "NNP": "n", "NNPS": "n", "VB": "v", "VBD": "v",
       "VBG": "v", "VBN": "v", "VBP": "v", "VBZ": "v", "JJ": "a", "JJR": "a",
       "JJS": "a", "RB": "r", "RBR": "r", "RBS": "r"}

_pipe_cache = {}


def _pipeline():
    if "p" not in _pipe_cache:
        from .pipeline 
… [5947 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,os,hashlib,subprocess\nfrom PIL import Image\nbase='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/'\nreels=[('reports/r44-reel.json','livre'),('reports/r44-reel-second.json','verne2'),('reports/r44-reel- … [1822 caractères tronqués]`

  ```
=== livre 12398348 61f03031300dce97 pages json [30, 50, 70, 90, 110, 130, 150, 170, 190, 210]
 pdfinfo: Producer:        Recoded by LuraDocument PDF v2.28 | Pages:           244 | Page size:       472 x 753 pts
 p 30 png=True (1792, 2988) net=True
 p 50 png=True (1792, 2988) net=True
 p 70 png=True (1792, 2988) net=True
 p 90 png=True (1792, 2988) net=True
 p110 png=True (1792, 2988) net=True
 p130 png=True (1792, 2988) net=True
 p150 png=True (1792, 2988) net=True
 p170 png=True (1792, 2988) net=True
 p190 png=True (1792, 2988) net=True
 p210 png=True (1792, 2988) net=True

=== verne2 11146603 7bae60887d833831 pages json [40, 60, 80, 100, 120, 140, 160, 180, 200, 210]
 pdfinfo: Title:           Vingt mille lieues sous les mers | Creator:         Internet Archive | Producer:        Internet Archive PDF 1.4.22; including mupdf and pymupdf/skimage | Pages:           216 | Page size:       276.9 x 438.192 pts
 p 40 png=True (1190, 1834) net=True
 p 60 png=True (1190, 1834) net=True
 p 80 png=True (1190, 1834) net=True
 p100 png=True (1190, 1834) net=True
 p120 png=True (1205, 1853) net=True
 p140 png=True (1205, 1853) net=True
 p160 png=True (1205, 1853) net=True
 p180 png=True (1205,
… [3192 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des lexiques V14 multilingues et des questions R0.3 liées aux scans réels

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,hashlib,collections\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nfor rel in ['research/src/nipada/compute/v14_lexicons_enriched.json','research/src/nipada/compute/v14_lexicons_wiki_distinctiv … [675 caractères tronqués]`

  ```
=== research/src/nipada/compute/v14_lexicons_enriched.json 20563 sha 3a1e24d6cd002a82
type dict keys ['en', 'fr', 'de']
sample en -> {"ÊTRE": ["county", "thumb", "known", "most", "area", "city", "history", "state", "they", "year", "during", "early", "states", "name", "united", "years", "american", "time", "century", "world", "population", "king", "north", "south", "became", "national", "later", "census", "called", "including"], "STRUCTURE": ["category", "system", "american", "film", "university", "systems", "born", "references", "national", "name", "united", "order", "group", "language", "states", "known", "album", "world", "

=== research/src/nipada/compute/v14_lexicons_wiki_distinctive.json 2766 sha c5d8813b25de3704
type dict keys ['en']
sample en -> {"ÊTRE": ["oldest", "seen", "success", "geography", "dominated", "writings", "chapter", "winter", "decades", "contrast", "presence", "characterized", "extremely", "wars", "fundamental", "proper", "organized", "sole", "exists", "mountains"], "DIFFÉRENCE": ["record", "will", "series", "refer", "given", "different", "three", "there", "also", "other"], "RAPPORT": ["bilateral", "neighbors", "maintains", "diplomatic", "unincorporated", "in
… [11116 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- multilingual_lexicon.py / ingestion head'; sed -n '1,120p' research/src/nipada/signing/multilingual_lexicon.py; echo '--- grep v295 / v303'; grep -rn -E \"v295|v303|multilingual_v295|multilingual_v303\" research/src research/s … [679 caractères tronqués]`

  ```
--- multilingual_lexicon.py / ingestion head
"""
multilingual_lexicon.py — §740 V14 Lexicons for French, German, Latin.

Builds language-specific V14 word→atom lexicons by:
  1. Seeding from keyword lexicons (hybrid_projector.py)
  2. Expanding via spaCy lemmatization + WordNet alignment
  3. Cross-lingual pipeline signing (V14 atoms are language-universal)
  4. Merging with English pipeline lexicon for shared cognates

The V14 atoms are universal semantic primitives — a French word like "être"
maps to the same ÊTRE atom as English "being". This module builds the
mapping for each target language.

Usage:
    from nipada.signing.multilingual_lexicon import get_multilingual_lexicon
    lex_fr = get_multilingual_lexicon("fra")
    atoms = lex_fr.get("être")  # → {"ÊTRE": 0.95, "SUJET": 0.30}
"""

from __future__ import annotations
import json
from pathlib import Path
from typing import Optional

V14_ATOMS = [
    "ÊTRE", "DIFFÉRENCE", "RAPPORT", "ORIENTATION", "SUJET",
    "TEMPS", "MODALITÉ", "NOMBRE", "ESPACE", "OPÉRATION",
    "FONCTION", "STRUCTURE", "SYMÉTRIE", "ÉQUATION",
]

# ══════════════════════════════════════════════════════════════════════════
# FRENCH V14 LEXICON — ~30 w
… [5815 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,glob,os,re,unicodedata\n# R03 questions\nfor f in sorted(glob.glob('reports/r03*.json')):\n    d=json.load(open(f))\n    qs=d.get('questions')\n    print('\\n===',os.path.basename(f),'questions type',type( … [1768 caractères tronqués]`

  ```
=== r03-banc-durci-extractif.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-banc-durci-modele.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-banc-extractif.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-banc-modele.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-lecteur-modele-couverture.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-lecteur-modele.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r03-pilote-modele.json questions type int 
 keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']

=== r44-ocr-pilote keys ['date', 'ligne', 'dispositif', 'seuils', 'agregat', 'pages', 'questions']
questions type list len 30
 sample {"question": "Quelle valeur le document associe-t-il à « action » et « popula
… [915 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Consolidation des chiffres V14 (instruments, langues, hash) avant rédaction des livrables

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,hashlib,collections,unicodedata,re\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nV14=[\"ÊTRE\",\"DIFFÉRENCE\",\"RAPPORT\",\"ORIENTATION\",\"SUJET\",\"TEMPS\",\"MODALITÉ\",\"NOMBRE\",\"ESPACE\" … [2654 caractères tronqués]`

  ```
v271 langs: Counter({'eng': 101, None: 39, 'grc': 3, 'fra': 3, 'en': 2, 'ara': 1})
v271 samples keys: ['local_id', 'graph_node_id', 'catalog', 'tradition_label', 'lang', 'n_chars', 'n_words', 'v14_signature', 'v14_top3', 'matched', 'lexicon_version', 'source', 'url', 'url_original', 'url_wayback', 'fragments', 'fragments_hash', 'structure']
v271 first entry: {"local_id": "dn1_brahmajala", "graph_node_id": "dn1_brahmajala", "catalog": "buddhist_axial", "tradition_label": "BUDDHIST_AXIAL", "lang": "eng", "n_chars": 62474, "n_words": 10519, "v14_signature": {"ÊTRE": 0.12330456226880394, "DIFFÉRENCE": 0.08384710234278668, "RAPPORT": 0.032059186189889025, "ORIENTATION": 0.011097410604192354, "SUJET": 0.20468557336621454, "TEMPS": 0.11097410604192355, "MODALITÉ": 0.008631319358816275, "NOMBRE": 0.11344019728729964, "ESPACE": 0.18988902589395806, "OPÉRATION": 0.014796547472256474, "FONCTION": 0.002466091245376079, "STRUCTURE": 0.05672009864364982, "SYMÉTRIE": 0.02219482120838471, "ÉQUATION": 0.025893958076448828}, "v14_top3": [["SUJET", 0.20468557336621454], ["ESPACE", 0.18988902589395806], ["ÊTRE", 0.12330456226880394]], "matched": true, "lexicon_version": "v14", "source": "suttacentral"
… [617 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport os,re,hashlib,json\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\n# lexicon languages in multilingual_lexicon.py\nt=open(base+'research/src/nipada/signing/multilingual_lexicon.py',encoding='utf-8').rea … [2878 caractères tronqués]`

  ```
LEXICON_* keys: ['FRA', 'DEU', 'LAT', 'GRC', 'SAN', 'PLI', 'LZH']
LANG_MAP-ish lines: ['fra', 'fra', 'deu', 'lat', 'grc', 'fra', 'deu', 'fra', 'deu', 'lat', 'fra', 'deu', 'lat', 'fra', 'deu', 'lat']
research/nipada/encyclopedia/v2/ontowave_graph_udhr_v14.json True 33216802
research/nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json True 33200274
research/src/nipada/compute/v14_lexicons_enriched.json True 20563
udhr_universal_graph links: 8 ['LANG_deu', 'LANG_eng', 'LANG_fra', 'LANG_lat']

METADATA
research/src/nipada/core/hardware_mapping.py | 27304 | 89165fa33e5c5fd6ffcd419fed30e52d57a34ef46fa180bccc868a1bc3b3424f
research/src/nipada/signing/analytical_projection.py | 4040 | 30b22eb97a8c8648be2ca20935c73526ddcf101a7f7b16dfcb31444f0ef1777f
research/src/nipada/signing/language_genealogy.py | 15731 | 89b025d273afdd15ab110516c62494f4fb338cf95816141685569114a8635922
research/data/udhr_corpus.json | 235085 | 531bc75c4d926cabc477165a6c7cd1ea70869ee0aa82d203053f30676d9cf190
research/data/udhr_decomposed_v14.json | 2409 | 8f38ebea9fb97631d7e2f2d27726e16bc5900cf5903daba760ca34733205e04a
research/data/udhr_convergence_v14.json | 6045 | 2625911da45a9ac7811b9ec020ff0ba48b564b504d8be8d97248
… [2555 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; date -Iseconds; python3 - <<'PY'\nimport json,glob,os\n# verify no r0.3 questions on real scans: summarize r44-reel pagination and per-page existing data\nreels=[('Voyage au centre de la terre','voyageaucentrede00vernuoft','reports/r44 … [1003 caractères tronqués]`

  ```
2026-12-17T10:12:10-05:00

=== Voyage au centre de la terre {'pages': 10, 'mots_reference': 4494, 'wer': 0.071, 'wer_brut': 0.0705, 'rappel': 0.9372, 'confiance': 91.1, 'wer_colonnes': 0.8996, 'wer_colonnes_inverse': 0.9101}
 p 30 mots= 482 wer=7.68% rappel=92.53% conf=89.9 colonnes_wer=0.9212 inv=0.9274
 p 50 mots= 383 wer=7.31% rappel=92.69% conf=92.4 colonnes_wer=0.8433 inv=0.8799
 p 70 mots= 550 wer=8.00% rappel=92.18% conf=90.6 colonnes_wer=0.9145 inv=0.9164
 p 90 mots= 463 wer=8.21% rappel=92.01% conf=91.1 colonnes_wer=0.8834 inv=0.9352
 p110 mots= 413 wer=7.99% rappel=92.74% conf=90.2 colonnes_wer=0.9419 inv=0.9201
 p130 mots= 465 wer=4.52% rappel=96.13% conf=92.0 colonnes_wer=0.8473 inv=0.8753
 p150 mots= 414 wer=7.25% rappel=94.20% conf=90.0 colonnes_wer=0.9034 inv=0.9034
 p170 mots= 471 wer=4.25% rappel=95.75% conf=91.6 colonnes_wer=0.8854 inv=0.9427
 p190 mots= 408 wer=9.31% rappel=94.61% conf=91.9 colonnes_wer=0.9142 inv=0.8897
 p210 mots= 445 wer=6.74% rappel=94.61% conf=91.1 colonnes_wer=0.9371 inv=0.9011

=== Vingt mille lieues sous les mers (1902) {'pages': 10, 'mots_reference': 2686, 'wer': 0.3626, 'wer_brut': 0.3619, 'rappel': 0.8838, 'confiance': 89.2, 'wer_colon
… [2423 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Derniers contrôles Panini (v271, graphe UDHR V14, 21 langues exactes) avant écriture

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,hashlib,collections,unicodedata,re\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nV14=[\"ÊTRE\",\"DIFFÉRENCE\",\"RAPPORT\",\"ORIENTATION\",\"SUJET\",\"TEMPS\",\"MODALITÉ\",\"NOMBRE\",\"ESPACE\" … [2400 caractères tronqués]`

  ```
v271 signed len 149 types Counter({'dict': 149})
v271 unique ids 149
26 in v271: 23 missing: ['miller_1956', 'plato_euthyphro_jowett', 'zadeh_1965']
  miller_1956 graph_v35_sig True lang eng year 1956
  plato_euthyphro_jowett graph_v35_sig True lang grc year -399
  zadeh_1965 graph_v35_sig True lang eng year 1965
qiwulun in ids2? True

21 exact NFC: 19 /21
  {'id': 'udhr_eng', 'iso3': 'eng', 'langue': 'English', 'script': 'Latn', 'famille_drave': 'Indo-European', 'panini_key': 'eng', 'panini_famille': 'Indo-European', 'present': True, 'texte_exact_nfc': True}
  {'id': 'udhr_hin', 'iso3': 'hin', 'langue': 'Hindi', 'script': 'Deva', 'famille_drave': 'Indo-European', 'panini_key': 'hin', 'panini_famille': 'Indo-European', 'present': True, 'texte_exact_nfc': True}
  {'id': 'udhr_bel', 'iso3': 'bel', 'langue': 'Belarusan', 'script': 'Cyrl', 'famille_drave': 'Indo-European', 'panini_key': 'bel', 'panini_famille': 'Indo-European', 'present': True, 'texte_exact_nfc': True}
  {'id': 'udhr_ell_monotonic', 'iso3': 'ell', 'langue': 'Greek (monotonic)', 'script': 'Grek', 'famille_drave': 'Indo-European', 'panini_key': 'ell_monotonic', 'panini_famille': 'Indo-European', 'present': True, 'texte_e
… [3587 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,collections,hashlib\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\np=base+'research/nipada/encyclopedia/v2/ontowave_graph_udhr_v14.json'\nprint('exists',os.path.exists(p),'size',os.path.getsize … [690 caractères tronqués]`

  ```
exists True size 33216802
{"meta": {"generator": "nipada_gen_ontowave_v383.py", "version": "v6.1", "date": "2026-05-30", "phases": "0123", "n_nodes": 9633, "n_links": 43739, "layer_counts": {"text": 166, "person": 94, "tradition": 41, "named_concept": 235, "defined_concept": 30, "fragment": 8728, "passage": 339}, "edge_counts": {"source_of": 281, "belongs_to": 494, "opposition": 30, "equivalence": 16, "foundation": 108, "transmission": 83, "semantic_proximity": 5794, "fragment_of": 8728, "passage_of": 339, "frag_similarity": 19936, "anchors_concept": 6527, "pass_resonance": 1403}}, "nodes": [{"id": "TEXT_dn1_brahmajala", "label": "dn1_brahmajala", "type": "text", "v14": {"ÊTRE": 0.1233, "DIFFÉRENCE": 0.0838, "RAPPORT": 0.0321, "ORIENTATION": 0.0111, "SUJET": 0.2047, "TEMPS": 0.111, "MODALITÉ": 0.0086, "NOMBRE": 0.1134, "ESPACE": 0.1899, "OPÉRATION": 0.0148, "FONCTION": 0.0025, "STRUCTURE": 0.0567, "SYMÉTRIE": 0.0222, "ÉQUATION": 0.0259}, "v14_top3": [{"atom": "SUJET", "score": 0.2047}, {"atom": "ESPACE", "score": 0.1899}, {"atom": "ÊTRE", "score": 0.1233}], "molecules": [], "mol_scores": {}, "color": "#4ade80", "dom_atom": "SUJET", "size": 5, "tradition": "BUDDHIST_AXIAL", "concept
… [2209 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,glob,os\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\nprof=base+'research/data/author_profiles/profiles'\nfiles=sorted(glob.glob(prof+'/*.json'))\nfull=[];part=[];empty=[]\nfor fp in files:\n     … [1193 caractères tronqués]`

  ```
author_profiles 58 -> full14 34 part9 19 empty 5 ['albert_camus.json', 'george_orwell.json', 'john_milton.json', 'john_steinbeck.json', 'sprint1_manifest.json']
full sample ['aldous_huxley.json', 'arthur_conan_doyle.json', 'bram_stoker.json', 'charles_dickens.json', 'charlotte_bront_.json', 'd_h__lawrence.json', 'daniel_defoe.json', 'emily_dickinson.json']
part sample ['_mile_zola.json', 'alexandre_dumas.json', 'alfred_de_musset.json', 'charles_baudelaire.json', 'denis_diderot.json', 'fran_ois_ren__de_chateaubriand.json', 'george_sand.json', 'gustave_flaubert.json']
spec author_profiles entries 57 non-json ['derived']
v14_lexicons_enriched en atoms 14 words 420
v14_lexicons_enriched fr atoms 14 words 420
v14_lexicons_enriched de atoms 14 words 420
v14_lexicon_enriched en atoms 14 words 203632
  ```

### 🤖 Assistant

⏵ Vérification finale du graphe UDHR V14 et des deux écarts de texte, puis création des fichiers

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json,os,collections,re,unicodedata\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/'\np=base+'research/nipada/encyclopedia/v2/ontowave_graph_udhr_v14.json'\nd=json.load(open(p))\nnodes=d['nodes']\ntypes=co … [2424 caractères tronqués]`

  ```
types [('lexicon_entry', 9501), ('fragment', 8728), ('lexeme', 5583), ('named_concept', 478), ('passage', 339), ('concept', 268), ('text', 166), ('person', 143), ('defined_concept', 44), ('tradition', 42), ('operator', 32), ('v14_atom', 14), (None, 5)]
lang/udhr-like nodes: 2
  {'id': 'LANGAGE', 'label': 'Langage (γλῶσσα / lingua / bhāsā)', 'type': 'named_concept', 'v14': {'RAPPORT': 0.22, 'STRUCTURE': 0.2, 'DIFFÉRENCE': 0.15, 'OPÉRATION': 0.12, 'ÊTRE': 0.1, 'SUJET': 0.08, 'NOMBRE': 0.05, 'SYMÉTRIE': 0.04, 'TEMPS': 0.02, 'ORIENTATION': 0.02, 'ESPACE': 0.0, 'FONCTION': 0.0, 'MODALITÉ': 0.0, 'ÉQUATION': 0.0}}
  {'id': 'LANGUE', 'label': 'Langue — système de signes', 'type': 'concept', 'v14': {'STRUCTURE': 0.24, 'RAPPORT': 0.2, 'SUJET': 0.14, 'FONCTION': 0.12, 'NOMBRE': 0.1}}
nodes with v14 14 atoms: 16536
language-name nodes: 57 [('TEXT_laozi_taoteching_en', 'laozi_taoteching_en', 'text', True, True), ('LEGGE_JAMES', 'James Legge — Traducteur des classiques chinois', 'person', True, True), ('CHINESE_AXIAL', 'Chinese Classics (Axial Period)', 'tradition', True, True), ('POLCHINSKI_JOSEPH', 'Joseph Polchinski — Decouverte des D-branes', 'person', True, True), ('FRAG_laozi_taoteching_en
… [1670 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du CSV/JSON R4.4 (30 pages vérifiées, 10 prioritaires)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,os,csv,hashlib,subprocess\nfrom PIL import Image\nroot='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/'\ndef sha(p):\n    h=hashlib.sha256()\n    with open(p,'rb') as f:\n        for b in iter(lambda:f.r … [11381 caractères tronqués]`

  ```
CSV /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/paquet-r44-verite-humaine.csv 4573 da781692ed25cefc2f9e2b2392daa5495f5f151a8e69158f7959c6f8d1aad79f
JSON /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/paquet-r44-verite-humaine.json 56143 9225f6005ebb6bdfe6f0f87eaa7660cda56c3dfab83ca25401f4a9a32d9d8734
pages 30 images 30 words 10251 prio 10 3223
works pdf pages: [('verne1', 244), ('verne2', 216), ('germinal', 274)]
  ```

### 🤖 Assistant

⏵ Génération de l’inventaire Panini V14 JSON et des tableaux de synthèse

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,os,hashlib,re,unicodedata,collections,glob\nroot='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/'\npan='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef sha(p):\n    h=hashlib.sha256()\n    with ope … [28449 caractères tronqués]`

  ```
calibration keys: ['reference', 'mesure']
calibration summary: {'reference': {'2_esdras': {'ÊTRE': 0.07446500282604852, 'DIFFÉRENCE': 0.013816044014481109, 'RAPPORT': 0.10099345547363615, 'ORIENTATION': 0.005331763602619648, 'SUJET': 0.14124697298283334, 'TEMPS': 0.05189835957545314, 'MODALITÉ': 0.02705634807902917, 'NOMBRE': 0.14932406971800052, 'ESPACE': 0.04847053574653187, 'OPÉRATION': 0.06701372487945408, 'FONCTION': 0.12163933372805281, 'STRUCTURE': 0.14742169250272855, 'SYMÉTRIE': 0.0006717195879862289, 'ÉQUATION': 0.050650977283144785}, 'aristotle_categories': {'ÊTRE': 0.14598002759025833, 'DIFFÉRENCE': 0.03854854561582201, 'RAPPORT': 0.0765354958116522, 'ORIENTATION': 0.005632418801409541, 'SUJET': 0.17885306226299458, 'TEMPS': 0.05455181280253287, 'MODALITÉ': 0.0543486933929131, 'NOMBRE': 0.0919066931460675, 'ESPACE': 0.0584934401577834, 'OPÉRATION': 0.08220400287326575, 'FONCTION': 0.06991403070583185, 'STRUCTURE': 0.11153889292406843, 'SYMÉTRIE': 0.003881576700261208, 'ÉQUATION': 0.02761130721513926}, 'aristotle_de_caelo': {'ÊTRE': 0.1403058077327118, 'DIFFÉRENCE': 0.028694654081925678, 'RAPPORT': 0.06535243912604145, 'ORIENTATION': 0.00881809751666501, 'SUJET': 0.14649
… [20817 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du script d’inventaire (répertoires et correspondance des codes lexique) et régénération

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,os,hashlib,re,unicodedata,collections,glob,subprocess,sys\nroot='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/'\npan='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef sha(p):\n    h=hashlib.sha256( … [27745 caractères tronqués]`

  ```
calibration mesure: {'n': 44, 'ok': 42, 'echecs': ['bengio_2003', 'mengzi'], 'seuil': {'cos': 0.99, 'l2': 0.01, 'regle': 'cos >= 0,99 ou L2 <= 0,01'}, 'min_cos': 0.967836, 'max_l2': 0.105334, 'par_oeuvre': {'2_esdras': {'cos': 0.994596, 'l2': 0.036377, 'mots': 3733, 'ok': True}, 'aristotle_categories': {'cos': 0.995625, 'l2': 0.030335, 'mots': 17525, 'ok': True}, 'aristotle_de_caelo': {'cos': 0.991951, 'l2': 0.040372, 'mots': 13559, 'ok': True}, 'aristotle_nicomachean_ethics': {'cos': 0.998294, 'l2': 0.019312, 'mots': 116372, 'ok': True}, 'aristotle_parts_of_animals': {'cos': 0.996259, 'l2': 0.027796, 'mots': 7548, 'ok': True}, 'aristotle_posterior_analytics': {'cos': 0.998157, 'l2': 0.021973, 'mots': 941, 'ok': True}, 'aristotle_prior_analytics': {'cos': 0.997292, 'l2': 0.024428, 'mots': 422, 'ok': True}, 'bengio_2003': {'cos': 0.967836, 'l2': 0.105334, 'mots': 6607, 'ok': False}, 'book_of_enoch': {'cos': 0.999797, 'l2': 0.007244, 'mots': 827, 'ok': True}, 'curry_1930': {'cos': 0.992348, 'l2': 0.040637, 'mots': 18585, 'ok': True}, 'daniel_book': {'cos': 0.999989, 'l2': 0.001694, 'mots': 483, 'ok': True}, 'dn1_brahmajala': {'cos': 0.99762, 'l2': 0.022696, 'mots': 12773, 'ok': True}
… [3042 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des tableaux générés et rédaction des deux notes Markdown

- **read** `{"file_path": "/tmp/inv26.md"}`
- **read** `{"file_path": "/tmp/inv21.md"}`

  ```
<path>/tmp/inv26.md</path>
<type>file</type>
<content>
1: | # | texte | année | langue | famille | mots | source OK | analytic44 | v271 | graphe_v35 | note |
2: |---:|---|---:|---|---|---:|---|---|---|---|---|
3: | 01 | `apastamba_grhya_sutra` | -400 | san | INDIAN | 770 | oui | non | oui | non | doublon: hiranyakesi_grhya_sutra |
4: | 02 | `baudhayana_dharmasutra` | -400 | san | INDIAN | 626 | oui | non | oui | non | doublon: vasistha_dharmasutra |
5: | 03 | `brihadaranyaka_upanishad` | -700 | san | INDIAN | 596 | oui | non | oui | non |  |
6: | 04 | `burnet_early_greek_philosophy` | 1930 | en | GRECO | 79972 | oui | non | oui | non |  |
7: | 05 | `chandogya_upanishad` | -700 | san | INDIAN | 890 | oui | non | oui | non | doublon: isa_upanishad |
8: | 06 | `daodejing` | -350 | lzh | CHINESE | 788 | oui | non | oui | non | doublon: qiwulun, zhuangzi; dérivable via qiwulun |
9: | 07 | `epicurus_letters` | -300 | grc | GRECO | 84 | oui | non | oui | oui | <300 mots |
10: | 08 | `hiranyakesi_grhya_sutra` | -400 | san | INDIAN | 770 | oui | non | oui | non | doublon: apastamba_grhya_sutra |
11: | 09 | `holbach_systeme_en` | 1770 | eng | EUROPE_MODERN | 123805 | oui | non | oui | oui | 
… [1711 caractères tronqués]
  ```


  ```
<path>/tmp/inv21.md</path>
<type>file</type>
<content>
1: | id texte | iso3 | langue | script | famille Drave | clé Panini | famille Panini | LANG_TREE | decomp. V14 | conv. V14 | lexique réduit | lexique canon. | signature langue V14 |
2: |---|---|---|---|---|---|---|---|---|---|---|---|---|
3: | `udhr_eng` | eng | English | Latn | Indo-European | `eng` | Indo-European | oui | 21/30 | 19 mots | oui | oui | non |
4: | `udhr_hin` | hin | Hindi | Deva | Indo-European | `hin` | Indo-European | oui | — | — | non | non | non |
5: | `udhr_bel` | bel | Belarusan | Cyrl | Indo-European | `bel` | Indo-European | non | — | — | non | non | non |
6: | `udhr_ell_monotonic` | ell | Greek (monotonic) | Grek | Indo-European | `ell_monotonic` | Indo-European | oui | — | — | non | non | non |
7: | `udhr_kin` | kin | Rwanda | Latn | Atlantic-Congo | `kin` | Niger-Congo | non | — | — | non | non | non |
8: | `udhr_ewe` | ewe | Éwé | Latn | Atlantic-Congo | `ewe` | Other | non | — | — | non | non | non |
9: | `udhr_ibo` | ibo | Igbo | Latn | Atlantic-Congo | `ibo` | Niger-Congo | non | — | — | non | non | non |
10: | `udhr_fuf_adlm` | fuf | Pular (Adlam) | Adlm | Atlantic-Congo | `fuf_adlm` | Other | n
… [1599 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; head -5 reports/paquet-r44-verite-humaine.csv; echo '...'; tail -3 reports/paquet-r44-verite-humaine.csv; echo '--- json keys'; python3 -c \"import json; d=json.load(open('reports/paquet-r44-verite-humaine.json')); print(list(d.keys()) … [147 caractères tronqués]`

  ```
id_page,oeuvre,source_internet_archive,langue,page_pdf,chemin_pdf,chemin_image,nb_mots_reference,type_page,questions_r03,priorite_minimale_10
verne1-p030,Voyage au centre de la terre,voyageaucentrede00vernuoft,fra,30,work/r44/reel/livre.pdf,work/r44/reel/livre-p30.png,482,prose,aucune,oui
verne1-p050,Voyage au centre de la terre,voyageaucentrede00vernuoft,fra,50,work/r44/reel/livre.pdf,work/r44/reel/livre-p50.png,383,prose,aucune,non
verne1-p070,Voyage au centre de la terre,voyageaucentrede00vernuoft,fra,70,work/r44/reel/livre.pdf,work/r44/reel/livre-p70.png,550,prose,aucune,non
verne1-p090,Voyage au centre de la terre,voyageaucentrede00vernuoft,fra,90,work/r44/reel/livre.pdf,work/r44/reel/livre-p90.png,463,prose,aucune,oui
...
germinal-p180,Germinal (1900),germinal02zola,fra,180,work/r44/reel/germinal.pdf,work/r44/reel/germinal-p180.png,333,prose,aucune,oui
germinal-p200,Germinal (1900),germinal02zola,fra,200,work/r44/reel/germinal.pdf,work/r44/reel/germinal-p200.png,325,prose,aucune,non
germinal-p220,Germinal (1900),germinal02zola,fra,220,work/r44/reel/germinal.pdf,work/r44/reel/germinal-p220.png,344,prose,aucune,non
--- json keys
['titre', 'version', 'date', 'ligne', 'statut', '
… [526 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction d’un alias local_id/graph_node_id dans v271 pour les 26 textes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; python3 - <<'PY'\nimport json\nd=json.load(open('research/nipada/corpus/signed_corpus_v271_merged.json'))\nfor target in ['liji','lucretius_drn','yueji','plato_crito','miller_1956','plato_euthyphro_jowett','zadeh_1965']:\n    hits=[x fo … [1260 caractères tronqués]`

  ```
liji hits 1
  local_id None graph_node_id liji lang None lexicon v14 has_sig True keys ['graph_node_id', 'title_en', 'title_original', 'tradition_label', 'tradition_micro', 'language_original', 'author', 'year', 'source_volumes', 'source_url', 'tags', 'v14_signature', 'signed_n_chars', 'ingestion_status', 'script_version', 'signed_at', 'lexicon_version', 'url_original', 'url_wayback', 'fragments', 'fragments_hash', 'structure']

 lucretius_drn hits 1
  local_id None graph_node_id lucretius_drn lang None lexicon v14 has_sig True keys ['graph_node_id', 'title_en', 'author', 'year', 'tradition_label', 'language_original', 'signed_n_chars', 'ingestion_status', 'v14_signature', 'lexicon_version', 'url_original', 'url_wayback', 'fragments', 'fragments_hash', 'structure']

 yueji hits 1
  local_id None graph_node_id yueji lang None lexicon v14 has_sig True keys ['graph_node_id', 'title_en', 'title_original', 'tradition_label', 'tradition_micro', 'language_original', 'author', 'year', 'source_volumes', 'source_url', 'tags', 'v14_signature', 'signed_n_chars', 'ingestion_status', 'script_version', 'signed_at', 'lexicon_version', 'url_original', 'url_wayback', 'fragments', 'fragments_hash', '
… [460 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Régénération corrigée de l’inventaire JSON et du tableau des 26 statuts

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; python3 - <<'PY'\nimport json,os,hashlib\nroot='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/'\npan='/home/stephane/Data13TB/stephane/GitHub/Panini/'\ndef sha(p):\n    h=hashlib.sha256()\n    with open(p,'rb') as f:\n        for b i … [4551 caractères tronqués]`

  ```
patched JSON 66555 4a45dcc1aadd22982051bcc94abe66e0006cee1a374341ce6314779821ac9d78
counts: {'demandees': 26, 'avec_instrument_reference_analytic_sigs_v1': 0, 'avec_une_signature_Panini_quelconque': 26, 'dans_v271': 23, 'dans_graph_v35': 9, 'derivees_par_doublon_qiwulun': 2, 'vecteurs_distincts_attendus': 21, 'vecteurs_nouveaux_distincts': 20, 'sources_presentes_sha_conforme': 26}
| # | texte | année | langue | famille | mots | source OK | analytic44 | v271 | graphe_v35 | note |
|---:|---|---:|---|---|---:|---|---|---|---|---|
| 01 | `apastamba_grhya_sutra` | -400 | san | INDIAN | 770 | oui | non | oui | non | doublon: hiranyakesi_grhya_sutra |
| 02 | `baudhayana_dharmasutra` | -400 | san | INDIAN | 626 | oui | non | oui | non | doublon: vasistha_dharmasutra |
| 03 | `brihadaranyaka_upanishad` | -700 | san | INDIAN | 596 | oui | non | oui | non |  |
| 04 | `burnet_early_greek_philosophy` | 1930 | en | GRECO | 79972 | oui | non | oui | non |  |
| 05 | `chandogya_upanishad` | -700 | san | INDIAN | 890 | oui | non | oui | non | doublon: isa_upanishad |
| 06 | `daodejing` | -350 | lzh | CHINESE | 788 | oui | non | oui | non | doublon: qiwulun, zhuangzi; dérivable via qiwulun |
| 07 | `
… [1894 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de reports/paquet-r44-verite-humaine.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/paquet-r44-verite-humaine.md", "content": "# R4.4 — Paquet de vérité humaine des scans réels\n\n> **Date** : 2026-12-17 · **Ligne** : R4.4 (le lecteur, OCR des scans) · **Statut** : paquet\n> **prêt pour annotation humaine** — au … [9923 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/paquet-r44-verite-humaine.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Rédaction de reports/inventaire-panini-v14.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/inventaire-panini-v14.md", "content": "# Inventaire Panini V14 — 26 signatures B1 et 21 langues du corpus commun\n\n> **Date** : 2026-12-17 · **Lignes** : R0.7 (bloc L) / B1 (signatures externes) · **Dépôt lu** :\n> `../Panini` e … [24920 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/inventaire-panini-v14.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Création de work/decisions-2026-12-17 (index, gabarits) et vérification des paquets

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet; mkdir -p work/decisions-2026-12-17/annotations; cat > work/decisions-2026-12-17/annotations/GABARIT_page.txt <<'EOF'\n<ici le texte fidèle de la page, dans l'ordre de lecture ; [ILLUSTRATION] et [ILLISIBLE] si besoin>\nEOF\nprintf 'que … [5443 caractères tronqués]`

  ```
JSON OK reports/inventaire-panini-v14.json 66555 4a45dcc1aadd22982051bcc94abe66e0006cee1a374341ce6314779821ac9d78
JSON OK reports/paquet-r44-verite-humaine.json 56143 9225f6005ebb6bdfe6f0f87eaa7660cda56c3dfab83ca25401f4a9a32d9d8734
candidats 30 questions 7 26 26 21 21
r44 pages 30 prio 10 images True
CSV rows 30 cols ['id_page', 'oeuvre', 'source_internet_archive', 'langue', 'page_pdf', 'chemin_pdf', 'chemin_image', 'nb_mots_reference', 'type_page', 'questions_r03', 'priorite_minimale_10']
CSV paths missing []
CSV prio 10 questions valeurs {'aucune'}
image sha256 verified 30 /30
da1118ca1399ad7b44a0f9d6780069b270e0a4116e512a110ece66a63ea896da  reports/inventaire-panini-v14.md
4a45dcc1aadd22982051bcc94abe66e0006cee1a374341ce6314779821ac9d78  reports/inventaire-panini-v14.json
8b32e284c4950c1ea78d094f7bdc0ae915da7f4ff350e848c43fbbfb0b146c52  reports/paquet-r44-verite-humaine.md
da781692ed25cefc2f9e2b2392daa5495f5f151a8e69158f7959c6f8d1aad79f  reports/paquet-r44-verite-humaine.csv
9225f6005ebb6bdfe6f0f87eaa7660cda56c3dfab83ca25401f4a9a32d9d8734  reports/paquet-r44-verite-humaine.json
2c8ab1f63f96837c8481a6ba292b6798ec60542f592d90c4a85a6c77307eb17a  work/decisions-2026-12-17/README.md

… [3023 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final des affirmations Panini et des liens des deux notes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini; echo '--- exact phrase 26 signatures / 21 langues in bounded docs'; grep -rn -iE \"26 signatures|26 textes|21 langues\" ECOSYSTEME.md docs research/docs research/philosophy-theory research/data research/spec --include='*.md' --include=' … [1081 caractères tronqués]`

  ```
--- exact phrase 26 signatures / 21 langues in bounded docs
docs/journal-de-bord/2026-04-23.md:45:1. Encoder chaque traduction dans les 21 langues via `model.encode(word)`
docs/journal-de-bord/2026-04-23.md:165:3. **H1 — Corpus plus large** : le test avec 21 langues × 16 concepts donne R²=0.575. Passer à 50 langues × 50 concepts pour avoir un résultat plus robuste. Envisager le corpus multilingue OpenSubtitles ou Europarl.
research/docs/journal-de-bord/2026-04-23.md:45:1. Encoder chaque traduction dans les 21 langues via `model.encode(word)`
research/docs/journal-de-bord/2026-04-23.md:165:3. **H1 — Corpus plus large** : le test avec 21 langues × 16 concepts donne R²=0.575. Passer à 50 langues × 50 concepts pour avoir un résultat plus robuste. Envisager le corpus multilingue OpenSubtitles ou Europarl.
research/docs/journal-de-bord/2026-08-04.md:62:- 🟡 421 langues "Other" à catégoriser généalogiquement
--- check links in new reports
reports/inventaire-panini-v14.md broken links: []
reports/paquet-r44-verite-humaine.md broken links: []
work/decisions-2026-12-17/README.md broken links: []
--- summary counts JSON
26: {'demandees': 26, 'avec_instrument_reference_analytic_sigs_v1': 0, 'av
… [505 caractères tronqués]
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Paquets de décision livrés (2026-12-17) — lecture seule Panini vérifiée (git status SHA-256 inchangé : hôte ec50cb70…, research 5dedd2d8…), aucun fichier interdit touché, aucun commit.\n\nFICHIERS + SHA-256 :\n- reports/inventaire-pani … [4977 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Livraison finale des deux paquets de décision et synthèse

## Fichiers livrés

| fichier | SHA-256 |
|---|---|
| `reports/inventaire-panini-v14.md` | `da1118ca1399ad7b44a0f9d6780069b270e0a4116e512a110ece66a63ea896da` |
| `reports/inventaire-panini-v14.json` | `4a45dcc1aadd22982051bcc94abe66e0006cee1a374341ce6314779821ac9d78` |
| `reports/paquet-r44-verite-humaine.md` | `8b32e284c4950c1ea78d094f7bdc0ae915da7f4ff350e848c43fbbfb0b146c52` |
| `reports/paquet-r44-verite-humaine.csv` | `da781692ed25cefc2f9e2b2392daa5495f5f151a8e69158f7959c6f8d1aad79f` |
| `reports/paquet-r44-verite-humaine.json` | `9225f6005ebb6bdfe6f0f87eaa7660cda56c3dfab83ca25401f4a9a32d9d8734` |
| `work/decisions-2026-12-17/README.md` | `2c8ab1f63f96837c8481a6ba292b6798ec60542f592d90c4a85a6c77307eb17a` |
| `work/decisions-2026-12-17/annotations/GABARIT_page.txt` | `78a604f07890c26069856eeede5acdf55325b253ea1b34e36af139558dcf4b23` |
| `work/decisions-2026-12-17/annotations/GABARIT_questions.tsv` | `d7a4e7796c4f3dda5bf4cb43dad28da10488f7af742aaba09c1e7e7c4e81cada` |

Récapitulatif dans `work/decisions-2026-12-17/CHECKSUMS.sha256`. Aucun fichier interdit modifié ; Panini est resté en lecture seule (SHA-256 de `git status` identique avant/après).

## 1. Panini V14 — 26 signatures et 21 langues

- **26 signatures** : sources **26/26** présentes avec SHA-256 conforme ; **0/26** avec l’instrument B1 `analytic_sigs_v1.json` / `sign_analytic`. Cependant **26/26** ont une signature dans d’autres artefacts Panini : **23/26** dans `signed_corpus_v271_merged.json` (`lexicon_version=v14`, 2026-05-07) et **3/26** dans `nipada_v334_graph_v35.json` — instruments non interchangeables (cosinus `0,290–0,837` sur 30 œuvres communes avec `analytic_sigs_v1`). Doublons : 5 groupes, `daodejing`/`zhuangzi` dérivables de `qiwulun` ; 3 textes < 300 mots ; calibration W4 **42/44** (`bengio_2003`, `mengzi`). La liste canonique des 26 n’est pas dans Panini (elle vit dans `reports/panini-manifeste.json`).
- **21 langues** : liste canonique absente de Panini (elle vit dans `reports/corpus-commun.json`). Texte UDHR **21/21** dans `udhr_corpus.json` ; famille Panini **15/21** ; `LANG_TREE` **5/21** ; **signature V14 de langue : 0/21**. Artefacts partiels : `udhr_decomposed_v14` 3/21 (couverture de mots seulement), `udhr_convergence_v14` 1/21 (sigs par mot), lexique canonique **1 langue `en`** (203 632 mots), lexique réduit `en/fr/de` 2/21, `multilingual_lexicon.py` 7 langues intégrées, graphe `ontowave_graph_udhr_v14.json` sans nœud de langue.
- **Recommandation** : déclarer les deux listes canoniques dans Panini (ou un manifeste partagé), puis faire produire par Panini des JSON immuables avec SHA-256 : 26 signatures via `sign_analytic` après diagnostic calibration et marquage des 3 textes courts ; protocole et lexiques des 21 langues avec couverture/inconnu déclarés, sans projeter un lexique anglais unique. Les 7 questions humaines sont dans le rapport/JSON (`Q-P14-1` à `Q-P14-7`).

## 2. R4.4 — vérité humaine des scans

- **Prêt** : 3 scans réels Internet Archive, **30 pages accessibles et vérifiées** (30 PNG 300 dpi + 3 PDF + 3 XML DjVu dans `work/r44/reel/`, SHA-256 image revérifiés 30/30) : Verne 1 (`livre.pdf`, 244 p.), Verne 2 (`verne2.pdf`, 216 p., lexique 2 col p180/200/210, planche p160), Germinal (`germinal.pdf`, 274 p.). CSV : 30 pages ; **sélection minimale de 10 pages** (`priorite_minimale_10=oui`, 3 223 mots sur 10 251).
- **Bloqué par l’humain** : aucune transcription humaine n’existe et **aucune question R0.3** ne porte sur ces scans (le banc R0.3 et `r44-ocr-pilote.json` portent sur `A_RES_80_*.pdf`). Colonne `questions_r03` = `aucune` pour les 30 pages. Mode T (transcription fidèle, `annotations/<id_page>.txt`) prêt ; mode Q indisponible sans banc de questions humaines. `proces.pdf` est exclu (`reel4.json` : 0 page).
- WER/vérité humaine et parité R0.2 restent non calculables sans annotation ; les chiffres actuels (7,10 %, 36,26 %, 8,73 %) sont des accords OCR-à-OCR.

