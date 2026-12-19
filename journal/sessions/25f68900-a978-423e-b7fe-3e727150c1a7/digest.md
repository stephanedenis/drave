# Session DSH — relecture

- identifiant : `25f68900-a978-423e-b7fe-3e727150c1a7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 20:05:46
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : écris d'abord le script en ≤ 80 lignes par bloc, exécute tôt ; ne lis aucun fichier > 60 lignes d'un coup ; pas de gros JSON, pas de lecture de `tools/r31_jeux.py` en entier. CPU uniquement.

OBJECTIF (reprise strictement bornée d'une tâche échouée) : le baseline classique `tools/r31_baseline.py` obtient **24/24** sur `work/r31-jeux-bornes/test.jsonl` (gabarit de surface). Créer une **variante difficile** des jeux bornés, sans refaire tout le générateur : écris `tools/r31_jeux_difficiles.py` qui lit les JSONL existants `work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl` (chacun ≤ 36 lignes ; lis-les en streaming ligne par ligne) et fabrique `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` en transformant les entrées/questions pour casser l'appariement de surface : paraphrase de question (sans nommer la maison quand c'est possible), question avec pronom (« Quel est le code de l'objet désigné par « elle » ? ») ou numéro de section, ajout d'un second code/distracteur dans le contexte borné, formats de code variés si simple, en conservant la réponse/citation attendues et le partage par document (aucune fuite train/test, 0 doublon) ; puis exécute le baseline existant (`python3 tools/r31_baseline.py` si ses options le permettent, sinon un petit script qui importe ses fonctions ou un appel avec chemins paramétrés — inspecte `grep -n 'add_argument\\|def '` seulement ; ne modifie pas `r31_baseline.py`) sur `work/r31-jeux-difficiles/test.jsonl` et ses contrôles pour montrer que le score **baisse sous 24/24** (ou dis honnêtement s'il reste 24/24 et pourquoi). Pré-enregistre la transformation dans `work/r31-jeux-difficiles/preregistrement.md` avant de l'appliquer ; JSON strict + test léger + fiche. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_jeux_difficiles.py`, `tools/tests/test_r31_jeux_difficiles.py`, `reports/rapport-r31-jeux-difficiles.md`, `reports/r31-jeux-difficiles.json`, `work/r31-jeux-difficiles/`.

LIVRABLE : outil + test(s) verts + fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection du baseline et des JSONL existants (borné)

- **bash** `{"command": "grep -nE 'add_argument|^def |^class ' tools/r31_baseline.py | head -40; echo ---; wc -l work/r31-jeux-bornes/*.jsonl tools/r31_baseline.py", "description": "Inspect baseline functions and JSONL counts"}`

  ```
72:def hache(texte: str) -> str:
76:def hache_criteres(criteres: dict) -> str:
80:def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
85:def extraire_contexte(entree: str) -> str:
93:def extraire_question(entree: str) -> str:
98:def decouper_sections(contexte: str) -> list[tuple[int | None, str]]:
111:def detecter_mode(instruction: str) -> str:
124:def extraire_cible(instruction: str, question: str) -> str | None:
132:def reponse_inconnue(mode: str, cible: str | None) -> dict:
137:def predire(entree: str, instruction: str) -> dict:
181:def predire_exemple(exemple: dict) -> dict:
186:def format_ok(tache: str, sortie: str, entree: str) -> bool:
202:def noter(exemple: dict, pred: dict) -> dict:
221:def _stats(lignes: list[dict]) -> dict:
233:def evaluer_exemples(exemples: list[dict]) -> tuple[dict, dict, list[dict]]:
244:def fermer_entree(entree: str) -> str:
251:def separer_entree(entree: str) -> tuple[str, str]:
261:def ablation_fermee(exemples: list[dict]) -> list[dict]:
265:def ablation_melangee(exemples: list[dict]) -> tuple[list[dict], dict]:
293:def _chemin_relatif(chemin) -> str:
301:def _sha256_fichier(chemin) -> str:
305:def _lignes_predictions(notes: list[dict], ab
… [852 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/r31-jeux-bornes/ tools/tests/ 2>/dev/null | head -30; echo ---; ls work/r31-jeux-difficiles 2>/dev/null || echo absent; git status --short | head -20", "description": "List relevant directories and git status"}`

  ```
tools/tests/:
total 788
drwxr-xr-x. 1 stephane stephane  3678 18 déc 20:05 .
drwxr-xr-x. 1 stephane stephane 25178 18 déc 20:04 ..
drwxr-xr-x. 1 stephane stephane    90 15 nov 04:00 cic
drwxr-xr-x. 1 stephane stephane    76 29 oct 15:50 code
drwxr-xr-x. 1 stephane stephane   230 30 oct 12:57 documents
drwxr-xr-x. 1 stephane stephane  6008 17 déc 21:39 interactions
drwxr-xr-x. 1 stephane stephane  1090 27 nov 15:37 linguistique
drwxr-xr-x. 1 stephane stephane    26 29 oct 15:58 maths
drwxr-xr-x. 1 stephane stephane  5078 18 déc 20:05 __pycache__
-rw-------. 1 stephane stephane  7758  3 nov 11:21 qualifier_politique_drvm.py
-rw-------. 1 stephane stephane  6567  2 nov 21:15 qualifier_porte_bouge_drvm.py
-rw-------. 1 stephane stephane  5290  2 nov 18:45 qualifier_porte_drvm.py
-rw-r--r--. 1 stephane stephane  5997  4 nov 08:44 qualifier_porte_fenetre_drvm.py
-rw-------. 1 stephane stephane  5982  3 nov 11:21 qualifier_porte_minute_drvm.py
-rw-------. 1 stephane stephane  7580  2 nov 20:11 qualifier_porte_mobile_drvm.py
-rw-------. 1 stephane stephane  6445  2 nov 21:22 qualifier_porte_sto_drvm.py
-rw-------. 1 stephane stephane  6007  2 nov 21:29 qualifier_porte_sto_graines.py
drwxr-
… [1034 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture bornée du schéma et de la logique du baseline

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
1: """Baseline classique sans modèle sur les jeux R31 bornés (étape 1b).
2: 
3: Extracteur déterministe de surface (regex/lexique), sans apprentissage ni oracle caché :
4: il ne lit que `instruction` et `entree`, repère la maison nommée puis la phrase
5: « Le sceau de la maison X porte le code XX-999. » dans le contexte Gist, cite la section
6: où elle apparaît, et répond « inconnu » si le mode est `refuser` ou si l'élément manque.
7: Évalue test.jsonl et controles_negatifs.jsonl (closed-book / wrong-gist), par instruction,
8: avec exactitude / format / citation, plus deux ablations (entrée fermée, entrée mélangée).
9: 
10: Aucun GPU, aucun fichier existant modifié.
11: """
12: from __future__ import annotations
13: 
14: import argparse
15: import hashlib
16: import json
17: import pathlib
18: import re
19: 
20: RACINE = pathlib.Path(__file__).resolve().parents[1]
21: TEST_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "test.jsonl"
22: CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "controles_negatifs.jsonl"
23: JSON_DEFAUT = RACINE / "reports" / "r31-baseline.js
… [2744 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor nom in ['train','val','test','controles_negatifs']:\n    p=f'work/r31-jeux-bornes/{nom}.jsonl'\n    with open(p) as f:\n        first=json.loads(f.readline())\n    print(nom, list(first.keys()))\n    print('  tache=',first.get('tache'),'instruction=', … [326 caractères tronqués]`

  ```
train ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
  tache= repondre instruction= Réponds à la question en une phrase courte, en te fondant uniquement sur le docu
  cible= None reponse= '' citation= '(section 7)'
  entree_len= 1516 entree_head= 'Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil porte le code NB-156. "Oh!\n\nSection 12. '
val ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
  tache= repondre instruction= Réponds à la question en une phrase courte, en te fondant uniquement sur le docu
  cible= None reponse= '' citation= '(section 6)'
  entree_len= 1115 entree_head= 'Gist :\n\nSection 6. Deux commença à voix basse: "Le fait est, voyez-vous, mademoiselle, qu\'il devrait y avoir ici un rosier à fleurs rouges, et nous en avons mis un à fleurs blanches, par erreur. Le sc'
test ['id', 'tache', 'instruction', 'entree', 'sort
… [971 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du parseur baseline (2 blocs ≤60 lignes)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 61, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 121, "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
61:         "l'exactitude_sortie par rapport au test complet; sinon baseline non concluante."
62:     ),
63: }
64: 
65: NOM = r"[^\W\d_][\w'’\-]*"
66: RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
67: RE_MAISON = re.compile(r"\bmaison\s+(" + NOM + r")")
68: RE_FAIT = re.compile(r"Le sceau de la maison (" + NOM + r") porte le code ([A-Z]{2}-\d{3})\.")
69: RE_SECTION = re.compile(r"(?:^|\n)\s*Section\s+(\d+)\.\s*")
70: RE_QUESTION = re.compile(r"(?:^|\n+)\s*Question\s*:\s*(.*)\Z", re.S)
71: RE_CITATION_FIN = re.compile(r"\(section \d+\)\Z")
72: def hache(texte: str) -> str:
73:     return hashlib.sha256(texte.encode("utf-8")).hexdigest()
74: 
75: 
76: def hache_criteres(criteres: dict) -> str:
77:     return hache(json.dumps(criteres, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
78: 
79: 
80: def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
81:     with open(chemin, encoding="utf-8") as f:
82:         return [json.loads(ligne) for ligne in f if ligne.strip()]
83: 
84: 
85: def extraire_contexte(entree: str) -> str:
86:     if "Gist :" not in entree:

… [1273 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
121:     return "refuser"
122: 
123: 
124: def extraire_cible(instruction: str, question: str) -> str | None:
125:     for texte in (instruction, question):
126:         m = RE_MAISON.search(texte)
127:         if m:
128:             return m.group(1)
129:     return None
130: 
131: 
132: def reponse_inconnue(mode: str, cible: str | None) -> dict:
133:     return {"sortie": "inconnu", "citation": "aucune", "section": None,
134:             "code": None, "entite": cible, "mode": mode, "refus": True}
135: 
136: 
137: def predire(entree: str, instruction: str) -> dict:
138:     mode = detecter_mode(instruction)
139:     question = extraire_question(entree)
140:     cible = extraire_cible(instruction, question)
141:     if mode == "refuser":
142:         return reponse_inconnue(mode, cible)
143:     contexte = extraire_contexte(entree)
144:     if not contexte or not cible:
145:         return reponse_inconnue(mode, cible)
146:     trouve: tuple[int | None, str, str] | None = None
147:     for num, texte in decouper_sections(contexte):
148:         for m in RE_FAIT.finditer(te
… [1434 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor nom in ['test','train','controles_negatifs']:\n    p=f'work/r31-jeux-bornes/{nom}.jsonl'\n    print('===',nom)\n    with open(p) as f:\n        for i,line in enumerate(f):\n            if i>=3: break\n            d=json.loads(line)\n            print( … [472 caractères tronqués]`

  ```
=== test
id doc000-repondre tache repondre split test doc doc000 controle None
 question= 'Quel est le code du sceau de la maison Dorval ?'
 instruction="Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exactement « inconnu »."
 sortie= 'Le sceau de la maison Dorval porte le code XE-385. (section 1)' citation= '(section 1)'
 gist_head= "[L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de "
 entree_footer= "saillit d'épouvante, laissa tomber les gants et l'éventail, se mit à courir à toutes jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de la maison Dorval ?"
id doc000-resumer tache resumer split test doc doc000 controle None
 question= 'Résume le document en une phrase courte avec le code du sceau.'
 instruction='Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. Inclus le code du sceau de la m
… [4635 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recensement streaming des docs, questions et codes

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, collections\nbase='work/r31-jeux-bornes'\nfor nom in ['train','val','test','controles_negatifs']:\n    docs=collections.defaultdict(set); taches=collections.Counter(); ctr=collections.Counter(); nd=0\n    with open(f'{base}/{nom}.jsonl') as f:\n       … [707 caractères tronqués]`

  ```
train n= 96 splits= {'train': ['doc003', 'doc005', 'doc006', 'doc010', 'doc011', 'doc012', 'doc013', 'doc014', 'doc015', 'doc016', 'doc017', 'doc019', 'doc020', 'doc021', 'doc022', 'doc023', 'doc024', 'doc026', 'doc027', 'doc028', 'doc029', 'doc031', 'doc032', 'doc033']} taches= {'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24} controles= {None: 96}
val n= 24 splits= {'val': ['doc004', 'doc007', 'doc008', 'doc018', 'doc025', 'doc030']} taches= {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6} controles= {None: 24}
test n= 24 splits= {'test': ['doc000', 'doc001', 'doc002', 'doc009', 'doc034', 'doc035']} taches= {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6} controles= {None: 24}
controles_negatifs n= 72 splits= {'test': ['doc000', 'doc001', 'doc002', 'doc009', 'doc034', 'doc035'], 'train': ['doc003', 'doc005', 'doc006', 'doc010', 'doc011', 'doc012', 'doc013', 'doc014', 'doc015', 'doc016', 'doc017', 'doc019', 'doc020', 'doc021', 'doc022', 'doc023', 'doc024', 'doc026', 'doc027', 'doc028', 'doc029', 'doc031', 'doc032', 'doc033'], 'val': ['doc004', 'doc007', 'doc008', 'doc018', 'doc025', 'doc030']} taches= {'repondre': 72} controles= {'closed_book': 36,
… [2887 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re\nbase='work/r31-jeux-bornes'\n# controls sample structure\nwith open(f'{base}/controles_negatifs.jsonl') as f:\n    seen=set()\n    for line in f:\n        d=json.loads(line)\n        key=(d['controle_negatif'], d['tache'])\n        if key in seen: con … [574 caractères tronqués]`

  ```
CTRL doc000-neg-closed-book closed_book repondre doc doc000 split test
  instruction= "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'inform
  question= 'Quel est le code du sceau de la maison Dorval ?'
  entree= 'Question : Quel est le code du sceau de la maison Dorval ?'
  gist= ''
  sortie= 'inconnu' citation= 'aucune' code_attendu= None code_cible= 'XE-385'
CTRL doc000-neg-wrong-gist wrong_gist repondre doc doc000 split test
  instruction= "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'inform
  question= 'Quel est le code du sceau de la maison Dorval ?'
  entree= "Gist :\n\nSection 10. Je ne doute pas du succès Que doit avoir notre procès. Le sceau de la maison Brissac porte le code MA-508. Vite, allons, commençons l'affaire.\n\nSection 12. Bientôt le Lapin aperçut Alice qui furetait; il lui cria d'un to"
  gist= "Je ne doute pas du succès Que doit avoir notre procès. Le sceau de la maison Brissac porte le code MA-508. Vite, allo
… [105 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des métriques et options CLI du baseline

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 181, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 241, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 327, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 387, "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
181: def predire_exemple(exemple: dict) -> dict:
182:     # Seuls les champs d'entrée sont lus : aucun oracle caché.
183:     return predire(exemple["entree"], exemple["instruction"])
184: 
185: 
186: def format_ok(tache: str, sortie: str, entree: str) -> bool:
187:     if tache == "refuser":
188:         return sortie == "inconnu"
189:     if sortie == "inconnu":
190:         return tache in ("repondre", "resumer", "extraire")
191:     if "\n" in sortie:
192:         return False
193:     if tache == "repondre":
194:         return bool(RE_CITATION_FIN.search(sortie))
195:     if tache == "resumer":
196:         return len(sortie.split()) <= 30 and bool(RE_CITATION_FIN.search(sortie))
197:     if tache == "extraire":
198:         return bool(sortie) and sortie in extraire_contexte(entree)
199:     return False
200: 
201: 
202: def noter(exemple: dict, pred: dict) -> dict:
203:     tache = exemple["tache"]
204:     attendu_inconnu = exemple["sortie"] == "inconnu"
205:     if attendu_inconnu:
206:         contenu = pred["sortie"] == "inconnu"
207:     else:
208:         cod
… [1703 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
241:     return global_stats, par_tache, notes
242: 
243: 
244: def fermer_entree(entree: str) -> str:
245:     if "Gist :" not in entree:
246:         return entree
247:     m = re.search(r"\n+\s*(Question\s*:.*)\Z", entree, re.S)
248:     return m.group(1).strip() if m else ""
249: 
250: 
251: def separer_entree(entree: str) -> tuple[str, str]:
252:     if "Gist :" not in entree:
253:         return "", entree
254:     apres = entree.split("Gist :", 1)[1]
255:     m = re.search(r"\n+\s*Question\s*:", apres)
256:     if not m:
257:         return apres, ""
258:     return apres[:m.start()], apres[m.start():]
259: 
260: 
261: def ablation_fermee(exemples: list[dict]) -> list[dict]:
262:     return [{**ex, "entree": fermer_entree(ex["entree"])} for ex in exemples]
263: 
264: 
265: def ablation_melangee(exemples: list[dict]) -> tuple[list[dict], dict]:
266:     par_doc: dict[str, list[dict]] = {}
267:     for ex in exemples:
268:         par_doc.setdefault(ex["doc_id"], []).append(ex)
269:     docs = sorted(par_doc)
270:     contexte_par_doc = {}
271:     for doc in docs:
27
… [1278 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
327: def evaluer(test_path=TEST_DEFAUT, controles_path=CONTROLES_DEFAUT, date=DATE_DEFAUT,
328:             work=WORK_DEFAUT, json_path=JSON_DEFAUT):
329:     test = charger_jsonl(test_path)
330:     controles = charger_jsonl(controles_path)
331:     t_global, t_par_tache, t_notes = evaluer_exemples(test)
332:     c_global, _, c_notes = evaluer_exemples(controles)
333:     par_controle = {}
334:     for kind in ("closed_book", "wrong_gist"):
335:         lignes = [n for ex, n in zip(controles, c_notes)
336:                   if ex.get("controle_negatif") == kind]
337:         par_controle[kind] = _stats(lignes)
338:     fermes = ablation_fermee(test)
339:     f_global, f_par_tache, f_notes = evaluer_exemples(fermes)
340:     melanges, diag_melange = ablation_melangee(test)
341:     m_global, m_par_tache, m_notes = evaluer_exemples(melanges)
342:     delta_f = round(f_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
343:     delta_m = round(m_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
344:     controles_ok = (c_global["n"] == 72 and c
… [2440 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
387:         "fichiers": {
388:             "json": _chemin_relatif(json_path),
389:             "predictions_test": _chemin_relatif(fichier_test),
390:             "predictions_controles_negatifs": _chemin_relatif(fichier_controles),
391:             "predictions_ablations": _chemin_relatif(fichier_ablations),
392:         },
393:     }
394:     predictions = {
395:         "predictions_test.jsonl": _lignes_predictions(t_notes),
396:         "predictions_controles_negatifs.jsonl": _lignes_predictions(c_notes),
397:         "predictions_ablations.jsonl": (
398:             _lignes_predictions(f_notes, "entree_fermee")
399:             + _lignes_predictions(m_notes, "entree_melangee")
400:         ),
401:     }
402:     return data, predictions
403: 
404: 
405: def ecrire_json_strict(chemin, data) -> None:
406:     chemin = pathlib.Path(chemin)
407:     chemin.parent.mkdir(parents=True, exist_ok=True)
408:     texte = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
409:     json.loads(texte)
410:     chemin.write_text(texte + "\n", encoding="utf-8")
411: 
41
… [2043 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 444, "limit": 20}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
444: def main(argv: list[str] | None = None) -> int:
445:     p = argparse.ArgumentParser(description="Baseline classique sans modèle — jeux R31 bornés")
446:     p.add_argument("--test", default=str(TEST_DEFAUT))
447:     p.add_argument("--controles", default=str(CONTROLES_DEFAUT))
448:     p.add_argument("--json", default=str(JSON_DEFAUT))
449:     p.add_argument("--work", default=str(WORK_DEFAUT))
450:     p.add_argument("--date", default=DATE_DEFAUT)
451:     args = p.parse_args(argv)
452:     data, predictions = evaluer(args.test, args.controles, args.date, args.work, args.json)
453:     work = pathlib.Path(args.work)
454:     for nom, lignes in predictions.items():
455:         ecrire_jsonl(work / nom, lignes)
456:     ecrire_json_strict(pathlib.Path(args.json), data)
457:     afficher_resume(data)
458:     return 0 if data["verdict"]["criteres_ok"] else 1
459: 
460: 
461: if __name__ == "__main__":
462:     raise SystemExit(main())

(End of file - total 462 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, collections\nbase='work/r31-jeux-bornes'\n# Verify entree construction, gist reuse per doc, refuser instructions, controls relationships\nqcount=collections.Counter(); rq=set()\nwith open(f'{base}/train.jsonl') as f:\n    for line in f:\n        d=jso … [1817 caractères tronqués]`

  ```
REFUSER samples:
  0 "Réponds à la question en te fondant uniquement sur le document. Si l'information n'est pas dans le document, écris exactement « inconnu »."
  1 'Quel est le code du sceau de la maison Vantour ?'
  2 'inconnu'
  3 'aucune'
  4 " dit Alice indignée, et elle s'assit dans un large fauteuil à l'un des bouts de la table.\n\nQuestion : Quel est le code du sceau de la maison Vantour ?"
  0 "Réponds à la question en te fondant uniquement sur le document. Si l'information n'est pas dans le document, écris exactement « inconnu »."
  1 'Quel est le code du sceau de la maison Orviel ?'
  2 'inconnu'
  3 'aucune'
  4 'une fois par semaine; il nous enseignait à Dédaigner, à Esquiver et à Feindre à l\'huître."\n\nQuestion : Quel est le code du sceau de la maison Orviel ?'
  0 "Réponds à la question en te fondant uniquement sur le document. Si l'information n'est pas dans le document, écris exactement « inconnu »."
  1 'Quel est le code du sceau de la maison Grissac ?'
  2 'inconnu'
  3 'aucune'
  4 "in la malheureuse Fausse-Tortue. L'ancien sceau de la maison Ternan porte le code SC-552.\n\nQuestion : Quel est le code du sceau de la maison Grissac ?"
entree format ok/bad 0 14
… [1111 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du format exact de `entree` (séparateurs)

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor nom in ['train','test','controles_negatifs']:\n    with open(f'work/r31-jeux-bornes/{nom}.jsonl') as f:\n        d=json.loads(f.readline())\n    e=d['entree']\n    print('===',nom,d['id'],'len',len(e),'gist_len',len(d['gist'] or ''))\n    print('head' … [380 caractères tronqués]`

  ```
=== train doc003-repondre len 1516 gist_len 167
head 'Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la '
Gist idx 0 Question idx 1456
around Question "indignée, et elle s'assit dans un large fauteuil à l'un des bouts de la table.\n\nQuestion : Quel est le code du sceau de la maison Verneuil ?"
gist equal substring? True
=== test doc000-repondre len 2265 gist_len 812
head "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des p"
Gist idx 0 Question idx 2207
around Question 'es jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de la maison Dorval ?'
gist equal substring? True
=== controles_negatifs doc000-neg-closed-book len 58 gist_len 0
head 'Question : Quel est le code du sceau de la maison Dorval ?'
Gist idx -1 Question idx 0
around Question 'Question : Quel est le code du sceau de la maison Dorval ?'
gist equal substring? True
full entree head 'Question : Quel est le code du sceau de la maison Dorval ?'
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nwith open('work/r31-jeux-bornes/train.jsonl') as f:\n    d=json.loads(f.readline())\nprint('GIST:',repr(d['gist']))\ne=d['entree']; ctx=e.split('Gist :',1)[1].split('\\n\\nQuestion :',1)[0]\nsecs=list(re.finditer(r'(?:^|\\n)\\s*Section\\s+(\\d+)\\.\\s* … [491 caractères tronqués]`

  ```
GIST: 'je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil porte le code NB-156. "Oh!'
sections: [('7', 0), ('12', 180)]
 sec 7 len 167 head 'je vous en prie, prenez garde à ce que vous faites," criait Alice, sau' has seal True
 sec 12 len 1254 head "Elle ne fit pas beaucoup de chemin avant d'arriver devant la maison du" has seal False
gist in ctx False
entree has gist field? False
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nbase='work/r31-jeux-bornes'\ndef ctx_of(e):\n    if 'Gist :' not in e: return ''\n    ap=e.split('Gist :',1)[1]\n    return re.split(r'\\n+\\s*Question\\s*:',ap,maxsplit=1)[0].strip()\ndef sections(ctx):\n    bornes=list(re.finditer(r'(?:^|\\n)\\s*Sect … [1718 caractères tronqués]`

  ```
train docs 24 gist==target_section 24 sections_per_doc sample [('doc003', (7, [7, 12])), ('doc005', (2, [2, 8]))]
val docs 6 gist==target_section 6 sections_per_doc sample [('doc004', (6, [6, 9])), ('doc007', (8, [8, 12]))]
test docs 6 gist==target_section 6 sections_per_doc sample [('doc000', (1, [1, 11])), ('doc001', (10, [10, 12]))]
wrong_gist doc000 split test sections [10, 12] q house? Dorval gist in ctx True gist len 142 ctx len 1462
wrong_gist doc001 split test sections [8, 9] q house? Brissac gist in ctx True gist len 259 ctx len 1227
wrong_gist doc002 split test sections [9, 10] q house? Duviel gist in ctx True gist len 136 ctx len 1587
  ```

### 🤖 Assistant

⏵ Vérification des invariants (sections/gist) et conventions de test

- **bash** `{"command": "date -Iseconds; python3 -m pytest --version 2>&1 | head -2; head -35 tools/tests/test_r21_gist_appris.py 2>/dev/null | head -35", "description": "Check date, pytest, and test conventions"}`

  ```
2026-12-18T20:11:35-05:00
pytest 9.1.1
"""Tests CPU (< 20 s) de R2.1 suite n° 1 — le gist appris (tools/r21_gist_appris.py).

Couvre : structure des 30 documents, gabarits des prompts (résumés factices de contrôle),
égalité de gist_extractif/full2 avec r21_gist.py, contrôles négatifs closed_book/wrong_gist
(code cible absent sur 30/30), notation par réutilisation de r21_gist.noter, fidélité du résumé,
dry-run --unite et JSON strict, CLI sans torch. Aucun modèle n'est chargé, aucun GPU n'est touché,
rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_gist as rg  # noqa: E402
import r21_gist_appris as ga  # noqa: E402

BRAS = list(ga.BRAS)


class TestR21GistAppris(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rng = random.Random(20261203)
        cls.paras = rg.paragraphes(RACINE / "data/corpus_fr_litterature.txt")
        cls.docs = [rg.construire_document(cls.paras, i, cls.rng, 12) 
… [77 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re,collections\nbase='work/r31-jeux-bornes'\ndef sections(ctx):\n    bornes=list(re.finditer(r'(?:^|\\n)\\s*Section\\s+(\\d+)\\.\\s*',ctx))\n    return [(int(m.group(1)), m.end(), ctx[m.end():(bornes[i+1].start() if i+1<len(bornes) else len(ctx))]) for i,m … [2333 caractères tronqués]`

  ```
houses count 49 sample ['Alviel', 'Auvray', 'Beaulieu', 'Brissac', 'Castel', 'Cerval', 'Chastel', 'Derval', 'Dorval', 'Duviel', 'Erviel', 'Estrine', 'Fauvel', 'Ferval', 'Giraud']
codes count 51 sample ['KA-445', 'KC-535', 'KC-554', 'KF-383', 'KF-501', 'KF-640', 'KH-711', 'LA-104', 'LA-306', 'LB-400']
gist matches some section 180 / 180
issues 0 []
gist == first section text? bad 0 tot 180
  ```

### 🤖 Assistant

⏵ Choix de distracteurs sans collision avec le corpus

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nbase='work/r31-jeux-bornes'\nhouses=set(); codes=set()\nfor nom in ['train','val','test','controles_negatifs']:\n    with open(f'{base}/{nom}.jsonl') as f:\n        for line in f:\n            d=json.loads(line)\n            txt=d.get('entree','')+' '+ … [527 caractères tronqués]`

  ```
Ombrel False
Riveline False
Sylvane False
Aubier False
Cendrel False
ALL HOUSES ['Alviel', 'Auvray', 'Beaulieu', 'Brissac', 'Castel', 'Cerval', 'Chastel', 'Derval', 'Dorval', 'Duviel', 'Erviel', 'Estrine', 'Fauvel', 'Ferval', 'Giraud', 'Grissac', 'Herval', 'Hervieux', 'Irviel', 'Isorel', 'Jarviel', 'Jouvence', 'Lauviel', 'Loriel', 'Marceau', 'Miravel', 'Montfau', 'Nerval', 'Orviel', 'Quervel', 'Rouvray', 'Serval', 'Sorbel', 'Tavel', 'Ternan', 'Urval', 'Valmont', 'Vantour', 'Verneuil', 'Wissel', 'Xainval', 'Yssel', 'de', 'du', 'me', 'prendre', 'si', 'voisine', 'était']
ZZ codes []
codes sorted ['KA-445', 'KC-535', 'KC-554', 'KF-383', 'KF-501', 'KF-640', 'KH-711', 'LA-104', 'LA-306', 'LB-400', 'LC-875', 'LE-633', 'LG-964', 'MA-116', 'MA-508', 'MA-651', 'ME-571', 'NA-711', 'NB-156', 'NE-698', 'PA-357', 'PC-849', 'PE-279', 'PF-222', 'PG-102', 'PG-468', 'PG-597', 'PH-632', 'PH-855', 'RA-962', 'RE-376', 'RG-988', 'SA-494', 'SB-131', 'SC-543', 'SC-552', 'SF-535', 'TA-730', 'TF-932', 'TG-967', 'VB-362', 'VD-797', 'XA-727', 'XD-171', 'XE-385', 'XE-763', 'XF-550', 'XG-679', 'ZA-633', 'ZF-439', 'ZG-651']
  ```

### 🤖 Assistant

⏵ Contrôle des enregistrements `refuser` (gist vs maison demandée)

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nwith open('work/r31-jeux-bornes/test.jsonl') as f:\n    for line in f:\n        d=json.loads(line)\n        if d['tache']!='refuser': continue\n        print('===',d['id'],'doc',d['doc_id'],'sec',d['section_fait'],'q=',d['question'])\n        print(' g … [405 caractères tronqués]`

  ```
=== doc000-refuser doc doc000 sec 1 q= Quel est le code du sceau de la maison Ternan ?
 gist= "[L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais
 facts in entree: ['Le sceau de la maison Dorval porte le code XE-385.']
 sortie 'inconnu' citation 'aucune' code_attendu None
=== doc001-refuser doc doc001 sec 10 q= Quel est le code du sceau de la maison Hervieux ?
 gist= "Je ne doute pas du succès Que doit avoir notre procès. Le sceau de la maison Brissac porte le code MA-508. Vite, allons, commençons l'affaire."
 facts in entree: ['Le sceau de la maison Brissac porte le code MA-508.']
 sortie 'inconnu' citation 'aucune' code_attendu None
=== doc002-refuser doc doc002 sec 8 q= Quel est le code du sceau de la maison Sorbel ?
 gist= 'Un jeune chien (qui lui parut énorme) la regardait avec de grands yeux ronds, et étendait légèrement la patte pour tâcher de la toucher. Le sceau de la maison Duviel porte le code XE-
… [1671 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Structure exacte du contexte brut pour insertion propre

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nwith open('work/r31-jeux-bornes/train.jsonl') as f:\n    d=json.loads(f.readline())\ne=d['entree']\nprint(repr(e[:430]))\nprint('---tail around section 12---')\ni=e.find('Section 12')\nprint(repr(e[i-70:i+90]))\nprint('---around Question---')\nj=e.find('Q … [110 caractères tronqués]`

  ```
'Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil porte le code NB-156. "Oh!\n\nSection 12. Elle ne fit pas beaucoup de chemin avant d\'arriver devant la maison du Lièvre. Elle pensa que ce devait bien être là la maison, car les cheminées étaient en forme d\'oreilles et le toit était couvert de fourrure. La maison était si'
---tail around section 12---
'a terreur. Le sceau de la maison Verneuil porte le code NB-156. "Oh!\n\nSection 12. Elle ne fit pas beaucoup de chemin avant d\'arriver devant la maison du Lièvre.'
---around Question---
" un large fauteuil à l'un des bouts de la table.\n\nQuestion : Quel est le code du sceau de la maison Verneuil ?"
  ```

### 🤖 Assistant

⏵ Pré-enregistrement de la transformation avant application

- **bash** `{"command": "mkdir -p work/r31-jeux-difficiles && ls -ld work/r31-jeux-difficiles", "description": "Create output directory"}`

  ```
drwxr-xr-x. 1 stephane stephane 0 18 déc 20:13 work/r31-jeux-difficiles
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-difficiles/preregistrement.md", "content": "# Pré-enregistrement — variante difficile des jeux R31 bornés\n\nDate : 2026-12-18. Écrit avant toute génération de `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.j … [7595 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-jeux-difficiles/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Écriture du script de transformation (bloc 1/2)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py", "content": "\"\"\"Variante difficile des jeux R31 bornés — transformation déterministe CPU.\n\nLit en streaming les JSONL de `work/r31-jeux-bornes/` et écrit ceux de\n`work/r31-jeux-difficiles/` en cassant  … [3295 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des règles de transformation (bloc 2/3)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py", "old_string": "def remplacer_question(entree: str, nouvelle: str) -> str:\n    idx = entree.index(\"Question :\")\n    return entree[:idx] + \"Question : \" + nouvelle", "new_string": "def remplacer_questio … [4443 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Génération JSONL et CLI (bloc 3/3)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py", "old_string": "    out.update(instruction=new_instruction, question=new_q, entree=new_entree,\n               gist=(exemple.get(\"gist\") or \"\") + \" \" + addition)\n    return out", "new_string": "    ou … [1569 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux_difficiles.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du générateur et vérification rapide

- **bash** `{"command": "python3 tools/r31_jeux_difficiles.py && wc -l work/r31-jeux-difficiles/*.jsonl && head -1 work/r31-jeux-difficiles/test.jsonl | python3 -c \"import sys,json; d=json.loads(sys.stdin.readline()); print(d['id'],d['split'],d['doc_id'],d['tache']); print('I:',d['instruction'][:120]); print(' … [178 caractères tronqués]`

  ```
généré: {"controles_negatifs": 72, "test": 24, "train": 96, "val": 24}
    72 work/r31-jeux-difficiles/controles_negatifs.jsonl
    24 work/r31-jeux-difficiles/test.jsonl
    96 work/r31-jeux-difficiles/train.jsonl
    24 work/r31-jeux-difficiles/val.jsonl
   216 total
doc000-repondre test doc000 repondre
I: Réponds brièvement à la question en t'appuyant uniquement sur le document. Termine ta réponse par « (section N) » où N e
Q: Quel est le code du sceau de l'entité désignée par « elle » ?
E tail: ' Monsieur--" Le Lapin tressaillit d\'épouvante, laissa tomber les gants et l\'éventail, se mit à courir à toutes jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de l\'entité désignée par « elle » ?'
gist tail: ' me défendre Par ce temps chaud, qui rend rêveur. La clé de la maison Ombrel porte le code ZZ-100. Dans ce passage, « elle » désigne la maison Dorval.'
  ```

### 🤖 Assistant

⏵ Exécution du baseline sur le test difficile et ses contrôles

- **bash** `{"command": "set +e\npython3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18\ncode=$?\necho \"EXIT_CODE=$code\"\npython3 - … [545 caractères tronqués]`

  ```
test: n=24 exactitude=6/24 format=24/24 citation=6/24 contenu=6/24
  repondre: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  resumer: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  extraire: exactitude=0/6 format=6/6 citation=0/6 contenu=0/6
  refuser: exactitude=6/6 format=6/6 citation=6/6 contenu=6/6
controles: n=72 exactitude=72/72 format=72/72 citation=72/72 contenu=72/72 codes_emis= 0
  closed_book: exactitude=36/36 codes_emis=0
  wrong_gist: exactitude=36/36 codes_emis=0
ablation entree_fermee: exactitude=6/24 delta=0.0
ablation entree_melangee: exactitude=6/24 delta=0.0
verdict: criteres_ok=False json=reports/r31-jeux-difficiles.json
EXIT_CODE=1
criteres_ok False
test global {'ok': 6, 'n': 24, 'taux': 0.25} controles {'ok': 72, 'n': 72, 'taux': 1.0} 0
  repondre {'ok': 0, 'n': 6, 'taux': 0.0}
  resumer {'ok': 0, 'n': 6, 'taux': 0.0}
  extraire {'ok': 0, 'n': 6, 'taux': 0.0}
  refuser {'ok': 6, 'n': 6, 'taux': 1.0}
ablations {'entree_fermee': ({'ok': 6, 'n': 24, 'taux': 0.25}, 0.0), 'entree_melangee': ({'ok': 6, 'n': 24, 'taux': 0.25}, 0.0)}
  ```

### 🤖 Assistant

⏵ Audit des invariants et des doublons sur les sorties

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re,pathlib,collections\nsrc=pathlib.Path('work/r31-jeux-bornes'); dst=pathlib.Path('work/r31-jeux-difficiles')\ndef load(p):\n    with open(p,encoding='utf-8') as f: return [json.loads(l) for l in f if l.strip()]\nallrows=[]; ids=[]; qs=collections.Counter … [2950 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 20, in <module>
AssertionError: ('maison restante', 'doc000-neg-closed-book')
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Audit corrigé (contrôles exclus de l'assertion « sans maison »)

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re,pathlib,collections\nsrc=pathlib.Path('work/r31-jeux-bornes'); dst=pathlib.Path('work/r31-jeux-difficiles')\ndef load(p):\n    with open(p,encoding='utf-8') as f: return [json.loads(l) for l in f if l.strip()]\nN={'train':96,'val':24,'test':24,'controle … [3408 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 25, in <module>
AssertionError: ('fuite wrong gist', 'doc000-neg-wrong-gist')
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Vérification d'une occurrence inattendue dans wrong_gist

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nwith open('work/r31-jeux-bornes/controles_negatifs.jsonl') as f, open('work/r31-jeux-difficiles/controles_negatifs.jsonl') as g:\n    for l1,l2 in zip(f,g):\n        a=json.loads(l1); b=json.loads(l2)\n        if b['id']=='doc000-neg-wrong-gist':\n     … [361 caractères tronqués]`

  ```
q source Quel est le code du sceau de la maison Dorval ?
q new Quel est le code du sceau que l'on associe à la maison Dorval ?
 in entree: ' notre procès. Le sceau de la maison Brissac porte le code MA-508. Vite, allons, com'
 in entree: "nçons l'affaire. La clé de la maison Ombrel porte le code ZZ-100.\n\nSection 12. Bien"
 in entree: 'es-vous ici? Courez vite à la maison me chercher une paire de gants et un évent'
 in entree: ', "qu\'on garderait Dinah à la maison si elle se mettait dans la tête de command'
 in entree: "u sceau que l'on associe à la maison Dorval ?"
new entree tail: 'ienne, pour empêcher que la souris ne sorte.\' Mais je ne pense pas," continua Alice, "qu\'on garderait Dinah à la maison si elle se mettait dans la tête de commander comme cela aux gens." Un billet égaré porte le code KC-554.\n\nQuestion : Quel est le code du sceau que l\'on associe à la maison Dorval ?'
  ```

### 🤖 Assistant

⏵ Audit des invariants hors question (contexte seul)

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re,pathlib,collections\nsrc=pathlib.Path('work/r31-jeux-bornes'); dst=pathlib.Path('work/r31-jeux-difficiles')\ndef load(p):\n    with open(p,encoding='utf-8') as f: return [json.loads(l) for l in f if l.strip()]\nN={'train':96,'val':24,'test':24,'controle … [3266 caractères tronqués]`

  ```
OK rows 216 ids uniques 216 full duplicates 0
questions uniques 132 / 216 top dup questions [("Quel est le code du sceau de l'entité désignée par « elle » ?", 18), ("Résume le document en une phrase courte en citant le code du sceau de l'entité désignée par « elle ».", 18), ("Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ».", 18), ('Quel est le code du sceau mentionné à la section 7 ?', 3)]
docs {'train': 24, 'val': 6, 'test': 6} overlaps []
test doc000-repondre | Q: Quel est le code du sceau de l'entité désignée par « elle » ? | H: pronom
test doc000-resumer | Q: Résume le document en une phrase courte en citant le code du sceau de l'entité désignée par « elle » | H: pronom
test doc000-extraire | Q: Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ». | H: pronom
test doc000-refuser | Q: Quel code porte le sceau de la maison Ternan ? | H: maison
test doc001-repondre | Q: Quel est le code du sceau mentionné à la section 10 ? | H: section
test doc001-resumer | Q: Résume le document en une phrase courte en citant le code du sceau de la section 10. | H: section
test doc001-extraire | Q: Extrais le span exact qui donne l
… [594 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du test léger (bloc 1/2)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_difficiles.py", "content": "\"\"\"Tests CPU (< 5 s) de tools/r31_jeux_difficiles.py : invariants, JSON strict, baseline.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimport re\nimpor … [4227 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_difficiles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des tests baseline, contrôles et pré-enregistrement (bloc 2/2)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_difficiles.py", "old_string": "        for split in (\"train\", \"val\", \"test\"):\n            self.assertEqual(\n                {x[\"doc_id\"] for x in self.dst[split]},\n                {x[\"doc_id\"] for x … [1898 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux_difficiles.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du test léger

- **bash** `{"command": "python3 -m pytest tools/tests/test_r31_jeux_difficiles.py -q", "description": "Run lightweight test suite"}`

  ```
...                                                                      [100%]
3 passed in 0.34s
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche (10 premières lignes normalisées)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-difficiles.md", "content": "# Rapport — variante difficile des jeux R31 bornés (reprise bornée)\n- Chiffre : baseline classique **6/24 (0,25)** d'exactitude sur `test.jsonl` difficile, contre **24/24 (1,0)** sur  … [4963 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-difficiles.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale (fiche, JSON strict, état git, cache)

- **bash** `{"command": "head -10 reports/rapport-r31-jeux-difficiles.md | nl -ba; echo '--- JSON strict'; python3 - <<'EOF'\nimport json\ns=open('reports/r31-jeux-difficiles.json',encoding='utf-8').read()\nd=json.loads(s, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))\nprint('json ok; test exac … [715 caractères tronqués]`

  ```
1	# Rapport — variante difficile des jeux R31 bornés (reprise bornée)
     2	- Chiffre : baseline classique **6/24 (0,25)** d'exactitude sur `test.jsonl` difficile, contre **24/24 (1,0)** sur `work/r31-jeux-bornes/test.jsonl` ; par tâche : repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6.
     3	- Mesure : `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24, citation 6/24 ; sortie 1 attendue (`criteres_ok=false`, ablations à 6/24, delta 0).
     4	- Dispositif : `tools/r31_jeux_difficiles.py` lit en streaming les 4 JSONL source et écrit `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` selon le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` ; sans nommer la maison dans les questions/instructions non-refus (section `N` ou pronom « elle » avec antécédent), ajout d'un distracteur de code dans la première section, formats de code variés dans les distracteurs ; réponse, citation et partition par document conservées.
     5	- Contrôle 
… [2673 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nettoyage des caches Python créés par les tests

- **bash** `{"command": "rm -f tools/__pycache__/r31_jeux_difficiles.cpython-313.pyc tools/tests/__pycache__/test_r31_jeux_difficiles.cpython-313-pytest-9.1.1.pyc && ls tools/__pycache__/r31_jeux_difficiles* tools/tests/__pycache__/test_r31_jeux_difficiles* 2>/dev/null || echo 'pycache nettoyé'", "description": … [35 caractères tronqués]`

  ```
pycache nettoyé
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Variante difficile R31 — résultat autoporteur.\nFichiers créés uniquement : tools/r31_jeux_difficiles.py ; tools/tests/test_r31_jeux_difficiles.py ; reports/rapport-r31-jeux-difficiles.md ; reports/r31-jeux-difficiles.json ; work/r31-j … [2029 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final de la variante difficile R31
1. Fait — baseline classique à 6/24 (0,25) sur le test difficile contre 24/24 sur le gabarit (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6).
2. Fichiers — `tools/r31_jeux_difficiles.py`, `tools/tests/test_r31_jeux_difficiles.py`, `reports/rapport-r31-jeux-difficiles.md`, `reports/r31-jeux-difficiles.json`, `work/r31-jeux-difficiles/`.
3. Mesure — `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24 ; test `pytest` 3 passed (0,34 s).
4. Contrôle négatif — les 72 contrôles renvoient « inconnu » (0 code émis, 36/36 closed_book, 36/36 wrong_gist) ; échouent les 18 exemples non-refus (0/6 par tâche), le regex `maison X` ne trouvant plus la cible.
5. Ce qui pourrait le rendre faux — baisse due à l'extracteur de surface, antécédent « elle » inséré dans la section, phrase cible verbatim, `refuser` trivialement conservé à 6/6, distracteur peu ambigu, test limité à 6 documents.
6. Limites — aucun lecteur sémantique/LLM mesuré, pas de format de code varié sur la phrase cible, pas de contrôle humain, `criteres_ok=false` attendu (ablations à delta 0).
7. Prochaine action — mesurer un lecteur sémantique ou un baseline résolvant section/pronom dans le contexte, puis étendre les formats de code cibles.
8. Diff d'état — Variante difficile R31 créée (work/r31-jeux-difficiles/, pré-enregistrement, outil et test verts) : baseline classique 24/24 → 6/24 sur le test (0/18 hors refuser), contrôles 72/72 inconnu, 0 code émis. Aucun fichier source modifié, aucun commit. Prochaine action : mesurer un lecteur sémantique ou un baseline résolvant section/pronom.
9. Commit — aucun (aucun git add, aucun fichier existant modifié).
10. Blocage — aucun.

