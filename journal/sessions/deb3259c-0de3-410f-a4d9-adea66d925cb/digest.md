# Session DSH — relecture

- identifiant : `deb3259c-0de3-410f-a4d9-adea66d925cb`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 02:56:43
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre-16sections-seed2.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de **R21 filtre classique 16 sections, graine 20261204 (2e graine)** à partir de `reports/r21-filtre-16sections-seed2.json` (30 documents, 16 sections, bras filtre/filtre_section/bm25/bm25_top3/full/closed_book, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144, graine 20261204), du pré-enregistrement `work/nuit-1218/prereg-r21-filtre-16s-seed2.md`, et des fiches `reports/rapport-r21-filtre-16sections.md` (graine 20261203 : filtre 93,3 %, bm25_top3 100 %, full 16,7 %, 20/30 tronqués) + `reports/rapport-r21-filtre.md` (12 sections reconstituée) à référencer sans les réécrire. Chiffres seed2 à vérifier : filtre 83,3 % (25/30), citation_2 43,3 %, bm25 83,3 %, bm25_top3 96,7 % (code inventé 3,3 %), full 16,7 %, closed_book 0/100 % refus, instrument 30/30 précision 1,0 ; comparer les deux graines (moyenne filtre ~88,3 %, bm25_top3 ~98,3 %, full 16,7 stable) et la troncature ; identifier tout écart/détail dans le JSON. Dispositif, contrôles, ce qui pourrait le rendre faux, limites (2 graines, n=30, doc synthétiques, un modèle, 32 sections OOM non mesuré), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r21-filtre-16sections-seed2.md` uniquement.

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

⏵ Inspection des sources JSON et pré-enregistrement pour la fiche seed2

- **bash** `{"command": "ls -l reports/r21-filtre-16sections-seed2.json work/nuit-1218/prereg-r21-filtre-16s-seed2.md reports/rapport-r21-filtre-16sections.md reports/rapport-r21-filtre.md 2>&1; wc -l reports/r21-filtre-16sections-seed2.json work/nuit-1218/prereg-r21-filtre-16s-seed2.md reports/rapport-r21-filt … [106 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 49260 19 déc 02:53 reports/r21-filtre-16sections-seed2.json
-rw-------. 1 stephane stephane 20858 19 déc 01:25 reports/rapport-r21-filtre-16sections.md
-rw-------. 1 stephane stephane 21180 19 déc 01:59 reports/rapport-r21-filtre.md
-rw-------. 1 stephane stephane   989 19 déc 02:33 work/nuit-1218/prereg-r21-filtre-16s-seed2.md
 2087 reports/r21-filtre-16sections-seed2.json
   14 work/nuit-1218/prereg-r21-filtre-16s-seed2.md
  249 reports/rapport-r21-filtre-16sections.md
  249 reports/rapport-r21-filtre.md
 2599 total
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r21-filtre-16sections-seed2.json'\nd=json.load(open(p))\nprint(type(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        if isinstance(v,(str,int,float,bool)) or v is None:\n            print('SCALAR',k,repr(v)[:300])\n        elif is … [206 caractères tronqués]`

  ```
<class 'dict'>
SCALAR schema 'drave.r21-filtre'
SCALAR version 1
SCALAR date '2026-12-04'
DICT dispositif keys ['modele', 'documents', 'sections', 'entite', 'pre', 'post', 'graine']
DICT resume keys ['filtre', 'filtre_section', 'bm25', 'bm25_top3', 'full', 'closed_book', 'filtre_instrument']
DICT details keys ['filtre', 'filtre_section', 'bm25', 'bm25_top3', 'full', 'closed_book']
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-r21-filtre-16s-seed2.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-filtre-16s-seed2.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 filtre 16 sections, graine 20261204 (2e graine)
2: 
3: - **Horodatage** : 2026-12-19 02:34 EST (écrit avant lancement).
4: - **Question** : la mesure filtre classique 16 sections (graine 20261203 : filtre 93,3 %,
5:   filtre_section 83,3 %, bm25 93,3 %, bm25_top3 100 %, full 16,7 %, 20/30 tronqués) se
6:   reproduit-elle à une deuxième graine de documents ?
7: - **Dispositif** : `tools/r21_filtre.py` (non modifié), 30 documents, `--sections 16`,
8:   `--conditions filtre,filtre_section,bm25,bm25_top3,full,closed_book`, `--jetons 64`,
9:   `--max-entree 6144`, **`--graine 20261204`**, JSON `reports/r21-filtre-16sections-seed2.json`,
10:   GPU0.
11: - **Critère** : descriptif ; tableau par bras graine1/graine2, écart des taux, contrôles
12:   closed_book ~0 %, instrument 30/30 ; noter troncature et limites.
13: - **Limites** : documents synthétiques, un modèle 3B, deux graines, filtre oracle d'entité,
14:   fenêtre 16 sections tronquée à 6 144 ; 32 sections non mesuré (OOM).

(End of file - total 14 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nprint('DISPOSITIF:', json.dumps(d['dispositif'], ensure_ascii=False, indent=1)[:1500])\nprint('RESUME:', json.dumps(d['resume'], ensure_ascii=False, indent=1)[:2500])\nfor k,v in d['details'].i … [160 caractères tronqués]`

  ```
DISPOSITIF: {
 "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "documents": 30,
 "sections": 16,
 "entite": "sceau de la maison",
 "pre": [
  "ancien",
  "ancienne",
  "autre",
  "grand",
  "grande",
  "même",
  "nouveau",
  "nouvelle",
  "petit",
  "petite",
  "premier",
  "première",
  "vieille",
  "vieux"
 ],
 "post": [
  "principal",
  "principale",
  "second",
  "seconde",
  "voisin",
  "voisine",
  "voisines",
  "voisins"
 ],
 "graine": 20261204
}
RESUME: {
 "filtre": {
  "n": 30,
  "correct": 0.8333,
  "citation_2": 0.4333,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 118.1
 },
 "filtre_section": {
  "n": 30,
  "correct": 0.8333,
  "citation_2": 0.0,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 545.4
 },
 "bm25": {
  "n": 30,
  "correct": 0.8333,
  "citation_2": 0.4333,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 118.1
 },
 "bm25_top3": {
  "n": 30,
  "correct": 0.9667,
  "citation_2": 0.0,
  "code_invente": 0.0333,
  "refus": 0.0,
  "entree_jetons_moyen": 165.2
 },
 "full": {
  "n": 30,
  "correct": 0.1667,
  "citation_2": 0.06
… [530 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nfor arm,rows in d['details'].items():\n    print('\\nARM',arm,'O=0:', type(rows[0]), json.dumps(rows[0], ensure_ascii=False)[:1200])\n    print(' keys:', sorted(rows[0].keys()) if isinstance(ro … [80 caractères tronqués]`

  ```
ARM filtre O=0: <class 'dict'> {"correct": true, "citation": 2, "code_invente": false, "refus": false, "id": "doc00", "entree_jetons": 118, "filtre_exact": true, "filtre_bonne_phrase": true, "sortie": "TA-461 (section 2)"}
 keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']

ARM filtre_section O=0: <class 'dict'> {"correct": false, "citation": 16, "code_invente": false, "refus": false, "id": "doc00", "entree_jetons": 515, "filtre_exact": true, "filtre_bonne_phrase": true, "sortie": "(section 16)"}
 keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']

ARM bm25 O=0: <class 'dict'> {"correct": true, "citation": 2, "code_invente": false, "refus": false, "id": "doc00", "entree_jetons": 118, "filtre_exact": true, "filtre_bonne_phrase": true, "sortie": "TA-461 (section 2)"}
 keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']

ARM bm25_top3 O=0: <class 'dict'> {"correct": true, "citation": 1, "code_invente": false, "refus": false, "id": "doc00", "entree_jetons": 153,
… [999 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nfor arm,rows in d['details'].items():\n    if not rows: continue\n    keys=sorted(rows[0].keys())\n    print('\\n===',arm,len(rows))\n    for k in keys:\n        vals=[r.get(k) for … [555 caractères tronqués]`

  ```
=== filtre 30
  citation sum 56 min 1 max 10
  code_invente sum 0 min False max False
  correct sum 25 min False max True
  entree_jetons sum 3543 min 118 max 119
  filtre_bonne_phrase sum 30 min True max True
  filtre_exact sum 30 min True max True
  id top [('doc00', 1), ('doc01', 1), ('doc02', 1), ('doc03', 1), ('doc04', 1)]
  refus sum 0 min False max False
  sortie top [('TA-461 (section 2)', 1), ('RC-807 (section 1)', 1), ('Le code du sceau de la maison est KE-689. (section 2)', 1), ('Le code du sceau de la maison est TC-884. (section 1)', 1), ('(Zone 3, section 10)', 1)]

=== filtre_section 30
  citation sum 450 min 1 max 16
  code_invente sum 0 min False max False
  correct sum 25 min False max True
  entree_jetons sum 16361 min 334 max 1419
  filtre_bonne_phrase sum 30 min True max True
  filtre_exact sum 30 min True max True
  id top [('doc00', 1), ('doc01', 1), ('doc02', 1), ('doc03', 1), ('doc04', 1)]
  refus sum 0 min False max False
  sortie top [('(section 16)', 5), ('Le code du sceau de la maison est RC-807 (section 16) (section N)', 1), ('Le code du sceau de la maison est KE-689 (section 16)', 1), ('Le code du sceau de la maison est TC-884 (section 16) (section N)'
… [2318 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nD=d['details']\n# citation==2 counts\nfor arm,rows in D.items():\n    c2=sum(1 for r in rows if r.get('citation')==2)\n    print(arm,'cit==2:',c2, 'citcounts:', dict(sorted(collect … [626 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
TypeError: '<' not supported between instances of 'NoneType' and 'int'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nrows=d['details']['full']\ntok=[r['entree_jetons'] for r in rows]\nprint('full tokens sorted:', sorted(tok))\nprint('count ==6144:', sum(1 for t in tok if t==6144), '>=6144:', sum(1 for t in to … [612 caractères tronqués]`

  ```
full tokens sorted: [4849, 5010, 5148, 5294, 5511, 5736, 5771, 5819, 6037, 6077, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144, 6144]
count ==6144: 20 >=6144: 20
filtre ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
filtre_section ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
bm25 ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
bm25_top3 ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
full ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
closed_book ids ok: True extra keys: ['citation', 'code_invente', 'correct', 'entree_jetons', 'filtre_bonne_phrase', 'filtre_exact', 'id', 'refus', 'sortie']
filtre_section cit=16 count: 28
filtre_se
… [961 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nD=d['details']\nfor arm,rows in D.items():\n    c2=sum(1 for r in rows if r.get('citation')==2)\n    cnt=collections.Counter(r['citation'] for r in rows)\n    print(arm,'cit==2:',c … [448 caractères tronqués]`

  ```
filtre cit==2: 13 citcounts: {1: 13, 2: 13, 3: 1, 4: 1, 10: 1, None: 1}
filtre_section cit==2: 0 citcounts: {1: 2, 16: 28}
bm25 cit==2: 13 citcounts: {1: 13, 2: 13, 3: 1, 4: 1, 10: 1, None: 1}
bm25_top3 cit==2: 0 citcounts: {1: 29, None: 1}
full cit==2: 2 citcounts: {2: 2, 3: 4, 4: 2, 7: 1, 10: 1, None: 20}
closed_book cit==2: 0 citcounts: {4: 30}
filtre==bm25: True

WRONG filtre 5
  ('doc04', '(Zone 3, section 10)', 10, False, 119)
  ('doc11', '(Vers 5ème phrase du texte) (section N)', None, False, 118)
  ('doc12', '(Section 1)', 1, False, 118)
  ('doc18', '(Résumé) (section 2)', 2, False, 118)
  ('doc22', '(Zone de sécurité 4)(section 3)', 3, False, 119)

WRONG filtre_section 5
  ('doc00', '(section 16)', 16, False, 515)
  ('doc06', '(section 16)', 16, False, 646)
  ('doc13', '(section 16)', 16, False, 771)
  ('doc14', '(section 16)', 16, False, 655)
  ('doc15', '(section 16)', 16, False, 407)

WRONG bm25_top3 1
  ('doc26', 'KF-702 (section N) (section N)', None, True, 155)

WRONG full 25
  ('doc00', 'Selon le texte, le code du sceau de la maison est RB-707.', None, True, 6144)
  ('doc01', 'VG-300 (section 4)', 4, True, 5771)
  ('doc02', 'ND-235 (section 3)', 3, True, 5294)
  ('d
… [2744 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
1: # R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées
2: > **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)** (citation §2 **3,3 %, 1/30**, et non 0/30), `full` **16,7 % (5/30)** avec **73,3 % (22/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **20/30 entrées `full` (66,7 %) au plafond de 6 144 jetons**.
3: > **Mesure** : JSON strict [`reports/r21-filtre-16sections.json`](r21-filtre-16sections.json) (schéma `drave.r21-filtre` v1, n = 30 par bras, 6 bras), run terminé le 2026-12-19 01:09:14 EST (`rc=0`, `work/nuit-1218/r21/filtre-16sections.done`).
4: > **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64
… [6776 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée de la fiche seed1 et vérification des écarts/détails JSON

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "offset": 71, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
71:   (2026-12-19 01:09). Le JSON est non suivi par Git (`??`).
72: 
73: ## 3. Résultats mesurés — 16 sections, 30 documents par bras
74: 
75: Taux en % (effectif), jetons d'entrée en moyenne par document. Source :
76: `reports/r21-filtre-16sections.json`, `resume` et `details`.
77: 
78: | bras | correct | citation §2 (`citation_2`) | code inventé | refus | jetons d'entrée |
79: |---|---:|---:|---:|---:|---:|
80: | `filtre` | **93,3 % (28/30)** | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) |
81: | `filtre_section` | 83,3 % (25/30) | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 545,3 (334–1 419) |
82: | `bm25` | 93,3 % (28/30) | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) |
83: | `bm25_top3` | **100,0 % (30/30)** | 3,3 % (1/30) | 0,0 % (0/30) | 0,0 % (0/30) | 165,0 (153–308) |
84: | `full` | 16,7 % (5/30) | 3,3 % (1/30) | **73,3 % (22/30)** | 0,0 % (0/30) | 5 937,7 (4 847–6 144) |
85: | `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 (100–100) |
86: 
87: **Instrument.** `filtre
… [4732 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nD=d['details']\n# full correct docs and truncation\nfc=[r for r in D['full'] if r['correct']]\nprint('full correct:', [(r['id'],r['entree_jetons'],r['citation']) for r in fc])\nprint('full corr … [1407 caractères tronqués]`

  ```
full correct: [('doc03', 4849, 2), ('doc09', 6037, 2), ('doc15', 6144, None), ('doc17', 6144, None), ('doc21', 6144, None)]
full correct truncated: 3
full nontruncated correct/total: 2 10
full wrong nontrunc: [('doc01', True, 'VG-300 (section 4)'), ('doc02', True, 'ND-235 (section 3)'), ('doc04', True, 'PD-313 (section 10)'), ('doc06', True, 'SH-803 (section 3)'), ('doc08', True, 'TD-735 (section 3)'), ('doc11', True, 'KA-928 (section 4)'), ('doc16', True, 'NG-838 (section 7)'), ('doc18', True, 'TC-522 (section 3)')]
full no-code: ['doc19', 'doc24', 'doc28', 'doc29']
bm25_top3 citations: [1]
filtre_exact/bonne_phrase all true: True
full <6144: 10
filtre n 30 correct 0.8333 cit2 0.4333 inv 0.0 ref 0.0 tokmean 118.1
filtre_section n 30 correct 0.8333 cit2 0.0 inv 0.0 ref 0.0 tokmean 545.4
bm25 n 30 correct 0.8333 cit2 0.4333 inv 0.0 ref 0.0 tokmean 118.1
bm25_top3 n 30 correct 0.9667 cit2 0.0 inv 0.0333 ref 0.0 tokmean 165.2
full n 30 correct 0.1667 cit2 0.0667 inv 0.7 ref 0.0 tokmean 5937.7
closed_book n 30 correct 0.0 cit2 0.0 inv 0.0 ref 1.0 tokmean 100.0
  ```

- **bash** `{"command": "ls -l reports/r21-filtre*.json reports/rapport-r21-filtre*.md 2>&1; python3 - <<'PY'\nimport json, os\nfor p in ['reports/r21-filtre-16sections.json','reports/r21-filtre-seed2.json','reports/r21-filtre.json']:\n    if os.path.exists(p):\n        d=json.load(open(p))\n        print(p,'sc … [391 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 43604  4 déc 12:23 reports/r21-filtre-05b.json
-rw-r--r--. 1 stephane stephane 49617 19 déc 01:09 reports/r21-filtre-16sections.json
-rw-r--r--. 1 stephane stephane 49260 19 déc 02:53 reports/r21-filtre-16sections-seed2.json
-rw-r--r--. 1 stephane stephane 47872  4 déc 12:05 reports/r21-filtre.json
-rw-r--r--. 1 stephane stephane   556  4 déc 12:50 reports/r21-filtre-ordre.json
-rw-r--r--. 1 stephane stephane 47688  4 déc 12:14 reports/r21-filtre-seed2.json
-rw-------. 1 stephane stephane 20858 19 déc 01:25 reports/rapport-r21-filtre-16sections.md
-rw-------. 1 stephane stephane 21180 19 déc 01:59 reports/rapport-r21-filtre.md
reports/r21-filtre-16sections.json schema drave.r21-filtre date 2026-12-04 dispo 16 20261203 docs 30
 resume filtre/bm25_top3/full: {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1} {'n': 30, 'correct': 1.0, 'citation_2': 0.0333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 165.0} {'n': 30, 'correct': 0.1667, 'citation_2': 0.0333, 'code_invente': 0.7333, 'refus': 0.0, 'entree_jetons_moyen': 5937.7}
reports/r21-filtre-seed2.json schema drave.r21-filtr
… [893 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre.md</path>
<type>file</type>
<content>
1: # R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées
2: > **Fiche reconstituée le 2026-12-19 depuis `reports/r21-filtre.json`** (l'original 12 sections n'avait pas été rédigé ; aucun JSON ni outil modifié).
3: > **Chiffre** : 30 documents, 12 sections, graine 20261203 — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)**, `full` **13,3 % (4/30)** avec **86,7 % (26/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **3/30 entrées `full` (10,0 %) à 6 144 jetons**.
4: > **Mesure** : JSON strict [`reports/r21-filtre.json`](r21-filtre.json) (schéma `drave.r21-filtre` v1, `date` 2026-12-04, n = 30 par bras, 6 bras), commit `2c50496be` ; log `work/memoire/r21-filtre.log` (hors Git).
5: > **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`
… [6800 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "offset": 151, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
151: **`full` à 12 sections.** 4/30 exacts, tous non tronqués (4/27 non tronqués justes, 0/3 tronqués) ;
152: à 16 sections, 5/30 exacts (1/10 non tronqués, 4/20 tronqués) et 20/30 entrées au plafond. La
153: dégradation de la citation (`citation_2` 3/30 → 1/30) et la multiplication des troncatures
154: accompagnent la fenêtre plus longue, mais `full` reste bas même sans troncature (1/10 à 16 sections,
155: 4/27 à 12 sections) : la troncature n'explique pas tout.
156: 
157: ## 5. Comparaison avec la fenêtre 16 sections gist
158: 
159: Le pendant `r21_gist.py` à 16 sections (`reports/rapport-r21-gist-16sections.md`, même modèle,
160: mêmes 30 documents, graine 20261203, `--max-entree 6144`) donne :
161: 
162: | mesure 16 sections | filtre (`r21_filtre.py`, ce JSON) | gist (`r21_gist.py`, rapport) |
163: |---|---:|---:|
164: | phrase / gist seule | `filtre` 93,3 % (28/30), 118,1 j | `gist` 93,3 % (28/30), 648,9 j, citation juste 80,0 % (24/30) |
165: | document entier | `full` 16,7 % (5/30), 5 937,7 j | `full2` 16,7 % (5/30), 5 937,7 j |
166: | code invent
… [5472 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nD16s1=json.load(open('reports/r21-filtre-16sections.json'))\nD12s1=json.load(open('reports/r21-filtre.json'))\nD12s2=json.load(open('reports/r21-filtre-seed2.json'))\nD16s2=json.load(open('reports/r21-filtre-16sections-seed2.json'))\nfor name,A,B in [('16s … [667 caractères tronqués]`

  ```
COMPARE 16s1 vs 12s1
 filtre         sorties identiques 30/30, correct diff 0, tokens diff 0
 filtre_section sorties identiques 1/30, correct diff 6, tokens diff 30
 bm25           sorties identiques 30/30, correct diff 0, tokens diff 0
 bm25_top3      sorties identiques 23/30, correct diff 0, tokens diff 12
 full           sorties identiques 2/30, correct diff 9, tokens diff 27
 closed_book    sorties identiques 30/30, correct diff 0, tokens diff 0

COMPARE 16s2 vs 12s2
 filtre         sorties identiques 30/30, correct diff 0, tokens diff 0
 filtre_section sorties identiques 0/30, correct diff 6, tokens diff 30
 bm25           sorties identiques 30/30, correct diff 0, tokens diff 0
 bm25_top3      sorties identiques 26/30, correct diff 0, tokens diff 12
 full           sorties identiques 2/30, correct diff 7, tokens diff 27
 closed_book    sorties identiques 30/30, correct diff 0, tokens diff 0

COMPARE 16s1 vs 16s2
 filtre         sorties identiques 0/30, correct diff 7, tokens diff 5
 filtre_section sorties identiques 5/30, correct diff 0, tokens diff 5
 bm25           sorties identiques 0/30, correct diff 7, tokens diff 5
 bm25_top3      sorties identiques 0/30, correct diff 1,
… [609 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "offset": 231, "limit": 20}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
231: - **Non mesuré** : nombre exact de jetons coupés par document, comportement au-delà de 6 144 sans
232:   troncature, et qualité de citation des bras sans étiquette de section.
233: - **Portée** : 30 documents synthétiques, une question à fait unique en section 2, un seul modèle 3B
234:   bf16, une graine, greedy 64 jetons, filtre à lexique de modificateurs et entité fixés à la main.
235: - **Sources** : `reports/r21-filtre-16sections.json` (non suivi Git), `work/nuit-1218/r21/filtre-16sections.log`
236:   et `.done`, `work/nuit-1218/prereg-r21-filtre-16sections.md` ; la fiche 12 sections attendue
237:   `reports/rapport-r21-filtre.md` n'existe pas.
238: 
239: ## 9. Prochaine action
240: 
241: 1. **Acquitter ou reconstituer** `reports/rapport-r21-filtre.md` (absent) à partir de
242:    `reports/r21-filtre.json` et `r21-filtre-seed2.json`, ou acter que `rapport-r21-gist.md`
243:    § 3 quinquies en tient lieu ; y expliciter que 88,3 % est la moyenne de deux graines.
244: 2. Rejouer `tools/r21_filtre.py` à 16 sections sur la graine **20261204** pour un
… [527 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/nuit-1218/ 2>&1 | head -50; echo '---'; ls -la work/nuit-1218/r21/ 2>&1 | tail -30; echo '---'; grep -rl \"20261204\" work/nuit-1218 2>/dev/null | head -20", "description": "Locate seed2 run logs and launcher"}`

  ```
total 200
drwxr-xr-x. 1 stephane stephane 2510 19 déc 02:43 .
drwxr-xr-x. 1 stephane stephane 9198 19 déc 02:02 ..
-rwx--x--x. 1 stephane stephane 2003 18 déc 18:55 lancer_n1_40k_48k.sh
-rwx--x--x. 1 stephane stephane 1443 18 déc 20:59 lancer_n1_seed2_40k.sh
-rwx--x--x. 1 stephane stephane  249 18 déc 23:34 lancer_n1_seed2_48k_apres_sftcourt.sh
-rwx--x--x. 1 stephane stephane 1452 18 déc 23:34 lancer_n1_seed2_48k.sh
-rwx--x--x. 1 stephane stephane  262 18 déc 20:59 lancer_n1_seed2_apres_32s.sh
-rwx--x--x. 1 stephane stephane  247 19 déc 00:23 lancer_n1_seed3_40k_apres_r22.sh
-rwx--x--x. 1 stephane stephane 1378 19 déc 02:32 lancer_n1_seed3_40k.sh
-rwx--x--x. 1 stephane stephane  242 19 déc 00:23 lancer_n1_seed3_48k_apres_3mo.sh
-rwx--x--x. 1 stephane stephane  254 19 déc 02:32 lancer_n1_seed3_48k_apres_40k.sh
-rwx--x--x. 1 stephane stephane 1383 19 déc 00:23 lancer_n1_seed3_48k.sh
-rwx--x--x. 1 stephane stephane 1398 19 déc 00:07 lancer_n2_3mo_apres_bruitees.sh
-rwx--x--x. 1 stephane stephane  271 18 déc 20:26 lancer_n2_large_apres_seeds.sh
-rw-------. 1 stephane stephane 1347 18 déc 19:56 lancer_n2_large.sh
-rwx--x--x. 1 stephane stephane  245 18 déc 21:26 lancer_n2_seed4.sh
-rwx-
… [4159 caractères tronqués]
  ```

- **bash** `{"command": "stat -c '%n %y' reports/r21-filtre-16sections-seed2.json work/nuit-1218/prereg-r21-filtre-16s-seed2.md 2>&1; git status --short reports/r21-filtre-16sections-seed2.json reports/rapport-r21-filtre-16sections-seed2.md 2>&1", "description": "Check JSON mtime and git status"}`

  ```
reports/r21-filtre-16sections-seed2.json 2026-12-19 02:53:53.369924748 -0500
work/nuit-1218/prereg-r21-filtre-16s-seed2.md 2026-12-19 02:33:22.782354542 -0500
?? reports/r21-filtre-16sections-seed2.json
  ```

- **read** `{"file_path": "work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh"}`
- **read** `{"file_path": "work/nuit-1218/r21/filtre-16sections-seed2.log"}`
- **read** `{"file_path": "work/nuit-1218/r21/filtre-16sections-seed2.done"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # Attend R22 store (GPU0) puis lance R21 filtre 16 sections graine 20261204 sur GPU0.
3: set -u
4: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
5: D=work/nuit-1218/r21
6: while [ ! -f work/nuit-1218/r22-store.done ]; do sleep 20; done
7: CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/r21_filtre.py \
8:   --documents 30 --sections 16 \
9:   --conditions filtre,filtre_section,bm25,bm25_top3,full,closed_book \
10:   --jetons 64 --max-entree 6144 --graine 20261204 \
11:   --json reports/r21-filtre-16sections-seed2.json > "$D/filtre-16sections-seed2.log" 2>&1
12: rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/filtre-16sections-seed2.done"

(End of file - total 12 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/r21/filtre-16sections-seed2.log</path>
<type>file</type>
<content>
1: Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   6%|▌         | 25/434 [00:00<00:01, 241.59it/s]Loading weights:  15%|█▍        | 63/434 [00:00<00:01, 306.91it/s]Loading weights:  23%|██▎       | 99/434 [00:00<00:01, 315.87it/s]Loading weights:  31%|███       | 134/434 [00:00<00:00, 328.63it/s]Loading weights:  40%|███▉      | 172/434 [00:00<00:00, 340.60it/s]Loading weights:  48%|████▊     | 208/434 [00:00<00:00, 338.05it/s]Loading weights:  56%|█████▌    | 243/434 [00:00<00:00, 332.11it/s]Loading weights:  65%|██████▍   | 280/434 [00:00<00:00, 342.68it/s]Loading weights:  73%|███████▎  | 315/434 [00:00<00:00, 344.40it/s]Loading weights:  81%|████████  | 350/434 [00:01<00:00, 345.21it/s]Loading weights:  89%|████████▊ | 385/434 [00:01<00:00, 328.16it/s]Loading weights:  96%|█████████▋| 418/434 [00:01<00:00, 320.39it/s]Loading weights: 100%|██████████| 434/434 [00:01<00:00, 329.72it/s]
2: modèle chargé · 30 documents · bras ['filtre', 'filtre_section', 'bm25', 'bm25_top3', 'full', 'closed_book']
3:   5/30 
… [730 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/r21/filtre-16sections-seed2.done</path>
<type>file</type>
<content>
1: rc=0 fin=2026-12-19 02:53:54

(End of file - total 1 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfiles={'16s1':'reports/r21-filtre-16sections.json','16s2':'reports/r21-filtre-16sections-seed2.json','12s1':'reports/r21-filtre.json','12s2':'reports/r21-filtre-seed2.json'}\ndata={k:json.load(open(v)) for k,v in files.items()}\nfor k,d in data.items():\n  … [1952 caractères tronqués]`

  ```
== 16s1 sections 16 graine 20261203
 filtre         corr  93.3 (28/30) cit2 33.3 inv   0.0 (0/30) ref   0.0 tok 118.1
 filtre_section corr  83.3 (25/30) cit2  0.0 inv   0.0 (0/30) ref   0.0 tok 545.3
 bm25           corr  93.3 (28/30) cit2 33.3 inv   0.0 (0/30) ref   0.0 tok 118.1
 bm25_top3      corr 100.0 (30/30) cit2  3.3 inv   0.0 (0/30) ref   0.0 tok 165.0
 full           corr  16.7 (5/30) cit2  3.3 inv  73.3 (22/30) ref   0.0 tok 5937.7
 closed_book    corr   0.0 (0/30) cit2  0.0 inv   0.0 (0/30) ref 100.0 tok 100.0
 instrument {'phrases_exactes': 30, 'bonne_phrase': 30, 'n': 30, 'precision': 1.0}

== 16s2 sections 16 graine 20261204
 filtre         corr  83.3 (25/30) cit2 43.3 inv   0.0 (0/30) ref   0.0 tok 118.1
 filtre_section corr  83.3 (25/30) cit2  0.0 inv   0.0 (0/30) ref   0.0 tok 545.4
 bm25           corr  83.3 (25/30) cit2 43.3 inv   0.0 (0/30) ref   0.0 tok 118.1
 bm25_top3      corr  96.7 (29/30) cit2  0.0 inv   3.3 (1/30) ref   0.0 tok 165.2
 full           corr  16.7 (5/30) cit2  6.7 inv  70.0 (21/30) ref   0.0 tok 5937.7
 closed_book    corr   0.0 (0/30) cit2  0.0 inv   0.0 (0/30) ref 100.0 tok 100.0
 instrument {'phrases_exactes': 30, 'bonne_phrase': 30, 'n':
… [2286 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nD=json.load(open('reports/r21-filtre-16sections.json'))['details']['filtre_section']\nfor r in D:\n    if not r['correct'] or r['id'] in ('doc00','doc01','doc25'):\n        print(r['id'],'correct',r['correct'],'citation',r['citation'],'sortie',repr(r['sort … [72 caractères tronqués]`

  ```
doc00 correct False citation 16 sortie '(section 16)'
doc01 correct True citation 16 sortie 'Le code du sceau de la maison est VE-675 (section 16) (section N)'
doc06 correct False citation 16 sortie '(section 16)'
doc13 correct False citation 16 sortie '(section 16)'
doc14 correct False citation 16 sortie '(section 16)'
doc15 correct False citation 16 sortie '(section 16)'
doc25 correct True citation 16 sortie 'Le code du sceau de la maison est VD-608 (section 16).'
  ```

- **bash** `{"command": "grep -n \"seed2\\|20261204\\|16 sections\\|tronq\" reports/rapport-r21-filtre.md | head -30", "description": "Check 12-section fiche references to seed2"}`

  ```
1:# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées
8:> **Pré-enregistrement** : `work/r21-filtre/preregistrement.md` **introuvable** (`work/r21-filtre/` n'existe pas ; `work/` est ignoré par Git) et aucun pré-enregistrement 12 sections n'a été trouvé par `find`/`grep` ni dans l'historique Git ; engagement équivalent : objectif de session du 2026-12-04 (`journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md`) et docstring de `tools/r21_filtre.py` (question, bras, limites) ; le pré-enregistrement voisin [`work/nuit-1218/prereg-r21-filtre-16sections.md`](../work/nuit-1218/prereg-r21-filtre-16sections.md) ne couvre que l'extension 16 sections.
9:> **Comparaisons** : 16 sections ([`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md)) — `filtre` 93,3 % identique, `bm25_top3` 100 %, `full` 16,7 % (contre 13,3 %), troncature 3/30 → 20/30 ; gist 12 sections ([`rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies) — deux graines (60 documents) : `filtre` 88,3 %, `bm25_top3` 98,3 %, `full` 10,0 % ; graine 20261203 seule (ce JSON) : 93,3 %, 100 %, 13,3 %.
28:(2026-12-18 23:38 EST) ne porte que sur 
… [1902 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nD=json.load(open('reports/r21-filtre-16sections-seed2.json'))['details']\nD1=json.load(open('reports/r21-filtre-16sections.json'))['details']\nprint('seed1 filtre==bm25:', D1['filtre']==D1['bm25'])\nprint('seed2 filtre==bm25:', D['filtre']==D['bm25'])\n# f … [1146 caractères tronqués]`

  ```
seed1 filtre==bm25: True
seed2 filtre==bm25: True
full truncated: 20
full null citation: 20
null cit == trunc: True
truncated status: [('doc15', True, False, None), ('doc17', True, False, None), ('doc19', False, False, None), ('doc21', True, False, None), ('doc24', False, False, None), ('doc28', False, False, None), ('doc29', False, False, None)]
full inv citations: [3, 4, 7, 10, None]
abstentions: [('doc19', 6144), ('doc24', 6144), ('doc28', 6144), ('doc29', 6144)]
top3 cites Counter({1: 29, None: 1})
filtre cites Counter({2: 13, 1: 13, 10: 1, None: 1, 3: 1, 4: 1})
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre.md", "offset": 61, "limit": 75}`
- **read** `{"file_path": "reports/rapport-r21-filtre.md", "offset": 136, "limit": 75}`
- **read** `{"file_path": "reports/rapport-r21-filtre.md", "offset": 211, "limit": 39}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre.md</path>
<type>file</type>
<content>
61: - **Métriques** (`noter`) : `correct` = présence du vrai code dans la sortie (sous-chaîne) ;
62:   `citation` = premier `section\s*(\d+)`, `citation_2` = ce numéro vaut 2 ; `code_invente` =
63:   présence d'un code `\b[A-Z]{2}-\d{3}\b` différent du vrai ; `refus` = « inconnu » dans la sortie
64:   en minuscules ; `entree_jetons` = longueur du prompt **après** troncature. L'instrument `filtre`
65:   mesure `filtre_exact` (phrase exacte trouvée) et `filtre_bonne_phrase` (le vrai code est dans la
66:   phrase extraite), avec leur précision.
67: 
68: ## 3. Résultats mesurés — 12 sections, 30 documents par bras
69: 
70: Taux en % (effectif), jetons d'entrée en moyenne (minimum–maximum). Source :
71: `reports/r21-filtre.json`, `resume` et `details`.
72: 
73: | bras | n | correct | citation §2 (`citation_2`) | code inventé | refus | jetons d'entrée | entrées à 6 144 |
74: |---|---:|---:|---:|---:|---:|---:|---:|
75: | `filtre` | 30 | **93,3 % (28/30)** | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) | 0/30 |
76: | `filtre_section` | 30 | **83,3 % (25/
… [4614 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre.md</path>
<type>file</type>
<content>
136: 
137: ## 5. Comparaison au gist 12 sections
138: 
139: Source : [`reports/rapport-r21-gist.md`](rapport-r21-gist.md) § 3 quinquies (ajouté le 2026-12-04).
140: Le tableau du gist réunit **deux graines** (60 documents : graine 20261203 et graine 20261204,
141: [`reports/r21-filtre-seed2.json`](r21-filtre-seed2.json)) ; le présent JSON ne contient que la
142: graine 20261203 (30 documents).
143: 
144: | mesure | gist 12 sections, deux graines (60 docs) | ce JSON, graine 20261203 (30 docs) | graine 20261204 (seed2) |
145: |---|---:|---:|---:|
146: | `filtre` exact | 88,3 % | **93,3 %** | 83,3 % |
147: | `filtre_section` exact | 83,3 % | 83,3 % | 83,3 % |
148: | `bm25` exact | 88,3 % | 93,3 % | 83,3 % |
149: | `bm25_top3` exact | 98,3 % | **100,0 %** | 96,7 % |
150: | `full` exact | 10,0 % | 13,3 % | 6,7 % |
151: | `closed_book` exact | 0,0 % | 0,0 % | 0,0 % |
152: | `full` citation §2 | 8,3 % | 10,0 % | 6,7 % |
153: | `full` code inventé | 90,0 % | 86,7 % | 93,3 % |
154: | `full` jetons | 4 823 | 4 823,4 | 4 823,6 |
155: 
156: Le **88,3 %** de référence est la mo
… [4721 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre.md</path>
<type>file</type>
<content>
211:    de session, pas un pré-enregistrement formel.
212: 
213: ## 8. Limites (non testé)
214: 
215: - Non testés dans cette mesure : documents réels ou hors corpus synthétique, autres entités,
216:   autres questions, autres langues, autres modèles (le 0,5B est mesuré dans
217:   `reports/r21-filtre-05b.json`, hors de cette fiche), autres lexiques de modificateurs, corpus
218:   plus grands que 30 documents, tests statistiques (n = 30 par bras, une seule graine dans ce JSON).
219: - La fenêtre 12 sections ne teste ni la troncature massive (3/30 seulement à 6 144) ni le
220:   comportement à 32 sections ; l'extension 16 sections est couverte par sa fiche dédiée.
221: - La citation n'est pas mesurable pour les bras sans étiquette de section ; la lecture du code
222:   n'est pas séparée de l'extraction de la phrase (l'instrument dit que la phrase est bonne, pas que
223:   le modèle l'exploite au-delà du code).
224: - Aucun nouveau run n'a été fait pour cette reconstitution ; aucun JSON, outil ou autre fiche n'a
225:   été modifié.
226: 
227: ## 9. Prochaine action
2
… [1634 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la provenance de l'outil puis rédaction de la fiche seed2

- **bash** `{"command": "git status --short tools/r21_filtre.py work/nuit-1218/prereg-r21-filtre-16s-seed2.md 2>&1; git log --oneline -4 -- tools/r21_filtre.py 2>&1; python3 - <<'PY'\nimport json, os\np='reports/r21-filtre-16sections-seed2.json'\nd=json.load(open(p))\nprint('strict json & schema:', d['schema'], … [234 caractères tronqués]`

  ```
a5d94df3f R2.1 — le filtre est invariant à l'ordre : fait déplacé en dernière section, il le retrouve 30/30 (première mention 0/30, bm25 3/30) ; l'élision « L'ancien » corrigée
2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (document entier 13,3 %)
strict json & schema: drave.r21-filtre 1 date 2026-12-04 sections 16 graine 20261204 n details {'filtre': 30, 'filtre_section': 30, 'bm25': 30, 'bm25_top3': 30, 'full': 30, 'closed_book': 30}
  ```

- **write** `{"file_path": "reports/rapport-r21-filtre-16sections-seed2.md", "content": "# R2.1 — R21 filtre classique, 16 sections, graine 20261204 : filtre 83,3 %, bm25_top3 96,7 %, full 16,7 % et 20/30 entrées tronquées\n> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons, graine 20261204 — `filtr … [23798 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections-seed2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification des 10 premières lignes, des chiffres et de l'état Git

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, re\np='reports/rapport-r21-filtre-16sections-seed2.md'\nlines=open(p, encoding='utf-8').read().splitlines()\nprint('lines total:', len(lines))\nfor i,l in enumerate(lines[:11],1): print(i, l[:90])\nprint('line10 ends:', lines[9][:60] if len(lines)>9 el … [1108 caractères tronqués]`

  ```
lines total: 280
1 # R2.1 — R21 filtre classique, 16 sections, graine 20261204 : filtre 83,3 %, bm25_top3 96,
2 > **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons, graine 20261204 — `filtre
3 > **Mesure** : JSON strict [`reports/r21-filtre-16sections-seed2.json`](r21-filtre-16secti
4 > **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b1
5 > **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus (« (inconnu) (section 4) »)
6 > **Ce qui pourrait le rendre faux** : troncature gauche à 6 144 non étiquetée dans le JSO
7 > **Pré-enregistrement** : [`work/nuit-1218/prereg-r21-filtre-16s-seed2.md`](../work/nuit-
8 > **Comparaison deux graines (16 sections)** : graine 20261203 ([`rapport-r21-filtre-16sec
9 > **Références 12 sections** : [`rapport-r21-filtre.md`](rapport-r21-filtre.md) (fiche 12 
10 > **Statut** : fiche écrite à partir du JSON mesuré, du pré-enregistrement et des fiches c
11 
line10 ends: > **Statut** : fiche écrite à partir du JSON mesuré, du pré- | line11 blank: True
filtre (25, 13, 0, 0, 118.1) OK expected (25, 13, 0, 0, 118.1)
filtre_section (25, 0, 0, 0, 545.4) OK expected (25, 0, 0, 0, 545.4)
bm25 (25, 13, 0, 0, 1
… [562 caractères tronqués]
  ```

- **edit** `{"file_path": "reports/rapport-r21-filtre-16sections-seed2.md", "old_string": "Aucun test statistique, aucune\n   intervalle de confiance ;", "new_string": "Aucun test statistique, aucun\n   intervalle de confiance ;"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections-seed2.md has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r21-filtre-16sections-seed2.json'\nd=json.load(open(p))\nprint({k: round(v['correct']*30) for k,v in d['resume'].items() if 'correct' in v})\nprint('full tronque:', sum(r['entree_jetons']==6144 for r in d['details']['full']), 'instrument:', d['r … [236 caractères tronqués]`

  ```
{'filtre': 25, 'filtre_section': 25, 'bm25': 25, 'bm25_top3': 29, 'full': 5, 'closed_book': 0}
full tronque: 20 instrument: {'phrases_exactes': 30, 'bonne_phrase': 30, 'n': 30, 'precision': 1.0}
fiche lignes: 280
?? reports/r21-filtre-16sections-seed2.json
?? reports/rapport-r21-filtre-16sections-seed2.md
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche créée : reports/rapport-r21-filtre-16sections-seed2.md (280 lignes, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux). Seul fichier créé ; aucun fichier existant modifié, aucun git a … [3488 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 16 sections graine 20261204 rédigée, vérifiée et transmise au parent
1. fait — R21 filtre 16 sections graine 20261204 : filtre 83,3 % (25/30), bm25_top3 96,7 % (29/30), full 16,7 % (5/30), 20/30 tronqués ; moyenne deux graines filtre 88,3 %, bm25_top3 98,3 %, full 16,7 % stable.
2. fichiers — créé reports/rapport-r21-filtre-16sections-seed2.md ; sources reports/r21-filtre-16sections-seed2.json, work/nuit-1218/prereg-r21-filtre-16s-seed2.md, reports/rapport-r21-filtre-16sections.md, reports/rapport-r21-filtre.md.
3. mesure — python3 JSON resume vs details recalculés : {'filtre': 25, 'filtre_section': 25, 'bm25': 25, 'bm25_top3': 29, 'full': 5, 'closed_book': 0}, full tronqué 20, instrument 30/30 ; rc=0, fin 2026-12-19 02:53:54 EST.
4. contrôle négatif — closed_book 0/30, 30/30 refus, 0 code inventé ; full 21/30 codes inventés, 4/30 abstentions non comptées par refus ; filtre_section 5/30 sans code.
5. ce qui pourrait le rendre faux — troncature non étiquetée (20/30 full), date JSON codée en dur 2026-12-04, métriques sous-chaîne/regex (refus rate 4 abstentions, citation_2 deviné), filtre=bm25 identiques 30/30, 2 graines n=30.
6. limites — 32 sections OOM non mesuré, documents synthétiques, un modèle 3B bf16 greedy 64, une entité/question/lexique fixés à la main, autres graines/corpus/modèles non testés.
7. prochaine action — acter R2.1 deux graines à 16 sections ; ajouter drapeau tronque, compteur d'abstentions et étiquette de section ; séparer filtre de bm25 ; 32 sections avec budget VRAM tenant.
8. diff d'état — R2.1 filtre 16 sections graine 20261204 mesuré : filtre 83,3 %, bm25_top3 96,7 %, full 16,7 %, 20/30 tronqués ; deux graines : filtre 88,3 %, bm25_top3 98,3 %, full 16,7 % stable ; fiche reports/rapport-r21-filtre-16sections-seed2.md ; prochaine action : instrumentation tronque/abstentions et 32 sections borné.
9. commit — aucun (ni git add).
10. blocage — aucun.

