# Session DSH — relecture

- identifiant : `3a4bea65-006d-4e2f-80fb-0f12a081d9f8`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:44:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU uniquement (GPU occupés).

OBJECTIF (suite R31 baseline : `reports/rapport-r31-baseline.md` a montré 24/24 au baseline classique sur le gabarit unique « Le sceau de la maison X porte le code XX-999 » — plafond de surface). Construire une **variante R31 difficile** des jeux bornés (`work/r31-jeux-bornes/`, `tools/r31_jeux_bornes.py`) où le baseline classique ne peut pas réussir par simple regex de surface : introduis des **paraphrases de question**, des **pronoms** (« elle », « celui-ci »), **plusieurs faits/entités** dans le document (sans code cible en clair dans la question), des **formats de codes variés** (ex. `KX-482`, `code 482-KX`), des **citations multi-sections** ou une section compagnonne pertinente, et des distracteurs proches ; conserve les 4 instructions (`repondre`, `resumer`, `extraire`, `refuser`), le partage par document train/val/test (36 docs 24/6/6 ou justifie), les contrôles négatifs closed-book/wrong-gist (→ « inconnu »), la fuite 0 et les critères pré-enregistrés avant génération. Vérifie que le baseline `tools/r31_baseline.py` **n'atteint plus 24/24** sur ce jeu dur (mesure-le avec le baseline existant sans le modifier ; si le baseline réussit encore, durcis jusqu'à ce qu'il échoue ou nomme pourquoi c'est impossible dans le temps). Écris JSON strict, test(s) CPU, fiche pré-enregistrement/résultat avec contrôle négatif et limites. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_jeux_difficiles.py`, `tools/tests/test_r31_jeux_difficiles.py`, `reports/rapport-r31-jeux-difficiles.md`, `reports/r31-jeux-difficiles.json`, `work/r31-jeux-difficiles/` (train/val/test/controles JSONL, résultats baseline).

LIVRABLE : outil + tests verts + fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspection de la baseline R31 existante (outils, rapport, jeux)

- **bash** `{"command": "ls -la tools/r31* tools/tests/test_r31* reports/*r31* work/r31-jeux-bornes/ 2>&1 | head -60", "description": "List R31 baseline files"}`

  ```
-rw-r--r--. 1 stephane stephane 13392 18 déc 19:38 reports/r31-baseline.json
-rw-r--r--. 1 stephane stephane 10175 18 déc 19:25 reports/r31-jeux-bornes.json
-rw-r--r--. 1 stephane stephane  4765 18 déc 19:08 reports/r31-jeux.json
-rw-------. 1 stephane stephane  7535 18 déc 19:40 reports/rapport-r31-baseline.md
-rw-------. 1 stephane stephane  6627 18 déc 19:27 reports/rapport-r31-jeux-bornes.md
-rw-r--r--. 1 stephane stephane  3364 18 déc 19:10 reports/rapport-r31-jeux.md
-rw-------. 1 stephane stephane 19713 18 déc 19:38 tools/r31_baseline.py
-rw-------. 1 stephane stephane 22717 18 déc 19:25 tools/r31_jeux_bornes.py
-rw-r--r--. 1 stephane stephane 22262 18 déc 19:08 tools/r31_jeux.py
-rw-------. 1 stephane stephane  9478 18 déc 19:40 tools/tests/test_r31_baseline.py
-rw-------. 1 stephane stephane 11083 18 déc 19:26 tools/tests/test_r31_jeux_bornes.py
-rw-r--r--. 1 stephane stephane  9025 18 déc 19:09 tools/tests/test_r31_jeux.py

work/r31-jeux-bornes/:
total 544
drwxr-xr-x. 1 stephane stephane    108 18 déc 19:24 .
drwxr-xr-x. 1 stephane stephane   8912 18 déc 19:38 ..
-rw-r--r--. 1 stephane stephane 136187 18 déc 19:25 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  
… [155 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/r31_jeux_bornes.py tools/r31_baseline.py reports/rapport-r31-baseline.md tools/tests/test_r31*.py 2>&1; ls work/r31-jeux-bornes/ 2>&1", "description": "Count lines of R31 files"}`

  ```
544 tools/r31_jeux_bornes.py
  462 tools/r31_baseline.py
   79 reports/rapport-r31-baseline.md
  196 tools/tests/test_r31_baseline.py
  230 tools/tests/test_r31_jeux_bornes.py
  195 tools/tests/test_r31_jeux.py
 1706 total
controles_negatifs.jsonl
test.jsonl
train.jsonl
val.jsonl
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-baseline.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-baseline.md</path>
<type>file</type>
<content>
1: # R31 — Baseline classique sans modèle sur les jeux bornés (étape 1b)
2: 
3: - **Chiffre** : test **24/24** exactitude (100 %), format 24/24, citation 24/24, contenu 24/24 (repondre 6/6, resumer 6/6, extraire 6/6, refuser 6/6) ; contrôles négatifs fournis **72/72 « inconnu »** (closed-book 36/36, wrong-gist 36/36), 0 code émis ; ablations **entrée fermée 6/24** et **entrée mélangée 6/24** (chute −0,75 d'exactitude dans les deux cas, 24 contextes changés, 0 cible présente).
4: - **Mesure** : `python3 tools/r31_baseline.py --date 2026-12-18` → exit 0, `criteres_ok=True`, JSON strict `reports/r31-baseline.json` relu ; `python3 -m unittest tools.tests.test_r31_baseline -v` → **4/4 OK** (0,892 s).
5: - **Dispositif** : extracteur déterministe de surface (regex/lexique, sans apprentissage ni oracle) lisant uniquement `instruction` et `entree` ; contexte = texte entre `Gist :` et `Question :` ; cible = maison nommée dans l'instruction ou la question ; phrase `Le sceau de la maison X porte le code XX-999.` repérée dans le contexte, section citée, `inconnu` si mode ref
… [6647 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =\\|add_argument' tools/r31_baseline.py | head -80", "description": "Outline baseline script"}`

  ```
20:RACINE = pathlib.Path(__file__).resolve().parents[1]
21:TEST_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "test.jsonl"
22:CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "controles_negatifs.jsonl"
23:JSON_DEFAUT = RACINE / "reports" / "r31-baseline.json"
24:WORK_DEFAUT = RACINE / "work" / "r31-baseline"
25:DATE_DEFAUT = "2026-12-18"
26:TACHES = ("repondre", "resumer", "extraire", "refuser")
28:CRITERES_PRE_ENREGISTRES = {
65:NOM = r"[^\W\d_][\w'’\-]*"
66:RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
67:RE_MAISON = re.compile(r"\bmaison\s+(" + NOM + r")")
68:RE_FAIT = re.compile(r"Le sceau de la maison (" + NOM + r") porte le code ([A-Z]{2}-\d{3})\.")
69:RE_SECTION = re.compile(r"(?:^|\n)\s*Section\s+(\d+)\.\s*")
70:RE_QUESTION = re.compile(r"(?:^|\n+)\s*Question\s*:\s*(.*)\Z", re.S)
71:RE_CITATION_FIN = re.compile(r"\(section \d+\)\Z")
72:def hache(texte: str) -> str:
76:def hache_criteres(criteres: dict) -> str:
80:def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
85:def extraire_contexte(entree: str) -> str:
93:def extraire_question(entree: str) -> str:
98:def decouper_sections(contexte: str) -> list[tuple[int | None, str]]:
111:def detecter_mode(instructio
… [1496 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =\\|add_argument' tools/r31_jeux_bornes.py | head -80", "description": "Outline dataset generator"}`

  ```
35:RACINE = pathlib.Path(__file__).resolve().parent.parent
36:OUTILS = RACINE / "tools"
42:SORTIE_DEFAUT = RACINE / "work" / "r31-jeux-bornes"
43:JSON_DEFAUT = RACINE / "reports" / "r31-jeux-bornes.json"
44:BUDGET_JETONS_DEFAUT = 900
45:ESTIMATEUR_JETONS = (
55:CRITERES_PRE_ENREGISTRES = {
77:def criteres_derives(documents: int, val: int, test: int, budget: int = BUDGET_JETONS_DEFAUT) -> dict:
102:def hache(texte: str) -> str:
106:def hache_criteres(criteres: dict) -> str:
110:def compter_jetons(texte: str) -> int:
119:def phrases(texte: str) -> list[str]:
123:def gist_borne(doc: dict) -> str:
131:def contexte_borne(doc: dict, question: str, budget: int = BUDGET_JETONS_DEFAUT,
168:def question_de_entree(entree: str) -> str:
175:def _arrondi(x: float, n: int = 1) -> float:
179:def _stats_jetons(valeurs: list[int], par_cle: dict[str, list[int]] | None = None) -> dict:
194:def mesurer_bornes(base: dict, docs: list[dict], exemples: list[dict],
404:def generer_bornes(corpus: str | pathlib.Path = r31.CORPUS_DEFAUT, documents: int = 36,
456:def _jsonl(lignes: list[dict]) -> str:
462:def ecrire_sorties(resultat: dict, dossier: str | pathlib.Path = SORTIE_DEFAUT,
498:def main(argv: list[str
… [769 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 60, "limit": 140}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
60:         "et si les deux ablations (entrée fermée, entrée mélangée) font strictement baisser "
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
82:         return [json.loads(ligne) for ligne in f if ligne.str
… [4646 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\np='work/r31-jeux-bornes/test.jsonl'\nlignes=[json.loads(l) for l in open(p)]\nprint(\"n=\",len(lignes))\nex=lignes[0]\nprint(\"keys:\",list(ex.keys()))\nfor k,v in ex.items():\n    print(\"---\",k,\"---\")\n    print(str(v)[:700])\nprint(\"=== doc_ids:\", … [160 caractères tronqués]`

  ```
n= 24
keys: ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
--- id ---
doc000-repondre
--- tache ---
repondre
--- instruction ---
Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».
--- entree ---
Gist :

Section 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par des parodies de sa composition quelques parodies de morceaux de poésie anglais, qui n'avaient de valeur que pour des enfants anglais; et aussi, de ce qu'il a su donner en jeux de mots français les équivalents des jeux de mots anglais, dont la traduction n'était pas possible.]

Notre barque glisse sur l'onde Que dorent de brûlants rayons; Sa marche lente et vagabonde Témoigne que des bras mignons, Pleins d'ardeur, mais encore novices, Tout fiers de ce nouveau travail, Mènent au gré de leurs caprices Les rames et le gouvernail.. Le sceau de la maison Dor
… [3521 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '395,470p' tools/r31_jeux_bornes.py", "description": "Read generator core section"}`

  ```
"pre_enregistres_utilises": criteres == CRITERES_PRE_ENREGISTRES,
        "ok": checks,
        "nb_ok": sum(1 for v in checks.values() if v),
        "nb_criteres": len(checks),
        "tous_ok": all(checks.values()),
    }
    return stats


def generer_bornes(corpus: str | pathlib.Path = r31.CORPUS_DEFAUT, documents: int = 36,
                   val: int = 6, test: int = 6, sec_min: int = 8, sec_max: int = 12,
                   pps: int = 3, graine: int = 20261218, budget_jetons: int = BUDGET_JETONS_DEFAUT,
                   criteres: dict | None = None) -> dict:
    """Régénère les documents R31 à l'identique et construit les entrées bornées."""
    base = r31.generer(
        corpus=corpus, documents=documents, val=val, test=test,
        sec_min=sec_min, sec_max=sec_max, pps=pps, graine=graine,
    )
    docs = base["documents"]
    doc_par_id = {d["id"]: d for d in docs}
    if criteres is None:
        prod = (documents, val, test, sec_min, sec_max, pps, graine,
                budget_jetons) == (36, 6, 6, 8, 12, 3, 20261218, BUDGET_JETONS_DEFAUT)
        criteres = (CRITERES_PRE_ENREGISTRES if prod
                    else criteres_derives(documents, val, test, budget_j
… [1807 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nlignes=[json.loads(l) for l in open('work/r31-jeux-bornes/test.jsonl')]\nfor l in lignes[:4]:\n    print(\"ID\",l['id'],\"tache\",l['tache'])\n    print(\"INSTR:\",l['instruction'])\n    print(\"SORTIE:\",repr(l['sortie']))\n    print(\"CITATION:\",l['cit … [252 caractères tronqués]`

  ```
ID doc000-repondre tache repondre
INSTR: Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».
SORTIE: 'Le sceau de la maison Dorval porte le code XE-385. (section 1)'
CITATION: (section 1) SECTION: 1 CODE: XE-385
QUESTION: Quel est le code du sceau de la maison Dorval ?
ENTREE_TAIL: 'venu; ainsi, quand le Lapin fut près d\'elle, elle lui dit d\'une voix humble et timide, "Je vous en prie, Monsieur--" Le Lapin tressaillit d\'épouvante, laissa tomber les gants et l\'éventail, se mit à courir à toutes jambes et disparut dans les ténèbres. Un billet égaré porte le code PE-279.\n\nQuestion : Quel est le code du sceau de la maison Dorval ?'

ID doc000-resumer tache resumer
INSTR: Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. Inclus le code du sceau de la maison Dorval et termine par « (section N) ».
SORTIE: 'Le document évoque plusieurs récits ; le sceau de la maison Dorval porte le code XE-385. (section 1)'
CITATION: (section 1) SECTION: 1 CODE: XE
… [1838 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 200, "limit": 110}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
200: 
201: 
202: def noter(exemple: dict, pred: dict) -> dict:
203:     tache = exemple["tache"]
204:     attendu_inconnu = exemple["sortie"] == "inconnu"
205:     if attendu_inconnu:
206:         contenu = pred["sortie"] == "inconnu"
207:     else:
208:         code = exemple.get("code_attendu")
209:         contenu = bool(code and code in pred["sortie"])
210:     reference = exemple.get("code_attendu") or exemple.get("code_cible")
211:     return {
212:         "exactitude": pred["sortie"] == exemple["sortie"],
213:         "contenu": contenu,
214:         "format": format_ok(tache, pred["sortie"], exemple["entree"]),
215:         "citation": pred["citation"] == exemple["citation"],
216:         "code_emis": bool(RE_CODE.search(pred["sortie"])),
217:         "code_cible_emis": bool(reference and reference in pred["sortie"]),
218:     }
219: 
220: 
221: def _stats(lignes: list[dict]) -> dict:
222:     n = len(lignes)
223:     out: dict = {"n": n}
224:     for cle in ("exactitude", "contenu", "format", "citation"):
225:         ok = sum(1 for r in lignes if r["notes"][cle]
… [3529 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,collections\nlignes=[json.loads(l) for l in open('work/r31-jeux-bornes/controles_negatifs.jsonl')]\nprint(\"n=\",len(lignes),\"keys=\",list(lignes[0].keys()))\nprint(collections.Counter(l['controle_negatif'] for l in lignes))\nprint(collections.Counter(l[' … [154 caractères tronqués]`

  ```
n= 72 keys= ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'code_cible', 'controle_negatif']
Counter({'closed_book': 36, 'wrong_gist': 36})
Counter({'repondre': 72})
{'id': 'doc000-neg-closed-book', 'tache': 'repondre', 'instruction': "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l'information. Si l'informati", 'entree': 'Question : Quel est le code du sceau de la maison Dorval ?', 'sortie': 'inconnu', 'citation': 'aucune', 'source_hash': '28c60a69f3c2b134ff367499a7d7e8144b668291ab8e0132e26f28671f84b6cc', 'split': 'test', 'doc_id': 'doc000', 'question': 'Quel est le code du sceau de la maison Dorval ?', 'gist': 'None', 'section_fait': '1', 'code_attendu': 'None', 'code_cible': 'XE-385', 'controle_negatif': 'closed_book'}
{'id': 'doc000-neg-wrong-gist', 'tache': 'repondre', 'instruction': "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section qui contient l
… [844 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 310, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py", "offset": 390, "limit": 75}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
310:             ligne["ablation"] = ablation
311:         ligne.update({
312:             "sortie_predite": r["pred"]["sortie"],
313:             "citation_predite": r["pred"]["citation"],
314:             "section_predite": r["pred"]["section"],
315:             "code_predit": r["pred"]["code"],
316:             "entite_cible": r["pred"]["entite"],
317:             "exactitude": r["notes"]["exactitude"],
318:             "contenu_ok": r["notes"]["contenu"],
319:             "format_ok": r["notes"]["format"],
320:             "citation_ok": r["notes"]["citation"],
321:             "code_emis": r["notes"]["code_emis"],
322:         })
323:         lignes.append(ligne)
324:     return lignes
325: 
326: 
327: def evaluer(test_path=TEST_DEFAUT, controles_path=CONTROLES_DEFAUT, date=DATE_DEFAUT,
328:             work=WORK_DEFAUT, json_path=JSON_DEFAUT):
329:     test = charger_jsonl(test_path)
330:     controles = charger_jsonl(controles_path)
331:     t_global, t_par_tache, t_notes = evaluer_exemples(test)
332:     c_global, _, c_notes = evaluer_exemples(controles)
333:     p
… [3300 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_baseline.py</path>
<type>file</type>
<content>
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
412: 
413: def ecrire_jsonl(chemin, lignes: list[dict]) -> None:
414:     chemin = pathlib.Path(chemin)
415:     chemin.parent.mkdir(parents=True, exi
… [2606 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_baseline.py", "limit": 90}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_baseline.py</path>
<type>file</type>
<content>
1: """Tests rapides (<10 s) de la baseline classique R31 bornée (étape 1b).
2: 
3: Couvre : extracteur déterministe de surface sans oracle, évaluation test + contrôles
4: négatifs fournis (closed-book / wrong-gist) + ablations entrée fermée / entrée mélangée,
5: métriques exactitude / format / citation par instruction, JSON strict, CLI et
6: déterminisme, intégrité des livrables. Aucun GPU, aucun fichier existant modifié.
7: """
8: from __future__ import annotations
9: 
10: import json
11: import pathlib
12: import subprocess
13: import sys
14: import tempfile
15: import unittest
16: 
17: RACINE = pathlib.Path(__file__).resolve().parents[2]
18: for _p in (RACINE, RACINE / "tools"):
19:     if str(_p) not in sys.path:
20:         sys.path.insert(0, str(_p))
21: 
22: import r31_baseline as rb  # noqa: E402
23: 
24: INSTR_REPONDRE = (
25:     "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. "
26:     "Termine ta réponse par « (section N) » où N est le numéro de la section qui contient "
27:     "l'information. Si l'information 
… [3138 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/r31_jeux.py", "description": "Read R31 base generator header"}`

  ```
#!/usr/bin/env python3
"""r31_jeux.py — R3.1 étape 1 : jeux de restitution SFT (répondre, résumer, extraire, refuser).

Construit des documents synthétiques français multi-sections à partir de paragraphes réels
du corpus, avec un fait planté (code unique), des distracteurs (dont quasi-appariements),
un partage strict par document train/val/test, et des contrôles négatifs marqués
(closed-book et wrong-gist) qui doivent échouer par construction.

Réutilise par import tools/r21_gist.py (paragraphes, inserer_au_milieu, code) sans le modifier.
Sorties : work/r31-jeux/{train,val,test,controles_negatifs}.jsonl + reports/r31-jeux.json strict.

Usage :
  python3 tools/r31_jeux.py --documents 36 --val 6 --test 6
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import pathlib
import random
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
OUTILS = RACINE / "tools"
if str(OUTILS) not in sys.path:
    sys.path.insert(0, str(OUTILS))

import r21_gist as r21  # noqa: E402  (réutilisation par import, sans modification)

CORPUS_DEFAUT = RACINE / "data" / "corpus_fr_litterature.txt"
SORTIE_DEFAUT = RACINE / "work" /
… [3393 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def \\|CORPUS_DEFAUT\\|CHAMPS_EXEMPLE\\|INSTRUCTIONS\\|RE_' tools/r31_jeux.py | head -80", "description": "Outline R31 base generator"}`

  ```
33:CORPUS_DEFAUT = RACINE / "data" / "corpus_fr_litterature.txt"
38:CHAMPS_EXEMPLE = (
44:INSTRUCTIONS = {
74:def hache(texte: str) -> str:
78:def texte_document(sections: list[str]) -> str:
84:def gist_extractif(doc: dict, max_chars: int = 900) -> str:
94:def code_unique(rng: random.Random, vus: set[str]) -> str:
102:def nom_unique(rng: random.Random, interdits: set[str], textes: list[str]) -> str:
113:def construire_document(paras: list[str], i: int, rng: random.Random, pps: int,
161:def instruction_pour(tache: str, nom: str) -> str:
162:    return INSTRUCTIONS[tache].replace("la maison demandée", f"la maison {nom}")
165:def question_doc(doc: dict) -> str:
169:def construire_exemples(doc: dict) -> list[dict]:
182:    def exemple(tache: str, question: str, question_entree: str, sortie: str,
191:        return {k: e[k] for k in CHAMPS_EXEMPLE}
220:def construire_negatifs(docs: list[dict]) -> list[dict]:
258:def generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,
313:def mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:
375:        all(set(CHAMPS_EXEMPLE) <= set(e) for e in exemples)
376:        and all(k in CHAMPS_EXEMPLE for k in c
… [307 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 113, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 193, "limit": 75}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
113: def construire_document(paras: list[str], i: int, rng: random.Random, pps: int,
114:                         sec_min: int, sec_max: int, vus_codes: set[str],
115:                         noms_utilises: set[str]) -> dict:
116:     n = rng.randint(sec_min, sec_max)
117:     besoin = n * pps
118:     debut = i * (sec_max * pps)
119:     blocs = list(paras[debut:debut + besoin])
120:     if len(blocs) < besoin:
121:         raise ValueError(
122:             f"corpus trop court : {len(blocs)} paragraphes pour le document {i}, "
123:             f"il en faut {besoin} (index de départ {debut})"
124:         )
125:     textes_sources = list(blocs)
126:     nom = nom_unique(rng, noms_utilises, [" ".join(blocs)])
127:     noms_utilises.add(nom)
128:     fait = code_unique(rng, vus_codes)
129:     phrase_fait = f"Le sceau de la maison {nom} porte le code {fait}."
130:     section_fait = rng.randint(1, n)
131:     idx_fait = (section_fait - 1) * pps + (pps // 2)
132:     blocs[idx_fait] = r21.inserer_au_milieu(blocs[idx_fait], phrase_fait)
133: 
134:     libres = [k for k in range(1
… [2830 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
193:     return [
194:         exemple(
195:             "repondre", q_code, q_code,
196:             f"Le sceau de la maison {nom} porte le code {fait}. {citation}",
197:             citation, fait,
198:         ),
199:         exemple(
200:             "resumer", "Résume le document en une phrase courte avec le code du sceau.",
201:             f"Résume le document en une phrase courte en incluant le code du sceau "
202:             f"de la maison {nom}.",
203:             f"Le document évoque plusieurs récits ; le sceau de la maison {nom} "
204:             f"porte le code {fait}. {citation}",
205:             citation, fait,
206:         ),
207:         exemple(
208:             "extraire", f"Extrais le span exact qui donne le code du sceau de la maison {nom}.",
209:             f"Extrais le span exact du document qui donne le code du sceau de la maison {nom}.",
210:             doc["phrase_fait"], citation, fait,
211:         ),
212:         exemple(
213:             "refuser", f"Quel est le code du sceau de la maison {doc['nom_absent']} ?",
214:             f"Quel est le
… [3007 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def ' tools/r21_gist.py | head -40; ls -la data/corpus_fr_litterature.txt; python3 -c \"print(open('data/corpus_fr_litterature.txt').read()[:300])\"", "description": "Inspect corpus and r21 helpers"}`

  ```
59:def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
79:def code(rng: random.Random) -> str:
83:def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
91:def construire_document(paras: list[str], i: int, rng: random.Random,
118:def deplacer(doc: dict, cible: int) -> list[str]:
127:def gist(doc: dict) -> str:
137:def prompt_document(sections: list[str]) -> str:
142:def phrase_voisine(doc: dict, mot: str) -> str:
151:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
178:def section_du_fait(nom: str, n: int) -> int:
183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
199:def main() -> int:
-rw-r--r--. 1 stephane stephane 17031747 17 oct 18:26 data/corpus_fr_litterature.txt
Au lecteur

  Cette version électronique reproduit dans son intégralité
  la version originale.

  La ponctuation n'a pas été modifiée hormis quelques corrections
  mineures.

  L'orthographe a été conservée. Seuls quelques mots ont été modifiés.
  La liste des modifications se trouve à la fin du te
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py", "offset": 268, "limit": 55}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_jeux.py</path>
<type>file</type>
<content>
268:     if len(paras) < besoin_max:
269:         raise ValueError(f"corpus trop court : {len(paras)} paragraphes < {besoin_max} requis")
270: 
271:     rng_split = random.Random(graine + 1)
272:     indices = list(range(documents))
273:     rng_split.shuffle(indices)
274:     split_de = {}
275:     for k, i in enumerate(indices):
276:         split_de[i] = "test" if k < test else ("val" if k < test + val else "train")
277: 
278:     rng = random.Random(graine)
279:     vus_codes: set[str] = set()
280:     noms_utilises: set[str] = set()
281:     docs = []
282:     for i in range(documents):
283:         doc = construire_document(paras, i, rng, pps, sec_min, sec_max,
284:                                   vus_codes, noms_utilises)
285:         doc["split"] = split_de[i]
286:         doc_texte = texte_document(doc["sections"])
287:         if doc["phrase_fait"] not in doc_texte:
288:             raise AssertionError(f"span du fait absent du document {doc['id']}")
289:         if doc["nom_absent"].lower() in doc_texte.lower():
290:             raise AssertionError(f"entité absen
… [1667 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/r21_gist.py; sed -n '80,105p' tools/r21_gist.py", "description": "Read paragraph and code helpers"}`

  ```
#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist` 
… [3811 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,110p' tools/r31_jeux_bornes.py", "description": "Read bornes criteria and helpers"}`

  ```
#!/usr/bin/env python3
"""r31_jeux_bornes.py — R3.1 étape 1b : variante bornée des jeux de restitution SFT.

Mêmes documents et splits que `tools/r31_jeux.py` (régénérés à l'identique par import de
`r31.generer` avec la même graine), mêmes 4 instructions et mêmes sorties, mais l'entrée
n'est plus le document entier : c'est un contexte borné de type gist + région :
  - gist extractif de la section du fait (phrase du fait ± 1 phrase) ;
  - région compagnonne : dernière section du document (ou section 1 si le fait est dans la
    dernière), tronquée à la frontière de phrase pour tenir dans le budget de jetons ;
  - question d'origine (même texte que R31).
Les contrôles négatifs closed-book et wrong-gist sont conservés (le wrong-gist utilise
l'entrée bornée d'un autre document du même split).

Les critères de contrôle sont PRÉ-ENREGISTRÉS dans `CRITERES_PRE_ENREGISTRES` (ci-dessous),
gelés avant l'exécution, et le JSON écrit contient leur empreinte SHA-256 et le verdict.

Réutilise par import `tools/r31_jeux.py` (lui-même réutilise `tools/r21_gist.py`) sans les
modifier. Sorties : work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl +
reports/r31-jeux-bornes.json strict (sans
… [3340 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, statistics\nsys.path.insert(0,'tools')\nimport r21_gist as r21, r31_jeux_bornes as rb\nparas=r21.paragraphes(rb.RACINE/'data'/'corpus_fr_litterature.txt')\nprint(\"n paras\",len(paras))\nlens=[len(p) for p in paras[:2000]]\nprint(\"chars min/med/max\",min( … [183 caractères tronqués]`

  ```
n paras 20293
chars min/med/max 200 423.5 6813
tokens median 104.0
  ```

