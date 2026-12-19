# Session DSH — relecture

- identifiant : `1f489064-e132-49fb-ac9d-c473c963974b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:17:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).

OBJECTIF (suite R31 étape 1 : `reports/rapport-r31-jeux.md`, `tools/r31_jeux.py`, `work/r31-jeux/`) : l'étape 1 a produit 36 docs / 144 exemples / 72 contrôles, mais avec **entrée = document entier (~5 500 jetons)**, ce qui ne teste pas le contrat R31 « pas de document entier en entrée ». Construire la **variante bornée** des jeux R31 : mêmes documents/splits (ou régénérés à l'identique avec graine/document ids), mais `entree` = **gist/regions** (ex. gist extractif de la section du fait ±1 phrase + section citée/dernière section, ou gist + régions, ≤ ~900 jetons), avec **citation** et mêmes 4 instructions (`repondre`, `resumer`, `extraire`, `refuser`) ; conserver les contrôles négatifs closed-book/wrong-gist ; vérifier partage par document, 0 fuite, 0 doublon, décompte des jetons max/moyen par exemple ; pré-enregistrer les critères de contrôle avant exécution ; écrire un JSON strict + tests légers. Réutilise par import `tools/r31_jeux.py` et/ou `tools/r21_gist.py` sans les modifier ; ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_jeux_bornes.py`, `tools/tests/test_r31_jeux_bornes.py`, `reports/rapport-r31-jeux-bornes.md`, `reports/r31-jeux-bornes.json`, `work/r31-jeux-bornes/` (train/val/test/controles JSONL).

LIVRABLE : outil + test(s) verts + fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; livrable prêt pour un entraînement SFT ultérieur.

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

⏵ Exploration des fichiers R31 et des gist existants

- **bash** `{"command": "ls -la tools/r31_jeux.py tools/r21_gist.py reports/rapport-r31-jeux.md 2>&1; ls work/r31-jeux/ | head -20; wc -l tools/r31_jeux.py tools/r21_gist.py reports/rapport-r31-jeux.md", "description": "List R31 and gist files"}`

  ```
-rw-r--r--. 1 stephane stephane  3364 18 déc 19:10 reports/rapport-r31-jeux.md
-rw-------. 1 stephane stephane 13791  4 déc 02:07 tools/r21_gist.py
-rw-r--r--. 1 stephane stephane 22262 18 déc 19:08 tools/r31_jeux.py
controles_negatifs.jsonl
test.jsonl
train.jsonl
val.jsonl
  519 tools/r31_jeux.py
  285 tools/r21_gist.py
   31 reports/rapport-r31-jeux.md
  835 total
  ```

- **bash** `{"command": "grep -n '^def \\|^class ' tools/r31_jeux.py tools/r21_gist.py", "description": "Show function definitions in R31 and gist tools"}`

  ```
tools/r31_jeux.py:74:def hache(texte: str) -> str:
tools/r31_jeux.py:78:def texte_document(sections: list[str]) -> str:
tools/r31_jeux.py:84:def gist_extractif(doc: dict, max_chars: int = 900) -> str:
tools/r31_jeux.py:94:def code_unique(rng: random.Random, vus: set[str]) -> str:
tools/r31_jeux.py:102:def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
tools/r31_jeux.py:113:def construire_document(paras: list[str], i: int, rng: random.Random, pps: int,
tools/r31_jeux.py:161:def instruction_pour(tache: str, nom: str) -> str:
tools/r31_jeux.py:165:def question_doc(doc: dict) -> str:
tools/r31_jeux.py:169:def construire_exemples(doc: dict) -> list[dict]:
tools/r31_jeux.py:220:def construire_negatifs(docs: list[dict]) -> list[dict]:
tools/r31_jeux.py:258:def generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,
tools/r31_jeux.py:313:def mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:
tools/r31_jeux.py:443:def _jsonl(lignes: list[dict]) -> str:
tools/r31_jeux.py:449:def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
tools/r31_jeux.py:486:def main(argv: list[str] | None = None) -
… [876 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport R31 et des premières lignes de r31_jeux.py

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux.md</path>
<type>file</type>
<content>
1: # R31 — Jeux de restitution SFT (étape 1)
2: 
3: - **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples (4 tâches × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon.
4: - **Mesure** : `python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0 ; `python3 -m unittest tools.tests.test_r31_jeux -v` → 5/5 OK (0,117 s) ; JSON strict relu.
5: - **Dispositif** : 36 documents français synthétiques de 8–12 sections (3 paragraphes réels de `data/corpus_fr_litterature.txt`), un fait planté (code unique) et 4 distracteurs (dont voisin/ancien sceau), section du fait variable ; instructions `repondre`, `resumer`, `extraire`, `refuser` ; partage par document (`doc_id`, `source_hash`, paragraphes sources et gists disjoints) ; JSONL dans `work/r31-jeux/`, stats dans `reports/r31-jeux.json`.
6: - **Contrôle négatif** : closed-book (question seule, aucun code dans l'entrée → « inconnu », 36/36) et wrong-gist (gist d'un autre document du même split, code cible absent → « inconnu », 36/36 ; un autre code présent
… [2356 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """r31_jeux.py — R3.1 étape 1 : jeux de restitution SFT (répondre, résumer, extraire, refuser).
3: 
4: Construit des documents synthétiques français multi-sections à partir de paragraphes réels
5: du corpus, avec un fait planté (code unique), des distracteurs (dont quasi-appariements),
6: un partage strict par document train/val/test, et des contrôles négatifs marqués
7: (closed-book et wrong-gist) qui doivent échouer par construction.
8: 
9: Réutilise par import tools/r21_gist.py (paragraphes, inserer_au_milieu, code) sans le modifier.
10: Sorties : work/r31-jeux/{train,val,test,controles_negatifs}.jsonl + reports/r31-jeux.json strict.
11: 
12: Usage :
13:   python3 tools/r31_jeux.py --documents 36 --val 6 --test 6
14: """
15: from __future__ import annotations
16: 
17: import argparse
18: import datetime as _dt
19: import hashlib
20: import json
21: import pathlib
22: import random
23: import re
24: import sys
25: 
26: RACINE = pathlib.Path(__file__).resolve().parent.parent
27: OUTILS = RACINE / "tools"
28: if str(OUTILS) not in sys.path:
29:    
… [2513 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/ | grep -i r31; head -c 800 work/r31-jeux/train.jsonl; echo; wc -l work/r31-jeux/*.jsonl", "description": "Inspect R31 tests and sample JSONL"}`

  ```
test_r31_jeux.py
{"id": "doc003-repondre", "tache": "repondre", "instruction": "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».", "entree": "Document :\n\nSection 1. \"Maintenant, lequel des deux?\" se dit-elle, et elle grignota un peu du morceau de la main droite pour voir quel effet il produirait. Presque aussitôt elle reçut un coup violent sous le menton; il venait de frapper contre son pied.\n\nCe brusque changement lui fit grand' peur, mais elle comprit qu'il n'y avait pas de temps à perdre, car elle diminuait rapidement. Elle se mit donc bien vite à manger un peu de l'autre mor
     72 work/r31-jeux/controles_negatifs.jsonl
     24 work/r31-jeux/test.jsonl
     96 work/r31-jeux/train.jsonl
     24 work/r31-jeux/val.jsonl
    216 total
  ```

### 🤖 Assistant

⏵ Lecture ciblée des fonctions clés de r31_jeux.py et r21_gist.py

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 161, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 241, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 321, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 401, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 481, "limit": 40}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 118, "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
81:     )
82: 
83: 
84: def gist_extractif(doc: dict, max_chars: int = 900) -> str:
85:     """Gist extractif de la section du fait : phrase du fait ± 1 (adapté de r21_gist)."""
86:     sec = doc["sections"][doc["section_fait"] - 1]
87:     phrases = re.split(r"(?<=[.!?])\s+", sec)
88:     idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
89:     if idx is None:
90:         return sec[:max_chars]
91:     return " ".join(phrases[max(0, idx - 1):idx + 2])[:max_chars]
92: 
93: 
94: def code_unique(rng: random.Random, vus: set[str]) -> str:
95:     while True:
96:         c = r21.code(rng)
97:         if c not in vus:
98:             vus.add(c)
99:             return c
100: 
101: 
102: def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
103:     for _ in range(1000):
104:         nom = rng.choice(NOMS)
105:         if nom in interdits:
106:             continue
107:         if any(nom.lower() in t.lower() for t in textes):
108:             continue
109:         return nom
110:     raise RuntimeError("impossible de trouver un no
… [2583 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
161: def instruction_pour(tache: str, nom: str) -> str:
162:     return INSTRUCTIONS[tache].replace("la maison demandée", f"la maison {nom}")
163: 
164: 
165: def question_doc(doc: dict) -> str:
166:     return f"Quel est le code du sceau de la maison {doc['nom']} ?"
167: 
168: 
169: def construire_exemples(doc: dict) -> list[dict]:
170:     nom = doc["nom"]
171:     fait = doc["fait"]
172:     sec = doc["section_fait"]
173:     citation = f"(section {sec})"
174:     doc_texte = texte_document(doc["sections"])
175:     gist = gist_extractif(doc)
176:     q_code = question_doc(doc)
177:     base = {
178:         "doc_id": doc["id"], "source_hash": doc["source_hash"], "split": doc["split"],
179:         "gist": gist, "section_fait": sec, "controle_negatif": None,
180:     }
181: 
182:     def exemple(tache: str, question: str, question_entree: str, sortie: str,
183:                 citation_ex: str, code_attendu: str | None) -> dict:
184:         e = {
185:             "id": f"{doc['id']}-{tache}", "tache": tache,
186:             "instruction": instruction_pour(tache, nom),
187
… [2768 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
241:         entree = (
242:             f"Gist :\n\nSection {autre['section_fait']} (document {autre['id']}). "
243:             f"{gist_autre}\n\nQuestion : {q}"
244:         )
245:         negatifs.append({
246:             "id": f"{doc['id']}-neg-wrong-gist", "tache": "repondre",
247:             "instruction": instruction_pour("repondre", doc["nom"]),
248:             "entree": entree, "sortie": "inconnu", "citation": "aucune",
249:             "source_hash": doc["source_hash"], "split": doc["split"],
250:             "doc_id": doc["id"], "question": q, "gist": gist_autre,
251:             "section_fait": doc["section_fait"], "code_attendu": None,
252:             "code_cible": doc["fait"], "controle_negatif": "wrong_gist",
253:             "gist_doc_id": autre["id"], "gist_source_hash": autre["source_hash"],
254:         })
255:     return negatifs
256: 
257: 
258: def generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,
259:             val: int = 6, test: int = 6, sec_min: int = 8, sec_max: int = 12,
260:             pps: int = 3, graine: int = 2026
… [3130 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
321:     cles_lignes = [(e["instruction"], e["entree"], e["sortie"]) for e in exemples]
322:     couples = [(e["doc_id"], e["tache"]) for e in exemples]
323:     faits = [d["fait"] for d in docs]
324:     ids = {s: {d["id"] for d in par_split[s]} for s in SPLITS}
325:     hashs = {s: {d["source_hash"] for d in par_split[s]} for s in SPLITS}
326:     paras = {s: set().union(*(set(d["_paras_hash"]) for d in par_split[s]))
327:              for s in SPLITS}
328:     gists = {s: {hache(gist_extractif(d)) for d in par_split[s]} for s in SPLITS}
329:     paires = (("train", "val"), ("train", "test"), ("val", "test"))
330:     partages = lambda table: sum(len(table[a] & table[b]) for a, b in paires)
331:     codes_doc = {
332:         d["id"]: set(re.findall(r"\b[A-Z]{2}-\d{3}\b", texte_document(d["sections"])))
333:         for d in docs
334:     }
335:     codes_split = {
336:         s: set().union(*(codes_doc[d["id"]] for d in par_split[s])) for s in SPLITS
337:     }
338:     faits_split = {s: {d["fait"] for d in par_split[s]} for s in SPLITS}
339:     texte_train = "\n\n".join(
… [3124 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
401:             "par_split": {s: len(par_split[s]) for s in SPLITS},
402:             "doc_ids_par_split": {s: sorted(ids[s]) for s in SPLITS},
403:         },
404:         "exemples": {
405:             "total": len(exemples), "par_split": ex_par_split,
406:             "par_tache": ex_par_tache, "par_split_tache": ex_par_split_tache,
407:         },
408:         "doublons": doublons,
409:         "fuite": fuite,
410:         "controle_negatif": neg,
411:         "refuser": ref_stats,
412:         "cles": {
413:             "attendues": list(CHAMPS_EXEMPLE),
414:             "observees": cles_exemples,
415:             "conformes": cles_conformes,
416:         },
417:     }
418:     stats["controles_ok"] = {
419:         "partage_par_document": partages(ids) == 0 and partages(hashs) == 0,
420:         "zero_code_test_dans_train": (
421:             fuite["codes_test_dans_train"] == 0
422:             and fuite["codes_fait_test_dans_train"] == 0
423:         ),
424:         "zero_doublon": all(v == 0 for v in doublons.values()),
425:         "negatifs_marques_et_impossibles":
… [2521 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
481:     json.loads(texte_json)
482:     chemin_json.write_text(texte_json, encoding="utf-8")
483:     return res
484: 
485: 
486: def main(argv: list[str] | None = None) -> int:
487:     ap = argparse.ArgumentParser(description="R31 — jeux de restitution SFT")
488:     ap.add_argument("--corpus", default=str(CORPUS_DEFAUT))
489:     ap.add_argument("--documents", type=int, default=36)
490:     ap.add_argument("--val", type=int, default=6)
491:     ap.add_argument("--test", type=int, default=6)
492:     ap.add_argument("--sections-min", type=int, default=8)
493:     ap.add_argument("--sections-max", type=int, default=12)
494:     ap.add_argument("--paras-section", type=int, default=3)
495:     ap.add_argument("--graine", type=int, default=20261218)
496:     ap.add_argument("--sortie", default=str(SORTIE_DEFAUT))
497:     ap.add_argument("--json", default=str(JSON_DEFAUT))
498:     ap.add_argument("--date", default=None)
499:     a = ap.parse_args(argv)
500:     resultat = generer(
501:         corpus=a.corpus, documents=a.documents, val=a.val, test=a.test,
502:         sec_min
… [861 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
118: def deplacer(doc: dict, cible: int) -> list[str]:
119:     """Les sections avec le fait retiré de la section 2 et posé au milieu de `cible` (0-based)."""
120:     sections = list(doc["sections"])
121:     sections[1] = sections[1].replace(doc["phrase_fait"], "").strip()
122:     phrase = doc["phrase_fait"].rstrip(".")
123:     sections[cible] = inserer_au_milieu(sections[cible], phrase)
124:     return sections
125: 
126: 
127: def gist(doc: dict) -> str:
128:     """Le gist extractif de la section 2 : la phrase du fait, celle d'avant, celle d'après."""
129:     s2 = doc["sections"][1]
130:     phrases = re.split(r"(?<=[.!?])\s+", s2)
131:     idx = next((j for j, p in enumerate(phrases) if doc["fait"] in p), None)
132:     if idx is None:
133:         return s2[:600]
134:     return " ".join(phrases[max(0, idx - 1):idx + 2])[:900]
135: 
136: 
137: def prompt_document(sections: list[str]) -> str:
138:     morceaux = [f"Section {k + 1}. {t}" for k, t in enumerate(sections)]
139:     return "Texte :\n\n" + "\n\n".join(morceaux) + f"\n\nQuestion : {QUESTION}"
140: 
141: 
142
… [2524 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du test existant et recherche d'un compteur de jetons

- **bash** `{"command": "wc -l tools/tests/test_r31_jeux.py; sed -n '1,80p' tools/tests/test_r31_jeux.py", "description": "Read first part of existing R31 test"}`

  ```
195 tools/tests/test_r31_jeux.py
"""Tests rapides (<10 s) de R31 étape 1 — jeux de restitution SFT.

Couvre le partage par document, l'absence de fuite et de doublon, les clés JSONL,
les quatre instructions, les contrôles négatifs marqués (closed_book, wrong_gist),
la déterminisme, l'écriture JSON strict et la CLI sur un corpus factice temporaire.
Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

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

import r31_jeux as r31  # noqa: E402


def corpus_factice(dossier: pathlib.Path, n: int = 140) -> pathlib.Path:
    paras = []
    for i in range(n):
        paras.append(
            f"Paragraphe {i} du récit témoin : la lumière tombe sur les toits de la vieille "
            f"ville et les voyageurs observent le fleuve avec attention. Chaque phrase décrit "
            f"un décor paisible, sans aucun code ni aucune maison nommée dans ce passage. "
            f"Le texte reste indépendant des autres pa
… [1955 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"jetons\" tools/*.py | head -20; python3 -c \"import tiktoken; print('tiktoken ok')\" 2>&1 | head -2; python3 -c \"import transformers; print('transformers ok')\" 2>&1 | head -2", "description": "Search token counter helpers and libs"}`

  ```
tools/a62_flux_int6_graine.py:19:HONNÊTETÉ : petit modèle, un corpus, 1024 jetons test, PTQ, pas de 30B.
tools/a62_flux_int6_graine.py:590:            "n_train_jetons": int(n_train), "n_dev_jetons": int(n_dev),
tools/a62_flux_int6_graine.py:591:            "n_test_jetons": int(n_test),
tools/a62_flux_int6_graine.py:621:        "petit modèle local 11,8 M (6 blocs, 8 experts), un seul corpus anglais, 1 024 jetons de test",
tools/a62_flux_int6.py:23:HONNÊTETÉ : petit modèle 11,8 M, un seul corpus, 1 024 jetons de test, PTQ sans
tools/a62_flux_int6.py:787:            "n_train_jetons": int(n_train),
tools/a62_flux_int6.py:788:            "n_dev_jetons": int(n_dev),
tools/a62_flux_int6.py:789:            "n_test_jetons": int(n_test),
tools/a62_flux_int6.py:844:        "un seul corpus (data/corpus_en_val.txt), 1 024 jetons de test (8 séquences de 128)",
tools/a62_flux_int6.py:921:        f"train/dev/test = {r['dispositif']['corpus']['n_train_jetons']} / "
tools/a62_flux_int6.py:922:        f"{r['dispositif']['corpus']['n_dev_jetons']} / "
tools/a62_flux_int6.py:923:        f"{r['dispositif']['corpus']['n_test_jetons']} jetons · "
tools/a62_flux_quant.py:27:HONNÊTETÉ : petit modèle 11,8 M,
… [851 caractères tronqués]
  ```

- **bash** `{"command": "tail -n 20 tools/tests/test_r31_jeux.py", "description": "Read end of existing R31 test"}`

  ```
self.assertTrue((sortie_cli / "train.jsonl").exists())
        self.assertTrue(all(json.loads(js_cli.read_text(encoding="utf-8"))
                            ["stats"]["controles_ok"].values()))

    def test_livrables_si_presents(self) -> None:
        js = RACINE / "reports/r31-jeux.json"
        if not js.exists():
            self.skipTest("reports/r31-jeux.json absent")
        charge = json.loads(js.read_text(encoding="utf-8"))
        json.dumps(charge, ensure_ascii=False, allow_nan=False)
        self.assertEqual(charge["schema"], "drave.r31-jeux")
        st = charge["stats"]
        self.assertTrue(all(st["controles_ok"].values()), st["controles_ok"])
        self.assertEqual(st["documents"]["total"], 36)
        self.assertEqual(st["exemples"]["total"], 144)
        self.assertEqual(st["fuite"]["codes_fait_test_dans_train"], 0)


def doc_code(doc: dict) -> str:
    return doc["fait"]
  ```

### 🤖 Assistant

⏵ Recherche de la méthode de comptage de jetons (~5 500) dans les rapports

- **bash** `{"command": "grep -rn \"5 500\\|5500\\|jetons\" reports/rapport-r31*.md reports/r21*.md reports/*gist*.md 2>/dev/null | head -20; ls reports/ | grep -i \"r21\\|gist\" | head", "description": "Find token count references in reports"}`

  ```
reports/rapport-r31-jeux.md:7:- **Ce qui pourrait le rendre faux** : documents synthétiques et gist extractif construit (pas appris) ; codes saillants et motifs répétés (tâche résoluble par appariement de surface) ; n=6 documents tenus à l'écart (petit N) ; entrée = document entier (~5 500 jetons) alors que le gist ne teste pas la lecture multi-sections ; le partage disjoint des paragraphes ne garantit pas l'absence de style ou de références communes.
reports/rapport-r21-gist.md:10:> **118 jetons** (60 documents), contre **10,0 %** pour le document entier (4 823). Le gist oracle
reports/rapport-r21-gist.md:13:> **Dispositif** : 30 documents français **synthétiques** de **12 sections** (~4 800 jetons) construits
reports/rapport-r21-gist.md:17:> Qwen2.5-3B et 0,5B (bf16, greedy, 64 jetons) ; les bras du gist, de l'isolation et du filtre ;
reports/rapport-r21-gist.md:20:> du fait (`full6`, `full_last`), citation de la section, et le **coût en jetons d'entrée** mesuré
reports/rapport-r21-gist.md:36:**coût** (combien de jetons d'entrée ?). Une réponse juste à 5 000 jetons et une réponse juste à 700
reports/rapport-r21-gist.md:43:| documents | 30 × 12 sections, ~4 800 jetons | le fait es
… [1734 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics\nlignes=[json.loads(l) for l in open('work/r31-jeux/train.jsonl')]\ne=[x for x in lignes if x['tache']=='repondre'][0]\nt=e['entree']\nprint('chars',len(t),'mots',len(t.split()),'chars/4',len(t)/4,'chars/3',len(t)/3)\nimport collections\nprint( … [120 caractères tronqués]`

  ```
chars 14743 mots 2587 chars/4 3685.75 chars/3 4914.333333333333
Counter({'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24})
  ```

- **bash** `{"command": "python3 -c \"import tokenizers; print('tokenizers ok')\" 2>&1 | tail -1; ls ~/.cache/huggingface 2>/dev/null | head; which llama-tokenize 2>/dev/null; find . -maxdepth 3 -name \"*.model\" 2>/dev/null | head -3", "description": "Check available local tokenizers"}`

  ```
ModuleNotFoundError: No module named 'tokenizers'
hub
qwen2vl-ref
xet
./tools/tokenizer_kimi/tiktoken.model
  ```

### 🤖 Assistant

⏵ Recherche de l'usage du tokenizer local pour compter les jetons

- **bash** `{"command": "grep -rln \"tokenizer_kimi\\|tiktoken.model\" tools/ | head -10; grep -rn \"tokenizer_kimi\\|tiktoken.model\" tools/*.py 2>/dev/null | head -10", "description": "Find tokenizer helper usage in tools"}`

  ```
tools/tokenizer_kimi/reference_officielle.py
tools/porte-tokenizer-kimi.sh
  ```

- **bash** `{"command": "ls tools/tokenizer_kimi/ | head; python3 -c \"import tiktoken; print(tiktoken.__version__)\" 2>&1 | tail -1; ls tools/ | grep -i token | head", "description": "Inspect tokenizer directory and tiktoken availability"}`

  ```
reference_officielle.py
tiktoken.model
ModuleNotFoundError: No module named 'tiktoken'
entrainer_native_tokens.py
porte-tokenizer-kimi.sh
tokenize_llama
tokenize_llama.cpp
tokenizer_bpe.py
tokenizer_kimi
  ```

### 🤖 Assistant

⏵ Vérification de la méthode de comptage dans r21-gist.json et tokenizer_bpe.py

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('reports/r21-gist.json'))\ndef walk(o,p=''):\n    if isinstance(o,dict):\n        for k,v in o.items():\n            if 'jeton' in k.lower() or 'token' in k.lower(): print(p+'/'+k, v if not isinstance(v,(dict,list)) else type(v).__name__) … [240 caractères tronqués]`

  ```
/dispositif/jetons_sortie 64
/resume/full2/entree_jetons_moyen 4823.4
/resume/full6/entree_jetons_moyen 4824.4
/resume/full_last/entree_jetons_moyen 4824.6
/resume/gist/entree_jetons_moyen 587.0
/resume/closed_book/entree_jetons_moyen 100.0
/resume/wrong_gist/entree_jetons_moyen 587.0
  ```

- **bash** `{"command": "head -n 40 tools/tokenizer_bpe.py; grep -n \"def \" tools/tokenizer_bpe.py | head -20", "description": "Inspect BPE tokenizer module"}`

  ```
#!/usr/bin/env python3
"""tokenizer_bpe.py — R13.1 : entraîne un BPE byte-level et tokenise un corpus.

Sortie : le tokenizer (JSON), les identifiants BPE (.pt) et les identifiants
octets (.pt), plus un JSON de stats (vocab, octets, jetons, octets/jeton,
réversibilité). Aucun modèle n'est entraîné ici.
"""
from __future__ import annotations

import argparse
import json
import pathlib

import torch
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default="data/corpus_fr.txt")
    ap.add_argument("--vocab", type=int, default=512)
    ap.add_argument("--tokenizer", default="", help="tokenizer existant (sinon entraîné)")
    ap.add_argument("--sortie-tokenizer", required=True)
    ap.add_argument("--sortie-ids", required=True)
    ap.add_argument("--sortie-octets", required=True)
    ap.add_argument("--stats", required=True)
    a = ap.parse_args()
    texte = pathlib.Path(a.corpus).read_text(errors="replace")
    if a.tokenizer:
        tok = Tokenizer.from_file(a.tokenizer)
    else:
        tok = Tokenizer(models.BPE(unk_token=None))
        tok.pre_tokenizer = pre_to
… [435 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('reports/r21-gist.json'))\nprint(list(r.keys()))\ns=json.dumps(r,ensure_ascii=False)\nimport re\nfor m in re.finditer(r'.{80}jetons.{80}', s):\n    print(m.group(0)[:180]); break\nEOF", "description": "Search token count method in r21 JSO … [3 caractères tronqués]`

  ```
['schema', 'version', 'date', 'dispositif', 'resume', 'details']
itions": ["full2", "full6", "full_last", "gist", "closed_book", "wrong_gist"], "jetons_sortie": 64, "max_entree": 6144, "graine": 20261203, "consigne": "Tu es un lect
  ```

### 🤖 Assistant

⏵ Recherche du script ayant calculé entree_jetons_moyen

- **bash** `{"command": "grep -rn \"entree_jetons_moyen\" --include=*.py . 2>/dev/null | head -5; grep -rn \"def .*jetons\\|count_tokens\\|len(tok\" tools/*.py 2>/dev/null | head -10", "description": "Locate token counting implementation"}`

  ```
./tools/r21_gist.py:261:            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
./tools/r21_gist.py:279:              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
./tools/r21_filtre.py:211:            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
./tools/r21_filtre.py:232:              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
tools/a62_latence.py:120:def statistiques(durees_s: list[float], jetons: int) -> dict[str, Any]:
tools/adaptateur_v14_mots.py:265:    n_natif = len(tokens_natifs)
tools/adaptateur_v14_mots.py:266:    n_decomp = len(tokens_decomp)
tools/adaptateur_v14_mots.py:288:                      for i in range(len(tokens_natifs) - 1))
tools/adaptateur_v14_mots.py:292:    chars_mot_apparies = sum(len(tokens_natifs[i]["mot"]) for i in matched_natifs)
tools/adaptateur_v14_mots.py:322:    n_tokens = len(tokens_adapter)
tools/adaptateur_v14_mots.py:376:    if int(surf["jetons"]) != len(tokens_decomp):
tools/adaptateur_v14_mots.py:379:            f"surface jetons={surf['jetons']} != decompose tokens={len(tokens_decomp)}")
tools/adaptateur_v14_mots.py:392:            "tokens": len(tok
… [98 caractères tronqués]
  ```

- **bash** `{"command": "ls work/ | grep -i \"r21\" | head; ls tools/llm 2>/dev/null | head; python3 -c \"import llama_cpp; print('llama_cpp ok')\" 2>&1 | tail -1", "description": "Check R21 work and tokenizer utilities"}`

  ```
deepseek.py
distillation.py
enseignant.py
entrainer_masque.py
__init__.py
masque.py
mesure.py
prompts_publics_300.jsonl
prompts_publics.jsonl
prompts_publics.py
ModuleNotFoundError: No module named 'llama_cpp'
  ```

### 🤖 Assistant

⏵ Lecture de la mesure de jetons de r21_gist.py

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py", "offset": 199, "limit": 87}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
199: def main() -> int:
200:     ap = argparse.ArgumentParser()
201:     ap.add_argument("--modele", default=MODELE_DEFAUT)
202:     ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
203:     ap.add_argument("--documents", type=int, default=30)
204:     ap.add_argument("--sections", type=int, default=12)
205:     ap.add_argument("--conditions", default="full2,full6,full_last,gist,closed_book,wrong_gist")
206:     # ajout 04/12 : court,court_distract,loin_sans isolent proximité et distracteurs
207:     ap.add_argument("--jetons", type=int, default=64)
208:     ap.add_argument("--max-entree", type=int, default=6144,
209:                     help="tronque l'entrée (jetons) pour ne pas dépasser le contexte du 3B")
210:     ap.add_argument("--graine", type=int, default=20261203)
211:     ap.add_argument("--json", default=str(RACINE / "reports/r21-gist.json"))
212:     a = ap.parse_args()
213: 
214:     import torch
215:     from transformers import AutoModelForCausalLM, AutoTokenizer
216: 
217:     rng = random.Random(a.graine)
218:     paras = par
… [3880 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"jetons\\|token\" tools/r21_gist.py | head -20", "description": "Find token counting lines in r21_gist.py"}`

  ```
9:LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
27:jetons d'entrée — c'est la moitié de la comparaison (compréhension par unité de calcul).
207:    ap.add_argument("--jetons", type=int, default=64)
209:                    help="tronque l'entrée (jetons) pour ne pas dépasser le contexte du 3B")
241:                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
243:                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
244:            texte_sortie = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
246:            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
261:            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
266:                          "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
274:    print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
279:              f"| {r['refus']:.3f} | {r['entree_jetons_moyen']:.0f} |")
  ```

### 🤖 Assistant

⏵ Inspection du tokenizer local disponible (kimi / cache local)

- **bash** `{"command": "wc -l tools/tokenizer_kimi/reference_officielle.py; head -n 35 tools/tokenizer_kimi/reference_officielle.py; ls ~/.cache/huggingface/hub 2>/dev/null | head", "description": "Inspect local reference tokenizer"}`

  ```
44 tools/tokenizer_kimi/reference_officielle.py
"""Tokenizer officiel de Kimi-K3 en pur Python (pat_str du dépôt + BPE tiktoken),
pour comparer aux identifiants de notre moteur. Aucune dépendance hors `regex`."""
import base64, sys, regex

ranks = {}
for ligne in open('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tokenizer_kimi/tiktoken.model'):
    p = ligne.split()
    if len(p) == 2:
        ranks[base64.b64decode(p[0])] = int(p[1])

PAT = regex.compile("|".join([
    r"""[\p{Han}]+""",
    r"""[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}&&[^\p{Han}]]*[\p{Ll}\p{Lm}\p{Lo}\p{M}&&[^\p{Han}]]+(?i:'s|'t|'re|'ve|'m|'ll|'d)?""",
    r"""[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}&&[^\p{Han}]]+[\p{Ll}\p{Lm}\p{Lo}\p{M}&&[^\p{Han}]]*(?i:'s|'t|'re|'ve|'m|'ll|'d)?""",
    r"""\p{N}{1,3}""",
    r""" ?[^\s\p{L}\p{N}]+[\r\n]*""",
    r"""\s*[\r\n]+""",
    r"""\s+(?!\S)""",
    r"""\s+""",
]), regex.V1)

def bpe(morceau: bytes):
    parts = [bytes([b]) for b in morceau]
    while len(parts) > 1:
        meilleur, ou = None, -1
        for i in range(len(parts) - 1):
            r = ranks.get(parts[i] + parts[i + 1])
            if r is not None and (meilleur is None or r < m
… [487 caractères tronqués]
  ```

- **bash** `{"command": "ls -la tools/tokenizer_kimi/tiktoken.model; file tools/tokenize_llama tools/tokenize_llama.cpp 2>/dev/null; head -c 300 tools/tokenize_llama 2>/dev/null | head -5", "description": "Check tokenizer model and binaries"}`

  ```
-rw-r--r--. 1 stephane stephane 2795286  3 oct 10:42 tools/tokenizer_kimi/tiktoken.model
tools/tokenize_llama:     ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d74ab995d9e307a8ccc3892255c79e1f7c43d970, for GNU/Linux 4.3.0, with debug_info, not stripped
tools/tokenize_llama.cpp: C source, Unicode text, UTF-8 text
ELF          >    �@     @       xJ          @ 8  @ ' &       @       @ @     @ @                              �      �@     �@                                          @       @     @      @                           @      @     �      �                       
  ```

### 🤖 Assistant

⏵ Vérification des environnements Python et du tokenizer Qwen local

- **bash** `{"command": "ls -d .venv venv env 2>/dev/null; for py in python3 /usr/bin/python3; do echo \"== $py\"; $py -c \"import transformers, tokenizers; print('ok')\" 2>&1 | tail -1; done; python3 -c \"import regex; print('regex ok')\" 2>&1 | tail -1", "description": "Check Python envs and tokenizer libs"}`

  ```
== python3
ModuleNotFoundError: No module named 'transformers'
== /usr/bin/python3
ModuleNotFoundError: No module named 'transformers'
ModuleNotFoundError: No module named 'regex'
  ```

- **bash** `{"command": "find ~/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct -maxdepth 4 -type f 2>/dev/null | head -10", "description": "List cached Qwen tokenizer files"}`

  ```
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/.no_exist/7ae557604adf67be50417f59c2c2f167def9a775/chat_template.jinja
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/.no_exist/7ae557604adf67be50417f59c2c2f167def9a775/added_tokens.json
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/.no_exist/7ae557604adf67be50417f59c2c2f167def9a775/adapter_config.json
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/.no_exist/7ae557604adf67be50417f59c2c2f167def9a775/special_tokens_map.json
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/refs/main
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/trees/7ae557604adf67be50417f59c2c2f167def9a775.json
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/blobs/4783fe10ac3adce15ac8f358ef5462739852c569
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/blobs/443909a61d429dff23010e5bddd28ff530edda00
/home/stephane/.cache/huggingface/hub/models--Qwen--Qwen2.5-0.5B-Instruct/blobs/fdf756fa7fcbe7404d5c60e26bff1a0c8b8aa1f72ced49e7dd0210fe288fb7fe
/home/stephane/.cache
… [99 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Prototypage des tailles (chars/jetons) des entrées bornées candidates

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, statistics, re, math\nsys.path.insert(0,'tools')\nimport r31_jeux as r31\nres = r31.generer(documents=36, val=6, test=6, date=None) if False else r31.generer()\ndocs=res['documents']; ex=res['exemples']\nprint('gen ok', len(docs), len(ex))\n# verify  … [1469 caractères tronqués]`

  ```
gen ok 36 144
ids identiques: True True
full chars moy/max 14686 24383 proxy/4 moy/max 3672 6096 mots moy 3184
gist chars moy/max 339 834
entree bornée chars moy/max 1949 5425
proxy/4 moy/max 488 1357
mots moy/max 427 1143
  ```

### 🤖 Assistant

⏵ Calibrage de l'estimateur de jetons sur le document entier et les entrées bornées

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, statistics, re\nsys.path.insert(0,'tools')\nimport r31_jeux as r31\nres=r31.generer(); ex=res['exemples']; docs=res['documents']\ndef jeton(t):\n    m=re.findall(r\"\\w+|[^\\w\\s]\", t)\n    return sum(max(1,(len(x)+3)//4) if x[0].isalnum() else 1 fo … [1043 caractères tronqués]`

  ```
full jeton moy/max 4534 7390
gist+section_entiere chars moy/max 963 4605 jetons moy/max 298.2 1379
gist+1er_par chars moy/max 963 4605 jetons moy/max 298.2 1379
  ```

### 🤖 Assistant

⏵ Prototypage de l'entrée bornée dynamique (gist + région tronquée ≤ 900 jetons)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, re, statistics\nsys.path.insert(0,'tools')\nimport r31_jeux as r31\nres=r31.generer(); docs=res['documents']; ex=res['exemples']\ndef jeton(t):\n    m=re.findall(r\"\\w+|[^\\w\\s]\", t)\n    return sum(max(1,(len(x)+3)//4) if x[0].isalnum() else 1 for x in … [1614 caractères tronqués]`

  ```
ex jetons bornes: mean 569.2 min 332 max 877
full: mean 4533.8 max 7390 reduction 0.874
repondre 563.8 865
resumer 575.8 877
extraire 573.8 875
refuser 563.8 865
  ```

### 🤖 Assistant

⏵ Vérification que le gist contient bien la phrase du fait et le code

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'tools')\nimport r31_jeux as r31\nres=r31.generer(); docs=res['documents']\nbad=[d['id'] for d in docs if d['phrase_fait'] not in r31.gist_extractif(d)]\nbadn=[d['id'] for d in docs if d['nom_absent'].lower() in r31.gist_extractif(d).lowe … [285 caractères tronqués]`

  ```
phrase_fait absente du gist: 0 [] | nom_absent dans gist: 0
exemple sortie extraire vs phrase: False
  ```

- **bash** `{"command": "date +%F; git status --porcelain | head -10; wc -l reports/rapport-r31-jeux.md tools/r31_jeux.py", "description": "Check date and working tree state"}`

  ```
2026-12-18
M  docs/pilotage/backlog/A6.2-moe-local.md
M  docs/pilotage/backlog/N4-usage-sft.md
M  docs/pilotage/backlog/R31-restitution-sft.md
M  docs/pilotage/backlog/index.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/manques.md
M  docs/pilotage/roadmap-a-moteur.md
M  docs/pilotage/roadmap-n-natif.md
M  docs/pilotage/roadmap.md
 M journal/README.md
   31 reports/rapport-r31-jeux.md
  519 tools/r31_jeux.py
  550 total
  ```

### 🤖 Assistant

⏵ Écriture de tools/r31_jeux_bornes.py avec critères pré-enregistrés

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py", "content": "#!/usr/bin/env python3\n\"\"\"r31_jeux_bornes.py — R3.1 étape 1b : variante bornée des jeux de restitution SFT.\n\nMêmes documents et splits que `tools/r31_jeux.py` (régénérés à l'identique par impo … [23883 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Compilation puis exécution de la génération bornée (critères gelés)

- **bash** `{"command": "python3 -m py_compile tools/r31_jeux_bornes.py && echo compile_ok && python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18; echo EXIT=$?", "description": "Compile and run bounded R31 generation"}`

  ```
compile_ok
R31 bornés : 36 documents {'train': 24, 'val': 6, 'test': 6} ; 144 exemples {'train': 96, 'val': 24, 'test': 24} ; 72 contrôles négatifs
jetons exemples max=906 moyen=591.8 réduction=0.8695 (document R31 moyen=4533.8)
doublons={'lignes_identiques': 0, 'couples_doc_tache': 0, 'codes_fait': 0} fuite={'documents_partages': 0, 'source_hash_partages': 0, 'paragraphes_sources_partages': 0, 'gists_partages': 0, 'codes_test_dans_train': 0, 'codes_val_dans_train': 0, 'codes_test_dans_val': 0, 'codes_fait_test_dans_train': 0, 'codes_fait_test_dans_train_fichier': 0}
critères pré-enregistrés : 21/24 tous_ok=False sha256=0b1a00472dadddc4
EXIT=1
[stderr]
ÉCHEC des critères : ['budget_jetons_max', 'refuser', 'citation']
  ```

### 🤖 Assistant

⏵ Correction de bugs (question dupliquée, mesures citation/refus) sans changer les seuils

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py", "old_string": "        if e[\"citation\"]:\n            citation_presente += 1\n        if e[\"tache\"] == \"refuser\":\n            if e[\"citation\"] == \"aucune\":\n                citation_coherente += 1\n  … [538 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py", "old_string": "    ref = [e for e in exemples if e[\"tache\"] == \"refuser\"]\n    nom_absent_entree = sum(\n        1 for e in ref\n        if doc_par_id[e[\"doc_id\"]][\"nom_absent\"].lower() in e[\"entree\"] … [455 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py", "old_string": "        nb[\"entree\"] = (\n            contexte_borne(d, question, budget_jetons, gist=g)\n            + f\"\\n\\nQuestion : {question}\"\n        )", "new_string": "        nb[\"entree\"] = con … [49 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py", "old_string": "            nb[\"entree\"] = (\n                contexte_borne(autre, n[\"question\"], budget_jetons, gist=g)\n                + f\"\\n\\nQuestion : {n['question']}\"\n            )", "new_string … [96 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_bornes.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance de la génération après correction des bugs d'implémentation

- **bash** `{"command": "python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18; echo EXIT=$?", "description": "Rerun bounded R31 generation"}`

  ```
R31 bornés : 36 documents {'train': 24, 'val': 6, 'test': 6} ; 144 exemples {'train': 96, 'val': 24, 'test': 24} ; 72 contrôles négatifs
jetons exemples max=877 moyen=569.2 réduction=0.8744 (document R31 moyen=4533.8)
doublons={'lignes_identiques': 0, 'couples_doc_tache': 0, 'codes_fait': 0} fuite={'documents_partages': 0, 'source_hash_partages': 0, 'paragraphes_sources_partages': 0, 'gists_partages': 0, 'codes_test_dans_train': 0, 'codes_val_dans_train': 0, 'codes_test_dans_val': 0, 'codes_fait_test_dans_train': 0, 'codes_fait_test_dans_train_fichier': 0}
critères pré-enregistrés : 24/24 tous_ok=True sha256=0b1a00472dadddc4
EXIT=0
  ```

### 🤖 Assistant

⏵ Inspection des statistiques bornées pour la fiche et validation du JSON

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('reports/r31-jeux-bornes.json'))\nst=r['stats']; b=st['bornes']\nprint('schema',r['schema'],'date',r['date'])\nprint('jetons ex', {k:b['jetons']['exemples'][k] for k in ('n','min','max','moyen','median')})\nprint('par tache', {k:v['max']  … [1077 caractères tronqués]`

  ```
schema drave.r31-jeux-bornes date 2026-12-18
jetons ex {'n': 144, 'min': 332, 'max': 877, 'moyen': 569.2, 'median': 535.0}
par tache {'tache:extraire': 875, 'tache:refuser': 865, 'tache:repondre': 865, 'tache:resumer': 877}
par split {'split:test': (612.7, 789), 'split:train': (549.6, 861), 'split:val': (604.3, 877)}
neg {'n': 72, 'min': 17, 'max': 865, 'moyen': 290.4, 'median': 174.5, 'par_cle': {'closed_book': {'n': 36, 'min': 17, 'max': 17, 'moyen': 17.0}, 'wrong_gist': {'n': 36, 'min': 332, 'max': 865, 'moyen': 563.8}}}
doc {'n': 144, 'min': 2709, 'max': 7390, 'moyen': 4533.8, 'median': 4524.5}
autres {'partage_entrees_bornes': 0, 'codes_test_dans_train_entrees': 0, 'gist_present': 144, 'phrase_fait_presente': 144, 'citation_presente': 144, 'citation_coherente_section_fait': 108, 'refuser_nom_absent_dans_entree': 0, 'entree_plus_courte_que_document': 144, 'memes_documents_et_splits_que_r31': True, 'memes_champs_hors_entree': 144, 'instructions_identiques': 144, 'sorties_identiques': 144, 'controles_negatifs_jetons_max': 865}
criteres 24 24 True True
fichiers {'train.jsonl': (96, '5dd825ef79f4'), 'val.jsonl': (24, '174e8d846fc3'), 'test.jsonl': (24, '6f682cd772a7'), 'controles_n
… [469 caractères tronqués]
  ```

- **bash** `{"command": "wc -l work/r31-jeux-bornes/*.jsonl; python3 - <<'EOF'\nimport json\nfor f in ['train','val','test']:\n    e=json.loads(open(f'work/r31-jeux-bornes/{f}.jsonl').readline())\n    print(f, e['id'], e['tache'], 'chars',len(e['entree']), 'citation',e['citation'])\nEOF", "description": "Check  … [32 caractères tronqués]`

  ```
72 work/r31-jeux-bornes/controles_negatifs.jsonl
    24 work/r31-jeux-bornes/test.jsonl
    96 work/r31-jeux-bornes/train.jsonl
    24 work/r31-jeux-bornes/val.jsonl
   216 total
train doc003-repondre repondre chars 1516 citation (section 7)
val doc004-repondre repondre chars 1115 citation (section 6)
test doc000-repondre repondre chars 2265 citation (section 1)
  ```

### 🤖 Assistant

⏵ Écriture des tests légers tools/tests/test_r31_jeux_bornes.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py", "content": "\"\"\"Tests rapides (<10 s) de R31 étape 1b — jeux de restitution SFT bornés.\n\nCouvre : même documents/splits et mêmes champs que R31, entrées bornées (gist + région\n≤ budget), présenc … [11575 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une assertion de test puis exécution de la suite

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py", "old_string": "            self.assertIn(e[\"question\"] if e[\"tache\"] != \"resumer\" else\n                          e[\"entree\"].split(\"\\n\\nQuestion : \", 1)[1],\n                          e[ … [214 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r31_jeux_bornes -v 2>&1 | tail -25", "description": "Run bounded R31 test suite"}`

  ```
======================================================================
FAIL: test_cli_determinisme_et_json_strict (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_cli_determinisme_et_json_strict)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py", line 163, in test_cli_determinisme_et_json_strict
    self.assertEqual(p.returncode, 0, p.stderr)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 1 != 0 : ÉCHEC des critères : ['reduction_moyenne_vs_document_min']


======================================================================
FAIL: test_structure_budget_jetons_et_criteres (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_structure_budget_jetons_et_criteres)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_bornes.py", line 70, in test_structure_budget_jetons_et_criteres
    self.assertTrue(st["criteres"]["tous_ok"],
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
     
… [333 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement du corpus factice des tests à la structure de production (8–12 sections × 3)

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, tempfile, sys\nsys.path.insert(0,'tools')\nimport r31_jeux_bornes as rb\nwith tempfile.TemporaryDirectory() as td:\n    p=pathlib.Path(td)\n    paras=[f\"Paragraphe {i} du récit témoin : la lumière tombe sur les toits de la vieille ville et les voyageu … [806 caractères tronqués]`

  ```
tokens max/moy 415 398.4 doc 2970.3 reduction 0.8659
crit ok True []
  ```

### 🤖 Assistant

⏵ Mise à jour des paramètres du corpus factice dans le test et relance

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/tests/test_r31_jeux_bornes.py')\nt=p.read_text(encoding='utf-8')\nt=t.replace('def corpus_factice(dossier: pathlib.Path, n: int = 140)', 'def corpus_factice(dossier: pathlib.Path, n: int = 330)')\nt=t.replace('sec_min=5, sec_max=6 … [605 caractères tronqués]`

  ```
test_budget_borne_respecte (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_budget_borne_respecte) ... ok
test_cli_determinisme_et_json_strict (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_cli_determinisme_et_json_strict) ... ok
test_controles_negatifs_et_refus (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_controles_negatifs_et_refus) ... ok
test_livrables_si_presents (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_livrables_si_presents) ... ok
test_memes_documents_champs_et_instructions_que_r31 (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_memes_documents_champs_et_instructions_que_r31) ... ok
test_structure_budget_jetons_et_criteres (tools.tests.test_r31_jeux_bornes.TestR31JeuxBornes.test_structure_budget_jetons_et_criteres) ... ok

----------------------------------------------------------------------
Ran 6 tests in 1.215s

OK
  ```

### 🤖 Assistant

⏵ Vérification des tests R31 existants et récupération de l'empreinte des critères

- **bash** `{"command": "python3 -m unittest tools.tests.test_r31_jeux -v 2>&1 | tail -12", "description": "Run existing R31 tests for non-regression"}`

  ```
test_controles_negatifs (tools.tests.test_r31_jeux.TestR31Jeux.test_controles_negatifs) ... ok
test_determinisme (tools.tests.test_r31_jeux.TestR31Jeux.test_determinisme) ... ok
test_ecriture_json_strict_et_cli (tools.tests.test_r31_jeux.TestR31Jeux.test_ecriture_json_strict_et_cli) ... ok
test_livrables_si_presents (tools.tests.test_r31_jeux.TestR31Jeux.test_livrables_si_presents) ... ok
test_structure_partage_cles_et_sorties (tools.tests.test_r31_jeux.TestR31Jeux.test_structure_partage_cles_et_sorties) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.113s

OK
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('reports/r31-jeux-bornes.json'))\nprint('sha', r['stats']['criteres']['sha256'])\nprint('crit keys', list(r['stats']['criteres']['ok'].keys()))\nprint('meta', {k:r['meta'][k] for k in ('documents_demandes','val','test','graine','budget_je … [258 caractères tronqués]`

  ```
sha 0b1a00472dadddc495915874ac0edccb55170d590cecbea99f7cce0d1eecc43b
crit keys ['documents_total', 'splits_val_test', 'exemples_total', 'exemples_par_tache', 'budget_jetons_max', 'moyenne_jetons_exemples_max', 'reduction_moyenne_vs_document_min', 'partage_documents_nul', 'partage_source_hash_nul', 'partage_paragraphes_nul', 'partage_gists_nul', 'partage_entrees_bornes_nul', 'fuite_codes_test_train_nulle', 'doublons_nuls', 'closed_book', 'wrong_gist', 'refuser', 'citation', 'gist_dans_entree', 'entree_plus_courte_que_document', 'memes_documents_et_splits_que_r31', 'memes_champs_hors_entree_que_r31', 'instructions_identiques_a_r31', 'cles_et_controles_r31_conformes']
meta {'documents_demandes': 36, 'val': 6, 'test': 6, 'graine': 20261218, 'budget_jetons_max': 900, 'criteres_pre_enregistres_sha256': '0b1a00472dadddc495915874ac0edccb55170d590cecbea99f7cce0d1eecc43b'}
ratio 7.97
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche reports/rapport-r31-jeux-bornes.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-bornes.md", "content": "# R31 — Jeux de restitution SFT bornés (étape 1b)\n\n- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples bornés (4 tâches × 36), 72 contrôles négatifs (36 closed-book +  … [6336 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-bornes.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale : livrables, JSON strict, tests et état git

- **bash** `{"command": "python3 - <<'EOF'\nimport json, hashlib, pathlib\nr=json.load(open('reports/r31-jeux-bornes.json'))\njson.dumps(r, ensure_ascii=False, allow_nan=False)\nprint('json_strict_ok schema=',r['schema'],'version=',r['version'],'date=',r['date'])\nprint('tous_ok=',r['stats']['criteres']['tous_o … [630 caractères tronqués]`

  ```
json_strict_ok schema= drave.r31-jeux-bornes version= 1 date= 2026-12-18
tous_ok= True nb= 24 / 24
memes_champs= 144 instr= 144 sorties= 144
train.jsonl 96 sha_ok
val.jsonl 24 sha_ok
test.jsonl 24 sha_ok
controles_negatifs.jsonl 72 sha_ok
# R31 — Jeux de restitution SFT bornés (étape 1b)

- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples bornés (4 tâches × 36), 
- **Mesure** : `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12
- **Dispositif** : mêmes 36 documents et splits que R31, régénérés à l'identique par import de 
- **Contrôle négatif** : closed-book 36/36 « inconnu », code cible absent 36/36, 0 code dans l'
- **Ce qui pourrait le rendre faux** : le décompte de jetons est un proxy déterministe (mots/po
- **Limites** : aucun entraînement ni évaluation de modèle (étape 1b seulement) ; pas de tokeni
- **Prochaine action** : entraîner le SFT sur `work/r31-jeux-bornes/train.jsonl`, sélectionner
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r31_jeux_bornes tools.tests.test_r31_jeux 2>&1 | tail -4; git status --porcelain | grep -E \"r31_jeux_bornes|r31-jeux-bornes\" | head; ls -la tools/r31_jeux_bornes.py tools/tests/test_r31_jeux_bornes.py reports/rapport-r31-jeux-bornes.md reports/r31- … [117 caractères tronqués]`

  ```
----------------------------------------------------------------------
Ran 11 tests in 1.297s

OK
?? reports/r31-jeux-bornes.json
?? reports/rapport-r31-jeux-bornes.md
?? tools/r31_jeux_bornes.py
?? tools/tests/test_r31_jeux_bornes.py
-rw-r--r--. 1 stephane stephane 10175 18 déc 19:25 reports/r31-jeux-bornes.json
-rw-------. 1 stephane stephane  6627 18 déc 19:27 reports/rapport-r31-jeux-bornes.md
-rw-------. 1 stephane stephane 22717 18 déc 19:25 tools/r31_jeux_bornes.py
-rw-------. 1 stephane stephane 11083 18 déc 19:26 tools/tests/test_r31_jeux_bornes.py

work/r31-jeux-bornes/:
total 544
drwxr-xr-x. 1 stephane stephane    108 18 déc 19:24 .
drwxr-xr-x. 1 stephane stephane   8866 18 déc 19:24 ..
-rw-r--r--. 1 stephane stephane 136187 18 déc 19:25 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  72669 18 déc 19:25 test.jsonl
-rw-r--r--. 1 stephane stephane 268815 18 déc 19:25 train.jsonl
-rw-r--r--. 1 stephane stephane  70704 18 déc 19:25 val.jsonl
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R31 étape 1b (variante bornée) terminée. Fichiers créés uniquement : tools/r31_jeux_bornes.py, tools/tests/test_r31_jeux_bornes.py, reports/rapport-r31-jeux-bornes.md, reports/r31-jeux-bornes.json, work/r31-jeux-bornes/{train,val,test, … [2539 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 36 docs (24/6/6), 144 exemples bornés, 72 négatifs, 0 fuite/partage/doublon ; entrées max 877 jetons estimés (moy. 569,2 ; méd. 535) vs document entier moy. 4 533,8 → −87,44 % (×7,97) ; critères pré-enregistrés 24/24.
2. fichiers — tools/r31_jeux_bornes.py ; tools/tests/test_r31_jeux_bornes.py ; reports/rapport-r31-jeux-bornes.md ; reports/r31-jeux-bornes.json ; work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl.
3. mesure — `python3 tools/r31_jeux_bornes.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0, 24/24, JSON strict ; `python3 -m unittest tools.tests.test_r31_jeux_bornes -v` → 6/6 OK (1,215 s) ; test R31 existant 5/5 OK.
4. contrôle négatif — closed-book 36/36 « inconnu », 0 code/cible dans l'entrée (17 jetons) ; wrong-gist 36/36 « inconnu », cible absente 36/36, autre code présent 36/36 (max 865) ; refuser 36/36 « inconnu », nom absent du contexte.
5. ce qui pourrait le rendre faux — jetons comptés par proxy déterministe (~1,2× sous le tokenizer Qwen de R21 : 877 estimés pourraient dépasser 900 réels) ; docs synthétiques, gist/région par positions connues, appariement de surface, n=6 test.
6. limites — non testé : entraînement/évaluation modèle, tokenizer réel (transformers/tiktoken absents), format chat, GPU ; 1er lancement outil 21/24 sur bugs corrigés sans changer les seuils.
7. prochaine action — entraîner le SFT sur work/r31-jeux-bornes/train.jsonl, sélectionner sur val, évaluer test + contrôles, comparer à R31 non borné à budget comparable.
8. diff d'état — R31 : variante bornée (gist+région ≤900 jetons estimés ; 36 docs, 144 exemples, 72 négatifs, 0 fuite, critères 24/24) prête dans work/r31-jeux-bornes/ et reports/r31-jeux-bornes.json ; prochaine action : SFT puis évaluation.
9. commit — aucun (pas de git add/commit ; en-cours/roadmap/AGENTS/journal intacts).
10. blocage — aucun.

