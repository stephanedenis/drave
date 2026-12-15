# Session DSH — relecture

- identifiant : `37f448dc-8a74-4934-a28b-81e60c6982c5`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-15 11:04:53
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, ni aucun commit ; NE MODIFIE PAS `data/` (écris uniquement sous `work/livres_paralleles/`).

CONTEXTE (D, livres parallèles) : `reports/rapport-livres-paralleles.md` et `reports/rapport-livres-traductions.md` ; 13 paires sont acquises, mais 4 traductions du corpus « vérifié » sont fausses : **Dracula FR** (fichier FR = anglais/autre œuvre), **La Métamorphose DE** (fichier DE = anglais), **Orgueil et Préjugés DE** (fichier DE = anglais), **Frankenstein DE** (fichier DE = autre œuvre, PG 46762 faux). Les originaux EN de ces 4 œuvres sont vrais (`frankenstein/frankenstein_en.txt`, `metamorphosis/metamorphosis_en.txt`, `dracula/dracula_en.txt`, `pride_prejudice/pride_prejudice_en.txt`, trouvés dans `data/` — repère-les par `find data -name '*dracula*'` etc., ne modifie rien).

SOURCES À ESSAYER, dans l'ordre : (a) bases locales de Panini `Panini/research/data/mass_ingestion/backlog_gutenberg_{fr,de,en,es}.db` (SQLite, table(s) à inspecter : `raw_text`, ids/titres) et `full_texts` ; (b) `fr.wikisource.org` (API MediaWiki action=parse/query, comme `work/livres_paralleles/collecter_traductions.py`) pour Dracula FR ; (c) `projekt-gutenberg.org` et `zeno.org` pour les 3 œuvres allemandes (Métamorphose = *Die Verwandlung* ; Orgueil = *Stolz und Vorurteil* ; Frankenstein = *Frankenstein oder Der moderne Prometheus*) ; (d) gutenberg.org en dernier recours (503 possible). Réseau : utilise curl/python requests ; si une source est en 503/indisponible, note-le et continue les autres sources/œuvres.

POUR CHAQUE ŒUVRE, vérifie et consigne : titre/auteur attendus (premières lignes), langue détectée par mots-outils (fr/de vs en), UTF-8 strict, 0 NUL/remplacement/mojibake, octets, sha256, mots, ratio mots traduction/original EN (plausible ~0,85–1,15 sauf édition expliquée), source précise (DB id ou URL). Écris les textes candidats UNIQUEMENT sous `work/livres_paralleles/candidats/` (un fichier par œuvre+langue) et un JSON + une fiche : `reports/livres-traductions-restantes.json` et `reports/rapport-livres-traductions-restantes.md` (statut par œuvre : trouvée/vérifiée ou bloquée avec la raison ; contrôles ; limites ; ce qui pourrait être faux ; ce qu'il reste à intégrer dans `data/` par le propriétaire). Contrôles négatifs : un texte de mauvaise langue ou le fichier faux actuel doit échouer la détection de langue ; une œuvre différente doit être détectée par titre/contenance.

FICHIERS AUTORISÉS (uniquement) : work/livres_paralleles/** (nouveaux scripts/cache/candidats), reports/livres-traductions-restantes.json, reports/rapport-livres-traductions-restantes.md. Rien d'autre. Timebox 45 min.

RAPPORT FINAL (10 lignes, pas de logs) : 1 fait + chiffres (4 œuvres) ; 2 fichiers ; 3 commandes+preuves ; 4 contrôle négatif ; 5 ce qui pourrait le rendre faux ; 6 limites ; 7 prochaine action ; 8 diff d'état suggéré ; 9 commit (aucun) ; 10 blocage nommé ou aucun.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Exploration du dépôt, lectures de contexte et repérage des fichiers sources.

- **bash** `{"command": "pwd && git status --short | head -20 && git branch --show-current && ls work/livres_paralleles/ 2>/dev/null && ls reports/ | grep -i livres", "description": "Inspect repo state and work directory"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/banc_palier1_critere_v3.py
?? reports/palier1-critere-v3.json
s/v7
analyser_onze.py
cache_wikisource
collecter_traductions.py
controler_bases.py
extraire_livres_paralleles.py
index_traductions.json
mesurer_traductions.py
__pycache__
tableaux.md
livres-paralleles.json
livres-traductions.json
rapport-livres-paralleles.md
rapport-livres-traductions.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md</path>
<type>file</type>
<content>
1: # Directives de l'agent — Drave
2: 
3: > **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).
4: 
5: > **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
6: > **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
7: > (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
8: > [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).
9: 
10: ## 1. La vision (l'essentiel)
11: 
12: **Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
13: réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable
… [9309 caractères tronqués]
  ```

- **bash** `{"command": "find data -iname '*dracula*' -o -iname '*metamorph*' -o -iname '*frankenstein*' -o -iname '*pride*' -o -iname '*orgueil*' | head -50", "description": "Locate target corpus files in data"}`

  ```
(no output)
  ```

- **bash** `{"command": "ls -la /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/ 2>/dev/null | head -40", "description": "List Panini mass ingestion databases"}`

  ```
total 102696
drwxr-xr-x. 1 stephane stephane      712  1 déc 15:54 .
drwxr-xr-x. 1 stephane stephane     8154  5 aoû 14:37 ..
-rw-r--r--. 1 stephane stephane    73728  3 jui 16:11 backlog_arxiv_all.db
-rw-r--r--. 1 stephane stephane  9842688  3 jui 15:25 backlog_gutenberg_de.db
-rw-r--r--. 1 stephane stephane    32768  1 déc 15:14 backlog_gutenberg_de.db-shm
-rw-r--r--. 1 stephane stephane        0  1 déc 15:14 backlog_gutenberg_de.db-wal
-rw-r--r--. 1 stephane stephane 22081536  3 jui 15:25 backlog_gutenberg_en.db
-rw-r--r--. 1 stephane stephane 11751424  3 jui 15:25 backlog_gutenberg_es.db
-rw-r--r--. 1 stephane stephane    32768  1 déc 15:27 backlog_gutenberg_es.db-shm
-rw-r--r--. 1 stephane stephane        0  1 déc 15:10 backlog_gutenberg_es.db-wal
-rw-r--r--. 1 stephane stephane  7024640 16 jui 22:11 backlog_gutenberg_fr.db
-rw-r--r--. 1 stephane stephane 17584128  7 sep 12:47 backlog_wikipedia_de.db
-rw-r--r--. 1 stephane stephane 21430272  5 jui 15:23 backlog_wikipedia_en.db
-rw-r--r--. 1 stephane stephane 14307328  5 jui 15:23 backlog_wikipedia_fr.db
-rw-r--r--. 1 stephane stephane    57344  7 nov 10:28 corpus_expansion.db
drwxr-xr-x. 1 stephane stephane    68734 17 jui 12:
… [161 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des fichiers du corpus et lecture des rapports existants.

- **bash** `{"command": "ls -la | head -40; echo \"---\"; ls data 2>&1 | head; echo \"---\"; find . -maxdepth 4 -iname '*dracula*' 2>/dev/null | head -20", "description": "Inspect repository root and data directory"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane    786 11 déc 09:52 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane  10168 11 déc 09:52 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138  7 déc 09:39 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 15 déc 11:04 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1512 15 déc 09:35 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1272 16 nov 01:44 pyproj
… [1521 caractères tronqués]
  ```

- **bash** `{"command": "find /home/stephane/Data13TB/stephane/GitHub/Qtrinet -iname '*dracula*' -o -iname '*metamorph*' -o -iname '*frankenstein*' -o -iname '*pride_prejudice*' 2>/dev/null | head -40", "description": "Search for target book files in repo"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/docwatch/.venv/lib/python3.13/site-packages/pygments/styles/dracula.py
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/docwatch/.venv/lib/python3.13/site-packages/pygments/styles/__pycache__/dracula.cpython-313.pyc
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/spikegpt/venv/lib/python3.13/site-packages/pygments/styles/dracula.py
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/spikegpt/venv/lib/python3.13/site-packages/pygments/styles/__pycache__/dracula.cpython-313.pyc
  ```

- **bash** `{"command": "sed -n '1,160p' reports/rapport-livres-traductions.md", "description": "Read translations report"}`

  ```
# Les traductions anglaises retrouvées — 13 paires de livres parallèles (D)

> **Statut** : ✅ **mesuré le 2026-12-01 à 16 h 15** : les **8 traductions anglaises** qui manquaient
> aux 11 fichiers français Wikisource ont été **retrouvées dans les bases locales** de Panini
> (`backlog_gutenberg_en.db`) — pas sur Gutenberg.org (503, `retry-after: 21600`). Avec les **5
> paires** du matin, le corpus compte **13 paires** (Monte-Cristo, Roméo, Crime et Châtiment, Alice,
> Tour du monde + les 8 ci-dessous), **26 volumes**, et **0 texte faux** parmi les nouveaux.
> **Verdict** : ✅ **les 8/8 sont trouvées**, la langue est **vérifiée** (mots-outils), l'UTF-8 est
> valide, les sha256 sont calculés ; les ratios FR/EN sont **plausibles (0,86–1,05)** sauf
> **Bovary (1,50)** et la **Mare au Diable (1,46)**, expliqués par l'édition (l'appareil critique
> de Bovary est exclu ; la Mare est une nouvelle, la préface et les notes pèsent).
> **Dispositif** : `work/livres_paralleles/collecter_traductions.py` ; les bases
> `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es}.db` (SQLite, `raw_text`) ; le
> contrôle de langue par mots-outils ; l'UTF-8 strict ; le sha256 ; le ratio **mots FR /
… [3799 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' work/livres_paralleles/collecter_traductions.py; echo \"=====INDEX=====\"; head -c 2000 work/livres_paralleles/index_traductions.json", "description": "Inspect collection script and index"}`

  ```
#!/usr/bin/env python3
"""collecter_traductions.py — compléter les 8 traductions anglaises des livres FR Wikisource.

Sources locales d'abord (Panini/research/data/mass_ingestion/full_texts) :
  pg1257 (The Three Musketeers), pg2413 (Madame Bovary), pg164 (Twenty Thousand Leagues).
Sources réseau (en.wikisource.org, seul recours, Gutenberg étant en 503) :
  Germinal (Havelock Ellis, 1925), The Red and the Black (H. B. Samuel, 1916),
  Father Goriot (Ellen Marriage), Bel-Ami (The Life Work..., vol. 7, 1903),
  Devils Pool (Sedgwick, 1895).

ATTENTION : Bel-Ami collecté ici depuis en.wikisource.org est la version 1903, abrégée
(51 672 mots, ratio 0,50) ; le en.txt livré a été remplacé par l'édition Standard Ebooks
(Vizetelly, 108 259 mots) et l'ancien texte conservé dans en_wikisource_partiel.txt.
Le texte est extrait du rendu HTML de l'API MediaWiki (action=parse), nettoyé des
en-têtes de page, numéros de page et navigation. Les octets finaux sont de l'UTF-8
sans normalisation supplémentaire.

Usage : python3 work/livres_paralleles/collecter_traductions.py [--force]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import time
fr
… [5305 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du corpus `data/livres_paralleles` et des rapports JSON.

- **bash** `{"command": "ls -la data/livres_paralleles/ 2>/dev/null; echo \"---find---\"; find data -maxdepth 3 -type f \\( -iname '*dracula*' -o -iname '*metamorph*' -o -iname '*frankenstein*' -o -iname '*pride*' -o -iname '*orgueil*' -o -iname '*verwandlung*' -o -iname '*vorurteil*' \\) 2>/dev/null", "descrip … [40 caractères tronqués]`

  ```
total 4
drwxr-xr-x. 1 stephane stephane  442  1 déc 16:03 .
drwxr-xr-x. 1 stephane stephane 2784  1 déc 15:02 ..
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 alice-au-pays-des-merveilles
drwxr-xr-x. 1 stephane stephane   74  1 déc 16:10 bel-ami
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 crime-et-chatiment
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 germinal
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 la-mare-au-diable
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 le-pere-goriot
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:05 le-rouge-et-le-noir
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 madame-bovary
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 monte-cristo
-rw-r--r--. 1 stephane stephane 2957  1 déc 15:27 README.md
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 romeo-et-juliette
drwxr-xr-x. 1 stephane stephane   24  1 déc 15:02 tour-du-monde-80-jours
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 trois-mousquetaires
drwxr-xr-x. 1 stephane stephane   24  1 déc 16:03 vingt-mille-lieues
---find---
  ```

- **bash** `{"command": "sed -n '1,140p' reports/rapport-livres-paralleles.md", "description": "Read parallel books report"}`

  ```
# D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction

> **Ligne de roadmap** : D (les données) · **Date** : 2026-12-01 · **Verdict** : **5 paires réelles**
> extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note
> d'ingestion sont retrouvées**, mais **Monte-Cristo est partiel** : le français n'est que le tome I,
> **31 chapitres sur 117**. Le corpus dit « vérifié » de Panini **ne l'est pas** : **3 de ses 11
> fichiers sont faux**. Gutenberg répond **503** (`retry-after: 21600`) : aucune traduction
> manquante n'a pu être téléchargée.

## 1. Le dispositif

| élément | valeur |
|---|---|
| bases | `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es,de}.db` (SQLite, colonne `raw_text`) |
| corpus Panini | `data/gutenberg_multilingual_verified/` (11 fichiers, 6 œuvres) ; `data/gutenberg_multilingual_corpus/` (11 fichiers, 6 œuvres) |
| corpus Qtrinet | `data/wikisource/` (11 livres français, manifeste `reports/corpus-wikisource.json`) |
| scripts | `work/livres_paralleles/extraire_livres_paralleles.py`, `analyser_onze.py`, `controler_bases.py` |
| sortie texte | `data/livres_paralleles/<oeuvre>/<langue>.txt` — **
… [8254 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in ['reports/livres-paralleles.json','reports/livres-traductions.json']:\n    d=json.load(open(f))\n    print('===',f, type(d))\n    if isinstance(d, dict):\n        print('keys', list(d)[:10])\n        for k,v in list(d.items())[:2]:\n            pr … [184 caractères tronqués]`

  ```
=== reports/livres-paralleles.json <class 'dict'>
keys ['date', 'methode', 'oeuvres', 'corpus_verifie_non_retenu', 'doublons', 'inventaire_bases', 'onze_wikisource', 'onze_gutenberg_verifie', 'doublons_recopie', 'monte_cristo_couverture']
date "2026-12-01"
methode {"mots": "regex [0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-]…)*, un jeton = un mot", "langue": "part des mots-outils parmi les 2 000 000 premiers caractères après 2 000", "utf8": "décodage strict des octets bruts (SQLite text_factory=bytes)", "sha256": "sur les octets écrits, sans normalisation"}
=== reports/livres-traductions.json <class 'dict'>
keys ['date', 'methode', 'oeuvres']
date "2026-12-01"
methode {"mots": "regex [0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)* ; l'homme = 1 mot", "langue": "part des mots-outils en/fr/de/es sur 2 000 000 de caractères après 2 000", "utf8": "décodage strict des octets écrits", "sha256": "sur les octets écrits, sans normalisation", "ratio": "mots FR / mots EN ; > 1,15 ou < 0,85 = traduction suspecte (abrégée ou enrichie)", "bovary_fr": "corps du roman = lignes 1-3385 ; l'appareil critique (lignes 3386+) est hors paire"}
  ```

- **bash** `{"command": "ls data | head -100; echo \"---\"; ls data/wikisource 2>/dev/null | head -30", "description": "List data directory contents"}`

  ```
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
corpus_ocr_cegep_pilote-2pages
corpus_pdf
corpus_pdf_documents
corpus_propre
corpus_repo_propre
corpus_repo.txt
corpus_wiki_ar
corpus_wiki_ar_texte
corpus_wiki_de
corpus_wiki_de_texte
corpus_wiki_en
corpus_wiki_en_texte
corpus_wiki_es
corpus_wiki_es_texte
corpus_wiki_fr
corpus_wiki_fr_palier1
corpus_wiki_fr_texte
corpus_wiki_it
corpus_wiki_it_texte
corpus_wiki_ja
corpus_wiki_ja_texte
corpus_wiki_pt
corpus_wiki_pt_texte
corpus_wiki_ru
corpus_wiki_ru_texte
corpus_wiki_zh
corpus_wiki_zh_texte
daccord
deepseek
diabla
eurlex
glottolog
instructions_fr.jsonl
jrc
… [772 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation exacte des fichiers du corpus vérifié Panini.

- **bash** `{"command": "ls -la data/gutenberg_multilingual_verified/ 2>&1; echo \"---\"; find data/gutenberg_multilingual_verified -maxdepth 3 -type f 2>&1 | head -40; echo \"---\"; ls data/livres_paralleles/dracula 2>&1", "description": "List verified multilingual corpus files"}`

  ```
ls: cannot access 'data/gutenberg_multilingual_verified/': No such file or directory
---
find: ‘data/gutenberg_multilingual_verified’: No such file or directory
---
ls: cannot access 'data/livres_paralleles/dracula': No such file or directory
[exit code: 2]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-paralleles.json'))\nprint(json.dumps(d.get('onze_gutenberg_verifie'), ensure_ascii=False, indent=1)[:5000])\nPY", "description": "Read verified corpus metadata from JSON"}`

  ```
{
 "n_fichiers": 11,
 "fichiers": {
  "alice_wonderland/alice_wonderland_en.txt": {
   "titre_attendu": "Alice's Adventures in Wonderland",
   "auteur_attendu": "Lewis Carroll",
   "langue_attendue": "en",
   "octets": 151191,
   "mots": 26646,
   "sha256": "a3a27f8edbf7fcd9b8ba8435494440e24952deaa3e2f2d65192d4cb7ca403754",
   "langue_detectee": "en",
   "langue_scores": {
    "en": 0.2869,
    "fr": 0.0001,
    "de": 0.0,
    "es": 0.0001
   },
   "titre_entete": null,
   "auteur_entete": null,
   "titre_present_debut": false,
   "auteur_present_debut": true,
   "oeuvre_identifiee": true,
   "langue_conforme": true,
   "verdict": "vrai",
   "debut": "*** START OF THE PROJECT GUTENBERG EBOOK 11 *** [Illustration] Alice’s Adventures in Wonderland by Lewis Carroll THE MILLENNIUM FULCRUM EDITION 3.0 Contents CHAPTER I.     Down the Rabbit-Hole CHAPTER II.    The Pool of Tears CHAPTER III.  "
  },
  "alice_wonderland/alice_wonderland_fr.txt": {
   "titre_attendu": "Aventures d'Alice au pays des merveilles",
   "auteur_attendu": "Lewis Carroll",
   "langue_attendue": "fr",
   "octets": 184217,
   "mots": 29558,
   "sha256": "f400b76b1f917ea3ab8873d554b6058fe3c4269ac6b058e89e01c84f749372
… [3800 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sqlite3, glob, os\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/'\nfor f in sorted(glob.glob(base+'backlog_gutenberg_*.db')):\n    con=sqlite3.connect('file:'+f+'?mode=ro', uri=True)\n    print('===',os.path.basename(f))\n    … [210 caractères tronqués]`

  ```
=== backlog_gutenberg_de.db
backlog CREATE TABLE backlog (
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
        )
=== backlog_gutenberg_en.db
backlog CREATE TABLE backlog (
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
                )
=== backlog_gutenberg_es.db
backlog CREATE TABLE backlog (
            item_hash TEXT PRIMARY KEY,
            source TEXT NOT NULL,
            lang TEXT NOT NULL,
            title TEXT,
            author TEXT,
            url TEXT,
            raw_text TEXT,
            v14_signature TEXT,
… [515 caractères tronqués]
  ```

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts | head -30; echo \"count:\"; ls /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts | wc -l; echo \"---matches---\"; ls /home/stephane/Data13TB/stephane/GitHub/Pa … [177 caractères tronqués]`

  ```
pg10002_en.txt
pg10007_en.txt
pg1001_en.txt
pg100_en.txt
pg10102_en.txt
pg10148_en.txt
pg1023_en.txt
pg103_en.txt
pg1041_en.txt
pg10441_en.txt
pg105_en.txt
pg10615_en.txt
pg10623_en.txt
pg10625_en.txt
pg10636_en.txt
pg1063_en.txt
pg10676_en.txt
pg10681_en.txt
pg1079_en.txt
pg1080_en.txt
pg10_en.txt
pg11030_en.txt
pg110_en.txt
pg1112_en.txt
pg11197_en.txt
pg11339_en.txt
pg113_en.txt
pg1153_en.txt
pg1155_en.txt
pg11618_en.txt
count:
2269
---matches---
[stderr]
ls: write error: Broken pipe
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Recherche des fichiers EN de référence et interrogation des bases Panini.

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/ ; echo \"---\"; find /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data /home/stephane/Data13TB/stephane/GitHub/Panini -maxdepth 4 -type f \\( -iname '*dracula*' -o -iname '*metamorph*' -o -iname '*frankenstein*' -o -iname '*pride*' -o -inam … [130 caractères tronqués]`

  ```
915-SPO (1).com
915-SPO.com
915-SPO.com-2
Ai_Docs
arduino-i2c-scanner
Arduino-IRremote
ArduinoNunchuk
Biblio
Biblio-2
bios-menu-capture
blue-pill-quickstart
bohemian-lab
consolider_panini_research.sh
contcal
copilotage
copilotage-shared
DeDRM_tools
drave-structures
emails
equipement-kindle
equipment-cam-IP-PTZ
equipment-dvr-coax
equipment-hauru
equipment-kamaji
equipment-mystery
equipment-ponyo
equipment-radio
equipment-remarkable
equipment-rig
equipment-router
equipment-totoro
ESP32-CAM-Experiments
ESP-Experiments
financemeteo
fonofonts
FPGA-Stratix-V
GitHub-Centralized
gods-eye-view
hauru-top
jtag-mpsse-blaster
jtag-quartus-ft232h
Jumeau-Stephane-Denis
lig-en
lig-fr
lig-zh
linux_signing_key.pub
llama.cpp
llama.cpp-k3
MyKindleContent
nipada-public
OntoWave
Panini
Panini-AttributionRegistry
Panini-AutonomousMissions
Panini-CloudOrchestrator
Panini-CoLabController
Panini-CopilotageShared
Panini-DatasetsIngestion
Panini-ExecutionOrchestrator
Panini-FS
Panini-PublicationEngine
Panini-Research
Panini-SemanticCore
Panini-SpecKit-Shared
Panini-UltraReactive
Pensine
Pensine-GouvQc
Pensine-old
Pensine-Personnel
pensine-plugin-calendar
pensine-plugin-inbox
pensine-plugin-journal
pensine-plu
… [1859 caractères tronqués]
  ```

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts | grep -iE 'dracula|metamorph|frankenstein|pride|verwandl|vorurteil|stolz'", "description": "Find matching full_texts files"}`

  ```
(no output)
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sqlite3, glob, os\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/'\nfor f in sorted(glob.glob(base+'backlog_gutenberg_*.db')):\n    con=sqlite3.connect('file:'+f+'?mode=ro', uri=True)\n    print('===',os.path.basename(f))\n    … [237 caractères tronqués]`

  ```
=== backlog_gutenberg_de.db
('pg50285', 'gutenberg', 'de', 'Dr. Mabuse, der Spieler : $b Roman', 'Jacques, Norbert', 'https://gutenberg.org/ebooks/50285', 479268, 74708, 'v14_decomposed')
('pg40739', 'gutenberg', 'de', 'Die Traumdeutung', 'Freud, Sigmund', 'https://gutenberg.org/ebooks/40739', 1513083, 217622, 'v14_decomposed')
('pg35312', 'gutenberg', 'de', 'Aus dem Leben eines Taugenichts: Novelle', 'Eichendorff, Joseph, Freiherr von', 'https://gutenberg.org/ebooks/35312', 214019, 34716, 'v14_decomposed')
('pg56156', 'gutenberg', 'de', 'Venus im Pelz', 'Sacher-Masoch, Leopold, Ritter von', 'https://gutenberg.org/ebooks/56156', 259982, 40098, 'v14_decomposed')
('pg65661', 'gutenberg', 'de', 'Der Zauberberg. Erster Band', 'Mann, Thomas', 'https://gutenberg.org/ebooks/65661', 1003229, 151380, 'v14_decomposed')
('pg24746', 'gutenberg', 'de', 'Reise in die Aequinoctial-Gegenden des neuen Continents. Band 2.', 'Humboldt, Alexander von', 'https://gutenberg.org/ebooks/24746', 738224, 110148, 'v14_decomposed')
('pg65662', 'gutenberg', 'de', 'Der Zauberberg. Zweiter Band', 'Mann, Thomas', 'https://gutenberg.org/ebooks/65662', 1114287, 164270, 'v14_decomposed')
('pg2229', 'gutenberg', 'de',
… [6071 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sqlite3, glob, os\nbase='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/'\nfor name in ['backlog_gutenberg_fr.db','backlog_gutenberg_de.db','backlog_gutenberg_en.db','backlog_gutenberg_es.db']:\n    f=base+name\n    con=sqlite3.conne … [238 caractères tronqués]`

  ```
=== backlog_gutenberg_fr.db
("Le Fantôme de l'Opéra", 'Leroux, Gaston', 'https://gutenberg.org/ebooks/62215', 100981)
('Les mille et une nuits, tome premier', 'Unknown', 'https://gutenberg.org/ebooks/26296', 9)
('Les enchantements de la forêt', 'Theuriet, André', 'https://gutenberg.org/ebooks/78027', 47143)
('Roméo et Juliette: Tragédie', 'Shakespeare, William', 'https://gutenberg.org/ebooks/18143', 38298)
('Les trois mousquetaires', 'Dumas, Alexandre', 'https://gutenberg.org/ebooks/13951', 225175)
('Le comte de Monte-Cristo, Tome I', 'Dumas, Alexandre', 'https://gutenberg.org/ebooks/17989', 121597)
('Arsène Lupin, gentleman-cambrioleur', 'Leblanc, Maurice', 'https://gutenberg.org/ebooks/32854', 57585)
('Le cas étrange du docteur Jekyll; Un logement pour la nuit', 'Stevenson, Robert Louis', 'https://gutenberg.org/ebooks/76412', 36996)
("Les crimes de l'amour: Précédé d'un avant-propos, suivi des idées sur les romans, de l'auteur des crimes de l'amour à Villeterque, d'une notice bio-bibliographique du marquis de Sade: l'homme et ses é", 'Sade, marquis de', 'https://gutenberg.org/ebooks/28718', 51253)
("L'île mystérieuse", 'Verne, Jules', 'https://gutenberg.org/ebooks/14287', 196365)
… [3614 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des méthodes existantes (langue, mots, contrôles) et test réseau des sources.

- **bash** `{"command": "sed -n '1,220p' work/livres_paralleles/analyser_onze.py", "description": "Read existing analysis script"}`

  ```
#!/usr/bin/env python3
"""analyser_onze.py — les deux listes « 11 livres », les identités, les doublons.

1. Wikisource : les 11 livres français du manifeste (octets, mots, sha256, UTF-8).
2. Gutenberg « vérifié » : les 11 fichiers déclarés, leur identité réelle (titre,
   auteur, langue) et le verdict vrai/faux.
3. Doublons : recopie entre corpus (Alice, Pride) et entre la pièce et les œuvres
   complètes de Shakespeare (Romeo).
4. Candidat Les Misérables (FR Wikisource tomes IV-V contre ES Gutenberg tome 2).

Met à jour reports/livres-paralleles.json (clés ajoutées), sans réécrire les
mesures d'extraction déjà présentes.

Usage : python3 work/livres_paralleles/analyser_onze.py [--ecrire]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import unicodedata
import sqlite3

RACINE = pathlib.Path("/home/stephane/Data13TB/stephane/GitHub/Qtrinet")
PANINI = pathlib.Path("/home/stephane/Data13TB/stephane/GitHub/Panini")
DB_DIR = PANINI / "research/data/mass_ingestion"
VER = PANINI / "data/gutenberg_multilingual_verified"
MULTI = PANINI / "data/gutenberg_multilingual_corpus"
RAPPORT = RACINE / "reports/livres-paralleles.json"
MOT 
… [9846 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,220p' work/livres_paralleles/controler_bases.py", "description": "Read base control script"}`

  ```
#!/usr/bin/env python3
"""controler_bases.py — contrôler les 4 bases Gutenberg : langue réelle, UTF-8, paires.

Pour chaque ligne : octets, mots, validité UTF-8, langue détectée par mots-outils.
Puis : auteurs présents dans ≥ 2 bases (candidats de paires) et recoupement des titres.
Écrit la clé `controle_bases` de reports/livres-paralleles.json.

Usage : python3 work/livres_paralleles/controler_bases.py [--ecrire]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sqlite3
import unicodedata

RACINE = pathlib.Path("/home/stephane/Data13TB/stephane/GitHub/Qtrinet")
DB_DIR = pathlib.Path("/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion")
RAPPORT = RACINE / "reports/livres-paralleles.json"
MOT = re.compile(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*")
STOP = {
    "en": set("the of and to in that is was he his it with as for her she had you not".split()),
    "fr": set("le la les de des et un une que qui dans pour est il elle pas au du ce".split()),
    "de": set("der die und das ist nicht ein eine zu mit den von sich auf dem des".split()),
    "es": set("el la los las de del que y e
… [6511 caractères tronqués]
  ```

- **bash** `{"command": "ls -la /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/*/ | head -40; for f in dracula/dracula_en.txt metamorphosis/metamorphosis_en.txt frankenstein/frankenstein_en.txt pride_prejudice/pride_prejudice_en.txt; do echo \"=== $f\"; head -c 400 \"/home/s … [160 caractères tronqués]`

  ```
/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/alice_wonderland/:
total 328
drwxr-xr-x. 1 stephane stephane     92 27 jan  2026 .
drwxr-xr-x. 1 stephane stephane    494 27 jan  2026 ..
-rw-r--r--. 1 stephane stephane 151191 27 jan  2026 alice_wonderland_en.txt
-rw-r--r--. 1 stephane stephane 184217 27 jan  2026 alice_wonderland_fr.txt

/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/around_world_80_days/:
total 828
drwxr-xr-x. 1 stephane stephane    108 27 jan  2026 .
drwxr-xr-x. 1 stephane stephane    494 27 jan  2026 ..
-rw-r--r--. 1 stephane stephane 383991 27 jan  2026 around_world_80_days_en.txt
-rw-r--r--. 1 stephane stephane 462216 27 jan  2026 around_world_80_days_fr.txt

/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/dracula/:
total 940
drwxr-xr-x. 1 stephane stephane     56 27 jan  2026 .
drwxr-xr-x. 1 stephane stephane    494 27 jan  2026 ..
-rw-r--r--. 1 stephane stephane 870683 27 jan  2026 dracula_en.txt
-rw-r--r--. 1 stephane stephane  87871 27 jan  2026 dracula_fr.txt

/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/franke
… [2686 caractères tronqués]
  ```

- **bash** `{"command": "for u in \"https://fr.wikisource.org/w/api.php?action=query&list=search&srsearch=Dracula%20Stoker&format=json\" \"https://www.projekt-gutenberg.org/\" \"https://www.zeno.org/\" \"https://www.gutenberg.org/ebooks/84\"; do echo \"=== $u\"; curl -sS -m 20 -o /dev/null -w \"%{http_code} %{s … [179 caractères tronqués]`

  ```
=== https://fr.wikisource.org/w/api.php?action=query&list=search&srsearch=Dracula%20Stoker&format=json
200 145 application/json; charset=utf-8
=== https://www.projekt-gutenberg.org/
301 162 text/html
=== https://www.zeno.org/
000 0 
FAIL
=== https://www.gutenberg.org/ebooks/84
200 26374 text/html;charset=utf-8
[stderr]
curl: (28) Connection timed out after 20000 milliseconds
  ```

### 🤖 Assistant

⏵ Recherche Dracula FR sur Wikisource et les 3 œuvres DE sur Gutenberg-DE/zeno/Gutenberg.org.

- **bash** `{"command": "python3 - <<'PY'\nimport requests, json\nUA={\"User-Agent\":\"Drave-corpus/1.0 (recherche locale; contact: stephane)\"}\nfor q in ['Dracula Stoker','Dracula Bram Stoker','Dracula traduction']:\n    r=requests.get('https://fr.wikisource.org/w/api.php', params={'action':'query','list':'se … [342 caractères tronqués]`

  ```
=== Dracula Stoker 200
=== Dracula Bram Stoker 200
=== Dracula traduction 200
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor q in ['Die Verwandlung Kafka','Stolz und Vorurteil Austen','Frankenstein Shelley deutsch','Frankenstein oder der moderne Prometheus']:\n    r=requests.get('https://www.gutenb … [613 caractères tronqués]`

  ```
=== Die Verwandlung Kafka 200 7658
/ebooks/22367 Die Verwandlung (German)
Franz Kafka
3917 downloads | Franz Kafka
3917 downloads
=== Stolz und Vorurteil Austen 200 7372
=== Frankenstein Shelley deutsch 200 7388
=== Frankenstein oder der moderne Prometheus 200 7484
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor url in ['https://www.projekt-gutenberg.org/autoren/namen/austen.html','https://www.projekt-gutenberg.org/autoren/namen/kafka.html','https://www.projekt-gutenberg.org/autor … [302 caractères tronqués]`

  ```
=== https://www.projekt-gutenberg.org/autoren/namen/austen.html 200 89082 https://projekt-gutenberg.org/authors/jane-austen/
<!DOCTYPE html> <html lang="de" prefix="og: https://ogp.me/ns#"> <head> 	<meta charset="UTF-8"> 	<meta name="viewport" content="width=device-width, initial-scale=1"> <!-- Suchmaschinen-Optimierung durch Rank Math PRO - https://rankmath.com/ --> <title>Jane Austen</title> <meta name="description" con
=== https://www.projekt-gutenberg.org/autoren/namen/kafka.html 520 7382 https://projekt-gutenberg.org/autoren/namen/kafka.html
<!DOCTYPE html> <!--[if lt IE 7]> <html class="no-js ie6 oldie" lang="en-US"> <![endif]--> <!--[if IE 7]>    <html class="no-js ie7 oldie" lang="en-US"> <![endif]--> <!--[if IE 8]>    <html class="no-js ie8 oldie" lang="en-US"> <![endif]--> <!--[if gt IE 8]><!--> <html class="no-js" lang="en-US"> <!
=== https://www.projekt-gutenberg.org/autoren/namen/shelley.html 200 84039 https://projekt-gutenberg.org/authors/mary-shelley/
<!DOCTYPE html> <html lang="de" prefix="og: https://ogp.me/ns#"> <head> 	<meta charset="UTF-8"> 	<meta name="viewport" content="width=device-width, initial-scale=1"> <!-- Suchmaschinen-Optimierung durch Rank Math PRO - 
… [81 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor url in ['https://www.zeno.org/Literatur/M/Kafka,+Franz/Erz%C3%A4hlungen/Die+Verwandlung','https://www.zeno.org/Literatur/M/Shelley,+Mary+Wollstonecraft/Romane/Frankenstein+od … [352 caractères tronqués]`

  ```
ERR https://www.zeno.org/Literatur/M/Kafka,+Franz/Erz%C3%A4hlungen/Die+Verwandlung ConnectTimeout HTTPSConnectionPool(host='www.zeno.org', port=443): Max retries exceeded with url: /Literatur/M/Kafk
ERR https://www.zeno.org/Literatur/M/Shelley,+Mary+Wollstonecraft/Romane/Frankenstein+oder+Der+moderne+Prometheus ConnectTimeout HTTPSConnectionPool(host='www.zeno.org', port=443): Max retries exceeded with url: /Literatur/M/Shel
ERR https://www.zeno.org/Literatur/M/Austen,+Jane/Romane/Stolz+und+Vorurteil ConnectTimeout HTTPSConnectionPool(host='www.zeno.org', port=443): Max retries exceeded with url: /Literatur/M/Aust
  ```

### 🤖 Assistant

⏵ Recherche ciblée : Wikisource (Stoker/Dracula), Gutenberg-DE (auteurs) et Gutenberg.org (titres allemands).

- **bash** `{"command": "python3 - <<'PY'\nimport requests,json\nUA={\"User-Agent\":\"Drave-corpus/1.0 (recherche locale; contact: stephane)\"}\nS=requests.Session(); S.headers.update(UA)\nfor params in [\n {'action':'query','list':'search','srsearch':'Stoker','srlimit':30,'format':'json'},\n {'action':'query', … [508 caractères tronqués]`

  ```
=== query Stoker 200
{"searchinfo": {"totalhits": 285, "suggestion": "stowe", "suggestionsnippet": "<em>stowe</em>"}, "search": [{"ns": 0, "title": "Dictionnaire liégeois-français (Forir)/Pla-stok", "pageid": 3410973, "size": 190, "wordcount": 59, "snippet": "liégeois-français, t. 2, 1874.djvu/7419  Pla-<span class=\"searchmatch\">stok</span>, s. Crochet plat. — Li figness dè grinî ess-t-atèlaie avou on pla-<span class=\"searchmatch\">stok</span> : la fenêtre du grenier est retenue par", "timestamp": "2020-11-08T13:55:54Z"}, {"ns": 0, "title": "Dictionnaire liégeois-français (Forir)/Alé-a-stok", "pageid": 4821144, "size": 182, "wordcount": 85, "snippet": "Alé-a-<span class=\"searchmatch\">stok</span>, v. (Ji va-t-a-<span class=\"searchmatch\">stok</span>). Heurter, se cogner, choquer ou rencontrer rudement. — Alé-a-<span class=\"searchmatch\">stok</span> d’inn sakî : heurter quelqu’un. — J’ala-t-a-<span class=\"searchmatch\">stok</span> d’inn", "timestamp": "2026-03-08T17:07:44Z"}, {"ns": 0, "title": "Dictionnaire wallon-français (Cambresier)/Stoké", "pageid": 2704335, "size": 242, "wordcount": 84, "snippet": "djvuR.-H.-J. Cambresier - Dictionnaire walon-françois, 1787.djvu/9173  <
… [1929 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor name,url in [('austen','https://projekt-gutenberg.org/authors/jane-austen/'),('shelley','https://projekt-gutenberg.org/authors/mary-shelley/')]:\n    r=requests.get(url,he … [548 caractères tronqués]`

  ```
=== austen 200 89082
https://projekt-gutenberg.org/authors/jane-austen/books/die-schoene-cassandra | Die schöne Cassandra                                                                                
https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil | Stolz und Vorurtheil                                                                                
https://projekt-gutenberg.org/authors/jane-austen/books/anna | Anna                                                                                                
https://projekt-gutenberg.org/authors/jane-austen/books/edgar-und-emma | Edgar und Emma                                                                                      
=== shelley 200 84039
https://projekt-gutenberg.org/authors/percy-bysshe-shelley | Percy Bysshe Shelley
https://projekt-gutenberg.org/authors/mary-shelley/books/frankenstein-oder-der-moderne-prometheus | Frankenstein oder Der moderne Prometheus
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor q in ['Vorurteil','Pride and Prejudice German','Austen German','Frankenstein German','Shelley German','Stolz']:\n    r=requests.get('https://www.gutenberg.org/ebooks/searc … [608 caractères tronqués]`

  ```
=== Vorurteil 200 7236
=== Pride and Prejudice German 200 7372
=== Austen German 200 7268
=== Frankenstein German 200 7316
=== Shelley German 200 9516
/ebooks/52790 History of a Six Weeks' Tour Through a Part of France, Switzerland, Germany, and Holland:
Mary Wollstonecraft Shelley and Percy Bysshe Shelley
217 downloads | Mary Wollstonecraft Shelley and Percy Bysshe Shelley
217 downloads
/ebooks/74280 Rambles in Germany and Italy in 1840, 1842, and 1843, vol. 1 of 2
Mary Wollstonecraft Shelley
132 downloads | Mary Wollstonecraft Shelley
132 downloads
/ebooks/74301 Rambles in Germany and Italy in 1840, 1842, and 1843, vol. 2 of 2
Mary Wollstonecraft Shelley
91 downloads | Mary Wollstonecraft Shelley
91 downloads
=== Stolz 200 11453
/ebooks/38402 Geschichten vom lieben Gott (German)
Rainer Maria Rilke
162 downloads | Rainer Maria Rilke
162 downloads
/ebooks/16909 The Halo
Freifrau von Betsey Riddle Hutten zum Stolzenberg
139 downloads | Freifrau von Betsey Riddle Hutten zum Stolzenberg
139 downloads
/ebooks/30777 A Casa do Saltimbanco (Portuguese)
Mme. de Stolz
119 downloads | Mme. de Stolz
119 downloads
/ebooks/22167 C. F. Gellerts Sämmtliche Schriften (German)
Christian Fürchtegot
… [591 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor q in ['verwandlung','kafka','stolz vorurteil','frankenstein']:\n    r=requests.get('https://projekt-gutenberg.org/',params={'s':q},headers=UA,timeout=30)\n    print('=== sear … [420 caractères tronqués]`

  ```
=== search verwandlung 200 90693 https://projekt-gutenberg.org/?s=verwandlung
=== search kafka 200 90597 https://projekt-gutenberg.org/?s=kafka
=== search stolz vorurteil 200 90757 https://projekt-gutenberg.org/?s=stolz+vorurteil
=== search frankenstein 200 90709 https://projekt-gutenberg.org/?s=frankenstein
  ```

