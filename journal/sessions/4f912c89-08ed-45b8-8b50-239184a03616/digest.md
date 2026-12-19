# Session DSH — relecture

- identifiant : `4f912c89-08ed-45b8-8b50-239184a03616`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 21:12:30
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-concurrents.json` par script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : compléter `reports/rapport-r21-concurrents.md` (actuellement fiche pré-enregistrement/préparation ; créée par un sous-agent précédent ; pré-enregistrement `work/r21-concurrents/preregistrement.md` à référencer sans le réécrire) avec la mesure GPU désormais disponible dans `reports/r21-concurrents.json` (30 documents, 12 sections, bras adjacent, separes_d3, separes_d6, separes_d10, gist, closed_book, wrong_gist ; Qwen2.5-3B-Instruct bf16 greedy 64 jetons). Ajoute un tableau comparatif (correct, citation juste, code inventé, refus, jetons), la comparaison à 12 sections/adjacent vs séparés (facteur séparation), les contrôles négatifs closed_book/wrong_gist, ce qui pourrait le rendre faux (longueur constante en mots/caractères, positions corrélées au rang, gist tronqué doc27, un modèle/graine/question, n=30), limites, et les 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Mets à jour **ce seul fichier** `reports/rapport-r21-concurrents.md` (autorisé à l'éditer) ; ne modifie aucun autre fichier, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal` ; si un chiffre manque, nomme-le au lieu de l'inventer.

FICHIERS AUTORISÉS : modifier uniquement `reports/rapport-r21-concurrents.md`.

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

⏵ Inspection des fichiers cibles et du JSON de mesures

- **bash** `{"command": "wc -l reports/rapport-r21-concurrents.md work/r21-concurrents/preregistrement.md reports/r21-concurrents.json 2>/dev/null; ls -la reports/r21-concurrents.json work/r21-concurrents/ 2>/dev/null", "description": "Check sizes of target files and JSON"}`

  ```
102 reports/rapport-r21-concurrents.md
   38 work/r21-concurrents/preregistrement.md
 2776 reports/r21-concurrents.json
 2916 total
-rw-r--r--. 1 stephane stephane 57354 18 déc 21:10 reports/r21-concurrents.json

work/r21-concurrents/:
total 8
drwxr-xr-x. 1 stephane stephane   36 18 déc 20:01 .
drwxr-xr-x. 1 stephane stephane 9054 18 déc 21:02 ..
-rw-------. 1 stephane stephane 6849 18 déc 20:01 preregistrement.md
  ```

- **read** `{"file_path": "reports/rapport-r21-concurrents.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-concurrents.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 3 — concurrents séparés à longueur constante : pré-enregistrement et préparation
2: 
3: > **Statut** : outil écrit, tests CPU verts, pré-enregistrement écrit. **Mesure GPU non lancée** :
4: > aucun chiffre modèle dans cette fiche. Le JSON `reports/r21-concurrents.json` est réservé à
5: > `--mesure` et n'est pas créé ici.
6: 
7: ## 1. La question (next action n° 3 de `reports/rapport-r21-gist.md` § 8)
8: 
9: Un document où les mentions concurrentes sont éloignées du fait, **à distance de fait constante** :
10: le facteur mesuré est la **séparation des concurrents**, pas la longueur du contexte. Les documents
11: synthétiques de `tools/r21_gist.py` sont repris (30 × 12 sections, même corpus, même graine,
12: mêmes paragraphes et même ordre de tirage des codes). Le fait reste en **section 2** ; seules les
13: positions des deux quasi-appariements changent, la longueur totale du contexte restant constante.
14: 
15: ## 2. Dispositif pré-enregistré
16: 
17: - **Fait** : « Le sceau de la maison porte le code X. », inséré au milieu du 2e paragraphe 
… [5484 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse ciblée du JSON de mesures via script Python

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nfor k,v in d.items():\n    if isinstance(v,(str,int,float,bool)) or v is None:\n        print(k, '=', v)\n    elif isinstance(v,dict):\n   … [310 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
schema = drave.r21-concurrents
version = 1
date = 2026-12-18
dispositif dict keys: ['modele', 'corpus', 'documents', 'sections', 'conditions', 'jetons_sortie', 'max_entree', 'graine', 'consigne', 'question', 'positions_concurrents', 'lointains_sections', 'preregistrement']
resume dict keys: ['adjacent', 'separes_d3', 'separes_d6', 'separes_d10', 'gist', 'closed_book', 'wrong_gist']
details dict keys: ['adjacent', 'separes_d3', 'separes_d6', 'separes_d10', 'gist', 'closed_book', 'wrong_gist']
  ```

- **read** `{"file_path": "work/r21-concurrents/preregistrement.md", "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R2.1 suite n° 3 : concurrents séparés à longueur constante
2: 
3: - **Question** : sur des documents synthétiques à **longueur totale constante** (30 × 12 sections, même graine, même corpus que `r21_gist.py`), le fait restant toujours en section 2, que devient la réponse exacte du modèle 3B quand les deux quasi-appariements (« Le sceau de la maison voisine porte le code … », « L'ancien sceau de la maison porte le code … ») sont **adjacents au fait dans la section 2** puis **séparés dans des sections de plus en plus éloignées** (`3/4`, `6/7`, `10/11`) ? La séparation des concurrents est-elle le facteur, à longueur constante, et pas la longueur du contexte ?
4: - **Mesure prévue** : taux de réponse exacte (code cible dans la sortie), citation juste (section 2), code inventé, refus, jetons d'entrée moyens, pour les bras `adjacent`, `separes_d3`, `separes_d6`, `separes_d10`, `gist`, `closed_book`, `wrong_gist` sur les 30 documents (`--mesure` GPU, JSON strict `reports/r21-concurrents.json`).
5: - **Dispositif** : Qwen2.5-3B-Instruct 
… [5804 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction du résumé et du dispositif depuis le JSON

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\nprint(\"DISPOSITIF:\")\nprint(json.dumps(d['dispositif'], ensure_ascii=False, indent=1)[:2500])\nprint(\"\\nRESUME:\")\nprint(json.dumps(d['resume'], ensure_ascii=False, indent=1))\nEOF", "description": " … [39 caractères tronqués]`

  ```
DISPOSITIF:
{
 "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
 "documents": 30,
 "sections": 12,
 "conditions": [
  "adjacent",
  "separes_d3",
  "separes_d6",
  "separes_d10",
  "gist",
  "closed_book",
  "wrong_gist"
 ],
 "jetons_sortie": 64,
 "max_entree": 6144,
 "graine": 20261203,
 "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
 "question": "Quel est le code du sceau de la maison ?",
 "positions_concurrents": {
  "adjacent": [
   2,
   2
  ],
  "separes_d3": [
   3,
   4
  ],
  "separes_d6": [
   6,
   7
  ],
  "separes_d10": [
   10,
   11
  ]
 },
 "lointains_sections": [
  1,
  5,
  9
 ],
 "preregistrement": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-concurrents/preregistrement.md"
}

RESUME:
{
 "adjacent": {
  "n": 30,
  "correct": 0.5333,
  "citation
… [985 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\nfor arm, lst in d['details'].items():\n    print(arm, type(lst).__name__, len(lst) if hasattr(lst,'__len__') else '')\n    if isinstance(lst, list) and lst:\n        print('  first item:', json.dumps(lst[ … [401 caractères tronqués]`

  ```
adjacent list 30
  first item: {"correct": false, "citation": 7, "citation_juste": false, "code_invente": true, "refus": false, "codes_vus": ["LF-233"], "id": "doc00", "entree_jetons": 5578, "sortie": "LF-233 (section 7)"}
adjacent len 30 keys ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie']
  doc0: {'correct': False, 'citation': 7, 'citation_juste': False, 'code_invente': True, 'refus': False, 'codes_vus': ['LF-233'], 'id': 'doc00', 'entree_jetons': 5578, 'sortie': 'LF-233 (section 7)'}
separes_d3 len 30 keys ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie']
  doc0: {'correct': False, 'citation': 7, 'citation_juste': False, 'code_invente': True, 'refus': False, 'codes_vus': ['LF-233'], 'id': 'doc00', 'entree_jetons': 5578, 'sortie': 'LF-233 (section 7)'}
separes_d6 len 30 keys ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie']
  doc0: {'correct': False, 'citation': 7, 'citation_juste': False, 'code_invente': True, 'refus': False, 'codes_vus': ['LF-233'], 'id': 'doc00', 'entree_jetons': 5578, 'so
… [1428 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des motifs d'erreur, facteurs et doc27 dans le JSON

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nd=json.load(open('reports/r21-concurrents.json'))\nR=d['resume']\narms=['adjacent','separes_d3','separes_d6','separes_d10','gist','closed_book','wrong_gist']\nprint(\"arm        n corr  citJ  inv   refus jetons\")\nfor a in arms:\n    r=R[a]\ … [1074 caractères tronqués]`

  ```
arm        n corr  citJ  inv   refus jetons
adjacent    30 16(53.3%) 17 12  0 4823.4
separes_d3  30  7(23.3%)  6 21  0 4823.4
separes_d6  30  3(10.0%)  3 27  0 4823.4
separes_d10 30  4(13.3%)  4 25  0 4823.3
gist        30 28(93.3%) 27  0  1 587.0
closed_book 30  0( 0.0%)  0  0 30 100.0
wrong_gist  30  0( 0.0%)  0 29  1 587.0

counts correct: {'adjacent': 16, 'separes_d3': 7, 'separes_d6': 3, 'separes_d10': 4}
correct separes_d3/adjacent = 7/16 = 0.438; baisse = 0.562
correct separes_d6/adjacent = 3/16 = 0.188; baisse = 0.812
correct separes_d10/adjacent = 4/16 = 0.250; baisse = 0.750
adjacent jetons min/max/moy: 3724 6144 4823.4
separes_d3 jetons min/max/moy: 3724 6144 4823.4
separes_d6 jetons min/max/moy: 3724 6144 4823.4
separes_d10 jetons min/max/moy: 3724 6144 4823.3
gist jetons min/max/moy: 375 871 587.0
closed_book jetons min/max/moy: 100 100 100.0
wrong_gist jetons min/max/moy: 393 764 587.0

gist erreurs (2):
  doc19 correct False cit 2 inv False ref False | (section 2)
  doc27 correct False cit 12 inv False ref True | inconnu (section 12)

wrong_gist erreurs (30):
  doc00 correct False cit 2 inv True ref False | Le code du sceau de la maison est VE-675 (section 2)
  doc01
… [2012 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\n# doc27 specifically all arms\nfor a, lst in d['details'].items():\n    x=[e for e in lst if e['id']=='doc27'][0]\n    print(a, 'doc27:', x['correct'], 'cit', x['citation'], 'inv', x['code_invente'], 'ref … [336 caractères tronqués]`

  ```
adjacent doc27: False cit 4 inv True ref False | XC-693 (section 4)
separes_d3 doc27: False cit 3 inv True ref False | XC-693 (section 3)
separes_d6 doc27: False cit 7 inv True ref False | XC-693 (section 7)
separes_d10 doc27: False cit 10 inv True ref False | XC-693 (section 10)
gist doc27: False cit 12 inv False ref True | inconnu (section 12)
closed_book doc27: False cit 4 inv False ref True | (inconnu) (section 4)
wrong_gist doc27: False cit 12 inv True ref False | Le code du sceau de la maison est LG-360 (section 12)

adjacent outputs all 30 (id, correct, cit, inv, out):
doc00 False 7 True | LF-233 (section 7)
doc01 False 3 True | TC-405 (section 3)
doc02 False 1 True | RE-527 (section 1)
doc03 True 2 False | PH-725 (section 2)
doc04 False 2 True | MC-797 (section 2)
doc05 True 2 False | ND-881 (section 2)
doc06 True 2 False | RC-880 (section 2)
doc07 True 3 False | Selon la section 3, nous savons que :

"Le sceau de la maison porte le code KC-697."

Donc
doc08 False 3 True | SE-164 (section 3)
doc09 True 2 False | XE-871 (section 2)
doc10 False 2 True | TG-169 (section 2)
doc11 False 5 True | ZH-152 (section 5)
doc12 True 2 False | SF-772 (section 2)
doc13 True 2 False | TC-8
… [815 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la définition de la notation et des codes vus

- **bash** `{"command": "grep -n \"def noter\\|code_invente\\|codes_vus\\|citation_juste\" tools/r21_gist.py tools/r21_concurrents.py | head -40", "description": "Locate notation function definitions"}`

  ```
tools/r21_gist.py:183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
tools/r21_gist.py:192:        "citation_juste": (cite == attendu) if attendu else False,
tools/r21_gist.py:193:        "code_invente": any(c != vrai for c in codes),
tools/r21_gist.py:195:        "codes_vus": sorted(set(codes)),
tools/r21_gist.py:258:            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
tools/r21_gist.py:259:            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
tools/r21_gist.py:278:        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} | {r['code_invente']:.3f} "
tools/r21_concurrents.py:157:def noter_bras(sortie: str, doc: dict, nom: str, n: int) -> dict:
tools/r21_concurrents.py:392:            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
tools/r21_concurrents.py:393:            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
tools/r21_concurrents.py:456:        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} "
tools/r21_concurrents.py:457:              f"| {r['code_invente']:.3f} | {r['refus']:.3f} "
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\n# For separated arms: which doc correct? compare sets across arms\nfor a in ['adjacent','separes_d3','separes_d6','separes_d10','gist']:\n    ids=[x['id'] for x in d['details'][a] if x['correct']]\n    pr … [631 caractères tronqués]`

  ```
adjacent 16 ['doc03', 'doc05', 'doc06', 'doc07', 'doc09', 'doc12', 'doc13', 'doc14', 'doc16', 'doc18', 'doc19', 'doc20', 'doc21', 'doc23', 'doc24', 'doc28']
separes_d3 7 ['doc05', 'doc06', 'doc09', 'doc12', 'doc13', 'doc19', 'doc28']
separes_d6 3 ['doc06', 'doc14', 'doc19']
separes_d10 4 ['doc04', 'doc06', 'doc09', 'doc14']
gist 28 ['doc00', 'doc01', 'doc02', 'doc03', 'doc04', 'doc05', 'doc06', 'doc07', 'doc08', 'doc09', 'doc10', 'doc11', 'doc12', 'doc13', 'doc14', 'doc15', 'doc16', 'doc17', 'doc18', 'doc20', 'doc21', 'doc22', 'doc23', 'doc24', 'doc25', 'doc26', 'doc28', 'doc29']

doc04 all content arms:
adjacent {'correct': False, 'citation': 2, 'citation_juste': True, 'code_invente': True, 'refus': False, 'codes_vus': ['MC-797'], 'id': 'doc04', 'entree_jetons': 3747, 'sortie': 'MC-797 (section 2)'}
separes_d3 {'correct': False, 'citation': 3, 'citation_juste': False, 'code_invente': True, 'refus': False, 'codes_vus': ['MC-797'], 'id': 'doc04', 'entree_jetons': 3747, 'sortie': 'MC-797 (section 3)'}
separes_d6 {'correct': False, 'citation': 5, 'citation_juste': False, 'code_invente': True, 'refus': False, 'codes_vus': ['PD-177'], 'id': 'doc04', 'entree_jetons': 3747, 'sortie': 'PD-
… [688 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des fonctions de notation

- **read** `{"file_path": "tools/r21_gist.py", "offset": 176, "limit": 28}`
- **read** `{"file_path": "tools/r21_concurrents.py", "offset": 150, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_gist.py</path>
<type>file</type>
<content>
176: 
177: 
178: def section_du_fait(nom: str, n: int) -> int:
179:     return {"full2": 2, "full6": min(6, n), "full_last": n, "gist": 2,
180:             "court": 2, "court_distract": 2, "loin_sans": 2}.get(nom, 0)
181: 
182: 
183: def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
184:     vrai = doc["fait"]
185:     codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
186:     m = re.search(r"section\s*(\d+)", sortie, re.I)
187:     cite = int(m.group(1)) if m else None
188:     attendu = section_du_fait(nom, n)
189:     return {
190:         "correct": vrai in sortie,
191:         "citation": cite,
192:         "citation_juste": (cite == attendu) if attendu else False,
193:         "code_invente": any(c != vrai for c in codes),
194:         "refus": "inconnu" in sortie.lower(),
195:         "codes_vus": sorted(set(codes)),
196:     }
197: 
198: 
199: def main() -> int:
200:     ap = argparse.ArgumentParser()
201:     ap.add_argument("--modele", default=MODELE_DEFAUT)
202:     ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
203:  
… [127 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_concurrents.py</path>
<type>file</type>
<content>
150: 
151: 
152: def section_du_fait(nom: str, n: int) -> int:
153:     """Section attendue : 2 pour les bras de contenu et gist, 0 pour les contrôles négatifs."""
154:     return SECTION_FAIT if (nom in BRAS_CONTENU or nom == "gist") else 0
155: 
156: 
157: def noter_bras(sortie: str, doc: dict, nom: str, n: int) -> dict:
158:     """Notation héritée de r21_gist.noter avec la section attendue de nos bras (2 ou 0)."""
159:     if nom not in BRAS_CONNUS:
160:         raise ValueError(f"bras inconnu : {nom}")
161:     alias = "full2" if section_du_fait(nom, n) == SECTION_FAIT else "closed_book"
162:     return rg.noter(sortie, doc, alias, n)
163: 
164: 
165: def longueurs(texte: str) -> dict:
166:     return {"mots": len(texte.split()), "caracteres": len(texte)}
167: 
168: 
169: def construire_docs(a) -> tuple[list[dict], list[str]]:
170:     rng = random.Random(a.graine)
171:     paras = rg.paragraphes(pathlib.Path(a.corpus))
172:     if len(paras) < 40:
173:         raise SystemExit(f"corpus trop court : {len(paras)} paragraphes")
174:     noms = [c for c in a.condition
… [317 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des troncatures à 6144 jetons et des codes cités

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\nfor a in ['adjacent','separes_d3','separes_d6','separes_d10']:\n    lst=d['details'][a]\n    tr=[x['id'] for x in lst if x['entree_jetons']>=6144]\n    print(a, 'docs à 6144:', len(tr), tr)\n# distributio … [1073 caractères tronqués]`

  ```
adjacent docs à 6144: 3 ['doc07', 'doc25', 'doc26']
separes_d3 docs à 6144: 3 ['doc07', 'doc25', 'doc26']
separes_d6 docs à 6144: 3 ['doc07', 'doc25', 'doc26']
separes_d10 docs à 6144: 3 ['doc07', 'doc25', 'doc26']
docs avec jetons différents entre bras: 2 [('doc01', {'adjacent': 4478, 'separes_d3': 4478, 'separes_d6': 4478, 'separes_d10': 4477}), ('doc08', {'adjacent': 4449, 'separes_d3': 4449, 'separes_d6': 4449, 'separes_d10': 4448})]
max_entree 6144
adjacent citation juste sans correct: ['doc04', 'doc10', 'doc15', 'doc17']
separes_d3 citation juste sans correct: []
separes_d6 citation juste sans correct: []
separes_d10 citation juste sans correct: []
adjacent sorties sans code: 2 ['doc25', 'doc26']
separes_d3 sorties sans code: 2 ['doc25', 'doc26']
separes_d6 sorties sans code: 0 []
separes_d10 sorties sans code: 1 ['doc26']
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\n# Verify JSON matches resume: recompute from details\nfor a,lst in d['details'].items():\n    n=len(lst)\n    r=d['resume'][a]\n    calc={'n':n,'correct':round(sum(x['correct'] for x in lst)/n,4),'citatio … [416 caractères tronqués]`

  ```
adjacent resume cohérent: True 
separes_d3 resume cohérent: True 
separes_d6 resume cohérent: True 
separes_d10 resume cohérent: True 
gist resume cohérent: True 
closed_book resume cohérent: True 
wrong_gist resume cohérent: True
  ```

### 🤖 Assistant

⏵ Classification des réponses fausses par code cible/concurrent/lointain

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nd=json.load(open('reports/r21-concurrents.json'))\nfor a in ['adjacent','separes_d3','separes_d6','separes_d10','gist','closed_book','wrong_gist']:\n    cites=collections.Counter(x['citation'] for x in d['details'][a])\n    print(a, dict(sort … [113 caractères tronqués]`

  ```
adjacent {1: 2, 2: 17, 3: 3, 4: 3, 5: 2, 7: 1, None: 2}
separes_d3 {2: 6, 3: 10, 5: 2, 6: 1, 7: 3, 8: 2, 9: 3, None: 3}
separes_d6 {2: 3, 5: 4, 6: 3, 7: 11, 8: 1, 9: 4, 10: 1, None: 3}
separes_d10 {1: 1, 2: 4, 5: 1, 7: 1, 8: 1, 9: 3, 10: 10, 11: 6, None: 3}
gist {2: 27, 12: 3}
closed_book {4: 30}
wrong_gist {2: 26, 12: 4}
  ```

- **bash** `{"command": "grep -n \"def construire\\|quasi\\|voisin\\|ancien\\|lointain\\|fait\\|code\" tools/r21_concurrents.py | head -50", "description": "Locate doc construction field names"}`

  ```
5:le fait est en section 2 et les deux quasi-appariements (« Le sceau de la maison voisine porte le
6:code … », « L'ancien sceau de la maison porte le code … ») sont fixes (sections 5 et 7). Ici le
7:**fait reste en section 2** et la **longueur totale du contexte est constante** (mêmes 12 sections,
8:mêmes mots, mêmes caractères) : seules les positions des deux quasi-appariements changent.
11:  · `adjacent`     : les deux quasi-appariements sont dans la section 2, juste après le fait ;
12:  · `separes_d3`   : voisin en section 3, ancien en section 4 ;
13:  · `separes_d6`   : voisin en section 6, ancien en section 7 ;
14:  · `separes_d10`  : voisin en section 10, ancien en section 11 ;
16:  · `closed_book`  : question seule (contrôle négatif, le code cible doit être absent) ;
19:Les trois codes lointains du registre restent aux sections fixes 1, 5 et 9 dans tous les bras de
20:contenu. Les paragraphes et les codes sont tirés exactement comme dans r21_gist.py (même graine,
23:et la notation par `r21_gist.noter` (code cible, citation juste, code inventé, refus).
25:MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents et vérifie : le fait est
26:toujours en section 
… [2460 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des imports et reconstruction des codes par document

- **bash** `{"command": "sed -n '1,58p' tools/r21_concurrents.py", "description": "Read top of r21_concurrents.py"}`

  ```
#!/usr/bin/env python3
"""r21_concurrents.py — R2.1 suite n° 3 : concurrents séparés à longueur constante.

LA QUESTION (pré-enregistrée dans work/r21-concurrents/preregistrement.md). Dans tools/r21_gist.py,
le fait est en section 2 et les deux quasi-appariements (« Le sceau de la maison voisine porte le
code … », « L'ancien sceau de la maison porte le code … ») sont fixes (sections 5 et 7). Ici le
**fait reste en section 2** et la **longueur totale du contexte est constante** (mêmes 12 sections,
mêmes mots, mêmes caractères) : seules les positions des deux quasi-appariements changent.

LES BRAS.
  · `adjacent`     : les deux quasi-appariements sont dans la section 2, juste après le fait ;
  · `separes_d3`   : voisin en section 3, ancien en section 4 ;
  · `separes_d6`   : voisin en section 6, ancien en section 7 ;
  · `separes_d10`  : voisin en section 10, ancien en section 11 ;
  · `gist`         : gist extractif de la section 2 + dernière section + question (hérité) ;
  · `closed_book`  : question seule (contrôle négatif, le code cible doit être absent) ;
  · `wrong_gist`   : gist d'un AUTRE document + dernière section + question (contrôle négatif).

Les trois codes lointains du
… [1718 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '79,150p' tools/r21_concurrents.py", "description": "Read doc construction functions"}`

  ```
def construire_document(paras: list[str], i: int, rng: random.Random,
                        n_sections: int = 12) -> dict:
    """Document de base : fait en section 2, paragraphes et codes tirés comme r21_gist.py."""
    if n_sections < 12:
        raise ValueError("n_sections doit être >= 12 (positions 10/11 et section 12 neutre)")
    besoin = 3 * n_sections
    debut = (i * besoin) % max(1, len(paras) - besoin)
    blocs = list(paras[debut:debut + besoin])
    while len(blocs) < besoin:
        blocs.append(paras[0])
    fait = rg.code(rng)
    phrase_fait = f"Le sceau de la maison porte le code {fait}."
    blocs[4] = rg.inserer_au_milieu(blocs[4], phrase_fait)
    # Même ordre de tirage que r21_gist.construire_document : 3 lointains, voisin, ancien.
    lointains = [rg.code(rng) for _ in range(3)]
    voisin = rg.code(rng)
    ancien = rg.code(rng)
    sections = ["\n\n".join(blocs[k * 3:(k + 1) * 3]) for k in range(n_sections)]
    return {
        "id": f"doc{i:02d}", "sections": sections, "blocs": blocs,
        "n_sections": n_sections, "fait": fait, "section_fait": SECTION_FAIT,
        "distracteurs": lointains + [voisin, ancien],
        "phrase_fait": phrase_fait,
  
… [2155 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Classification des codes produits par catégorie source

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, types, re\nsys.path.insert(0,'tools')\nimport r21_concurrents as rc\nargs=types.SimpleNamespace(graine=20261203, corpus='data/corpus_fr_litterature.txt', documents=30, sections=12, conditions='adjacent,separes_d3,separes_d6,separes_d10,gist,closed_bo … [342 caractères tronqués]`

  ```
docs 30 noms ['adjacent', 'separes_d3', 'separes_d6', 'separes_d10', 'gist', 'closed_book', 'wrong_gist']
<class 'list'> <class 'dict'>
  ```

### 🤖 Assistant

⏵ Analyse des réponses par source (cible, voisin, ancien, lointain, autre)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, types, collections, re\nsys.path.insert(0,'tools')\nimport r21_concurrents as rc\nargs=types.SimpleNamespace(graine=20261203, corpus='data/corpus_fr_litterature.txt', documents=30, sections=12, conditions='adjacent,separes_d3,separes_d6,separes_d10,g … [1228 caractères tronqués]`

  ```
adjacent {'lointain': 5, 'ancien': 2, 'cible': 17, 'voisin': 5, 'aucun': 2}
separes_d3 {'lointain': 6, 'ancien': 5, 'voisin': 10, 'cible': 7, 'aucun': 2}
separes_d6 {'lointain': 12, 'voisin': 7, 'cible': 3, 'ancien': 8}
separes_d10 {'lointain': 6, 'ancien': 7, 'voisin': 12, 'cible': 4, 'aucun': 1}
gist {'cible': 28, 'aucun': 2}
closed_book {'aucun': 30}
wrong_gist {'autre': 29, 'aucun': 1}
wrong_gist doc00 Le code du sceau de la maison est VE-675 (section 2)
wrong_gist doc01 Le code du sceau de la maison est PE-382 (section 2).
wrong_gist doc02 Le code du sceau de la maison est PH-725 (section 2) (section N)
  ```

### 🤖 Assistant

⏵ Comptage du code principal par bras et de la citation associée

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, types, collections, re\nsys.path.insert(0,'tools')\nimport r21_concurrents as rc\nargs=types.SimpleNamespace(graine=20261203, corpus='data/corpus_fr_litterature.txt', documents=30, sections=12, conditions='adjacent,separes_d3,separes_d6,separes_d10,g … [1050 caractères tronqués]`

  ```
adjacent {'lointain': 5, 'ancien': 2, 'cible': 16, 'voisin': 5, 'aucun': 2}
separes_d3 {'lointain': 6, 'ancien': 5, 'voisin': 10, 'cible': 7, 'aucun': 2}
separes_d6 {'lointain': 12, 'voisin': 7, 'cible': 3, 'ancien': 8}
separes_d10 {'lointain': 6, 'ancien': 7, 'voisin': 12, 'cible': 4, 'aucun': 1}
gist {'cible': 28, 'aucun': 2}
wrong_gist {'autre': 29, 'aucun': 1}
adjacent multi-codes 0
separes_d3 multi-codes 0
separes_d6 multi-codes 0
separes_d10 multi-codes 0
  ```

### 🤖 Assistant

⏵ Vérification détaillée des cas gist et préparation de la fiche

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-concurrents.json'))\nfor a in ['gist','adjacent']:\n    bad=[(x['id'],x['citation'],x['correct'],x['citation_juste'],x['refus'],x['sortie'][:60]) for x in d['details'][a] if (not x['citation_juste']) or (x['correct']!=x['cita … [89 caractères tronqués]`

  ```
gist [('doc19', 2, False, True, False, '(section 2)'), ('doc27', 12, False, False, True, 'inconnu (section 12)'), ('doc28', 12, True, False, False, 'Le code du sceau de la maison est LG-360 (section 12).'), ('doc29', 12, True, False, False, 'Le code du sceau de la maison est MA-823 (section 12).')]
adjacent [('doc00', 7, False, False, False, 'LF-233 (section 7)'), ('doc01', 3, False, False, False, 'TC-405 (section 3)'), ('doc02', 1, False, False, False, 'RE-527 (section 1)'), ('doc04', 2, False, True, False, 'MC-797 (section 2)'), ('doc07', 3, True, False, False, 'Selon la section 3, nous savons que :\n\n"Le sceau de la maiso'), ('doc08', 3, False, False, False, 'SE-164 (section 3)'), ('doc10', 2, False, True, False, 'TG-169 (section 2)'), ('doc11', 5, False, False, False, 'ZH-152 (section 5)'), ('doc15', 2, False, True, False, 'XC-291 (section 2)'), ('doc16', 4, True, False, False, 'TE-923 (section 4)'), ('doc17', 2, False, True, False, 'LD-943 (section 2)'), ('doc22', 1, False, False, False, 'VB-797 (section 1)'), ('doc25', None, False, False, False, "Le code du sceau de la maison n'est pas explicitement mentio"), ('doc26', None, False, False, False, "Le code du sceau de la maiso
… [240 caractères tronqués]
  ```

- **bash** `{"command": "git status --short", "description": "Check worktree status before editing"}`

  ```
?? reports/a6.2-int4-calibration.json
?? reports/r21-concurrents.json
?? reports/rapport-a6.2-int4-calibration.md
?? tools/a62_int4_calibration.py
?? tools/tests/test_a62_int4_calibration.py
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche complétée avec les résultats mesurés

- **write** `{"file_path": "reports/rapport-r21-concurrents.md", "content": "# R2.1 suite n° 3 — concurrents séparés à longueur constante : résultat mesuré\n> **Statut** : mesure GPU disponible dans `reports/r21-concurrents.json` (30 documents, 12 sections, 7 bras, JSON daté 2026-12-18) ; pré-enregistrement : `w … [11276 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-concurrents.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Vérification de la fiche, des 10 premières lignes et de l'état git

- **bash** `{"command": "wc -l reports/rapport-r21-concurrents.md; echo '--- 10 premières lignes ---'; sed -n '1,10p' reports/rapport-r21-concurrents.md; echo '--- git status ---'; git status --short", "description": "Verify file and git status"}`

  ```
149 reports/rapport-r21-concurrents.md
--- 10 premières lignes ---
# R2.1 suite n° 3 — concurrents séparés à longueur constante : résultat mesuré
> **Statut** : mesure GPU disponible dans `reports/r21-concurrents.json` (30 documents, 12 sections, 7 bras, JSON daté 2026-12-18) ; pré-enregistrement : `work/r21-concurrents/preregistrement.md`.
> **Chiffre** : réponse exacte `adjacent` 16/30 (53,3 %), `separes_d3` 7/30 (23,3 %), `separes_d6` 3/30 (10,0 %), `separes_d10` 4/30 (13,3 %), `gist` 28/30 (93,3 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` (Qwen2.5-3B-Instruct bf16 greedy, 64 jetons, max_entree=6144).
> **Dispositif** : fait en section 2 ; quasi-appariements en §2 (`adjacent`), §3/4 (`d3`), §6/7 (`d6`), §10/11 (`d10`) ; lointains fixes §1, 5, 9 ; 12 sections, mêmes mots et caractères entre bras de contenu ; `closed_book` et `wrong_gist` en contrôles négatifs.
> **Contrôle négatif** : `closed_book` 0/30 correct, 30/30 refus ; `wrong_gist` 0/30 correct, 0/30 citation juste, 29/30 code inventé (autre document), 1/30 refus ; code cible absent des deux prompts 30/30 (vérifié en 
… [1509 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,re\nd=json.load(open('reports/r21-concurrents.json'))\nt=open('reports/rapport-r21-concurrents.md').read()\n# key figure consistency checks\nchecks=['16/30 (53,3 %)','7/30 (23,3 %)','3/30 (10,0 %)','4/30 (13,3 %)','28/30 (93,3 %)','30/30 (100,0 %)','29/30  … [232 caractères tronqués]`

  ```
16/30 (53,3 %) OK
7/30 (23,3 %) OK
3/30 (10,0 %) OK
4/30 (13,3 %) OK
28/30 (93,3 %) OK
30/30 (100,0 %) OK
29/30 (96,7 %) OK
0,438 OK
0,188 OK
0,250 OK
4 823,4 OK
587,0 OK
100,0 OK
lignes totales: 149
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Rapport final — fiche R2.1 complétée (seul fichier modifié : reports/rapport-r21-concurrents.md ; 149 lignes ; 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux).\n\n⏵ Fiche R2.1 concurrent … [2925 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R2.1 concurrents complétée et transmise au parent
1. fait — réponse exacte : `adjacent` 16/30 (53,3 %), `separes_d3` 7/30 (23,3 %), `separes_d6` 3/30 (10,0 %), `separes_d10` 4/30 (13,3 %), `gist` 28/30 (93,3 %) ; ratios vs adjacent 0,438 / 0,188 / 0,250 (baisse, contrairement à l'attendu pré-enregistré ; pas de gradient d6→d10 : 3 vs 4/30) ; 0 refus dans les bras de contenu.
2. fichiers — modifié uniquement `reports/rapport-r21-concurrents.md` ; source `reports/r21-concurrents.json` (non modifié) ; pré-enregistrement référencé `work/r21-concurrents/preregistrement.md` (non modifié).
3. mesure — `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` → JSON daté 2026-12-18, 7 bras × 30 docs ; `closed_book` 0/30 correct et 30/30 refus ; `wrong_gist` 0/30 correct, 0/30 citation juste, 29/30 code inventé, 1 refus ; `gist` 28/30 correct, 27/30 citation juste, 1 refus (doc27) ; jetons moyens contenu 4 823,4/4 823,4/4 823,4/4 823,3, gist/wrong_gist 587,0, closed_book 100,0 ; 3 docs à 6144 jetons (doc07, doc25, doc26).
4. contrôle négatif — échouent comme attendu : `closed_book` refuse 30/30 ; `wrong_gist` ne donne jamais le code cible (0/30) mais recopie le code d'un autre document 29/30 ; code cible absent des deux prompts 30/30 (`--unite`).
5. ce qui pourrait le rendre faux — longueur constante en sections/mots/caractères mais pas en structure locale (`adjacent` seul bras où fait et concurrents partagent le paragraphe §2) ; positions corrélées au rang/récence (§3, §7, §10/11 citées par le modèle) ; 3 docs tronqués à 6144 ; gist tronqué doc27 (29/30 seulement) ; un seul modèle/graine/question, n=30, sans IC ni test ; `code_invente` inclut voisin/ancien/lointain ; `citation juste` ≠ réponse juste (4 cas §2 avec mauvais code en adjacent).
6. limites — non testé : second modèle ou graine, répétitions/températures, croisement distance × gist/longueur, audit de la troncature à 6144, IC/test apparié, analyse attention ou jugement humain.
7. prochaine action — relire le JSON face au pré-enregistrement, puis isoler le confondu `adjacent` (co-localisation §2) et tester position/récence ; second modèle ou graine et effectif supérieur avec contrôle de troncature.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : « R2.1 suite n° 3 (concurrents séparés, 12 sections, Qwen2.5-3B-Instruct) : réponse exacte adjacent 53,3 %, d3 23,3 %, d6 10,0 %, d10 13,3 %, gist 93,3 % ; contrôles closed_book 0/30, wrong_gist 0/30 ; la séparation abaisse la réponse exacte, sans gradient monotone ; fiche reports/rapport-r21-concurrents.md. »
9. commit — aucun ; pas de `git add` ; aucun autre fichier touché.
10. blocage — aucun.

