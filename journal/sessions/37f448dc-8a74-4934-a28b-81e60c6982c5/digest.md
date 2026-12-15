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

### 🤖 Assistant

⏵ Récupération des pages Projekt Gutenberg-DE (Austen, Shelley, Kafka) et recherche Dracula FR sur Gutenberg.org.

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor name,url in [('austen','https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil'),('shelley','https://projekt-gutenberg.org/authors/mary-shelley/books … [288 caractères tronqués]`

  ```
=== austen 200 155564 UTF-8 utf-8 https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/
<!DOCTYPE html>
<html lang="de" prefix="og: https://ogp.me/ns#">
<head>
	<meta charset="UTF-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Suchmaschinen-Optimierung durch Rank Math PRO - https://rankmath.com/ -->
<title>Stolz und Vorurtheil – Jane Austen</title>
<meta name="description" content="E-Books"/>
<meta name="robots" content="index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large"/>
<link rel="canonical" href="https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/" />
<meta property="og:locale" content="de_DE" />
<meta property="og:type" content="article" />
<meta property="og:title" content="EPUBs auf einem Lesegerät speichern - Projekt Gutenberg" />
<meta property="og:description" content="E-Books" />
<meta property="og:url" content="https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/" />
<meta property="og:site_name" content="Projekt Gutenberg" />
<meta property="og:updated_time" content="2026-06-17T14:16:42+00:00" />
<meta property="og:image" content="https://projekt-gutenberg.
… [4047 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor url in ['https://projekt-gutenberg.org/authors/franz-kafka/','https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung','https://www.gutenberg.org/ebooks/22 … [610 caractères tronqués]`

  ```
=== https://projekt-gutenberg.org/authors/franz-kafka/ 200 111171 https://projekt-gutenberg.org/authors/franz-kafka/
https://projekt-gutenberg.org/authors/franz-kafka/books/brief-an-den-vater | Brief an den Vater
https://projekt-gutenberg.org/authors/franz-kafka/books/das-schloss | Das Schloß                                                                      
https://projekt-gutenberg.org/authors/franz-kafka/books/der-bau | Der Bau                                                                         
https://projekt-gutenberg.org/authors/franz-kafka/books/die-acht-oktavhefte | Die Acht Oktavhefte                                                             
https://projekt-gutenberg.org/authors/franz-kafka/books/franz-kafka-amerika | Franz Kafka: Amerika                                                            
https://projekt-gutenberg.org/authors/franz-kafka/books/franz-kafka-aphorismen | Franz Kafka: Aphorismen
https://projekt-gutenberg.org/authors/franz-kafka/books/franz-kafka-blumfeld-ein-aelterer-junggeselle | Franz Kafka: Blumfeld, ein älterer Junggeselle
https://projekt-gutenberg.org/authors/franz-kafka/books/franz-kafka-erzaehlungen-i | Franz Kafka: Erzählungen I
htt
… [3035 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor q in ['Dracula','Dracula french','Dracula Stoker']:\n    r=requests.get('https://www.gutenberg.org/ebooks/search/',params={'query':q},headers=UA,timeout=30)\n    print('== … [496 caractères tronqués]`

  ```
=== Dracula 200 10386
/ebooks/345 Dracula
Bram Stoker
22729 downloads | Bram Stoker
22729 downloads
/ebooks/45839 Dracula
Bram Stoker
1158 downloads | Bram Stoker
1158 downloads
/ebooks/10150 Dracula's Guest
Bram Stoker
829 downloads | Bram Stoker
829 downloads
/ebooks/19797 Dracula
Bram Stoker
486 downloads | Bram Stoker
486 downloads
/ebooks/6534 Dracula
Bram Stoker
129 downloads | Bram Stoker
129 downloads
/ebooks/69347 Drakula: angol regény (Hungarian)
Bram Stoker
95 downloads | Bram Stoker
95 downloads
=== Dracula french 200 7276
=== Dracula Stoker 200 10041
/ebooks/345 Dracula
Bram Stoker
22729 downloads | Bram Stoker
22729 downloads
/ebooks/45839 Dracula
Bram Stoker
1158 downloads | Bram Stoker
1158 downloads
/ebooks/10150 Dracula's Guest
Bram Stoker
829 downloads | Bram Stoker
829 downloads
/ebooks/19797 Dracula
Bram Stoker
486 downloads | Bram Stoker
486 downloads
/ebooks/6534 Dracula
Bram Stoker
129 downloads | Bram Stoker
129 downloads
/ebooks/69347 Drakula: angol regény (Hungarian)
Bram Stoker
95 downloads | Bram Stoker
95 downloads
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor url in ['https://www.gutenberg.org/cache/epub/22367/pg22367.txt','https://www.gutenberg.org/ebooks/22367.txt.utf-8']:\n    try:\n        r=requests.get(url,headers=UA,timeout … [243 caractères tronqués]`

  ```
=== https://www.gutenberg.org/cache/epub/22367/pg22367.txt 200 145983 text/plain; charset=utf-8
The Project Gutenberg eBook of Die Verwandlung
    
This eBook is for the use of anyone anywhere in the United States and
most other parts of the world at no cost and with almost no restrictions
whatsoever. You may copy it, give it away or re-use it under the terms
of the Project Gutenberg License included with this eBook or online
at www.gutenberg.org. If you are not located in the United States,
you will have to check the laws of the country where you are located
before using this eBoo
=== https://www.gutenberg.org/ebooks/22367.txt.utf-8 200 145983 text/plain; charset=utf-8
The Project Gutenberg eBook of Die Verwandlung
    
This eBook is for the use of anyone anywhere in the United States and
most other parts of the world at no cost and with almost no restrictions
whatsoever. You may copy it, give it away or re-use it under the terms
of the Project Gutenberg License included with this eBook or online
at www.gutenberg.org. If you are not located in the United States,
you will have to check the laws of the country where you are located
before using this eBoo
  ```

### 🤖 Assistant

⏵ Analyse de la structure HTML des pages Projekt Gutenberg-DE (chapitres, contenu, navigation).

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor name,url in [('austen','https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/'),('shelley','https://projekt-gutenber … [1176 caractères tronqués]`

  ```
=== austen len 155564 status 200
links 66
  https://www.awin1.com/cread.php?awinmid=14158&awinaffid=2737436&ued=https%3A%2F%2Fwww.thalia.de%2Fsuche%2F%3Fsq%3Dtredition%252C%2520Stolz%2520und%2520Vorurtheil%252C%2520Jane%2520Austen%252C%2520Buch | Bei Thalia
  https://www.awin1.com/cread.php?awinmid=17358&awinaffid=2737436&ued=https%3A%2F%2Fwww.genialokal.de%2FSuche%2F%3Fq%3DJane%2BAusten%2BStolz%2Bund%2BVorurtheil | Lokale Buchhandlung
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/1 | 1 Titelseite
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/2 | 2 Erstes Capitel.
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/3 | 3 Zweites Capitel.
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/4 | 4 Drittes Capitel.
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/5 | 5 Viertes Capitel.
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/6 | 6 Fünftes Capitel.
  https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/7 | 7 Sechstes Capit
… [13232 caractères tronqués]
  ```

- **bash** `{"command": "ls /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts | sed 's/.*_//' | sort | uniq -c | head; echo \"---\"; ls /home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts | grep -vE '_en\\.txt$' | head -20; echo \"count non … [178 caractères tronqués]`

  ```
1 00008c03e9b4.txt
      1 00527493dd5e.txt
      1 007d24499916.txt
      1 010ad3a9a64d.txt
      1 015b6e0431f4.txt
      1 018ef0d986fa.txt
      1 01c51c2199e7.txt
      1 0417ba47498c.txt
      1 0426ac76ad7c.txt
      1 04c8038a21ed.txt
---
pg21801_de.txt
pg2229_de.txt
pg23756_de.txt
pg24746_de.txt
pg25721_de.txt
pg27220_de.txt
pg31284_de.txt
pg34811_de.txt
pg35312_de.txt
pg40739_de.txt
pg48040_de.txt
pg49501_de.txt
pg50285_de.txt
pg50528_de.txt
pg55487_de.txt
pg56156_de.txt
pg60353_de.txt
pg65661_de.txt
pg65662_de.txt
pg66452_de.txt
count non-en:
410
[stderr]
uniq: write error: Broken pipe
grep: write error: Broken pipe
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor url in ['https://gutendex.com/books?search=dracula&languages=fr','https://www.gutenberg.org/ebooks/search/?query=vampire&lang=fr','https://www.gutenberg.org/ebooks/search/?qu … [298 caractères tronqués]`

  ```
ERR https://gutendex.com/books?search=dracula&languages=fr HTTPSConnectionPool(host='gutendex.com', port=443): Read timed out. (read timeout=30)
=== https://www.gutenberg.org/ebooks/search/?query=vampire&lang=fr 200 19001
<!DOCTYPE html> <!--  DON'T USE THIS PAGE FOR SCRAPING.  Seriously. You'll only get your IP blocked.  Download https://www.gutenberg.org/feeds/catalog.rdf.bz2 instead, which contains *all* Project Gutenberg metadata in one RDF/XML file.  --><html lang="fr-FR">     <head> <style> .icon   { background: transparent url(/pics/sprite.png) 0 0 no-repeat; } .page_content a.subtle_link:link {color:currentColor; text-decoration: none;} .page_content a.subtle_link:hover {color:#003366} </style> <link rel="stylesheet" type="text/css" href="/gutenberg/gutenberg-globals.css?v=5"> <script>// var canonical_u
=== https://www.gutenberg.org/ebooks/search/?query=dracula&lang=fr 200 10454
<!DOCTYPE html> <!--  DON'T USE THIS PAGE FOR SCRAPING.  Seriously. You'll only get your IP blocked.  Download https://www.gutenberg.org/feeds/catalog.rdf.bz2 instead, which contains *all* Project Gutenberg metadata in one RDF/XML file.  --><html lang="fr-FR">     <head> <style> .icon   { background
… [300 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des `full_texts` Panini (410 fichiers non-anglais) et de `gutenberg_meta.db` pour les œuvres cibles.

- **bash** `{"command": "python3 - <<'PY'\nimport os,re,collections\nd='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts'\nfiles=os.listdir(d)\nc=collections.Counter()\nfor f in files:\n    m=re.search(r'_([a-z]{2})\\.txt$',f)\n    c[m.group(1) if m else '?']+=1\nprint(len( … [209 caractères tronqués]`

  ```
2269 Counter({'en': 1859, '?': 381, 'de': 29})
pg22367 []
pg345 ['pg345_en.txt']
pg84 ['pg8419_en.txt', 'pg8438_en.txt', 'pg844_en.txt', 'pg8486_en.txt', 'pg8492_en.txt', 'pg84_en.txt']
pg1342 ['pg1342_en.txt']
pg50098 []
pg228 ['pg22800_en.txt', 'pg22815_en.txt', 'pg22820_en.txt', 'pg22822_en.txt', 'pg22831_en.txt', 'pg22849_en.txt', 'pg22872_en.txt', 'pg22874_en.txt', 'pg22879_en.txt', 'pg228_en.txt']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sqlite3\np='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/gutenberg_meta.db'\ncon=sqlite3.connect('file:'+p+'?mode=ro',uri=True)\nfor r in con.execute(\"select name, sql from sqlite_master where type='table'\"):\n    print(r[0], r[1 … [379 caractères tronqués]`

  ```
books CREATE TABLE books (
    id INTEGER PRIMARY KEY, title TEXT, lang TEXT, authors TEXT,
    subjects TEXT, downloads INTEGER, url TEXT, fetched INTEGER DEFAULT 0
)
books rows 1999
[(10, 'The King James Version of the Bible', 'en', '', 'Bible', 17381, 'https://gutenberg.org/ebooks/10', 1), (11, "Alice's Adventures in Wonderland", 'en', 'Carroll, Lewis', "Alice (Fictitious character from Carroll) -- Juvenile fiction, Children's stories, Fantasy fiction, Imaginary places -- Juvenile fiction", 73700, 'https://gutenberg.org/ebooks/11', 1), (12, 'Through the Looking-Glass', 'en', 'Carroll, Lewis', "Alice (Fictitious character from Carroll) -- Juvenile fiction, Children's stories, Fantasy fiction, Imaginary places -- Juvenile fiction", 13653, 'https://gutenberg.org/ebooks/12', 1)]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport os\nd='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts'\nfiles=sorted(os.listdir(d))\n# look for German/French titles via first 3KB\nneedles=['Die Verwandlung','Verwandlung','Stolz und','Vorurtheil','Vorurteil','Frankenstei … [544 caractères tronqués]`

  ```
1
('pg35312_de.txt', 'Stolz und')
  ```

### 🤖 Assistant

⏵ Recherche dans `gutenberg_meta.db` et les fichiers sans suffixe des `full_texts`.

- **bash** `{"command": "python3 - <<'PY'\nimport sqlite3\np='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/gutenberg_meta.db'\ncon=sqlite3.connect('file:'+p+'?mode=ro',uri=True)\nprint('langs', con.execute(\"select lang,count(*) from books group by lang\").fetchall())\nfor pat in  … [392 caractères tronqués]`

  ```
langs [('de', 30), ('en', 1969)]
=== %Verwandl% 0
=== %Kafka% 1
(5200, 'Metamorphosis', 'en', 'Kafka, Franz')
=== %Vorurteil% 0
=== %Vorurtheil% 0
=== %Stolz% 0
=== %Austen% 18
(105, 'Persuasion', 'en', 'Austen, Jane')
(121, 'Northanger Abbey', 'en', 'Austen, Jane')
(141, 'Mansfield Park', 'en', 'Austen, Jane')
(158, 'Emma', 'en', 'Austen, Jane')
(161, 'Sense and Sensibility', 'en', 'Austen, Jane')
(1212, 'Love and Freindship [sic]', 'en', 'Austen, Jane')
(1342, 'Pride and Prejudice', 'en', 'Austen, Jane')
(19839, 'Emma', 'en', 'Austen, Jane')
(20682, 'Northanger Abbey', 'en', 'Austen, Jane')
(20686, 'Pride and Prejudice', 'en', 'Austen, Jane')
(20687, 'Pride and Prejudice', 'en', 'Austen, Jane')
(21839, 'Sense and Sensibility', 'en', 'Austen, Jane')
(22536, 'Jane Austen, Her Life and Letters: A Family Record', 'en', 'Austen-Leigh, William, Austen-Leigh, Richard Arthur')
(22962, 'Mansfield Park', 'en', 'Austen, Jane')
(22964, 'Sense and Sensibility', 'en', 'Austen, Jane')
(26301, 'Pride and Prejudice', 'en', 'Austen, Jane')
(31100, 'The Complete Project Gutenberg Works of Jane Austen: A Linked Index of all PG Editions of Jane Austen', 'en', 'Austen, Jane')
(42671, 'Pride and Prejud
… [783 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport os,random\nd='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts'\nfiles=[f for f in os.listdir(d) if not f.startswith('pg')]\nprint(len(files), files[:15])\nfor f in files[:3]:\n    p=os.path.join(d,f)\n    b=open(p,'rb').rea … [115 caractères tronqués]`

  ```
381 ['wp_de_44309883b5e1.txt', 'wp_de_53371e98ab97.txt', 'wp_de_a368ceec8483.txt', 'wp_de_b27fe102111c.txt', 'wp_de_ba653ee33017.txt', 'wp_de_f4befba81eb0.txt', 'wp_de_f96782fa3405.txt', 'wp_en_00527493dd5e.txt', 'wp_en_007d24499916.txt', 'wp_en_010ad3a9a64d.txt', 'wp_en_015b6e0431f4.txt', 'wp_en_018ef0d986fa.txt', 'wp_en_01c51c2199e7.txt', 'wp_en_0417ba47498c.txt', 'wp_en_0426ac76ad7c.txt']
=== wp_de_44309883b5e1.txt 404 b'Der Yamani (arabisch \xd8\xa7\xd9\x84\xd9\x8a\xd9\x85\xd8\xa7\xd9\x86\xd9\x8a, DMG al-Yam\xc4\x81n\xc4\xab) ist eine Figur der schiitischen Eschatologie. Nach schiitischer \xc3\x9cberlieferung soll er vor dem Erscheinen des verborgenen Mahdi auftreten, um die '
=== wp_de_53371e98ab97.txt 4632 b'Religion (von lateinisch religio  \xe2\x80\x9agewissenhafte Ber\xc3\xbccksichtigung, Sorgfalt\xe2\x80\x98, zu lateinisch relegere  \xe2\x80\x9abedenken, achtgeben\xe2\x80\x98, urspr\xc3\xbcnglich gemeint ist \xe2\x80\x9edie gewissenhafte Sorgfalt in der Bea'
=== wp_de_a368ceec8483.txt 810 b'Die Mand\xc3\xa4er (von mand\xc3\xa4isch \xe0\xa1\x8c\xe0\xa1\x80\xe0\xa1\x8d\xe0\xa1\x83\xe0\xa1\x80, aram\xc3\xa4isch \xd7\x9e\xd7\xa0\xd7\x93\xd7\xa2 manda\xe2\x80\x98, \xe2\x80\x9e
… [200 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nr=requests.get('https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/chapter/2',headers=UA,timeout=30)\nprint(r.status_code,l … [704 caractères tronqués]`

  ```
200 350197 UTF-8 utf-8
title Die Verwandlung – Franz Kafka
main 1 [241966]
#content 1 [242793]
Kapitel 2 Kapitel 2 A− A+ Lesemodus Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem ungeheueren Ungeziefer verwandelt. Er lag auf seinem panzerartig harten Rücken und sah, wenn er den Kopf ein wenig hob, seinen gewölbten, braunen, von bogenförmigen Versteifungen geteilten Bauch, auf dessen Höhe sich die Bettdecke, zum gänzlichen Niedergleiten bereit, kaum noch erhalten konnte. Seine vielen, im Vergleich zu seinem sonstigen Umfang kläglich dünnen Beine flimmerten ihm hilflos vor den Augen. »Was ist mit mir geschehen?«, dachte er. Es war kein Traum. Sein Zimmer, ein richtiges, nur etwas zu kleines Menschenzimmer, lag ruhig zwischen den vier wohlbekannten Wänden. Über dem Tisch, auf dem eine auseinandergepackte Musterkollektion von Tuchwaren ausgebreitet war – Samsa war Reisender – hing das Bild, das er vor kurzem aus einer illustrierten Zeitschrift ausgeschnitten und in einem hübschen, vergoldeten Rahmen untergebracht hatte. Es stellte 
---links---
https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/chapter/1 | 1 Titels
… [309 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection fine du DOM des chapitres PG-DE (contenu vs contrôles de lecture).

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nurl='https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/2'\nr=requests.get(url,headers=UA,timeout=30)\nsoup=Be … [719 caractères tronqués]`

  ```
main len html 14508
 div ['book-reader__chapter-header'] None 25 'Kapitel 2 Erstes Capitel.'
   span ['book-reader__chapter-badge'] None 9 'Kapitel 2'
   h2 ['book-reader__chapter-heading'] None 15 'Erstes Capitel.'
 div ['book-reader__font-controls'] None 15 'A− A+ Lesemodus'
   button ['book-reader__font-button'] None 2 'A−'
   button ['book-reader__font-button'] None 2 'A+'
   button ['book-reader__font-button', 'book-reader__reading-mode-toggle'] None 9 'Lesemodus'
 div ['book-reader__chapter-text'] None 5279 'Erster Theil. N ichts ist leichter vorauszusetzen, als daß ein junger, reicher, '
   div ['book-reader__chapter-content-wrapper'] None 5279 'Erster Theil. N ichts ist leichter vorauszusetzen, als daß ein junger, reicher, '
     h2 None None 13 'Erster Theil.'
     hr ['short'] None 0 ''
     p None None 129 'N ichts ist leichter vorauszusetzen, als daß ein junger, reicher, unverheirathet'
       span ['big'] None 1 'N'
     p None None 372 'So wenig nun auch die Bewohner der Grafschaft Hertfordshire von den Neigungen un'
     p None None 152 '»Lieber Bennet! weißt Du schon, daß Netherfield-Park nun endlich verpachtet ist?'
     p None None 7 '»Nein!«'
     p None None 76 
… [5597 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor name,url in [('austen','https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/'),('shelley','https://projekt-gutenberg.org/authors/mary-shelley/book … [400 caractères tronqués]`

  ```
=== austen
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
https://projekt-gutenberg.org/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fprojekt-gutenberg.org%2Fepubs-auf-einem-lesegeraet-speichern%2F
https://projekt-gutenberg.org/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fprojekt-gutenberg.org%2Fepubs-auf-einem-lesegeraet-speichern%2F&#038;format=xml
https://projekt-gutenberg.org/bibliothek/meistgelesen/
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
=== shelley
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
https://projekt-gutenberg.org/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fprojekt-gutenberg.org%2Fepubs-auf-einem-lesegeraet-speichern%2F
https://projekt-gutenberg.org/wp-json/oembed/1.0/embed?url=https%3A%2F%2Fprojekt-gutenberg.org%2Fepubs-auf-einem-lesegeraet-speichern%2F&#038;format=xml
https://projekt-gutenberg.org/bibliothek/meistgelesen/
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
=== kafka
https://projekt-gutenberg.org/epubs-auf-einem-lesegeraet-speichern/
h
… [479 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor ch in [1,2]:\n    url=f'https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/chapter/{ch}'\n    r=requests.get(url,headers=U … [331 caractères tronqués]`

  ```
=== ch 1 len 101858 textlen 246
Kapitel 1 Titelseite A− A+ Lesemodus Die Verwandlung Zuerst erschienen: 1915 Die Verwandlung · Franz Kafka Kapitel 1: Titelseite A− A+ ← → Lesemodus schließen ✕ Die Verwandlung Zuerst erschienen: 1915 ← Vorheriges Kapitel 1 / 2 Nächstes Kapitel →
...TAIL...
Kapitel 1 Titelseite A− A+ Lesemodus Die Verwandlung Zuerst erschienen: 1915 Die Verwandlung · Franz Kafka Kapitel 1: Titelseite A− A+ ← → Lesemodus schließen ✕ Die Verwandlung Zuerst erschienen: 1915 ← Vorheriges Kapitel 1 / 2 Nächstes Kapitel →
=== ch 2 len 350197 textlen 241966
Kapitel 2 Kapitel 2 A− A+ Lesemodus Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem ungeheueren Ungeziefer verwandelt. Er lag auf seinem panzerartig harten Rücken und sah, wenn er den Kopf ein wenig hob, seinen gewölbten, braunen, von bogenförmigen Versteifungen geteilten Bauch, auf dessen Höhe sich die Bettdecke, zum gänzlichen Niedergleiten bereit, kaum noch erhalten konnte. Seine vielen, im Vergleich zu seinem sonstigen Umfang kläglich dünnen Beine flimmerten ihm hilflos vor den Augen. »Was ist mit mir geschehen?«, dachte er. Es war kein Traum. Sein Zimmer, ein richt
… [784 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche complémentaire de Dracula FR (full_texts, Wikisource multi-namespaces) et classification des `full_texts`.

- **bash** `{"command": "python3 - <<'PY'\nimport os,re,collections\nd='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts'\nfiles=os.listdir(d)\npref=collections.Counter(f.split('_')[0] for f in files)\nprint(pref.most_common(20))\n# find all files not pg and not wp\nother=[ … [301 caractères tronqués]`

  ```
[('wp', 381), ('pg10002', 1), ('pg10007', 1), ('pg1001', 1), ('pg100', 1), ('pg10102', 1), ('pg10148', 1), ('pg1023', 1), ('pg103', 1), ('pg1041', 1), ('pg10441', 1), ('pg105', 1), ('pg10615', 1), ('pg10623', 1), ('pg10625', 1), ('pg10636', 1), ('pg1063', 1), ('pg10676', 1), ('pg10681', 1), ('pg1079', 1)]
other 0 []
wp langs Counter({'en': 305, 'fr': 69, 'de': 7})
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport os\nd='/home/stephane/Data13TB/stephane/GitHub/Panini/research/data/mass_ingestion/full_texts'\nneedles=[b'Dracula',b'Bram Stoker',b'Van Helsing',b'Mina Harker']\nhits=[]\nfor f in os.listdir(d):\n    p=os.path.join(d,f)\n    try:\n        with open(p,'rb') as f … [364 caractères tronqués]`

  ```
2
('pg19797_en.txt', 24576, ['Dracula', 'Bram Stoker'])
('pg345_en.txt', 890348, ['Dracula', 'Bram Stoker', 'Van Helsing', 'Mina Harker'])
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,json\nUA={\"User-Agent\":\"Drave-corpus/1.0 (recherche locale; contact: stephane)\"}\nS=requests.Session(); S.headers.update(UA)\n# siteinfo namespaces\nr=S.get('https://fr.wikisource.org/w/api.php',params={'action':'query','meta':'siteinfo','siprop':'n … [832 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
KeyError: 'name'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor q in ['dracula','vampire']:\n    r=requests.get('https://www.gutenberg.org/ebooks/search/',params={'query':q,'lang':'fr'},headers=UA,timeout … [536 caractères tronqués]`

  ```
=== dracula 200 booklinks 6
/ebooks/345 Dracula | Bram Stoker
/ebooks/45839 Dracula | Bram Stoker
/ebooks/10150 Dracula's Guest | Bram Stoker
/ebooks/19797 Dracula | Bram Stoker
/ebooks/6534 Dracula | Bram Stoker
/ebooks/69347 Drakula: angol regény (Hungarian) | Bram Stoker
Books: dracula - Project Gutenberg Skip to main content Open Search X Close Search Go! Donate About ▼ About Project Gutenberg Reading Options & Kindle Contact Us History & Philosophy Help Pages Offline Catalogs Donate Frequently Downloaded Main Categories Reading Lists Search Options Frequently Down
=== vampire 200 booklinks 25
/ebooks/345 Dracula | Bram Stoker
/ebooks/10007 Carmilla | Joseph Sheridan Le Fanu
/ebooks/6087 The Vampyre; a Tale | John William Polidori
/ebooks/22373 Russian Fairy Tales: A Choice Collection of Muscovite Folk-lore | None
/ebooks/45839 Dracula | Bram Stoker
/ebooks/2400 Vikram and the Vampire: Classic Hindu Tales of Adventure, Magic, and Romance | Sir Richard Francis Burton
/ebooks/69700 The case-book of Sherlock Holmes | Arthur Conan Doyle
/ebooks/14833 Varney the vampyre; or, the feast of blood | Thomas Peckett Prest and James Malcolm Rymer
/ebooks/28917 Carmilla | Joseph Sheridan Le
… [1081 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des pages de titre, de l'introduction Shelley et de la structure interne (Kafka/Austen).

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\ndef show(url):\n    r=requests.get(url,headers=UA,timeout=30)\n    soup=BeautifulSoup(r.text,'html.parser')\n    c=soup.select_one('.book-reader__c … [1117 caractères tronqués]`

  ```
=== stolz-und-vorurtheil/chapter/1 status 200 heading= 'Titelseite' textlen 246
  top tags [('div', ['book-reader__chapter-content-wrapper'])]
   Stolz und Vorurtheil Ein Roman frei nach dem Englischen von Louise Marezoll Leipzig, bei C. H. F. Hartmann 1830 3 Bde., 190, 178 & 227 S. Originalausgabe: ›Pride and Prejudice‹ (Anonym, 1813) Die Errata (Bd. 3, S. 227) sind im Text eingearbeitet.
   TAIL... Stolz und Vorurtheil Ein Roman frei nach dem Englischen von Louise Marezoll Leipzig, bei C. H. F. Hartmann 1830 3 Bde., 190, 178 & 227 S. Originalausgabe: ›Pride and Prejudice‹ (Anonym, 1813) Die Errata (Bd. 3, S. 227) sind im Text eingearbeitet.
=== frankenstein-oder-der-moderne-prometheus/chapter/1 status 200 heading= 'Titelseite' textlen 111
  top tags [('div', ['book-reader__chapter-content-wrapper'])]
   Frankenstein oder Der moderne Prometheus Deutsch von Heinz Widtmann 1908 Diese Übersetzung erschien zuerst 1908
   TAIL... Frankenstein oder Der moderne Prometheus Deutsch von Heinz Widtmann 1908 Diese Übersetzung erschien zuerst 1908
=== frankenstein-oder-der-moderne-prometheus/chapter/2 status 200 heading= 'Einführung' textlen 6848
  top tags [('div', ['book-reader__chapter-cont
… [3065 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,json\nUA={\"User-Agent\":\"Drave-corpus/1.0 (recherche locale; contact: stephane)\"}\nS=requests.Session(); S.headers.update(UA)\nr=S.get('https://fr.wikisource.org/w/api.php',params={'action':'query','meta':'siteinfo','siprop':'namespaces','format':'js … [1436 caractères tronqués]`

  ```
{'-2': 'Média', '-1': 'Spécial', '0': '', '102': 'Auteur', '104': 'Page', '106': 'Portail', '112': 'Livre'}
=== "Bram Stoker" None
{'totalhits': 4} [('Auteur:Bram Stoker', '◄\xa0Auteur·ices\xa0S \xa0\xa0Fac-similés \xa0\xa0Biographie \xa0\xa0Citations \xa0\xa0Médias \xa0\xa0Données\xa0struct'), ('Auteur:Lucie Paul-Margueritte', 'sa sœur Ève 1952\xa0: Bacchanale après décès\xa0 1953\xa0: L’Amour en flèches\xa0 <span clas'), ('Auteur:Ève Paul-Margueritte', '(1864-1869), 1911 W. R. H. Trowbridge Sept belles pécheresses, 1914 <span class='), ('Portail:Littérature de langue anglaise', 'George du Maurier\xa0· H. Rider Haggard\xa0· Oscar Wilde\xa0· Arthur Conan Doyle\xa0· <span ')]
=== Drak None
[]
=== Dracula|Dracula (roman)|Dracula (Stoker)|Le Vampire (Stoker) None
[('Dracula', '', None), ('Dracula (roman)', '', None), ('Dracula (Stoker)', '', None), ('Le Vampire (Stoker)', '', None)]
  ```

- **bash** `{"command": "grep -n -i -m 10 \"introduction\\|introduction\" /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/frankenstein/frankenstein_en.txt | head; echo \"---\"; head -80 /home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/franke … [101 caractères tronqués]`

  ```
1109:The next morning I delivered my letters of introduction and paid a visit to
4035:firm hold on my mind; perhaps, if my first introduction to humanity had
5058:introduction that I had brought with me, addressed to the most
---



Letter 1

_To Mrs. Saville, England._


St. Petersburgh, Dec. 11th, 17—.


You will rejoice to hear that no disaster has accompanied the
commencement of an enterprise which you have regarded with such evil
forebodings. I arrived here yesterday, and my first task is to assure
my dear sister of my welfare and increasing confidence in the success
of my undertaking.

I am already far north of London, and as I walk in the streets of
Petersburgh, I feel a cold northern breeze play upon my cheeks, which
braces my nerves and fills me with delight. Do you understand this
feeling? This breeze, which has travelled from the regions towards
which I am advancing, gives me a foretaste of those icy climes.
Inspirited by this wind of promise, my daydreams become more fervent
and vivid. I try in vain to be persuaded that the pole is the seat of
frost and desolation; it ever presents itself to my imagination as the
region of beauty and delight. There, Margaret, the sun is
… [983 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la structure Kafka (sections) et de la page Auteur:Bram Stoker, puis écriture du collecteur.

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nurl='https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/chapter/2'\nr=requests.get(url,headers=UA,timeout=30)\nsoup=Beautif … [881 caractères tronqués]`

  ```
h tags []
hr 0 p 117 div 1
wrapper children tags [('p', 509), ('p', 634), ('p', 740), ('p', 827), ('p', 1209), ('p', 1670), ('p', 208), ('p', 1778), ('p', 687), ('p', 704), ('p', 601), ('p', 602), ('p', 1091), ('p', 814), ('p', 771), ('p', 1981), ('p', 640), ('p', 354), ('p', 1047), ('p', 683)]
n direct children 117
short paras 0 []
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Drave-corpus/1.0 (recherche locale; contact: stephane)\"}\nS=requests.Session(); S.headers.update(UA)\nr=S.get('https://fr.wikisource.org/w/api.php',params={'action':'query','prop':'revisions','rvprop':'content','titles':'Auteur:Br … [324 caractères tronqués]`

  ```
Auteur:Bram Stoker None
{{Auteur
|contenu=

== Œuvres ==

=== Romans ===
* The Chain of Destiny (1875)
* The Snake's Pass (1890)
* The Watter's Mou (1895)
* The Shoulder of Shasta (1895)
* [[Dracula]] (1897) (trad. E. et L. Paul-Margueritte, 1920), [http://catalogue.bnf.fr/ark:/12148/cb31409902j cat BNF]
* Miss Betty (1898)
* The Mystery of the Sea (1902)
* The Jewel of Seven Stars (''Le Joyau des sept étoiles'') (1903)
* The Man (Stoker novel) (connu aussi sous le titre ''The Gates of Life'') (1905)
* Lady Athlyne (1908)
* The Lady of the Shroud (La Dame au linceul) (1909)
* The Lair of the White Worm (Le Repaire du ver blanc) (1911)

=== Recueils de nouvelles ===
* L'Invité de Dracula (Dracula's Guest) (1914) 
}}

{{Portail|Littérature de langue anglaise}}

[[Catégorie:Auteurs irlandais]]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\n# List all Stoker results with languages from Gutenberg search\nr=requests.get('https://www.gutenberg.org/ebooks/search/',params={'query':'Stoke … [448 caractères tronqués]`

  ```
status 200 n 25
/ebooks/345 Dracula | Bram Stoker
/ebooks/45839 Dracula | Bram Stoker
/ebooks/10150 Dracula's Guest | Bram Stoker
/ebooks/19797 Dracula | Bram Stoker
/ebooks/3781 The Jewel of Seven Stars | Bram Stoker
/ebooks/1188 The Lair of the White Worm | Bram Stoker
/ebooks/42455 The Mystery of the Sea | Bram Stoker
/ebooks/68779 Personal reminiscences of Henry Irving | Bram Stoker
/ebooks/69402 Twice round the clock; or, The hours of the day and night in London | George Augustus Sala
/ebooks/3095 The Lady of the Shroud | Bram Stoker
/ebooks/51391 Famous Impostors | Bram Stoker
/ebooks/2520 The Man | Bram Stoker
/ebooks/65799 Lady Athlyne | Bram Stoker
/ebooks/59671 Index of the Project Gutenberg Works of Bram Stoker | Bram Stoker
/ebooks/26668 The Strange Adventures of Captain Dangerous, Vol. 2 | George Augustus Sala
/ebooks/6534 Dracula | Bram Stoker
/ebooks/26667 The Strange Adventures of Captain Dangerous, Vol. 1 | George Augustus Sala
/ebooks/26669 The Strange Adventures of Captain Dangerous, Vol. 3 | George Augustus Sala
/ebooks/22967 The Stoker and the Stars | Algis Budrys
/ebooks/48107 In the Line of Battle: Soldiers' Stories of the War | 
/ebooks/68966 The Snake's Pas
… [334 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du balisage des lettrines et du texte brut pour un nettoyage fidèle.

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nr=requests.get('https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/2',headers=UA,timeout=30)\nhtml=r.text\ni=html.find('Nichts ist leichter') … [357 caractères tronqués]`

  ```
idx -1

---kafka---
                  </div>
                            
                            <div class="book-reader__chapter-text">
                                                                    <div class="book-reader__chapter-content-wrapper">
                                        <p class="initial">Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem ungeheueren Ungeziefer verwandelt. Er lag auf seinem panzerartig harten Rücken und sah, wenn er den Kopf ein wenig hob, seinen gewölbten, braunen, von bogenförmigen Versteifungen geteilten Bauch, auf dessen Höhe sich die Bettdecke, zum gänzlichen Niedergleiten bereit, kaum noch erhalten konnte. Seine vielen, im Vergleich zu seinem sonstigen Umfang kläglich dünnen Beine flimmerten ihm hilflos vor d
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nr=requests.get('https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/chapter/2',headers=UA,timeout=30)\nhtml=r.text\nfor needle in ['ichts ist leichter … [212 caractères tronqués]`

  ```
NEEDLE ichts ist leichter idx 122733
eader__chapter-text">
                                                                    <div class="book-reader__chapter-content-wrapper">
                                        <h2>Erster Theil.</h2><hr class="short"><p><span class="big">N</span>ichts ist leichter vorauszusetzen, als daß ein junger, reicher, unverheiratheter Mann vor allen andern Dingen eine Frau bedarf.</p><p>So wenig nun auch die Bewohner der Grafschaft Hertfordshire von den Neigungen und Aussichten eines solchen, eben unter ihnen auftretenden fremden Mannes wußten und wi
NEEDLE class="big" idx 122713
  <div class="book-reader__chapter-text">
                                                                    <div class="book-reader__chapter-content-wrapper">
                                        <h2>Erster Theil.</h2><hr class="short"><p><span class="big">N</span>ichts ist leichter vorauszusetzen, als daß ein junger, reicher, unverheiratheter Mann vor allen andern Dingen eine Frau bedarf.</p><p>So wenig nun auch die Bewohner der Grafschaft Hertfordshire von den Neigungen und Aussichten eines solchen, eben unter ihnen auftretenden fremden 
NEEDLE Erster Theil idx 122668

… [550 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du script collecteur PG-DE (cache, extraction, contrôles) et calcul des métriques.

- **bash** `{"command": "date -Iseconds", "description": "Check current date"}`

  ```
2026-12-15T11:11:42-05:00
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/collecter_traductions_restantes.py", "content": "#!/usr/bin/env python3\n\"\"\"collecter_traductions_restantes.py — collecter les 3 traductions allemandes\nmanquantes sur Projekt Gutenberg-DE et inventorier les sou … [31577 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/collecter_traductions_restantes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du collecteur : téléchargement des 94 chapitres PG-DE et contrôles.

- **bash** `{"command": "python3 work/livres_paralleles/collecter_traductions_restantes.py", "description": "Run collector for remaining translations", "timeoutMs": 300000}`

  ```
collecte metamorphosis ...
collecte pride_prejudice ...
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que des éditions anglaises (5) et une hongroise.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_prejudice_de_faux_verifie': ('en', True, 'faux : mauvaise lang
… [466 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des résultats, des identités et des fichiers faux actuels.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-traductions-restantes.json'))\nprint('=== oeuvres ===')\nfor k,v in d['oeuvres'].items():\n    print('\\n---',k,v.get('statut'))\n    if 'metriques' in v:\n        m=v['metriques']\n        print('lignes',m['premieres_ligne … [1210 caractères tronqués]`

  ```
=== oeuvres ===

--- dracula_fr bloquee
{
 "oeuvre": "Dracula",
 "auteur": "Bram Stoker",
 "langue_attendue": "fr",
 "statut": "bloquee",
 "raison": "aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que des éditions anglaises (5) et une hongroise.",
 "preuves": {
  "a_bases_panini": {
   "backlog_gutenberg_fr": {
    "lignes": 11,
    "titres": [
     "Arsène Lupin, gentleman-cambrioleur",
     "L'île mystérieuse",
     "Le Fantôme de l'Opéra",
     "Le cas étrange du docteur Jekyll; Un logement pour la nuit",
     "Le comte de Monte-Cristo, Tome I",
     "Les crimes de l'amour: Précédé d'un avant-propos, suivi des idées sur les romans, de l'auteur des crimes de l'amour à Villeterque, d'une notice bio-bibliographique du marquis de Sade: l'homme et ses é",
     "Les enchantements de la forêt",
     "Les mille et une nuits, tome premier",
     "Les trois mousquetaires",
     "Roméo et Juliette: Tragédie",
     "Voyage au Centre de la Terre"
    ],
    "dracula_present": false
   },
   "full_texts"
… [9385 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests,re,hashlib\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nr=requests.get('https://www.gutenberg.org/cache/epub/22367/pg22367.txt',headers=UA,timeout=30)\nprint('HTTP',r.status_code,'bytes',len(r.content))\nopen('work/livres_p … [402 caractères tronqués]`

  ```
HTTP 200 bytes 145983
words total 22380
head:
The Project Gutenberg eBook of Die Verwandlung
    
This eBook is for the use of anyone anywhere in the United States and
most other parts of the world at no cost and with almost no restrictions
whatsoever. You may copy it, give it away or re-use it under the terms
of the Project Gutenberg License included with this eBook or online
at www.gutenberg.org. If you are not located in the United States,
you will have to check the laws of the country where you are located
before using this eBook.

Title: Die Verwandlung

Author: Franz Kafka


        
Release date: August 21, 2007 [eBook #22367]
                Most recently updated: December 29, 2017

Language: German

Other information and formats: www.gutenberg.org/ebooks/22367

Credits: Produced by Jana Srna, Alexander Bauer and the Online
        Distributed Proofreading Team at http://www.pgdp.net
tail:
donate, please visit: www.gutenberg.org/donate.

Section 5. General Information About Project Gutenberg electronic works

Professor Michael S. Hart was the originator of the Project
Gutenberg concept of a library of electronic works that could be
freely shared with anyone. For forty years
… [719 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\nc=pathlib.Path('work/livres_paralleles/candidats')\nfor f in ['metamorphosis_de.txt','pride_prejudice_de.txt','frankenstein_de.txt']:\n    t=(c/f).read_text('utf-8')\n    lines=[l for l in t.splitlines() if l.strip()]\n    print('===',f,'chars',len(t … [186 caractères tronqués]`

  ```
=== metamorphosis_de.txt chars 121089 lines non vides 122
HEAD: Die Verwandlung | Franz Kafka | Die Verwandlung | Zuerst erschienen: | 1915 | Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem ungeheueren Ungeziefer verwandelt. Er lag auf seinem panzerartig harten Rücken und sah, wenn er den Kopf ein wenig hob, seinen gewölbten, braunen, von bogenförmigen Versteifungen geteilten Bauch, auf dessen Höhe sich die Bettdecke, zum gänzlichen Niedergleiten bereit, kaum noch erhalten konnte. Seine vielen, im Vergleich zu seinem sonstigen Umfang kläglich dünnen Beine flimmerten ihm hilflos vor den Augen. | »Was ist m
TAIL: Da öffnete sich die Tür des Schlafzimmers, und Herr Samsa erschien in seiner Livree an einem Arm seine Frau, am anderen seine Tochter. Alle waren ein wenig verweint; Grete drückte bisweilen ihr Gesicht an den Arm des Vaters. | »Verlassen Sie sofort meine Wohnung!« sagte Herr Samsa und zeigte auf die Tür, ohne die Frauen von sich zu lassen. »Wie meinen Sie das?« sagte der mittlere der Herren etwas bestürzt und lächelte süßlich. Die zwei anderen hielten die Hände auf dem Rücken und rieben sie ununterbrochen aneinander, wie in
… [1726 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\nfor f in ['metamorphosis/metamorphosis_en.txt','pride_prejudice/pride_prejudice_en.txt','frankenstein/frankenstein_en.txt']:\n    p='/home/stephane/Data13TB/stephane/GitHub/Panin … [353 caractères tronqués]`

  ```
=== metamorphosis/metamorphosis_en.txt chars 138408 lines 2083
HEAD: ﻿The Project Gutenberg eBook of Metamorphosis, by Franz Kafka | This eBook is for the use of anyone anywhere in the United States and | most other parts of the world at no cost and with almost no restrictions | whatsoever. You may copy it, give it away or re-use it under the terms | of the Project Gutenberg License included with this eBook or online at | www.gutenberg.org. If you are not located i
TAIL: facility: www.gutenberg.org | This website includes information about Project Gutenberg-tm, | including how to make donations to the Project Gutenberg Literary | Archive Foundation, how to help produce our new eBooks, and how to | subscribe to our email newsletter to hear about new eBooks.
=== pride_prejudice/pride_prejudice_en.txt chars 728846 lines 11574
HEAD: *** START OF THE PROJECT GUTENBERG EBOOK 1342 *** | [Illustration: | GEORGE ALLEN | PUBLISHER | 156 CHARING CROSS ROAD | LONDON | RUSKIN HOUSE | ]
TAIL: END | ] | CHISWICK PRESS:--CHARLES WHITTINGHAM AND CO. | TOOKS COURT, CHANCERY LANE, LONDON. | *** END OF THE PROJECT GUTENBERG EBOOK 1342 ***
=== frankenstein/frankenstein_en.txt chars 419434 lines 6421
HE
… [421 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de complétude Kafka contre PG 22367 et vérification d'absence d'artefacts HTML.

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nt=pathlib.Path('work/livres_paralleles/cache_pgde/pg22367_verwandlung_de.txt').read_text('utf-8')\nMOT=re.compile(r\"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*\")\nm1=re.search(r'\\*\\*\\* START OF THE PROJECT GUTENBERG EBOOK.*?\\*\\*\\*' … [1165 caractères tronqués]`

  ```
start (861, 921) end (122587, 122645)
words body 19235 chars 121666
head body: '\n\n\n\n\nProduced by Jana Srna, Alexander Bauer and the Online\nDistributed Proofreading Team at http://www.pgdp.net\n\n\n\n\n\n\n                          DIE VERWANDLUNG\n\n                                VON\n\n                            FRANZ KAFKA\n\n\n                  K\xa0U\xa0R\xa0T\xa0 W\xa0O\xa0L\xa0F\xa0F\xa0 V\xa0E\xa0R\xa0L\xa0A\xa0G\n\n         '
tail body: 'ßt durch Blicke sich\nverständigend, dachten sie daran, daß es nun Zeit sein werde, auch einen\nbraven Mann für sie zu suchen. Und es war ihnen wie eine Bestätigung\nihrer neuen Träume und guten Absichten, als am Ziele ihrer Fahrt die\nTochter als erste sich erhob und ihren jungen Körper dehnte.\n\n\n\n\n\n\n\n'
cand words 19158 chars 121089
10-gram A 19226 C 19149 inter 18378 jaccard 0.919 containment 0.9597
pg22367 section markers lines: []
cand section markers lines: []
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\nc=pathlib.Path('work/livres_paralleles/candidats')\nbad=['Vorheriges Kapitel','Nächstes Kapitel','Lesemodus','Zum Inhalt','Kapitel 2','Titelseite','book-reader','<p','</','&nbsp;','{{','}}','[[',']]']\nfor f in sorted(c.glob('*.txt')):\n    t=f.read_ … [369 caractères tronqués]`

  ```
=== frankenstein_de.txt chars 418061 lines 1569
  NUL 0 FFFD 0 ctrl 0
=== metamorphosis_de.txt chars 121089 lines 242
  NUL 0 FFFD 0 ctrl 0
=== pride_prejudice_de.txt chars 647891 lines 3651
  NUL 0 FFFD 0 ctrl 0
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport requests\nfrom bs4 import BeautifulSoup\nUA={\"User-Agent\":\"Mozilla/5.0 (X11; Linux x86_64) Drave-corpus/1.0\"}\n# verify all chapter pages: chapter-text equals reading-mode body length (no truncation)\nimport pathlib,re\nfor slug,base in [('metamorphosis','ht … [1183 caractères tronqués]`

  ```
metamorphosis chapters 2 diffs [] 0
pride_prejudice chapters 62 diffs [] 0
frankenstein chapters 30 diffs [] 0
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/livres-traductions-restantes.json'))\nfor k,v in d['controles_negatifs']['candidats'].items():\n    print(k, {kk:vv for kk,vv in v.items() if kk!='identite'})\nPY", "description": "Inspect candidate control metrics"}`

  ```
metamorphosis_de {'langue_detectee': 'de', 'langue_attendue': 'de', 'langue_conforme': True, 'utf8_valide': True, 'remplacement': 0, 'nul': 0, 'mojibake': 0, 'controles': 0}
pride_prejudice_de {'langue_detectee': 'de', 'langue_attendue': 'de', 'langue_conforme': True, 'utf8_valide': True, 'remplacement': 0, 'nul': 0, 'mojibake': 0, 'controles': 0}
frankenstein_de {'langue_detectee': 'de', 'langue_attendue': 'de', 'langue_conforme': True, 'utf8_valide': True, 'remplacement': 0, 'nul': 0, 'mojibake': 0, 'controles': 0}
  ```

### 🤖 Assistant

⏵ Correction des sondes (page absente) et de l'identité, ajout du contrôle de complétude Kafka PG 22367.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/livres_paralleles/collecter_traductions_restantes.py')\nt=p.read_text('utf-8')\n# 1) add caracteres in mesurer\nt=t.replace('    info[\"octets\"] = len(octets), \"sha256\": hashlib.sha256(octets).hexdigest()', '') if False else t\ … [9087 caractères tronqués]`

  ```
script patché
collecte metamorphosis ...
collecte pride_prejudice ...
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que des éditions anglaises (5) et une hongroise.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_prejudice_de_faux_verifie': ('en',
… [471 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout de la référence EN de Dracula au JSON et extraction des chiffres finaux.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/livres_paralleles/collecter_traductions_restantes.py')\nt=p.read_text('utf-8')\nold='''    preuves_dr, info_dr = sonder_dracula_fr(s)\n    resultat[\"oeuvres\"][\"dracula_fr\"] = {\n        \"oeuvre\": \"Dracula\", \"auteur\": \"B … [3325 caractères tronqués]`

  ```
collecte metamorphosis ...
collecte pride_prejudice ...
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que des éditions anglaises (5) et une hongroise.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_prejudice_de_faux_verifie': ('en', True, 'faux :
… [6399 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des ratios en caractères et mise à jour des explications chiffrées.

- **bash** `{"command": "python3 - <<'PY'\nimport json,pathlib\nd=json.load(open('reports/livres-traductions-restantes.json'))\nVER=pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified')\nfor slug,de in [('metamorphosis','metamorphosis_de'),('pride_prejudice','pride_ … [571 caractères tronqués]`

  ```
metamorphosis EN chars 138408 DE chars 121089 ratio 0.8749 JSON 0.8608 JSON chars DE 121089
  EN octets 142017 debut '\ufeffThe Project Gutenberg eBook of Metamorphosis, by '
pride_prejudice EN chars 728846 DE chars 647891 ratio 0.8889 JSON 0.8715 JSON chars DE 647891
  EN octets 752583 debut '*** START OF THE PROJECT GUTENBERG EBOOK 1342 ***\n'
frankenstein EN chars 419434 DE chars 418061 ratio 0.9967 JSON 0.9967 JSON chars DE 418061
  EN octets 421633 debut '*** START OF THE PROJECT GUTENBERG EBOOK 84 ***\n\nF'
  ```

- **bash** `{"command": "grep -n \"ratio_car\\|caracteres\\|en_t\" work/livres_paralleles/collecter_traductions_restantes.py | head -30; sed -n '405,455p' work/livres_paralleles/collecter_traductions_restantes.py", "description": "Inspect character ratio code in script"}`

  ```
148:    info["caracteres"] = len(t)
294:                           "caracteres": len(texte), "mots": len(mots(texte))})
514:        en_t = en_m.pop("_texte")
516:        ratio_car = round(m["caracteres"] / len(en_t), 4) if en_t else None
541:            "ratio_caracteres_traduction_sur_en": ratio_car,
        ws["erreur"] = f"{type(e).__name__}: {e}"
    preuves["b_wikisource_fr"] = ws

    # (c) Projekt Gutenberg-DE / zeno (hors langue FR) : simple constat
    preuves["c_pgde_zeno"] = {
        "projekt_gutenberg_de": "catalogue allemand, pas de traduction française de Dracula",
        "zeno_org": f"injoignable (ConnectTimeout HTTPS, testé {datetime.date.today().isoformat()})",
    }

    # (d) gutenberg.org
    gut: dict = {}
    try:
        r = s.get("https://www.gutenberg.org/ebooks/search/", params={"query": "Stoker"},
                  timeout=30)
        soup = BeautifulSoup(r.text, "html.parser")
        livres = []
        for li in soup.select("li.booklink"):
            t = li.select_one(".title")
            a = li.select_one(".subtitle")
            l = li.select_one("a")
            if t and l:
                livres.append({"href": l.get("href"), "titre": t.get_tex
… [1443 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '490,555p' work/livres_paralleles/collecter_traductions_restantes.py", "description": "Inspect collection loop metrics code"}`

  ```
"auteur_attendu": "Bram Stoker", "langue_attendue": "fr",
        "statut": info_dr["statut"], "raison": info_dr["raison"], "preuves": preuves_dr,
        "fichier_candidat": None,
        "original_en": {
            "fichier": str(VER / "dracula/dracula_en.txt"),
            "octets": en_dr["octets"], "mots": en_dr["mots"], "sha256": en_dr["sha256"],
            "langue_detectee": en_dr["langue_detectee"],
            "premieres_lignes": [l for l in en_dr["premieres_lignes"] if l][:6],
            "debut": en_dr["debut"],
        },
    }

    # --- 3 œuvres DE sur Projekt Gutenberg-DE ---
    for slug in ("metamorphosis", "pride_prejudice", "frankenstein"):
        o = OEUVRES[slug]
        print("collecte", slug, "...", flush=True)
        col = collecter_pgde(slug, s, a.force)
        octets = col["texte"].encode("utf-8")
        dest = CANDIDATS / f"{slug}_{o['langue']}.txt"
        dest.write_bytes(octets)
        m = mesurer(octets)
        ident = identite(m.pop("_texte"), slug)
        en_octets = (VER / o["titre_fichier_en"]).read_bytes()
        en_m = mesurer(en_octets)
        en_t = en_m.pop("_texte")
        ratio = round(m["mots"] / en_m["mots"], 4) if en_m["mots"]
… [2820 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '125,170p' work/livres_paralleles/collecter_traductions_restantes.py; python3 - <<'PY'\nimport sys, importlib.util, pathlib\nspec=importlib.util.spec_from_file_location('m','work/livres_paralleles/collecter_traductions_restantes.py')\nmod=importlib.util.module_from_spec(spec); sp … [557 caractères tronqués]`

  ```
def mots(t: str) -> list[str]:
    return [m.lower() for m in MOT.findall(t)]


def mesurer(octets: bytes) -> dict:
    info = {"octets": len(octets), "sha256": hashlib.sha256(octets).hexdigest()}
    try:
        t = octets.decode("utf-8")
        info["utf8_valide"] = True
        info["erreur_utf8"] = None
    except UnicodeDecodeError as e:
        t = octets.decode("utf-8", "replace")
        info["utf8_valide"] = False
        info["erreur_utf8"] = f"{e.reason} à l'octet {e.start}"
    info["bom"] = octets[:3] == b"\xef\xbb\xbf"
    info["remplacement"] = t.count("\ufffd")
    info["nul"] = t.count("\x00")
    info["mojibake"] = sum(t.count(x) for x in MOJIBAKE)
    info["controles"] = sum(1 for c in t if unicodedata.category(c) == "Cc" and c not in "\n\r\t")
    w = mots(t)
    info["mots"] = len(w)
    info["caracteres"] = len(t)
    corps = t[2000:2_000_000].lower()
    jet = re.findall(r"[a-zà-ÿ']+", corps)
    n = len(jet) or 1
    sc = {k: round(sum(j in s for j in jet) / n, 4) for k, s in STOP.items()}
    info["langue_scores"] = sc
    info["langue_detectee"] = max(sc, key=sc.get)
    lignes = [l.strip() for l in t.splitlines() if l.strip()]
    info["premieres_lignes
… [743 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du ratio en caractères (normalisation CRLF) et finalisation du JSON.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/livres_paralleles/collecter_traductions_restantes.py')\nt=p.read_text('utf-8')\nt=t.replace('''            \"ratio\": \"mots traduction / mots original EN ; plausible 0,85–1,15 sauf édition expliquée\",''','''            \"ratio\" … [3681 caractères tronqués]`

  ```
collecte metamorphosis ...
collecte pride_prejudice ...
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que des éditions anglaises (5) et une hongroise.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_prejudice_de_faux_verifie': ('en', True, 'faux :
… [1042 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Précisant la preuve Gutenberg.org (4 éditions anglaises + 1 hongroise) et relançant.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/livres_paralleles/collecter_traductions_restantes.py')\nt=p.read_text('utf-8')\nold='''        fr = [x for x in livres if any(k in (x[\"titre\"] or \"\").lower() for k in (\"french\", \"français\"))]\n        dracula = [x for x in … [2648 caractères tronqués]`

  ```
collecte metamorphosis ...
collecte pride_prejudice ...
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que 4 éditions anglaises du roman, Dracula's Guest et une édition hongroise, aucune française.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_pr
… [1586 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du contrôle d'extraction (égalité mode lecture, zéro artefact HTML) au JSON.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('work/livres_paralleles/collecter_traductions_restantes.py')\nt=p.read_text('utf-8')\nmarker='def collecter_pgde(slug: str, s: requests.Session, force: bool = False) -> dict:'\nfunc='''def controler_extraction(slug: str, texte_candidat: … [2494 caractères tronqués]`

  ```
collecte frankenstein ...
écrit : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/livres-traductions-restantes.json
  dracula_fr: bloquee — aucune traduction française exploitable dans les sources autorisées : absente des bases Panini/backlog_gutenberg_fr et full_texts ; absente de fr.wikisource (page [[Dracula]] = lien rouge, aucune page préfixée Dracula) ; gutenberg.org n'a que 4 éditions anglaises du roman, Dracula's Guest et une édition hongroise, aucune française.
  metamorphosis_de: 123737 o, 19158 mots, langue=de {'en': 0.0153, 'fr': 0.0055, 'de': 0.2064, 'es': 0.013}, ratio=0.7583 (False), sha256=739c057cef351170…
  pride_prejudice_de: 662639 o, 98951 mots, langue=de {'en': 0.0164, 'fr': 0.006, 'de': 0.1738, 'es': 0.0096}, ratio=0.7752 (False), sha256=91694e206cbe9a65…
  frankenstein_de: 425659 o, 66481 mots, langue=de {'en': 0.0163, 'fr': 0.0094, 'de': 0.1845, 'es': 0.0123}, ratio=0.8845 (True), sha256=b3810026bea7b55a…
faux actuels : {'dracula_fr_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'metamorphosis_de_faux_verifie': ('en', True, 'faux : mauvaise langue + autre œuvre'), 'pride_prejudice_de_faux_verifie': ('en', True, 'faux : mauvaise 
… [959 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-livres-traductions-restantes.md`.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-traductions-restantes.md", "content": "# Traductions restantes de D — 3 œuvres allemandes retrouvées, Dracula FR bloqué\n\n> **Statut** : ✅ **3/4 trouvées et vérifiées** (La Métamorphose DE, Orgueil et Préjugés DE, … [19332 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-traductions-restantes.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de deux coqilles dans la fiche et validation finale des fichiers/empreintes.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-livres-traductions-restantes.md')\nt=p.read_text('utf-8')\nt=t.replace(\"le propriétaire ne l'remplace pas\", \"le propriétaire ne le remplace pas\")\nt=t.replace(\"le propriétaire devra mette à jour les métadonnées\",  … [1338 caractères tronqués]`

  ```
typos corrigées
--- sha256sum ---
b3810026bea7b55acd31a5c780d6a7b5b33380bfca859899283787c0c4cb702d  work/livres_paralleles/candidats/frankenstein_de.txt
739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b  work/livres_paralleles/candidats/metamorphosis_de.txt
91694e206cbe9a654b3ce5c04237fc8b0c86f62633da19f65b231b0729a57251  work/livres_paralleles/candidats/pride_prejudice_de.txt
9a91b0f0851ef8bcc050f3ec9a55e0eeb6c198cbc430c5101fad5ed6bf6ef175  reports/livres-traductions-restantes.json
--- json valide ---
OK
--- fichiers autorisés / git status ---
 M docs/implantation/format-rsn.md
 M drave-core/src/drvm.rs
 M drave-core/src/engine.rs
 M drave-core/src/main.rs
 M drave-core/src/model.rs
 M drave-core/src/rsn.rs
 M journal/README.md
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/porte-flux.sh
 M tools/porte-rsn.sh
 M tools/rsn_blocs.py
?? drave-core/src/rsn_blocs.rs
?? reports/a83e-lot.json
?? reports/livres-traductions-restantes.json
?? reports/rapport-a83e-lot.md
?? reports/rapport-livres-traductions-restantes.md
?? reports/rapport-rsn-manifeste-rust.md
?? reports/rsn-manifeste-rust.json
--- rapport taille ---
  258 19675 reports/rapport-livres-traductions-restantes
… [898 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat final au parent et clôture.

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "1/ 3/4 traductions retrouvées et vérifiées : Métamorphose DE 123 737 o / 19 158 mots (ratio mots/EN 0,7583, car. 0,8749, contrôle PG 22367 contenance 10-g 0,9597) ; Orgueil DE 662 639 o / 98 951 mots (0,7752, car. 0,8889, traduction li … [2491 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

1/ 3/4 traductions retrouvées et vérifiées : Métamorphose DE 123 737 o / 19 158 mots (ratio mots/EN 0,7583, car. 0,8749, contrôle PG 22367 contenance 10-g 0,9597) ; Orgueil DE 662 639 o / 98 951 mots (0,7752, car. 0,8889, traduction libre Marezoll 1830, 61 chapitres) ; Frankenstein DE 425 659 o / 66 481 mots (0,8845, car. 0,9967, Widtmann 1908) ; Dracula FR bloquée (aucun candidat).
2/ Fichiers : `work/livres_paralleles/candidats/{metamorphosis_de,pride_prejudice_de,frankenstein_de}.txt` ; `work/livres_paralleles/collecter_traductions_restantes.py` (+ `cache_pgde/`) ; `reports/livres-traductions-restantes.json` ; `reports/rapport-livres-traductions-restantes.md`.
3/ Preuves : `python3 work/livres_paralleles/collecter_traductions_restantes.py` ; `sha256sum` des 3 candidats (cités dans JSON/fiche) ; JSON valide ; 94/94 chapitres PG-DE égaux au mode lecture, 0 artefact HTML ; langue 0,1738–0,2064, UTF-8 strict, 0 NUL/U+FFFD/mojibake/ctrl.
4/ Contrôles négatifs : 4/4 faux actuels échouent la langue attendue (tous détectés `en` ; ex. dracula_fr faux `en` 0,2764 vs `fr` ≤ 0,0007) ; 3/3 tests croisés « œuvre différente » → `autre œuvre` (règle stricte titre/auteur ou ≥ 2 signatures, homonyme isolé `Elisabeth` écarté).
5/ Ce qui pourrait être faux : ratios en mots hors plage pour Kafka/Austen (expliqués par langue/édition libre 1830 ; ratios en caractères dans la plage) ; extraction HTML PG-DE sans 2e source pour Austen/Shelley (zeno timeout) ; Frankenstein inclut l'Einführung 1831 absente de l'EN PG84 ; en-tête synthétique de 2 lignes ajouté ; transcription PG-DE non contrôlée contre l'imprimé.
6/ Limites : Dracula FR introuvable dans les sources autorisées ; zeno.org ConnectTimeout ; contrôle de langue statistique ; le ratio n'établit pas la fidélité phrase à phrase ; originaux EN lus dans `../Panini/data/gutenberg_multilingual_verified/` (Qtrinet/data ne contient pas ce dossier).
7/ Prochaine action : le propriétaire intègre les 3 candidats dans `Panini/data/gutenberg_multilingual_verified/{metamorphosis/metamorphosis_de.txt, pride_prejudice/pride_prejudice_de.txt, frankenstein/frankenstein_de.txt}` d'après le JSON (sha256/octets/mots), met à jour métadonnées et rapport D, et cherche une source FR libre de droits pour Dracula.
8/ Diff d'état suggéré : D — « 3 traductions DE vérifiées (Métamorphose, Orgueil, Frankenstein) ; Dracula FR bloqué ; prochaine action : intégration data/ + source FR ».
9/ Commit : aucun.
10/ Blocage nommé : Dracula FR — absente de `backlog_gutenberg_fr`/`full_texts` (2 269 fichiers, seuls `pg345_en`/`pg19797_en`), fr.wikisource (recherche 0, page `Dracula` missing, `[[Dracula]]` lien rouge sur Auteur:Bram Stoker), Gutenberg.org (4 éditions EN + Dracula's Guest + 1 HU, aucune FR).

