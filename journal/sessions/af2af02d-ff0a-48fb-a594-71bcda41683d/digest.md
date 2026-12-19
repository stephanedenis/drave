# Session DSH — relecture

- identifiant : `af2af02d-ff0a-48fb-a594-71bcda41683d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 20:51:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-entites.json` par un script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : compléter la fiche de la mesure GPU R21 « table d'entités » : `reports/r21-entites.json` vient d'être produit (30 documents, 12 sections, bras table, table_plus_derniere, gist, full2, closed_book, wrong_table ; modèle Qwen2.5-3B-Instruct bf16 greedy 64 jetons ; mesures correct/citation juste/code inventé/refus/coût). Le fichier `reports/rapport-r21-table-entites.md` est pour l'instant la fiche de pré-enregistrement/préparation (créée par un sous-agent précédent ; son pré-enregistrement `work/r21-entites/preregistrement.md` est à référencer sans le réécrire). Mets à jour **ce seul fichier** `reports/rapport-r21-table-entites.md` (tu es autorisé à l'éditer) pour ajouter le verdict mesuré : tableau comparatif des 6 bras (correct, citation juste, code inventé, refus, jetons), comparaison table vs gist vs full2, contrôles négatifs (closed_book, wrong_table), ce qui pourrait le rendre faux (documents synthétiques, table extractive oracle, n=30, un modèle/graine, citation wrong_table), limites, et 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun autre fichier, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal` ; si un chiffre manque dans le JSON, nomme-le au lieu de l'inventer.

FICHIERS AUTORISÉS : modifier uniquement `reports/rapport-r21-table-entites.md`.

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

⏵ Inspection des fichiers R21 et de la fiche existante

- **bash** `{"command": "wc -l reports/r21-entites.json reports/rapport-r21-table-entites.md work/r21-entites/preregistrement.md 2>&1; ls -la reports/r21* work/r21-entites/ 2>&1 | head -30", "description": "Check R21 file sizes and existence"}`

  ```
2358 reports/r21-entites.json
   55 reports/rapport-r21-table-entites.md
   21 work/r21-entites/preregistrement.md
 2434 total
-rw-r--r--. 1 stephane stephane  1218  4 déc 00:12 reports/r21-analyse.json
-rw-r--r--. 1 stephane stephane 47282 18 déc 20:51 reports/r21-entites.json
-rw-r--r--. 1 stephane stephane 43604  4 déc 12:23 reports/r21-filtre-05b.json
-rw-r--r--. 1 stephane stephane 47872  4 déc 12:05 reports/r21-filtre.json
-rw-r--r--. 1 stephane stephane   556  4 déc 12:50 reports/r21-filtre-ordre.json
-rw-r--r--. 1 stephane stephane 47688  4 déc 12:14 reports/r21-filtre-seed2.json
-rw-r--r--. 1 stephane stephane 45358  3 déc 23:09 reports/r21-gist-05b.json
-rw-r--r--. 1 stephane stephane 22824  4 déc 02:21 reports/r21-gist-isolement-05b.json
-rw-r--r--. 1 stephane stephane 25165  4 déc 02:10 reports/r21-gist-isolement.json
-rw-r--r--. 1 stephane stephane 48625  3 déc 23:04 reports/r21-gist.json
-rw-r--r--. 1 stephane stephane 41526  4 déc 02:19 reports/r21-gist-seed2.json
-rw-r--r--. 1 stephane stephane 25002  4 déc 02:25 reports/r21-gist-seed3.json

work/r21-entites/:
total 8
drwxr-xr-x. 1 stephane stephane   74 18 déc 19:38 .
drwxr-xr-x. 1 stephane stephane 9024 18 déc 20:
… [144 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\nprint(type(d).__name__, list(d.keys()) if isinstance(d,dict) else len(d))\n\"", "description": "Inspect top-level JSON structure"}`

  ```
dict ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
  ```

- **read** `{"file_path": "reports/rapport-r21-table-entites.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 2 — table d'entités et de faits (fiche de pré-enregistrement et de préparation)
2: 
3: - **Question** : sur les 30 documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), une table d'entités et de faits compacte (fragments entité / attribut / valeur / section, sans phrases) permet-elle au modèle 3B de retrouver le code du sceau de la maison et de citer la section 2, à coût d'entrée réduit ?
4: - **Mesure prévue** : réponse exacte (code cible), citation juste (section 2), code inventé, refus, jetons d'entrée moyens pour 6 bras sur 30 documents, via `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (mesure non lancée ici ; JSON final à venir, aucun chiffre modèle inventé).
5: - **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), bf16, greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, gra
… [4180 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\nprint('schema', d.get('schema'), 'version', d.get('version'), 'date', d.get('date'))\nprint('DISPOSITIF:', json.dumps(d.get('dispositif'), ensure_ascii=False, indent=1)[:1800])\nprint('RESUME:', json.dumps(d.get( … [379 caractères tronqués]`

  ```
schema drave.r21-entites version 1 date 2026-12-18
DISPOSITIF: {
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
 "graine": 20261203,
 "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
 "question": "Quel est le code du sceau de la maison ?",
 "format_table": "Entité | Attribut | Valeur | Section"
}
RESUME: {
 "table": {
  "n": 30,
  "correct": 1.0,
  "citation_juste": 1.0,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 226.7
 },
 "table_plus_derniere": {
  "n": 30,
  "correct": 0.9,
  "citation_juste": 1.0,
  "code_invente": 0.0,
  "refus": 0.0,
  "entree_jetons_moyen": 601.
… [699 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\ndet=d['details']['table']\nprint('detail table type', type(det).__name__, 'len', len(det))\nif isinstance(det,list): print('keys', list(det[0].keys())); print(json.dumps(det[0], ensure_ascii=False)[:700])\nelif i … [113 caractères tronqués]`

  ```
detail table type list len 30
keys ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie']
{"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["MA-279"], "id": "doc00", "entree_jetons": 227, "sortie": "MA-279 (section 2)"}
  ```

- **read** `{"file_path": "work/r21-entites/preregistrement.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r21-entites/preregistrement.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R2.1 suite n° 2 : table d'entités et de faits
2: 
3: - **Question** : sur les documents synthétiques de `r21_gist.py` (fait en section 2, trois codes lointains du registre, deux quasi-appariements « sceau de la maison voisine » et « ancien sceau de la maison »), une table d'entités et de faits compacte (fragments entité / attribut / valeur / section, sans phrases) permet-elle au modèle 3B de retrouver le code du sceau de la maison ET de citer la section 2, à coût d'entrée réduit ?
4: - **Mesure prévue** : taux de réponse exacte (code cible dans la sortie), citation juste (section 2), code inventé, refus, jetons d'entrée moyens, pour 6 bras sur les 30 documents (`--mesure` GPU, JSON strict `reports/r21-entites.json`).
5: - **Dispositif** : Qwen2.5-3B-Instruct local (même snapshot que `r21_gist.py`), `CUDA_VISIBLE_DEVICES=1`, bf16, greedy (0 °C), 64 jetons de sortie, `max_entree=6144`, 30 documents, 12 sections, graine 20261203, corpus `data/corpus_fr_litterature.txt` ; bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book
… [3012 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\nfor c in d['dispositif']['conditions']:\n    det=d['details'][c]\n    print('==',c,'n=',len(det))\n    bad=[r for r in det if not r['correct'] or not r['citation_juste'] or r['refus'] or r['code_invente']]\n    i … [690 caractères tronqués]`

  ```
== table n= 30
  sortie_chars_moy 18 entree min/max 226 229
== table_plus_derniere n= 30
  doc08 corr False cit 2 True inv False ref False sortie= '(section 2)'
  doc10 corr False cit 2 True inv False ref False sortie= 'section 2 (section N)'
  doc17 corr False cit 2 True inv False ref False sortie= 'section 2 (section N)'
  sortie_chars_moy 26.8 entree min/max 445 820
== gist n= 30
  doc19 corr False cit 2 True inv False ref False sortie= '(section 2)'
  doc27 corr False cit 12 False inv False ref True sortie= 'inconnu (section 12)'
  doc28 corr True cit 12 False inv False ref False sortie= 'Le code du sceau de la maison est LG-360 (section 12).'
  doc29 corr True cit 12 False inv False ref False sortie= 'Le code du sceau de la maison est MA-823 (section 12).'
  sortie_chars_moy 49.8 entree min/max 375 871
== full2 n= 30
  ex doc00 'LF-233 (section 3)' cit 3 inv True codes ['LF-233']
  ex doc01 'SA-503 (section 3)' cit 3 inv True codes ['SA-503']
  sortie_chars_moy 23.8 entree min/max 3724 6144
== closed_book n= 30
  ex doc00 '(inconnu) (section 4)' cit 4 inv False codes []
  ex doc01 '(inconnu) (section 4)' cit 4 inv False codes []
  sortie_chars_moy 21 entree min/max 100 100
== 
… [190 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\nt=d['details']['table']\nprint('table failed:', [(r['id'],r['citation'],r['sortie'][:70]) for r in t if not r['correct'] or not r['citation_juste']])\nprint('types sortie table:', {k:type(v).__name__ for k,v in t … [515 caractères tronqués]`

  ```
table failed: []
types sortie table: {'correct': 'bool', 'citation': 'int', 'citation_juste': 'bool', 'code_invente': 'bool', 'refus': 'bool', 'codes_vus': 'list', 'id': 'str', 'entree_jetons': 'int', 'sortie': 'str'}
ratios table/full2 0.047
ratios gist/full2 0.1217
diff jetons table vs gist 360.3
?? reports/r21-entites.json
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-entites.json'))\nfor c in ('full2','gist','table_plus_derniere','wrong_table'):\n    det=d['details'][c]\n    print(c,'at_cap', sum(r['entree_jetons']>=6144 for r in det), 'max', max(r['entree_jetons'] for r in det))\nprint('wron … [433 caractères tronqués]`

  ```
full2 at_cap 3 max 6144
gist at_cap 0 max 871
table_plus_derniere at_cap 0 max 820
wrong_table at_cap 0 max 229
wrong_table citations justes 0
gist refus 1 invente 0
table_plus_derniere wrong outputs: [('doc08', '(section 2)', False), ('doc10', 'section 2 (section N)', False), ('doc17', 'section 2 (section N)', False)]
  ```

- **bash** `{"command": "python3 -c \"\nimport json, collections\nd=json.load(open('reports/r21-entites.json'))\nfor c in ('wrong_table','closed_book'):\n    print(c, collections.Counter(r['citation'] for r in d['details'][c]))\n\"", "description": "Check citation distribution for negative controls"}`

  ```
wrong_table Counter({2: 30})
closed_book Counter({4: 30})
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche complétée avec le verdict mesuré

- **write** `{"file_path": "reports/rapport-r21-table-entites.md", "content": "# R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)\n\n- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; c … [9810 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-table-entites.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "wc -l reports/rapport-r21-table-entites.md; sed -n '1,12p' reports/rapport-r21-table-entites.md; echo '--- status ---'; git status --short", "description": "Verify report header, line count, and git status"}`

  ```
76 reports/rapport-r21-table-entites.md
# R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)

- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % / 3,33 % / 587,0 et `full2` 13,33 % / 10 % / 86,67 % / 0 % / 4 823,4 ; ratio d'entrée `table/full2` = **0,047** (4,7 %).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documents, graine 20261203). Le JSON ne contient pas de jetons de sortie : seul `entree_jetons_moyen` est mesuré, la métrique de jetons de sortie est **nommée manquante** (non inventée).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (tous citent 
… [1704 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R21 table d'entités — fiche complétée : reports/rapport-r21-table-entites.md (76 lignes, seul fichier modifié ; aucun commit/git add ; en-cours/roadmap/AGENTS/journal intacts ; prereg work/r21-entites/preregistrement.md référencé sans  … [1658 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 complétée et résultat transmis au parent

1. **Fait** — verdict mesuré ajouté à `reports/rapport-r21-table-entites.md` : bras `table` 100 % correct (30/30), 100 % citation juste, 0 % code inventé, 0 % refus, 226,7 jetons d'entrée ; `gist` 93,33 %/90 %/0 %/3,33 %/587,0 ; `full2` 13,33 %/10 %/86,67 %/0 %/4 823,4 ; ratio `table/full2` = 0,047.
2. **Fichiers** — modifié : `reports/rapport-r21-table-entites.md` uniquement (76 lignes) ; référencés : `reports/r21-entites.json`, `work/r21-entites/preregistrement.md` (non modifié).
3. **Mesure** — commande enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` ; vérification CPU ciblée : 6 bras × 30 doc, totaux conformes au `resume`, `full2` 3/30 au plafond 6144, jetons de sortie nommés manquants dans le JSON.
4. **Contrôle négatif** — `closed_book` : 0/30 correct, 100 % refus (citation section 4) ; `wrong_table` : 0/30 correct, 100 % codes inventés (codes de l'autre document), 0 refus, 30/30 citent section 2 ; `citation_juste=0/30` par convention de section attendue 0.
5. **Ce qui pourrait le rendre faux** — documents synthétiques, table extractive oracle, n=30 / 1 modèle / 1 graine / 1 question, codes saillants appariables en surface, `full2` tronqué 3/30 à 6144, format/consigne fragile (`table_plus_derniere` 3 échecs sans code), citation `wrong_table` notée section 0.
6. **Limites** — non testé : autres modèles/tailles/graines, autre corpus/question/position du fait, table bruitée ou non oracle, jetons de sortie, significativité statistique (n=30), quasi-appariements analysés par document.
7. **Prochaine action** — reporter le résultat dans l'état (ligne R2.1/`en-cours`) et le récit daté lors de la clôture par l'agent principal ; suite n° 3 (concurrents éloignés) ou test de robustesse de la table.
8. **Diff d'état** — « R2.1 suite n° 2 : table d'entités 30/30 correct (100 % citation juste, 226,7 j) vs gist 93,3 %/587 j, full2 13,3 %/4 823,4 j ; contrôles closed_book 100 % refus, wrong_table 100 % codes inventés ; fiche reports/rapport-r21-table-entites.md complétée. »
9. **Commit** — aucun (pas de `git add`, aucun autre fichier modifié).
10. **Blocage** — aucun.

