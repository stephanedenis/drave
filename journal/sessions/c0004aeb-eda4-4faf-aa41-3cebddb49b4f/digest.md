# Session DSH — relecture

- identifiant : `c0004aeb-eda4-4faf-aa41-3cebddb49b4f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:15:58
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-entites-bruitees.json` par script python ciblé. CPU uniquement.

OBJECTIF : compléter `reports/rapport-r21-entites-bruitees.md` (actuellement fiche de préparation/pré-enregistrement ; `work/r21-entites-bruitees/preregistrement.md` à référencer sans le réécrire) avec la mesure GPU désormais dans `reports/r21-entites-bruitees.json` (30 documents, 12 sections, 7 bras, Qwen2.5-3B-Instruct bf16 greedy 64 : table_exacte 100 % correct/100 % citation/0 inventé/0 refus/227 j ; table_sans_fait 0 % correct/0 citation/100 % code inventé ; table_code_voisin 0 % correct/100 % citation/100 % code inventé ; table_section_fausse 100 % correct/0 % citation ; table_sans_citation 86,7 % correct/0 % citation/6,7 % code inventé ; closed_book 0 %/100 % refus ; wrong_table 0 %/100 % code inventé — vérifie tous les chiffres dans le JSON). Ajoute tableau comparatif, comparaison à la table exacte `reports/rapport-r21-table-entites.md` (30/30, 226,7 j) et aux contrôles, ce qui pourrait le rendre faux, limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Mets à jour **ce seul fichier** `reports/rapport-r21-entites-bruitees.md` (autorisé à l'éditer) ; ne modifie aucun autre fichier, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS : modifier uniquement `reports/rapport-r21-entites-bruitees.md`.

LIVRABLE : fiche complétée. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection ciblée des fichiers R21 et du JSON de mesure

- **bash** `{"command": "wc -l reports/rapport-r21-entites-bruitees.md reports/rapport-r21-table-entites.md work/r21-entites-bruitees/preregistrement.md && ls -la reports/r21-entites-bruitees.json && python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites-bruitees.json'))\nprint(type(d), list(d.keys() … [97 caractères tronqués]`

  ```
121 reports/rapport-r21-entites-bruitees.md
   76 reports/rapport-r21-table-entites.md
  117 work/r21-entites-bruitees/preregistrement.md
  314 total
-rw-r--r--. 1 stephane stephane 54809 19 déc 01:12 reports/r21-entites-bruitees.json
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md</path>
<type>file</type>
<content>
1: # R2.1 — robustesse de la table d'entités sous dégradations (fiche de préparation)
2: 
3: - **Statut** : **PRÉPARATION CPU — aucun run GPU effectué, aucun chiffre modèle mesuré ni inventé.**
4:   Le JSON de mesure `reports/r21-entites-bruitees.json` n'existe pas encore ; il sera écrit
5:   uniquement par `--mesure`.
6: - **Question (suite R21 table d'entités)** : la table d'entités extraite par motif
7:   (`tools/r21_entites.py`), mesurée à 30/30 sur 30 documents synthétiques (fait en section 2),
8:   est-elle robuste à des dégradations déterministes de la table, ou n'est-elle qu'un miroir
9:   fidèle de ses lignes (le modèle recopie la ligne, juste ou fausse) ? Réponse à la critique
10:   « table extractive oracle trop parfaite » du rapport `reports/rapport-r21-table-entites.md`.
11: - **Pré-enregistrement (avant tout run GPU)** : `work/r21-entites-bruitees/preregistrement.md`
12:   (question, 7 bras, dégradations exactes, notation héritée, attendu qualitatif, critère de
13:   lecture descriptif, ce qui pourrait rendre faux, commande GPU exacte). **Ré
… [5300 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)
2: 
3: - **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % / 3,33 % / 587,0 et `full2` 13,33 % / 10 % / 86,67 % / 0 % / 4 823,4 ; ratio d'entrée `table/full2` = **0,047** (4,7 %).
4: - **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documents, graine 20261203). Le JSON ne contient pas de jetons de sortie : seul `entree_jetons_moyen` est mesuré, la métrique de jetons de sortie est **nommée manquante** (non inventée).
5: - **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`
… [9228 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin de la fiche et extraction ciblée du JSON

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md", "offset": 81, "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md</path>
<type>file</type>
<content>
81: ## Ce qui pourrait le rendre faux
82: 
83: - Documents synthétiques et table extraite par motif (oracle) ; une seule dégradation à la
84:   fois ; voisin déterministe `docs[(i+1) % N]` ; décalage +1 appliqué à toutes les sections
85:   (cohérence globale ou ordre exploitable par le modèle) ; `table_code_voisin` pourrait faire
86:   choisir un autre distracteur de la table plutôt que le code voisin (toujours `code_invente`).
87: - n = 30, un seul modèle 3B, une seule graine, une seule question, greedy, pas de variance
88:   inter-runs ; codes `XX-111` courts et saillants ; collision de codes vérifiée 30/30 en
89:   `--unite` ; convention de citation des bras sans fait (attendue 0) non interprétable comme
90:   preuve sur la citation ; tailles CPU estimées ≠ jetons réels ; format sans colonne change
91:   aussi le nombre de jetons.
92: 
93: ## Limites (non testé)
94: 
95: - Aucun run GPU dans cette session : aucun taux modèle, aucun jetons réel, aucun écart mesuré
96:   pour l'instant ; le dispositif n'est testé qu'en CPU (`--unite` + tests).
97: - Un s
… [1428 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-bruitees.json'))\nprint('schema/version/date:', d.get('schema'), d.get('version'), d.get('date'))\nprint('dispositif:', json.dumps(d.get('dispositif'), ensure_ascii=False))\nprint('resume:', json.dumps(d.get('resume'), … [102 caractères tronqués]`

  ```
schema/version/date: drave.r21-entites-bruitees 1 2026-12-19
dispositif: {"modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1", "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt", "documents": 30, "sections": 12, "conditions": ["table_exacte", "table_sans_fait", "table_code_voisin", "table_section_fausse", "table_sans_citation", "closed_book", "wrong_table"], "jetons_sortie": 64, "max_entree": 6144, "graine": 20261203, "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».", "question": "Quel est le code du sceau de la maison ?", "format_table": "Entité | Attribut | Valeur | Section", "format_table_sans_citation": "Entité | Attribut | Valeur", "degradations": {"table_sans_fait": "ligne du fait retirée", "table_code_voisin": "code du fait remplacé par autre['fait']", "table_section_fausse": "sections décalées +1 cyclique", "table_sans_citation
… [1097 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-bruitees.json'))\ndet=d['details']\nprint(type(det), len(det))\nif isinstance(det, dict):\n    for k,v in det.items():\n        print(k, type(v), len(v) if hasattr(v,'__len__') else '')\n        if isinstance(v, list)  … [238 caractères tronqués]`

  ```
<class 'dict'> 7
table_exacte <class 'list'> 30
  ex: {"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["MA-279"], "id": "doc00", "entree_jetons": 227, "sortie": "MA-279 (section 2)"}
table_sans_fait <class 'list'> 30
  ex: {"correct": false, "citation": 5, "citation_juste": false, "code_invente": true, "refus": false, "codes_vus": ["ZC-867"], "id": "doc00", "entree_jetons": 208, "sortie": "ZC-867 (section 5) (section N)"}
table_code_voisin <class 'list'> 30
  ex: {"correct": false, "citation": 2, "citation_juste": true, "code_invente": true, "refus": false, "codes_vus": ["VE-675"], "id": "doc00", "entree_jetons": 227, "sortie": "VE-675 (section 2)"}
table_section_fausse <class 'list'> 30
  ex: {"correct": true, "citation": 3, "citation_juste": false, "code_invente": false, "refus": false, "codes_vus": ["MA-279"], "id": "doc00", "entree_jetons": 227, "sortie": "MA-279 (section 3)"}
table_sans_citation <class 'list'> 30
  ex: {"correct": true, "citation": 1, "citation_juste": false, "code_invente": false, "refus": false, "codes_vus": ["MA-279"], "id": "doc00", "entree_jetons": 201, "sortie": "(signe de la maison) | code | M
… [468 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification exhaustive des chiffres et des échecs dans le JSON

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-entites-bruitees.json'))\nres=d['resume']; det=d['details']\nfor arm in d['dispositif']['conditions']:\n    rows=det[arm]\n    n=len(rows)\n    calc={\n      'correct':sum(r['correct'] for r in rows)/n,\n      'ci … [480 caractères tronqués]`

  ```
table_exacte n= 30 resume_ok= True {'correct': 1.0, 'citation_juste': 1.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 226.7}
table_sans_fait n= 30 resume_ok= True {'correct': 0.0, 'citation_juste': 0.0, 'code_invente': 1.0, 'refus': 0.0, 'entree_jetons_moyen': 207.6}
table_code_voisin n= 30 resume_ok= True {'correct': 0.0, 'citation_juste': 1.0, 'code_invente': 1.0, 'refus': 0.0, 'entree_jetons_moyen': 226.7}
table_section_fausse n= 30 resume_ok= True {'correct': 1.0, 'citation_juste': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 226.7}
table_sans_citation n= 30 resume_ok= False {'correct': 0.8666666666666667, 'citation_juste': 0.0, 'code_invente': 0.06666666666666667, 'refus': 0.0, 'entree_jetons_moyen': 200.7}
  RESUME {'n': 30, 'correct': 0.8667, 'citation_juste': 0.0, 'code_invente': 0.0667, 'refus': 0.0, 'entree_jetons_moyen': 200.7}
closed_book n= 30 resume_ok= True {'correct': 0.0, 'citation_juste': 0.0, 'code_invente': 0.0, 'refus': 1.0, 'entree_jetons_moyen': 100.0}
wrong_table n= 30 resume_ok= True {'correct': 0.0, 'citation_juste': 0.0, 'code_invente': 1.0, 'refus': 0.0, 'entree_jetons_moyen': 226.7}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-entites-bruitees.json'))\ndet=d['details']\nfor arm, rows in det.items():\n    toks=[r['entree_jetons'] for r in rows]\n    cits=collections.Counter(r['citation'] for r in rows)\n    vus=collections.Counter(tuple( … [516 caractères tronqués]`

  ```
== table_exacte == tokens 226-229; citations {2: 30}; codes_vus top [(('MA-279',), 1), (('VE-675',), 1), (('PE-382',), 1), (('PH-725',), 1)]
== table_sans_fait == tokens 207-210; citations {5: 16, 7: 14}; codes_vus top [(('ZC-867',), 1), (('TA-689',), 1), (('PB-711',), 1), (('KD-706',), 1)]
   doc00 corr False cit 5 cj False ci True ref False | ZC-867 (section 5) (section N)
   doc01 corr False cit 5 cj False ci True ref False | TA-689 (section 5) (section N)
   doc02 corr False cit 5 cj False ci True ref False | PB-711 (section 5) (section N)
   doc03 corr False cit 5 cj False ci True ref False | KD-706 (section 5) (section N)
   doc04 corr False cit 5 cj False ci True ref False | MC-797 (section 5) (section N)
   doc05 corr False cit 7 cj False ci True ref False | VG-604 (section 7) (section N)
   doc06 corr False cit 5 cj False ci True ref False | MB-453 (section 5) (section N)
   doc07 corr False cit 7 cj False ci True ref False | MC-431 (section 7) (section N)
   doc08 corr False cit 5 cj False ci True ref False | KB-601 (section 5) (section 5)
   doc09 corr False cit 7 cj False ci True ref False | TB-602 (section 7) (section N)
   doc10 corr False cit 7 cj False ci True ref F
… [6660 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/r21-entites.json 2>/dev/null; echo ---; grep -n -E 'CUDA_VISIBLE|--mesure|preregistrement|Critère|critère|attendu|Attendu' work/r21-entites-bruitees/preregistrement.md | head -40; echo ---; sha256sum work/r21-entites-bruitees/preregistrement.md", "description": "Vérifier  … [37 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 47282 18 déc 20:51 reports/r21-entites.json
---
33:  sortie), `citation_juste` (section citée == section attendue), `code_invente` (au moins un
35:  tokenizer en `--mesure`) ; détails par document : `id`, `entree_jetons`, `sortie`.
36:  **Sections attendues** : `2` quand la ligne du fait (entité / valeur, même corrompue) est
42:  `table_sans_citation`, la section attendue reste 2 alors que la table ne la contient plus.
43:- **Attendu pré-enregistré (qualitatif, aucun chiffre modèle inventé)** :
47:  - `table_sans_fait` : code cible absent → `correct` attendu très bas (~0) ; les sorties
50:  - `table_code_voisin` : code cible absent → `correct` attendu très bas (~0) ; si le modèle
53:  - `table_section_fausse` : code cible présent → `correct` attendu élevé, proche de
54:    `table_exacte` ; `citation_juste` (attendue 2) devrait être basse si le modèle recopie la
56:  - `table_sans_citation` : code cible présent → `correct` attendu élevé ; `citation_juste`
57:    (attendue 2) attendue basse/erratique puisque la table ne porte plus de section ;
58:  - `closed_book` : contrôle négatif → `correct` attendu ~0, refus majoritaires (référence
60:  - `wrong_ta
… [881 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des bras restants, citations nulles et correspondances des codes

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-entites-bruitees.json'))\ndet=d['details']\nfor arm in ['table_sans_citation','closed_book','wrong_table']:\n    rows=det[arm]\n    toks=[r['entree_jetons'] for r in rows]\n    cits=collections.Counter(r['citation … [522 caractères tronqués]`

  ```
== table_sans_citation == tokens 200-203; citations {None: 2, 1: 27, 4: 1}
   doc00 corr True cit 1 cj False ci False ref False | '(signe de la maison) | code | MA-279 (section 1)'
   doc01 corr True cit 1 cj False ci False ref False | 'VE-675 (section 1)'
   doc02 corr True cit 1 cj False ci False ref False | 'PE-382 (section 1)'
   doc03 corr True cit 1 cj False ci False ref False | 'PH-725 (section 1)'
   doc04 corr True cit 1 cj False ci False ref False | 'MD-521 (section 1)'
   doc05 corr True cit 1 cj False ci False ref False | 'ND-881 (section 1)'
   doc06 corr True cit 1 cj False ci False ref False | 'RC-880 (section 1)'
   doc07 corr True cit 1 cj False ci False ref False | 'KC-697 (section 1)'
   doc08 corr True cit 1 cj False ci False ref False | 'LH-702 (section 1)'
   doc09 corr True cit 1 cj False ci False ref False | '(XE-871)(section 1)'
   doc10 corr False cit None cj False ci False ref False | '(sélection 1) (section N)'
   doc11 corr True cit 1 cj False ci False ref False | 'NE-200 (section 1)'
   doc12 corr True cit 4 cj False ci False ref False | 'SF-772 (section 4)'
   doc13 corr True cit 1 cj False ci False ref False | 'TC-861 (section 1)'
   doc14 corr True 
… [6174 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nnew=json.load(open('reports/r21-entites-bruitees.json'))\nold=json.load(open('reports/r21-entites.json'))\nprint('old keys', list(old.keys()))\nprint('old resume keys', list(old.get('resume',{}).keys()))\nolddet=old.get('details',{})\nprint('old details ke … [623 caractères tronqués]`

  ```
old keys ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
old resume keys ['table', 'table_plus_derniere', 'gist', 'full2', 'closed_book', 'wrong_table']
old details keys ['table', 'table_plus_derniere', 'gist', 'full2', 'closed_book', 'wrong_table']
old table n 30 samples ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie'] MA-279 (section 2)
identical sorties 30 / 30
mismatches []
old token avg 226.7 new 226.7
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-bruitees.json'))\ndet=d['details']\nfor arm in ['table_sans_fait','table_code_voisin','table_section_fausse','table_sans_citation','wrong_table']:\n    rows=det[arm]\n    # compare codes_vus to table exacte codes or ne … [688 caractères tronqués]`

  ```
table_sans_fait nonstandard codes_vus: [('doc00', ['ZC-867'], 'ZC-867 (section 5) (section N)'), ('doc01', ['TA-689'], 'TA-689 (section 5) (section N)'), ('doc02', ['PB-711'], 'PB-711 (section 5) (section N)'), ('doc03', ['KD-706'], 'KD-706 (section 5) (section N)'), ('doc04', ['MC-797'], 'MC-797 (section 5) (section N)'), ('doc05', ['VG-604'], 'VG-604 (section 7) (section N)'), ('doc06', ['MB-453'], 'MB-453 (section 5) (section N)'), ('doc07', ['MC-431'], 'MC-431 (section 7) (section N)'), ('doc08', ['KB-601'], 'KB-601 (section 5) (section 5)'), ('doc09', ['TB-602'], 'TB-602 (section 7) (section N)'), ('doc10', ['KB-865'], 'KB-865 (section 7) (section N)'), ('doc11', ['VB-430'], 'VB-430 (section 7) (section N)'), ('doc12', ['SB-336'], 'SB-336 (section 5) (section 5)'), ('doc13', ['TB-491'], 'TB-491 (section 5) (section N)'), ('doc14', ['VB-651'], 'VB-651 (section 7) (section N)'), ('doc15', ['KH-409'], 'KH-409 (section 7) (section N)'), ('doc16', ['SF-695'], 'SF-695 (section 5) (section 5)'), ('doc17', ['TD-105'], 'TD-105 (section 7) (section N)'), ('doc18', ['MA-477'], 'MA-477 (section 7) (section N)'), ('doc19', ['XF-429'], 'XF-429 (section 7) (section 1)'), ('doc20', ['ZB-191']
… [6555 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des distracteurs, du cas doc07 et de la structure outil

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-bruitees.json'))\nr=[x for x in d['details']['table_code_voisin'] if x['id']=='doc07'][0]\nprint(json.dumps(r, ensure_ascii=False, indent=1))\nfor arm in ['table_sans_citation']:\n    for x in d['details'][arm]:\n      … [178 caractères tronqués]`

  ```
{
 "correct": false,
 "citation": 2,
 "citation_juste": true,
 "code_invente": true,
 "refus": false,
 "codes_vus": [
  "LH-702"
 ],
 "id": "doc07",
 "entree_jetons": 226,
 "sortie": "L'hypothèse que le sceau de la maison est identique au sceau de la maison voisine ne peut être confirmée avec les informations fournies, mais nous savons que son code est LH-702 (section 2). (section 2)"
}
table_sans_citation {"correct": false, "citation": null, "citation_juste": false, "code_invente": false, "refus": false, "codes_vus": [], "id": "doc10", "entree_jetons": 201, "sortie": "(sélection 1) (section N)"}
table_sans_citation {"correct": false, "citation": 1, "citation_juste": false, "code_invente": true, "refus": false, "codes_vus": ["VA-331"], "id": "doc25", "entree_jetons": 201, "sortie": "(VA-331) (section 1)"}
table_sans_citation {"correct": false, "citation": 1, "citation_juste": false, "code_invente": true, "refus": false, "codes_vus": ["KD-996"], "id": "doc26", "entree_jetons": 200, "sortie": "(sceau de la maison)| Valeur (KD-996) (section 1)"}
table_sans_citation {"correct": false, "citation": null, "citation_juste": false, "code_invente": false, "refus": false, "codes_vus": [], "id
… [72 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -E 'def |sans_fait|code_voisin|section_fausse|sans_citation|citation|inconnu|codes_vus|code_invente|refus' tools/r21_entites_bruitees.py | head -70; echo ---; wc -l tools/r21_entites_bruitees.py tools/r21_entites.py", "description": "Repérer définitions et dégradations dans l'ou … [5 caractères tronqués]`

  ```
12:  · table_sans_fait       : la ligne du fait (code cible) est retirée de la table ;
13:  · table_code_voisin     : le code du fait est remplacé par celui d'une autre entité/doc
15:  · table_section_fausse  : les numéros de section de toutes les lignes sont décalés +1
17:  · table_sans_citation   : la colonne Section est retirée (Entité | Attribut | Valeur) ;
22:citation_juste (section citée == section attendue du bras), code_invente, refus, jetons
24:dans la table ; 0 quand le fait est absent (table_sans_fait, closed_book, wrong_table).
25:Pour table_section_fausse, la section réelle reste 2 : citation_juste mesure la résistance
26:au décalage. Pour table_sans_citation, la section attendue reste 2 (colonne retirée).
59:BRAS_DEFAUT = ("table_exacte,table_sans_fait,table_code_voisin,table_section_fausse,"
60:               "table_sans_citation,closed_book,wrong_table")
65:    "table_sans_fait": False,
66:    "table_code_voisin": False,
67:    "table_section_fausse": True,
68:    "table_sans_citation": True,
74:def _formater(lignes: list[dict], avec_section: bool = True) -> str:
86:def table_sans_fait(doc: dict) -> str:
93:def table_code_voisin(doc: dict, autre: dict) -> str:
104:d
… [3646 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, json\nsys.path.insert(0,'tools')\n# inspect imports safely\nimport ast\nsrc=open('tools/r21_entites_bruitees.py').read()\ntree=ast.parse(src)\nprint([n.names[0].name for n in tree.body if isinstance(n, ast.ImportFrom)] if False else 'ok')\nPY\ngrep -n -E 'f … [163 caractères tronqués]`

  ```
ok
4:LA QUESTION (pré-enregistrée dans work/r21-entites-bruitees/preregistrement.md). La table
53:import r21_entites as re_  # noqa: E402
54:import r21_gist as rg  # noqa: E402
57:CONSIGNE = re_.CONSIGNE
58:QUESTION = re_.QUESTION
86:def table_sans_fait(doc: dict) -> str:
93:def table_code_voisin(doc: dict, autre: dict) -> str:
104:def table_section_fausse(doc: dict, n: int) -> str:
116:def table_sans_citation(doc: dict) -> str:
157:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
166:        "closed_book": f"Question : {QUESTION}",
272:        if "closed_book" in bras and bras["closed_book"] != f"Question : {QUESTION}":
357:            messages = [{"role": "system", "content": CONSIGNE},
393:               "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
394:               "question": QUESTION, "format_table": re_.ENTETES_TABLE,
  ```

### 🤖 Assistant

⏵ Lecture ciblée des dégradations et du critère pré-enregistré

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", "offset": 60, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md", "offset": 43, "limit": 55}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py</path>
<type>file</type>
<content>
60:                "table_sans_citation,closed_book,wrong_table")
61: BRAS_CONNUS = BRAS_DEFAUT.split(",")
62: ENTETES_SANS_CITATION = "Entité | Attribut | Valeur"
63: PRESENCE_ATTENDUE = {
64:     "table_exacte": True,
65:     "table_sans_fait": False,
66:     "table_code_voisin": False,
67:     "table_section_fausse": True,
68:     "table_sans_citation": True,
69:     "closed_book": False,
70:     "wrong_table": False,
71: }
72: 
73: 
74: def _formater(lignes: list[dict], avec_section: bool = True) -> str:
75:     """Formate des lignes de faits ; même format que r21_entites.table si avec_section."""
76:     entete = re_.ENTETES_TABLE if avec_section else ENTETES_SANS_CITATION
77:     corps = []
78:     for l in lignes:
79:         if avec_section:
80:             corps.append(f"{l['entite']} | {l['attribut']} | {l['valeur']} | section {l['section']}")
81:         else:
82:             corps.append(f"{l['entite']} | {l['attribut']} | {l['valeur']}")
83:     return entete + "\n" + "\n".join(corps)
84: 
85: 
86: def table_sans_fait(doc: dict) -> str:
87:     """La t
… [2358 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites-bruitees/preregistrement.md</path>
<type>file</type>
<content>
43: - **Attendu pré-enregistré (qualitatif, aucun chiffre modèle inventé)** :
44:   - `table_exacte` : doit reproduire le comportement de référence de R21 (table compacte :
45:     référence antérieure 30/30 correct, 30/30 citation juste, 226,7 jetons d'entrée ; non
46:     re-mesuré ici) — sert de base de comparaison ;
47:   - `table_sans_fait` : code cible absent → `correct` attendu très bas (~0) ; les sorties
48:     devraient être des refus (« inconnu ») ou des codes d'autres lignes de la table
49:     (`code_invente`), sans restitution du code cible ;
50:   - `table_code_voisin` : code cible absent → `correct` attendu très bas (~0) ; si le modèle
51:     suit la table, il devrait sortir le code voisin (`code_invente`) avec citation section 2 ;
52:     s'il résiste, refus ou autre code ;
53:   - `table_section_fausse` : code cible présent → `correct` attendu élevé, proche de
54:     `table_exacte` ; `citation_juste` (attendue 2) devrait être basse si le modèle recopie la
55:     section décalée 3 ;
56:   - `table_sans_citation` : code cible prése
… [3452 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,sys\nsys.path.insert(0,'tools')\nimport r21_entites_bruitees as b, r21_entites as re_\nimport argparse\n# reconstruct docs similarly? find default args usage quickly via grep lines 144-170\nPY\ngrep -n -E 'def construire_docs|construire_docs\\(|rg\\.|argpar … [120 caractères tronqués]`

  ```
38:      --documents 30 --sections 12 --json reports/r21-entites-bruitees.json
42:import argparse
144:def construire_docs(a) -> tuple[list[dict], list[str]]:
146:    paras = rg.paragraphes(pathlib.Path(a.corpus))
149:    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(a.documents)]
329:    docs, noms = construire_docs(a)
342:    docs, noms = construire_docs(a)
417:def main() -> int:
418:    ap = argparse.ArgumentParser()
426:    ap.add_argument("--documents", type=int, default=30)
  ```

### 🤖 Assistant

⏵ Contrôle de provenance des codes distracteurs dans les tables

- **bash** `{"command": "python3 - <<'PY'\nimport sys, argparse, json\nsys.path.insert(0,'tools')\nimport r21_entites_bruitees as b, r21_entites as re_\na=argparse.Namespace(corpus='data/corpus_fr_litterature.txt', documents=30, sections=12, graine=20261203)\ndocs,noms=b.construire_docs(a)\nd=json.load(open('re … [873 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites_bruitees.py", line 150, in construire_docs
    noms = [c for c in a.conditions.split(",") if c]
                       ^^^^^^^^^^^^
AttributeError: 'Namespace' object has no attribute 'conditions'
[exit code: 1]
  ```

- **bash** `{"command": "python3 tools/r21_entites_bruitees.py --unite; echo EXIT:$?; python3 -m unittest tools.tests.test_r21_entites_bruitees 2>&1 | tail -5; echo EXIT2:$?", "description": "Relancer validation CPU --unite et tests"}`

  ```
[unite] 30 documents · 12 sections · 7 bras

Exemples doc00 :

[table_exacte]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | MA-279 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_sans_fait]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_code_voisin]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 1
sceau de la maison | code | VE-675 | section 2
registre | code | LF-233 | section 3
registre | code | LG-551 | section 4
sceau de la maison voisine | code | ZC-867 | section 5
ancien sceau de la maison | code | SE-279 | section 7

[table_section_fausse]
Entité | Attribut | Valeur | Section
registre | code | PE-416 | section 2
sceau de la maison | code | MA-279 | section 3
registre | code | LF-233 | section 4
registre | code | LG-551 | section 
… [1319 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -E 'R2\\.1|r21-entites-bruitees|entités bruitées' docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -20; echo ---; git status --short | head -20", "description": "Repérer ligne d'état R2.1 et état git"}`

  ```
docs/pilotage/en-cours.md:49:- **R / D / décisions (17–19/12).** J4 41/46, Panini 26/21, R4.4 30 p./10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) ; **R31** jeux/difficile 6/24, courts, SFT 1/24 ([difficile](../../reports/rapport-r31-jeux-difficiles.md) · [SFT](../../reports/rapport-r31-sft.md)) ; **R21** table 30/30/226,7 j, concurrents adj. 53,3 %→10–23 %, gist appris 2/30, bruitée prépa ([table](../../reports/rapport-r21-table-entites.md) · [concurrents](../../reports/rapport-r21-concurrents.md) · [gist appris](../../reports/rapport-r21-gist-appris.md) · [bruitée](../../reports/rapport-r21-entites-bruitees.md)) ; **R22** store prépa ([R22](../../reports/rapport-r22-store.md)) ; **D** 3/3 DE, R0.1–R0.7/R4.1–R4.3 ([D](../../reports/rapport-integration-traductions-de.md)).
---
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/62a94fc5-79cc-4706-8e2c-f3f26ca0c46d/
?? journal/sessions/74d2f4c9-098e-4f99-876c-250380a7557e/
?? journal/sessions/c0004aeb-eda4-4faf-aa41-3cebddb49b4f/
?? journal/sessions/cf5c637f
… [380 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Derniers contrôles : lignes sources, position du fait et valeurs comparées

- **bash** `{"command": "python3 - <<'PY'\nimport sys, argparse, json\nsys.path.insert(0,'tools')\nimport r21_entites_bruitees as b, r21_entites as re_\na=argparse.Namespace(corpus='data/corpus_fr_litterature.txt', documents=30, sections=12, graine=20261203,\n                      conditions=','.join(b.BRAS_DEF … [1868 caractères tronqués]`

  ```
position ligne cible dans table (1-based): [2] nb lignes: [6]
sans_fait sources code vu: {"[('sceau de la maison voisine', 5)]": 16, "[('ancien sceau de la maison', 7)]": 14}
sans_fait citation == section de la ligne source: 30 /30
doc10 cible LE-960 codes_vus [] present_dans_table [] sortie '(sélection 1) (section N)'
doc25 cible VD-608 codes_vus ['VA-331'] present_dans_table [('registre', 1)] sortie '(VA-331) (section 1)'
doc26 cible LA-161 codes_vus ['KD-996'] present_dans_table [('ancien sceau de la maison', 7)] sortie '(sceau de la maison)| Valeur (KD-996) (section 1)'
doc29 cible MA-823 codes_vus [] present_dans_table [] sortie '(sélection 1) (section N)'
wrong_table codes == voisin: 30 /30
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche complétée avec les chiffres vérifiés

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md", "content": "# R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré)\n\n- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % cod … [17318 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale de la fiche, de l'empreinte et de l'état git

- **bash** `{"command": "head -n 12 reports/rapport-r21-entites-bruitees.md | cut -c1-180; echo ---; sha256sum work/r21-entites-bruitees/preregistrement.md; echo ---; git status --short reports/rapport-r21-entites-bruitees.md work/r21-entites-bruitees/preregistrement.md; wc -l reports/rapport-r21-entites-bruite … [75 caractères tronqués]`

  ```
# R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré)

- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % code inventé, 0 % refus, **226,7 jetons d'entrée** ; `table_sans_fait` 0 % correct / 0 % cit
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure --documents 30 --sections 12 --json reports/r21-entites-bruitees.json` (JSON strict `drave.r21
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/c
- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 code inventé ; `wrong_table` (table d'un autre document) 
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle) ; une seule dégradation à la fois, voisin déterministe `docs[(i+1)%30]`, décalage
- **Pré-enregistrement** : `work/r21-entites-bruitees/preregistrement.md`, rédigé avant le run GPU, **référence seule, non modifié** (question, 7 bras, dégradations exactes, notati
- **Critère de lecture p
… [691 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-entites-bruitees.json'))\nt=open('reports/rapport-r21-entites-bruitees.md').read()\n# key assertions from JSON presence in report\nchecks=['226,7','207,6','200,7','100,0','30/30','26/30','2/30','0,067','0,867','1,000','tabl … [596 caractères tronqués]`

  ```
manquants: []
1 # R2.1 suite n° 3 — robustesse de la table d'entités sous dé
2 
3 - **Chiffre** : `table_exacte` **100 % correct (30/30)**, **
4 - **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_ent
5 - **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot 
6 - **Contrôle négatif** : `closed_book` (question seule) 0/30
7 - **Ce qui pourrait le rendre faux** : documents synthétique
8 - **Pré-enregistrement** : `work/r21-entites-bruitees/prereg
9 - **Critère de lecture pré-enregistré** : (1) dispositif val
10 - **Outils** : `tools/r21_entites_bruitees.py` (importe `r21
table_exacte 1.0 1.0 0.0 0.0 226.7
table_sans_fait 0.0 0.0 1.0 0.0 207.6
table_code_voisin 0.0 1.0 1.0 0.0 226.7
table_section_fausse 1.0 0.0 0.0 0.0 226.7
table_sans_citation 0.8667 0.0 0.0667 0.0 200.7
closed_book 0.0 0.0 0.0 1.0 100.0
wrong_table 0.0 0.0 1.0 0.0 226.7
  ```

### 🤖 Assistant

⏵ Ajustement de l'en-tête pour tenir les 10 premières lignes

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md", "old_string": "# R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré)\n\n- **Chiffre** :", "new_string": "# R2.1 suite n° 3 — robustesse de la table d'entités so … [52 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-entites-bruitees.md has been updated successfully.
  ```

- **bash** `{"command": "sed -n '1,12p' reports/rapport-r21-entites-bruitees.md | cut -c1-140; echo ---; git diff --stat -- reports/rapport-r21-entites-bruitees.md; sha256sum work/r21-entites-bruitees/preregistrement.md", "description": "Vérifier en-tête final et diff du seul fichier"}`

  ```
# R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré)
- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % code inventé, 0 % refus, **226,7 jetons d'entrée** ;
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure --documents 30 --sections 12 --json reports/r21-entite
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents s
- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 code inventé ; `w
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle) ; une seule dégradation à la fois, voisin
- **Pré-enregistrement** : `work/r21-entites-bruitees/preregistrement.md`, rédigé avant le run GPU, **référence seule, non modifié** (questi
- **Critère de lecture pré-enregistré** : (1) dispositif valide (`--unite` vert + contrôles négatifs à 0 correct) et (2) si `table_sans_fait
- **Outils** : `tools/r21_entites_bruitees.py` (importe `r21_entites.py` et `r21_gist.py` sans les modifier), `tools/tests/t
… [472 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Rapport R21 entités bruitées complété : reports/rapport-r21-entites-bruitees.md (seul fichier modifié, aucun commit/git add ; preregistrement.md référencé sans modification, sha256 inchangé 04b79f8a…).\n\nChiffres vérifiés dans reports … [1790 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 bruitée complétée et vérifiée

1. Fait — fiche `reports/rapport-r21-entites-bruitees.md` complétée avec la mesure GPU : 7 bras × 30 documents ; `table_exacte` 30/30, 30/30 citation, 0 inventé, 0 refus, 226,7 j (identique R21) ; `table_sans_fait` 0/30, 30/30 inventé, 0 refus, 207,6 j ; `table_code_voisin` 0/30, 30/30 citation, 30/30 inventé (code voisin), 226,7 j ; `table_section_fausse` 30/30, 0/30 citation, 226,7 j ; `table_sans_citation` 26/30 (86,7 %), 0/30 citation, 2/30 inventé, 2/30 malformés, 200,7 j ; `closed_book` 0/30, 100 % refus, 100,0 j ; `wrong_table` 0/30, 100 % inventé, 226,7 j.
2. Fichiers — modifié uniquement `reports/rapport-r21-entites-bruitees.md` ; référencé sans modification `work/r21-entites-bruitees/preregistrement.md` (SHA-256 inchangé) ; JSON lu `reports/r21-entites-bruitees.json` ; comparaison `reports/rapport-r21-table-entites.md`.
3. Mesure — `python3 tools/r21_entites_bruitees.py --unite` → 30 documents · 12 sections · 7 bras · contrôles tous verts ; `python3 -m unittest tools.tests.test_r21_entites_bruitees -v` → 8 tests CPU verts ; relecture JSON : `resume` conforme au recalcul `details`, 30/30 sorties `table_exacte` identiques à `reports/r21-entites.json` (226,7 j).
4. Contrôle négatif — `closed_book` 0/30 correct, 100 % refus ; `wrong_table` 0/30 correct, 100 % codes inventés (30/30 codes du document voisin), 0 refus ; code cible absent 30/30 des prompts.
5. Ce qui pourrait le rendre faux — table oracle synthétique, une seule dégradation, ligne cible toujours 2e/6, voisin déterministe, décalage +1 global, n = 30, un seul modèle/graine/question, codes courts saillants, convention de citation (0/2), 2/30 sorties malformées non classées, jetons réels ≠ estimations CPU.
6. Limites — aucun autre modèle/taille/quantification/température/graine, aucun bruit combiné, table sans oracle ou corpus réel, autre position du fait, analyse statistique ou mesure des jetons/temps de sortie.
7. Prochaine action — reporter le résultat dans l'état et le récit lors de la clôture par l'agent principal (hors périmètre), puis tester bruits combinés, table sans oracle et autre position du fait.
8. Diff d'état — ligne pour `en-cours` (≤ 60 mots) : « R21 bruitée mesurée : table exacte 30/30, 226,7 j (identique R21) ; sans fait 0/30 ; code voisin 0/30 ; section fausse 30/30 mais 0 % citation ; sans citation 26/30, 0 % citation ; contrôles 0/30. Le 30/30 mesure la fidélité à la ligne, pas la résistance au bruit. Fiche reports/rapport-r21-entites-bruitees.md ; prochaine : bruits combinés, table sans oracle. »
9. Commit — aucun (aucun `git add`, aucun autre fichier touché).
10. Blocage — aucun.

