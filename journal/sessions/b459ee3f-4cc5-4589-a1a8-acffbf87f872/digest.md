# Session DSH — relecture

- identifiant : `b459ee3f-4cc5-4589-a1a8-acffbf87f872`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-01 14:50:46
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris dans reports/ et data/livres_paralleles/ (disques), et work/ pour les scripts.

MISSION : **D — les livres parallèles Wikisource/Gutenberg** : inventaire et extraction.

CONTEXTE : `docs/archive/note-ingestion-corpus.md` §3 : `Panini-Research/data/mass_ingestion/backlog_gutenberg_*.db` (SQLite, colonne `raw_text`) porte des œuvres parallèles — Dumas *Le comte de Monte-Cristo* (en 460 989 mots / fr 121 597), Shakespeare *Romeo and Juliet* (en 25 976 / fr 38 298), Dostoïevski *Crime and Punishment* (en 206 549 / es 176 258). Le dépôt Panini est à `/home/stephane/Data13TB/stephane/GitHub/Panini` (cherche `backlog_gutenberg_*.db`).

À FAIRE :
1. Inventorier les DBs : combien de fichiers, quelles œuvres, quelles langues, quels volumes ; vérifie les 3 œuvres ci-dessus et compte les **œuvres parallèles** (même œuvre en ≥ 2 langues).
2. Extraire les textes des 3 œuvres (et des autres paires trouvées) dans `data/livres_paralleles/<oeuvre>/<langue>.txt` ; calcule octets, mots, sha256 ; vérifie l'UTF-8. N'écris pas de fichier > 100 Mo sans le dire.
3. Écris `reports/rapport-livres-paralleles.md` + `reports/livres-paralleles.json` : inventaire, paires, volumes, qualité (encodage, artefacts), ce qui pourrait être faux, la suite (les « 11 livres » : lesquels manquent, où les prendre).
4. Time-box 75 min.

Rends : le nombre de paires, les volumes, les fichiers écrits, les commandes, ce qui manque pour les 11 livres.
Your parent agent id is "868aa6c8-7570-437a-a51a-c50d37c2e49c". Before you finish, send your result to that agent with send_message({ agent_id: "868aa6c8-7570-437a-a51a-c50d37c2e49c", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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

⏵ Inventaire des bases Gutenberg et repérage des œuvres parallèles

Je commence par explorer le dépôt Panini pour localiser les bases `backlog_gutenberg_*.db`, puis j'inventorierai leur contenu.

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/Panini 2>&1 | head -50; echo \"---\"; find /home/stephane/Data13TB/stephane/GitHub/Panini -name \"backlog_gutenberg_*.db\" 2>/dev/null | head -50", "description": "Locate Gutenberg backlog databases"}`

  ```
config
CONTEXTE-IA.md
copilotage
corpus
data
Dockerfile.template
docs
experiments
experiments.json
legacy
modules
notebooks
outputs
Panini-AttributionRegistry
Panini.code-workspace
PHILOSOPHIE.md
pyproject.toml
README.md
research
scripts
signwriting-bloc-complet.png
signwriting-mains.png
signwriting-unicode-inventory.txt
src
tech
tests
tools
utils
---
/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/backlog_gutenberg_de.db
/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/backlog_gutenberg_en.db
/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/backlog_gutenberg_es.db
/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/backlog_gutenberg_fr.db
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls; echo \"---\"; ls data/ 2>/dev/null | head -30; echo \"---\"; ls reports/ 2>/dev/null | head -20; echo \"---\"; cat docs/archive/note-ingestion-corpus.md 2>/dev/null | head -120", "description": "Inspect Qtrinet repo structure and … [17 caractères tronqués]`

  ```
AGENTS.md
bench
build
colab
data
dist
docs
drave-core
drave.egg-info
journal
models
__pycache__
pyproject.toml
Qtrinet-bootstrap.md
README.md
reports
REPRISE.md
run_8bit_perfection.py
run_clusters.py
run_cpu.py
run_encoding.py
run_harness.py
run_list_mode.py
run_precision.py
run_quantify.py
run_real_clusters.py
run_sparsity.py
run_value_encoding.py
sprints
src
tools
work
---
adaptateurs
alignement
composition-etats.npz
composition-verne-14b-etats.npz
composition-verne-7b-etats.npz
composition-verne-etats.npz
composition-verne-large-etats.npz
composition-verne-plan-etats.npz
consignes_train.jsonl
consignes_val.jsonl
corpus_en.txt
corpus_en_val.txt
corpus_fr_litterature.txt
corpus_fr_train.txt
corpus_fr.txt
corpus_fr_val.txt
corpus_litt_propre
corpus_mixte_dev.txt
corpus_mixte_litt2.txt
corpus_mixte_litt.txt
corpus_mixte_propre.txt
corpus_mixte.txt
corpus_multi_train.txt
corpus_multi.txt
corpus_multi_val.txt
corpus_nonambigu
corpus_ocr
corpus_ocr_cegep
corpus_ocr_cegep_avant_micro
corpus_ocr_cegep_micro
---
07
07-mesures-couche-commune.md
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.j
… [4901 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du schéma SQLite et recherche de la notion des « 11 livres »

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ && ls -la backlog_gutenberg_*.db && for f in backlog_gutenberg_*.db; do echo \"=== $f ===\"; sqlite3 \"$f\" \".tables\"; sqlite3 \"$f\" \".schema\" | head -40; done", "description": "Inspect SQLite schemas o … [17 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  9842688  3 jui 15:25 backlog_gutenberg_de.db
-rw-r--r--. 1 stephane stephane 22081536  3 jui 15:25 backlog_gutenberg_en.db
-rw-r--r--. 1 stephane stephane 11751424  3 jui 15:25 backlog_gutenberg_es.db
-rw-r--r--. 1 stephane stephane  7024640 16 jui 22:11 backlog_gutenberg_fr.db
=== backlog_gutenberg_de.db ===
backlog
CREATE TABLE backlog (
            item_hash TEXT PRIMARY KEY,
            source TEXT NOT NULL,
            lang TEXT NOT NULL,
            title TEXT,
            author TEXT,
            url TEXT,
            raw_text TEXT,
            v14_signature TEXT,
            word_count INTEGER,
            ingested_at TEXT,
            status TEXT DEFAULT 'raw'
        );
CREATE INDEX idx_status ON backlog(status);
=== backlog_gutenberg_en.db ===
backlog
CREATE TABLE backlog (
                    item_hash TEXT PRIMARY KEY,
                    source TEXT NOT NULL,
                    lang TEXT NOT NULL,
                    title TEXT,
                    author TEXT,
                    url TEXT,
                    raw_text TEXT,
                    v14_signature TEXT,
                    word_count INTEGER,
                    ingested_at
… [1036 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril \"11 livres\\|onze livres\\|livres parall\" --include=\"*.md\" --include=\"*.py\" --include=\"*.json\" . 2>/dev/null | head -30", "description": "Search repo for the 11 books notion"}`

  ```
[still running after 60000ms; moved to background job bash-1212]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Recensement des œuvres dans les bases Gutenberg

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ && for f in backlog_gutenberg_*.db; do echo \"=== $f ===\"; sqlite3 -header -column \"$f\" \"SELECT count(*) AS n, count(raw_text) AS avec_texte, sum(word_count) AS mots, min(length(raw_text)) AS min_len, ma … [104 caractères tronqués]`

  ```
=== backlog_gutenberg_de.db ===
n   avec_texte   mots    min_len  max_len
--  ----------  -------  -------  -------
10          10  1197274   187853  1569416
=== backlog_gutenberg_en.db ===
n   avec_texte   mots    min_len  max_len
--  ----------  -------  -------  -------
13          13  2891852   142570  5359444
=== backlog_gutenberg_es.db ===
n   avec_texte   mots    min_len  max_len
--  ----------  -------  -------  -------
10          10  1559905   382249  2168460
=== backlog_gutenberg_fr.db ===
n   avec_texte   mots   min_len  max_len
--  ----------  ------  -------  -------
11          11  945494       55  1355726
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ && for f in backlog_gutenberg_*.db; do echo \"=== $f ===\"; sqlite3 -header -column \"$f\" \"SELECT lang, count(*) n, count(raw_text) txt, sum(word_count) mots FROM backlog GROUP BY lang ORDER BY n DESC;\";  … [53 caractères tronqués]`

  ```
=== backlog_gutenberg_de.db ===
lang  n   txt   mots
----  --  ---  -------
de    10   10  1197274
=== backlog_gutenberg_en.db ===
lang  n   txt   mots
----  --  ---  -------
en    13   13  2891852
=== backlog_gutenberg_es.db ===
lang  n   txt   mots
----  --  ---  -------
es    10   10  1559905
=== backlog_gutenberg_fr.db ===
lang  n   txt   mots
----  --  ---  ------
fr    11   11  945494
  ```

### 🤖 Assistant

⏵ Liste complète des titres, auteurs et volumes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ && for f in backlog_gutenberg_en.db backlog_gutenberg_fr.db backlog_gutenberg_es.db backlog_gutenberg_de.db; do echo \"===== $f =====\"; sqlite3 -header -column \"$f\" \"SELECT substr(item_hash,1,10) hash, l … [175 caractères tronqués]`

  ```
===== backlog_gutenberg_en.db =====
 hash    lang   mots   octets                     title                                author                  status                     url
-------  ----  ------  -------  -----------------------------------------  ------------------------------  --------------  ----------------------------------
pg100    en    963478  5359444  The Complete Works of William Shakespeare  Shakespeare, William            v14_decomposed  https://gutenberg.org/ebooks/100
pg1184   en    460989  2627361  The Count of Monte Cristo                  Dumas, Alexandre                v14_decomposed  https://gutenberg.org/ebooks/1184
pg145    en    319407  1833067  Middlemarch                                Eliot, George                   v14_decomposed  https://gutenberg.org/ebooks/145
pg45304  en    231188  1314436  The City of God, Volume I                  Augustine, of Hippo, Saint      v14_decomposed  https://gutenberg.org/ebooks/45304
pg2701   en    212814  1219043  Moby Dick; Or, The Whale                   Melville, Herman                v14_decomposed  https://gutenberg.org/ebooks/2701
pg2554   en    206549  1176911  Crime and Punishment                       Dosto
… [9808 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de la définition des « 11 livres » et des paires attendues

- **job_output** `{"job_id": "bash-1212"}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -i \"livre\\|gutenberg\\|parall\\|corpus\" ; echo \"--- work\"; ls work/ 2>/dev/null | head -40; echo \"--- data\"; ls data/ | grep -i \"livre\\|parall\\|gutenberg\"", "description": "Look for related reports and w … [11 caractères tronqués]`

  ```
b102bis-corpus-jw.json
corpus-commun.json
corpus-epingle-clean.json
corpus-epingle.json
corpus-epingle-long.json
corpus-epingle-palier1.json
corpus-epingle-reflow.json
corpus-epingle-v2.json
corpus-epingle-wikibig.json
corpus-epingle-wikifr.json
corpus-epingle-wikisource.json
corpus-genres.json
corpus-litt-propre.json
corpus-multi-propre.json
corpus-pdf-contamination.json
corpus-pdf-documents-contamination.json
corpus-pdf-documents.json
corpus-pdf.json
corpus-propre.json
corpus-repo-propre.json
corpus-wiki-ar.json
corpus-wiki-ar-texte-contamination.json
corpus-wiki-ar-texte.json
corpus-wiki-big-propre.json
corpus-wiki-de.json
corpus-wiki-de-texte-contamination.json
corpus-wiki-de-texte.json
corpus-wiki-en.json
corpus-wiki-en-propre.json
corpus-wiki-en-texte-contamination.json
corpus-wiki-en-texte.json
corpus-wiki-es.json
corpus-wiki-es-texte-contamination.json
corpus-wiki-es-texte.json
corpus-wiki-fr.json
corpus-wiki-fr-palier1.json
corpus-wiki-fr-texte-contamination.json
corpus-wiki-fr-texte.json
corpus-wiki-fr-texte-pilote-contamination.json
corpus-wiki-fr-texte-pilote.json
corpus-wiki-it.json
corpus-wiki-it-texte-contamination.json
corpus-wiki-it-texte.json
corpus-wiki-ja.json
c
… [1798 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rg -n \"11 livres|onze livres|livres parall|Gutenberg|Monte-Cristo|Monte Cristo\" docs reports work --glob '*.md' --glob '*.json' -l 2>/dev/null | head -30", "description": "Targeted ripgrep for book references"}`

  ```
work/corpus-commun/index.json
work/n4/bilan-notes.md
work/n4/nuit-notes.md
docs/pilotage/en-cours.md
docs/pilotage/roadmap.md
docs/pilotage/semaine-autonome.md
docs/methode/rangement.md
work/nord/tokenizer/tokenizer.json
docs/archive/note-ingestion-corpus.md
docs/archive/note-corpus-panini.md
reports/toutes-langues/088-R-c-1-ce-que-lobjectif-demandait-et-la-mes.md
reports/alignement-verne.md
reports/toutes-langues/046-46-deuxieme-uvre-parallele-et-deuxieme-coup.md
reports/toutes-langues/023-23-domaine-ou-langue-teste-et-le-test-est-i.md
work/lexique-v14/paires.json
reports/toutes-langues/001-01-le-perimetre-inventorie.md
reports/archive/rapport-toutes-langues.md
work/nuit-27-11/paires-30k.json
reports/07/p2.md
reports/07/p1.md
reports/rapport-nuit-palier1-110k.md
reports/rapport-diversite-wikisource.md
work/dossier-vivant/bm25-meta.json
reports/rapport-diversite-sources.md
reports/rapport-donnees-inventaire.md
reports/inventaire-donnees-entrainement.json
reports/INDEX.md
reports/rapport-atomes-prediction.md
reports/rapport-s-traductions.md
reports/rapport-s-paragraphes.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -80 reports/rapport-corpus-disponibles.md", "description": "Read available corpora report header"}`

  ```
# Les corpus disponibles — l'inventaire (le 22/11)

> **Ce que ce document est.** L'**inventaire** des corpus présents dans `data/` (137 Go), avec leurs
> volumes et ce qu'ils permettent. Il répond à la question « où est la donnée pour le palier
> 100–150 M sur 3–6 Go ? » — et la réponse est : **elle est déjà là**.

## 1. Le volume total

**`data/` : 137 Go.** Les corpus de texte (wiki par langue) :

| corpus | volume |
|---|---:|
| `corpus_wiki_en_texte/` | 21 Go |
| `corpus_wiki_ru_texte/` | 11 Go |
| `corpus_wiki_de_texte/` | 10 Go |
| `corpus_wiki_en/` | 9,3 Go |
| `corpus_wiki_fr_texte/` | 7,8 Go |
| `corpus_wiki_ja_texte/` | 6,9 Go |
| `wiki_mix_v2/` | 6,5 Go |
| `corpus_wiki_es_texte/` | 6,4 Go |
| `corpus_wiki_it_texte/` | 5,0 Go |
| `corpus_wiki_ru/` | 4,9 Go |
| `corpus_wiki_de/` | 4,5 Go |
| `corpus_wiki_ja/` | 4,2 Go |
| **`corpus_wiki_fr_palier1/`** | **3,6 Go** |
| `corpus_wiki_fr/` | 3,6 Go |
| les autres (ar, pt, es, zh, xnli, udhr…) | ~20 Go |

## 2. Le palier 1 existe déjà

**`data/corpus_wiki_fr_palier1/`** : `train.txt` **3,44 Go** + `val.txt` 73 Mo + `test.txt` 37 Mo.

**C'est exactement le « 3–6 Go » du diagnostic du 16/11.** Le corpus du 100 M actuel
(`wiki_m
… [1583 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des rapports antérieurs sur les œuvres parallèles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rg -n \"11 livres|onze livres|11 œuvres|onze œuvres|livres\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/semaine-autonome.md | head -40", "description": "Search pilotage docs for the 11 books"}`

  ```
docs/pilotage/en-cours.md:146:**D** : 11 livres Wikisource, Gutenberg.
docs/pilotage/roadmap.md:56:| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** | **l'OCR est clos** ; les **11 livres** Wikisource/Gutenberg |
docs/pilotage/roadmap.md:79:   r353 ; les **11 livres** Wikisource/Gutenberg.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/alignement-verne.md | head -60; echo \"=== 046 ===\"; head -60 \"reports/toutes-langues/046-46-deuxieme-uvre-parallele-et-deuxieme-coup.md\"", "description": "Read Verne alignment and parallel work reports"}`

  ```
# Alignement phrase à phrase — *Le Tour du monde en quatre-vingts jours* (français → anglais)

**Date** : 2026-10-19 18:34 UTC  
**Outil** : `tools/aligneur_litteraire.py` (CPU, bibliothèque standard, aucun modèle)  
**Verdict** : **VALIDE** — les ancres distinctives se retrouvent à 93,2 % à ±2, contre 0,3 % quand les chapitres sont permutés (×272) ; les 37 chapitres se correspondent par leur contenu (diagonale n° 1 partout).

## 1. La question

La mesure 59 a établi que le banc littéraire était **invalide** : trois découpages successifs (titres, grille proportionnelle, corps) donnaient 84, 60 puis 37 sections françaises contre 37 anglaises, et le chrF restait au niveau du hasard. Le problème n'était pas le modèle mais l'**appariement** : les segments comparés ne disaient pas la même chose. Ce sous-chantier construit donc un alignement **phrase à phrase** et, surtout, le **vérifie** avec des ancres indépendantes — sans quoi un alignement « plausible » ne serait qu'une hypothèse de plus.

## 2. Le dispositif

### 2.1 Les textes

| | français | anglais |
|---|---:|---:|
| fichier | `/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/around_world_80_da
… [6516 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du contexte « 11 livres » dans en-cours et roadmap

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '120,175p' docs/pilotage/en-cours.md", "description": "Read en-cours around the 11 books line"}`

  ```
**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
externes** et la **prochaine action**.

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A6.2** : le flux ; **A5.4** : M0/M1 |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (décision humaine) | **le gold B13** ; la politique DRVM/native ; **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; la porte propre (0,29) |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures) ; R4.4 (vérité humaine des scans) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |


## Ce qui reste

**N6.7** : la table est **gelée et committée avant les runs** (sha256 `737a72d6…`) et le pont est
mesuré sur **7 textes OCR anglais** (0,511, p 0,0005) — reste la déclaration par un **tie
… [2593 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '45,90p' docs/pilotage/roadmap.md", "description": "Read roadmap D line context"}`

  ```
## En un coup d'œil

| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **`dp4a` vivant** (`.s32.s32`, ×1,2–1,3, exact) après un faux négatif de mesure ([fiche](../../reports/rapport-dp4a-sm75.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) | **A6.2** : le **flux** (joint réel du graphe) ; **A5.4** : M0/M1 puis rig+ring ; le **chemin de données** de la tête (ni mémoire ni calcul) ; le lot ≥ 2 assumé |
| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc exter
… [4900 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rg -n \"11 livres|onze livres|11 œuvres|onze œuvres\" docs reports work --glob '*.md' --glob '*.json' --glob '*.py' 2>/dev/null | head -30", "description": "Exact search for the 11 books phrase"}`

  ```
work/n4/bilan-notes.md:19:- Diversité : Wikisource par les Pages — 11 livres, 8,76 Mo, épinglés ; Gutenberg 503.
work/n4/nuit-notes.md:28:  Wikisource (`work/vals/litterature_val_1m.txt`, 1 Mo, 11 livres).
work/chantier/etat.json:506:   "sortie_agent": "qui comptent\n\n- **60 paires** : 20 G1 (inter-traditions, `|Δ| ≤ 10`), 20 G2 (même tradition, `20 ≤ |Δ| ≤ 200`), 20 G3 (même langue, `|Δ| ≥ 50`).\n- **59 textes distincts** ; usage maximal 5 (`isaiah_book`, `book_of_enoch`).\n- **27 paires déjà signées** dans `analytic_sigs_v1` : **1 G1**, 14 G2, 12 G3.\n- **26 textes à signer** par Panini pour que le test existe.\n- Le §334 fournit **77 candidates G1**, mais **une seule** a ses deux signatures déjà mesurées. C’est le résultat de faisabilité central : le plan est possible, la mesure ne l’est pas encore.\n- Les 44 signatures `analytic_sigs_v1` et les 57 `v14_signature` du graphe v35 sont **deux instruments différents** (cosinus 0,42–0,82 sur 11 œuvres communes) : le protocole interdit de les mélanger.\n- Le HEAD de Panini a bougé (`9b80c323` ≠ `e10d695e`), mais les **7 artefacts §334 sont byte-identiques** à ceux de 4A — les SHA-256 le prouvent.\n\n### La commande de rejeu\n\n```bas
… [2330 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls docs/pilotage/backlog/ | head -40; echo \"---\"; rg -ln \"Wikisource\" docs/pilotage/backlog docs/pilotage/*.md reports/*.md 2>/dev/null | head -20", "description": "List backlog fiches mentioning Wikisource"}`

  ```
A2.6-ordonnanceur.md
A3.2-granularite.md
A3.3-seuil.md
A3.4-colab.md
A5.4-fpga.md
A6.2-moe-local.md
A8.0-portes-ppl.md
A8.3-defaut.md
B10.2bis-decodeur-attention-croisee.md
B10.3-raisonnement-z.md
B11.10-cartes-ambiguites.md
B12.10-pipeline-m1-m4-m8.md
B1.5-prose-scientifique.md
dependances.md
index.md
_modele.md
N0.3b-parite-ppl.md
N2-distillation.md
N3-operations-natives.md
N4-usage-sft.md
R01-graphe-document.md
R02-controleur-lecture.md
R03-banc-lecture-rapide.md
R04-tete-survol.md
R05-tete-balayage.md
R06-tete-relecture.md
R07-routeur-extractif-generatif.md
R11-contexte-hierarchique.md
R12-curriculum-contexte.md
R13-tokenisation-bpe.md
R21-memoire-travail-gist.md
R22-memoire-episodique.md
R31-restitution-sft.md
R32-citations-provenance.md
R41-bloc-tableaux.md
R42-bloc-code.md
R43-bloc-maths.md
R44-encodeur-visuel.md
R51-lecture-croisee.md
R52-multilingue-decodeur.md
---
docs/pilotage/en-cours.md
reports/rapport-donnees-inventaire.md
docs/pilotage/roadmap.md
reports/rapport-diversite-wikisource.md
reports/rapport-diversite-sources.md
reports/rapport-nuit-palier1-110k.md
reports/INDEX.md
  ```

### 🤖 Assistant

⏵ Identification de la liste canonique des 11 livres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/rapport-diversite-wikisource.md", "description": "Read Wikisource 11 books report"}`

  ```
# D — La diversité n'est plus bloquée : Wikisource par les Pages, 4 livres, 3,48 Mo

> **Ligne de roadmap** : D (les données) · **Date** : 2026-11-20 (nuit) · **Verdict** : la collecte
> par les **portails** échouait (1 241 octets pour 40 pages : ce ne sont que des transclusions) ; la
> voie **Page:** (espace 104) rend le texte corrigé. **11 livres du domaine public** collectés et
> épinglés — **8 756 698 octets** au total  manifeste `016f090c…`. Gutenberg répond toujours **503**.
>
> **Dispositif** : [`collecter_wikisource_v2.py`](../tools/collecter_wikisource_v2.py) — l'index
> `Livre:` donne le fichier  les `Page:<fichier>/<n>` sont listées (allpages  ns 104)  lues par lots
> de 50 (prop=revisions)  nettoyées (noinclude  modèles  liens  références  balises) et ordonnées ;
> 1 s entre les appels et cinq essais sur 429 (deux passes ont été limitées en débit).

## Le tableau

| livre | octets | pages |
|---|---:|---:|
| Dumas - Les Trois Mousquetaires - 1849.pdf | 1 381 699 | 554 |
| Flaubert - Madame Bovary  Conard  1910.djvu | 1 094 023 | 656 |
| Zola - Germinal.djvu | 1 054 417 | 591 |
| Le Rouge et le Noir.djvu | 1 040 202 | 522 |
| Verne - Vingt mille lieues sous les mers.djvu
… [1515 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rg -n \"parall\" docs/archive reports/rapport-donnees-inventaire.md reports/rapport-diversite-sources.md work/corpus-commun/index.json 2>/dev/null | head -40", "description": "Search archives for parallel works list"}`

  ```
reports/rapport-donnees-inventaire.md:50:| parallèles FR-EN (TMX compressés) | 2,96 Go | 10 | 2,2 % |
reports/rapport-donnees-inventaire.md:119:| `data/multiun/en-fr.tmx.gz` | 1 276 271 220 → **5 137 807 269** | — | fr-en | documents ONU, à vérifier | parallèle institutionnel |
reports/rapport-donnees-inventaire.md:120:| `data/opensubtitles/en-fr.tmx.gz` | 1 264 276 955 → **6 243 401 029** | — | fr-en | **non vérifiée** | parallèle oral |
reports/rapport-donnees-inventaire.md:121:| `data/wikimatrix/en-fr.tmx.gz` | 340 868 887 → **1 048 389 238** | — | fr-en | CC-BY-SA (dérivé wiki) | parallèle |
reports/rapport-donnees-inventaire.md:122:| `data/jrc/en-fr.tmx.gz` | 49 409 718 → **235 330 059** | — | fr-en | réutilisation UE, à vérifier | parallèle juridique |
reports/rapport-donnees-inventaire.md:123:| `data/ted2020/en-fr.tmx.gz` | 32 964 653 → **124 236 908** | — | fr-en | TED, à vérifier (NC-ND ?) | parallèle oral |
reports/rapport-donnees-inventaire.md:169:2. **Les parallèles FR-EN — 12,79 Go décompressés** (multiun 5,14 + opensubtitles 6,24 +
docs/archive/roadmap-detail-2026-10-29.md:6:> cinq axes) et l'**intelligence** (les deux étages). Ils avancent **en parallèle** ; l'ordre 
… [4702 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -60 work/corpus-commun/index.json; echo \"=== inventaire\"; rg -n \"livres|Gutenberg|Wikisource\" reports/rapport-donnees-inventaire.md | head -30", "description": "Inspect corpus-commun index and data inventory"}`

  ```
{
  "controles": {
    "controle_negatif": {
      "n": 8,
      "n_ok": 8,
      "verdict": "PASS"
    },
    "egalite_exacte": {
      "attendu": 21,
      "n": 21,
      "verdict": "PASS"
    },
    "familles": {
      "attendu": 5,
      "n": 5,
      "verdict": "PASS"
    }
  },
  "date": "2026-11-07",
  "fichiers": {
    "controle_negatif": "work/corpus-commun/controle-negatif.json",
    "corpus_jsonl": "work/corpus-commun/corpus.jsonl",
    "index": "work/corpus-commun/index.json",
    "metadata_tsv": "work/corpus-commun/metadata.tsv",
    "sources_sha256": "work/corpus-commun/sources.sha256",
    "textes": "work/corpus-commun/textes/ (21 fichiers)"
  },
  "intersection": {
    "appariables_article1": 438,
    "article1_drave": 440,
    "drave_article1_hors_panini": 2,
    "drave_langues": 456,
    "ecarts_surface": 20,
    "exacts": 418,
    "familles_exactes": {
      "(inconnue)": 10,
      "Abkhaz-Adyge": 2,
      "Afro-Asiatic": 12,
      "Algic": 1,
      "Araucanian": 1,
      "Arawakan": 7,
      "Artificial Language": 3,
      "Athabaskan-Eyak-Tlingit": 1,
      "Atlantic-Congo": 81,
      "Austroasiatic": 3,
      "Austronesian": 37,
      "Aymaran": 1,
      "Barb
… [575 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration des corpus Gutenberg multilingues déjà vérifiés chez Panini

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && ls -la data/ | grep -i \"gutenberg\\|multiling\\|parallele\\|parallel\" ; echo \"=== dir\"; ls -la data/gutenberg_multilingual_verified/ 2>/dev/null; echo \"=== files\"; find data/gutenberg_multilingual_verified -maxdepth 2 -type f 2> … [85 caractères tronqués]`

  ```
drwxr-xr-x. 1 stephane stephane       64 27 jan  2026 gutenberg_corpus
drwxr-xr-x. 1 stephane stephane       34 27 jan  2026 gutenberg_corpus_large
drwxr-xr-x. 1 stephane stephane      110 27 jan  2026 gutenberg_direct_corpus
drwxr-xr-x. 1 stephane stephane      144 27 jan  2026 gutenberg_massive_corpus
drwxr-xr-x. 1 stephane stephane      218 27 jan  2026 gutenberg_multilingual_corpus
drwxr-xr-x. 1 stephane stephane      494 27 jan  2026 gutenberg_multilingual_verified
drwxr-xr-x. 1 stephane stephane       60 27 jan  2026 gutenberg_smart_corpus
=== dir
total 64
drwxr-xr-x. 1 stephane stephane   494 27 jan  2026 .
drwxr-xr-x. 1 stephane stephane  6202  8 sep 07:56 ..
drwxr-xr-x. 1 stephane stephane    92 27 jan  2026 alice_wonderland
drwxr-xr-x. 1 stephane stephane   108 27 jan  2026 around_world_80_days
drwxr-xr-x. 1 stephane stephane    56 27 jan  2026 dracula
-rw-r--r--. 1 stephane stephane  9187 27 jan  2026 final_validation_results.json
drwxr-xr-x. 1 stephane stephane    38 27 jan  2026 frankenstein
drwxr-xr-x. 1 stephane stephane    80 27 jan  2026 metamorphosis
-rw-r--r--. 1 stephane stephane 31221 27 jan  2026 multilingual_dhatu_cycle_results.json
-rw-r--r--. 1 stephane ste
… [1472 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && sed -n '60,120p' docs/archive/note-corpus-panini.md 2>/dev/null || sed -n '60,120p' /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/archive/note-corpus-panini.md", "description": "Read Panini corpus note parallel works section"}`

  ```
**Étape 2 — le vocabulaire de chaque œuvre et de chaque domaine.** Même méthode,
avec la variable « œuvre » puis « domaine » (Wikipedia en/de/fr) au lieu de
« langue ».

**Étape 3 — la rétroaction.** La carte langue/contenu dit quelle part des couches
0-9 la distillation doit reproduire : le contenu. Le reste est de la forme, et
c'est elle qu'un modèle récurrent peut porter à faible coût.

## 5. Ce qui existe déjà pour le faire

- `tools/invariance_semantique.py` — similarité inter-langue **par couche** (écrit
  ce soir, mesuré sur une paire de phrases : plateau à la couche 23 sur 48) ;
- `--trace-flux` / `--flux-forcer` — capture et rejeu **exact** du flux à l'entrée
  de chaque couche (nécessite **`--lot 1`** : le mode lot est dense, donc sans
  événements — mesuré) ;
- `analyse_flux.py` (lecteur DRVF v1/v2/v3), `profil_flux.py` (**périmé**, lit la
  v1 et plante sur la v3 — à réparer ou à retirer) ;
- `tools/approximabilite_bloc.py` — borne d'approximabilité d'un bloc (couches 0-9 :
  R² 0,19 après dix couches avec deux directions seulement, borne inférieure).

## 6. Ce qu'il reste à écrire

1. **un extracteur** `mass_ingestion` → texte brut, par œuvre et par langue
   (la colon
… [224 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des métadonnées des 11 fichiers multilingues vérifiés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && cat multilingual_verified_metadata.json", "description": "Read multilingual verified metadata"}`

  ```
{
  "collection_summary": {
    "total_works": 6,
    "total_characters": 4920169,
    "languages": [
      "en",
      "fr",
      "de"
    ]
  },
  "works": {
    "alice_wonderland": {
      "title": "Alice's Adventures in Wonderland",
      "author": "Lewis Carroll",
      "original_lang": "en",
      "versions": {
        "en": {
          "gutenberg_id": "11",
          "url": "https://www.gutenberg.org/files/11/11-0.txt",
          "file_path": "data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_en.txt",
          "content_length": 144696,
          "download_success": true
        },
        "fr": {
          "gutenberg_id": "55456",
          "url": "https://www.gutenberg.org/cache/epub/55456/pg55456.txt",
          "file_path": "data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_fr.txt",
          "content_length": 180648,
          "download_success": true
        }
      }
    },
    "frankenstein": {
      "title": "Frankenstein",
      "author": "Mary Shelley",
      "original_lang": "en",
      "versions": {
        "en": {
          "gutenberg_id": "84",
          "url": "https://www.gutenberg.org/files/84/84-0.txt",
          
… [3484 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && cat VALIDATION_FINALE_RAPPORT.md; echo \"=== json keys\"; python3 -c \"\nimport json\nd=json.load(open('final_validation_results.json'))\nprint(type(d)); print(list(d)[:20] if isinstance(d,dict) el … [123 caractères tronqués]`

  ```
# 🎯 RAPPORT VALIDATION FINALE - RESTITUTION PARFAITE

## 📊 Résumé Exécutif

**Objectif**: Restitution 100% parfaite texte → dhātu → texte  
**Œuvres analysées**: 6  
**Langues traitées**: 11 paires  
**Score perfection global**: 55.36%

## 🧬 Métriques Universalité Dhātu

| Métrique | Score Moyen | Seuil | Status |
|----------|-------------|-------|--------|
| Corrélation Dhātu | 0.950 | 0.850 | ✅ |
| Préservation Sémantique | 0.136 | 0.900 | ❌ |
| Qualité Linguistique | 0.895 | 0.750 | ✅ |
| Score Universalité | 0.394 | 0.800 | ❌ |

## 📚 Résultats par Œuvre

### Alice's Adventures in Wonderland
**Auteur**: Lewis Carroll  
**Universalité moyenne**: 0.698  

- **EN**: ⚠️ PARTIAL
  - Corrélation dhātu: 0.939
  - Préservation sémantique: 0.050
  - Qualité linguistique: 1.000
  - Perfection: 0.540

- **FR**: ⚠️ PARTIAL
  - Corrélation dhātu: 0.956
  - Préservation sémantique: 0.150
  - Qualité linguistique: 0.800
  - Perfection: 0.540

### Frankenstein
**Auteur**: Mary Shelley  
**Universalité moyenne**: 1.000  

- **EN**: ⚠️ PARTIAL
  - Corrélation dhātu: 0.928
  - Préservation sémantique: 0.000
  - Qualité linguistique: 1.000
  - Perfection: 0.520

### Pride and Prejudice
**Auteur**: 
… [3979 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des fichiers Wikisource collectés et de leur manifeste

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rg -n \"016f090c|manifeste|sortie|output|OUT\" tools/collecter_wikisource_v2.py | head -20; echo \"=== dirs\"; ls -d data/*wikisource* work/*wikisource* work/vals 2>/dev/null; echo \"=== vals\"; ls -la work/vals 2>/dev/null | head",  … [59 caractères tronqués]`

  ```
14:4. ordonne les pages par numéro et écrit un fichier par livre + un manifeste.
18:      --sortie data/wikisource --manifeste reports/corpus-wikisource.json
76:    sortie = {}
83:                sortie[p["title"]] = p["revisions"][0]["slots"]["main"]["content"]
85:    return sortie
129:    sortie = nettoie(brut)
130:    if "chat" in sortie or "En-tête" in sortie or "note" in sortie or "[[".__len__() and "[[[" in sortie:
131:        print(f"  ❌ autotest : {sortie!r}")
133:    if "dort" in sortie.replace("s'endort", "") or "s'endort" not in sortie:
134:        print(f"  ❌ autotest lien : {sortie!r}")
136:    print(f"  ✅ autotest : {sortie!r}")
143:    ap.add_argument("--sortie", default="data/wikisource")
144:    ap.add_argument("--manifeste", default="reports/corpus-wikisource.json")
149:    dossier = pathlib.Path(a.sortie)
151:    manifeste = []
157:        manifeste.append({"livre": r["livre"], "fichier": str(f), "pages": r["pages"],
161:    total = sum(x["octets"] for x in manifeste)
162:    pathlib.Path(a.manifeste).write_text(json.dumps(
163:        {"source": "fr.wikisource.org (Page:, ns 104)", "livres": manifeste,
165:    print(f"  total : {total} o · manifeste {a.manifeste
… [611 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,50p' tools/collecter_wikisource_v2.py", "description": "Read Wikisource collector header"}`

  ```
#!/usr/bin/env python3
"""collecter_wikisource_v2.py — le corpus Wikisource par les **Pages**, pas les portails.

POURQUOI CE FICHIER (et pourquoi le premierCollecteur a échoué). Le 19/11, la collecte par les
pages de l'espace principal rendait 1 241 octets pour 40 pages : ces pages sont des **portails**
qui ne contiennent que des transclusions (`<pages index="…" />`), et un lecteur de wikitexte n'y
voit rien. La voie directe est l'espace **Page:** (ns 104) : chaque page de fac-similé porte le
texte corrigé, et l'espace **Livre:** (ns 112) donne le point d'entrée.

CE QUE LE SCRIPT FAIT, PAR LIVRE :
1. liste les `Page:<fichier>/<n>` du livre (allpages, ns 104, préfixe) ;
2. récupère leur wikitexte par lots de 50 titres (prop=revisions) ;
3. nettoie : blocs `<noinclude>`, modèles `{{…}}`, liens `[[…]]`, références, balises ;
4. ordonne les pages par numéro et écrit un fichier par livre + un manifeste.

Usage :
  python3 tools/collecter_wikisource_v2.py --livre "Livre:Voltaire - Candide, 1759.djvu" \
      --sortie data/wikisource --manifeste reports/corpus-wikisource.json
  python3 tools/collecter_wikisource_v2.py --autotest
"""
from __future__ import annotations

import argparse
im
… [910 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1212 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril "11 livres\|onze livres\|livres parall" --include="*.md" --include="*.py" --include="*.json" . 2>/dev/null | head -30) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Vérification du corpus Wikisource et du manifeste des 11 livres

- **job_output** `{"job_id": "bash-1212"}`

  ```
./reports/rapport-diversite-wikisource.md
./reports/rapport-nuit-palier1-110k.md
./data/ted2020/ted_fr_en.json
./journal/sessions/0b0a6a0d-05f5-4308-800c-4792ddb9cbf2/digest.md
./journal/sessions/fe3c05f0-834b-44f2-8739-501865d652c1/digest.md
./journal/sessions/fe3c05f0-834b-44f2-8739-501865d652c1/rapport.md
./journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/digest.md
./journal/sessions/536cd5d6-94ac-4057-8fe9-11709a4587c7/digest.md
./journal/sessions/536cd5d6-94ac-4057-8fe9-11709a4587c7/rapport.md
./journal/sessions/b7d4678e-2143-4daa-a9a4-a456c5aa8dab/rapport.md
./journal/sessions/b7d4678e-2143-4daa-a9a4-a456c5aa8dab/digest.md
./journal/sessions/d67a9bb1-090e-4f69-baf2-a831c00aa275/digest.md
./journal/sessions/d67a9bb1-090e-4f69-baf2-a831c00aa275/rapport.md
./journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md
./journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
./journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
./journal/sessions/5871d785-ac05-4607-8085-914358f29f9b/digest.md
./journal/sessions/3b84c6f5-5ac2-4bc4-864a-0da6d0da6237/digest.md
./journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
./journal/2026-11-02/attent
… [175 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la data/wikisource/ | head -20; echo \"=== manifeste\"; python3 -c \"\nimport json\nd=json.load(open('reports/corpus-wikisource.json'))\nprint(d.get('source')); print('livres', len(d['livres']), 'octets', d.get('total_octets'))\n … [153 caractères tronqués]`

  ```
total 8576
drwxr-xr-x. 1 stephane stephane     952 20 nov 23:43 .
drwxr-xr-x. 1 stephane stephane    2750 20 nov 23:16 ..
-rw-r--r--. 1 stephane stephane  559199 20 nov 23:46 livre-balzac-le-p-re-goriot-1910-djvu.txt
-rw-r--r--. 1 stephane stephane 1381699 20 nov 23:46 livre-dumas-les-trois-mousquetaires-1849-pdf.txt
-rw-r--r--. 1 stephane stephane 1094023 20 nov 23:46 livre-flaubert-madame-bovary-conard-1910-djvu.txt
-rw-r--r--. 1 stephane stephane  754310 20 nov 23:46 livre-hugo-les-mis-rables-tome-iv-1890-djvu.txt
-rw-r--r--. 1 stephane stephane  656575 20 nov 23:46 livre-hugo-les-mis-rables-tome-v-1890-djvu.txt
-rw-r--r--. 1 stephane stephane 1040202 20 nov 23:46 livre-le-rouge-et-le-noir-djvu.txt
-rw-r--r--. 1 stephane stephane  651901 20 nov 23:46 livre-maupassant-bel-ami-djvu.txt
-rw-r--r--. 1 stephane stephane  221179 20 nov 23:46 livre-sand-la-mare-au-diable-djvu.txt
-rw-r--r--. 1 stephane stephane  434545 20 nov 23:46 livre-verne-le-tour-du-monde-en-quatre-vingts-jours-djvu.txt
-rw-r--r--. 1 stephane stephane  908648 20 nov 23:46 livre-verne-vingt-mille-lieues-sous-les-mers-djvu.txt
-rw-r--r--. 1 stephane stephane 1054417 20 nov 23:46 livre-zola-germinal-djvu.txt
=== mani
… [1350 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation de l'extraction : espace disque et arborescence

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && df -h . | tail -1; du -sh data/wikisource 2>/dev/null; python3 -c \"import sqlite3;print(sqlite3.sqlite_version)\"; nproc", "description": "Check disk space and SQLite availability"}`

  ```
/dev/mapper/system-root   11T  9,2T  1,8T  85% /home/stephane/Data13TB
8,4M	data/wikisource
3.54.1
40
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ && sqlite3 backlog_gutenberg_fr.db \"SELECT title, length(raw_text), substr(raw_text,1,300) FROM backlog WHERE item_hash='pg17989';\" | head -20; echo \"=== en monte\"; sqlite3 backlog_gutenberg_en.db \"SELE … [135 caractères tronqués]`

  ```
Le comte de Monte-Cristo, Tome I|727600|*** START OF THE PROJECT GUTENBERG EBOOK 17989 ***




LE COMTE DE MONTE-CRISTO

Alexandre Dumas

Tome I (1845-1846)




Table des matières


Alexandre Dumas
I  Marseille.--L'arrivée.
II  Le père et le fils.
=== en monte
*** START OF THE PROJECT GUTENBERG EBOOK 1184 ***




THE COUNT OF MONTE CRISTO

by Alexandre Dumas [père]




Contents


 VOLUME ONE
Chapter 1. Marseilles—The Arrival
Chapter 2. Father and Son
Chapter 3. The Catalans
Chapter 4. Conspiracy
  ```

### 🤖 Assistant

⏵ Inspection des textes vérifiés (Dracula FR court, Métamorphose DE long)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && for f in dracula/dracula_fr.txt metamorphosis/metamorphosis_de.txt metamorphosis/metamorphosis_en.txt alice_wonderland/alice_wonderland_fr.txt; do echo \"===== $f ($(wc -c <$f) o)\"; head -c 600 \" … [123 caractères tronqués]`

  ```
===== dracula/dracula_fr.txt (87871 o)
﻿The Project Gutenberg eBook of Vocations Explained: Matrimony, Virginity, the Religious State and the Priesthood
    
This ebook is for the use of anyone anywhere in the United States and
most other parts of the world at no cost and with almost no restrictions
whatsoever. You may copy it, give it away or re-use it under the terms
of the Project Gutenberg License included with this ebook or online
at www.gutenberg.org. If you are not located in the United States,
you will have to check the laws of the country where you are located
before using this eBook.

Title: Vocations Explaine
... FIN:
ce with any particular paper
edition.

Most people start at our website which has the main PG search
facility: www.gutenberg.org.

This website includes information about Project Gutenberg™,
including how to make donations to the Project Gutenberg Literary
Archive Foundation, how to help produce our new eBooks, and how to
subscribe to our email newsletter to hear about new eBooks.



===== metamorphosis/metamorphosis_de.txt (809302 o)
﻿The Project Gutenberg eBook of Library Work with Children
    
This ebook is for the use of anyone 
… [3024 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle d'identité des 11 fichiers vérifiés — plusieurs semblent être de faux textes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && python3 - <<'PY'\nimport pathlib, re\nfiles = sorted(pathlib.Path('.').glob('*/*.txt'))\nSTOP = {\n 'en': set('the of and to in that is was he his it with as for her she had you not'.split()),\n 'f … [1142 caractères tronqués]`

  ```
alice_wonderland/alice_wonderland_en.txt  151191 o  [en 0.287]  title=? | author=?
    top stop: en=0.287, fr=0.000, es=0.000
alice_wonderland/alice_wonderland_fr.txt  184217 o  [fr 0.224]  title=Aventures d'Alice au pays des merveilles | author=Lewis Carroll
    top stop: fr=0.224, es=0.106, en=0.025
around_world_80_days/around_world_80_days_en.txt  383991 o  [en 0.288]  title=? | author=?
    top stop: en=0.288, de=0.000, fr=0.000
around_world_80_days/around_world_80_days_fr.txt  462216 o  [fr 0.235]  title=Le tour du monde en quatre-vingts jours | author=Jules Verne
    top stop: fr=0.235, es=0.104, en=0.010
dracula/dracula_en.txt  870683 o  [en 0.287]  title=? | author=?
    top stop: en=0.287, de=0.000, es=0.000
dracula/dracula_fr.txt  87871 o  [en 0.276]  title=Vocations Explained: Matrimony, Virginity, the Religious State and the | author=Dennis J. Downing
    top stop: en=0.276, fr=0.001, es=0.001
frankenstein/frankenstein_en.txt  421633 o  [en 0.281]  title=? | author=?
    top stop: en=0.281, de=0.000, fr=0.000
metamorphosis/metamorphosis_de.txt  809302 o  [en 0.293]  title=Library Work with Children | author=Alice Isabel Hazeltine
    top stop: en=0.293, es=0.000,
… [401 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des en-têtes des fichiers anglais et du faux « Pride » allemand

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && for f in alice_wonderland/alice_wonderland_en.txt around_world_80_days/around_world_80_days_en.txt dracula/dracula_en.txt frankenstein/frankenstein_en.txt pride_prejudice/pride_prejudice_en.txt pri … [173 caractères tronqués]`

  ```
===== alice_wonderland/alice_wonderland_en.txt
*** START OF THE PROJECT GUTENBERG EBOOK 11 ***  [Illustration]     Alice’s Adventures in Wonderland  by Lewis Carroll  THE MILLENNIUM FULCRUM EDITION 3.0  Contents   CHAPTER I.     Down the Rabbit-Hole  CHAPTER II.    The Pool of Tears  CHAPTER III.   A Caucus-Race and a Long Tale  CHAPTER IV.    The Rabbit Sends in a Little Bill  CHAPTER V.    
===== around_world_80_days/around_world_80_days_en.txt
*** START OF THE PROJECT GUTENBERG EBOOK 103 ***  [Illustration]     Around the World in Eighty Days  by Jules Verne   Contents   CHAPTER I. IN WHICH PHILEAS FOGG AND PASSEPARTOUT ACCEPT EACH OTHER, THE ONE AS MASTER, THE OTHER AS MAN  CHAPTER II. IN WHICH PASSEPARTOUT IS CONVINCED THAT HE HAS AT LAST FOUND HIS IDEAL  CHAPTER III. I
===== dracula/dracula_en.txt
*** START OF THE PROJECT GUTENBERG EBOOK 345 ***                                     DRACULA                                    _by_                                Bram Stoker                          [Illustration: colophon]                                  NEW YORK                              GROSSET & DUNLAP                    
===== frankenstein
… [1151 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && python3 - <<'PY'\nimport pathlib, hashlib\nfor f in sorted(pathlib.Path('.').glob('*/*.txt')):\n    b=f.read_bytes()\n    print(f.name, len(b), hashlib.sha256(b).hexdigest()[:16], 'BOM' if b[:3]==b … [130 caractères tronqués]`

  ```
alice_wonderland_en.txt 151191 a3a27f8edbf7fcd9 - -
alice_wonderland_fr.txt 184217 f400b76b1f917ea3 BOM CRLF
around_world_80_days_en.txt 383991 a73965045f232079 - CRLF
around_world_80_days_fr.txt 462216 1b0de60e66014e73 BOM CRLF
dracula_en.txt 870683 8cf05c0f0ac5b282 - CRLF
dracula_fr.txt 87871 e84effd9eab11c0b BOM CRLF
frankenstein_en.txt 421633 06c37d2c52d208d3 - -
metamorphosis_de.txt 809302 b7819f02d45517e8 BOM CRLF
metamorphosis_en.txt 142017 0cb5b982c99bf866 BOM CRLF
pride_prejudice_de.txt 705378 7ecb19f643cddb6c - CRLF
pride_prejudice_en.txt 752583 fca78c786a72407f - CRLF
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && for f in dracula/dracula_fr.txt metamorphosis/metamorphosis_de.txt pride_prejudice/pride_prejudice_de.txt; do echo \"=== $f\"; grep -m3 -i \"project gutenberg ebook\" \"$f\" | head -2; grep -m2 -E  … [182 caractères tronqués]`

  ```
=== dracula/dracula_fr.txt
﻿The Project Gutenberg eBook of Vocations Explained: Matrimony, Virginity, the Religious State and the Priesthood
*** START OF THE PROJECT GUTENBERG EBOOK VOCATIONS EXPLAINED: MATRIMONY, VIRGINITY, THE RELIGIOUS STATE AND THE PRIESTHOOD ***
Title: Vocations Explained: Matrimony, Virginity, the Religious State and the Priesthood
Author: Dennis J. Downing
of the eyes, and the pride of life."
=== metamorphosis/metamorphosis_de.txt
﻿The Project Gutenberg eBook of Library Work with Children
*** START OF THE PROJECT GUTENBERG EBOOK LIBRARY WORK WITH CHILDREN ***
Title: Library Work with Children
Author: Alice Isabel Hazeltine
hear them say, and with no little pride, too, 'Our children are
=== pride_prejudice/pride_prejudice_de.txt
*** START OF THE PROJECT GUTENBERG EBOOK 42671 ***
*** END OF THE PROJECT GUTENBERG EBOOK 42671 ***
PRIDE AND PREJUDICE:
  ```

### 🤖 Assistant

⏵ Test réseau et recherche des traductions manquantes (Gutendex)

- **bash** `{"command": "cd /tmp && for q in \"dracula&languages=fr\" \"verwandlung&languages=de\" \"stolz+und+vorurteil&languages=de\" \"frankenstein&languages=de\"; do echo \"=== $q\"; curl -sS --max-time 20 \"https://gutendex.com/books?search=$q\" -o \"gx_$(echo $q|tr '&+' '__').json\" && python3 -c \"\nimpo … [315 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1350]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Écriture du script d'extraction et de mesure

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/extraire_livres_paralleles.py", "content": "#!/usr/bin/env python3\n\"\"\"extraire_livres_paralleles.py — extraire les paires bilingues Gutenberg et les mesurer.\n\nSources :\n  1. Panini-Research/data/mass_ingesti … [14484 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/extraire_livres_paralleles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

background job bash-1350 (bash: cd /tmp && for q in "dracula&languages=fr" "verwandlung&languages=de" "stolz+und+vorurteil&languages=de" "frankenstein&languages=de"; do echo "=== $q"; curl -sS --max-time 20 "https://gutendex.com/books?search=$q" -o "gx_$(echo $q|tr '&+' '__').json" && python3 -c "
import json,sys
d=json.load(open('gx_$(echo $q|tr '&+' '__').json'))
print('count',d.get('count'))
for b in d.get('results',[])[:6]:
    print(b['id'], b['languages'], b['title'][:80], '|', [a['name'] for a in b['authors']][:1])
" ; done 2>&1 | head -60) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Résultats Gutendex et première exécution de l'extraction

- **job_output** `{"job_id": "bash-1350"}`

  ```
=== dracula&languages=fr
curl: (28) Operation timed out after 20000 milliseconds with 0 bytes received
=== verwandlung&languages=de
curl: (28) Operation timed out after 20001 milliseconds with 0 bytes received
=== stolz+und+vorurteil&languages=de
curl: (28) Operation timed out after 20001 milliseconds with 0 bytes received
=== frankenstein&languages=de
curl: (28) Operation timed out after 20001 milliseconds with 0 bytes received
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 python3 work/livres_paralleles/extraire_livres_paralleles.py --ecrire 2>&1 | tail -40", "description": "Run extraction and measurements"}`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
oeuvre                           lang    octets      mots utf8  lang_det  pg_deb  pg_fin
monte-cristo                     en     2706052    463433 True  en             0 2627313
monte-cristo                     fr      747954    121603 True  fr             0  727551
  ratios {'mots_fr_sur_en': 0.2624, 'octets_fr_sur_en': 0.2764, 'jaccard_8grammes': 0.0}
romeo-et-juliette                en      144501     26011 True  en             0  142522
romeo-et-juliette                fr      246163     39582 True  fr          1009  222162
  ratios {'mots_fr_sur_en': 1.5217, 'octets_fr_sur_en': 1.7035, 'jaccard_8grammes': 0.0}
crime-et-chatiment               en     1201725    207273 True  en           856 1158108
crime-et-chatiment               es     1102944    177863 True  es             0 1074719
  ratios {'mots_es_sur_en': 0.8581, 'octets_es_sur_en': 0.9178, 'jaccard_8grammes': 0.0}
alice-au-pays-des-merveilles     en      151191     26646 True  en             0  144650
alice-au-pays-des-merveilles     fr      184217     29558 True  fr          1078  161790
  ratios {'mots_fr_sur_en': 1.1093, 'octets_f
… [1007 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des compteurs de structure et des artefacts

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor o,b in d['oeuvres'].items():\n    print('==',o, b.get('ratios'))\n    for l,m in b['fichiers'].items():\n        print(f\"  {l}: mots={m['mots']} … [354 caractères tronqués]`

  ```
== monte-cristo {'mots_fr_sur_en': 0.2624, 'octets_fr_sur_en': 0.2764, 'jaccard_8grammes': 0.0}
  en: mots=463433 chapitres={'chapter': 234, 'chapitre': 0, 'scene': 1} bom=False crlf=0 repl=0 mojibake=0 ctrl=0 lignes=61301 ligne_max=71 pg=(0,2627313) debut='*** START OF THE PROJECT GUTENBERG EBOOK 1184 *** / THE COUNT OF MONTE CRISTO / by Alexand'
     fin='reference is no doubt to the _Wistaria frutescens_.—Ed. / [30] The miser in Molière’s comedy of _L’Avare_.—Ed. / *** END OF THE PR'
  fr: mots=121603 chapitres={'chapter': 0, 'chapitre': 0, 'scene': 0} bom=False crlf=0 repl=0 mojibake=0 ctrl=0 lignes=16695 ligne_max=74 pg=(0,727551) debut='*** START OF THE PROJECT GUTENBERG EBOOK 17989 *** / LE COMTE DE MONTE-CRISTO / Alexandre '
     fin='inouï. / FIN DU TOME PREMIER / *** END OF THE PROJECT GUTENBERG EBOOK 17989 ***'
== romeo-et-juliette {'mots_fr_sur_en': 1.5217, 'octets_fr_sur_en': 1.7035, 'jaccard_8grammes': 0.0}
  en: mots=26011 chapitres={'chapter': 0, 'chapitre': 0, 'scene': 48} bom=False crlf=0 repl=0 mojibake=0 ctrl=0 lignes=5273 ligne_max=71 pg=(0,142522) debut='*** START OF THE PROJECT GUTENBERG EBOOK 1513 *** / THE TRAGEDY OF ROMEO AND JULIET / by W'
     fin='Than 
… [3133 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des découpages français (chapitres, préfaces, scènes)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/livres_paralleles && echo \"=== Monte-Cristo FR headings\"; grep -nE \"^[IVXLCDM]{1,6}[[:space:]]{1,4}[A-ZÀ-Ý]\" monte-cristo/fr.txt | head -8; echo \"...\"; grep -cE \"^[IVXLCDM]{1,6}[[:space:]]{1,4}[A-ZÀ-Ý]\" monte-cristo/fr.txt; … [593 caractères tronqués]`

  ```
=== Monte-Cristo FR headings
19:I  Marseille.--L'arrivée.
20:II  Le père et le fils.
21:III  Les Catalans.
22:IV  Complot.
23:V  Le repas des fiançailles.
24:VI  Le substitut du procureur du roi.
25:VII  L'interrogatoire.
26:VIII  Le château d'If.
...
31
=== EN chapter headings
117
=== Romeo FR structure
453:PERSONNAGES
510:ACTE PREMIER
513:SCÈNE I
945:SCÈNE II
1083:SCÈNE III
1246:SCÈNE IV
1453:SCÈNE V
1709:ACTE DEUXIÈME
1712:SCÈNE I
1810:SCÈNE II
2069:SCÈNE III
2195:SCÈNE IV
=== Romeo EN structure
17:ACT I
24:ACT II
33:ACT III
40:ACT IV
47:ACT V
89:SCENE. During the greater part of the Play in Verona; once, in the
121:ACT I
123:SCENE I. A public place.
=== Alice FR chapters
198:CHAPITRE PREMIER.
431:CHAPITRE II.
666:CHAPITRE III.
927:CHAPITRE IV.
1229:CHAPITRE V.
1543:CHAPITRE VI.
1888:CHAPITRE VII.
2237:CHAPITRE VIII.
2571:CHAPITRE IX.
2915:CHAPITRE X.
3184:CHAPITRE XI.
3465:CHAPITRE XII.
=== Around FR chapters
  ```

### 🤖 Assistant

⏵ Recherche des titres de chapitres du Tour du monde FR

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/livres_paralleles && sed -n '1,80p' tour-du-monde-80-jours/fr.txt | tail -40; echo \"=== grep i\"; grep -inE \"chapitre\" tour-du-monde-80-jours/fr.txt | head -10; echo \"=== romeo fr tail\"; tail -n 30 romeo-et-juliette/fr.txt | h … [198 caractères tronqués]`

  ```
Table des matières


I DANS LEQUEL PHILEAS FOGG ET PASSEPARTOUT S'ACCEPTENT RÉCIPROQUEMENT
L'UN COMME MAÎTRE, L'AUTRE COMME DOMESTIQUE

II OÙ PASSEPARTOUT EST CONVAINCU QU'IL A ENFIN TROUVE SON IDEAL

III OÙ S'ENGAGE UNE CONVERSATION QUI POURRA COUTER CHER À PHILEAS FOGG

IV DANS LEQUEL PHILEAS FOGG STUPEFIE PASSEPARTOUT, SON DOMESTIQUE

V DANS LEQUEL UNE NOUVELLE VALEUR APPARAÎT SUR LA PLACE DE LONDRES

VI DANS LEQUEL L'AGENT FIX MONTRE UNE IMPATIENCE BIEN LEGITIME

VII QUI TÉMOIGNE UNE FOIS DE PLUS DE L'INUTILITÉ DES PASSEPORTS EN
MATIÈRE DE POLICE

VIII DANS LEQUEL PASSEPARTOUT PARLE UN PEU PLUS PEUT-ÊTRE QU'IL NE
CONVIENDRAIT

IX OÙ LA MER ROUGE ET LA MER DES INDES SE MONTRENT PROPICES AUX DESSEINS
DE PHILEAS FOGG

X OÙ PASSEPARTOUT EST TROP HEUREUX D'EN ÊTRE QUITTE EN PERDANT SA
CHAUSSURE

XI OÙ PHILEAS FOGG ACHÈTE UNE MONTURE À UN PRIX FABULEUX

XII OÙ PHILEAS FOGG ET SES COMPAGNONS S'AVENTURENT À TRAVERS LES FORÊTS
DE L'INDE ET CE QUI S'ENSUIT

XIII DANS LEQUEL PASSEPARTOUT PROUVE UNE FOIS DE PLUS QUE LA FORTUNE
SOURIT AUX AUDACIEUX

XIV DANS LEQUEL PHILEAS FOGG DESCEND TOUTE L'ADMIRABLE VALLÉE DU GANGE
SANS MÊME SONGER À LA VOIR
=== gre
… [998 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du contenu réel du fichier « Pride » allemand

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && sed -n '1,60p' pride_prejudice/pride_prejudice_de.txt | tail -40; echo \"=== body sample\"; grep -n \"PRIDE AND PREJUDICE\" pride_prejudice/pride_prejudice_de.txt | head -3", "description": "Inspec … [34 caractères tronqués]`

  ```
superscripted characters are enclosed by curly brackets
      (example: M^{rs}).





PRIDE AND PREJUDICE:

A Novel.

In Three Volumes.

By the Author of "Sense and Sensibility."

VOL. I.







London:
Printed for T. Egerton,
Military Library, Whitehall.
1813.




[Illustration: Morning Dress.

_Invented by M^{rs} Bell 26 Charlotte Street Bedford Square._

_Engraved for No. 72 of La Belle Assemblee 1^{st} July 1815_]




=== body sample
28:PRIDE AND PREJUDICE:
4630:PRIDE AND PREJUDICE:
8250:PRIDE AND PREJUDICE:
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified && echo \"42671:\"; grep -c \"truth universally acknowledged\" pride_prejudice/pride_prejudice_de.txt; grep -m1 -A3 \"truth universally\" pride_prejudice/pride_prejudice_de.txt | cut -c1-200; echo \"1 … [257 caractères tronqués]`

  ```
42671:
1
It is a truth universally acknowledged, that a single man in possession
of a good fortune, must be in want of a wife.

However little known the feelings or views of such a man may be on his
1342:
1
=== 42671 sample body
"I see no occasion for that. You and the girls may go, or you may send
them by themselves, which perhaps will be still better, for as you are
as handsome as any of them, Mr. Bingley might like you the best of the
party."

"My dear, you flatter me. I certainly _have_ had my share of beauty, but
I do not pretend to be any thing extraordinary now. When a woman has
five grown up daughters, she ought to give over thinking of her own
beauty."

"In such cases, a woman has not often much beauty to think of."

"But, my dear, you must indeed go and see Mr. Bingley when he comes into
the neighbourhood."

"It is more than I engage for, I assure you."

"But consider your daughters. Only think what an establishment it would
be for one of them. Sir William and Lady Lucas are determined to go,
merely on that account, for in general you know they visit no new
comers. Indeed you must go, for it will be impossible for _us_ to visit
him, if you do not.
… [479 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Débogage du calcul de similarité entre les deux éditions de Pride

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, sqlite3, pathlib\nMOT=re.compile(r\"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*\")\ncon=sqlite3.connect('file:/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/backlog … [755 caractères tronqués]`

  ```
db 127649 ['allowance', 'and', 'loving', 'with', 'personal', 'love', 'this', 'distinction', 'applies', 'to', 'books', 'as', 'well', 'as', 'to']
de 122551 ['novel', 'in', 'three', 'volumes', 'by', 'the', 'author', 'of', 'sense', 'and', 'sensibility', 'vol', 'i', 'london', 'printed']
sizes 123596 118939 inter 112119 jacc 0.8597027972027972
sample inter ['her father not to', 'you joy if you', 'insulted me in every']
  ```

### 🤖 Assistant

⏵ Recherche d'un catalogue Gutenberg local pour les traductions manquantes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && find data/gutenberg_* -maxdepth 2 -type f \\( -name \"*.json\" -o -name \"*.csv\" -o -name \"*.tsv\" -o -name \"*.db\" \\) 2>/dev/null | head -30; echo \"=== tailles\"; du -sh data/gutenberg_* 2>/dev/null", "description": "Find local  … [37 caractères tronqués]`

  ```
data/gutenberg_corpus/collection_metadata.json
data/gutenberg_direct_corpus/direct_collection_metadata.json
data/gutenberg_massive_corpus/direct_collection_metadata.json
data/gutenberg_multilingual_corpus/multilingual_metadata.json
data/gutenberg_multilingual_verified/final_validation_results.json
data/gutenberg_multilingual_verified/multilingual_dhatu_cycle_results.json
data/gutenberg_multilingual_verified/multilingual_verified_metadata.json
data/gutenberg_multilingual_verified/perfect_reconstruction_results.json
data/gutenberg_smart_corpus/smart_collection_metadata.json
=== tailles
1,3M	data/gutenberg_corpus
2,5M	data/gutenberg_corpus_large
5,2M	data/gutenberg_direct_corpus
8,1M	data/gutenberg_massive_corpus
4,3M	data/gutenberg_multilingual_corpus
4,9M	data/gutenberg_multilingual_verified
4,0K	data/gutenberg_smart_corpus
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && ls data/gutenberg_corpus data/gutenberg_corpus_large data/gutenberg_massive_corpus data/gutenberg_multilingual_corpus 2>/dev/null | head -40", "description": "List Gutenberg corpus directories"}`

  ```
data/gutenberg_corpus:
11
1342
74
collection_metadata.json

data/gutenberg_corpus_large:
11
1342
174
35
46
74
84

data/gutenberg_massive_corpus:
11
120
1260
1342
174
2701
345
35
36
43
46
514
74
768
84
direct_collection_metadata.json

data/gutenberg_multilingual_corpus:
alice_wonderland
around_world_80_days
dracula
frankenstein
metamorphosis
multilingual_metadata.json
  ```

### 🤖 Assistant

⏵ Lecture du corpus multilingue non vérifié (candidats et langues)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_corpus && find . -type f | head -30; echo \"=== meta\"; python3 -c \"\nimport json;d=json.load(open('multilingual_metadata.json'));print(json.dumps(d,ensure_ascii=False,indent=1)[:3000])\n\"", "description": " … [48 caractères tronqués]`

  ```
./alice_wonderland/alice_wonderland_en.txt
./alice_wonderland/alice_wonderland_fr.txt
./around_world_80_days/around_world_80_days_en.txt
./around_world_80_days/around_world_80_days_es.txt
./dracula/dracula_en.txt
./dracula/dracula_fr.txt
./frankenstein/frankenstein_de.txt
./frankenstein/frankenstein_en.txt
./metamorphosis/metamorphosis_en.txt
./multilingual_metadata.json
./pride_prejudice/pride_prejudice_de.txt
./pride_prejudice/pride_prejudice_en.txt
=== meta
{
 "alice_wonderland": {
  "title": "Alice's Adventures in Wonderland",
  "author": "Lewis Carroll",
  "original_lang": "en",
  "versions": {
   "en": {
    "gutenberg_id": "11",
    "url": "https://www.gutenberg.org/files/11/11-0.txt",
    "file_path": "data/gutenberg_multilingual_corpus/alice_wonderland/alice_wonderland_en.txt",
    "content_length": 144696,
    "download_success": true
   },
   "fr": {
    "gutenberg_id": "55456",
    "url": "https://www.gutenberg.org/files/55456/55456-0.txt",
    "file_path": "data/gutenberg_multilingual_corpus/alice_wonderland/alice_wonderland_fr.txt",
    "content_length": 160824,
    "download_success": true
   },
   "de": {
    "gutenberg_id": "19778",
    "url": "https://www.gutenber
… [2265 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des textes du corpus multilingue non vérifié — traductions peut-être récupérables

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_corpus && python3 - <<'PY'\nimport pathlib, re\nSTOP={'en':set('the of and to in that is was he his it with as for her she had you not'.split()),\n'fr':set('le la les de des et un une que qui dans pour est il  … [874 caractères tronqués]`

  ```
alice_wonderland/alice_wonderland_en.txt                  151191 [en 0.29] ?                                             | *** START OF THE PROJECT GUTENBERG EBOOK 11 *** [Illustration] Alice’s Adventures in Wonderland
alice_wonderland/alice_wonderland_fr.txt                  164205 [fr 0.25] ?                                             | *** START OF THE PROJECT GUTENBERG EBOOK 55456 *** Au lecteur Cette version électronique reproduit d
around_world_80_days/around_world_80_days_en.txt          383991 [en 0.29] ?                                             | *** START OF THE PROJECT GUTENBERG EBOOK 103 *** [Illustration] Around the World in Eighty Days
around_world_80_days/around_world_80_days_es.txt          403726 [en 0.29] Around the World in Eighty Days              | ﻿The Project Gutenberg eBook of Around the World in Eighty Days This ebook is for the use of anyone 
dracula/dracula_en.txt                                    870683 [en 0.29] ?                                             | *** START OF THE PROJECT GUTENBERG EBOOK 345 *** DRACULA _by_
dracula/dracula_fr.txt                                     87700 [en 0.27] Vocations Explained                          | The Pr
… [1178 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de l'identité des derniers fichiers et des doublons français

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_corpus && head -c 1200 frankenstein/frankenstein_de.txt | tr '\\n' ' ' | cut -c1-600; echo; grep -m2 -E \"^(Title|Author|Language):\" frankenstein/frankenstein_de.txt; echo \"=== alice fr dup\"; python3 - <<'P … [667 caractères tronqués]`

  ```
*** START OF THE PROJECT GUTENBERG EBOOK 46762 ***  Note: Project Gutenberg also has an HTML version of this       file which includes the original illustrations.       See 46762-h.htm or 46762-h.zip:       (http://www.gutenberg.org/files/46762/46762-h/46762-h.htm)       or       (http://www.gutenberg.org/files/46762/46762-h.zip)         Images of the original pages are available through       Internet Archive. See       https://archive.org/details/bessieherfriends00math      BESSIE AND HER FRIENDS         *      *      *      *      *      *  _BOOKS BY JOANNA H. MATHEWS

=== alice fr dup
mots 26409 29558 jacc 0.8949 contenu 0.9993
  ```

### 🤖 Assistant

⏵ Comptage précis des chapitres et scènes des paires

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/livres_paralleles && python3 - <<'PY'\nimport re,pathlib\ndef cnt(p,pat,flags=re.M):\n    t=pathlib.Path(p).read_text()\n    return len(re.findall(pat,t,flags))\nprint('MC fr titres romains (I  Titre):', cnt('monte-cristo/fr.txt',  … [1911 caractères tronqués]`

  ```
MC fr titres romains (I  Titre): 62
MC fr FIN TOME: True
MC en Chapter headings: 117
MC en chapters max: 117
Romeo en ACT: 10 SCENE: 24
Romeo fr ACTE: 5 SCÈNE: 24
Alice fr CHAPITRE: 12 en CHAPTER: 12
Tour fr romain seul ou titre: 74 en CHAPTER: 37
Crime en CHAPTER: 39
Crime es romain seul: 40
Crime es CAPITULO: 0
Romeo fr préface mots: 3871 pièce mots: 32712 total 39582
Romeo en préambule mots: 443 pièce mots: 25561 total 26011
  ```

### 🤖 Assistant

⏵ Écriture de l'analyseur des deux listes « 11 livres » et des doublons

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"analyser_onze.py — les deux listes « 11 livres », les identités, les doublons.\n\n1. Wikisource : les 11 livres français du manifeste (octets, mots, sha256, UTF-8).\n2. Gutenberg « vérifié » : les 11 fichiers déclarés, leur identité réelle (titre,\n   auteu … [11499 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/analyser_onze.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de l'analyse des identités et des doublons

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 600 python3 work/livres_paralleles/analyser_onze.py --ecrire 2>&1 | tail -30", "description": "Run identity and duplication analysis"}`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 7 vrais, 4 faux
  FAUX pride_prejudice/pride_prejudice_en.txt → en | *** START OF THE PROJECT GUTENBERG EBOOK 1342 *** [Illustration: GEORGE ALLEN PU
  FAUX dracula/dracula_fr.txt → en | Vocations Explained: Matrimony, Virginity, the Religious State and the Priesthoo
  FAUX metamorphosis/metamorphosis_de.txt → en | Library Work with Children
  FAUX pride_prejudice/pride_prejudice_de.txt → en | *** START OF THE PROJECT GUTENBERG EBOOK 42671 *** Note: Project Gutenberg also 
doublons : {'alice_en_db_vs_verifie': 3, 'alice_fr_multi_vs_verifie': 2, 'pride_en_db_vs_verifie': 3, 'pride_faux_de_est_anglais': 0, 'romeo_en_vs_oeuvres_completes': 3}
monte-cristo : {'chapitres_en': 117, 'chapitres_fr': 31, 'mots_en': 463433, 'mots_fr': 121603, 'mots_en_chapitres_1_31': 189, 'ratio_fr_sur_en_1_31': 643.4021, 'fin_tome_1': True}
miserables : {'fr_tomes_IV_V_mots': 222530, 'es_tome_2_mots': 265146, 'ratio_es_sur_fr': 1.1915, 'statut': "candidat non retenu : le découpage (2 tomes ES contre 2 tomes FR IV-V) n'est p
… [12 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Débogage du faux « Pride » allemand et du découpage Monte-Cristo

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && python3 - <<'PY'\nimport re, sqlite3, pathlib\nMOT=re.compile(r\"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*\")\ncon=sqlite3.connect('file:research/data/mass_ingestion/backlog_gutenberg_en.db?mode=ro',uri=True); con.text_fa … [853 caractères tronqués]`

  ```
127649 122551
1000 False | its solace was visiting and news chapter ii mr bennet was among
10000 True | immediately before them restored elizabeth to the enjoyment of all her original
30000 True | to pay my respects to him which i am now going to
60000 True | for explaining it so fully my faults according to this calculation are
90000 True | attempt to oppose it for they knew that she had not prudence
110000 True | advantageously in many respects but when they see as i trust they
top a [('the', 4663), ('to', 4300), ('of', 3845), ('and', 3755), ('her', 2284)]
top b [('the', 4344), ('to', 4138), ('of', 3636), ('and', 3589), ('her', 2224)]
elizabeth 605 596 darcy 385 374
  ```

### 🤖 Assistant

⏵ Correction des tests d'identité et de recopie

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re,pathlib\np=pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/pride_prejudice/pride_prejudice_de.txt').read_text()\nfor needle in ('PRIDE AND PREJUDICE','Jane … [371 caractères tronqués]`

  ```
PRIDE AND PREJUDICE 741
Jane Austen -1
Austen -1
en PRIDE AND PREJUDICE 34304
en Jane Austen 676
en Austen 681
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\ns=s.replace('''    positions = [len(a) // 6, len(a) // 2, len(a) - n - 10]''','''    positions = [len(a) // 4, len(a) // 2, … [3394 caractères tronqués]`

  ```
patché
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/analyser_onze.py", line 249, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/analyser_onze.py", line 168, in main
    "debut": debut[:220],
             ^^^^^
NameError: name 'debut' is not defined
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\ns=s.replace('''            \"oeuvre_identifiee\": oeuvre_ok, \"langue_conforme\": langue_ok,\n            \"verdict\": verd … [425 caractères tronqués]`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 8 vrais, 3 faux
doublons : {'alice_en_db_vs_verifie': 3, 'alice_fr_multi_vs_verifie': 3, 'pride_en_db_vs_verifie': 3, 'pride_faux_de_est_anglais': 0, 'romeo_en_vs_oeuvres_completes': 3}
monte-cristo : {'chapitres_en': 117, 'chapitres_fr': 31, 'mots_en': 463433, 'mots_fr': 121603, 'mots_en_chapitres_1_31': 119845, 'ratio_fr_sur_en_1_31': 1.0147, 'fin_tome_1': True}
miserables : {'fr_tomes_IV_V_mots': 222530, 'es_tome_2_mots': 265146, 'ratio_es_sur_fr': 1.1915, 'statut': "candidat non retenu : le découpage (2 tomes ES contre 2 tomes FR IV-V) n'est pas vérifié"}
  ```

### 🤖 Assistant

⏵ Débogage du test de recopie sur les deux éditions de Pride

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, re, sqlite3, pathlib\nsys.path.insert(0,'work/livres_paralleles')\nimport analyser_onze as A\nfake=pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/pride_ … [538 caractères tronqués]`

  ```
122551 127649
30637 False | she felt capable under such circumstances of endeavouring even to
   80 mots: False | 20 mots: False
61275 False | the growth of only a few weeks could bear no
   80 mots: False | 20 mots: True
91913 False | he was declared to be in debt to every tradesman
   80 mots: False | 20 mots: True
{'teste': True, 'n_mots': 800, 'blocs': [{'position': 30637, 'present': False}, {'position': 61275, 'present': False}, {'position': 91913, 'present': False}], 'presents': 0}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\nold='''def blocs_presents(petit: str, grand: str, n: int = 800) -> dict:\n    \"\"\"Recopie : trois blocs de n mots du peti … [1967 caractères tronqués]`

  ```
patché
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 8 vrais, 3 faux
doublons : {'alice_en_db_vs_verifie': (1.0, 1.0), 'alice_fr_multi_vs_verifie': (0.8944, 0.9992), 'pride_en_db_vs_verifie': (1.0, 1.0), 'pride_faux_de_est_anglais': (0.7452, 0.8717), 'romeo_en_vs_oeuvres_completes': (0.0269, 0.9988)}
monte-cristo : {'chapitres_en': 117, 'chapitres_fr': 31, 'mots_en': 463433, 'mots_fr': 121603, 'mots_en_chapitres_1_31': 119845, 'ratio_fr_sur_en_1_31': 1.0147, 'fin_tome_1': True}
miserables : {'fr_tomes_IV_V_mots': 222530, 'es_tome_2_mots': 265146, 'ratio_es_sur_fr': 1.1915, 'statut': "candidat non retenu : le découpage (2 tomes ES contre 2 tomes FR IV-V) n'est pas vérifié"}
  ```

### 🤖 Assistant

⏵ Recherche du brief de la session parente pour définir les « 11 livres »

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/ && grep -n \"11 livres\\|livres\\|Wikisource\\|Gutenberg\" journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/*.md | head -30", "description": "Inspect parent session diges … [27 caractères tronqués]`

  ```
digest.md
rapport.md
session.v4.jsonl.zstd
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:12057:⏵ Deux vrais défauts : le produit de premiers dépasse la limite Python (4300 chiffres) et le timeout 60 s coupe les gros livres. Je corrige et je parallélise l'extraction
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:12135:⏵ L'ETA initial (18 h 47) est dominé par la signature anglaise des livres entiers : j'échantillonne l'anglais à 20 000 caractères (déclaré) et je relance
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:12184:`[00001/17535] … · ? · 0 ms · ⚠️ texte vide · reste ~18 h 50`. Le premier ETA (18 h 47) est **biaisé** par les livres d'informatique lourds du début et par la signature anglaise des livres entiers : l'anglais est désormais signé sur les **20 000 premiers caractères** (l'échantillon, **déclaré** dans l'annotation), ce qui ramène l'estimé vers **2 à 5 h** une fois la moyenne mobile stabilisée.
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:12189:- Deux défauts corrigés en route : la **limite Python de 4 300 chiffres** sur le produit de premiers des livres (`sys.set_int_max_str_digits(0)`, dans `rsn_c
… [6632 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle systématique des langues et des auteurs dans les 4 bases

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"controler_bases.py — contrôler les 4 bases Gutenberg : langue réelle, UTF-8, paires.\n\nPour chaque ligne : octets, mots, validité UTF-8, langue détectée par mots-outils.\nPuis : auteurs présents dans ≥ 2 bases (candidats de paires) et recoupement des titre … [8060 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/controler_bases.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du contrôle des bases

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 python3 work/livres_paralleles/controler_bases.py --ecrire 2>&1 | tail -40", "description": "Run database language and author control"}`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
total : {"fichiers": 4, "lignes": 44, "lignes_avec_texte": 43, "lignes_en_echec": 1, "mots": 6596315, "octets_textes": 40322092, "octets_fichiers": 50700288, "utf8_invalides": 0, "langues_declarees": ["de", "en", "es", "fr"], "langues_detectees": ["de", "en", "es", "fr"]}
  en: 13 lignes, 2903871 mots, 16605188 o, langues conformes 13/13, statuts ['v14_decomposed']
  fr: 11 lignes, 941147 mots, 6024725 o, langues conformes 10/11, statuts ['download_failed', 'v14_decomposed']
    DÉSACCORD pg26296 déclaré fr détecté en — Les mille et une nuits, tome premier
  es: 10 lignes, 1563349 mots, 9484359 o, langues conformes 10/10, statuts ['v14_decomposed']
  de: 10 lignes, 1187948 mots, 8207820 o, langues conformes 10/10, statuts ['v14_decomposed']
auteurs multi-bases : ['shakespeare', 'dumas', 'dostoyevsky']
   shakespeare {'en': ['The Complete Works of William Shakespeare', 'Romeo and Juliet'], 'fr': ['Roméo et Juliette: Tragédie']}
   dumas {'en': ['The Count of Monte Cristo'], 'fr': ['Les trois mousquetaires', 'Le comte de Monte-Cristo, Tome I']}
   dostoyevsky {'en': ['Crime and Punishment'], 'es': 
… [238 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche locale des traductions manquantes et test réseau final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Panini && for d in data/gutenberg_*; do echo \"== $d\"; ls \"$d\" 2>/dev/null | head -20; done", "description": "List all Gutenberg corpus work directories"}`

  ```
== data/gutenberg_corpus
11
1342
74
collection_metadata.json
== data/gutenberg_corpus_large
11
1342
174
35
46
74
84
== data/gutenberg_direct_corpus
1260
1342
174
2701
35
43
514
84
direct_collection_metadata.json
== data/gutenberg_massive_corpus
11
120
1260
1342
174
2701
345
35
36
43
46
514
74
768
84
direct_collection_metadata.json
== data/gutenberg_multilingual_corpus
alice_wonderland
around_world_80_days
dracula
frankenstein
metamorphosis
multilingual_metadata.json
pride_prejudice
== data/gutenberg_multilingual_verified
alice_wonderland
around_world_80_days
dracula
final_validation_results.json
frankenstein
metamorphosis
multilingual_dhatu_cycle_results.json
multilingual_verified_metadata.json
perfect_reconstruction_results.json
pride_prejudice
VALIDATION_FINALE_RAPPORT.md
== data/gutenberg_smart_corpus
smart_collection_metadata.json
  ```

- **bash** `{"command": "curl -sS -I --max-time 8 https://www.gutenberg.org/ 2>&1 | head -5; echo \"exit=$?\"; getent hosts www.gutenberg.org | head -2; env | grep -i proxy | head", "description": "Test Gutenberg network reachability"}`

  ```
HTTP/2 503 
retry-after: 21600
cache-control: no-store
content-length: 913
content-type: text/html; charset=utf-8
exit=0
2610:28:3090:3000:0:bad:cafe:47 gutenberg.org www.gutenberg.org
  ```

### 🤖 Assistant

⏵ Mesure des artefacts de nettoyage dans les 11 livres Wikisource

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\nold='''        onz[\"livres\"].append({\n            \"livre\": x[\"livre\"], \"fichier\": x[\"fichier\"], \"pages\": x[\"p … [2274 caractères tronqués]`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 8 vrais, 3 faux
doublons : {'alice_en_db_vs_verifie': (1.0, 1.0), 'alice_fr_multi_vs_verifie': (0.8944, 0.9992), 'pride_en_db_vs_verifie': (1.0, 1.0), 'pride_faux_de_est_anglais': (0.7452, 0.8717), 'romeo_en_vs_oeuvres_completes': (0.0269, 0.9988)}
monte-cristo : {'chapitres_en': 117, 'chapitres_fr': 31, 'mots_en': 463433, 'mots_fr': 121603, 'mots_en_chapitres_1_31': 119845, 'ratio_fr_sur_en_1_31': 1.0147, 'fin_tome_1': True}
total 8756698 1379587 cohérent True utf8 ko []
Livre:Balzac Le Père Goriot 1910.djvu             559199    89848 {}=    0 [[]]=    0 Page:   0 center|   0 px   0 courts 0.07
Livre:Dumas - Les Trois Mousquetaires - 1849.    1381699   218287 {}=    0 [[]]=    0 Page:   0 center|   0 px   0 courts 0.05
Livre:Flaubert - Madame Bovary, Conard, 1910.    1094023   170940 {}=    0 [[]]=    0 Page:   0 center|   0 px   0 courts 0.04
Livre:Hugo - Les Misérables Tome IV (1890).dj     754310   118595 {}=    0 [[]]=    0 Page:   0 center|   0 px   0 courts 0.09
Livre:Hugo - Les Misérables To
… [858 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des sommes, des empreintes et des doublons exacts

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\ntb=tw=0\nfor o,b in d['oeuvres'].items():\n    ob=sum(m['octets'] for m in b['fichiers'].values()); wb=sum(m['mots'] for m in b['fichiers'].values()) … [1108 caractères tronqués]`

  ```
monte-cristo                     3454006 o    585036 mots  {'mots_fr_sur_en': 0.2624, 'octets_fr_sur_en': 0.2764, 'jaccard_8grammes': 0.0}
romeo-et-juliette                 390664 o     65593 mots  {'mots_fr_sur_en': 1.5217, 'octets_fr_sur_en': 1.7035, 'jaccard_8grammes': 0.0}
crime-et-chatiment               2304669 o    385136 mots  {'mots_es_sur_en': 0.8581, 'octets_es_sur_en': 0.9178, 'jaccard_8grammes': 0.0}
alice-au-pays-des-merveilles      335408 o     56204 mots  {'mots_fr_sur_en': 1.1093, 'octets_fr_sur_en': 1.2184, 'jaccard_8grammes': 0.0}
tour-du-monde-80-jours            846207 o    134256 mots  {'mots_fr_sur_en': 1.1145, 'octets_fr_sur_en': 1.2037, 'jaccard_8grammes': 0.0}
TOTAL 5 paires 7330954 o 1226225 mots
alice en sha égaux True a3a27f8edbf7fcd9
11 fichiers 4971082 o ; vrais 3368531
  vrai                         alice_wonderland/alice_wonderland_en.txt      en   151191 *** START OF THE PROJECT GUTENBERG EBOOK 11 *** [Illustratio
  vrai                         alice_wonderland/alice_wonderland_fr.txt      fr   184217 Aventures d'Alice au pays des merveilles
  vrai                         around_world_80_days/around_world_80_days_en.txt en   383991 *** START OF TH
… [1353 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction des verdicts nuancés et extraction du tableau de qualité

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\nold='''    d[\"doublons_recopie\"] = doublons'''\nnew='''    d[\"doublons_recopie\"] = doublons\n    # Nuance de verdict :  … [1106 caractères tronqués]`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 8 vrais, 3 faux
doublons : {'alice_en_db_vs_verifie': (1.0, 1.0), 'alice_fr_multi_vs_verifie': (0.8944, 0.9992), 'pride_en_db_vs_verifie': (1.0, 1.0), 'pride_faux_de_est_anglais': (0.7452, 0.8717), 'romeo_en_vs_oeuvres_completes': (0.0269, 0.9988), 'around_es_vs_around_en': (0.9539, 0.954)}
monte-cristo : {'chapitres_en': 117, 'chapitres_fr': 31, 'mots_en': 463433, 'mots_fr': 121603, 'mots_en_chapitres_1_31': 119845, 'ratio_fr_sur_en_1_31': 1.0147, 'fin_tome_1': True}
miserables : {'fr_tomes_IV_V_mots': 222530, 'es_tome_2_mots': 265146, 'ratio_es_sur_fr': 1.1915, 'statut': "candidat non retenu : le découpage (2 tomes ES contre 2 tomes FR IV-V) n'est pas vérifié"}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nprint(\"oeuvre/lang bytes words BOM CRLF repl mojibake ctrl pg_start pg_end header footer sha8 annonce\")\nfor o,b in d['oeuvres'].items():\n    for  … [548 caractères tronqués]`

  ```
oeuvre/lang bytes words BOM CRLF repl mojibake ctrl pg_start pg_end header footer sha8 annonce
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
ValueError: Sign not allowed in string format specifier
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor o,b in d['oeuvres'].items():\n    for l,m in b['fichiers'].items():\n        print(f\"{o}/{l:3s} {m['octets']:9d} {m['mots']:8d} bom={int(m['bom' … [382 caractères tronqués]`

  ```
monte-cristo/en    2706052   463433 bom=0 crlf=    0 repl=0 moji=0 ctrl=0 pg=(0,2627313) h=0 f=48 sha=a8d3b3bb ann=460989
monte-cristo/fr     747954   121603 bom=0 crlf=    0 repl=0 moji=0 ctrl=0 pg=(0,727551) h=0 f=49 sha=8873f847 ann=121597
romeo-et-juliette/en     144501    26011 bom=0 crlf=    0 repl=0 moji=0 ctrl=0 pg=(0,142522) h=0 f=48 sha=754d169a ann=25976
romeo-et-juliette/fr     246163    39582 bom=0 crlf= 5395 repl=0 moji=0 ctrl=0 pg=(1009,222162) h=1009 f=18800 sha=dec49c92 ann=38298
crime-et-chatiment/en    1201725   207273 bom=0 crlf=22448 repl=0 moji=0 ctrl=0 pg=(856,1158108) h=856 f=18803 sha=d1391209 ann=206549
crime-et-chatiment/es    1102944   177863 bom=0 crlf=21313 repl=0 moji=0 ctrl=0 pg=(0,1074719) h=0 f=50 sha=84d75e38 ann=176258
alice-au-pays-des-merveilles/en     151191    26646 bom=0 crlf=    0 repl=0 moji=0 ctrl=0 pg=(0,144650) h=0 f=46 sha=a3a27f8e ann=26543
alice-au-pays-des-merveilles/fr     184217    29558 bom=1 crlf= 4142 repl=0 moji=0 ctrl=0 pg=(1078,161790) h=1078 f=18858 sha=f400b76b ann=None
tour-du-monde-80-jours/en     383991    63492 bom=0 crlf= 7934 repl=0 moji=0 ctrl=0 pg=(0,377173) h=0 f=48 sha=a7396504 ann=None
tour-du-monde-80-jours/fr 
… [382 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération des tableaux du rapport à partir du JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' > work/livres_paralleles/tableaux.md\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nprint(\"### A. Les 44 lignes des 4 bases\\n\")\nfor lang in ('en','fr','es','de'):\n    b=d['controle_bases']['b … [2597 caractères tronqués]`

  ```
### A. Les 44 lignes des 4 bases


**en** — 13 lignes, 2,903,871 mots, 16,605,188 o

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| The Complete Works of William Shakespeare | Shakespeare  William | 964 752 | 963 478 | v14_decomposed |
| The Count of Monte Cristo | Dumas  Alexandre | 463 433 | 460 989 | v14_decomposed |
| Middlemarch | Eliot  George | 321 646 | 319 407 | v14_decomposed |
| The City of God  Volume I | Augustine  of Hippo  Saint | 232 327 | 231 188 | v14_decomposed |
| Moby Dick; Or  The Whale | Melville  Herman | 214 425 | 212 814 | v14_decomposed |
| Crime and Punishment | Dostoyevsky  Fyodor | 207 273 | 206 549 | v14_decomposed |
| Pride and Prejudice | Austen  Jane | 127 649 | 127 377 | v14_decomposed |
| The Adventures of Sherlock Holmes | Doyle  Arthur Conan | 107 819 | 107 562 | v14_decomposed |
| Frankenstein; or  the modern prometheus | Shelley  Mary Wollstonecraft | 75 158 | 75 060 | v14_decomposed |
| The Blue Castle: a novel | Montgomery  L. M. (Lucy Maud) | 69 490 | 68 292 | v14_decomposed |
| A Room with a View | Forster  E. M. (Edward Morgan) | 67 242 | 66 617 | v14_decomposed |
| Alice's Adventures in Wonderland | C
… [172 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY' > work/livres_paralleles/tableaux.md\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\ndef n(x): return f\"{x:,}\".replace(\",\", \" \") if isinstance(x,int) else str(x)\nprint(\"### A. Les 44 lignes … [2198 caractères tronqués]`

  ```
### A. Les 44 lignes des 4 bases


**en** — 13 lignes, 2 903 871 mots, 16 605 188 o

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| The Complete Works of William Shakespeare | Shakespeare, William | 964 752 | 963 478 | v14_decomposed |
...
| Romeo and Juliet | Shakespeare, William | 26 011 | 25 976 | v14_decomposed |

**fr** — 11 lignes, 941 147 mots, 6 024 725 o

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Les trois mousquetaires | Dumas, Alexandre | 220 491 | 225 175 | v14_decomposed |
| L'île mystérieuse | Verne, Jules | 194 473 | 196 365 | v14_decomposed |
| Le comte de Monte-Cristo, Tome I | Dumas, Alexandre | 121 603 | 121 597 | v14_decomposed |
| Le Fantôme de l'Opéra | Leroux, Gaston | 101 212 | 100 981 | v14_decomposed |
| Voyage au Centre de la Terre | Verne, Jules | 70 033 | 70 092 | v14_decomposed |
  ```

### 🤖 Assistant

⏵ Derniers chiffres avant rédaction : mots des fichiers vérifiés et contrôles d'encodage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor rel,m in d['onze_gutenberg_verifie']['fichiers'].items():\n    print(f\"{m['verdict']:32s} {rel:45s} {m['octets']:8d} o {m['mots']:8d} mots\")\np … [1023 caractères tronqués]`

  ```
vrai                             alice_wonderland/alice_wonderland_en.txt        151191 o    26646 mots
vrai                             alice_wonderland/alice_wonderland_fr.txt        184217 o    29558 mots
vrai                             around_world_80_days/around_world_80_days_en.txt   383991 o    63492 mots
vrai                             around_world_80_days/around_world_80_days_fr.txt   462216 o    70764 mots
vrai                             frankenstein/frankenstein_en.txt                421633 o    75158 mots
vrai                             metamorphosis/metamorphosis_en.txt              142017 o    25266 mots
vrai                             dracula/dracula_en.txt                          870683 o   161624 mots
vrai                             pride_prejudice/pride_prejudice_en.txt          752583 o   127649 mots
autre œuvre                      dracula/dracula_fr.txt                           87871 o    14646 mots
autre œuvre                      metamorphosis/metamorphosis_de.txt              809302 o   137595 mots
même œuvre, mauvaise langue (anglais) pride_prejudice/pride_prejudice_de.txt          705378 o   122551 mots
somme vrais 3368531
somme faux 1602551
rempla
… [835 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation du caractère de contrôle unique dans les bases

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor lang,b in d['controle_bases']['bases'].items():\n    for x in b['lignes']:\n        if x['controles'] or x['remplacement'] or x['mojibake']:\n    … [177 caractères tronqués]`

  ```
de pg24746 Reise in die Aequinoctial-Gegenden des neuen Conti ctrl 1 repl 0 moji 0
  ```

### 🤖 Assistant

⏵ Rédaction du rapport

- **write** `{"content": "# D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction\n\n> **Ligne de roadmap** : D (les données) · **Date** : 2026-12-01 · **Verdict** : **5 paires réelles**\n> extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note\n> d'ingest … [22091 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction des empreintes Wikisource et des comptes de livres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor x in d['onze_wikisource']['livres']:\n    print(x['livre'][:60], x['sha256'][:8])\nprint('pages', sum(x['pages'] for x in d['onze_wikisource']['l … [162 caractères tronqués]`

  ```
Livre:Balzac Le Père Goriot 1910.djvu 39218270
Livre:Dumas - Les Trois Mousquetaires - 1849.pdf 27658528
Livre:Flaubert - Madame Bovary, Conard, 1910.djvu 9736ff62
Livre:Hugo - Les Misérables Tome IV (1890).djvu b4f92b62
Livre:Hugo - Les Misérables Tome V (1890).djvu e51d5560
Livre:Le Rouge et le Noir.djvu d1f0afed
Livre:Maupassant Bel-ami.djvu 153514f6
Livre:Sand - La Mare au Diable.djvu 1d3ef2d9
Livre:Verne - Le Tour du monde en quatre-vingts jours.djvu 64e28739
Livre:Verne - Vingt mille lieues sous les mers.djvu 94ccadf4
Livre:Zola - Germinal.djvu 12a90967
pages 5188
json size 114449
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, json\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\nrempl={\n '`2b9b29f9`':'`39218270`',\n '`6b0c0f7c`':'`27658528`',\n '`c0f1e0b2`':'`9736ff62`',\n '`1d5a3c3e`':'`b4f92b62 … [1334 caractères tronqués]`

  ```
ok
4:> extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note
165:| Balzac — Le Père Goriot (1910) | 358 | 559 199 | 89 848 | oui | `39218270` |
211:  **7 330 954 octets** n'est pas 7,33 Mo de contenu unique : Alice EN et Orgueil EN sont déjà dans la
326:Total `data/livres_paralleles/` : **7 330 954 octets** (7,0 Mio), 10 fichiers. **Aucun fichier > 100 Mo.**
  ```

### 🤖 Assistant

⏵ Ajout de l'annexe des 44 œuvres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nd=json.load(open('reports/livres-paralleles.json'))\ndef n(x): return f\"{x:,}\".replace(\",\", \" \")\nout=[]\nfor lang in ('en','fr','es','de'):\n    b=d['controle_bases']['bases'][lang]\n    … [715 caractères tronqués]`

  ```
lignes ajoutées 56
| Historia de la literatura y del arte dramático en España, tomo II | Schack, Adolf Friedrich von | 104 306 | 103 805 | v14_decomposed |
| Insolación y Morriña (Dos historias amorosas) | Pardo Bazán, Emilia, condesa de | 87 222 | 86 496 | v14_decomposed |
| La cuerda del ahorcado: Últimas aventuras de Rocambole: I El Loco de Bedlam | Ponson du Terrail | 77 432 | 77 324 | v14_decomposed |
| Andanzas y visiones españolas | Unamuno, Miguel de | 77 515 | 76 958 | v14_decomposed |
| Cuentos de amor | Pardo Bazán, Emilia, condesa de | 64 126 | 63 640 | v14_decomposed |

**de** — 10 lignes, 1 187 948 mots, 8 207 820 octets

| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Buddenbrooks: Verfall einer Familie | Mann, Thomas | 233 243 | 237 626 | v14_decomposed |
| Die Traumdeutung | Freud, Sigmund | 216 887 | 217 622 | v14_decomposed |
| Der Zauberberg. Zweiter Band | Mann, Thomas | 162 431 | 164 270 | v14_decomposed |
| Der Zauberberg. Erster Band | Mann, Thomas | 149 889 | 151 380 | v14_decomposed |
| Der Marquis de Sade und seine Zeit. | Bloch, Iwan | 136 320 | 136 030 | v14_decomposed |
| Reise in die Aequinoctial-Gegenden des neuen C
… [524 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relecture ciblée : liens relatifs et formulations Monte-Cristo

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\ns=s.replace(\"[la diversité Wikisource](../reports/rapport-diversite-wikisource.md)\",\"[la diversité Wikisource](rapport-dive … [1110 caractères tronqués]`

  ```
ok
69:**31 chapitres**, et se termine par « **FIN DU TOME PREMIER** ». Le bloc anglais qui précède le chapitre 32 pèse **119 845 mots** ; le rapport français / anglais
331:- [la diversité Wikisource](rapport-diversite-wikisource.md) (les 11 livres français) ;
332:- [le protocole de date](rapport-protocole-date.md) (les 11 œuvres communes Panini — autre
334:- [la campagne toutes-langues](toutes-langues/046-46-deuxieme-uvre-parallele-et-deuxieme-coup.md)
  ```

### 🤖 Assistant

⏵ Vérification des sections 3 et 12 et validation du JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '55,95p' reports/rapport-livres-paralleles.md", "description": "Read section 3 of report"}`

  ```
## 3. Les 3 paires de la note d'ingestion — vérifiées

| œuvre | langues | octets | mots | ratio de mots | structure | verdict |
|---|---|---|---:|---:|---|---|
| Monte-Cristo | en/fr | 3 454 006 | 585 036 | fr/en **0,262** | **117** ch. (en) / **31** ch. (fr) ; le FR finit « FIN DU TOME PREMIER » | **partielle** : le FR couvre les ch. 1–31 |
| Roméo et Juliette | en/fr | 390 664 | 65 593 | fr/en **1,522** (1,28 hors préface) | 5 actes, **24 scènes** des deux côtés | complète ; préface FR de 3 871 mots à retirer |
| Crime et Châtiment | en/es | 2 304 669 | 385 136 | es/en **0,858** | **39** ch. (en) / **40** (es) | complète ; le découpage ES a un chapitre de plus |
| Alice au pays des merveilles | en/fr | 335 408 | 56 204 | fr/en **1,109** | 12 ch. / 12 | complète |
| Le Tour du monde en 80 jours | en/fr | 846 207 | 134 256 | fr/en **1,115** | 37 ch. / 37 | complète |
| **total** | | **7 330 954** | **1 226 225** | | | **5 paires** |

### 3.1 Monte-Cristo : la paire est partielle, et c'est mesuré

Le texte anglais compte **463 433 mots** et **117 chapitres** ; le français **121 603 mots** et
**31 chapitres**, et se termine par « **FIN DU TOME PREMIER** ». Le bloc anglais qui précèd
… [1737 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib, re\nd=json.load(open('reports/livres-paralleles.json'))\nprint('clés:', list(d))\nprint('5 paires:', len(d['oeuvres']), 'fichiers:', sum(len(b['fichiers']) for b in d['oeuvres'].values()))\npri … [1003 caractères tronqués]`

  ```
clés: ['date', 'methode', 'oeuvres', 'corpus_verifie_non_retenu', 'doublons', 'inventaire_bases', 'onze_wikisource', 'onze_gutenberg_verifie', 'doublons_recopie', 'monte_cristo_couverture', 'candidat_miserables', 'multilingue_non_verifie', 'controle_bases']
5 paires: 5 fichiers: 10
total octets paires: 7330954
total mots paires: 1226225
wikisource: 11 8756698 1379587 True
gutenberg: 11 8 3
multi: {'around_world_80_days/around_world_80_days_es.txt': 'même œuvre, mauvaise langue (anglais)', 'frankenstein/frankenstein_de.txt': 'faux'}
bases: {'fichiers': 4, 'lignes': 44, 'lignes_avec_texte': 43, 'lignes_en_echec': 1, 'mots': 6596315, 'octets_textes': 40322092, 'octets_fichiers': 50700288, 'utf8_invalides': 0, 'langues_declarees': ['de', 'en', 'es', 'fr'], 'langues_detectees': ['de', 'en', 'es', 'fr']}
lien ../docs/archive/note-ingestion-corpus.md OK
lien rapport-diversite-wikisource.md OK
lien rapport-protocole-date.md OK
lien toutes-langues/046-46-deuxieme-uvre-parallele-et-deuxieme-coup.md OK
  ```

### 🤖 Assistant

⏵ Contrôle des chiffres du corpus non vérifié

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nfor k,v in d['multilingue_non_verifie'].items():\n    print(k, v['octets'], v['mots'], v['langue_detectee'], v['verdict'], v['titre_entete'])\nprint( … [237 caractères tronqués]`

  ```
around_world_80_days/around_world_80_days_es.txt 403726 66613 en même œuvre, mauvaise langue (anglais) Around the World in Eighty Days
frankenstein/frankenstein_de.txt 340534 62668 en faux None
doublons around {'teste': True, 'n': 10, 'n_grammes_a': 66288, 'n_grammes_b': 63248, 'jaccard': 0.9539, 'contenance_petit_dans_grand': 0.954}
189:  § 8.3). Les 8 autres n'ont **aucune** contrepartie locale.
231:(*Les Misérables*), **8 traductions anglaises ne sont pas téléchargées** (Les Trois Mousquetaires,
236:### 8.2 Si ce sont les 11 fichiers Gutenberg « vérifiés » — **4 traductions manquent, 3 fichiers sont faux**
275:1. **Re-télécharger** les 4 traductions quand Gutenberg revient (503, 6 h), avec un **contrôle de
  ```

### 🤖 Assistant

⏵ Ajout d'un README de provenance et du verdict « autre œuvre »

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('work/livres_paralleles/analyser_onze.py')\ns=p.read_text()\nold='''            \"oeuvre_identifiee\": oeuvre,\n            \"verdict\": \"vrai\" if (oeuvre and m[\"langue_detectee\"]  … [740 caractères tronqués]`

  ```
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-paralleles.json
wikisource : 11 livres, 8756698 o, 1379587 mots, cohérent = True
gutenberg vérifié : 11 fichiers, 8 vrais, 3 faux
{'around_world_80_days/around_world_80_days_es.txt': 'même œuvre, mauvaise langue (anglais)', 'frankenstein/frankenstein_de.txt': 'autre œuvre'}
taille json 114457
  ```

### 🤖 Assistant

⏵ Écriture du README de provenance et mise à jour de la taille du JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nd=json.load(open('reports/livres-paralleles.json'))\ndef n(x): return f\"{x:,}\".replace(',', ' ')\nL=[]\nL.append(\"# Livres parallèles — les 10 textes extraits\\n\")\nL.append(\"> **Date** :  … [3471 caractères tronqués]`

  ```
README écrit 31 lignes
rapport mis à jour
# Livres parallèles — les 10 textes extraits

> **Date** : 2026-12-01. Textes **bruts** : les octets de la source sont écrits tels quels,
> sans normalisation ; les en-têtes et pieds Project Gutenberg sont **inclus**. Les offsets des
> marqueurs `*** START/END OF THE PROJECT GUTENBERG` sont dans `reports/livres-paralleles.json`
> (`oeuvres.<oeuvre>.fichiers.<langue>.pg_start` et `.pg_end`).

| œuvre | langue | octets | mots | sha256 | source |
|---|---:|---:|---:|---|---|
| monte-cristo | en | 2 706 052 | 463 433 | `a8d3b3bb257b45d0…` | `backlog_gutenberg_en.db#pg1184` |
| monte-cristo | fr | 747 954 | 121 603 | `8873f847b38f5793…` | `backlog_gutenberg_fr.db#pg17989` |
| romeo-et-juliette | en | 144 501 | 26 011 | `754d169a16d1d28f…` | `backlog_gutenberg_en.db#pg1513` |
319:| `reports/livres-paralleles.json` | 114 457 | inventaire, mesures, verdicts, 11 Wikisource |
384:| Sangre y arena | Blasco Ibáñez, Vicente | 114 838 | 114 418 | v14_decomposed |
  ```

### 🤖 Assistant

⏵ Relecture complète du rapport

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
1: # D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction
2: 
3: > **Ligne de roadmap** : D (les données) · **Date** : 2026-12-01 · **Verdict** : **5 paires réelles**
4: > extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note
5: > d'ingestion sont confirmées**, mais **Monte-Cristo est partiel** : le français n'est que le tome I,
6: > **31 chapitres sur 117**. Le corpus dit « vérifié » de Panini **ne l'est pas** : **3 de ses 11
7: > fichiers sont faux**. Gutenberg répond **503** (`retry-after: 21600`) : aucune traduction
8: > manquante n'a pu être téléchargée.
9: 
10: ## 1. Le dispositif
11: 
12: | élément | valeur |
13: |---|---|
14: | bases | `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es,de}.db` (SQLite, colonne `raw_text`) |
15: | corpus Panini | `data/gutenberg_multilingual_verified/` (11 fichiers, 6 œuvres) ; `data/gutenberg_multilingual_corpus/` (12 fichiers, 6 œuvres) |
16: | corpus Qtrinet | `data/wikisource/` (11 livres français, manifeste `reports/corpus-wikisource.json`) 
… [3222 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md", "offset": 95, "limit": 110}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
95: | `frankenstein/frankenstein_en.txt` | Frankenstein | en | en | 421 633 | vrai |
96: | `metamorphosis/metamorphosis_en.txt` | La Métamorphose | en | en | 142 017 | vrai |
97: | `dracula/dracula_en.txt` | Dracula | en | en | 870 683 | vrai |
98: | `pride_prejudice/pride_prejudice_en.txt` | Orgueil et Préjugés | en | en | 752 583 | vrai |
99: | `dracula/dracula_fr.txt` | Dracula | fr | **en** | 87 871 | **autre œuvre** |
100: | `metamorphosis/metamorphosis_de.txt` | La Métamorphose | de | **en** | 809 302 | **autre œuvre** |
101: | `pride_prejudice/pride_prejudice_de.txt` | Orgueil et Préjugés | de | **en** | 705 378 | **même œuvre, mauvaise langue** |
102: 
103: Les trois faux, nommés :
104: 
105: - `dracula_fr.txt` est **« Vocations Explained: Matrimony, Virginity, the Religious State and the
106:   Priesthood »** de Dennis J. Downing (14 646 mots, anglais) — rien à voir avec Stoker ;
107: - `metamorphosis_de.txt` est **« Library Work with Children »** d'Alice Isabel Hazeltine
108:   (137 595 mots, anglais) — rien à voir avec Kafka ;
109: - `pride_prejud
… [6981 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nxs=[]\nfor lang,b in d['controle_bases']['bases'].items():\n    for x in b['lignes']:\n        if x['mots_annonces']:\n            xs.append((100*(x[ … [247 caractères tronqués]`

  ```
-2.08% fr pg13951 Les trois mousquetaires
-1.84% de pg34811 Buddenbrooks: Verfall einer Familie
-1.74% de pg56156 Venus im Pelz
+0.94% en pg2641 A Room with a View
+1.75% en pg67979 The Blue Castle: a novel
+3.35% fr pg18143 Roméo et Juliette: Tragédie
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\ns=s.replace(\"`data/gutenberg_multilingual_corpus/` (12 fichiers, 6 œuvres)\",\"`data/gutenberg_multilingual_corpus/` (11 fich … [811 caractères tronqués]`

  ```
ok
15:| corpus Panini | `data/gutenberg_multilingual_verified/` (11 fichiers, 6 œuvres) ; `data/gutenberg_multilingual_corpus/` (11 fichiers, 6 œuvres) |
20:| mot | regex `[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*` : « l'homme » = 1 mot, « dit-il » = 1 mot |
46:- **Langues** : les **43 textes réels** sont tous dans leur langue déclarée ; la 44e ligne
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md", "offset": 205, "limit": 140}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
205:   la présentait comme une paire — les deux ne disent pas la même chose.
206: - **Roméo** : le ratio 1,52 est celui des fichiers entiers ; 1,28 est celui des pièces. Un alignement
207:   qui inclut la préface créera un décalage initial.
208: - **Crime** : 40 chapitres ES contre 39 EN. L'appariement *i* ↔ *i* est faux après le chapitre en
209:   trop ; le rapport 046 ne l'avait pas vu parce qu'il n'avait gardé que 24 chapitres.
210: - **Les doublons** (Alice, Orgueil, Roméo, Les Trois Mousquetaires) font que le volume nominal
211:   **7 330 954 octets** n'est pas 7,33 Mo de contenu unique : Alice EN et Orgueil EN sont déjà dans la
212:   base ; Roméo EN est dans les œuvres complètes.
213: - **Gutenberg répond 503** (`retry-after: 21600`, soit 6 h) au moment de la mesure. Les identifiants
214:   enregistrés pour les traductions manquantes sont **faux** (voir § 8.2) : on ne peut pas conclure
215:   que ces traductions n'existent pas, seulement qu'elles **n'ont pas été obtenues**.
216: - **Les 11 livres Wikisource** sont post-nettoyés, mais je n'ai mesuré qu
… [7908 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Corrections finales de formulation et vérification du périmètre git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\nrepl={\n\"> d'ingestion sont confirmées**, mais **Monte-Cristo est partiel**\":\"> d'ingestion sont retrouvées**, mais **Monte … [2144 caractères tronqués]`

  ```
ok
 M journal/README.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
 m tools/structures
?? journal/sessions/0057eac2-1cb9-42bc-8450-d668f60ead8e/
?? journal/sessions/778e50a5-7bcc-4195-99e0-a16ec3d59c2f/
?? journal/sessions/b459ee3f-4cc5-4589-a1a8-acffbf87f872/
?? journal/sessions/c51298dc-4a9a-4fe7-bdb3-a1a2cd7f5637/
?? journal/sessions/e93eca51-064c-46a4-a1bd-f819b574a421/
?? journal/sessions/edda3594-0c98-4a93-b187-b3e6bb7ecf18/
?? reports/banc-grammaticalite-q18.json
?? reports/banc-grammaticalite-q21.json
?? reports/banc-grammaticalite-q22.json
?? reports/banc-grammaticalite-q23.json
?? reports/banc-grammaticalite-q24.json
?? reports/banc-grammaticalite-q25.json
?? reports/banc-grammaticalite-q26.json
?? reports/banc-grammaticalite-q27.json
?? reports/banc-grammaticalite-q28.json
?? reports/livres-paralleles.json
?? reports/ocr-seuil.json
?? reports/palier1-banc.json
?? reports/porte-n2.json
?? reports/ppl-wikitext2-q11.json
?? reports/ppl-wikitext2-q12.json
?? reports/ppl-wikitext2-q13.json
?? reports/ppl-wikitext2-q14.json
?? reports/ppl-wikitext2-q15.js
… [43 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle d'intégrité des 10 fichiers écrits (sha256, UTF-8, tailles)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, hashlib, pathlib\nd=json.load(open('reports/livres-paralleles.json'))\nok=0; ko=0\nfor o,b in d['oeuvres'].items():\n    for l,m in b['fichiers'].items():\n        p=pathlib.Path(m['chemin']); raw=p.rea … [619 caractères tronqués]`

  ```
monte-cristo/en  OK utf8=True 2706052 o
monte-cristo/fr  OK utf8=True 747954 o
romeo-et-juliette/en  OK utf8=True 144501 o
romeo-et-juliette/fr  OK utf8=True 246163 o
crime-et-chatiment/en  OK utf8=True 1201725 o
crime-et-chatiment/es  OK utf8=True 1102944 o
alice-au-pays-des-merveilles/en  OK utf8=True 151191 o
alice-au-pays-des-merveilles/fr  OK utf8=True 184217 o
tour-du-monde-80-jours/en  OK utf8=True 383991 o
tour-du-monde-80-jours/fr  OK utf8=True 462216 o
identiques 10 différents 0
fichiers 10
5:> d'ingestion sont retrouvées**, mais **Monte-Cristo est partiel** : le français n'est que le tome I,
246:Aucune de ces quatre traductions n'a été obtenue : les fichiers enregistrés sont les faux ci-dessus, et le réseau Gutenberg renvoie **503** et
325:| `data/livres_paralleles/README.md` | — | provenance et avertissements |
  ```

### 🤖 Assistant

⏵ Dernières retouches de mise en page

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\ns=s.replace(\"Aucune de ces quatre traductions n'a été obtenue : les fichiers enregistrés sont les faux ci-dessus, et le résea … [656 caractères tronqués]`

  ```
ok

### 8.2 Si ce sont les 11 fichiers Gutenberg « vérifiés » — **3 faux, 4 traductions manquent**

| manquant | ce qui est enregistré | ce que le fichier est réellement | où prendre |
|---|---|---|---|
| Dracula **FR** | PG 31311 | *Vocations Explained* (Downing), anglais | fr.wikisource.org ou Gutenberg, **à vérifier** (droits de la traduction) |
| La Métamorphose **DE** | PG 915 | *Library Work with Children* (Hazeltine) | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |
| Orgueil et Préjugés **DE** | PG 42671 | *Pride and Prejudice* **en anglais** | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |
| Frankenstein **DE** | PG 46762 (corpus non vérifié) | *Bessie and Her Friends* (Mathews) | Projekt Gutenberg-DE (`projekt-gutenberg.org`), zeno.org |

Aucune de ces quatre traductions n'a été obtenue : les fichiers enregistrés sont les faux
ci-dessus, et le réseau Gutenberg renvoie **503** et `retry-after: 21600`. Les identifiants notés dans les métadonnées **ne désignent pas** les œuvres
attendues ; il faut les retrouver au catalogue, puis **contrôler la langue** avant d'écrire
`download_success`.

4800 reports/rapport-livres-paralleles.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/rapport-livres-paralleles.md')\ns=p.read_text()\ns=s.replace(\"Les identifiants notés dans les métadonnées **ne désignent pas** les œuvres\\nattendues ; il faut les retrouver  … [461 caractères tronqués]`

  ```
| œuvre | auteur | mots mesurés | mots annoncés | état |
|---|---|---:|---:|---|
| Buddenbrooks: Verfall einer Familie | Mann, Thomas | 233 243 | 237 626 | v14_decomposed |
| Die Traumdeutung | Freud, Sigmund | 216 887 | 217 622 | v14_decomposed |
| Der Zauberberg. Zweiter Band | Mann, Thomas | 162 431 | 164 270 | v14_decomposed |
| Der Zauberberg. Erster Band | Mann, Thomas | 149 889 | 151 380 | v14_decomposed |
| Der Marquis de Sade und seine Zeit. | Bloch, Iwan | 136 320 | 136 030 | v14_decomposed |
| Reise in die Aequinoctial-Gegenden des neuen Continents. Band 2. | Humboldt, Alexander von | 110 567 | 110 148 | v14_decomposed |
| Dr. Mabuse, der Spieler : $b Roman | Jacques, Norbert | 73 962 | 74 708 | v14_decomposed |
| Venus im Pelz | Sacher-Masoch, Leopold, Ritter von | 39 402 | 40 098 | v14_decomposed |
| Aus dem Leben eines Taugenichts: Novelle | Eichendorff, Joseph, Freiherr von | 34 545 | 34 716 | v14_decomposed |
| Faust: Der Tragödie erster Teil | Goethe, Johann Wolfgang von | 30 702 | 30 676 | v14_decomposed |
---
?? reports/livres-paralleles.json
?? reports/rapport-livres-paralleles.md
  ```

### 🤖 Assistant

⏵ Contrôle de cohérence des tableaux Markdown

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, re\nlignes=pathlib.Path('reports/rapport-livres-paralleles.md').read_text().splitlines()\nbloc=[]; debut=0; problemes=0\ndef verifier(bloc, debut):\n    global problemes\n    if len(bloc)<2: return\n … [497 caractères tronqués]`

  ```
problèmes 0
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent

- **send_message** `{"agent_id": "868aa6c8-7570-437a-a51a-c50d37c2e49c", "message": "**D — livres parallèles Wikisource/Gutenberg : résultat**\n\n**5 paires réelles** extraites (10 volumes, **7 330 954 octets**, **1 226 225 mots**) dans `data/livres_paralleles/` :\n\n| œuvre | langues | octets | mots | état |\n|---|--- … [3256 caractères tronqués]`

  ```
message delivered to agent 868aa6c8-7570-437a-a51a-c50d37c2e49c
  ```

### 🤖 Assistant

⏵ Vérifications finales et clôture

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport json; d=json.load(open('reports/livres-paralleles.json')); print('JSON OK', len(d['oeuvres']), 'paires', d['controle_bases']['total']['lignes'], 'lignes')\n\" && ls -la reports/rapport-livres-paralleles.md repor … [203 caractères tronqués]`

  ```
JSON OK 5 paires 44 lignes
-rw-r--r--. 1 stephane stephane   2957  1 déc 15:27 data/livres_paralleles/README.md
-rw-r--r--. 1 stephane stephane 114457  1 déc 15:27 reports/livres-paralleles.json
-rw-------. 1 stephane stephane  27519  1 déc 15:29 reports/rapport-livres-paralleles.md
0
7,1M	data/livres_paralleles
  ```

- **job_list** `{}`

  ```
bash-1212 [bash] completed — cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril "11 livres\|onze livres\|livres parall" --include="*.md" --include="*.py" --include="*.json" . 2>/dev/null | head -30
bash-1350 [bash] completed — cd /tmp && for q in "dracula&languages=fr" "verwandlung&languages=de" "stolz+und+vorurteil&languages=de" "frankenstein&languages=de"; do echo "=== $q"; curl -sS --max-time 20 "https://gutendex.com/books?search=$q" -o "gx_$(echo $q|tr '&+' '__').json" && python3 -c "
import json,sys
d=json.load(open('gx_$(echo $q|tr '&+' '__').json'))
print('count',d.get('count'))
for b in d.get('results',[])[:6]:
    print(b['id'], b['languages'], b['title'][:80], '|', [a['name'] for a in b['authors']][:1])
" ; done 2>&1 | head -60
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod 644 reports/rapport-livres-paralleles.md reports/livres-paralleles.json data/livres_paralleles/README.md data/livres_paralleles/*/*.txt work/livres_paralleles/*.py work/livres_paralleles/tableaux.md && ls -l reports/rapport-liv … [122 caractères tronqués]`

  ```
-rw-r--r--. 114457 reports/livres-paralleles.json
-rw-r--r--. 27519 reports/rapport-livres-paralleles.md
  ```

### 🤖 Assistant

⏵ Clôture : 5 paires extraites, 3 faux identifiés, rapport et JSON écrits

**Résultat D — livres parallèles**

**5 paires réelles** extraites, **10 volumes**, **7 330 954 octets**, **1 226 225 mots** (mots mesurés, regex déclarée) :

| œuvre | langues | octets | mots | état |
|---|---|---:|---:|---|
| Monte-Cristo | en/fr | 3 454 006 | 585 036 | **partielle** : FR = tome I, **31 ch. sur 117** ; ratio 1,0147 sur les ch. 1–31 |
| Roméo et Juliette | en/fr | 390 664 | 65 593 | complète ; préface FR **3 871 mots** à retirer (pièce à 1,28) |
| Crime et Châtiment | en/es | 2 304 669 | 385 136 | complète ; **40 ch. ES / 39 EN** |
| Alice | en/fr | 335 408 | 56 204 | complète, 12 ch. |
| Le Tour du monde | en/fr | 846 207 | 134 256 | complète, 37 ch. |

Les 3 paires de la note sont retrouvées ; **Monte-Cristo est la seule partielle** (« FIN DU TOME PREMIER », 86 chapitres sans contrepartie française).

**Négatif principal : le corpus « vérifié » de Panini ne l'est pas.** 3 de ses 11 fichiers sont faux : `dracula_fr` = *Vocations Explained* (Downing, anglais), `metamorphosis_de` = *Library Work with Children* (Hazeltine, anglais), `pride_de` = *Pride and Prejudice* **en anglais** (PG 42671, contenance 0,8717). Le corpus non vérifié en ajoute deux : `around_es` = anglais PG 103 (0,954) et `frankenstein_de` = *Bessie and Her Friends*. **5 textes faux, 6 copies**, tous marqués `download_success: true` sans contrôle de langue.

**Les 11 livres — deux listes, trois réponses**
- **Wikisource** : les 11 fichiers FR sont présents (8 756 698 o, 1 379 587 mots, 5 188 pages, UTF-8 11/11, artefacts wikitexte 0), **0 manquant**. Pour en faire des paires : 1 existe (Tour du monde), 1 candidat (Misérables IV+V vs ES PG 78068, 222 530 vs 265 146 mots, ratio 1,19), **8 traductions anglaises à prendre**.
- **Gutenberg « vérifié »** : 8 vrais / 3 faux ; **4 traductions manquent** (Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE). Les IDs enregistrés sont faux (31311, 915, 42671, 46762). **Gutenberg répond 503** (`retry-after: 21600`) : aucun téléchargement possible. Sources de rechange : Gutenberg, Projekt Gutenberg-DE, zeno.org, fr.wikisource.
- **11 paires** : 5 maintenant → corriger les 4 → 9 → ajouter Les Misérables (à vérifier) et Vingt mille lieues → 11.

**Écrit** : `data/livres_paralleles/<œuvre>/{en,fr|es}.txt` (10 fichiers, 7,1 Mo, aucun > 2,7 Mo) + `README.md` ; `reports/rapport-livres-paralleles.md` ; `reports/livres-paralleles.json` (114 457 o, inventaire complet des 44 lignes, mesures, verdicts) ; scripts `work/livres_paralleles/{extraire_livres_paralleles,analyser_onze,controler_bases}.py`.

**Contrôles** : 4 bases = 44 lignes, 43 textes, 1 échec (`pg26296`, 55 o) ; 6 596 315 mots mesurés contre 6 594 525 annoncés (+0,027 % au total, −2,1 % à +3,4 % par fichier) ; UTF-8 44/44 et 10/10 valides, 0 mojibake ; doublons mesurés (Alice EN et Orgueil EN copies exactes, Roméo EN contenu à 99,88 % dans les œuvres complètes).

Aucun commit ; `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`, `AGENTS.md` et `journal/` n'ont pas été modifiés.

