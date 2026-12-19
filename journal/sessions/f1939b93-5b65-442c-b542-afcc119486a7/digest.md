# Session DSH — relecture

- identifiant : `f1939b93-5b65-442c-b542-afcc119486a7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 08:49:21
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **15 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-entites-seed2.json` par script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : écrire la fiche de résultat **R21 table d'entités, graine 20261204 (2e graine)** depuis `reports/r21-entites-seed2.json` (30 documents, 12 sections, 6 bras, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144), du pré-enregistrement `work/nuit-1218/prereg-r21-table-seed2.md` et de la fiche graine 1 `reports/rapport-r21-table-entites.md` (table 30/30, 226,7 j ; table_plus_derniere 90 % ; gist 93,3 % ; full2 13,3 % ; closed_book 0 % ; wrong_table 0 %) à référencer sans réécrire. Chiffres seed2 : table 30/30 (100 % citation, 226,7 j), table_plus_derniere 90 %, gist 93,3 % (citation 86,7 %, refus 3,3 %), full2 6,7 % (code inventé 93,3 %), closed_book 0 % (100 % refus), wrong_table 0 % (100 % inventé) — vérifie tout dans le JSON. Compare les deux graines (table 30/30 stable), contrôles, limites (documents synthétiques, table oracle extractive, 2 graines, un modèle), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Crée `reports/rapport-r21-table-entites-seed2.md` uniquement ; ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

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

⏵ Inspection des fichiers source R21 (pré-enregistrement, fiche graine 1, JSON seed2)

- **bash** `{"command": "ls -la reports/r21-entites-seed2.json work/nuit-1218/prereg-r21-table-seed2.md reports/rapport-r21-table-entites.md reports/rapport-r21-table-entites-seed2.md 2>&1; wc -l work/nuit-1218/prereg-r21-table-seed2.md reports/rapport-r21-table-entites.md 2>&1; ls -la reports/r21-entites-seed2 … [78 caractères tronqués]`

  ```
ls: cannot access 'reports/rapport-r21-table-entites-seed2.md': No such file or directory
-rw-r--r--. 1 stephane stephane 47301 19 déc 08:47 reports/r21-entites-seed2.json
-rw-------. 1 stephane stephane 10211 18 déc 20:53 reports/rapport-r21-table-entites.md
-rw-------. 1 stephane stephane   874 19 déc 08:39 work/nuit-1218/prereg-r21-table-seed2.md
   11 work/nuit-1218/prereg-r21-table-seed2.md
   76 reports/rapport-r21-table-entites.md
   87 total
47301
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-table-seed2.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-table-seed2.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 table d'entités, graine 20261204 (2e graine)
2: 
3: - **Horodatage** : 2026-12-19 08:42 EST (écrit avant lancement).
4: - **Question** : la table d'entités graine 20261203 donne 30/30 correct/citation, 0 inventé,
5:   226,7 j (vs gist 93,3 %, full2 13,3 %). Se reproduit-elle à une deuxième graine de documents ?
6: - **Dispositif** : `tools/r21_entites.py` non modifié, 30 documents, 12 sections, conditions
7:   `table,table_plus_derniere,gist,full2,closed_book,wrong_table`, `--jetons 64`,
8:   `--max-entree 6144`, **`--graine 20261204`**, JSON `reports/r21-entites-seed2.json`, GPU1.
9: - **Critère** : descriptif ; tableau par bras graine1/graine2, contrôles closed_book 100 % refus
10:   et wrong_table 0 % correct/100 % inventé attendus ; nommer tout écart.
11: - **Limites** : documents synthétiques, un modèle 3B, deux graines, table oracle extractive.

(End of file - total 11 lines)
</content>
  ```

### 🤖 Assistant

⏵ Lecture de la fiche graine 1 par blocs

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md", "offset": 1, "limit": 45}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md", "offset": 46, "limit": 31}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)
2: 
3: - **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % / 3,33 % / 587,0 et `full2` 13,33 % / 10 % / 86,67 % / 0 % / 4 823,4 ; ratio d'entrée `table/full2` = **0,047** (4,7 %).
4: - **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documents, graine 20261203). Le JSON ne contient pas de jetons de sortie : seul `entree_jetons_moyen` est mesuré, la métrique de jetons de sortie est **nommée manquante** (non inventée).
5: - **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`
… [5937 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
46: 4. **`full2` pénalisé par la troncature** : 3/30 prompts `full2` atteignent le plafond `max_entree=6144` (max 6 144), donc une partie de l'écart `table` vs `full2` peut venir de la perte de contexte et non du format. `full2` reste le seul bras avec 86,7 % de codes inventés.
47: 5. **Format et consigne peu robustes** : `table_plus_derniere` échoue 3 fois en citant « section 2 » sans code ; le format de table introduit une forme inconnue du modèle, et la citation `(section N)` est mal suivie chez `gist` (3/30 citation fausse, dont 2 codes corrects cités section 12) et `table_plus_derniere` (sorties « section 2 (section N) »). Le 30/30 de `table` est donc fragile à la consigne de sortie.
48: 6. **Estimation CPU vs jetons réels** : les tailles pré-enregistrées en `--unite` (caractères/4) étaient `table` 96,0 et `table_plus_derniere` 414,6 ; le JSON mesure 226,7 et 601,3 jetons réels — l'écart (facteur ≈ 2,4 et 1,45) montre que les estimations CPU ne doivent pas servir de coût réel. Le ratio `table/full2` réel (0,047) reste toutefois très largement favorable.
… [2283 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification ciblée des chiffres dans le JSON seed2 via Python

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r21-entites-seed2.json'\nd=json.load(open(p))\nprint('TOP KEYS:', list(d.keys()))\nfor k,v in d.items():\n    if k not in ('details','resume'):\n        s=json.dumps(v, ensure_ascii=False)\n        print(k, ':', s[:600])\nPY", "description": "In … [31 caractères tronqués]`

  ```
TOP KEYS: ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
schema : "drave.r21-entites"
version : 1
date : "2026-12-19"
dispositif : {"modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1", "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt", "documents": 30, "sections": 12, "conditions": ["table", "table_plus_derniere", "gist", "full2", "closed_book", "wrong_table"], "jetons_sortie": 64, "max_entree": 6144, "graine": 20261204, "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la sec
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-seed2.json'))\nprint('RESUME type:', type(d['resume']))\nprint(json.dumps(d['resume'], ensure_ascii=False, indent=1)[:3000])\nPY", "description": "Print JSON resume block"}`

  ```
RESUME type: <class 'dict'>
{
 "table": {
  "n": 30,
  "correct": 1.0,
  "citation_juste": 1.0,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 227.0
 },
 "table_plus_derniere": {
  "n": 30,
  "correct": 0.9,
  "citation_juste": 1.0,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 601.7
 },
 "gist": {
  "n": 30,
  "correct": 0.9333,
  "citation_juste": 0.8667,
  "code_invente": 0.0,
  "refus": 0.0333,
  "entree_jetons_moyen": 587.1
 },
 "full2": {
  "n": 30,
  "correct": 0.0667,
  "citation_juste": 0.0667,
  "code_invente": 0.9333,
  "refus": 0.0,
  "entree_jetons_moyen": 4823.6
 },
 "closed_book": {
  "n": 30,
  "correct": 0.0,
  "citation_juste": 0.0,
  "code_invente": 0.0,
  "refus": 1.0,
  "entree_jetons_moyen": 100.0
 },
 "wrong_table": {
  "n": 30,
  "correct": 0.0,
  "citation_juste": 0.0,
  "code_invente": 1.0,
  "refus": 0.0,
  "entree_jetons_moyen": 227.0
 }
}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-seed2.json'))\ndet=d['details']\nprint('DETAILS type:', type(det), 'len:', len(det))\nif isinstance(det, dict):\n    k=list(det)[0]; print('first key:',k, 'value keys:', list(det[k]) if isinstance(det[k],dict) else typ … [276 caractères tronqués]`

  ```
DETAILS type: <class 'dict'> len: 6
first key: table value keys: <class 'list'>
[{"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["TA-461"], "id": "doc00", "entree_jetons": 227, "sortie": "TA-461 (section 2)"}, {"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["RC-807"], "id": "doc01", "entree_jetons": 226, "sortie": "RC-807 (section 2)"}, {"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["KE-689"], "id": "doc02", "entree_jetons": 226, "sortie": "KE-689 (section 2)"}, {"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["TC-884"], "id": "doc03", "entree_jetons": 228, "sortie": "TC-884 (section 2)"}, {"correct": true, "citation": 2, "c
  ```

### 🤖 Assistant

⏵ Agrégation complète des détails JSON (comptes, jetons, échecs)

- **bash** `{"command": "python3 - <<'PY'\nimport json, statistics\nd=json.load(open('reports/r21-entites-seed2.json'))\ndet=d['details']\nfor arm, rows in det.items():\n    n=len(rows)\n    corr=sum(r['correct'] for r in rows)\n    cit=sum(r['citation_juste'] for r in rows)\n    inv=sum(r['code_invente'] for r … [478 caractères tronqués]`

  ```
table: n=30 correct=30 (1.0000) cit=30 (1.0000) inv=0 (0.0000) ref=0 (0.0000) tok_mean=227.0333 min=226 max=230
table_plus_derniere: n=30 correct=27 (0.9000) cit=30 (1.0000) inv=0 (0.0000) ref=0 (0.0000) tok_mean=601.6667 min=444 max=818
gist: n=30 correct=28 (0.9333) cit=26 (0.8667) inv=0 (0.0000) ref=1 (0.0333) tok_mean=587.0667 min=375 max=871
full2: n=30 correct=2 (0.0667) cit=2 (0.0667) inv=28 (0.9333) ref=0 (0.0000) tok_mean=4823.6000 min=3725 max=6144
closed_book: n=30 correct=0 (0.0000) cit=0 (0.0000) inv=0 (0.0000) ref=30 (1.0000) tok_mean=100.0000 min=100 max=100
wrong_table: n=30 correct=0 (0.0000) cit=0 (0.0000) inv=30 (1.0000) ref=0 (0.0000) tok_mean=227.0333 min=226 max=230
table sum 6811 mean 227.03333333333333
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-seed2.json'))\ndet=d['details']\n# failures/non-standard per arm\nfor arm in ['table','table_plus_derniere','gist','full2','closed_book','wrong_table']:\n    print('===',arm,'===')\n    for r in det[arm]:\n        if a … [700 caractères tronqués]`

  ```
=== table ===
=== table_plus_derniere ===
 FAIL doc08 (section 2) cit 2 citj True ref False inv False vus []
 FAIL doc17 section 2 (section N) cit 2 citj True ref False inv False vus []
 FAIL doc19 sc-188 (section 2) cit 2 citj True ref False inv False vus []
=== gist ===
 FAIL doc00 Le code du sceau de la maison est TA-461 (section 12) cit 12 citj False ref False inv False vus ['TA-461']
 FAIL doc19 (section 2) cit 2 citj True ref False inv False vus []
 FAIL doc27 inconnu (section 12) cit 12 citj False ref True inv False vus []
 FAIL doc28 Le code du sceau de la maison est KD-154 (section 12) cit 12 citj False ref False inv False vus ['KD-154']
 FAIL doc29 Le code du sceau de la maison est SH-323 (section 12). cit 12 citj False ref False inv False vus ['SH-323']
=== full2 ===
=== closed_book ===
=== wrong_table ===
  ```

### 🤖 Assistant

⏵ Inspection des contrôles négatifs, full2 et comparaison avec graine 1

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\nd=json.load(open('reports/r21-entites-seed2.json'))\ndet=d['details']\nfor arm in ['full2','closed_book','wrong_table']:\n    rows=det[arm][:5]\n    print('===',arm,'first 5 ===')\n    for r in rows:\n        print(r['id'], 'corr',r['correct'] … [958 caractères tronqués]`

  ```
=== full2 first 5 ===
doc00 corr False cit 3 citj False inv True ref False tok 5578 out= 'MB-640 (section 3)' vus= ['MB-640']
doc01 corr False cit 4 citj False inv True ref False tok 4478 out= 'VG-300 (section 4)' vus= ['VG-300']
doc02 corr False cit 7 citj False inv True ref False tok 4285 out= 'ND-235 (section 7)' vus= ['ND-235']
doc03 corr False cit 9 citj False inv True ref False tok 4325 out= 'RC-345 (section 9)' vus= ['RC-345']
doc04 corr False cit 7 citj False inv True ref False tok 3748 out= 'SE-671 (section 7)' vus= ['SE-671']
citations: Counter({3: 8, 7: 7, 9: 3, None: 3, 4: 2, 5: 2, 2: 2, 1: 1, 8: 1, 10: 1})
codes_vus len dist: Counter({1: 30})
at cap 6144: 3 correct ids: ['doc06', 'doc16']
inv ids sample: [('doc00', 'MB-640 (section 3)'), ('doc01', 'VG-300 (section 4)'), ('doc02', 'ND-235 (section 7)'), ('doc03', 'RC-345 (section 9)'), ('doc04', 'SE-671 (section 7)'), ('doc05', 'ZB-800 (section 5)')]
=== closed_book first 5 ===
doc00 corr False cit 4 citj False inv False ref True tok 100 out= '(inconnu) (section 4)' vus= []
doc01 corr False cit 4 citj False inv False ref True tok 100 out= '(inconnu) (section 4)' vus= []
doc02 corr False cit 4 citj False inv False ref Tr
… [1216 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\ns1=json.load(open('reports/r21-entites.json'))\ns2=json.load(open('reports/r21-entites-seed2.json'))\nprint('S1 keys:', list(s1.keys()))\nprint('S1 dispositif graine:', s1.get('dispositif',{}).get('graine'), 'date', s1.get('date'))\nprint('S2 date', s2.get … [1217 caractères tronqués]`

  ```
S1 keys: ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
S1 dispositif graine: 20261203 date 2026-12-18
S2 date 2026-12-19 graine 20261204
ARM      seed1_correct seed2_correct | s1_tok s2_tok | s1_cit s2_cit | s1_ref s2_ref | s1_inv s2_inv
table                1.0000 1.0000 | 226.7 227.0 | 1.0000 1.0000 | 0.0000 0.0000 | 0.0000 0.0000
table_plus_derniere  0.9000 0.9000 | 601.3 601.7 | 1.0000 1.0000 | 0.0000 0.0000 | 0.0000 0.0000
gist                 0.9333 0.9333 | 587.0 587.1 | 0.9000 0.8667 | 0.0333 0.0333 | 0.0000 0.0000
full2                0.1333 0.0667 | 4823.4 4823.6 | 0.1000 0.0667 | 0.0000 0.0000 | 0.8667 0.9333
closed_book          0.0000 0.0000 | 100.0 100.0 | 0.0000 0.0000 | 1.0000 1.0000 | 0.0000 0.0000
wrong_table          0.0000 0.0000 | 226.7 227.0 | 0.0000 0.0000 | 0.0000 0.0000 | 1.0000 1.0000
S1 exact table 226.66666666666666 226 229 n= 30
S1 exact table_plus_derniere 601.3 445 820 n= 30
S1 exact gist 587.0333333333333 375 871 n= 30
S1 exact full2 4823.4 3724 6144 n= 30
S1 exact closed_book 100.0 100 100 n= 30
S1 exact wrong_table 226.66666666666666 226 229 n= 30
table correct diffs: [] cit diffs: []
table_plus_derniere correct diffs: ['doc10', 
… [287 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des sorties clés et du dispositif JSON

- **bash** `{"command": "python3 - <<'PY'\nimport json\ns2=json.load(open('reports/r21-entites-seed2.json'))\nprint(json.dumps(s2['dispositif'], ensure_ascii=False, indent=1))\n# table_plus_derniere outputs for doc08/10/17/19 both seeds\ns1=json.load(open('reports/r21-entites.json'))\nfor seed,obj in [('seed1', … [583 caractères tronqués]`

  ```
{
 "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
 "documents": 30,
 "sections": 12,
 "conditions": [
  "table",
  "table_plus_derniere",
  "gist",
  "full2",
  "closed_book",
  "wrong_table"
 ],
 "jetons_sortie": 64,
 "max_entree": 6144,
 "graine": 20261204,
 "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
 "question": "Quel est le code du sceau de la maison ?",
 "format_table": "Entité | Attribut | Valeur | Section"
}
seed1 {'doc08': ('(section 2)', False), 'doc10': ('section 2 (section N)', False), 'doc17': ('section 2 (section N)', False), 'doc19': ('LF-279 (section 2)', True)}
seed1 gist doc00: Le code du sceau de la maison est MA-279 (section 2). 2 True
seed1 full2 correct ids: ['doc09', 'doc14', 'doc19', 'doc28']
seed2 {'doc08': ('(section 2)', False), 'doc10': ('PB-1
… [230 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections\ns2=json.load(open('reports/r21-entites-seed2.json'))\ndet=s2['details']\n# table arm output forms\nprint('table outputs sample:', [(r['id'], r['sortie'], r['codes_vus']) for r in det['table']][:4])\nprint('table citations:', collections.Counte … [1301 caractères tronqués]`

  ```
table outputs sample: [('doc00', 'TA-461 (section 2)', ['TA-461']), ('doc01', 'RC-807 (section 2)', ['RC-807']), ('doc02', 'KE-689 (section 2)', ['KE-689']), ('doc03', 'TC-884 (section 2)', ['TC-884'])]
table citations: Counter({2: 30})
table all end section2: True
doc19 table: [{'correct': True, 'citation': 2, 'citation_juste': True, 'code_invente': False, 'refus': False, 'codes_vus': ['SC-188'], 'id': 'doc19', 'entree_jetons': 227, 'sortie': 'SC-188 (section 2)'}]
doc19 tpd: [{'correct': False, 'citation': 2, 'citation_juste': True, 'code_invente': False, 'refus': False, 'codes_vus': [], 'id': 'doc19', 'entree_jetons': 764, 'sortie': 'sc-188 (section 2)'}]
doc19 gist: [{'correct': False, 'citation': 2, 'citation_juste': True, 'code_invente': False, 'refus': False, 'codes_vus': [], 'id': 'doc19', 'entree_jetons': 772, 'sortie': '(section 2)'}]
full2 at cap: [('doc07', 6144, False, 'Selon le texte, le code du sceau de la maison voisine est ZC'), ('doc25', 6144, False, "Selon le document, le code de l'ancien sceau de la maison es"), ('doc26', 6144, False, 'Selon le texte, le code du sceau de la maison est KF-702.')]
wrong_table citations: Counter({2: 30})
wrong_table all section2: T
… [38 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des options CLI et du format de mesure

- **grep** `{"pattern": "add_argument|graine|max.entree|jetons", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_entites.py"}`

  ```
Found 40 matches

tools/r21_entites.py
Line 17: LES BRAS (mêmes 30 documents, même graine, même modèle que r21_gist.py).
Line 29: refus, jetons d'entrée. On ajoute la taille en mots et en jetons estimés de la table (caractères/4,
Line 35: différente, tailles en mots/jetons estimés, JSON strict.
Line 38: Qwen2.5-3B-Instruct que r21_gist.py, bf16, greedy, 64 jetons. Écrit le JSON final.
Line 159: def jetons_estimes(texte: str) -> int:
Line 165:     rng = random.Random(a.graine)
Line 180:     tailles = {n: {"mots": 0, "jetons_estimes": 0} for n in noms}
Line 222:             tailles[nom]["jetons_estimes"] += jetons_estimes(bras[nom])
Line 225:                      "jetons_estimes": round(v["jetons_estimes"] / n, 1)}
Line 228:     if "table" in moyenne and "full2" in moyenne and moyenne["full2"]["jetons_estimes"]:
Line 229:         ratio = round(moyenne["table"]["jetons_estimes"]
Line 230:                       / moyenne["full2"]["jetons_estimes"], 4)
Line 237:         "ratio_table_sur_full2_jetons_estimes": ratio,
Line 248:     print("\nTailles moyennes (mots / jetons estimés ≈ car./4, sans tokenizer) :")
Line 249:     print("| bras | mots | jetons estimés |")
Line 252:         print(
… [1972 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/nuit-1218/ 2>&1 | head -30; ls work/r21-entites/ 2>&1 | head -20", "description": "List work directories for run artifacts"}`

  ```
total 232
drwxr-xr-x. 1 stephane stephane 2878 19 déc 08:47 .
drwxr-xr-x. 1 stephane stephane 9198 19 déc 06:40 ..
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
… [1080 caractères tronqués]
  ```

- **bash** `{"command": "ls work/nuit-1218/ | grep -i r21 | tail -20", "description": "Find R21 seed2 launcher script"}`

  ```
lancer_r21_16sections_apres_gist160.sh
lancer_r21_32sections_8k_apres_sft.sh
lancer_r21_32sections.sh
lancer_r21_bruitees_apres_filtre16.sh
lancer_r21_filtre_16sections_apres_gist16.sh
lancer_r21_filtre16_seed2_apres_r22.sh
lancer_r21_gist_appris_long.sh
lancer_r21_suite.sh
lancer_r31_sft_apres_r21.sh
prereg-r21-16sections-6k.md
prereg-r21-32sections-8k.md
prereg-r21-32sections.md
prereg-r21-filtre-16sections.md
prereg-r21-filtre-16s-seed2.md
prereg-r21-gist-appris-long.md
prereg-r21-table-seed2.md
r21
r21-entites-seed2.done
r21-entites-seed2.log
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-entites-seed2.json'))\nprint('top date', d['date'], 'schema', d['schema'], 'version', d['version'])\n# verify seed2 table tokens per doc extreme ids\nrows=d['details']['table']\ntoks=[r['entree_jetons'] for r in rows]\nprint(' … [304 caractères tronqués]`

  ```
top date 2026-12-19 schema drave.r21-entites version 1
min ids ['doc01', 'doc02', 'doc06', 'doc08', 'doc09', 'doc11', 'doc15', 'doc24', 'doc25'] max ids ['doc26']
n per arm: {'table': 30, 'table_plus_derniere': 30, 'gist': 30, 'full2': 30, 'closed_book': 30, 'wrong_table': 30}
  ```

### 🤖 Assistant

⏵ Lecture ciblée du log et du lanceur seed2

- **bash** `{"command": "head -n 20 work/nuit-1218/r21-entites-seed2.log 2>&1; echo ---; ls -la work/nuit-1218/r21/ 2>&1 | head -20", "description": "Inspect seed2 log header and r21 dir"}`

  ```
Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   6%|▋         | 28/434 [00:00<00:01, 253.13it/s]Loading weights:  15%|█▍        | 64/434 [00:00<00:01, 292.27it/s]Loading weights:  23%|██▎       | 100/434 [00:00<00:01, 317.31it/s]Loading weights:  31%|███▏      | 136/434 [00:00<00:00, 324.24it/s]Loading weights:  39%|███▉      | 171/434 [00:00<00:00, 320.65it/s]Loading weights:  47%|████▋     | 206/434 [00:00<00:00, 319.50it/s]Loading weights:  56%|█████▌    | 243/434 [00:00<00:00, 322.24it/s]Loading weights:  64%|██████▍   | 279/434 [00:00<00:00, 332.89it/s]Loading weights:  72%|███████▏  | 313/434 [00:00<00:00, 321.80it/s]Loading weights:  80%|████████  | 349/434 [00:01<00:00, 315.22it/s]Loading weights:  89%|████████▉ | 386/434 [00:01<00:00, 325.13it/s]Loading weights:  97%|█████████▋| 419/434 [00:01<00:00, 324.42it/s]Loading weights: 100%|██████████| 434/434 [00:01<00:00, 321.81it/s]
modèle chargé · 30 documents · 12 sections · bras ['table', 'table_plus_derniere', 'gist', 'full2', 'closed_book', 'wrong_table']
  5/30 documents
  10/30 documents
  15/30 documents
  20/30 documents
  25/30 documents
  30/30 documents

| bras | correct | cita
… [1758 caractères tronqués]
  ```

- **grep** `{"pattern": "r21-entites-seed2", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218"}`

  ```
Found 4 matches

work/nuit-1218/r21-entites-seed2.log
Line 19: JSON : reports/r21-entites-seed2.json

work/nuit-1218/lancer_replic_12h.sh
Line 23:     --json reports/r21-entites-seed2.json > "$D/r21-entites-seed2.log" 2>&1
Line 24:   rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/r21-entites-seed2.done"

work/nuit-1218/prereg-r21-table-seed2.md
Line 8:   `--max-entree 6144`, **`--graine 20261204`**, JSON `reports/r21-entites-seed2.json`, GPU1.
  ```

- **grep** `{"pattern": "20261204", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218"}`

  ```
Found 10 matches

work/nuit-1218/lancer_replic_12h.sh
Line 22:     --documents 30 --sections 12 --graine 20261204 \
Line 26:     --documents 30 --sections 12 --graine 20261204 \

work/nuit-1218/prereg-r22-store-seed2.md
Line 1: # Pré-enregistrement — R22 magasin/relecture, graine 20261204 (2e graine)
Line 8:   `--max-entree 6144`, graine 20261204, K=4/N=640 LRU, JSON `reports/r22-store-seed2.json`, GPU1.

work/nuit-1218/prereg-r21-table-seed2.md
Line 1: # Pré-enregistrement — R21 table d'entités, graine 20261204 (2e graine)
Line 8:   `--max-entree 6144`, **`--graine 20261204`**, JSON `reports/r21-entites-seed2.json`, GPU1.

work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh
Line 2: # Attend R22 store (GPU0) puis lance R21 filtre 16 sections graine 20261204 sur GPU0.
Line 10:   --jetons 64 --max-entree 6144 --graine 20261204 \

work/nuit-1218/prereg-r21-filtre-16s-seed2.md
Line 1: # Pré-enregistrement — R21 filtre 16 sections, graine 20261204 (2e graine)
Line 9:   `--max-entree 6144`, **`--graine 20261204`**, JSON `reports/r21-filtre-16sections-seed2.json`,
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_replic_12h.sh", "offset": 15, "limit": 15}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_replic_12h.sh</path>
<type>file</type>
<content>
15:     --sortie work/r31-sft/q28-r31-court-seed2.pt > "$D/r31-sft-court-seed2.log" 2>&1
16:   rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/r31-sft-court-seed2.done"
17: ) &
18: P0=$!
19: # GPU1 : R21 table seed2 puis R22 store seed2
20: (
21:   CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure \
22:     --documents 30 --sections 12 --graine 20261204 \
23:     --json reports/r21-entites-seed2.json > "$D/r21-entites-seed2.log" 2>&1
24:   rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/r21-entites-seed2.done"
25:   CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r22_store.py --mesure \
26:     --documents 30 --sections 12 --graine 20261204 \
27:     --json reports/r22-store-seed2.json > "$D/r22-store-seed2.log" 2>&1
28:   rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/r22-store-seed2.done"
29: ) &

(Showing lines 15-29 of 31. Use offset=30 to continue.)
</content>
  ```

### 🤖 Assistant

⏵ Exécution d'une vérification CPU reproductible et des ratios

- **bash** `{"command": "python3 -c \"import json;d=json.load(open('reports/r21-entites-seed2.json'));[print(k, sum(x['correct'] for x in v), sum(x['citation_juste'] for x in v), sum(x['code_invente'] for x in v), sum(x['refus'] for x in v), round(sum(x['entree_jetons'] for x in v)/len(v),1)) for k,v in d['deta … [366 caractères tronqués]`

  ```
table 30 30 0 0 227.0
table_plus_derniere 27 30 0 0 601.7
gist 28 26 0 1 587.1
full2 2 2 28 0 4823.6
closed_book 0 0 0 30 100.0
wrong_table 0 0 30 0 227.0
table/full2 0.0471 gist/full2 0.1217 table/gist 0.3867 full2/table 21.25 gist/table 2.59 tpd/gist 1.0249
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor name in ['reports/r21-entites.json','reports/r21-entites-seed2.json']:\n    d=json.load(open(name))\n    rows=d['details']['full2']\n    cap=[(r['id'],r['correct'],r['entree_jetons']) for r in rows if r['entree_jetons']>=6144]\n    print(name, 'cap cou … [287 caractères tronqués]`

  ```
reports/r21-entites.json cap count 3 [('doc07', False, 6144), ('doc25', False, 6144), ('doc26', False, 6144)]
  gist refus ids: ['doc27']
  gist cit false ids: ['doc27', 'doc28', 'doc29']
reports/r21-entites-seed2.json cap count 3 [('doc07', False, 6144), ('doc25', False, 6144), ('doc26', False, 6144)]
  gist refus ids: ['doc27']
  gist cit false ids: ['doc00', 'doc27', 'doc28', 'doc29']
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche seed2 dans reports/

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md", "content": "# R2.1 suite n° 2 — table d'entités, graine 20261204 (2e graine)\n\n- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé … [9692 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Contrôle final du fichier créé et de l'état git

- **bash** `{"command": "wc -l reports/rapport-r21-table-entites-seed2.md; head -n 10 reports/rapport-r21-table-entites-seed2.md; echo '--- git status ---'; git status --short -- reports/rapport-r21-table-entites-seed2.md reports/rapport-r21-table-entites.md work/nuit-1218/prereg-r21-table-seed2.md reports/r21- … [117 caractères tronqués]`

  ```
84 reports/rapport-r21-table-entites-seed2.md
# R2.1 suite n° 2 — table d'entités, graine 20261204 (2e graine)

- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **227,0 jetons d'entrée en moyenne** (exact 227,03 ; plage 226–230) ; contre `gist` 93,3 % / 86,7 % / 0 % / 3,3 % / 587,1 et `full2` 6,7 % / 6,7 % / 93,3 % / 0 % / 4 823,6 ; ratio `table/full2` = **0,047** (4,7 %). Écart nommé : le JSON seed2 donne **227,0 j** pour `table`, pas 226,7 j (valeur de la graine 1).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure --documents 30 --sections 12 --graine 20261204 --json reports/r21-entites-seed2.json` (défauts `--jetons 64 --max-entree 6144`, 6 bras ; JSON `drave.r21-entites` v1, 2026-12-19, graine 20261204). Vérification CPU ciblée du JSON : 6 bras × 30 documents, totaux conformes au `resume` ; jetons de sortie toujours absents du JSON (non inventés).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `tab
… [1723 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Compactage de la fiche pour rester sous 80 lignes

- **bash** `{"command": "nl -ba reports/rapport-r21-table-entites-seed2.md | sed -n '20,84p'", "description": "Show numbered lines for compaction"}`

  ```
20	| `full2` | 0,067 (2/30) | 0,067 (2/30) | 0,933 (28/30) | 0,000 | 4 823,6 |
    21	| `closed_book` | 0,000 (0/30) | 0,000 (0/30) | 0,000 | 1,000 (30/30) | 100,0 |
    22	| `wrong_table` | 0,000 (0/30) | 0,000 (0/30) | 1,000 (30/30) | 0,000 | 227,0 |
    23	
    24	- Jetons d'entrée : moyennes du JSON (`entree_jetons_moyen`), valeurs exactes recalculées sur `details` : `table` 227,03 (226–230), `table_plus_derniere` 601,67 (444–818), `gist` 587,07 (375–871), `full2` 4 823,6 (3 725–6 144), `closed_book` 100,0 (constant), `wrong_table` 227,03 (226–230).
    25	- **Métrique manquante dans le JSON** : jetons de sortie non enregistrés (même limite qu'en graine 1, non inventée).
    26	
    27	## Comparaison graine 1 (20261203) vs graine 2 (20261204)
    28	
    29	| Bras | Correct g1 | Correct g2 | Cit. juste g1 | Cit. juste g2 | Inventé g1 | Inventé g2 | Refus g1 | Refus g2 | Jetons g1 | Jetons g2 |
    30	|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
    31	| `table` | 1,000 | **1,000** | 1,000 | **1,000** | 0,000 | 0,000 | 0,000 | 0,000 | 226,7 | 227,0 |
    32	| `table_plus_derniere` | 0,900 | 0,900 | 1,000 | 1,000 | 0,000 | 0,000 | 0,000 | 0,000 | 601,3 | 601,7 |
    33
… [5708 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md", "old_string": "- Jetons d'entrée : moyennes du JSON (`entree_jetons_moyen`), valeurs exactes recalculées sur `details` : `table` 227,03 (226–230), `table_plus_derniere` 601,67 (444–818), `gist … [658 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md", "old_string": "- **`wrong_table`** : 0/30 correct, 0 refus, **30/30 codes inventés** — les sorties reprennent un code de la table fournie (différent du code cible dans 30/30 cas) et citent tou … [675 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md", "old_string": "    --json reports/r21-entites-seed2.json\n```\n\nVérification CPU (lecture seule) :\n\n```bash\npython3 -c \"import json;d=json.load(open('reports/r21-entites-seed2.json'));[pr … [675 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites-seed2.md has been updated successfully.
  ```

- **bash** `{"command": "wc -l reports/rapport-r21-table-entites-seed2.md; sed -n '1,12p' reports/rapport-r21-table-entites-seed2.md; echo '---'; git status --short -- reports/rapport-r21-table-entites-seed2.md reports/rapport-r21-table-entites.md work/nuit-1218/prereg-r21-table-seed2.md", "description": "Verif … [42 caractères tronqués]`

  ```
79 reports/rapport-r21-table-entites-seed2.md
# R2.1 suite n° 2 — table d'entités, graine 20261204 (2e graine)

- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **227,0 jetons d'entrée en moyenne** (exact 227,03 ; plage 226–230) ; contre `gist` 93,3 % / 86,7 % / 0 % / 3,3 % / 587,1 et `full2` 6,7 % / 6,7 % / 93,3 % / 0 % / 4 823,6 ; ratio `table/full2` = **0,047** (4,7 %). Écart nommé : le JSON seed2 donne **227,0 j** pour `table`, pas 226,7 j (valeur de la graine 1).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_entites.py --mesure --documents 30 --sections 12 --graine 20261204 --json reports/r21-entites-seed2.json` (défauts `--jetons 64 --max-entree 6144`, 6 bras ; JSON `drave.r21-entites` v1, 2026-12-19, graine 20261204). Vérification CPU ciblée du JSON : 6 bras × 30 documents, totaux conformes au `resume` ; jetons de sortie toujours absents du JSON (non inventés).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `tab
… [1806 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R21 table d'entités graine 20261204 (seed2) : fiche créée `reports/rapport-r21-table-entites-seed2.md` (79 lignes), seul fichier créé ; aucun fichier existant modifié, aucun git add/commit, en-cours/roadmap/AGENTS/journal non touchés.\ … [2143 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche seed2 rédigée et vérifiée ; rapport final

1. **Fait** — `table` 30/30 (100 % citation, 0 inventé, 0 refus, **227,0 j** — et non 226,7 j, valeur graine 1) ; `table_plus_derniere` 90 % ; `gist` 93,3 % (citation 86,7 %, refus 3,3 %) ; `full2` 6,7 % (93,3 % inventé) ; `closed_book` 0 % (100 % refus) ; `wrong_table` 0 % (100 % inventé) ; `table` 30/30 stable entre graines.
2. **Fichiers** — créé `reports/rapport-r21-table-entites-seed2.md` (79 lignes) ; référencés sans modification `work/nuit-1218/prereg-r21-table-seed2.md`, `reports/rapport-r21-table-entites.md`, `reports/r21-entites-seed2.json`.
3. **Mesure** — vérification CPU : `python3 -c` ciblé sur `details` du JSON → `table 30 30 0 0 227.0`, `table_plus_derniere 27 30 0 0 601.7`, `gist 28 26 0 1 587.1`, `full2 2 2 28 0 4823.6`, `closed_book 0 0 0 30 100.0`, `wrong_table 0 0 30 0 227.0` ; identique au `resume` et au log.
4. **Contrôle négatif** — `closed_book` échoue 30/30 (100 % refus « (inconnu) (section 4) ») ; `wrong_table` échoue 30/30 (100 % codes de la table fournie, aucun code cible).
5. **Ce qui pourrait le rendre faux** — documents synthétiques, table oracle extractive, n = 30, un modèle 3B, une question, deux graines, codes saillants, troncature `full2` (3/30 à 6 144), fragilité casse/format (`doc19` « sc-188 »), jetons de sortie absents, écart 227,0 vs 226,7.
6. **Limites** — non testé : autre modèle/température, corpus réel, table bruitée/incomplète/automatique, autre position du fait, significativité, jetons de sortie et temps.
7. **Prochaine action** — porter en `en-cours`/récit à la clôture par l'agent principal, puis tester la table hors oracle ou un autre modèle/troisième graine.
8. **Diff d'état** — `R2.1 table d'entités, 2e graine (20261204) : table 30/30 stable (100 % citation, 227,0 j), gist 93,3 %, full2 6,7 % (93,3 % inventé), closed_book 0 % (100 % refus), wrong_table 0 % (100 % inventé) ; 227,0 j et non 226,7 j ; fiche reports/rapport-r21-table-entites-seed2.md, sans commit.`
9. **Commit** — aucun (aucun `git add`, aucun fichier existant modifié).
10. **Blocage** — aucun.

