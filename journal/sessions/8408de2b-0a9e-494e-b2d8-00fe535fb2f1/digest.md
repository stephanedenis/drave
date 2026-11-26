# Session DSH — relecture

- identifiant : `8408de2b-0a9e-494e-b2d8-00fe535fb2f1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-26 17:47:02
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris UN SEUL nouveau fichier : tools/garde_boucle.py. Ne modifie rien d'autre, ne commit pas. Réponds en français.

CONTEXTE (à mettre en tête du fichier, en français, dans l'esprit des autres outils du dépôt). Le 25-26/11/2026, la session DSH f0a900f6 a passé 8 h 47 puis 18 h 17 dans deux pas de raisonnement sans rien produire : le modèle était dans une boucle de répétition (« **the **the **the … », 90 % puis 98 % des mots) et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ; seul l'Échap de l'humain a clos les deux pas, 27 h plus tard. Cet outil relit une trace DSH et signale ces pas avant qu'ils ne coûtent une nuit.

SPÉCIFICATION.
- Entrée : un fichier `session.v4.jsonl.zstd` (jsonl compressé zstd ; la lib Python `zstandard` 0.25 est disponible, sinon `zstd -dc` en sous-processus).
- Reconstruction : les événements `assistant/message` portent `data.turn`, `data.step`, `data.message.content` (bloc `reasoning` avec `text`) et `data.stream` (événements `reasoning-chunks` avec `time0` et `dt` = délais inter-token en ms).
- Métriques par pas (turn/step) : tokens = len(dt) ; durée = sum(dt)/1000 s ; débit (tok/s) ; délai moyen et max ; part de répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / nombre de mots du raisonnement.
- Seuils par défaut : durée > 300 s OU part de répétition > 0,30 OU délai moyen > 2000 ms → pas signalé (⚠). Options : `--seuil-secondes`, `--seuil-repetition`, `--json`, `--toutes` (scanne ~/.dsh/sessions/**/session.v4.jsonl.zstd), `--help`.
- Sortie : tableau lisible (turn, step, heure, durée, tokens, tok/s, rép., verdict), puis un résumé (nombre de pas, nombre de signalés, pire pas). Code retour 1 si au moins un pas signalé, 0 sinon. 100 % hors-ligne, dépendances légères uniquement.
- Robustesse : trace tronquée, événements manquants, fichier illisible → message clair, jamais de traceback brut.
- Style : français, pas d'ASCII art, en-tête « POURQUOI CET OUTIL EXISTE » avec les chiffres du 27 h. Regarde tools/archive_sessions.py pour le style de lecture des traces DSH et tools/taille_documents.py pour le style des outils du dépôt.
- Auto-test OBLIGATOIRE : lance-le sur /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd. Il doit signaler le pas du 25/11 13:05 (8,79 h) et celui du 25-26/11 22:49 (18,3 h), et NE PAS signaler les pas normaux (la plupart durent < 1 min). Colle la sortie dans ton rapport, avec le code retour.

LIVRABLE : le fichier, la sortie d'auto-test (tableau + résumé + code retour), et les commandes utilisées.
Your parent agent id is "757b47b5-f578-4090-a0a9-84794bf7e342". Before you finish, send your result to that agent with send_message({ agent_id: "757b47b5-f578-4090-a0a9-84794bf7e342", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

⏵ Exploration du dépôt et des outils de référence, puis analyse de la trace.

- **bash** `{"command": "ls tools/ | head -60; echo \"---\"; ls tools/archive_sessions.py tools/taille_documents.py", "description": "List tools directory and check reference files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_tableaux.py
boucle-cerveau.sh
boucle_directe.py
bpb_natif.py
bruit_entree.py
budget_execution_locale.py
c4_retard.sh
c8_carte_profondeur.sh
c8_corpus.sh
c8_entrainer_tete.py
c8_sonde_lineaire.py
cache_pont.py
calibre_modes.py
calibrer.py
campagne-benefices.sh
campagne_synthese.py
canal_structure.py
cancellation_langue.py
carte_chantiers.py
carte_coupe.sh
---
tools/archive_sessions.py
tools/taille_documents.py
… [38 caractères tronqués]
  ```

- **bash** `{"command": "ls -la /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/ 2>&1 | head -20; echo \"---\"; python3 -c \"import zstandard; print(zstandard.__version__)\" 2>&1; which zstd", "description": "Check trace file and zstd availabi … [6 caractères tronqués]`

  ```
total 2776
drwx------. 1 stephane stephane      66 24 nov 20:10 .
drwx------. 1 stephane stephane   20520 26 nov 17:47 ..
-rw-r--r--. 1 stephane stephane       0 25 nov 21:54 session.lock
-rw-------. 1 stephane stephane 2839815 26 nov 17:08 session.v4.jsonl.zstd
---
0.25.0
/usr/bin/zstd
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/archive_sessions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/archive_sessions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """Archive les sessions DSH de ce projet.
3: 
4: Trois sorties, dans `journal/sessions/` :
5: 
6:   <id>/digest.md          relecture lisible et *versionnable* de la session :
7:                           tours, messages, appels d'outils, résultats tronqués,
8:                           compactages et changements d'objectif. Régénéré à
9:                           chaque passage — donc idempotent, et le diff git ne
10:                           montre que ce qui est nouveau.
11:   <id>/session.jsonl.zstd copie brute de la trace DSH (ignorée par git : elle
12:                           est volumineuse et binaire, mais c'est la preuve exacte).
13:   MANIFEST.md             table des sessions : identifiant, date, volume,
14:                           empreinte, nombre d'événements.
15: 
16: Pourquoi journaliser : les traces d'une session contiennent le raisonnement, les
17: mesures et les erreurs — c'est-à-dire ce qui ne se reconstitue pas depuis le code.
18: 
19: Usage :
20:   python3 tools/archive_sessions.py [--repo DIR] [--quiet]
21: """
2
… [9023 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """taille_documents.py — le budget de contexte et la cohésion des documents.
3: 
4: Ce que l'outil vérifie :
5:   1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
6:   2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
7:      « Résumé » + « ne pas charger par défaut » ;
8:   3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
9:   4. le classement des plus gros documents, pour voir où le contexte part.
10: 
11: Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
12: ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
13: est donnée à titre indicatif (≈ caractères / 4).
14: 
15: Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** :
16: elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
17: """
18: from __future__ import annotations
19: import pathlib
20: import re
21: impor
… [7781 caractères tronqués]
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | wc -l; zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/sess … [80 caractères tronqués]`

  ```
2146
11746995
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, collections\ntypes = collections.Counter()\nn=0\nfor line in sys.stdin:\n    line=line.strip()\n    if n … [273 caractères tronqués]`

  ```
2146 events
   379 tool/result
   368 tool/call
   314 session-log-deepseek/delivery-accepted
   311 step/start
   311 assistant/message
   311 step/end
    42 agent/inbox/spliced
    29 user/message
    26 web/deepseek-search-llm-request
    12 turn/start
    12 turn/end
    11 compaction/prune
     4 request/header
     2 session/title
     1 session
     1 permission/preset
     1 sandbox/mode
     1 approval/policy
     1 subagent/model-selection-policy
     1 system/message
     1 request/context
     1 session/title-llm-request
     1 compaction/start
     1 compaction/summary
     1 compaction/end
     1 goal/change
     1 todo/write
     1 session/end-seed
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json\nfor i,line in enumerate(sys.stdin):\n    try: r=json.loads(line)\n    except Exception: continue\n    if … [1307 caractères tronqués]`

  ```
keys data: ['turn', 'step', 'message', 'usage', 'stream']
msg keys: ['role', 'content', 'source', 'id']
content type: list
  block keys: ['type', 'text'] type= reasoning
  block keys: ['type', 'text'] type= text
  block keys: ['type', 'id', 'name', 'arguments'] type= tool-call
  block keys: ['type', 'id', 'name', 'arguments'] type= tool-call
stream type: list len 16
  stream event types: {'chunk': 10, 'reasoning-chunks': 1, 'text-chunks': 1, 'tool-call-chunks': 4}
    {'type': 'chunk', 'time': 1795569327080, 'chunk': '<dict len 3>'}
    {'type': 'reasoning-chunks', 'time0': 1795569327756, 'index': 0, 'dt': '<list len 275>', 'texts': '<list len 276>'}
    {'type': 'chunk', 'time': 1795569329710, 'chunk': '<dict len 3>'}
    {'type': 'chunk', 'time': 1795569329710, 'chunk': '<dict len 3>'}
    {'type': 'text-chunks', 'time0': 1795569329711, 'index': 1, 'dt': '<list len 58>', 'texts': '<list len 59>'}
---
[stderr]
zstd: error 70 : Write error : cannot write block : Broken pipe
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, collections\n# find the biggest reasoning payloads and their turn/step\nrows=[]\nfor i,line in enumerate … [719 caractères tronqués]`

  ```
(25245, 75563, 12, 4) ['turn', 'step', 'message', 'interrupted', 'stream']
(23850, 93762, 6, 1) ['turn', 'step', 'message', 'usage', 'stream']
(18189, 54089, 11, 5) ['turn', 'step', 'message', 'interrupted', 'stream']
(16222, 49656, 10, 15) ['turn', 'step', 'message', 'usage', 'stream']
(13944, 48718, 5, 2) ['turn', 'step', 'message', 'usage', 'stream']
(10494, 31027, 12, 3) ['turn', 'step', 'message', 'usage', 'stream']
(10129, 37072, 2, 2) ['turn', 'step', 'message', 'usage', 'stream']
(9887, 41300, 2, 1) ['turn', 'step', 'message', 'usage', 'stream']
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, time\nfor line in sys.stdin:\n    try: r=json.loads(line)\n    except Exception: continue\n    if r.get( … [951 caractères tronqués]`

  ```
turn 6 step 1 interrupted None
   chunk 1795613295710
  time0 1795613295849 2026-11-25 08:28:15
  n dt 23850 sum s 277.544 mean ms 11.63706498951782 max 259
  texts 23851 first ['The', ' user', ' wants', ' me', ' to', ' run']
   chunk 1795613573419
   chunk 1795613573420
   text-chunks 1795613573420
   chunk 1795613575283
   chunk 1795613575283
   tool-call-chunks 1795613575283
   tool-call-chunks 1795613575304
   chunk 1795613589319
   chunk 1795613589320
   chunk 1795613589320
turn 11 step 5 interrupted True
   chunk 1795629939621
  time0 1795629940256 2026-11-25 13:05:40
  n dt 18189 sum s 31639.567 mean ms 1739.4890868107098 max 57238
  texts 18190 first ['Still', ' IN', 'VALID', '_P', 'TX', '.']
turn 12 step 4 interrupted True
   chunk 1795664964498
  time0 1795664965126 2026-11-25 22:49:25
  n dt 25245 sum s 65878.401 mean ms 2609.562329174094 max 81570
  texts 25246 first ['The', ' p', 'tx', 'as', ' rejects', ' **']
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, re, collections\nfor line in sys.stdin:\n    try: r=json.loads(line)\n    except Exception: continue\n   … [783 caractères tronqués]`

  ```
turn 6 step 1 words 15434 top [('at most once per', 18), ('fires at most once', 14), ('can fire multiple times', 11)]
  part 0.004665025268886873
  debut "The user wants me to run experiments with a small quantized model, on the spike-train conversion. Key points from the user:\n\n1. The weights are **not transmitted** (unlike the efferent frame). The activation lists with efferent weights are converted to spike trains; the receiver doesn't get weights "
  fin "ral spread** = the phase std; the **relative addressing** = the permutation error.\n\nThe **unsync W**: the window; the captured fraction; the PPL; the **early activation** (the phases at the start are captured; the late lost); the **spread**.\n\nI'll run the modes and then write the fiche. Let me code."
turn 12 step 4 words 12591 top [('**the **the **the **the', 12238), ('**the **the **the **the**the', 14), ('**the **the **the**the **the', 8)]
  part 3.887856405368914
  debut "The ptxas rejects **all** `dp4a` variants on the sm_75 with PTX 9.0 — even the basic `dp4a.s8.s8`! That means the **CUDA 13.0's PTX ISA 9.0 removed the `dp4a` for the sm_75** (the Turing the `dp4a` the deprecated/removed in the CUDA 13). The Turing is
… [359 caractères tronqués]
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, re, collections\nfor line in sys.stdin:\n    try: r=json.loads(line)\n    except Exception: continue\n   … [934 caractères tronqués]`

  ```
turn 11 step 5 words 8993 unique 352 top ('**the', '**the', '**the', '**the') occ 8008
  occ*4/words 3.5618814633603915 occ/(words-3) 0.8907675194660735 repeat-word-share 0.9608584454575781
  text len 54089 debut 'Still INVALID_PTX. The `dp4a` asm or the kernel. The `dp4a` may not be accepted by the clang PTX writer for sm_75? The PTX generated; the driver rejects. The other possibility: the `dp4a` instruction ' fin '**the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **'
turn 12 step 4 words 12591 unique 96 top ('**the', '**the', '**the', '**the') occ 12238
  occ*4/words 3.887856405368914 occ/(words-3) 0.9721957419764855 repeat-word-share 0.9923755063140338
  text len 75563 debut "The ptxas rejects **all** `dp4a` variants on the sm_75 with PTX 9.0 — even the basic `dp4a.s8.s8`! That means the **CUDA 13.0's PTX ISA 9.0 removed the `dp4a` for the sm_75** (the Turing the `dp4a` th" fin 'he **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **the **t
… [45 caractères tronqués]
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, collections\n# dump turn/step table: time0, n dt, sum dt, interrupted, reasoning words, usage\nfor line  … [567 caractères tronqués]`

  ```
1 1 [(1795569327756, 275, 1.94, 220)] interrupted= None
1 2 [(1795569332202, 121, 0.742, 115)] interrupted= None
1 3 [(1795569334803, 42, 0.439, 184)] interrupted= None
1 4 [(1795569337450, 92, 0.763, 139)] interrupted= None
1 5 [(1795569340284, 126, 1.443, 141)] interrupted= None
1 6 [(1795569343850, 220, 2.048, 112)] interrupted= None
1 7 [(1795569349712, 616, 6.877, 184)] interrupted= None
1 8 [(1795569360029, 132, 2.007, 250)] interrupted= None
1 9 [(1795569364334, 423, 6.123, 213)] interrupted= None
1 10 [(1795569373973, 577, 7.549, 223)] interrupted= None
1 11 [(1795569384495, 808, 9.51, 220)] interrupted= None
1 12 [(1795569396996, 1323, 15.835, 141)] interrupted= None
1 13 [(1795569415834, 43, 0.625, 195)] interrupted= None
1 14 [(1795569419088, 82, 1.442, 182)] interrupted= None
1 15 [(1795569423778, 23, 0.412, 141)] interrupted= None
1 16 [(1795569426828, 419, 6.03, 153)] interrupted= None
1 17 [(1795569436287, 3181, 44.992, 167)] interrupted= None
1 18 [(1795569484462, 52, 0.666, 125)] interrupted= None
1 19 [(1795569487641, 48, 0.635, 189)] interrupted= None
1 20 [(1795569490865, 309, 3.737, 248)] interrupted= None
1 21 [(1795569497208, 29, 0.604, 179)] interrupted= Non
… [829 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture d'un outil d'audit de sessions pour aligner le style, puis écriture.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/audit_sessions.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/audit_sessions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """audit_sessions.py — l'inventaire des sessions et l'état de leurs mandats.
3: 
4: Une **session archivée** a un `rapport.md` (et, pour 238 sur 239, une trace DSH) :
5: son travail est clos par l'archive. Un **mandat** a un `plan.md` : il reste ouvert
6: tant que son `État` est `actif` ou `en pause`. C'est cette différence que l'outil
7: mesure — et c'est elle qui casse quand un plan survit à sa session.
8: 
9: Trois sorties :
10: 
11:   tableau              le compte, la liste des mandats ouverts et de leur prochaine
12:                        action, et les écarts (mandat ouvert hors `en-cours`) ;
13:   --json CHEMIN        l'inventaire complet, une entrée par session (id, archive,
14:                        trace, début, tours, état du plan, heartbeat, reste) ;
15:   --verifier           code 1 si un mandat ouvert n'est pas dans `en-cours`, si une
16:                        session d'`en-cours` n'a pas de plan, ou si un dossier de
17:                        session n'a ni rapport ni mandat ouvert (session fantôme).
18: 
19: Usage :
20:   
… [8975 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ | grep -iE 'session|dsh|trace|garde|boucle'; echo '---'; sed -n 1,80p tools/session_report.py 2>/dev/null", "description": "Find related session tools and read report style", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
archive_sessions.py
audit_sessions.py
boucle-cerveau.sh
boucle_directe.py
drvm_trace.py
miroir_boucle.py
porte-sauvegarde-modele.sh
porte-sessions.sh
porte-trace.sh
session_report.py
sessions.py
surveille_sessions.py
trace_compacite.py
trace_gpu.py
---
#!/usr/bin/env python3
"""Produit, pour chaque session DSH, un rapport qui reconstitue son essence et
démontre le travail accompli, étape par étape.

Sortie, à côté du digest brut :

  journal/sessions/<id>/rapport.md   la synthèse structurée de la session
  journal/README.md                  l'index des sessions

Ce que le rapport contient, et pourquoi :

  1. fiche      — identité, durée, volumes : de quoi situer la session
  2. demandes   — ce qui a été demandé, tour par tour, verbatim
  3. déroulé    — pour chaque tour : les actions (fichiers, commandes, délégations)
                  puis la synthèse produite. C'est la démonstration du travail.
  4. travail    — tables des fichiers créés/modifiés, des commandes, des sous-agents
  5. mesures    — les lignes de résultat qui portent un chiffre mesuré
  6. erreurs    — ce qui a échoué, et où
  7. commits    — ce qui a été inscrit dans l'histoire du dépôt

Usage :
  python3 tools/ses
… [2040 caractères tronqués]
  ```

- **bash** `{"command": "grep -rl \"POURQUOI CET OUTIL EXISTE\" tools/ docs/ 2>/dev/null | head; echo '---'; grep -rl \"POURQUOI\" tools/ | head", "description": "Find header style examples", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/ancre_professeur.py
tools/__pycache__/verifie_etat_a_jour.cpython-313.pyc
tools/__pycache__/verifie_backlog.cpython-313.pyc
tools/__pycache__/verifier_ci.cpython-313.pyc
tools/verifie_etat_a_jour.py
tools/verifie_backlog.py
tools/n3_inventaire.py
tools/verifier_ci.py
---
tools/lecture_locale.py
tools/wiki_apparie.py
tools/pont_generatif.py
tools/etats_sans_langue.py
tools/ancre_professeur.py
tools/rapport_du_pont.py
tools/extrait_article1.py
tools/calibre_modes.py
tools/premiere_couche_semantique.py
tools/trace_gpu.py
  ```

- **bash** `{"command": "sed -n 1,60p tools/surveille_sessions.py", "description": "Read session watcher header style", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""surveille_sessions.py — les fichiers qui bougent, rangés par session.

POURQUOI CET OUTIL. Tout le monde travaille sur le **même arbre** : deux sessions qui écrivent le
même fichier se marchent dessus sans le voir. `sessions.py --check` vérifie les réservations
**déclarées** (périmètres, fichiers) ; cet outil regarde les fichiers **réellement en mouvement**
(`git status`) et les range :

- **par session** : les fichiers qui tombent dans son territoire réservé ;
- **partagés** : l'état, la roadmap, le journal, l'index — réservés au hub (une session à la fois) ;
- **orphelins** : personne ne les réclame — à attribuer, commiter ou supprimer ;
- **conflits** : deux sessions actives les réclament — c'est l'erreur à corriger.

Usage :
  python3 tools/surveille_sessions.py            # résumé + orphelins + conflits
  python3 tools/surveille_sessions.py --tout     # tous les fichiers, un par ligne
  python3 tools/surveille_sessions.py --check    # code 1 si un conflit existe
"""
from __future__ import annotations

import argparse
import fnmatch
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sess
… [1176 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,50p tools/verifie_etat_a_jour.py", "description": "Read exact POURQUOI header example", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""verifie_etat_a_jour.py — aucun fait commité sans sa ligne d'état.

POURQUOI CET OUTIL EXISTE. `en-cours` est la seule source de l'état, et le contrat
disait « seul le principal écrit ». Ce n'est pas une garantie : l'identité se déduit
d'une variable d'environnement absente — un « pair » est autodéclaré — et si la
principale s'arrête, l'état se fige. Surtout, rien ne comparait les commits : la
revue ne regardait que la DATE, donc deux commits du même jour passaient. Le 29/10,
A8.0 (15 h 51) a été commité après le dernier état (15 h 34) sans aucune alerte.

La garantie est au commit, pas dans la discipline d'un écrivain :
  --index  (hook pre-commit) : un commit qui prépare un fait (reports/, roadmap,
           backlog) sans toucher `en-cours` est REFUSÉ ;
  --head   : si un fait a été commité après le dernier commit d'`en-cours`, l'état
           est en retard — la session qui le voit le corrige, sans attendre.

Le journal est du récit dérivé (le hook l'archive) : il n'exige pas de ligne d'état.

Usage :
  python3 tools/verifie_etat_a_jour.py             # --head
  python3 tools/verifie_etat_a_jour.py --index     # pour le hook
  python3 tools/verifie_eta
… [963 caractères tronqués]
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json\n# check whether some assistant/message lack reasoning-chunks, and variation shapes\nn=0; sans=[]; multi= … [766 caractères tronqués]`

  ```
assistant msgs 311 sans reasoning-chunks 45 [(1, 44), (1, 55), (1, 58), (1, 61), (1, 76), (1, 77), (1, 84), (1, 85), (1, 87), (1, 88)]
multi []
dtshape {('list', True, 'int')}
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, collections\nrows=[]\nfor line in sys.stdin:\n    try: r=json.loads(line)\n    except Exception: continu … [865 caractères tronqués]`

  ```
sans stream: 45
(1, 44, 0, ['reasoning', 'tool-call'], None)
(1, 55, 0, ['reasoning', 'tool-call'], None)
(1, 58, 0, ['reasoning', 'tool-call'], None)
(1, 61, 0, ['reasoning', 'tool-call', 'tool-call'], None)
(1, 76, 0, ['reasoning', 'tool-call'], None)
(1, 77, 0, ['reasoning', 'tool-call'], None)
(1, 84, 0, ['reasoning', 'tool-call'], None)
(1, 85, 0, ['reasoning', 'tool-call'], None)
(1, 87, 0, ['reasoning', 'tool-call'], None)
(1, 88, 0, ['reasoning', 'tool-call'], None)
(1, 100, 0, ['reasoning', 'tool-call'], None)
(1, 111, 0, ['reasoning', 'tool-call'], None)
timestamp keys in event:
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, collections\nc=collections.Counter(); sample={}\nfor line in sys.stdin:\n    try: r=json.loads(line)\n   … [521 caractères tronqués]`

  ```
assistant events 311 unique steps 311 dups []
top keys ['type', 'seq', 'time', 'data', 'surfaceOp']
data keys ['turn', 'step', 'message', 'usage', 'stream']
  ```

- **bash** `{"command": "date '+%Y-%m-%d %H:%M:%S %Z'; echo '---'; find /home/stephane/.dsh/sessions -name 'session.v4.jsonl.zstd' | wc -l; du -sh /home/stephane/.dsh/sessions 2>/dev/null; find /home/stephane/.dsh/sessions -name 'session.v4.jsonl.zstd' -printf '%s %p\\n' | sort -rn | head -5", "description": "C … [43 caractères tronqués]`

  ```
2026-11-26 17:52:10 EST
---
314
635M	/home/stephane/.dsh/sessions
24229081 /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/e181ce02-cd50-488a-a6be-e84b79d40dcc/session.v4.jsonl.zstd
19991755 /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/d629d7d7-e122-4596-8757-f4264a2b15cf/session.v4.jsonl.zstd
16602117 /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0969e87-af0c-43b1-93cf-f278d9c90846/session.v4.jsonl.zstd
13733040 /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/session.v4.jsonl.zstd
13568675 /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/fe3c05f0-834b-44f2-8739-501865d652c1/session.v4.jsonl.zstd
[stderr]
sort: write failed: 'standard output': Broken pipe
sort: write error
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json\n# Verify top-level time vs time0 and check step/start + turn/start structure\nfor line in sys.stdin:\n   … [325 caractères tronqués]`

  ```
turn/start {"turn": 1} time 1795569325974
step/start {"turn": 1, "step": 1} time 1795569326195
[stderr]
zstd: error 70 : Write error : cannot write block : Broken pipe
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
    coordonne, les sous-agents exécutent** : ce qui prend plus de ~10 min ou qui est parallélisable
    (recherche, mesure, outil, fiche, nettoyage) part en **sous-agents** (2–4 par vague), avec un brief
    autoporteur ; ils ne touchent ni `en-cours`/`roadmap`/`AGENTS`/`journal`, ne commitent pas, et rendent
    un **diff** et ses **preuves** (commandes, chiffres). L'agent principal garde l'état, l'intégration,
    les portes et le commit. **Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de
    fond) : couper (Échap), relire la trace (`tools/garde_boucle.py`), relancer plus étroit — jamais
    attendre des heures. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

### 🤖 Assistant

⏵ Vérification des métriques de tous les pas pour anticiper les faux positifs.

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, re, collections\nMOTS=re.compile(r'\\S+')\ndef rep(t):\n    m=MOTS.findall(t); n=len(m)\n    if n<4: ret … [1627 caractères tronqués]`

  ```
pas 266
duree>300 [(11, 5, 31639.6), (12, 3, 3053.2), (12, 4, 65878.4)]
moy>2000 [(12, 4, 2610.0, 65878.4)]
rep>0.30 [(1, 15, 0.333, 0.412), (11, 5, 0.89, 31639.567), (12, 3, 0.715, 3053.229), (12, 4, 0.974, 65878.401)]
duree>60 24 max normal 293.412
top durees [(65878.4, 12, 4), (31639.6, 11, 5), (3053.2, 12, 3), (293.4, 5, 2), (277.5, 6, 1), (243.9, 2, 2), (192.6, 10, 3), (158.9, 12, 1), (138.0, 10, 15), (128.7, 8, 6), (120.1, 2, 1), (118.4, 10, 7)]
  ```

- **bash** `{"command": "zstd -dc /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd | python3 -c \"\nimport sys, json, re, collections\nfor line in sys.stdin:\n    try: r=json.loads(line)\n    except Exception: continue\n   … [531 caractères tronqués]`

  ```
=== 1 15 interrupted None len 74
"Let's read around 6640-6680 and 7940-7960 to see which vectors are traced."
... fin: "Let's read around 6640-6680 and 7940-7960 to see which vectors are traced."
=== 12 3 interrupted None len 31027
'The ptxas gives the precise error: "Unexpected instruction types specified for \'dp4a\'" at the lines. The PTX version 9.0, target sm_75. The `dp4a.s8.s8` type is unexpected. Let me look at the line 7022 for the exact instruction and operands. The `dp4a` in the PTX 9.0 may require the `.s8.s8` **with the `.satfinite`?** No. The PTX ISA 9.0\'s `dp4a` syntax: `dp4a.atype.btype d, a, b, c;` with the `.atype`/`.btype` the `.u8`/`.s8`? The error "Unexpected instruction types" suggests the type combination. The PTX 9.0 may have **changed the `dp4a` to require `.s8`/`.u8` AND the destination type?** The docs: the `dp4a` the `.atype.btype`; the `.s8.s8` the expected. Hmm.\n- The PTX 9.0\'s `dp4a` may require the **`.s8.s8`** but the operand **registers the `.b32`**; the `%r` the `.u32`? The `int` the `.s32`; the `.s8.s8` the elements. The ptxas the "Unexpected instruction types" — maybe the PTX 9.0 renamed the `dp4a` types to `.s8.s8` **and the `.s32.s32` is th
… [558 caractères tronqués]
  ```

- **bash** `{"command": "ls -l tools/taille_documents.py tools/archive_sessions.py tools/audit_sessions.py", "description": "Check tool file permissions", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rwxr-xr-x. 1 stephane stephane 9149 31 oct 12:55 tools/archive_sessions.py
-rw-------. 1 stephane stephane 9116 22 nov 09:50 tools/audit_sessions.py
-rw-r--r--. 1 stephane stephane 8082 25 nov 13:21 tools/taille_documents.py
  ```

- **bash** `{"command": "git status --porcelain | head -20; git log -1 --oneline", "description": "Check git status and last commit", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M AGENTS.md
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
a4882b240 DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE
  ```

### 🤖 Assistant

⏵ Écriture de tools/garde_boucle.py avec lecture zstd, métriques et tests de robustesse.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "content": "#!/usr/bin/env python3\n\"\"\"garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.\n\nPOURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé\n8 h 47 dans un … [28706 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
Point de coordination : tu as assez analysé, livre maintenant. Écris `tools/garde_boucle.py` en version simple et correcte (300 lignes max), lance l'auto-test sur la trace f0a900f6 et rends ton rapport dans les 10 minutes. Pas de perfectionnisme : métriques par pas (durée, tokens, tok/s, part de répétition), seuils par défaut, `--toutes`, `--json`, code retour 1 si un pas est signalé, et c'est tout. Si un détail résiste, note-le comme limite dans l'en-tête au lieu de le résoudre.

### 🤖 Assistant

⏵ Version compacte (≤300 lignes), puis auto-test sur la trace f0a900f6.

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.\n\nPOURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé\n8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien\nproduire. Le modèle rép … [20249 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo OK", "description": "Check line count and syntax", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
459 tools/garde_boucle.py
OK
  ```

- **bash** `{"command": "grep -n \"debut if False\" tools/garde_boucle.py", "description": "Locate placeholder bug in details line", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
281:                      f"{milliers(p.tokens)} tokens · débit {debut if False else '—'} "
  ```

### 🤖 Assistant

⏵ Compactage à ≤300 lignes et correction du débit dans le détail.

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.\n\nPOURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé\n8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien\nproduire : le modèle ré … [18624 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo SYNTAXE_OK", "description": "Check line count and syntax", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
414 tools/garde_boucle.py
SYNTAXE_OK
  ```

- **bash** `{"command": "python3 tools/garde_boucle.py --help | head -40", "description": "Check help output", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
usage: garde_boucle.py [-h] [--seuil-secondes S] [--seuil-repetition PART]
                       [--json] [--toutes]
                       [TRACE]

Relit une trace DSH et signale les pas de raisonnement en boucle.

positional arguments:
  TRACE                 fichier session.v4.jsonl.zstd (ou .jsonl)

options:
  -h, --help            show this help message and exit
  --seuil-secondes S    seuil de durée en secondes (défaut : 300)
  --seuil-repetition PART
                        seuil de part de répétition entre 0 et 1 (défaut :
                        0,30 = 30 pour cent)
  --json                sortie JSON sur stdout, sans tableau
  --toutes              scanne $DSH_HOME/sessions/**/session.v4.jsonl.zstd

Codes retour : 0 aucun pas signalé ; 1 au moins un pas signalé ; 2 entrée introuvable ou vide.
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^if __name__\\|^SEUIL\\|^MIN_MOTS\\|^AFFICHAGE\\|^MOT' tools/garde_boucle.py", "description": "List function line positions", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
44:SEUIL_SECONDES = 300.0
45:SEUIL_REPETITION = 0.30
46:SEUIL_DELAI_MS = 2000.0
47:MIN_MOTS = 50          # sous ce seuil, un 4-gramme unique pèserait 8 à 33 %
48:AFFICHAGE_MAX = 20     # tous les signalés + les plus longs
49:MOT = re.compile(r"\S+")
53:def lire(chemin: Path) -> tuple[str, list[str]]:
91:def repetition(texte: str) -> tuple[float, int, int]:
108:def analyser(chemin: Path) -> tuple[list[dict], list[str], int]:
169:def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:
179:def fr(valeur: float, decimales: int = 1) -> str:
183:def milliers(entier: int) -> str:
187:def pct(part: float) -> str:
191:def duree_lisible(secondes: float) -> str:
200:def heure_lisible(ms: int | None) -> str:
209:def debit(p: dict) -> str:
213:def iso(ms: int | None) -> str | None:
221:def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
278:def pas_json(p: dict) -> dict:
290:def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:
316:def _nombre(txt: str) -> float:
326:def _part(txt: str) -> float:
333:def parse_args() -> argparse.Namespace:
358:def traiter(trace: Path, seuils: tuple[float, float]) -> dict:
368:de
… [47 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Réécriture serrée ≤300 lignes, puis tests immédiats.

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.\n\nPOURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé\n8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien\nproduire : le modèle ré … [16555 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo SYNTAXE_OK", "description": "Check compacted line count and syntax", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
367 tools/garde_boucle.py
SYNTAXE_OK
  ```

- **bash** `{"command": "grep -n '^def \\|^if __name__' tools/garde_boucle.py", "description": "List function line positions in compact version", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
50:def lire(chemin: Path) -> tuple[str, list[str]]:
79:def repetition(texte: str) -> tuple[float, int, int]:
96:def analyser(chemin: Path) -> tuple[list[dict], list[str], int]:
157:def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:
167:def fr(valeur: float, decimales: int = 1) -> str:
171:def milliers(entier: int) -> str:
175:def pct(part: float) -> str:
179:def duree_lisible(secondes: float) -> str:
188:def heure_lisible(ms: int | None) -> str:
197:def debit(p: dict) -> str:
201:def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
258:def pas_json(p: dict) -> dict:
263:def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:
280:def _nombre(txt: str) -> float:
290:def _part(txt: str) -> float:
297:def parse_args() -> argparse.Namespace:
321:def traiter(trace: Path, seuils: tuple[float, float]) -> dict:
331:def main() -> int:
359:if __name__ == "__main__":
  ```

### 🤖 Assistant

⏵ Auto-test sur la trace réelle de la session f0a900f6.

- **bash** `{"command": "python3 tools/garde_boucle.py /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd; echo \"code retour : $?\"", "description": "Run auto-test on f0a900f6 trace", "workdir": "/home/stephane/Data13TB/ste … [43 caractères tronqués]`

  ```
garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok
 
… [1233 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nettoyage final du fichier (≤300 lignes) sans changer les mesures.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/garde_boucle.py')\nt = p.read_text(encoding='utf-8')\nimport re\nt = re.sub(r'\\n{3,}', '\\n\\n', t)\np.write_text(t, encoding='utf-8')\nprint(len(t.splitlines()))\nPY", "description": "Collapse extra blank lines in new tool",  … [61 caractères tronqués]`

  ```
348
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "offset": 180, "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
180:     if ms is None:
181:         return "—"
182:     try:
183:         return datetime.fromtimestamp(ms / 1000).strftime("%d/%m %H:%M")
184:     except (OSError, OverflowError, ValueError):
185:         return "—"
186: 
187: def debit(p: dict) -> str:
188:     return "—" if p["duree"] <= 0 else fr(p["tokens"] / p["duree"])
189: 
190: def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
191:     lignes = [(ordre, r["session"], p) for ordre, r in enumerate(resultats)
192:               for p in r["pas"]]
193:     titre = f"{len(resultats)} session(s)" if toutes else resultats[0]["session"]
194:     print(f"  garde-boucle · {titre} · seuils : durée > {fr(seuils[0], 0)} s · "
195:           f"rép. > {pct(seuils[1])} · délai moyen > 2 000 ms")
196:     if lignes:
197:         if len(lignes) <= AFFICHAGE:
198:             choix = lignes
199:         else:
200:             signales = [l for l in lignes if l[2]["motifs"]]
201:             normaux = sorted((l for l in lignes if not l[2]["motifs"]),
202:                              key=lambda 
… [6027 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "old_string": "        for _, session, p in choix:\n            verdict = f\"{MARQUE} boucle\" if p[\"motifs\"] else \"ok\"\n            fin = (f\"{heure_lisible(p['debut_ms']):<11}  {duree_lisible(p['duree']):>11 … [1811 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "limit": 60, "offset": 145}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
145:         cle = (tour, etape)
146:         if cle not in pas or courant["tokens"] > pas[cle]["tokens"]:
147:             pas[cle] = courant
148:     if invalides:
149:         avert.append(f"{invalides} ligne(s) JSON incomplète(s) ignorée(s) "
150:                      "— trace encore en écriture ?")
151:     return [pas[cle] for cle in sorted(pas)], avert, ignores
152: 
153: def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:
154:     p["motifs"] = []
155:     if p["duree"] > seuil_secondes:
156:         p["motifs"].append("durée")
157:     if p["repetition"] > seuil_repetition:
158:         p["motifs"].append("répétition")
159:     if p["moyen_ms"] > S_DELAI:
160:         p["motifs"].append("délai")
161: 
162: def fr(valeur: float, decimales: int = 1) -> str:
163:     return f"{valeur:.{decimales}f}".replace(".", ",")
164: 
165: def milliers(entier: int) -> str:
166:     return f"{int(entier):,}".replace(",", "\u202f")
167: 
168: def pct(part: float) -> str:
169:     return f"{fr(part * 100)} %"
170: 
171: def duree_lisible(secondes: float) -
… [1665 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:\n    p[\"motifs\"] = [nom for nom, vrai in ((\"durée\", p[\"duree\"] > seuil_secondes),\n                                … [2367 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py", "description": "Check line count", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
336 tools/garde_boucle.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "limit": 45, "offset": 1}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.
3: 
4: POURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé
5: 8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien
6: produire : le modèle répétait « **the **the **the … » (90 % puis 98 % des mots)
7: et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ;
8: seul l'Échap de l'humain a clos les deux pas, 27 h plus tard. Cet outil relit une
9: trace DSH et signale ces pas avant qu'ils ne coûtent une nuit.
10: 
11: Par pas (turn/step) : tokens = len(dt) du flux `reasoning-chunks` ; durée =
12: somme(dt)/1000 s ; débit = tokens/durée ; délais moyen et max ; part de
13: répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / mots du
14: raisonnement, occurrences sans chevauchement (sinon une boucle de 4 mots se
15: compterait 4 fois par bloc). Sous 50 mots, la part n'est pas interprétable : 0.
16: Un pas est signalé (⚠) si durée > 300 s OU répétition > 0,30 OU délai moyen >
17: 2 000 
… [1037 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "Par pas (turn/step) : tokens = len(dt) du flux `reasoning-chunks` ; durée =\nsomme(dt)/1000 s ; débit = tokens/durée ; délais moyen et max ; part de\nrépétition = (occurrences du 4-gramme de mots le … [2315 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; grep -n '^def \\|^if __name__' tools/garde_boucle.py", "description": "Check count and sections", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
328 tools/garde_boucle.py
41:def lire(chemin: Path) -> tuple[str, list[str]]:
69:def repetition(texte: str) -> tuple[float, int, int]:
85:def analyser(chemin: Path) -> tuple[list[dict], list[str], int]:
145:def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:
150:def fr(valeur: float, decimales: int = 1) -> str:
153:def milliers(entier: int) -> str:
156:def pct(part: float) -> str:
159:def duree_lisible(secondes: float) -> str:
167:def heure_lisible(ms: int | None) -> str:
175:def debit(p: dict) -> str:
178:def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
226:def pas_json(p: dict) -> dict:
230:def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:
246:def _nombre(txt: str) -> float:
255:def _part(txt: str) -> float:
261:def parse_args() -> argparse.Namespace:
284:def traiter(trace: Path, seuils: tuple[float, float]) -> dict:
293:def main() -> int:
320:if __name__ == "__main__":
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "limit": 105, "offset": 41}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
41: def lire(chemin: Path) -> tuple[str, list[str]]:
42:     """Rend le JSONL décompressé ; toute anomalie devient un avertissement."""
43:     if not chemin.name.endswith(".zstd"):
44:         try:
45:             return chemin.read_text(encoding="utf-8", errors="replace"), []
46:         except OSError as exc:
47:             return "", [f"fichier illisible ({exc})"]
48:     try:
49:         import zstandard  # type: ignore
50:     except ImportError:
51:         zstandard = None
52:     if zstandard is None:
53:         exe = shutil.which("zstd")
54:         if not exe:
55:             return "", ["module zstandard absent et commande zstd introuvable"]
56:         proc = subprocess.run([exe, "-dc", str(chemin)], capture_output=True)
57:         detail = proc.stderr.decode("utf-8", "replace").strip()[:160]
58:         return (proc.stdout.decode("utf-8", "replace"),
59:                 [] if proc.returncode == 0 else [f"archive zstd tronquée ({detail})"])
60:     try:
61:         with open(chemin, "rb") as brut:
62:             with zstandard.ZstdDecompressor().stream_rea
… [4136 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def lire(chemin: Path) -> tuple[str, list[str]]:\n    \"\"\"Rend le JSONL décompressé ; toute anomalie devient un avertissement.\"\"\"\n    if not chemin.name.endswith(\".zstd\"):\n        try: retu … [9413 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo OK", "description": "Check line count after compaction", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
316 tools/garde_boucle.py
OK
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "limit": 100, "offset": 164}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
164:     return "—" if p["duree"] <= 0 else fr(p["tokens"] / p["duree"])
165: 
166: def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
167:     lignes = [(ordre, r["session"], p) for ordre, r in enumerate(resultats)
168:               for p in r["pas"]]
169:     titre = f"{len(resultats)} session(s)" if toutes else resultats[0]["session"]
170:     print(f"  garde-boucle · {titre} · seuils : durée > {fr(seuils[0], 0)} s · "
171:           f"rép. > {pct(seuils[1])} · délai moyen > 2 000 ms")
172:     if lignes:
173:         if len(lignes) <= AFFICHAGE:
174:             choix = lignes
175:         else:
176:             signales = [l for l in lignes if l[2]["motifs"]]
177:             normaux = sorted((l for l in lignes if not l[2]["motifs"]),
178:                              key=lambda l: -l[2]["duree"])
179:             choix = sorted(signales + normaux[:max(0, AFFICHAGE - len(signales))],
180:                            key=lambda l: (l[0], l[2]["debut_ms"] or 0))
181:         if toutes:
182:             print(f"  {'session':<8}  {'tou
… [4946 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:\n    lignes = [(o, r[\"session\"], p) for o, r in enumerate(resultats) for p in r[\"pas\"]]\n    titre = f\"{l … [5670 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "            prefixe = f\"  {session:<8}  \" if toutes else \"  \"\n            print(f\"{prefixe}{p['tour']:>4}  {p['pas']:>4}  {fin}\")", "old_string": "            print(f\"{'  ' + f'{session:<8}  … [89 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo OK", "description": "Check line count and syntax", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
314 tools/garde_boucle.py
OK
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "limit": 110, "offset": 205}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py</path>
<type>file</type>
<content>
205:         prefixe = f"{session} · " if toutes else ""
206:         print(f"  pire pas : {prefixe}tour {pire['tour']} pas {pire['pas']} — "
207:               f"{duree_lisible(pire['duree'])} · {milliers(pire['tokens'])} tokens · "
208:               f"rép. {pct(pire['repetition'])}")
209:     else:
210:         print("  aucun pas de raisonnement à analyser.")
211: 
212: def pas_json(p: dict) -> dict:
213:     return dict(p, tok_s=round(p["tokens"] / p["duree"], 2) if p["duree"] else None,
214:                 signale=bool(p["motifs"]), debut=heure_lisible(p["debut_ms"]))
215: 
216: def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:
217:     tous = [(r["session"], p) for r in resultats for p in r["pas"]]
218:     pire = max(tous, key=lambda x: (x[1]["duree"], x[1]["repetition"]), default=None)
219:     return {
220:         "outil": "garde_boucle",
221:         "genere": datetime.now().isoformat(timespec="seconds"),
222:         "seuils": {"secondes": seuils[0], "repetition": seuils[1],
223:                    "delai_moyen_ms": S_DELAI},
224: 
… [4651 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:\n    tous = [(r[\"session\"], p) for r in resultats for p in r[\"pas\"]]\n    pire = max(tous, key=lambda x: (x[1][\"du … [5284 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "        resultats = [traiter(t, seuils) for t in traces if t.is_file() and t.stat().st_size > 0]\n        if not resultats:\n            print(\"  ❌ aucune trace lisible — rien à analyser.\", file=s … [2044 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo OK", "description": "Check final line count and syntax", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
297 tools/garde_boucle.py
OK
  ```

### 🤖 Assistant

⏵ Validation finale : auto-test, JSON, trace tronquée et repli sans zstandard.

- **bash** `{"command": "python3 tools/garde_boucle.py /home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd; echo \"code retour : $?\"", "description": "Final auto-test on f0a900f6 trace", "timeoutMs": 120000, "workdir": "/hom … [45 caractères tronqués]`

  ```
garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok
 
… [756 caractères tronqués]
  ```

- **bash** `{"command": "set -e\nTRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\npython3 tools/garde_boucle.py \"$TRACE\" --json > /tmp/gb.json\npython3 - <<'PY'\nimport json\nd=json.load(open('/tmp/gb.json'))\npri … [405 caractères tronqués]`

  ```
(no output)
[exit code: 1]
  ```

- **bash** `{"command": "set +e\nTRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\necho '== fichier absent =='\npython3 tools/garde_boucle.py /tmp/inexistant.zstd; echo \"code=$?\"\necho '== fichier vide =='\n: > /tm … [541 caractères tronqués]`

  ```
== fichier absent ==
code=2
== fichier vide ==
code=2
== trace tronquée (200 Ko) ==
  garde-boucle · tmp · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     1     1  24/11 20:15        1,9 s      275   141,8    4,1 %  ok
     1     2  24/11 20:15        0,7 s      121   163,1    5,2 %  ok
     1     4  24/11 20:15        0,8 s       92   120,6    6,7 %  ok
code=0
== sans module zstandard (repli zstd -dc) ==

  résumé · 266 pas de raisonnement · 3 signalé(s) · 263 sans alerte
  45 pas sans raisonnement ignoré(s) (aucun texte, aucun délai)
  242 pas sur 266 durent moins d'une minute
  pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %
code=1
[stderr]
  ❌ /tmp/inexistant.zstd : fichier introuvable, illisible ou vide
  ❌ /tmp/vide.zstd : fichier introuvable, illisible ou vide
  ```

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\nhead -c 200000 \"$TRACE\" > /tmp/tronquee.zstd\necho '== repli subprocess sur trace tronquée =='\npython3 -S tools/garde_boucle.py /tmp/tronq … [332 caractères tronqués]`

  ```
== repli subprocess sur trace tronquée ==
  avertissement : /tmp/tronquee.zstd — archive zstd tronquée (/tmp/tronquee.zstd : Read error (39) : premature end)
  garde-boucle · tmp · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     1     1  24/11 20:15        1,9 s      275   141,8    4,1 %  ok
     1     2  24/11 20:15        0,7 s      121   163,1    5,2 %  ok
     1     4  24/11 20:15        0,8 s       92   120,6    6,7 %  ok
     1     5  24/11 20:15        1,4 s      126    87,3    4,2 %  ok
     1     6  24/11 20:15        2,0 s      220   107,4    3,0 %  ok
code=0
== zstd -dc direct ==
code=1
560965 /tmp/out.jsonl
/tmp/tronquee.zstd : Read error (39) : premature end
  ```

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\nhead -c 200000 \"$TRACE\" > /tmp/tronquee.zstd\npython3 - <<'PY'\nimport zstandard, io\nwith open('/tmp/tronquee.zstd','rb') as f:\n    d=zst … [484 caractères tronqués]`

  ```
read ok 560965 eof? None
close None
  ```

### 🤖 Assistant

⏵ Correction robustesse : `zstd -dc` d'abord (il détecte les coupures), module en repli.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def lire(chemin: Path) -> tuple[str, list[str]]:\n    \"\"\"Rend le JSONL décompressé ; toute anomalie devient un avertissement.\"\"\"\n    if not chemin.name.endswith(\".zstd\"):\n        try: retu … [2345 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "l'entrée est introuvable ou vide. Trace lue par `zstd -dc` (qui voit les\ncoupures), sinon par `zstandard` ; trace tronquée = avertissement, jamais de\ntraceback. 100 % hors-ligne.", "old_string": " … [153 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo SYNTAXE_OK", "description": "Check count and syntax after robustness fix", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
296 tools/garde_boucle.py
SYNTAXE_OK
  ```

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\nhead -c 200000 \"$TRACE\" > /tmp/tronquee.zstd\npython3 tools/garde_boucle.py /tmp/tronquee.zstd 2>&1 | head -3; echo \"code=${PIPESTATUS[0]} … [313 caractères tronqués]`

  ```
avertissement : /tmp/tronquee.zstd — archive zstd tronquée (/tmp/tronquee.zstd : Read error (39) : premature end)
  garde-boucle · tmp · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
code=0
== module zstandard seul (PATH vide) ==
  45 pas sans raisonnement ignoré(s) (aucun texte, aucun délai)
  242 pas sur 266 durent moins d'une minute
  pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %
code=1
  ```

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\npython3 tools/garde_boucle.py \"$TRACE\" > /tmp/gb_autotest.txt 2>/tmp/gb_autotest.err; code=$?\ncat /tmp/gb_autotest.txt; echo \"code retour … [320 caractères tronqués]`

  ```
garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok
 
… [812 caractères tronqués]
  ```

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\npython3 tools/garde_boucle.py \"$TRACE\" --json > /tmp/gb.json; code=$?\n/usr/bin/python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/gb.js … [773 caractères tronqués]`

  ```
json valide · outil garde_boucle · pas 266 · signalés 3
code=1
code --toutes=1
  b           12     3  25/11 21:58  50 min 53 s   10 494     3,4   71,5 %  ⚠ durée+répétition
  b           12     4  25/11 22:49      18,30 h   25 245     0,4   97,4 %  ⚠ durée+répétition+délai
  affichage : 20 pas sur 532 — tous les signalés et les plus longs (--json pour le détail complet)

  résumé · 532 pas de raisonnement · 6 signalé(s) · 526 sans alerte
  90 pas sans raisonnement ignoré(s) (aucun texte, aucun délai)
  484 pas sur 532 durent moins d'une minute
  pire pas : a · tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
KeyError: 'duree_s'
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py", "new_string": "def pas_json(p: dict) -> dict:\n    q = dict(p, tok_s=round(p[\"tokens\"] / p[\"duree\"], 2) if p[\"duree\"] else None,\n             signale=bool(p[\"motifs\"]), debut=heure_lisible(p[\"debut_ms\"] … [365 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/garde_boucle.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/garde_boucle.py; python3 -m py_compile tools/garde_boucle.py && echo OK\nTRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\npython3 tools/garde_boucle.py \"$TRACE\" --json > /tmp/g … [487 caractères tronqués]`

  ```
298 tools/garde_boucle.py
OK
json valide · pas 266 · signalés 3
pire: 12 4 65878.401 0.9737113811452625 ['durée', 'répétition', 'délai']
clés: ['debut', 'debut_ms', 'delai_max_ms', 'delai_moyen_ms', 'duree_s', 'motifs', 'mots', 'occurrences', 'pas', 'repetition', 'signale', 'tok_s', 'tokens', 'tour']
code=1
  ```

### 🤖 Assistant

⏵ Récupération de la sortie finale et vérification du dépôt (aucune autre modification).

- **bash** `{"command": "TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd\npython3 tools/garde_boucle.py \"$TRACE\" > /tmp/gb_final.txt 2>/tmp/gb_final.err; code=$?\ncat /tmp/gb_final.txt; echo \"code retour : $code\ … [195 caractères tronqués]`

  ```
garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok
 
… [771 caractères tronqués]
  ```

- **bash** `{"command": "git status --porcelain; echo '---'; ls -l tools/garde_boucle.py; echo '---'; python3 tools/garde_boucle.py --help >/dev/null; echo \"help code=$?\"; python3 tools/garde_boucle.py >/dev/null 2>&1; echo \"sans argument code=$?\"", "description": "Verify only new file and CLI error codes", … [62 caractères tronqués]`

  ```
M AGENTS.md
 M docs/methode/continuite.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
?? tools/garde_boucle.py
---
-rw-------. 1 stephane stephane 15087 26 nov 18:13 tools/garde_boucle.py
---
help code=0
sans argument code=2
  ```

### 🤖 Assistant

⏵ Envoi du rapport au parent, puis réponse finale.

- **bash** `{"command": "chmod 755 tools/garde_boucle.py && ls -l tools/garde_boucle.py && wc -l tools/garde_boucle.py", "description": "Make new tool executable and confirm size", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rwxr-xr-x. 1 stephane stephane 15087 26 nov 18:13 tools/garde_boucle.py
298 tools/garde_boucle.py
  ```

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "LIVRÉ : tools/garde_boucle.py (298 lignes, seul fichier créé/modifié, aucun commit). Le dépôt avait déjà d'autres modifications (AGENTS.md, drave-core, journal) que je n'ai pas touchées.\n\nAUTO-TEST (trace f0a900f6) — code retour 1 :\ … [2548 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

- **bash** `{"command": "/usr/bin/python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/gb.json'))\nfor p in d['sessions'][0]['pas']:\n    if p['signale']:\n        print(p['tour'], p['pas'], p['duree_s'], p['tokens'], p['tok_s'], p['repetition'], p['delai_moyen_ms'], p['delai_max_ms'], p['debut'], p['motifs']) … [64 caractères tronqués]`

  ```
11 5 31639.567 18189 0.57 0.8904703658400979 1739.4890868107098 57238 25/11 13:05 ['durée', 'répétition']
12 3 3053.229 10494 3.44 0.7151491518814583 290.9499714122356 11314 25/11 21:58 ['durée', 'répétition']
12 4 65878.401 25245 0.38 0.9737113811452625 2609.562329174094 81570 25/11 22:49 ['durée', 'répétition', 'délai']
  ```

### 🤖 Assistant

## Livrable

`tools/garde_boucle.py` — 298 lignes, seul fichier créé. Aucun autre fichier modifié, aucun commit.

## Auto-test obligatoire

Commande :

```bash
TRACE=/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd
python3 tools/garde_boucle.py "$TRACE"; echo "code retour : $?"
```

Sortie :

```text
  garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok
    10    15  25/11 12:04   2 min 18 s   16 222   117,5    6,6 %  ok
    11     5  25/11 13:05       8,79 h   18 189     0,6   89,0 %  ⚠ durée+répétition
    12     1  25/11 21:54   2 min 39 s    3 750    23,6    6,1 %  ok
    12     3  25/11 21:58  50 min 53 s   10 494     3,4   71,5 %  ⚠ durée+répétition
    12     4  25/11 22:49      18,30 h   25 245     0,4   97,4 %  ⚠ durée+répétition+délai
  affichage : 20 pas sur 266 — tous les signalés et les plus longs (--json pour le détail complet)

  résumé · 266 pas de raisonnement · 3 signalé(s) · 263 sans alerte
  45 pas sans raisonnement ignoré(s) (aucun texte, aucun délai)
  242 pas sur 266 durent moins d'une minute
  pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %
code retour : 1
```

Les deux pas exigés sont bien signalés : **25/11 13:05 (8,79 h)** et **25/11 22:49 (18,30 h, fin le 26/11 à 17:08)**. Un troisième signalement apparaît, **tour 12 pas 3 (21:58, 50 min 53 s, 71,5 % de répétition)** : ce n'est pas un pas normal, c'est le pas intermédiaire de la même dérive (8 h 47 + 51 min + 18 h 17 ≈ 27 h). Les 242 pas de moins d'une minute ne sont pas signalés.

Métriques des trois pas (issues de `--json`) :

| Pas | Durée | Tokens | tok/s | Rép. | Délai moyen | Délai max |
|---|---:|---:|---:|---:|---:|---:|
| 11/5 | 31 639,6 s | 18 189 | 0,57 | 89,0 % | 1 739 ms | 57 238 ms |
| 12/3 | 3 053,2 s | 10 494 | 3,44 | 71,5 % | 291 ms | 11 314 ms |
| 12/4 | 65 878,4 s | 25 245 | 0,38 | 97,4 % | 2 610 ms | 81 570 ms |

## Autres commandes de vérification

```bash
python3 tools/garde_boucle.py --help                                  # code 0
python3 tools/garde_boucle.py TRACE --json | python3 -m json.tool     # JSON valide, 266 pas, 3 signalés
DSH_HOME=/tmp/dsh_gb python3 tools/garde_boucle.py --toutes           # 2 copies : 532 pas, 6 signalés, code 1
python3 tools/garde_boucle.py /tmp/inexistant.zstd                    # code 2, message clair
head -c 200000 TRACE > /tmp/tronquee.zstd && python3 tools/garde_boucle.py /tmp/tronquee.zstd
# avertissement « archive zstd tronquée », analyse partielle, pas de traceback
PATH=/nonexistent /usr/bin/python3 tools/garde_boucle.py TRACE        # repli module zstandard, code 1
```

## Choix et limites, documentés dans l'en-tête

- **Occurrences sans chevauchement** : compter les fenêtres glissantes du 4-gramme donnerait 356 % et 389 % pour les deux boucles, une « part » supérieure à 100 %. Le comptage sans chevauchement retrouve 89,0 % et 97,4 %, cohérents avec les 90 %/98 % du récit.
- **Minimum 50 mots** : en dessous, un unique 4-gramme pèserait 8 à 33 % ; cela évite de signaler le pas 1/15 (0,4 s, 12 mots, 33 %) qui est un artefact de petit échantillon.
- **Lecture zstd** : `zstd -dc` est essayé d'abord car il détecte les coupures (`premature end`) ; le module `zstandard` 0.25 sert de repli. Une trace tronquée donne un avertissement et l'analyse de ce qui est lisible.
- **Tableau** : les 8 colonnes demandées. Les délais moyen/max sont dans `--json` et le verdict indique `+délai`.
- Le tableau est tronqué au-delà de 20 lignes (tous les signalés + les plus longs) ; `--json` contient les 266 pas.

