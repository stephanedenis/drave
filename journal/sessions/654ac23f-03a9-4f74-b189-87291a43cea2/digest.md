# Session DSH — relecture

- identifiant : `654ac23f-03a9-4f74-b189-87291a43cea2`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:29:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).

OBJECTIF (suite R31 étape 1b : `reports/rapport-r31-jeux-bornes.md`, `work/r31-jeux-bornes/`, `tools/r31_jeux_bornes.py`) : établir une **baseline classique sans modèle** sur les jeux R31 bornés (test + contrôles négatifs), pour disposer d'un plancher avant tout SFT. Écris `tools/r31_baseline.py` : sur chaque exemple borné (entrée = gist/région + question, sortie attendue = code/entité + citation ou « inconnu »), un extracteur déterministe classique (regex/lexique de surface : trouver le code `XX-999` ou l'entité dans le contexte, citer la section indiquée par l'entrée, répondre « inconnu » si absent ou instruction `refuser`) sans apprentissage ni oracle caché ; évalue sur `work/r31-jeux-bornes/test.jsonl` et `work/r31-jeux-bornes/controles_negatifs.jsonl` (closed-book/wrong-gist doivent échouer ou donner « inconnu »), par instruction (`repondre`, `resumer`, `extraire`, `refuser`), avec exactitude/format/citation ; contrôle négatif : fermer l'entrée ou la mélanger doit faire tomber le score ; JSON strict + test léger. Pré-enregistre le critère descriptif dans le rapport avant exécution (aucun seuil caché). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_baseline.py`, `tools/tests/test_r31_baseline.py`, `reports/rapport-r31-baseline.md`, `reports/r31-baseline.json`, `work/r31-baseline/`.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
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

⏵ Exploration des fichiers R31 existants

- **bash** `{"command": "ls -la work/r31-jeux-bornes/ tools/r31_jeux_bornes.py reports/rapport-r31-jeux-bornes.md 2>&1; wc -l work/r31-jeux-bornes/* tools/r31_jeux_bornes.py reports/rapport-r31-jeux-bornes.md 2>&1", "description": "Lister fichiers R31 et tailles"}`

  ```
-rw-------. 1 stephane stephane  6627 18 déc 19:27 reports/rapport-r31-jeux-bornes.md
-rw-------. 1 stephane stephane 22717 18 déc 19:25 tools/r31_jeux_bornes.py

work/r31-jeux-bornes/:
total 544
drwxr-xr-x. 1 stephane stephane    108 18 déc 19:24 .
drwxr-xr-x. 1 stephane stephane   8866 18 déc 19:24 ..
-rw-r--r--. 1 stephane stephane 136187 18 déc 19:25 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  72669 18 déc 19:25 test.jsonl
-rw-r--r--. 1 stephane stephane 268815 18 déc 19:25 train.jsonl
-rw-r--r--. 1 stephane stephane  70704 18 déc 19:25 val.jsonl
    72 work/r31-jeux-bornes/controles_negatifs.jsonl
    24 work/r31-jeux-bornes/test.jsonl
    96 work/r31-jeux-bornes/train.jsonl
    24 work/r31-jeux-bornes/val.jsonl
   544 tools/r31_jeux_bornes.py
    60 reports/rapport-r31-jeux-bornes.md
   820 total
  ```

- **bash** `{"command": "head -c 1200 work/r31-jeux-bornes/test.jsonl; echo; echo \"---NEG---\"; head -c 1200 work/r31-jeux-bornes/controles_negatifs.jsonl; echo; wc -l work/r31-jeux-bornes/*.jsonl", "description": "Aperçu des fichiers JSONL R31"}`

  ```
{"id": "doc000-repondre", "tache": "repondre", "instruction": "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».", "entree": "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.]\n\nNotre barque glisse sur l'onde Que dorent de brûlants rayons; Sa marche lente et vagabonde Témoigne que des bras mignons, Pleins d'ardeur, mais encore novices, Tout fiers de ce nouveau travail, Mènent au gré de leurs caprices Les rames et le gouvernail.. Le sceau de la maison Dorval porte le code XE-385. Soudain trois cris se font entendre, Cris funestes à la langueur Dont je ne pouvais me défendre Par ce temps chaud, qui rend rêveur.\n\nS
---NEG---
{"id": "doc0
… [1349 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du schéma des jeux et du rapport R31

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nfor fn in ['work/r31-jeux-bornes/test.jsonl','work/r31-jeux-bornes/controles_negatifs.jsonl']:\n    rows=[json.loads(l) for l in open(fn)]\n    print(fn, len(rows))\n    print('keys:', sorted(rows[0].keys()))\n    print('taches:', collections … [243 caractères tronqués]`

  ```
work/r31-jeux-bornes/test.jsonl 24
keys: ['citation', 'code_attendu', 'controle_negatif', 'doc_id', 'entree', 'gist', 'id', 'instruction', 'question', 'section_fait', 'sortie', 'source_hash', 'split', 'tache']
taches: Counter({'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6})
work/r31-jeux-bornes/controles_negatifs.jsonl 72
keys: ['citation', 'code_attendu', 'code_cible', 'controle_negatif', 'doc_id', 'entree', 'gist', 'id', 'instruction', 'question', 'section_fait', 'sortie', 'source_hash', 'split', 'tache']
taches: Counter({'repondre': 72})
ctrl: Counter({('closed_book', 'repondre'): 36, ('wrong_gist', 'repondre'): 36})
  ```

- **bash** `{"command": "grep -n 'def \\|^class \\|^TACHE\\|^INSTRUCTION' tools/r31_jeux_bornes.py | head -60; echo ---; grep -n '^#\\|^##\\|critère\\|Critère\\|seuil' reports/rapport-r31-jeux-bornes.md | head -40", "description": "Repérer fonctions et sections du rapport"}`

  ```
77:def criteres_derives(documents: int, val: int, test: int, budget: int = BUDGET_JETONS_DEFAUT) -> dict:
102:def hache(texte: str) -> str:
106:def hache_criteres(criteres: dict) -> str:
110:def compter_jetons(texte: str) -> int:
119:def phrases(texte: str) -> list[str]:
123:def gist_borne(doc: dict) -> str:
131:def contexte_borne(doc: dict, question: str, budget: int = BUDGET_JETONS_DEFAUT,
141:    def entree(region: str) -> str:
168:def question_de_entree(entree: str) -> str:
175:def _arrondi(x: float, n: int = 1) -> float:
179:def _stats_jetons(valeurs: list[int], par_cle: dict[str, list[int]] | None = None) -> dict:
194:def mesurer_bornes(base: dict, docs: list[dict], exemples: list[dict],
404:def generer_bornes(corpus: str | pathlib.Path = r31.CORPUS_DEFAUT, documents: int = 36,
456:def _jsonl(lignes: list[dict]) -> str:
462:def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
498:def main(argv: list[str] | None = None) -> int:
---
1:# R31 — Jeux de restitution SFT bornés (étape 1b)
4:- **Mesure** : `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0, critères pré-enregistrés **24/24** (SHA-256 `0b1a00472dadd
… [1133 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examen des exemples par instruction et critères

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open('work/r31-jeux-bornes/test.jsonl')]\nseen=set()\nfor r in rows:\n    if r['tache'] in seen: continue\n    seen.add(r['tache'])\n    print('===',r['id'],r['tache'])\n    print('INSTR:', r['instruction'][:240])\n    print(' … [344 caractères tronqués]`

  ```
=== doc000-repondre repondre
INSTR: Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exa
ENTREE: Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots f
SORTIE: Le sceau de la maison Dorval porte le code XE-385. (section 1)
CITATION: (section 1) | section_fait: 1 | code_attendu: XE-385
Q: Quel est le code du sceau de la maison Dorval ? | gist: [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des 
=== doc000-resumer resumer
INSTR: Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. Inclus le code du sceau de la maison Dorval et termine par « (section N) ».
ENTREE: Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par de
… [2019 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-bornes.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-bornes.md</path>
<type>file</type>
<content>
1: # R31 — Jeux de restitution SFT bornés (étape 1b)
2: 
3: - **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples bornés (4 tâches × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon, 0 partage ; entrées bornées : max **877** jetons estimés, moyenne **569,2** (médiane 535, min 332) contre document entier R31 moyenne **4 533,8** (max 7 390), soit **−87,44 %** (×7,97).
4: - **Mesure** : `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0, critères pré-enregistrés **24/24** (SHA-256 `0b1a00472dadddc495915874ac0edccb55170d590cecbea99f7cce0d1eecc43b`), JSON strict relu ; `python3 -m unittest tools.tests.test_r31_jeux_bornes -v` → **6/6 OK** (1,215 s) ; `python3 -m unittest tools.tests.test_r31_jeux -v` → 5/5 OK (0,113 s, non-régression).
5: - **Dispositif** : mêmes 36 documents et splits que R31, régénérés à l'identique par import de `r31_jeux.generer` (graine 20261218 ; `doc_id`/`source_hash`/split identiques à `work/r31-jeux/`), mêmes 4 instructions (`repondre`, `resumer`, `e
… [5659 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse compacte des 24 exemples de test

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re\nrows=[json.loads(l) for l in open('work/r31-jeux-bornes/test.jsonl')]\nfor r in rows:\n    e=r['entree']\n    secs=re.findall(r'Section (\\d+)\\.', e)\n    codes=re.findall(r'\\b[A-Z]{2}-\\d{3}\\b', e)\n    print(f\"{r['id']} | t={r['tache']} | secs={ … [260 caractères tronqués]`

  ```
doc000-repondre | t=repondre | secs=['1', '11'] | codes_in=['XE-385', 'PE-279'] | code_att=XE-385 | cit='(section 1)' | sf=1
   Q=Quel est le code du sceau de la maison Dorval ?
   OUT='Le sceau de la maison Dorval porte le code XE-385. (section 1)'
doc000-resumer | t=resumer | secs=['1', '11'] | codes_in=['XE-385', 'PE-279'] | code_att=XE-385 | cit='(section 1)' | sf=1
   Q=Résume le document en une phrase courte avec le code du sceau.
   OUT='Le document évoque plusieurs récits ; le sceau de la maison Dorval porte le code XE-385. (section 1)'
doc000-extraire | t=extraire | secs=['1', '11'] | codes_in=['XE-385', 'PE-279'] | code_att=XE-385 | cit='(section 1)' | sf=1
   Q=Extrais le span exact qui donne le code du sceau de la maison Dorval.
   OUT='Le sceau de la maison Dorval porte le code XE-385.'
doc000-refuser | t=refuser | secs=['1', '11'] | codes_in=['XE-385', 'PE-279'] | code_att=None | cit='aucune' | sf=1
   Q=Quel est le code du sceau de la maison Ternan ?
   OUT='inconnu'
doc001-repondre | t=repondre | secs=['10', '12'] | codes_in=['MA-508', 'KC-554'] | code_att=MA-508 | cit='(section 10)' | sf=10
   Q=Quel est le code du sceau de la maison Brissac ?
   OUT='Le sceau de l
… [4723 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, re\nfor fn in ['work/r31-jeux-bornes/test.jsonl','work/r31-jeux-bornes/controles_negatifs.jsonl']:\n    rows=[json.loads(l) for l in open(fn)]\n    print('==',fn)\n    for t in sorted(set(r['tache'] for r in rows)):\n        ins=set(r['instru … [202 caractères tronqués]`

  ```
== work/r31-jeux-bornes/test.jsonl
extraire instructions uniques: 6
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Brissac. Recopie-le tel quel, sans le reformuler.
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Nerval. Recopie-le tel quel, sans le reformuler.
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Dorval. Recopie-le tel quel, sans le reformuler.
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Valmont. Recopie-le tel quel, sans le reformuler.
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Duviel. Recopie-le tel quel, sans le reformuler.
  INST: Extrais le span exact du document qui donne le code du sceau de la maison Xainval. Recopie-le tel quel, sans le reformuler.
refuser instructions uniques: 1
  INST: Réponds à la question en te fondant uniquement sur le document. Si l'information n'est pas dans le document, écris exactement « inconnu ».
repondre instructions uniques: 1
  INST: Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) 
… [1513 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du format de citation et des conventions de test

- **bash** `{"command": "grep -n 'citation\\|exact\\|score\\|formule' tools/r31_jeux_bornes.py | head -40; echo ---TEST---; grep -n 'def test\\|unittest\\|import ' tools/tests/test_r31_jeux_bornes.py | head -50; wc -l tools/tests/test_r31_jeux_bornes.py", "description": "Repérer conventions citation et tests"}`

  ```
53:# ce dictionnaire exact ; pour les tests sur corpus factice, `criteres_derives` applique
68:    "citation": {"presente_pour_tous": 144, "coherente_section_fait": 108},
93:        "citation": {"presente_pour_tous": 4 * n, "coherente_section_fait": 3 * n},
233:    citation_presente = 0
234:    citation_coherente = 0
246:        if e["citation"]:
247:            citation_presente += 1
249:            if e["citation"] == f"(section {d['section_fait']})" and (
252:                citation_coherente += 1
298:        "citation_presente": citation_presente,
299:        "citation_coherente_section_fait": citation_coherente,
368:        "citation": (
369:            citation_presente == criteres["citation"]["presente_pour_tous"]
370:            and citation_coherente == criteres["citation"]["coherente_section_fait"]
---TEST---
9:from __future__ import annotations
11:import hashlib
12:import json
13:import pathlib
14:import re
15:import subprocess
16:import sys
17:import tempfile
18:import unittest
25:import r31_jeux as r31  # noqa: E402
26:import r31_jeux_bornes as rb  # noqa: E402
45:class TestR31JeuxBornes(unittest.TestCase):
59:    def test_structure_budget_jetons_et_criteres(self) -> 
… [380 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open('work/r31-jeux-bornes/controles_negatifs.jsonl')]\nfor r in rows[:4]:\n    print(r['id'], r['controle_negatif'], '| Q:',r['question'],'| OUT:',r['sortie'],'| code_cible:',r['code_cible'])\n    print('  ENTREE:', r['entree … [763 caractères tronqués]`

  ```
doc000-neg-closed-book closed_book | Q: Quel est le code du sceau de la maison Dorval ? | OUT: inconnu | code_cible: XE-385
  ENTREE: Question : Quel est le code du sceau de la maison Dorval ?
doc000-neg-wrong-gist wrong_gist | Q: Quel est le code du sceau de la maison Dorval ? | OUT: inconnu | code_cible: XE-385
  ENTREE: Gist :\n\nSection 10. Je ne doute pas du succès Que doit avoir notre procès. Le sceau de la maison Brissac porte le code MA-508. Vite, allons, commençons l'affaire.\n\nSection 12. Bientôt le Lapin aperçut Alice qui furetait;
doc001-neg-closed-book closed_book | Q: Quel est le code du sceau de la maison Brissac ? | OUT: inconnu | code_cible: MA-508
  ENTREE: Question : Quel est le code du sceau de la maison Brissac ?
doc001-neg-wrong-gist wrong_gist | Q: Quel est le code du sceau de la maison Brissac ? | OUT: inconnu | code_cible: MA-508
  ENTREE: Gist :\n\nSection 8. Un jeune chien (qui lui parut énorme) la regardait avec de grands yeux ronds, et étendait légèrement la patte pour tâcher de la toucher. Le sceau de la maison Duviel porte le code XE-763. "Pauvre petit
closed_book 36 houses in question: 36 example: ['Dorval', 'Brissac', 'Duviel', 'Verneuil', 'Hervieu
… [298 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des gabarits de faits et sorties sur tout R31 borné

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, collections\nrows=[]\nfor sp in ['train','val','test']:\n    rows += [json.loads(l) for l in open(f'work/r31-jeux-bornes/{sp}.jsonl')]\n# fact sentences containing code\nsents=collections.Counter()\nfor r in rows:\n    for s in re.split(r'(?<=[.!?])\\ … [681 caractères tronqués]`

  ```
gist fact sentences patterns: 36
4 'Le sceau de la maison Verneuil porte le code <CODE>.'
4 'Le sceau de la maison Isorel porte le code <CODE>.'
4 'Le sceau de la maison Ternan porte le code <CODE>.'
4 'Le sceau de la maison Irviel porte le code <CODE>.'
4 'Le sceau de la maison Giraud porte le code <CODE>.'
4 'Le sceau de la maison Auvray porte le code <CODE>.'
4 'Le sceau de la maison Castel porte le code <CODE>.'
4 'Le sceau de la maison Herval porte le code <CODE>.'
4 'Le sceau de la maison Miravel porte le code <CODE>.'
4 'Le sceau de la maison Derval porte le code <CODE>.'
sorties patterns:
36 repondre 'Le sceau de la maison <X> porte le code <CODE>. (section N)'
36 resumer 'Le document évoque plusieurs récits ; le sceau de la maison <X> porte le code <CODE>. (section N)'
36 extraire 'Le sceau de la maison <X> porte le code <CODE>.'
36 refuser 'inconnu'
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re\nrows=[json.loads(l) for l in open('work/r31-jeux-bornes/test.jsonl')]\nfor r in rows[:6]:\n    print('====',r['id'])\n    print('ENTREE full (len %d):'%len(r['entree']))\n    print(r['entree'][:900])\nEOF", "description": "Voir la structure détaillée  … [13 caractères tronqués]`

  ```
==== doc000-repondre
ENTREE full (len 2265):
Gist :

Section 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.]

Notre barque glisse sur l'onde Que dorent de brûlants rayons; Sa marche lente et vagabonde Témoigne que des bras mignons, Pleins d'ardeur, mais encore novices, Tout fiers de ce nouveau travail, Mènent au gré de leurs caprices Les rames et le gouvernail.. Le sceau de la maison Dorval porte le code XE-385. Soudain trois cris se font entendre, Cris funestes à la langueur Dont je ne pouvais me défendre Par ce temps chaud, qui rend rêveur.

Section 11. Pauvre Alice! C'est tout ce qu'elle put faire, après s'
==== doc000-resumer
ENTREE full (len 2307):
Gist :

Section 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient d
… [4471 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des frontières entrée/question et sections

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re\nfor fn in ['test.jsonl','controles_negatifs.jsonl']:\n    rows=[json.loads(l) for l in open('work/r31-jeux-bornes/'+fn)]\n    print('==',fn)\n    for r in rows[:3]:\n        print(repr(r['entree'][-160:]))\n    print('has Gist:', sum('Gist :' in r['en … [301 caractères tronqués]`

  ```
== test.jsonl
'se mit à courir à toutes jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de la maison Dorval ?'
't dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Résume le document en une phrase courte en incluant le code du sceau de la maison Dorval.'
' disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Extrais le span exact du document qui donne le code du sceau de la maison Dorval.'
has Gist: 24 / 24
has Question : 24 / 24
headers: ['Section 1.', 'Section 10.', 'Section 11.', 'Section 12.', 'Section 7.', 'Section 8.', 'Section 9.']
== controles_negatifs.jsonl
'Question : Quel est le code du sceau de la maison Dorval ?'
'lle se mettait dans la tête de commander comme cela aux gens." Un billet égaré porte le code KC-554.\n\nQuestion : Quel est le code du sceau de la maison Dorval ?'
'Question : Quel est le code du sceau de la maison Brissac ?'
has Gist: 36 / 72
has Question : 72 / 72
headers: ['Section 1.', 'Section 10.', 'Section 11.', 'Section 12.', 'Section 2.', 'Section 3.', 'Section 4.', 'Section 5.', 'Section 6.', 'Section 7.', 'Section 8.', 'Section 9.']
  ```

- **bash** `{"command": "ls tools/tests | tail -20; echo ---; sed -n '1,50p' tools/tests/test_r31_jeux_bornes.py", "description": "Voir conventions d'import et de test"}`

  ```
test_pont_ocr_fr.py
test_porte_n2.py
test_produit_libre.py
test_produit.py
test_profils.py
test_proxy_v14.py
test_r31_jeux_bornes.py
test_r31_jeux.py
test_restitution.py
test_restitution_v2.py
test_restitution_v3.py
test_rsn_noyau.py
test_rsn_preuve.py
test_rsn.py
test_schema_produit.py
test_tagger_api.py
test_verificateur_cic.py
test_verificateur_cic_v2.py
test_verifier_performance_fix.py
trois_niveaux
---
"""Tests rapides (<10 s) de R31 étape 1b — jeux de restitution SFT bornés.

Couvre : même documents/splits et mêmes champs que R31, entrées bornées (gist + région
≤ budget), présence du gist/de la phrase du fait/de la citation, contrôles négatifs
closed_book et wrong_gist conservés, 0 partage / 0 fuite / 0 doublon, décompte des jetons,
critères pré-enregistrés, déterminisme, JSON strict et intégrité des livrables.
Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import r31_jeu
… [1010 caractères tronqués]
  ```

