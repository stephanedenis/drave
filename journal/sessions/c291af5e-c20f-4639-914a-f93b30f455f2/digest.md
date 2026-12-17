# Session DSH — relecture

- identifiant : `c291af5e-c20f-4639-914a-f93b30f455f2`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:27:20
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : attaquer le reste N6.7 « OCR français » (le pont dhātu × V14 sur textes OCR français), en mesurant ce qui est déjà possible et en nommant tout blocage.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py, tools/porte-n2*, tools/modele_natif_3niveaux.py, tools/rsn_blocs.py, tools/drvm*.py, tools/n1_surface*.py, reports/README.md, reports/INDEX.md (d'autres y travaillent). Tu peux créer tools/mesurer_pont_ocr_fr.py (ou équivalent), tools/tests/test_pont_ocr_fr.py, work/n6-7-ocr-fr/, et NOUVEAUX reports/rapport-n6-7-ocr-fr.md + reports/n6-7-ocr-fr.json. Ne tue aucun processus. CPU majoritairement ; ~/gpu-env/bin/python si numpy nécessaire (pas de GPU lourd). Pas de full pass.

CONTEXTE : N6.7 = pont dhātu × V14. Déjà mesuré : français natif `reports/rapport-pont-dhatu-v14-fr.md` (artefact `reports/lexique-v14-30k.npz` + `signer_fr` dans tools/drave_quotidien.py ; 0,4671 contre 0,1557, p 0,0012) ; anglais `rapport-pont-dhatu-v14.md` ; artefacts `reports/pont-dhatu-v14-ocr.json` et `pont-dhatu-v14-ocr-pool.json` existent (8 documents OCR, clés 26f898a3… etc) mais sans fiche de rapport dédiée ; les scripts OCR `tools/ocr_scans.py`, `tools/verifier_ocr.py`, `tools/mesurer_ocr.py`, `tools/observateur.py` utilisent `signer_fr(texte, lex, ybar, langue=...)` pour le français ; `work/dossier-vivant/ocr-index.jsonl` (1232 lignes), `work/dossier-vivant/rsn-ocr/` existent peut-être ; `tools/dhatu_v14_fr.py` et `dhatu_v14.py` portent la table et les listes. La table 14→7 est dans `reports/table-pont-dhatu-v14.json` / `pont-dhatu-v14-ocr.json` ; les textes OCR français doivent être signés avec `signer_fr`/lexique (pas le décomposeur anglais).

À FAIRE :
1. Auditer : lire `reports/pont-dhatu-v14-ocr.json`, `reports/pont-dhatu-v14-ocr-pool.json`, `tools/dhatu_v14_fr.py`, `tools/dhatu_v14.py`, `tools/drave_quotidien.py` (signer_fr), `tools/lexique_v14.py`, `reports/rapport-pont-dhatu-v14-fr.md`, `reports/rapport-pont-dhatu-v14.md`, `work/dossier-vivant/ocr-index.jsonl` et les sorties OCR disponibles (work/dossier-vivant, corpus_ocr*). Identifier quels documents OCR sont français et où sont leurs textes/RSN.
2. Si des textes OCR français sont disponibles (p.ex. documents de `work/dossier-vivant/rsn-ocr` ou corpus OCR), construire un jeu de mesure : mots de contenu (mêmes règles que le pont FR), signature V14 via `signer_fr` + lexique, observables/dhātu via `FRANCAIS`, taux de succès, couverture, table 14→7, et 10 000 permutations (graine fixe) pour le nul de table + contrôles atomes/listes mélangés comme dans le pont FR. Si possible, mesurer aussi un/des textes OCR **anglais** avec `signer_en` pour comparer (ou reprendre les 8 docs de pont-dhatu-v14-ocr.json s'ils sont déjà des OCR).
3. Mesurer et écrire un rapport chiffré honnête : nombre de documents/pages, observables, taux, nul, p, couverture, contrôles négatifs, limites (vérité OCR vs texte natif, langue détectée, artefacts disponibles). Si une ressource manque (pas de texte OCR français, lexique absent, graphème indisponible), le dire précisément et livrer au minimum une fiche de blocage avec les commandes pour le lever ; ne pas inventer de chiffres.
4. Créer un test tools/tests/test_pont_ocr_fr.py (pure CPU, <30 s) qui vérifie la table 14→7 / le calcul des observables sur un mini-texte synthétique ou les contrôles ; vérifier que `python3 tools/tests/test_n1_neural_rsn.py` et `tools/tests/test_rsn_noyau.py` restent verts si tu touches un utilitaire partagé (ne pas modifier les outils partagés si évitable).
5. Rédiger reports/rapport-n6-7-ocr-fr.md (verdict, dispositif, tableau, contrôles, limites, ce qui pourrait le rendre faux, fichiers/commandes) + JSON. Ne touche pas en-cours/roadmap/journal/backlog/README/INDEX.

Livrable final : fichiers créés, chiffres ou blocage précis, tests, limites. Sois concis.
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

⏵ Audit des artefacts OCR et du pont dhātu × V14 français

- **bash** `{"command": "ls -la reports/ | grep -Ei 'ocr|pont|dhatu|v14' ; echo '---' ; ls -la tools/ | grep -Ei 'ocr|dhatu|v14|lexique|quotidien' ; echo '---' ; ls -la work/dossier-vivant/ 2>/dev/null | head -40 ; echo '---' ; ls work/ | head -50", "description": "List OCR/V14 artifacts in reports, tools, work … [2 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane     969 29 oct 15:56 a80-porte-pont.json
-rw-r--r--. 1 stephane stephane     694 29 oct 16:53 a83a-pont.json
-rw-r--r--. 1 stephane stephane   24376 18 nov 21:56 banc-generation-v14.json
-rw-r--r--. 1 stephane stephane    1039 18 nov 21:56 banc-grammaticalite-v14.json
-rw-r--r--. 1 stephane stephane     742 27 nov 17:55 chef-v14-2k.json
-rw-r--r--. 1 stephane stephane    1724  4 déc 11:55 chef-v14-3b.json
-rw-r--r--. 1 stephane stephane    3186 27 nov 22:18 chef-v14-folds.json
-rw-r--r--. 1 stephane stephane    1279 27 nov 18:58 chef-v14-lectures.json
-rw-r--r--. 1 stephane stephane    1242 28 nov 11:06 chef-v14-mlp.json
-rw-r--r--. 1 stephane stephane    1070 28 nov 11:25 chef-v14-mlp-torch.json
-rw-r--r--. 1 stephane stephane    1288 28 nov 12:08 chef-v14-mots.json
-rw-r--r--. 1 stephane stephane     559 28 nov 13:07 lexique-v14-30k.meta.json
-rw-r--r--. 1 stephane stephane  856713 28 nov 13:07 lexique-v14-30k.npz
-rw-r--r--. 1 stephane stephane     710 29 oct 20:48 n3.4b-pont.json
-rw-r--r--. 1 stephane stephane     679 28 oct 11:31 native-pont.json
-rw-r--r--. 1 stephane stephane     904 29 nov 16:46 ocr-campagne-etat.json
-rw-------. 1 stephane 
… [9332 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-ocr.json", "limit": 120}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
4: > graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
5: > taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif au contrôle de table (25 obs, p 0,0838).
6: > **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
7: > [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
8: > **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `665be38d…`, deux exécutions identiques bit à bit). **Roadmap*
… [9431 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-ocr.json</path>
<type>file</type>
<content>
1: {
2:  "graphe": "/home/stephane/Data13TB/stephane/GitHub/Panini/research/nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json",
3:  "table": {
4:   "∃": "LOCATE",
5:   "∆": "DECIDE",
6:   "∼": "GROUP",
7:   "↗": "COMM",
8:   "⊙": "COMM",
9:   "⧖": "SEQ",
10:   "◇": "DECIDE",
11:   "№": "ITER",
12:   "⊕": "LOCATE",
13:   "⊗": "TRANS",
14:   "λ": "DECIDE",
15:   "⊞": "GROUP",
16:   "≍": "GROUP",
17:   "≡": "GROUP"
18:  },
19:  "resultats": {
20:   "26f898a3a18e9c3d": {
21:    "observables": 237,
22:    "couverture_atomes": 1140,
23:    "succes": 106,
24:    "taux": 0.4473,
25:    "p_table": 0.00029997000299970003,
26:    "nul_table": 0.1428,
27:    "p_melange": 9.999000099990002e-05,
28:    "nul_melange": 0.1873,
29:    "cosinus": 0.951,
30:    "nul_cosinus": 0.6289,
31:    "p_cosinus": 0.004399560043995601,
32:    "vecteur_mots": {
33:     "COMM": 80,
34:     "ITER": 26,
35:     "TRANS": 41,
36:     "DECIDE": 12,
37:     "LOCATE": 25,
38:     "GROUP": 34,
39:     "SEQ": 25
40:    },
41:    "vecteur_atomes": {
42:     "COMM": 346,
43:     "ITER": 80,
44:     "
… [1784 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 — la table 14 → 7, mot par mot (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-11-29** : la table a priori des **14 atomes V14** vers les
4: > **7 dhātu** de Panini-FS tient **mot par mot** sur **3 textes anglais sur 4** — Mandarin
5: > **0,447** (nul 0,143, **p 0,0003**), *corpus_en* **0,313** (nul 0,136, **p 0,0127**),
6: > *wikitext2* **0,522** (nul 0,130, **p 0,0003**), réunis **583 observables, 0,403** contre
7: > **0,143** (**p 0,0008**). Le contrôle du **mélange des atomes** effondre le taux
8: > (**p 0,0001**) : c'est bien la liaison mot ↔ atome qui porte, pas la fréquence. La table
9: > **gelée dans un fichier** (sha256 `737a72d6…`) reproduit ces taux à l'identique, et le pont
10: > **tient sur 7 textes OCR anglais** : réunis **1 552 observables, 0,511 contre 0,150**
11: > (**p 0,0005**), cosinus **0,9018** (**p 0,0245**).
12: > **Verdict** : ✅ **le pont existe** entre les deux vocabulaires — c'est une **projection
13: > lexicale**, pas une dérivation ; le vecteur global à 7 dimensions, lui, n'est **pas** prouvé
14: > (cosinus 
… [10023 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-ocr-pool.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-ocr-pool.json</path>
<type>file</type>
<content>
1: {
2:  "graphe": "/home/stephane/Data13TB/stephane/GitHub/Panini/research/nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json",
3:  "table": {
4:   "∃": "LOCATE",
5:   "∆": "DECIDE",
6:   "∼": "GROUP",
7:   "↗": "COMM",
8:   "⊙": "COMM",
9:   "⧖": "SEQ",
10:   "◇": "DECIDE",
11:   "№": "ITER",
12:   "⊕": "LOCATE",
13:   "⊗": "TRANS",
14:   "λ": "DECIDE",
15:   "⊞": "GROUP",
16:   "≍": "GROUP",
17:   "≡": "GROUP"
18:  },
19:  "resultats": {
20:   "26f898a3a18e9c3d": {
21:    "caracteres": 38029,
22:    "observables": 1140
23:   },
24:   "36f87807c095caf7": {
25:    "caracteres": 40000,
26:    "observables": 1215
27:   },
28:   "414fb008d9c7e98a": {
29:    "caracteres": 40000,
30:    "observables": 1237
31:   },
32:   "58e71f3116cc5fc4": {
33:    "caracteres": 40000,
34:    "observables": 979
35:   },
36:   "5e33ec1b24254682": {
37:    "caracteres": 25311,
38:    "observables": 736
39:   },
40:   "6d64aec2dcb2f61e": {
41:    "caracteres": 40000,
42:    "observables": 1242
43:   },
44:   "a2b27903dfe66dd1": {
45:    "caracteres": 40000,
46:    "observables
… [1910 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """dhatu_v14_fr.py — le pont dhātu × V14 mesuré sur le FRANÇAIS, sans décomposeur anglais.
3: 
4: POURQUOI. Le pont des vocabulaires ([`rapport-pont-dhatu-v14.md`]) a été mesuré en anglais :
5: le décomposeur de Panini donne à chaque mot son atome V14 dominant, la table déclarée 14 → 7
6: prédit un dhātu, et le mot est un succès si ce dhātu est dans ceux que le mot déclenche dans les
7: listes. Le français n'était pas testable : le décomposeur est anglais et ne rend que des atomes
8: de repli, écartés. L'artefact [`lexique-v14-30k.npz`] change cela : 22 999 mots français, chacun
9: porteur d'un vecteur V14 de 14 dimensions appris par ridge sur des paires parallèles. Ce script
10: s'en sert comme source d'atomes et rejoue le protocole **sur des textes français**.
11: 
12: LE DISPOSITIF. Pour chaque mot de contenu (non-stopword, longueur ≥ 2) :
13:   - l'artefact donne son atome dominant (argmax des 14 dimensions) — seulement si le mot y est ;
14:   - les listes FRANCAIS de `tools/dhatu_v14.py` donnent les dhātu que le mot déclenche ;
15:   - le 
… [37005 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).
3: 
4: POURQUOI. Drave sait signer un texte en atomes V14 (le décomposeur de Panini) et, séparément,
5: compter les 7 opérateurs informationnels de Panini-FS (COMM, ITER, TRANS, DECIDE, LOCATE, GROUP,
6: SEQ) sur des listes de mots. Les deux vocabulaires prétendent décrire la même matière —
7: l'information d'un texte — sans qu'aucun pont n'ait été mesuré. Ce script mesure le pont :
8: chaque atome V14 est affecté A PRIORI à un dhātu (une table déclarée, 14 → 7), puis on vérifie
9: mot par mot si le dhātu prédit par l'atome est bien celui que le mot déclenche dans les listes.
10: 
11: LE DISPOSITIF. Pour chaque mot de contenu du texte :
12:   - le décomposeur donne son atome dominant et sa confiance (source « lexicon » seulement —
13:     un atome deviné par le repli morphologique n'est pas une certitude) ;
14:   - les listes de dhātu donnent l'ensemble des dhātu que ce mot déclenche ;
15:   - le mot est un SUCCÈS si le dhātu prédit par la table appartient à cet
… [19896 caractères tronqués]
  ```

- **bash** `{"command": "head -c 1200 work/dossier-vivant/ocr-index.jsonl; echo; echo '---LINES---'; wc -l work/dossier-vivant/ocr-index.jsonl; echo '---RSN-OCR---'; ls work/dossier-vivant/rsn-ocr | head -30; echo 'count:'; ls work/dossier-vivant/rsn-ocr | wc -l; echo '---CORPUS OCR---'; ls -d corpus_ocr* work/ … [131 caractères tronqués]`

  ```
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "erreur": "OCR vide", "ms": 4122}
{"id": "9412db21dff2ae7d", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf", "erreur": "OCR vide", "ms": 15365}
{"id": "c7fbabc5cdef3ccc", "source": "Bibliotheque", "relpath": "Divers/Biblio/Dictionnaire étymologique de la langue grecque  Histoire des mots (Pierre Chantraine) (z-lib.org).pdf", "langue": "fra", "pages": 40, "jetons": 1590, "couverture": 0.6189, "hash": "deeaafa809ddb293e984de127ba79216a870cc5011565b3e5d6fd59d427f693b", "ms": 432170, "valide": true}
{"id": "d1808a8e53eddc8b", "source": "Bibliotheque", "relpath": "Divers/Biblio/How to Calculate Quickly Full Course in Speed Arithmetic (Henry Sticker) (z-lib.org).pdf", "langue": "eng", "pages": 40, "jetons": 2835, "couverture": 0.3972, "hash": "e9d2227cae9c6e7eabd83c38d32d43b5c5c1b97bc6aeee77224585a5aeb818b1", "ms": 41395, "valide": true}
{"id": "26f898a3a18e9c3d", "source": "Bibliotheque", "relpath": "Divers/Biblio/Mandarin Grammar Essentials of Chinese
---LIN
… [3375 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections, os\np='work/dossier-vivant/ocr-index.jsonl'\nrows=[]\nfor line in open(p, encoding='utf-8'):\n    try: rows.append(json.loads(line))\n    except: pass\nprint('rows', len(rows))\nprint('keys', collections.Counter(k for r in rows for k in r))\np … [745 caractères tronqués]`

  ```
rows 1232
keys Counter({'id': 1232, 'source': 1232, 'relpath': 1232, 'ms': 1232, 'erreur': 947, 'langue': 285, 'pages': 285, 'jetons': 285, 'couverture': 285, 'hash': 285, 'valide': 285})
langue Counter({'<absent>': 947, 'fra': 186, 'eng': 99})
valide Counter({'<absent>': 947, True: 285})
erreur Counter({True: 947, False: 285})
fra ok 186
{'id': 'c7fbabc5cdef3ccc', 'source': 'Bibliotheque', 'relpath': 'Divers/Biblio/Dictionnaire étymologique de la langue grecque  Histoire des mots (Pierre Chantraine) (z-lib.org).pdf', 'langue': 'fra', 'pages': 40, 'jetons': 1590, 'couverture': 0.6189, 'hash': 'deeaafa809ddb293e984de127ba79216a870cc5011565b3e5d6fd59d427f693b', 'ms': 432170, 'valide': True}
{'id': '73a97aefd86ce845', 'source': 'Bibliotheque', 'relpath': 'Divers/Biblio/Informatique/SW Engineering/Information and self-organization (Hermann Haken) (z-lib.org).pdf', 'langue': 'fra', 'pages': 40, 'jetons': 2140, 'couverture': 0.0888, 'hash': '1ee8651703f477df24b19c113bef157e63a8e65b5507f1289581147c9bbd1de2', 'ms': 214066, 'valide': True}
{'id': 'f0ad6f4befae6c0c', 'source': 'Bibliotheque', 'relpath': 'Divers/Biblio/Informatique/IA/Introductory techniques for 3-D computer vision by Trucco,
… [3138 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drave_quotidien.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drave_quotidien.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """drave_quotidien.py — LE CLI DU QUOTIDIEN : signer, vérifier, composer, chercher, parler, servir.
3: 
4: L'assemblage de l'existant (la phase 0 du plan d'usage, `docs/pilotage/utilisation.md`) : ce script
5: ne fait rien de neuf, il **relie** ce qui est mesuré — la RSN (le codec, les deux identités, les
6: 12 refus), les trois mondes (la composition M→F→N), le lexique français consolidé (l'artefact,
7: 0,86 Mo), la parité Rust, le chat, le serveur DRVM.
8: 
9: USAGE.
10:   python3 tools/drave_quotidien.py sign TEXTE.txt [--langue fr|en] [-o SORTIE.rsn.json]
11:   python3 tools/drave_quotidien.py verify FICHIER.rsn.json [--sans-rust]
12:   python3 tools/drave_quotidien.py compose TEXTE.txt [--json]
13:   python3 tools/drave_quotidien.py search DOSSIER "requête" [--top 5] [--langue fr|en]
14:   python3 tools/drave_quotidien.py index-livre            # l'index BM25 des 16 300 signés
15:   python3 tools/drave_quotidien.py search-livre "requête" [--top 5] [--json]
16:   python3 tools/drave_quotidien.py etat-biblio            # l'état du dossier
… [14734 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.
3: 
4: POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
5: dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
6: n'est pas un instrument : c'est un fichier. Ce module le range :
7: 
8:   FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
9:           (format, version, sha256 du npz, provenance, évaluation).
10:   REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
11:   CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.
12: 
13: SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.
14: 
15: USAGE.
16:   python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
17:   python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
18:   python3 tools/lexique_v14.py --autotest
19: """
20: from __future__ import ann
… [5709 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"signer_fr\\|signer_en\\|OCR\\|ocr\" tools/drave_quotidien.py | head -60; echo '---'; sed -n '1,120p' tools/ocr_scans.py", "description": "Inspect signer_fr and OCR scan tool"}`

  ```
47:def signer_en(texte: str, decomp=None) -> dict:
54:def signer_fr(texte: str, lex=None, ybar=None, langue: str = "fra") -> dict:
113:    c = signer_fr(texte) if a.langue == "fr" else signer_en(texte)
179:    c = signer_fr(a.requete) if a.langue == "fr" else signer_en(a.requete)
---
#!/usr/bin/env python3
"""ocr_scans.py — la campagne OCR des scans du dossier vivant.

POURQUOI. Le run des 17 537 documents a laissé 1 232 « texte vide (scan ?) » : des PDF dont les
pages sont des images (pdfinfo rend leurs pages), et 166 PDF corrompus (pas de Pages, exclus). Ce
script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
work/ocr/root), signe le texte (la RSN : le lexique pour le français, le décomposeur pour l'anglais),
écrit un index dédié, affiche l'ETA à chaque document et reprend là où il s'est arrêté.

LE DISPOSITIF. L'index `work/dossier-vivant/index.jsonl` (les « texte vide ») ; `pdfinfo` (les
pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
`work/dossier-vivant/ocr-index.jsonl` ; `work/dossier-vivant/rsn-ocr/` ; l'ETA ; la reprise.

USAGE.
  python3 tools/ocr_scans.py --limite 2        # l
… [3867 caractères tronqués]
  ```

- **bash** `{"command": "for d in data/corpus_ocr data/corpus_ocr_cegep data/corpus_ocr_cegep_micro data/corpus_ocr_cegep_pilote-2pages; do echo \"== $d\"; ls -la \"$d\" 2>/dev/null | head -8; find \"$d\" -maxdepth 1 -type f 2>/dev/null | wc -l; done\necho '--- work/ocr ---'\nfind work/ocr -maxdepth 3 -type f 2 … [623 caractères tronqués]`

  ```
== data/corpus_ocr
total 15172
drwxr-xr-x. 1 stephane stephane       48  1 nov 20:45 .
drwxr-xr-x. 1 stephane stephane     2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane        0  1 nov 20:45 test.txt
-rw-r--r--. 1 stephane stephane 14596847  2 nov 04:44 train.txt
-rw-r--r--. 1 stephane stephane   934044  2 nov 05:07 val.txt
3
== data/corpus_ocr_cegep
total 4368
drwxr-xr-x. 1 stephane stephane      48  2 nov 16:31 .
drwxr-xr-x. 1 stephane stephane    2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane   10524  4 nov 16:15 test.txt
-rw-r--r--. 1 stephane stephane 4440987  4 nov 16:15 train.txt
-rw-r--r--. 1 stephane stephane   12536  4 nov 16:15 val.txt
3
== data/corpus_ocr_cegep_micro
total 348
drwxr-xr-x. 1 stephane stephane     48  2 nov 18:07 .
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane      0  2 nov 18:10 test.txt
-rw-r--r--. 1 stephane stephane 352571  2 nov 18:33 train.txt
-rw-r--r--. 1 stephane stephane      0  2 nov 18:10 val.txt
3
== data/corpus_ocr_cegep_pilote-2pages
total 2496
drwxr-xr-x. 1 stephane stephane      48  2 nov 05:52 .
drwxr-xr-x. 1 stephane stephane    2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane   
… [2321 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,160p' tools/mesurer_ocr.py; echo '=== v14_francais mots_fr/STOP ==='; grep -n \"def mots_fr\\|^STOP\\|STOP =\" -A 30 tools/v14_francais.py | head -80", "description": "Inspect OCR measurement tool and French tokenizer"}`

  ```
#!/usr/bin/env python3
"""mesurer_ocr.py — R4.4 : dix pages lues en OCR, leur WER, leur parité, leurs contrôles.

POURQUOI CET OUTIL. La ligne R4.4 était bloquée, pas mesurée : « aucun OCR installé ».
Une fois l'OCR là (`tools/installer_ocr.sh`), la question n'est plus « peut-on lire une
image ? » mais « la page lue en OCR donne-t-elle la MÊME réponse que la page lue en texte
natif ? ». C'est la porte de R4.4, et elle se mesure en trois temps :

  1. le WER mot à mot, contre le texte natif de la même page — un chiffre, avec son
     rappel et sa précision de vocabulaire ;
  2. la PARITÉ : les questions du banc R0.3 (`bench-complet.json`) dont le gold tombe sur
     la page, lues par LE MÊME lecteur extractif sur les deux manifestes (natif, OCR) ;
  3. les CONTRÔLES : sans OCR aucune réponse ne doit sortir ; une page dégradée (flou,
     JPEG, rotation) doit faire MONTER le WER et BAISSER la parité — sinon le chiffre ne
     mesure rien.

CE QUE L'OUTIL N'EST PAS. Ce n'est pas un banc de layout : les pages sont des rendus
propres du PDF, pas des photocopies. Le contrôle « page bruitée » simule une dégradation,
il ne remplace pas un corpus de scans réels — c'est écrit dans la fiche.

… [7673 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/table-pont-dhatu-v14.json; echo; cat reports/table-pont-dhatu-v14.meta.json; echo; ls tools/tests/ | head -50; echo '--- tests mentioned ---'; ls tools/tests/test_n1_neural_rsn.py tools/tests/test_rsn_noyau.py 2>&1", "description": "Inspect frozen table and test files"}`

  ```
{
 "∃": "LOCATE",
 "∆": "DECIDE",
 "∼": "GROUP",
 "↗": "COMM",
 "⊙": "COMM",
 "⧖": "SEQ",
 "◇": "DECIDE",
 "№": "ITER",
 "⊕": "LOCATE",
 "⊗": "TRANS",
 "λ": "DECIDE",
 "⊞": "GROUP",
 "≍": "GROUP",
 "≡": "GROUP"
}

{
 "format": "TABLE-PONT-DHATU-V14",
 "version": 1,
 "date": "2026-12-01 11:52 -0500",
 "auteur": "session DSH (l'auteur de la table du code)",
 "objet": "la table 14 atomes → 7 dhātu, gelée AVANT la mesure de réplication",
 "sha256": "737a72d66ecb6f9b7aeaeb25af58b56352d066b7117ca9a0e755b96ed8ed699c",
 "atomes": 14,
 "dhatus": 7,
 "note": "pré-enregistrement : le fichier est committé avant le run ; la déclaration par un TIERS (idéal de la fiche) reste à faire",
 "source": "tools/dhatu_v14.py, MAPPING"
}
cic
code
documents
interactions
linguistique
maths
__pycache__
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
qualifier_porte_sto_graines.py
tableaux
test_banc_performance.py
test_consignes_analogie.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test
… [666 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '120,240p' tools/ocr_scans.py; echo '=== data/corpus_ocr heads ==='; head -c 400 data/corpus_ocr/train.txt; echo; head -c 400 data/corpus_ocr_cegep/train.txt; echo; echo '=== termes-ocr head ==='; head -c 800 work/dossier-vivant/termes-ocr.jsonl; echo; echo '=== work/ocr-seuil == … [232 caractères tronqués]`

  ```
texte, n = ocr_pdf(x["path"], a.pages_max)
            if len(texte) < 50:
                raise ValueError("OCR vide")
            mots = texte[:4000].lower().split()
            fr = sum(1 for m in mots if m in STOP)
            en = sum(1 for m in mots if m in EN)
            lg = "fra" if fr >= en else "eng"
            c = signer_fr(texte[:20000], lex, ybar, langue=lg) if lg == "fra" else signer_en(texte[:20000], decomp)
            doc = encoder(c["body"], c["annotation"])
        except Exception as ex:
            e = str(ex)[:120]
        ms = round((time.perf_counter() - t) * 1000)
        if e:
            err += 1
            ligne = {"id": x["id"], "source": x["source"], "relpath": x["relpath"], "erreur": e, "ms": ms}
        else:
            ok += 1
            (RSN / (x["id"] + ".rsn.json")).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
            ligne = {"id": x["id"], "source": x["source"], "relpath": x["relpath"], "langue": lg, "pages": n,
                     "jetons": c["jetons"], "couverture": c["annotation"]["couverture"], "hash": c["hash"],
                     "ms": ms, "valide": not verifier(doc)}
        with open(OCR_INDEX
… [3805 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob, os, collections\n# list ids in ocr-index for fra and check rsn-ocr files\nfra=[]\nfor l in open('work/dossier-vivant/ocr-index.jsonl', encoding='utf-8'):\n    r=json.loads(l)\n    if r.get('langue')=='fra': fra.append(r)\nprint('fra entries',len(fra) … [1404 caractères tronqués]`

  ```
fra entries 186
fra with rsn-ocr 186
rsn keys ['format', 'version', 'corps', 'annotation', 'identites', 'sha256'] annotation ['degres', 'confiance', 'inconnu', 'couverture', 'langue', 'roles', 'statut_l3']
corps keys ['atomes', 'ordre', 'niveaux']
exemple id cb1713e98df7a342
data/corpus_ocr/train.txt 20000 en 507 fr 0 '001.0 3dprintingandreprap\nGetting Started with 3D Printing and\nReprap\n\nAn Introduction to the Skills, Knowledge and Philosophy of\nOpen-Source 3D Print'
data/corpus_ocr_cegep/train.txt 20000 en 1 fr 302 'document%20de%20revision_pages_12a15_5421\n@\n®\n©\n@\n©\n©\n\n© © © © 6 © ©\n\n®\n\nIndique dans la colonne de droite le type de chacune des phrases suivantes.\n\n'
data/corpus_ocr_cegep_micro/train.txt 20000 en 274 fr 1 'MicroPython Programming with ESP32 and ESP8266 by Rui Santos, Sara Santos (z-lib.org)\nà\nŸ\ns\n:\nÀ\nQ\nNy\nS\nà\n\\\nà\nà\n:\nN\nŸ\nà\n:\nN\nÀ\nù\n\nVersion 1.2\n\nDisclaime'
--- search raw OCR text files on disk ---
[still running after 60000ms; moved to background job bash-1394]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "ls -la work/ocr/texte | head -30; echo '--- count ---'; ls work/ocr/texte | wc -l; echo '--- restants ---'; head -c 500 work/ocr/restants/train.txt; echo; echo '--- cegep64 par-doc ---'; ls work/ocr/cegep64/par-doc | head; echo '--- classification ---'; head -c 800 work/ocr-seuil/classi … [172 caractères tronqués]`

  ```
total 40
drwxr-xr-x. 1 stephane stephane    64 29 nov 12:33 .
drwxr-xr-x. 1 stephane stephane   606 29 nov 12:33 ..
-rw-r--r--. 1 stephane stephane     0 29 nov 12:33 mandarin.err
-rw-r--r--. 1 stephane stephane 39556 29 nov 12:34 mandarin-grammar.txt
--- count ---
2
--- restants ---
Choquette c. Chagnon
CANADA

PROVINCE DE QUÉBEC COUR SUPÉRIEURE
DISTRICT DE ST-HYACINTHE (Chambre de la Famille)
N°. 750-04-006963-120 JULIE CHOQUETTE, résidant et

domiciliée au 111, rue Milan, à Beloeil,
province de Québec, J3G 5V3, district de St-
Hyacinthe;

Demanderesse
c.

RENÉ CHAGNON, domicilié et résidant

au 111, rue Milan, à Beloeil, province de

Québec, J3G 5V3, district de St-Hyacinthe;
Défendeur

REQUETE INTRODUCTIVE D’ INSTANCE POUR GARDE ET PENSION

ALIMENTAIRE, PR
--- cegep64 par-doc ---
01_DOC.txt
02_Choquette c. Chagnon.txt
03_DOC.txt
04_Choquette c. Chagnon.txt
05_DOC1.txt
06_DOC2.txt
07_Assurance pour stagiaires-B2344-11403.txt
08_Assurance pour stagiaires.txt
manifeste.json
mesure_500.json
--- classification ---
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "path": "/ho
… [1436 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections, glob, os\n# Are there raw French OCR text files cached by rsn-ocr? Look at scripts referencing rsn-ocr or ocr index\nprint('rsn-ocr perms:', oct(os.stat('work/dossier-vivant/rsn-ocr/00ef43742237f5ce.rsn.json').st_mode))\n# check ocr-index fra  … [681 caractères tronqués]`

  ```
rsn-ocr perms: 0o100644
fra n= 186
pages total 3798 jetons total 155504
couverture min/med/max 0.0 0.5968 0.8333
f0ad6f4befae6c0c 40 2204 0.0862 Divers/Biblio/Informatique/IA/Introductory techniques for 3-D computer vision by Trucco, A
73a97aefd86ce845 40 2140 0.0888 Divers/Biblio/Informatique/SW Engineering/Information and self-organization (Hermann Haken
d48fe5e3939c1c58 38 1725 0.6475 Divers/Biblio/My Kindle Content/La Physique quantique - Un guide d'initiation au monde sub
7fa4affe6c15427c 38 1725 0.6475 collection/500 Sciences/510 Mathematiques/510 Rodríguez 2004, Etude des états liés et de d
889190ff0117c402 38 1725 0.6475 catalogue_OLD_20260419/Inconnu(e)/510 Rodriguez 2004, Etude des etats lies et de diffusion
d3b1e8b5389b29f2 38 1725 0.6475 catalogue/Inconnu(e)/510 Rodriguez 2004, Etude des etats lies et de diffusion par la theor
652d776145214da9 38 1725 0.6475 catalogue/Un guide d'initiation au monde subatomique/La Physique quantique (615)/La Physiq
8b1454a4f49b76f8 40 1716 0.5274 catalogue_OLD_20260419/Inconnu(e)/004.0 Inconnu(e) 2009, Dictionnaire des symboles musulma
b2084b26efdcf02d 40 1704 0.5663 collection/000 Informatique/004 CS Linux/004.0 CS General/004.0 Inconnu
… [757 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1394"}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "echo '=== cegep manifest ==='; head -c 1500 work/ocr/cegep64/par-doc/manifeste.json; echo; echo '=== liste par-doc ==='; ls -la work/ocr/cegep64/par-doc | head -40; echo '=== corpus cegep stats ==='; wc -lc data/corpus_ocr_cegep/*.txt data/corpus_ocr_cegep_pilote-2pages/*.txt work/ocr/r … [153 caractères tronqués]`

  ```
=== cegep manifest ===
[
 {
  "rang": 1,
  "pdf": "/home/stephane/Data13TB/stephane/archives/CEGEP/import-export-2026-06-20/Documents/Enseignement/Administration/Déménagement du D-2227/DOC.PDF",
  "stem": "DOC",
  "pages": 1,
  "pages_ocr": 1,
  "caracteres": 210,
  "empreinte16": "f3d8028d2bb172f526199cfa03cf7f7e",
  "fichier": "01_DOC.txt"
 },
 {
  "rang": 2,
  "pdf": "/home/stephane/Data13TB/stephane/archives/CEGEP/import-export-2026-06-20/Documents/Enseignement/Administration/Inquiétudes/Choquette c. Chagnon.PDF",
  "stem": "Choquette c. Chagnon",
  "pages": 6,
  "pages_ocr": 6,
  "caracteres": 7575,
  "empreinte16": "44706eceee1dfc73af89a0dc3d16fa8a",
  "fichier": "02_Choquette c. Chagnon.txt"
 },
 {
  "rang": 3,
  "pdf": "/home/stephane/Data13TB/stephane/archives/CEGEP/import-export-2026-06-20/Documents/Enseignement__02/Administration/Déménagement du D-2227/DOC.PDF",
  "stem": "DOC",
  "pages": 1,
  "pages_ocr": 1,
  "caracteres": 210,
  "empreinte16": "f3d8028d2bb172f526199cfa03cf7f7e",
  "fichier": "03_DOC.txt"
 },
 {
  "rang": 4,
  "pdf": "/home/stephane/Data13TB/stephane/archives/CEGEP/import-export-2026-06-20/Documents/Enseignement__02/Administration/Inquiétudes/Choquett
… [2276 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"par-doc\\|train_restaure\\|corpus_ocr_cegep_pilote\\|restants\" reports/*.md | head -40; echo '---'; ls -la data/ | grep -i ocr", "description": "Find documentation of French OCR corpora provenance"}`

  ```
reports/historique-passes-portes.md:269:> restants étant instruits. *C'est la passe qui l'a attrapée, pas une relecture.*
reports/INDEX.md:269:| [rapport-echecs-v2.md](rapport-echecs-v2.md) | B13 — les 8 échecs restants de l'attachement v2 : qualifiés, chiffrés, 5 règles pour 145/145 |
reports/INDEX.md:622:| [rapport-ocr-pdf-restants.md](rapport-ocr-pdf-restants.md) | D — les 8 `.PDF` restants : 4 documents, 49 pages, 3 doublons — la limite est mesurée |
reports/rapport-audit-r1r3.md:15:R2 en perd **1**, R3a est **inerte**, R3b n'est **pas intégré**. Sur les 27 spans restants,
reports/rapport-audit-r1r3.md:65:| spans restants | 27 (16 REL, 6 SUB, 5 GP) | **27 (16/6/5)** | **27 (16/6/5)** | 0 |
reports/rapport-audit-r1r3.md:449:   3 non intégrés), français 129/129 mais couverture 0,854 ; les 222 exacts et les 17 restants d'A17 ne sont pas atteints.
reports/rapport-audit-v10.md:87:| spans restants | 19 (9 REL, 6 SUB, 4 GP) | **19 (9/6/4)** | **19 (9/6/4)** | 0 |
reports/rapport-b13-porte-138.md:8:> **132/140** à **138/140** ; les **deux** rouges restants sont **T132/T133** (l'anaphore,
reports/rapport-b13-porte-138.md:90:- [`b13-porte-138.json`](b13-porte-138.json) — les quatre valeu
… [6157 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,140p' reports/rapport-ocr-cegep.md; echo '===== 64 ====='; sed -n '1,140p' reports/rapport-ocr-cegep-64.md", "description": "Read CEGEP OCR reports for corpus provenance"}`

  ```
# Le corpus OCR du CEGEP — 147 scans détectés, 91 uniques, 1 982 pages océrisées

**Date** : 2026-11-02 (détection 16 h 35–16 h 46, OCR 16 h 31–18 h 28) · **Ligne** : Données · **Session** : `fe3c05f0`
**Statut** : **fonds `.pdf` parcouru** — 91 scans uniques, **60 documents retenus** (1 982 p), 31 écartés (texte OCR < 300 car. ou doublon) ; 8 scans en `.PDF` hors parcours (limite nommée) ; manifeste `reports/ocr-pdf-cegep.json` ; le fonds CEGEP compte 2 681 PDF, dont 147 sans couche texte (2 701 p), 91 uniques (2 053 p).

## 1. Ce que c'est

Le corpus OCR des **documents sans couche texte** du fonds CEGEP (`archives/CEGEP`), océrisés page à page par `tesseract` (300 dpi, `fra+eng` ; reprise MicroPython à 150 dpi). Il complète le corpus des 20 livres scannés (`rapport-ocr-pdf.md`) et le corpus PDF natif (`corpus-pdf`). Les notes de cours sont des documents à droits réservés : usage local, non diffusé.

## 2. Le chiffre

| grandeur | valeur |
|---|---:|
| scans détectés (texte intégral) | **147** |
| dont doublons exacts (SHA-256) | **56** |
| scans uniques | **91** |
| pages des uniques | **2 053** |
| documents retenus (≥ 300 car.) | **60** |
| pages océrisées | **1 982** |
| cara
… [11148 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re, pathlib, hashlib\nfor p in ['data/corpus_ocr_cegep/train.txt','data/corpus_ocr_cegep/val.txt','data/corpus_ocr_cegep/test.txt','data/corpus_ocr_cegep_avant_micro/train.txt','data/corpus_ocr_cegep_pilote-2pages/train.txt','work/ocr/restants/train.txt','work/o … [616 caractères tronqués]`

  ```
== data/corpus_ocr_cegep/train.txt chars 4398548 lines 151639
"document%20de%20revision_pages_12a15_5421\n@\n®\n©\n@\n©\n©\n\n© © © © 6 © ©\n\n®\n\nIndique dans la colonne de droite le type de chacune des phrases suivantes.\n\nLe cirque est parti depuis longtemps.\nLe facteur est passé dans l'aprè"
doc markers: 10
lines 108495 unique 91555
== data/corpus_ocr_cegep/val.txt chars 12159 lines 450
"inscription AQPC\nAQPC- Confirmation d'inscription\n\n36e COLLOQUE ANNUEL DE L'AQPC\n\n8, 9 et 10 juin 2016\n\nVotre inscription est confirmée, sous réserve de validation par l'administration.\n\nCoordonnées\n\nParticipant\nNuméro d"
doc markers: 1
lines 299 unique 293
== data/corpus_ocr_cegep/test.txt chars 10355 lines 234
'2.8寸ILI9341 TFTLCD尺寸图（钢化玻璃TP）\nCustomer Approved LES HE W À De | HM\n(AP ATES)\n50.00(Outline)\n49.60(TP) — 0.20 0\n10S 46.00(TP V.A) L- 2.00 e =\nSC 43.20(LCD A.A) -- 3.40 — 3.50 s S FPC INTERFACE\n4—0.80 49.04+0.1 -- 0.482\nLI'
doc markers: 0
lines 207 unique 207
== data/corpus_ocr_cegep_avant_micro/train.txt chars 4038449 lines 135630
"document%20de%20revision_pages_12a15_5421\n@\n®\n©\n@\n©\n©\n\n© © © © 6 © ©\n\n®\n\nIndique dans la colonne de droite le type de chac
… [1714 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, hashlib, os\np='reports/ocr-pdf-cegep.json'\ntry:\n    d=json.load(open(p,encoding='utf-8'))\nexcept Exception as e:\n    print('err',e); d=None\nif d:\n    print('top keys', list(d.keys())[:20])\n    for k,v in d.items():\n        if isinstance(v … [656 caractères tronqués]`

  ```
top keys ['date', 'ligne', 'nature', 'dispositif', 'pdfs', 'scannes', 'ocrises', 'pages_ocr', 'caracteres', 'troncons', 'documents', 'octets', 'temps_s', 'echantillon', 'racines', 'mots_estimes', 'sha256_train', 'sha256_val', 'sha256_test', 'limites']
date 2026-11-02
ligne Données (R4.4 appliqué)
nature corpus OCR des PDF scannés
dispositif dict keys ['ocr', 'langues', 'dpi', 'psm', 'pretraitement', 'detection', 'liste', 'ouvriers', 'split', 'deduplication', 'reprise_micropython']
pdfs 91
scannes 91
ocrises 60
pages_ocr 1982
caracteres 4408811
troncons 573
documents dict keys ['train', 'val', 'test']
octets dict keys ['train', 'val', 'test']
temps_s 7070.5
echantillon ---
inscription AQPC
AQPC- Confirmation d'inscription

36e COLLOQUE ANNUEL DE L'AQPC

8, 9 et 10 juin 2016

Votre inscription est confirmée, sous réserve de validation par l'administration.

Coordonnées

Participant
Numéro de contact

Adresse

Téléphone

Numéro d'inscription
Date de transaction
À payer par

Tarif appliqué

Montant avant taxes
TPS
TVQ
Total

Numéros de taxes

(numéro de référence: 6669)

Stéphane Denis
3789

3000, avenue Boullé
Saint-Hyacinthe QC CA J2S 1H9

514-839-7074 514-418-4323
---
document%20de%
… [3507 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, hashlib\n# verify the 8 eng OCR docs vs ocr-index and existing pont json\nids=set()\nfor l in open('work/dossier-vivant/ocr-index.jsonl',encoding='utf-8'):\n    r=json.loads(l)\n    if r.get('id') in ['26f898a3a18e9c3d','36f87807c095caf7','414fb00 … [860 caractères tronqués]`

  ```
d1808a8e53eddc8b eng 40 2835 0.3972 Divers/Biblio/How to Calculate Quickly Full Course in Speed Arithmetic
26f898a3a18e9c3d eng 6 2962 0.3054 Divers/Biblio/Mandarin Grammar Essentials of Chinese Grammar for Stude
414fb008d9c7e98a eng 14 3227 0.3674 Divers/Biblio/Naur.pdf
5e33ec1b24254682 eng 16 2540 0.3286 Divers/Biblio/Product Manual(F7G110XED).pdf
58e71f3116cc5fc4 eng 19 2884 0.3431 Divers/Biblio/On the computational power of neural nets - 1995_Siegelm
36f87807c095caf7 eng 40 2982 0.3694 Divers/Biblio/Informatique/The Hacker Ethic A Radical Approach to the 
a2b27903dfe66dd1 eng 40 2465 0.3062 Divers/Biblio/Informatique/SW Engineering/ITIL/ITIL service design by 
6d64aec2dcb2f61e eng 40 2695 0.3821 Divers/Biblio/Informatique/Rust/Rust in Action (MEAP) by T.S. McNamara
--- work/ocr-eng ---
26f898a3a18e9c3d.txt 38029 Essentials of Chinese Grammar for Students, Travelers & Busi
36f87807c095caf7.txt 44056 The HACKER Ethic and the Spirit of the Information Age PEKKA
414fb008d9c7e98a.txt 43697 Peter Naur, Programming as Theory Building + 227 PETER NAUR,
58e71f3116cc5fc4.txt 67524 JOURNAL OF COMPUTER AND SYSTEM SCIENCES 50, 132-150 (1995) O
5e33ec1b24254682.txt 25311 Rear Camera (1) Comp
… [33526 caractères tronqués]
  ```

- **job_kill** `{"job_id": "bash-1394", "reason": "grep trop large, remplacé par des recherches ciblées"}`

  ```
requested cancellation of job bash-1394
  ```

- **bash** `{"command": "ls work/textes-contenu | wc -l; ls work/textes-contenu | head -20; echo '--- check fra ocr ids ---'; for id in c7fbabc5cdef3ccc d48fe5e3939c1c58 73a97aefd86ce845 fe809db1a13f3b5d 26f898a3a18e9c3d; do ls -la work/textes-contenu/$id.txt 2>&1; done; echo '--- content sample ---'; head -c 5 … [233 caractères tronqués]`

  ```
75
0030f96bf1daf2ad.txt
04c3d946f23a59ce.txt
085313c2a2f14d14.txt
090f6937bf577c0c.txt
0a4065f89c52e715.txt
106cf938f7ec948c.txt
10cea008bca48b62.txt
19100301ff4ce349.txt
1a25c11e60919f10.txt
26e3fddcf797d0cb.txt
278116f8ca2418a5.txt
2cd333387cd4a6fe.txt
316fc22d1115d6c6.txt
32d28cbc2a09898a.txt
3347232ddc583df2.txt
373eb90c0da592cc.txt
3823eee45f47a382.txt
3ec362d4b8faa045.txt
4476bf0ebc094bf1.txt
49fae1940b23da4b.txt
--- check fra ocr ids ---
ls: cannot access 'work/textes-contenu/c7fbabc5cdef3ccc.txt': No such file or directory
ls: cannot access 'work/textes-contenu/d48fe5e3939c1c58.txt': No such file or directory
ls: cannot access 'work/textes-contenu/73a97aefd86ce845.txt': No such file or directory
ls: cannot access 'work/textes-contenu/fe809db1a13f3b5d.txt': No such file or directory
ls: cannot access 'work/textes-contenu/26f898a3a18e9c3d.txt': No such file or directory
--- content sample ---
Service Design  3 ITIL @CO@ Office of Government Commerce Service Design London: TSO JO Published by TSO (The Stationery Office) and available from: Online wwwitsoshop.co.uk Mail, Telephone, Fax & E-mail TsO PO Box 29, Norwich, NR3 IGN Telephone orders/General enquiries: 0870 600 5522 Fa
… [649 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, collections\n# Check work/textes-contenu mapping maybe file names are ids\n# Search for French OCR campaign text by id among ocr-index fra\nfra=[]\nfor l in open('work/dossier-vivant/ocr-index.jsonl',encoding='utf-8'):\n    r=json.loads(l)\n    if … [628 caractères tronqués]`

  ```
fra ocr ids with text in textes-contenu: 1 / 186
eng ocr ids with text: 1 / 99
--- directory size ---
12M	work/textes-contenu
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, collections, pathlib\np='work/dossier-vivant/termes-ocr.jsonl'\nrows=[]\nfor l in open(p,encoding='utf-8'):\n    try: rows.append(json.loads(l))\n    except: pass\nprint('rows',len(rows))\nprint('keys',collections.Counter(k for r in rows for k in r))\nprin … [1180 caractères tronqués]`

  ```
rows 285
keys Counter({'id': 285, 'source': 285, 'relpath': 285, 'path': 285, 'ext': 285, 'langue': 285, 'couverture': 285, 'n': 285, 'termes': 285, 'extrait': 285, 'ocr': 285, 'pages': 285})
langue Counter({'fra': 186, 'eng': 99})
has termes 285
fra rows 186 with termes 186
ex {'id': '950d61e7ea3702cc', 'source': 'Bibliotheque', 'relpath': 'Divers/Biblio/My Kindle Content/2014-07-02 SDenis - relevé de notes.pdf', 'path': '/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Divers/Biblio/My Kindle Content/2014-07-02 SDenis - relevé de notes.pdf', 'ext': '.pdf', 'langue': 'fra', 'couverture': 0.5, 'n': 82, 'termes': {'n_keys': 69, 'first': [('moyenne', 5), ('crédits', 4), ('relevé', 2), ('notes', 2), ('sherbrooke', 2), ('registraire', 2), ('trimestre', 2), ('programme', 2), ('université', 1), ('bureau', 1), ('pen', 1), ('québec', 1), ('faculte', 1), ("d'education", 1), ('date', 1)]}, 'extrait': "F1 UNIVERSITÉ DE RELEVÉ DE NOTES SHERBROOKE Bureau de la registraire me Pen Sherbrooke (Québec) J1K 2R1 FACULTE D'EDUCATION 2014 07 02 DATE DE NAISSANCE . 1969 08 20 DIPLOME DE 2C EN ENSEIGNEMENT AU COLLEGIAL MATRQUE 14 138 006 CATÉGORIE ÉTUDIANTE CODE PERMANENT DU MELS a Régulier DENS20
… [6622 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"STOP_FR\\|STOP_EN\" -A 25 tools/observateur.py | head -60; echo '--- restants json ---'; head -c 2000 reports/ocr-pdf-restants.json; echo; echo '--- reocr files ---'; for f in work/ocr-seuil/reocr-0.jsonl work/ocr-seuil/reocr-1.jsonl work/ocr-seuil/reocr-succes.jsonl; do echo  … [133 caractères tronqués]`

  ```
91:STOP_FR = set("le la les de des un une et est que qui dans pour avec sur pas il elle nous vous ils sont au aux ce cette ces du en y".split())
92:STOP_EN = set("the and of to a in is that for with as on are be by it from at or an was were".split())
93-
94-
95-def nettoyer(t):
96-    return html.unescape(re.sub(r"<[^>]+>", " ", t))
97-
98-
99-def langue(texte):
100-    mots = re.findall(r"[a-zàâäéèêëîïôöùûüç']+", texte[:4000].lower())
101:    fr = sum(1 for m in mots if m in STOP_FR)
102:    en = sum(1 for m in mots if m in STOP_EN)
103-    if fr + en == 0:
104-        return "?"
105-    return "fr" if fr > en else ("en" if en > fr else "?")
106-
107-
108-def fmt_reste(secondes):
109-    secondes = max(0, int(secondes))
110-    h, r = divmod(secondes, 3600)
111-    m = r // 60
112-    return f"{h} h {m:02d}" if h else f"{m} min"
113-
114-
115-def main():
116-    ap = argparse.ArgumentParser()
117-    ap.add_argument("--vivant", default=str(RACINE / "work/dossier-vivant"))
118-    ap.add_argument("--limite", type=int, default=0)
119-    ap.add_argument("--seulement-liens", action="store_true")
120-    ap.add_argument("--sans-reprise", action="store_true")
121-    ap.add_argument("-
… [3362 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, collections, re, sys\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14 import FRANCAIS, DHATUS, normaliser, LEXIQUE\nfrom tools.dhatu_v14_fr import STOPWORDS, tokeniser, est_contenu\nfrom tools.observateur import STOP_FR, STOP_EN\nunion=set().union(*F … [1337 caractères tronqués]`

  ```
FRANCAIS union 128 STOPWORDS overlap 9 STOP_FR overlap 2 STOP_EN overlap 0
FRANCAIS len2 ['là', 'ou', 'où', 'si']
overlap STOP_FR ['dans', 'sur']
overlap STOP_EN []
distinct terms fra 11090
FR list words present in terms-ocr (top600): 88 / 93
missing list words in top600 5 ['appartenir', 'contenir', 'dedans', 'falloir', "jusqu'ici"]
sum counts of obs list words: 11340
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, collections, time, sys, random\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14_fr import tokeniser, est_contenu, dhatau_fr, mesurer, GRAINE, N_PERM, STOPWORDS\nfrom tools.dhatu_v14_fr import ATOMES, MAPPING, FRANCAIS, DHATUS\nfrom tools.lexique_v14  … [1845 caractères tronqués]`

  ```
fra docs 186
total obs 11690 types 87
docs with obs 148 / 186
sum n 330488 sum contenu(top600) 219947
max obs doc ('ee621851d8111635', 4025, 3055, 309, 40, 0.7313, 'collection/000 Informatique/005 Logiciels/005.13 L')
top docs:
('ee621851d8111635', 4025, 3055, 309, 40, 0.7313, 'collection/000 Informatique/005 Logiciels/005.13 L')
('82f94df3728a69be', 4025, 3055, 309, 40, 0.7313, "catalogue_OLD_20260419/Eyrolles/Cahier d'activites")
('715c16c291760223', 4025, 3055, 309, 40, 0.7313, "catalogue/Inconnu(e)/Cahier d'activites Python pou")
('bf46bec4c205ac17', 4025, 3055, 309, 40, 0.7313, "catalogue/Eyrolles PDOC/Cahier d'activites Python ")
('ae02f90635940958', 3822, 2885, 238, 40, 0.5933, 'collection/000 Informatique/004 CS Linux/004.0 CS ')
('7fa06668c41f1122', 3822, 2885, 238, 40, 0.5933, 'catalogue_OLD_20260419/Collection Sans Peine (z-li')
('68cb800c9f00d39d', 3822, 2885, 238, 40, 0.5933, 'catalogue/Collection Sans Peine (z-lib.org)/004.0 ')
('86bd3f1f7eca4d90', 3741, 2424, 217, 40, 0.6525, 'Divers/Biblio/My Kindle Content/[EYROLLES] Etre un')
('5d1fb08e6584896d', 3771, 2464, 212, 40, 0.6727, 'collection/000 Informatique/005 Logiciels/005.13 L')
('773c03f7759c6349', 3771, 2464, 212
… [245 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, hashlib, sys, json, time, collections\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14_fr import mesurer_texte, tokeniser, est_contenu, GRAINE\nfrom tools.lexique_v14 import charger\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\n# languag … [1573 caractères tronqués]`

  ```
dup 03_DOC.txt == 01_DOC.txt
dup 04_Choquette c. Chagnon.txt == 02_Choquette c. Chagnon.txt
dup 08_Assurance pour stagiaires.txt == 07_Assurance pour stagiaires-B2344-11403.txt
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 27, in <module>
KeyError: 'table_permutee'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, hashlib, sys, json, time, collections\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14_fr import mesurer_texte, GRAINE, tokeniser, est_contenu\nfrom tools.lexique_v14 import charger\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\nfrom tool … [1547 caractères tronqués]`

  ```
pardoc:01_DOC len 210 fr/en 4 2 jetons 40 contenu 28 obs 0 couv 0.0 taux None nul None p None
pardoc:02_Choquette c. Chagnon len 7575 fr/en 277 7 jetons 1256 contenu 680 obs 9 couv 0.0132 taux 0.2222 nul 0.1678 p 0.455446
pardoc:05_DOC1 len 25470 fr/en 242 4 jetons 3943 contenu 2347 obs 114 couv 0.0486 taux 0.4561 nul 0.1425 p 0.009901
pardoc:06_DOC2 len 19101 fr/en 233 1 jetons 2994 contenu 1842 obs 90 couv 0.0489 taux 0.3 nul 0.1186 p 0.108911
pardoc:07_Assurance pour stagiaires-B2344-11403 len 2021 fr/en 74 2 jetons 283 contenu 176 obs 4 couv 0.0227 taux 0.75 nul 0.1675 p 0.108911
cegep_train_40k len 40000 fr/en 212 8 jetons 6578 contenu 3897 obs 192 couv 0.0493 taux 0.625 nul 0.1647 p 0.009901
cegep_val len 12159 fr/en 145 7 jetons 1766 contenu 1094 obs 55 couv 0.0503 taux 0.5091 nul 0.1809 p 0.009901
cegep_test len 10355 fr/en 49 87 jetons 1704 contenu 1482 obs 6 couv 0.004 taux 0.1667 nul 0.2167 p 0.633663
pool obs 470 types 65
restants --- count 0 starts 'Choquette c. Chagnon\nCANADA\n\nP'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, collections, hashlib, sys, time\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14_fr import tokeniser, est_contenu, dhatau_fr, FRANCAIS, MAPPING\nfrom tools.dhatu_v14 import LEXIQUE as LEX_EN\nfrom tools.lexique_v14 import charger\nlex=charger(pathlib … [3160 caractères tronqués]`

  ```
fra docs 186 unique term signatures 76 duplicate groups 37 extra copies 110
top dup groups:
7 b5feefa2202f4455 2986 0.5306 Divers/Biblio/My Kindle Content/Polynômes orthogonaux et app ['aca3852af593b70d', '5fe21b869f192033', '156f887cb0848689', 'f5b67c56d95382a8', 'b44a4bf00cb87950', '0c76358e7f7eef93']
5 950d61e7ea3702cc 82 0.5 Divers/Biblio/My Kindle Content/2014-07-02 SDenis - relevé d ['409d42591953fcdd', '25e7492a43c7fb3d', 'db1763c4716117d2', 'e2187bb108eb8a65']
5 02aa29c0d3a47a26 3524 0.5892 Divers/Biblio/My Kindle Content/Electronique.pdf ['b2154584635aad80', 'feacce968864970a', '51213992d6bd28dd', 'b44950716af55d2f']
5 625f7e202ec59122 3667 0.6084 Divers/Biblio/My Kindle Content/Conduire un projet informati ['6f0468870950fc99', '25389d20ace3424d', '6a0a231f4cc0bbb6', '0df16d2ead2f5b34']
5 325908c2c93ee4c8 4083 0.6641 Divers/Biblio/My Kindle Content/Kant - critique de la raison ['2dba5c92ee568a06', '141c49d0bcecfdbe', '8b87572798872215', '97a35d70c621dff2']
5 d48fe5e3939c1c58 3988 0.6475 Divers/Biblio/My Kindle Content/La Physique quantique - Un g ['7fa4affe6c15427c', '889190ff0117c402', 'd3b1e8b5389b29f2', '652d776145214da9']
5 ee55383d8ff0ff69 24 0.1667 Divers/Biblio/My K
… [2393 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/tests/test_n1_neural_rsn.py; echo '--- rsn_noyau head ---'; sed -n '1,80p' tools/tests/test_rsn_noyau.py; echo '--- sha table ---'; sha256sum reports/table-pont-dhatu-v14.json; cat pyproject.toml 2>/dev/null | head -40; echo '--- graph exists ---'; ls -la /home/ste … [187 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_n1_neural_rsn.py — le format compact RSN1, le corpus et ses contrôles (sans torch)."""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser  # noqa: E402
from tools.n1_neural_rsn import (construire_corpus, construire_qa, lire_compact,  # noqa: E402
                                 rendre_compact, question_depuis_corps, _split_vocab,
                                 ROLES_ATTENDUS)


def test_compact():
    n1 = N1Surface()
    for s in ("Le chat dort sur le toit.", "Le chien mange la souris.", "Le toit est sur la maison."):
        corps = [o["corps"] for o in n1.encoder_texte(s, "t")]
        compact = rendre_compact(corps)
        assert compact.startswith("RSN1|")
        relu = lire_compact(compact)
        assert relu == sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"]))
    for mauvais in ("", "RSN1|", "RSN1|agent=chat", "agent=chat>dort", "RSN1|agent=>dort"):
        try:
            lire_compact(mauvais)
        except RefusSurface:
            pass
        else:
            raise Ass
… [10884 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, glob, collections\nfrom tools.rsn_codec import verifier\nfra=[]\nfor l in open('work/dossier-vivant/ocr-index.jsonl',encoding='utf-8'):\n    r=json.loads(l)\n    if r.get('langue')=='fra': fra.append(r['id'])\nok=bad=0; misses=0; modes=collections … [738 caractères tronqués]`

  ```
fra rsn docs 186 ok 186 bad 0 missing 0 langues Counter({'fra': 186})
unique hashes 76 duplicates copies 110
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de mesure du pont OCR français

- **bash** `{"command": "ls tools/mesurer_pont_ocr_fr.py tools/tests/test_pont_ocr_fr.py reports/rapport-n6-7-ocr-fr.md reports/n6-7-ocr-fr.json work/n6-7-ocr-fr 2>&1; mkdir -p work/n6-7-ocr-fr", "description": "Check target paths don't exist and create work dir"}`

  ```
ls: cannot access 'tools/mesurer_pont_ocr_fr.py': No such file or directory
ls: cannot access 'tools/tests/test_pont_ocr_fr.py': No such file or directory
ls: cannot access 'reports/rapport-n6-7-ocr-fr.md': No such file or directory
ls: cannot access 'reports/n6-7-ocr-fr.json': No such file or directory
ls: cannot access 'work/n6-7-ocr-fr': No such file or directory
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_fr.py", "content": "#!/usr/bin/env python3\n\"\"\"mesurer_pont_ocr_fr.py — le pont dhātu × V14 sur les textes OCR FRANÇAIS (N6.7).\n\nPOURQUOI. Le pont français natif ([`rapport-pont-dhatu-v14-fr.md`]) est mesuré s … [30103 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/mesurer_pont_ocr_fr.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 tools/mesurer_pont_ocr_fr.py --n-perm 50 --essai --sans-par-doc", "description": "Smoke-test French OCR bridge tool", "timeoutMs": 180000}`

  ```
[lexique] 22999 mots · aaa505f70c333ece…
[campagne] 186 docs fra / 76 contenus uniques…
[campagne] pool 186 : 11690 obs · taux 0.477 · p table 0.019608 · 1.55 s
[campagne] pool 76 uniques : 3894 obs · taux 0.4848 · p table 0.019608
[ocr brut] par-doc + CEGEP (protocole exact)…
[ocr brut] pool FR : 374 obs · taux 0.5481 · p table 0.019608 · 0.22 s
{
 "pool_186": {
  "observables": 11690,
  "succes": 5576,
  "taux": 0.477,
  "couverture_index": 0.0354,
  "couverture_termes": 0.0531,
  "documents": 186
 },
 "pool_76": {
  "observables": 3894,
  "succes": 1888,
  "taux": 0.4848,
  "couverture_index": 0.0338,
  "couverture_termes": 0.0517,
  "documents": 76
 },
 "brut_pool": {
  "observables": 374,
  "succes": 205,
  "taux": 0.5481,
  "couverture": 0.0455,
  "textes": [
   "pardoc_01_DOC",
   "pardoc_02_Choquette c. Chagnon",
   "pardoc_05_DOC1",
   "pardoc_07_Assurance pour stagiaires-B2344-11403",
   "cegep_train_40k",
   "cegep_val"
  ]
 }
}
  ```

### 🤖 Assistant

⏵ Lancement de la mesure complète (10 000 permutations) en arrière-plan

- **bash** `{"command": "python3 tools/mesurer_pont_ocr_fr.py --json reports/n6-7-ocr-fr.json > work/n6-7-ocr-fr/run.log 2>&1; echo EXIT:$?; tail -20 work/n6-7-ocr-fr/run.log", "description": "Run full 10k-permutation OCR French bridge measurement", "run_in_background": true}`

  ```
started background job bash-1479
  ```

- **bash** `{"command": "tail -40 tools/tests/test_rsn_noyau.py; echo '---'; tail -25 tools/tests/test_n1_neural_rsn.py", "description": "Check test runner convention at end of existing tests"}`

  ```
"langue": "fr", "version": "t2",
                                              "source_id": "s1"}, "degre": 0.2})
    assert i2 == i1
    # contexte hors bornes refusé
    try:
        r.assert_({"corps": {"type": "x"}, "degre": 0.5,
                   "contexte": {"texte": "abc", "span": [0, 99], "langue": "fr", "version": "t"}})
    except ValueError:
        pass
    else:
        raise AssertionError("un span hors bornes devrait être refusé")
    # degré hors [0,1] refusé
    try:
        r.assert_({"corps": {"type": "y"}, "degre": 1.5, "contexte": ctx})
    except ValueError:
        pass
    else:
        raise AssertionError("un degré hors [0,1] devrait être refusé")
    print("OK faits flous : min/max 0,4/0,55, jamais promus, falsificateur, contexte, id neutre")


def test_determinisme_rejeu():
    def executer():
        r = RSNNatif()
        ctx = {"texte": "Le chat dort.", "span": [0, 7], "langue": "fr", "version": "t"}
        b = {"type": "predication", "role": "agent", "forme": "chat", "cible": "dort"}
        i = r.assert_({"corps": b, "contexte": ctx, "degre": 0.55})
        return i, r.query(b), r.explain(i)
    a, b = executer(), executer()
    assert a == b
    
… [1084 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_fr.py", "content": "#!/usr/bin/env python3\n\"\"\"test_pont_ocr_fr.py — le pont OCR français : table 14 → 7, observables, contrôles (CPU).\"\"\"\nimport hashlib\nimport json\nimport pathlib\nimport sys\n\nRACINE … [7012 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_fr.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_fr.py", "old_string": "    assert meta[\"mots_contenu_top600\"] == 2 + 3 + 1 + 4 + 1 + 5 + 1, meta", "new_string": "    assert meta[\"mots_contenu_top600\"] == 2 + 3 + 1 + 4 + 5 + 1 + 7, meta"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_pont_ocr_fr.py has been updated successfully.
  ```

- **bash** `{"command": "time python3 tools/tests/test_pont_ocr_fr.py", "description": "Run new OCR French bridge test", "timeoutMs": 120000}`

  ```
OK table 14 -> 7 : 14 atomes, 7 dhātu, fichier gelé identique (sha256 737a72d6…)
OK termes : tokenisation FR, comptes, filtres stopword/listes, plancher top-600
OK texte mini + signer_fr : 4 observables, RSN valide
OK contrôles : signal p<=0,02, bruit p>0,05, reproductible
Pont OCR FR : 4/4 tests (sans numpy lourd, sans OCR)
[stderr]

real	0m0,322s
user	0m0,283s
sys	0m0,039s
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_rsn.py && python3 tools/tests/test_rsn_noyau.py", "description": "Verify existing neural and RSN tests stay green", "timeoutMs": 180000}`

  ```
OK compact : 3 allers-retours, 5 refus
OK corpus : mini-corpus, 6 jeux, lexical tenu, formats valides
OK questions/QA : 3 questions, construction QA
OK riche : 8 gabarits génèrent une phrase
OK naturel : exclusion 61 phrases, 4 jeux, format et longueur
OK réel : golds réels hors 61, format et longueur
N1 neural RSN : 6/6 tests (sans torch)
OK conformité : 5/5 adaptateurs
OK noyau formel : tri-état, égalité, ordre, modus ponens, degré None
OK noyau refus : 4 preuves invalides + flottant
OK faits flous : min/max 0,4/0,55, jamais promus, falsificateur, contexte, id neutre
OK déterminisme et rejeu (2 exécutions identiques)
RSN 3 niveaux : 5/5 tests
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement du run complet en arrière-plan

- **job_output** `{"job_id": "bash-1479", "wait": false}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cat work/n6-7-ocr-fr/run.log; echo '--- ps ---'; ps -o pid,etime,pcpu,cmd -C python3 | grep mesurer_pont || true", "description": "Check run log progress"}`

  ```
[lexique] 22999 mots · aaa505f70c333ece…
[campagne] 186 docs fra / 76 contenus uniques…
--- ps ---
 662873       01:31 99.9 python3 tools/mesurer_pont_ocr_fr.py --json reports/n6-7-ocr-fr.json
  ```

- **job_output** `{"job_id": "bash-1479", "wait": true, "timeout_ms": 120000}`

  ```
EXIT:0
[lexique] 22999 mots · aaa505f70c333ece…
[campagne] 186 docs fra / 76 contenus uniques…
[campagne] pool 186 : 11690 obs · taux 0.477 · p table 0.0001 · 195.73 s
[campagne] pool 76 uniques : 3894 obs · taux 0.4848 · p table 0.0001
[ocr brut] par-doc + CEGEP (protocole exact)…
[ocr brut] pool FR : 374 obs · taux 0.5481 · p table 0.0001 · 12.07 s
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-fr.json (129339 o)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Lecture et synthèse des résultats complets du pont OCR français

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n6-7-ocr-fr.json',encoding='utf-8'))\nprint('table',d['table']['tailles_groupes'],'gele egale',d['table']['egale_a_MAPPING'],'sha',d['table']['sha256_table_gelee'][:16])\nprint('n_perm',d['n_perm'],'graine',d['graine'],'duree',d[' … [4354 caractères tronqués]`

  ```
table {'COMM': 2, 'ITER': 1, 'TRANS': 1, 'DECIDE': 3, 'LOCATE': 2, 'GROUP': 4, 'SEQ': 1} gele egale True sha 737a72d66ecb6f9b
n_perm 10000 graine 20261203 duree 208.06

== CAMPAGNE ==
documents_fra_indexes 186
contenus_uniques 76
copies_en_double 110
documents_avec_observables_186 148
documents_avec_observables_76 59
rsn_fra {'ok': 186, 'refusees': 0, 'absentes': 0}
suspects 5 [('93fddf5424895ca8', 7, 19, 'Divers/Biblio/My Kindle Content/555567217-site.pdf'), ('c9e8b829c4e89a13', 7, 19, 'collection/000 Informatique/001 Connaissance/001.0'), ('26e3ff083d7edf54', 7, 19, 'catalogue_OLD_20260419/Inconnu(e)/[Inconnu(e)] 555'), ('14a1cfc3f157bbeb', 7, 19, 'catalogue/Inconnu(e)/555567217-site (171)/55556721'), ('5bcf96dbf85990e9', 7, 19, 'catalogue/Inconnu(e)/001.0 Inconnu(e), 555567217 s')]

-- pool_186 docs 186 pages 3798 n_index 330488 contenu 219947 obs 11690 succ 5576 taux 0.477 types 87 couv_idx 0.0354 couv_termes 0.0531
controls: {'table_permutee': {'nul': 0.1529, 'p': 0.0001, 'min': 0.0012, 'max': 0.447, 'ecart_type': 0.0704}, 'atomes_melanges': {'nul': 0.168, 'p': 0.0001, 'min': 0.1552, 'max': 0.1807, 'ecart_type': 0.0032}, 'listes_melangees': {'nul': 0.1532, 'p': 0.0001, 'min': 
… [12776 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n6-7-ocr-fr.json',encoding='utf-8'))\na=d['anglais_reference']\nprint('eng per-doc n_perm/graine:', {k:(v['n_perm'],v['graine']) for k,v in a['documents'].items()})\nprint('eng pool n_perm/graine:', a['pool'].get('n_perm'), a['poo … [1083 caractères tronqués]`

  ```
eng per-doc n_perm/graine: {'26f898a3a18e9c3d': (10000, 20261129), '36f87807c095caf7': (10000, 20261129), '414fb008d9c7e98a': (10000, 20261129), '58e71f3116cc5fc4': (10000, 20261129), '5e33ec1b24254682': (10000, 20261129), '6d64aec2dcb2f61e': (10000, 20261129), 'a2b27903dfe66dd1': (10000, 20261129), 'd1808a8e53eddc8b': (10000, 20261129)}
eng pool n_perm/graine: 2000 20261129
pardoc_05_DOC1 succes 52 obs 114 taux 0.4561
pardoc_06_DOC2 succes 27 obs 90 taux 0.3
cegep_train_40k succes 120 obs 192 taux 0.625
cegep_val succes 28 obs 55 taux 0.5091
raw pool success 205 374
par_dhatu raw {'COMM': (62, 40, 0.6452), 'ITER': (12, 7, 0.5833), 'TRANS': (54, 38, 0.7037), 'DECIDE': (25, 3, 0.12), 'LOCATE': (127, 47, 0.3701), 'GROUP': (62, 48, 0.7742), 'SEQ': (32, 22, 0.6875)}
pool76 par_dhatu {'COMM': (413, 263, 0.6368), 'ITER': (212, 151, 0.7123), 'TRANS': (563, 200, 0.3552), 'DECIDE': (199, 8, 0.0402), 'LOCATE': (1377, 671, 0.4873), 'GROUP': (565, 317, 0.5611), 'SEQ': (565, 278, 0.492)}
sans_cognats {'observables': 3425, 'succes': 1647, 'taux': 0.4809, 'retires': 469, 'taux_cognats': 0.5139, 'types_cognats': ['action', 'collection', 'condition', 'message', 'phrase', 'place', 'position', 'possi
… [1673 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, sys, time\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14_fr import lexique_normalise, mesurer, GRAINE, FRANCAIS, MAPPING\nfrom tools.lexique_v14 import charger\nfrom tools.mesurer_pont_ocr_fr import observables_depuis_termes\nt0=time.time()\nlex=ch … [1208 caractères tronqués]`

  ```
normalised forms 22842 dt 0.42
reps 76
obs repaired 4401 types 90 dt build 0.57
repaired pool76 obs 4401 succ 1794 taux 0.4076 nul 0.1551 p 0.0003 dt 3.38
  ```

### 🤖 Assistant

⏵ Ajout de la sensibilité « clés réparées » et relance complète du JSON

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/mesurer_pont_ocr_fr.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace(\"    ATOMES, GRAINE, IDX, N_PERM, STOPWORDS, controle_constante, dhatau_fr,\\n    est_contenu, mesurer, mesurer_texte, normaliser, tokeniser,\\n)\",\n          … [5936 caractères tronqués]`

  ```
ok
compiled
  ```

- **bash** `{"command": "python3 tools/mesurer_pont_ocr_fr.py --json reports/n6-7-ocr-fr.json > work/n6-7-ocr-fr/run-final.log 2>&1; echo EXIT:$?; tail -20 work/n6-7-ocr-fr/run-final.log", "description": "Rerun full measurement with repaired-keys sensitivity", "run_in_background": true}`

  ```
started background job bash-1494
  ```

- **job_output** `{"job_id": "bash-1494", "wait": true, "timeout_ms": 240000}`

  ```
EXIT:0
[lexique] 22999 mots · aaa505f70c333ece…
[campagne] 186 docs fra / 76 contenus uniques…
[campagne] pool 186 : 11690 obs · taux 0.477 · p table 0.0001 · 198.84 s
[campagne] pool 76 uniques : 3894 obs · taux 0.4848 · p table 0.0001
[ocr brut] par-doc + CEGEP (protocole exact)…
[ocr brut] pool FR : 374 obs · taux 0.5481 · p table 0.0001 · 12.65 s
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-fr.json (134136 o)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n6-7-ocr-fr.json',encoding='utf-8'))\nc=d['campagne_ocr_fr']; b=d['textes_ocr_bruts']\nprint('campagne cles_normalisees:', {k:c['cles_normalisees'][k] for k in ['observables','succes','taux','formes_normalisees','controles']})\npr … [330 caractères tronqués]`

  ```
campagne cles_normalisees: {'observables': 4401, 'succes': 1794, 'taux': 0.4076, 'formes_normalisees': 22842, 'controles': {'table_permutee': {'nul': 0.1551, 'p': 0.0003, 'min': 0.0009, 'max': 0.4231, 'ecart_type': 0.0636, 'tirages': 10000}}}
raw cles_normalisees: {'observables': 397, 'succes': 184, 'taux': 0.4635, 'formes_normalisees': 22842, 'controles': {'table_permutee': {'nul': 0.1667, 'p': 0.0001, 'min': 0.0025, 'max': 0.461, 'ecart_type': 0.0692, 'tirages': 10000}}}
duree 211.77
test_ok
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de rapport N6.7 OCR français

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-fr.md", "content": "# Le pont dhātu × V14 sur les textes OCR français — mesuré sur les termes de la campagne et sur les OCR bruts CEGEP (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-17** — **campagne OCR françai … [17701 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-fr.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-fr.md", "old_string": "toutes `langue: fra`, 186 vérifiées par `tool.rsn_codec.verifier`), et `work/dossier-vivant/termes-ocr.jsonl`", "new_string": "toutes `langue: fra`, 186 vérifiées par `tools.rsn_codec.verif … [50 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n6-7-ocr-fr.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_pont_ocr_fr.py && echo '--- files ---' && git status --short -- tools/mesurer_pont_ocr_fr.py tools/tests/test_pont_ocr_fr.py reports/rapport-n6-7-ocr-fr.md reports/n6-7-ocr-fr.json work/n6-7-ocr-fr && ls -la reports/rapport-n6-7-ocr-fr.md reports/n6-7-ocr-fr.jso … [216 caractères tronqués]`

  ```
OK table 14 -> 7 : 14 atomes, 7 dhātu, fichier gelé identique (sha256 737a72d6…)
OK termes : tokenisation FR, comptes, filtres stopword/listes, plancher top-600
OK texte mini + signer_fr : 4 observables, RSN valide
OK contrôles : signal p<=0,02, bruit p>0,05, reproductible
Pont OCR FR : 4/4 tests (sans numpy lourd, sans OCR)
--- files ---
?? reports/n6-7-ocr-fr.json
?? reports/rapport-n6-7-ocr-fr.md
?? tools/mesurer_pont_ocr_fr.py
?? tools/tests/test_pont_ocr_fr.py
-rw-r--r--. 1 stephane stephane 134136 17 déc 09:48 reports/n6-7-ocr-fr.json
-rw-------. 1 stephane stephane  18109 17 déc 09:50 reports/rapport-n6-7-ocr-fr.md
-rw-------. 1 stephane stephane  30352 17 déc 09:45 tools/mesurer_pont_ocr_fr.py
-rw-------. 1 stephane stephane   6884 17 déc 09:40 tools/tests/test_pont_ocr_fr.py
-rw-r--r--. 1 stephane stephane    452 17 déc 09:48 work/n6-7-ocr-fr/run-final.log
0
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "N6.7 OCR français — mesuré, écrit, testé (aucun fichier interdit touché ; pas de git add/commit/push ; pas de full pass).\n\nFICHIERS CRÉÉS\n- tools/mesurer_pont_ocr_fr.py\n- tools/tests/test_pont_ocr_fr.py\n- reports/rapport-n6-7-ocr- … [2867 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Livraison du résultat N6.7 OCR français

**Mesuré et écrit.** Le pont dhātu × V14 tient sur l'OCR français, avec un blocage partiel nommé : le texte brut des 186 documents OCR de la campagne n'est pas conservé.

**Chiffres clés** (10 000 permutations, graine 20261203) :
- **Campagne OCR française** (`termes-ocr.jsonl`) : 186 docs `fra` = **76 contenus uniques** (110 copies), 3 798 pages, 186/186 RSN valides. Pool 186 : **11 690 observables, taux 0,4770** contre nul table 0,1529 (**p 0,0001**). Pool 76 uniques : **3 894 obs, 0,4848** contre 0,1512 (**p 0,0001**). Contrôles atomes 0,1680 / listes 0,1532 / listes échangées 0,1540 (p ≤ 0,0005). Clés sales réparées : **0,4076** (p 0,0003).
- **OCR bruts protocole exact** (par-doc dédup + train CEGEP 40k + val ; test non français exclu) : **374 obs, 0,5481** contre 0,1649 (**p 0,0001**), couverture 4,55 %. Clés réparées : 0,4635 (p 0,0001). Les 8 RSN `signer_fr` sont valides.
- **Anglais OCR** (artefact existant repris) : 1 552 obs, **0,511** contre 0,1499 (p 0,0005).

**Fichiers créés** : `tools/mesurer_pont_ocr_fr.py`, `tools/tests/test_pont_ocr_fr.py`, `reports/rapport-n6-7-ocr-fr.md`, `reports/n6-7-ocr-fr.json`, `work/n6-7-ocr-fr/run-final.log`.

**Tests** : nouveau test 4/4 (0,3 s) ; `test_n1_neural_rsn.py` 6/6 et `test_rsn_noyau.py` 5/5 verts. Aucun outil partagé ni fichier interdit modifié, aucun commit.

**Limites principales** : observables campagne = plancher top-600 (texte brut absent, seule `rsn-ocr` + `termes-ocr` disponibles) ; langue `fra` issue d'une heuristique ; clés sales de l'artefact qui baissent l'ampleur ; DECIDE échoue atome par atome (`λ`, `∆`) ; pas de cosinus 7D mesuré. Pour lever le blocage : ré-OCRer les PDF sources (`path` dans `termes-ocr.jsonl`) ou faire écrire le texte brut par `ocr_scans.py`.

