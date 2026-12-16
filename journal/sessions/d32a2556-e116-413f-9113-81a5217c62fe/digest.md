# Session DSH — relecture

- identifiant : `d32a2556-e116-413f-9113-81a5217c62fe`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:18:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A29 : créer UNIQUEMENT `tools/interfaces/mesure_concurrence.py`, `tools/tests/interactions/test_concurrence.py`, `reports/rapport-i10d-concurrence.md`, `reports/i10d-concurrence.json` (unittest stdlib, français, déterministe, <20 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (serveur.py, commandes.py, mesure_i12.py pour les helpers HTTP/serveur éphémère 127.0.0.1:0, mesure_perf.py si utile).

But : mesurer la concurrence HTTP réelle du serveur local (pas seulement 5 requêtes) :
- serveur éphémère `C.creer_serveur("127.0.0.1", 0)` avec socle temporaire et sessions persistées temporaires si utile ; `sante` et `commande` simples.
- charge concurrente : 8 threads × 20 requêtes (160 requêtes) sur `POST /api/v1/commande` (`sante` ou `maths.calculer`), mesurer durée totale, débit (req/s), latences p50/p95/max approximatives (par requête), statuts HTTP (tous 200 attendus, aucune exception, nombre de réponses ok = 160/160).
- sessions concurrentes : 8 threads × 5 `session.creer` (40 sessions) sans quota (limite max_sessions=128 via `commandes.configurer(store=SessionStore(max_sessions=128, chemin=...))` ou réinitialisation) → 40 ids uniques, toutes 200, persistance/reprise si `chemin` fourni.
- contrôle négatif : 8 threads × 5 requêtes invalides (commande inconnue) → toutes 400 `COMMANDE_INCONNUE`, aucune exception, enveloppe valide ; et un contrôle que le nombre de succès n'est pas 160/160 sur ce lot.
- limites : machine partagée, 8 threads Python (GIL), pas de longue durée, 127.0.0.1, latences indicatives ; explicite dans rapport.
CLI `--porte` (vérifie 200/200, 40 ids uniques, 40/40 refus, serveurs arrêtés) et `--mesure reports/i10d-concurrence.json`. Test `test_concurrence.py` rapide (<10 s) avec assertions robustes (pas de seuils serrés). Rapport md : chiffres, dispositif, contrôle négatif, ce qui pourrait rendre faux, limites, reproduire, fichiers. Vérifie : `python3 -m tools.interfaces.mesure_concurrence --porte`, `python3 -m unittest tools.tests.interactions.test_concurrence -v`, puis `--mesure reports/i10d-concurrence.json` (JSON identique aux chiffres du rapport). Rends : chiffres, fichiers, sorties exactes, limites. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Repérage des fichiers d'interface et helpers de mesure existants.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/interfaces/ && ls tools/tests/interactions/ | head -50 && ls reports/ | grep -i i10d || true", "description": "Lister les fichiers pertinents et l'état git"}`

  ```
M docs/produit/interactions.md
 M journal/sessions/6321d734-b4fc-47eb-8bf0-b985b4c10b44/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/n1_neural_rsn.py
 M tools/tests/test_n1_neural_rsn.py
?? tools/tests/interactions/test_proprietes_core.py
?? tools/tests/interactions/test_proprietes_formats.py
?? tools/tests/interactions/test_schemas_commandes.py
s/v7
commandes.py
console.py
__init__.py
mesure_i10b.py
mesure_i12.py
mesure_interfaces.py
mesure_perf.py
__pycache__
serveur.py
vues
__init__.py
__pycache__
test_actions.py
test_cas_usage.py
test_console_etendue.py
test_corpus_interactions.py
test_executeur.py
test_formats.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_integration_bout_en_bout.py
test_interaction.py
test_interfaces.py
test_modules.py
test_natif_multisurface.py
test_perf.py
test_promotion.py
test_proprietes_core.py
test_proprietes_formats.py
test_schemas_commandes.py
test_schemas_json.py
test_socle_persistance.py
test_socle.py
test_validation_schemas.py
  ```

- **glob** `{"pattern": "**/mesure_i12.py"}`

  ```
tools/interfaces/mesure_i12.py
  ```

- **glob** `{"pattern": "**/serveur.py"}`

  ```
tools/structures/serveur.py
build/lib/tools/structures/serveur.py
tools/interfaces/serveur.py
  ```

- **glob** `{"pattern": "**/commandes.py"}`

  ```
tools/interfaces/commandes.py
  ```

- **glob** `{"pattern": "**/mesure_perf.py"}`

  ```
tools/interfaces/mesure_perf.py
  ```

### 🤖 Assistant

⏵ Lecture des helpers serveur, commandes et mesures existantes.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """mesure_i12.py — A1/I12 : jeton, quota, sessions isolées, persistance du socle.
3: 
4: Mesure par de vrais appels HTTP sur un serveur éphémère (`127.0.0.1`, port 0) : jeton
5: (401/403/200, aucune fuite), quota (429 + `Retry-After`, reset de fenêtre), sessions
6: (interaction et exécuteur, isolation, permissions non élargissables, rejeu, annulation,
7: audit, fermeture, TTL direct sur `SessionStore`), persistance JSONL du socle (rechargement
8: fidèle, candidats), concurrence (5 requêtes simultanées).
9: 
10: Usage :
11:   python3 -m tools.interfaces.mesure_i12 --porte
12:   python3 -m tools.interfaces.mesure_i12 --mesure reports/i12-adaptateurs.json
13: """
14: from __future__ import annotations
15: 
16: import argparse
17: import http.client
18: import json
19: import pathlib
20: import shutil
21: import ssl
22: import subprocess
23: import sys
24: import tempfile
25: import threading
26: import time
27: 
28: RACINE = pathlib.Path(__file__).resolve().parents[2]
29: if str(RACINE) not in sys.path:
30:     sys.path.insert(0, str(RACI
… [27333 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """serveur.py — I10/I12 : API HTTP JSON, UI locale, jeton, quota, sessions, persistance.
3: 
4: Le serveur expose `GET /` (UI), `GET /app.js`, `GET /style.css`, les routes API
5: `/api/v1/{sante,version,capacites,commande,sessions…}`. Il appelle le **même routeur** que la
6: console (`commandes.executer`) et applique les garde-fous : écoute `127.0.0.1` par défaut,
7: `Host`/`Origin` en allowlist, corps borné (1 Mio), `Cache-Control: no-store`, `nosniff`, CSP
8: sans CDN, jeton **optionnel** `DRAVE_API_TOKEN` (401 manquant / 403 faux), quota de débit
9: optionnel (429 + `Retry-After`). Les sessions et le socle persisté (`--socle JSONL`) sont
10: multi-utilisateur et isolés. Aucune clé ni logique métier dans l'UI.
11: Guide : [`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
12: [`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).
13: 
14: Usage :
15:   python3 -m tools.interfaces.serveur --port 8765
16:   python3 -m tools.interfaces.serveur --port 8765 --jeton secret --limite-requ
… [19425 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """commandes.py — I10 : le routeur unique de commandes du programme I.
3: 
4: Une requête JSON `{schema:"drave.commande", version:1, commande, params, trace}` est validée,
5: routée vers un noyau (I01, I02, I03, I05, I11) et transformée en **réponse canonique**
6: `schema:"drave.reponse"` : `statut` (`ok`, `refus`, `indisponible`, `erreur`), `resultat`, `rsn`,
7: `refus`, `trace`, `cout`. La console et l'API HTTP appellent **cette** fonction ; aucune logique
8: métier ne vit dans les adaptateurs. Contrat :
9: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
10: fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).
11: 
12: Usage :
13:   python3 -m tools.interfaces.commandes --porte
14:   python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
15: """
16: from __future__ import annotations
17: 
18: import argparse
19: import json
20: import os
21: import pathlib
22: import sys
23: import threading
24: from typing import Any, Callable
25: 
26: RACINE = 
… [20717 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des helpers HTTP, du magasin de sessions et de mesure_perf.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_interfaces.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sessions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_interfaces.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """mesure_interfaces.py — I10 : parité console/API, refus, sécurité et UI.
3: 
4: Mesure le contrat de I10 par des appels **réels** : sous-processus de la console et requêtes
5: HTTP à un serveur éphémère (`127.0.0.1`, port 0). Les deux adaptateurs appellent le même
6: routeur `commandes.executer` ; la mesure vérifie que la réponse canonique est identique.
7: Usage : `python3 -m tools.interfaces.mesure_interfaces --mesure reports/i10-interfaces.json`.
8: """
9: from __future__ import annotations
10: 
11: import argparse
12: import http.client
13: import json
14: import pathlib
15: import socket
16: import subprocess
17: import sys
18: import threading
19: import time
20: from typing import Any
21: 
22: RACINE = pathlib.Path(__file__).resolve().parents[2]
23: if str(RACINE) not in sys.path:
24:     sys.path.insert(0, str(RACINE))
25: 
26: from tools.interfaces import commandes as C  # noqa: E402
27: from tools.interfaces import serveur as S  # noqa: E402
28: 
29: 
30: def _canon(obj: Any) -> str:
31:     return json.dumps(obj, en
… [11677 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sessions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """sessions.py — A1/I12 : sessions multi-utilisateur (interaction et exécution).
3: 
4: Un **magasin de sessions** isole les états par utilisateur : une session d'interaction porte
5: un `Session` de I03 ; une session d'exécution porte un `Executeur` de I04 et son état courant.
6: Les **permissions** sont accordées à la création de la session ; une requête ne peut pas les
7: élargir. Chaque session a un TTL (horloge injectable pour les tests), le magasin a une borne
8: (`max_sessions`) et un compteur d'événements. Une session expirée ou fermée est refusée
9: (`SESSION_EXPIREE`, `SESSION_INCONNUE`). Contrat :
10: [`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
11: [`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).
12: 
13: Usage :
14:   python3 -m tools.interactions.sessions --porte
15: """
16: from __future__ import annotations
17: 
18: import argparse
19: import copy
20: import json
21: import os
22: import pathlib
23: import sys
24: import threading
25: import time
26: f
… [18005 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """mesure_perf.py — I10c : banc de performance reproductible des interfaces du programme I.
3: 
4: Mesure, en CPU seul et sans dépendance externe :
5: - la latence **en processus** de sept commandes du routeur `commandes.executer`
6:   (`sante`, `format.lire` html, `action.interpreter`, `maths.calculer`,
7:   `socle.enregistrer`, `promotion.detecter`, `session.creer`) ;
8: - la latence HTTP locale sur un serveur éphémère (`127.0.0.1`, port 0) :
9:   `GET /api/v1/sante` et `POST /api/v1/commande` simple, avec débit approximatif ;
10: - un **contrôle négatif** : commande inconnue refusée (`COMMANDE_INCONNUE`, code HTTP 400)
11:   sans exception, mesurée comme les autres appels.
12: 
13: Chaque cas est précédé d'un échauffement et rend `min`, `moyenne`, `p50`, `p95`, `max` en
14: millisecondes (`time.perf_counter`, arrondi 3 décimales), avec le nombre d'échantillons.
15: 
16: Usage :
17:   python3 -m tools.interfaces.mesure_perf --porte
18:   python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json
19: """
20: from 
… [21371 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des tests existants pour caler le style et les conventions.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py", "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_perf.py — I10c : invariants robustes du banc de performance des interfaces."""
3: from __future__ import annotations
4: 
5: import json
6: import math
7: import pathlib
8: import sys
9: import tempfile
10: import unittest
11: 
12: RACINE = pathlib.Path(__file__).resolve().parents[3]
13: if str(RACINE) not in sys.path:
14:     sys.path.insert(0, str(RACINE))
15: 
16: from tools.interfaces import mesure_perf as M  # noqa: E402
17: 
18: BORNE_MS = 5000.0
19: 
20: 
21: class TestPerf(unittest.TestCase):
22:     @classmethod
23:     def setUpClass(cls):
24:         cls.m = M.mesurer()
25: 
26:     def _stats(self):
27:         for c in self.m["commandes"]:
28:             yield f"commande.{c['nom']}", c["latence_ms"]
29:         for nom in ("get_sante", "post_commande"):
30:             yield f"http.{nom}", self.m["http"][nom]["latence_ms"]
31:         yield "controle_negatif", self.m["controle_negatif"]["latence_ms"]
32: 
33:     def test_nombre_echantillons_et_cas(self):
34:         noms = [c["nom"] for c in self.m["command
… [5118 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_i12.py — A1/I12 : jeton, quota, sessions, persistance, TTL."""
3: from __future__ import annotations
4: 
5: import pathlib
6: import sys
7: import unittest
8: 
9: RACINE = pathlib.Path(__file__).resolve().parents[3]
10: if str(RACINE) not in sys.path:
11:     sys.path.insert(0, str(RACINE))
12: 
13: from tools.interactions import sessions as SES  # noqa: E402
14: from tools.interfaces import mesure_i12 as M  # noqa: E402
15: 
16: 
17: class TestI12(unittest.TestCase):
18:     def test_sessions_direct(self):
19:         h = {"t": 100.0}
20:         store = SES.SessionStore(horloge=lambda: h["t"], ttl_s=5.0, max_sessions=2)
21:         a = store.creer("interaction")
22:         self.assertTrue(a["ok"], a)
23:         sid = a["session_id"]
24:         r = store.evenement(sid, {"type": "demande", "surface": "jouer case:4",
25:                                   "format": "commande-console"})
26:         self.assertTrue(r["ok"], r)
27:         h["t"] += 6.0
28:         self.assertEqual(store.evenement(sid, {"type": "interruptio
… [1755 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -E 'i10|concurrence' ; ls reports/*.md | head -20; grep -rn \"A29\\|i10d\" docs/pilotage/roadmap.md reports/ 2>/dev/null | head -30", "description": "Repérer rapports et références A29/i10d"}`

  ```
i10b-parite-etendue.json
i10c-performance.json
i10-interfaces.json
rapport-i10b-parite-etendue.md
rapport-i10c-performance.md
rapport-i10-interfaces.md
reports/07-mesures-couche-commune.md
reports/aiguille-30b.md
reports/aiguille-gpt-oss.md
reports/alignement-verne.md
reports/bilan-b11.md
reports/bilan-multi-materiel.md
reports/campagne-benefices.md
reports/fiche-modele-natif.md
reports/fiche-nuit-17-10.md
reports/historique-passes-portes.md
reports/INDEX.md
reports/inventaire-donnees-entrainement.md
reports/note-panini-334.md
reports/rapport-0x2840-global.md
reports/rapport-0x2840-introuvable.md
reports/rapport-0x2840.md
reports/rapport-100g.md
reports/rapport-100m-30k.md
reports/rapport-100m-palier1.md
reports/rapport-150m-lr.md
reports/rapport-partition-integree.md:17:> `_expliciter_partition`, `meta.alternative`) ; fiche A29
reports/rapport-partition-integree.md:51:## 3. Contrôles (A29)
reports/rapport-partition-integree.md:78:- [`rapport-partition-syntagmes.md`](rapport-partition-syntagmes.md) — la fiche A29.
reports/rapport-etat-a.md:123:  (comme A23, A24, A26, A29). Il ne doit pas figurer dans l'inventaire A.
reports/rapport-etat-a.md:147:  homonyme de la ligne **A2.6**. Les
… [224 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport i10c pour reprendre la structure et le format.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10c-performance.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10c-performance.md</path>
<type>file</type>
<content>
1: # I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local
2: 
3: > **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **banc reproductible et
4: > rapide** — 7 commandes du routeur mesurées **en processus** (50 appels chacune, échauffement 5) :
5: > p50 de **0,005 ms** (`sante`) à **0,490 ms** (`promotion.detecter`) ; **HTTP local** sur serveur
6: > éphémère `127.0.0.1:0` : `GET /api/v1/sante` p50 **1,147 ms** (854,360 req/s), `POST
7: > /api/v1/commande` p50 **1,392 ms** (707,306 req/s) ; **contrôle négatif** : commande inconnue
8: > refusée **50/50** (`COMMANDE_INCONNUE`, HTTP 400, sans exception) en p50 **0,003 ms** ; serveur
9: > arrêté **proprement** (thread arrêté, socket fermé).
10: >
11: > **Dispositif** : CPU seul, bibliothèque standard uniquement (`time.perf_counter`,
12: > `http.client.HTTPConnection`, `http.server`), sans numpy, aucun modèle, hors réseau (boucle
13: > locale) ; routeur [`commandes.py`](../tools/interfaces/commandes.py), serveur
14: > [`serveur.py`]
… [7155 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interfaces.mesure_perf --porte 2>&1 | head -30", "description": "Vérifier le fonctionnement du banc perf existant"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.007 · max 0.013 ms (n=50)
  format.lire        : min 0.08 · moy 0.083 · p50 0.081 · p95 0.095 · max 0.099 ms (n=50)
  action.interpreter : min 0.095 · moy 0.1 · p50 0.097 · p95 0.108 · max 0.153 ms (n=50)
  maths.calculer     : min 0.056 · moy 0.059 · p50 0.058 · p95 0.064 · max 0.072 ms (n=50)
  socle.enregistrer  : min 0.385 · moy 0.394 · p50 0.391 · p95 0.411 · max 0.459 ms (n=50)
  promotion.detecter : min 0.494 · moy 0.511 · p50 0.505 · p95 0.562 · max 0.654 ms (n=50)
  session.creer      : min 0.018 · moy 0.029 · p50 0.022 · p95 0.034 · max 0.343 ms (n=50)
  http get_sante     : min 0.99 · moy 1.326 · p50 1.345 · p95 1.617 · max 1.729 ms (n=30) · débit 754.116 req/s
  http post_commande : min 0.936 · moy 1.273 · p50 1.243 · p95 1.648 · max 1.742 ms (n=20) · débit 785.345 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.004 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True,
… [123 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des références I10d/A29 et de l'état des tests.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"I10d\\|i10d\\|concurrence\" docs/pilotage/backlog/I10-interfaces.md docs/pilotage/roadmap.md 2>/dev/null | head -30; echo \"---\"; grep -n \"i10c\\|i10b\\|test_perf\" tools/toutes-les-portes.sh 2>/dev/null | head -20; echo … [87 caractères tronqués]`

  ```
---
---
Python 3.13.18
  ```

### 🤖 Assistant

⏵ Création du banc de mesure de concurrence HTTP avec ses invariants.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "content": "#!/usr/bin/env python3\n\"\"\"mesure_concurrence.py — I10d / A29 : concurrence HTTP locale du serveur d'interfaces.\n\nMesure par de vrais appels HTTP concurrents sur un serveur éphémè … [36531 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Premier essai du CLI --porte sur la mesure de concurrence.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m tools.interfaces.mesure_concurrence --porte", "description": "Exécuter la porte du banc de concurrence"}`

  ```
mesure concurrence : charge 160/160 (136.005 req/s, p50 8.11 · p95 11.497 · max 1037.53 ms (min 1.537, moy 20.519, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (414.67 créations/s, p50 16.226 · p95 26.255 · max 26.989 ms (min 5.871, moy 17.198, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.261 · p95 8.129 · max 1049.572 ms (min 1.476, moy 31.853, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ❌ controle_negatif.etablit absent ou mal formé
[stderr]

real	0m3,665s
user	0m0,514s
sys	0m0,171s
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"from tools.interfaces import commandes as C; import json; print(json.dumps(C.executer({'schema':C.SCHEMA_REQUETE,'version':1,'commande':'maths.calculer','params':{'formule':'2*x+3','variables':{'x':4}}}), ensure_ascii=Fa … [74 caractères tronqués]`

  ```
{"schema": "drave.reponse", "version": 1, "commande": "maths.calculer", "statut": "ok", "resultat": {"schema": "drave.maths", "version": 1, "operation": "calculer", "ok": true, "refus": null, "trace": [{"etape": "analyse"}, {"etape": "evaluation"}], "cout": {"octets": 5}, "formule": "2*x+3", "ast": ["+", ["*", ["n", {"num": 2, "den": 1}], ["v", "x"]], ["n", {"num": 3, "den": 1}]], "ast_latex": "((2 \\cdot x) + 3)", "resultat": {"regime": "exact", "valeur": "11"}, "regime": "exact", "empreinte": "a43efb74abf174746d74409edeb761027df164c6f8c190918a9fa2b77e30edce"}, "rsn": null, "refus": null, "trace": [{"etape": "analyse"}, {"etape": "evaluation"}], "cout": {"octets": 5}}
  ```

### 🤖 Assistant

⏵ Ajustement du texte du contrôle, du poll serveur et nettoyage d'un doublon.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "CONTROLE_NEGATIF_ETABLIT = (\n    \"Sur le lot concurrent de requêtes invalides, le serveur rend 40/40 réponses HTTP 400 \"\n    \"avec une enveloppe canonique valide et le refus CO … [878 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "def _demarrer(srv: S.ThreadingHTTPServer) -> tuple[int, threading.Thread]:\n    port = srv.server_address[1]\n    fil = threading.Thread(target=srv.serve_forever, daemon=True)\n     … [373 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "        store = SES.SessionStore(max_sessions=MAX_SESSIONS, chemin=sessions_path)\n        C.configurer(socle_path=str(socle_path), store=store)\n        C.configurer(store=store)\n … [318 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification répétée de la porte et de la stabilité des durées.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for i in 1 2 3; do echo \"=== run $i ===\"; time python3 -m tools.interfaces.mesure_concurrence --porte; done", "description": "Exécuter trois fois la porte pour observer la stabilité"}`

  ```
=== run 1 ===
  mesure concurrence : charge 160/160 (145.499 req/s, p50 6.413 · p95 11.107 · max 1029.01 ms (min 1.264, moy 18.816, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (273.405 créations/s, p50 27.093 · p95 33.811 · max 34.907 ms (min 6.969, moy 26.068, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.254 · p95 8.634 · max 1034.644 ms (min 1.677, moy 31.659, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : 200/200 attendus, 40 ids uniques, 40/40 refus, serveurs arrêtés
=== run 2 ===
  mesure concurrence : charge 160/160 (136.687 req/s, p50 7.872 · p95 11.416 · max 1035.553 ms (min 1.443, moy 20.158, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (273.851 créations/s, p50 26.427 · p95 33.883 · max 35.091 ms (min 6.274, moy 26.169, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 8.495 · p95 12.445 · max 1043.696 ms (min 1.72, moy 34.577, n=40)
  serveurs           : arrêtés propres True (2 serveurs : t
… [954 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostic du pic ~1 s (file d'écoute HTTP vs barrière de départ).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport threading, time, json\nfrom tools.interfaces import serveur as S, mesure_interfaces as MI\nsrv = S.creer_serveur(\"127.0.0.1\", 0)\nprint(\"request_queue_size =\", srv.request_queue_size)\nfil = threading.Thr … [1184 caractères tronqués]`

  ```
request_queue_size = 5
sans_barriere duree=1.051 min=1.40 p50=9.72 p95=14.07 max=1005.19
barriere duree=1.185 min=1.14 p50=8.99 p95=11.48 max=1052.48
  ```

### 🤖 Assistant

⏵ Ajout d'une limite nommée sur le pic de file d'écoute par défaut.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "    \"latences côté client avec une connexion HTTP neuve par requête (pas de keep-alive), donc indicatives\",\n    \"sessions persistées : 40 écritures JSON avec fsync sous verrou,  … [457 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Écriture des tests unittest robustes et rapides de concurrence.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py", "content": "#!/usr/bin/env python3\n\"\"\"test_concurrence.py — I10d / A29 : invariants robustes de la mesure de concurrence HTTP.\"\"\"\nfrom __future__ import annotations\n\nimport context … [8549 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests de concurrence et chronométrage.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_concurrence -v", "description": "Exécuter les tests unittest de concurrence"}`

  ```
[stderr]
test_charge_concurrente (tools.tests.interactions.test_concurrence.TestConcurrence.test_charge_concurrente) ... ok
test_cli_mesure_json (tools.tests.interactions.test_concurrence.TestConcurrence.test_cli_mesure_json) ... ok
test_cli_porte (tools.tests.interactions.test_concurrence.TestConcurrence.test_cli_porte) ... ok
test_controle_negatif (tools.tests.interactions.test_concurrence.TestConcurrence.test_controle_negatif) ... ok
test_limites_et_dispositif (tools.tests.interactions.test_concurrence.TestConcurrence.test_limites_et_dispositif) ... ok
test_porte_verte (tools.tests.interactions.test_concurrence.TestConcurrence.test_porte_verte) ... ok
test_preliminaire_sante_et_commande_simple (tools.tests.interactions.test_concurrence.TestConcurrence.test_preliminaire_sante_et_commande_simple) ... ok
test_serveurs_arretes_proprement (tools.tests.interactions.test_concurrence.TestConcurrence.test_serveurs_arretes_proprement) ... ok
test_sessions_concurrentes_et_persistance (tools.tests.interactions.test_concurrence.TestConcurrence.test_sessions_concurrentes_et_persistance) ... ok
test_statistiques_robustes (tools.tests.interactions.test_concurrence.TestConcurrence.test_statistiq
… [161 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale : porte, tests unittest, puis génération du JSON.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interfaces.mesure_concurrence --porte", "description": "Exécuter la porte de concurrence"}`

  ```
mesure concurrence : charge 160/160 (135.169 req/s, p50 8.425 · p95 11.552 · max 1045.11 ms (min 1.462, moy 20.537, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (275.866 créations/s, p50 26.284 · p95 34.966 · max 36.618 ms (min 9.676, moy 25.751, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 10.503 · p95 15.064 · max 1055.672 ms (min 1.538, moy 35.724, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : 200/200 attendus, 40 ids uniques, 40/40 refus, serveurs arrêtés
  ```

### 🤖 Assistant

⏵ Ajout d'un bilan agrégé explicite 200/200 (160 charge + 40 sessions).

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "        sessions[\"persistance\"] = persistance\n        serveurs.append(_arreter_serveur(srv2, fil2, port2))\n        srv2 = None\n        fil2 = None\n        return {\n           … [498 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "            \"preliminaire\": preliminaire,\n            \"charge\": charge,\n            \"sessions\": sessions,\n            \"controle_negatif\": controle_negatif,\n            \ … [586 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "    # -- serveurs arrêtés proprement\n    serveurs = m.get(\"serveurs\")", "new_string": "    # -- bilan agrégé (160 charge + 40 sessions = 200 HTTP 200 attendus)\n    bilan = m.get … [907 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py", "old_string": "        else:\n            print(\"  ✅ porte concurrence verte : 200/200 attendus, 40 ids uniques, \"\n                  \"40/40 refus, serveurs arrêtés\")", "new_string": "         … [339 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_concurrence.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des assertions sur le bilan agrégé 200/200 dans les tests.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py", "old_string": "    def test_porte_verte(self):\n        self.assertEqual(M.verifier(self.m), [])", "new_string": "    def test_bilan_agrege_200_sur_200(self):\n        b = self.m[\"bilan\"]\ … [413 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py", "old_string": "        self.assertEqual(rc, 0)\n        self.assertIn(\"porte concurrence verte\", sortie.getvalue())", "new_string": "        self.assertEqual(rc, 0)\n        self.assertIn( … [113 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification finale : porte de concurrence.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interfaces.mesure_concurrence --porte", "description": "Exécuter la porte de concurrence finale"}`

  ```
mesure concurrence : charge 160/160 (141.01 req/s, p50 5.787 · p95 9.055 · max 1064.335 ms (min 2.312, moy 18.883, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (312.396 créations/s, p50 26.817 · p95 32.981 · max 34.943 ms (min 4.409, moy 23.401, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 5.891 · p95 8.176 · max 1011.124 ms (min 1.594, moy 30.872, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : HTTP 200 200/200 (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, serveurs arrêtés
  ```

### 🤖 Assistant

⏵ Vérification finale : tests unittest de concurrence.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.interactions.test_concurrence -v", "description": "Exécuter les tests unittest de concurrence finaux"}`

  ```
[stderr]
test_bilan_agrege_200_sur_200 (tools.tests.interactions.test_concurrence.TestConcurrence.test_bilan_agrege_200_sur_200) ... ok
test_charge_concurrente (tools.tests.interactions.test_concurrence.TestConcurrence.test_charge_concurrente) ... ok
test_cli_mesure_json (tools.tests.interactions.test_concurrence.TestConcurrence.test_cli_mesure_json) ... ok
test_cli_porte (tools.tests.interactions.test_concurrence.TestConcurrence.test_cli_porte) ... ok
test_controle_negatif (tools.tests.interactions.test_concurrence.TestConcurrence.test_controle_negatif) ... ok
test_limites_et_dispositif (tools.tests.interactions.test_concurrence.TestConcurrence.test_limites_et_dispositif) ... ok
test_porte_verte (tools.tests.interactions.test_concurrence.TestConcurrence.test_porte_verte) ... ok
test_preliminaire_sante_et_commande_simple (tools.tests.interactions.test_concurrence.TestConcurrence.test_preliminaire_sante_et_commande_simple) ... ok
test_serveurs_arretes_proprement (tools.tests.interactions.test_concurrence.TestConcurrence.test_serveurs_arretes_proprement) ... ok
test_sessions_concurrentes_et_persistance (tools.tests.interactions.test_concurrence.TestConcurrence.test_sessions_concurren
… [246 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale : génération de reports/i10d-concurrence.json.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interfaces.mesure_concurrence --mesure reports/i10d-concurrence.json", "description": "Générer la mesure JSON finale de concurrence"}`

  ```
mesure concurrence : charge 160/160 (135.733 req/s, p50 7.971 · p95 14.231 · max 1044.435 ms (min 1.617, moy 20.505, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (36.812 créations/s, p50 20.055 · p95 26.507 · max 1066.003 ms (min 3.843, moy 44.449, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.875 · p95 10.5 · max 1063.758 ms (min 1.552, moy 32.98, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : HTTP 200 200/200 (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, serveurs arrêtés
  écrit : reports/i10d-concurrence.json
  ```

### 🤖 Assistant

⏵ Lecture du JSON final pour rédiger le rapport avec des chiffres exacts.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i10d-concurrence.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i10d-concurrence.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.concurrence",
3:  "version": 1,
4:  "dispositif": {
5:   "methode": "requêtes HTTP réelles http.client.HTTPConnection sur serveur éphémère 127.0.0.1:0, 8 threads Python synchronisés par barrière",
6:   "hote": "127.0.0.1",
7:   "port": 0,
8:   "threads": 8,
9:   "requetes_par_thread": {
10:    "charge": 20,
11:    "sessions": 5,
12:    "controle_negatif": 5
13:   },
14:   "commande_charge": "maths.calculer",
15:   "params_charge": {
16:    "formule": "2*x+3",
17:    "variables": {
18:     "x": 4
19:    }
20:   },
21:   "commande_simple": "sante",
22:   "commande_negative": "commande.inconnue",
23:   "requete_sessions": {
24:    "genre": "interaction"
25:   },
26:   "max_sessions": 128,
27:   "socle": "fichier JSONL temporaire (socle_path)",
28:   "persistance_sessions": "fichier JSON temporaire (SessionStore chemin=..., max_sessions=128)",
29:   "unite": "millisecondes (ms)",
30:   "horloge": "time.perf_counter",
31:   "percentiles": "p50/p95 par interpolation linéaire sur échantillons triés",
32:   "connexion_http": "http.client.HT
… [5093 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -I && git status --short && ls -la reports/i10d-concurrence.json", "description": "Relever date, état git et taille du JSON"}`

  ```
2026-12-16
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/7ff42ada-3e95-4bf3-a686-d97ec80115fc/digest.md
 M journal/sessions/b1967b55-aaa0-4f59-9130-e1bbd3064dbf/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/INDEX.md
M  reports/rapport-i10-interfaces.md
 M tools/n1_neural_rsn.py
A  tools/tests/interactions/test_invariants_registres.py
A  tools/tests/interactions/test_ui_exemples.py
 M tools/tests/test_n1_neural_rsn.py
?? reports/i10d-concurrence.json
?? reports/n1-neural-naturel.json
?? reports/rapport-n1-neural-naturel.md
?? tools/interfaces/mesure_concurrence.py
?? tools/tests/interactions/test_concurrence.py
-rw-r--r--. 1 stephane stephane 5321 16 déc 13:22 reports/i10d-concurrence.json
  ```

### 🤖 Assistant

⏵ Rédaction du rapport de concurrence avec les chiffres exacts du JSON.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10d-concurrence.md", "content": "# I10d — Concurrence HTTP locale : 160/160 commandes, 40 sessions uniques, 40/40 refus, pics max ~1 s\n\n> **Mission** : A29 · **Ligne** : I10d (concurrence HTTP) · **Date** : 2026-12-16  … [11736 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10d-concurrence.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Contrôle de cohérence rapport/JSON et des fichiers modifiés.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nm = json.loads(pathlib.Path(\"reports/i10d-concurrence.json\").read_text(encoding=\"utf-8\"))\nr = pathlib.Path(\"reports/rapport-i10d-concurrence.md\").read_text(encoding=\"utf-8\")\ndef fr(x) … [1404 caractères tronqués]`

  ```
OK charge.n 160
OK charge.min 1,617
OK charge.moyenne 20,505
OK charge.p50 7,971
OK charge.p95 14,231
OK charge.max 1044,435
OK sessions.n 40
OK sessions.min 3,843
OK sessions.moyenne 44,449
OK sessions.p50 20,055
OK sessions.p95 26,507
OK sessions.max 1066,003
OK controle_negatif.n 40
OK controle_negatif.min 1,552
OK controle_negatif.moyenne 32,98
OK controle_negatif.p50 6,875
OK controle_negatif.p95 10,5
OK controle_negatif.max 1063,758
--- fichiers de la mission ---
?? reports/i10d-concurrence.json
?? reports/rapport-i10d-concurrence.md
?? tools/interfaces/mesure_concurrence.py
?? tools/tests/interactions/test_concurrence.py
[stderr]
MISSING charge.duree: 1.178789
  ```

### 🤖 Assistant

⏵ Nouvelle vérification de cohérence (format brut des durées/débits).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nm = json.loads(pathlib.Path(\"reports/i10d-concurrence.json\").read_text(encoding=\"utf-8\"))\nr = pathlib.Path(\"reports/rapport-i10d-concurrence.md\").read_text(encoding=\"utf-8\")\ndef candi … [1343 caractères tronqués]`

  ```
OK charge.n 160
OK charge.min 1,617
OK charge.moyenne 20,505
OK charge.p50 7,971
OK charge.p95 14,231
OK charge.max 1044,435
OK sessions.n 40
OK sessions.min 3,843
OK sessions.moyenne 44,449
OK sessions.p50 20,055
OK sessions.p95 26,507
OK sessions.max 1066,003
OK controle_negatif.n 40
OK controle_negatif.min 1,552
OK controle_negatif.moyenne 32,98
OK controle_negatif.p50 6,875
OK controle_negatif.p95 10,5
OK controle_negatif.max 1063,758
OK charge.duree 1,178789
OK sessions.duree 1,086603
OK negatif.duree 1,074
OK charge.debit 135,733
OK sessions.debit 36,812
OK negatif.debit 37,23
OK bilan.http_200_ok 200
OK bilan.http_200_attendus 200
OK bilan.ids_uniques 40
OK bilan.refus 40
OK bilan.refus_attendus 40
Tous les chiffres clés du JSON sont présents dans le rapport.
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent.

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A29 terminée. Seuls les 4 fichiers demandés ont été créés, aucun autre fichier modifié, aucun commit.\nFichiers : tools/interfaces/mesure_concurrence.py ; tools/tests/interactions/test_concurrence.py ; reports/rapport-i10d-conc … [3758 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Mission A29 terminée, résultat transmis à l'agent parent.

Mission A29 terminée : seuls les 4 fichiers demandés ont été créés, aucun autre fichier modifié, aucun commit.

## Fichiers créés

- [`tools/interfaces/mesure_concurrence.py`](tools/interfaces/mesure_concurrence.py) — banc de concurrence HTTP et CLI `--porte` / `--mesure`
- [`tools/tests/interactions/test_concurrence.py`](tools/tests/interactions/test_concurrence.py) — 11 tests unittest robustes (~2,5 s)
- [`reports/rapport-i10d-concurrence.md`](reports/rapport-i10d-concurrence.md) — rapport complet
- [`reports/i10d-concurrence.json`](reports/i10d-concurrence.json) — mesure brute (chiffres identiques au rapport)

## Chiffres (JSON final)

| Lot (8 threads, serveur éphémère `127.0.0.1:0`) | Résultat | Durée | Débit | p50 / p95 / max |
|---|---|---:|---:|---:|
| Charge : 20 × `POST /api/v1/commande` `maths.calculer` (x=4) → 160 | **160/160** `ok`, HTTP `[200]`, 0 exception | 1,178789 s | **135,733 req/s** | 7,971 / 14,231 / 1044,435 ms |
| Sessions : 5 × `session.creer` → 40 (`max_sessions=128`, JSON temporaire) | **40/40** HTTP 200, **40 ids uniques**, persistance + reprise HTTP **40/40** | 1,086603 s | **36,812 créations/s** | 20,055 / 26,507 / 1066,003 ms |
| Contrôle négatif : 5 × `commande.inconnue` → 40 | **40/40** HTTP 400 `COMMANDE_INCONNUE`, enveloppes 40/40, **succès 0/40** (pas 160/160) | 1,074412 s | 37,23 req/s | 6,875 / 10,5 / 1063,758 ms |

- Min/moyenne charge : 1,617 / 20,505 ms ; min/moyenne sessions : 3,843 / 44,449 ms ; min/moyenne contrôle négatif : 1,552 / 32,98 ms.
- Bilan : **HTTP 200 200/200** (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, **2 serveurs arrêtés proprement** (thread arrêté, socket fermé).
- Le **pic max ~1 s** est cohérent avec la file d'écoute par défaut du `ThreadingHTTPServer` (`request_queue_size=5`) quand 8 threads ouvrent simultanément des connexions neuves (retransmission TCP ~1 s) ; il affecte durée/débit/max, pas p50/p95. Expliqué dans le rapport.

## Sorties exactes

**1) `python3 -m tools.interfaces.mesure_concurrence --porte`**
```text
  mesure concurrence : charge 160/160 (141.01 req/s, p50 5.787 · p95 9.055 · max 1064.335 ms (min 2.312, moy 18.883, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (312.396 créations/s, p50 26.817 · p95 32.981 · max 34.943 ms (min 4.409, moy 23.401, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 5.891 · p95 8.176 · max 1011.124 ms (min 1.594, moy 30.872, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : HTTP 200 200/200 (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, serveurs arrêtés
```

**2) `python3 -m unittest tools.tests.interactions.test_concurrence -v`**
```text
test_bilan_agrege_200_sur_200 ... ok
test_charge_concurrente ... ok
test_cli_mesure_json ... ok
test_cli_porte ... ok
test_controle_negatif ... ok
test_limites_et_dispositif ... ok
test_porte_verte ... ok
test_preliminaire_sante_et_commande_simple ... ok
test_serveurs_arretes_proprement ... ok
test_sessions_concurrentes_et_persistance ... ok
test_statistiques_robustes ... ok

----------------------------------------------------------------------
Ran 11 tests in 2.486s

OK
```

**3) `python3 -m tools.interfaces.mesure_concurrence --mesure reports/i10d-concurrence.json`**
```text
  mesure concurrence : charge 160/160 (135.733 req/s, p50 7.971 · p95 14.231 · max 1044.435 ms (min 1.617, moy 20.505, n=160))
  sessions           : 40/40 · 40 ids uniques · reprise HTTP 40 (36.812 créations/s, p50 20.055 · p95 26.507 · max 1066.003 ms (min 3.843, moy 44.449, n=40))
  contrôle négatif   : 40/40 refus HTTP [400] ['COMMANDE_INCONNUE'], succès 0/40 (160/160 ? False), p50 6.875 · p95 10.5 · max 1063.758 ms (min 1.552, moy 32.98, n=40)
  serveurs           : arrêtés propres True (2 serveurs : thread True / socket True, thread True / socket True)
  ✅ porte concurrence verte : HTTP 200 200/200 (160 charge + 40 sessions), 40 ids uniques, 40/40 refus, serveurs arrêtés
  écrit : reports/i10d-concurrence.json
```

## Limites

Machine partagée (latences/débits indicatifs, non comparables entre runs), 8 threads Python dans un seul processus (GIL), pas de charge longue (160+40+40 requêtes), `127.0.0.1` uniquement, latences côté client avec connexion neuve par requête, pic max ~1 s lié à la file d'écoute par défaut, persistance sessions avec `fsync` incluse, CPU seul stdlib. Test ~2,5 s (<10 s), mesure ~2,7 s (<20 s).

