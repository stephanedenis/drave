# Session DSH — relecture

- identifiant : `d25141e8-c9f9-43ed-bc13-023a0e451d60`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:41:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A42 : créer UNIQUEMENT `tools/tests/interactions/test_api_contrats.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py`, `tools/interfaces/mesure_i12.py`/`mesure_interfaces.py` pour les helpers HTTP et noms de routes.

Tests de contrat HTTP exhaustifs sur serveur éphémère `127.0.0.1:0` (avec jeton optionnel, socle/sessions temporaires) :
1) routes GET : `/` 200 HTML, `/app.js` 200 JS, `/style.css` 200 CSS, `/api/v1/sante` 200, `/api/v1/version` 200, `/api/v1/capacites` 200, `/api/v1/sessions` 200 (liste) ; en-têtes Content-Type, Content-Length, nosniff, no-store, CSP.
2) routes sessions complètes : `POST /api/v1/sessions` (interaction + executeur avec permissions+état), `POST /api/v1/sessions/{id}/evenement`, `/executer`, `/annuler`, `GET /api/v1/sessions/{id}/audit`, `GET /api/v1/sessions`, `DELETE /api/v1/sessions/{id}` (200 puis événement → 422 `SESSION_INCONNUE`), et erreurs de chemin : `/api/v1/sessions/inconnu/audit` 422, `/api/v1/foo` 404, `DELETE /api/v1/foo` 404, `POST /api/v1/foo` 404.
3) méthodes/corps : `POST /api/v1/commande` corps non-JSON 400, corps `[]` 400, JSON `null` 400, corps vide 400 ; corps JSON invalide sur `/sessions` 400 ; GET sur `/api/v1/sessions` sans jeton 401 si jeton configuré, etc.
4) sérialisation : toutes les réponses JSON sont décodables UTF-8, contiennent `schema` et `statut` (ou sont des refus nommés), aucune trace d'exception Python (`Traceback`, `Internal Server Error`) dans le corps, aucune fuite du jeton.
5) le serveur s'arrête proprement (shutdown + server_close) et aucun thread ne bloque.
Si un contrat n'est pas respecté (mauvais code HTTP, en-tête manquant, exception), ne modifie pas le produit : donne la requête exacte, attendu/obtenu et laisse le test échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_api_contrats -v`. Rends : nombre de routes/cas couverts, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des interfaces serveur et helpers HTTP pour cartographier les routes

- **bash** `{"command": "ls tools/interfaces/ && wc -l tools/interfaces/serveur.py tools/interfaces/mesure_i12.py tools/interfaces/mesure_interfaces.py 2>/dev/null; ls tools/tests/interactions/ 2>/dev/null | head", "description": "Lister interfaces et tests interactions", "workdir": "/home/stephane/Data13TB/ste … [22 caractères tronqués]`

  ```
commandes.py
console.py
__init__.py
mesure_concurrence.py
mesure_i10b.py
mesure_i12.py
mesure_interfaces.py
mesure_perf.py
__pycache__
serveur.py
vues
  416 tools/interfaces/serveur.py
  502 tools/interfaces/mesure_i12.py
  248 tools/interfaces/mesure_interfaces.py
 1166 total
__init__.py
__pycache__
test_actions.py
test_cas_usage.py
test_cli_persistance.py
test_concurrence.py
test_console_etendue.py
test_corpus_interactions.py
test_diagnostic.py
test_doc_exemples.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py", "limit": 400}`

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
… [18698 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des helpers de mesure et du routeur de commandes

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py", "offset": 401}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_interfaces.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py", "limit": 250}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py</path>
<type>file</type>
<content>
401:     ap.add_argument("--socle", default=None, help="fichier JSONL du socle (ou DRAVE_SOCLE)")
402:     ap.add_argument("--sessions", default=None,
403:                     help="fichier JSON des sessions persistées (ou DRAVE_SESSIONS)")
404:     ap.add_argument("--jetons-fichier", default=None,
405:                     help="JSON {jeton: {nom, permissions}} (ou DRAVE_JETONS_FICHIER)")
406:     ap.add_argument("--cert", default=None, help="certificat TLS PEM (ou DRAVE_TLS_CERT)")
407:     ap.add_argument("--cle", default=None, help="clé TLS PEM (ou DRAVE_TLS_KEY)")
408:     a = ap.parse_args(argv)
409:     servir(a.hote, a.port, jeton=a.jeton, limite_requetes=a.limite_requetes,
410:            fenetre_s=a.fenetre, socle_path=a.socle, sessions_path=a.sessions,
411:            jetons_fichier=a.jetons_fichier, cert=a.cert, cle=a.cle)
412:     return 0
413: 
414: 
415: if __name__ == "__main__":
416:     raise SystemExit(main())

(End of file - total 416 lines)
</content>
  ```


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
… [13181 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin de mesure_i12 et inspection des tests existants

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py", "offset": 250}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py</path>
<type>file</type>
<content>
250:     identites = {
251:         "tok-alice": {"nom": "alice", "permissions": ["partie.jouer"]},
252:         "tok-bob": {"nom": "bob", "permissions": ["maths.calculer"]},
253:     }
254:     multi = {}
255:     hq = {"t": 2000.0}
256:     srv_mq = S.creer_serveur("127.0.0.1", 0, jetons=identites, limite_requetes=2,
257:                              fenetre_s=60.0, horloge=lambda: hq["t"])
258:     port_mq, fil_mq = _demarrer(srv_mq)
259:     try:
260:         ha = {"Authorization": "Bearer tok-alice"}
261:         hb = {"Authorization": "Bearer tok-bob"}
262:         st_a1, _, _ = MI.http_req(port_mq, "GET", "/api/v1/sante", entetes=ha)
263:         st_a2, _, _ = MI.http_req(port_mq, "GET", "/api/v1/sante", entetes=ha)
264:         st_a3, _, b_a3 = MI.http_req(port_mq, "GET", "/api/v1/sante", entetes=ha)
265:         st_b1, _, _ = MI.http_req(port_mq, "GET", "/api/v1/sante", entetes=hb)
266:         multi["quota_par_identite"] = bool(
267:             st_a1 == 200 and st_a2 == 200 and st_a3 == 429 and st_b1 == 200
268:             and json.loads(b_a3)["refus"]
… [13164 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/ && sed -n '1,80p' tools/tests/interactions/test_actions.py && git status --short && git branch --show-current", "description": "Lister tests interactions et état git", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
__init__.py
__pycache__
test_actions.py
test_cas_usage.py
test_cli_persistance.py
test_concurrence.py
test_console_etendue.py
test_corpus_interactions.py
test_diagnostic.py
test_doc_exemples.py
test_executeur.py
test_formats.py
test_format_xml.py
test_fuzz_adversarial.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_integration_bout_en_bout.py
test_interaction.py
test_interfaces.py
test_invariants_registres.py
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
test_ui_exemples.py
test_validation_schemas.py
#!/usr/bin/env python3
"""test_actions.py — I02 : RSN-action, capacités, surfaces, refus, idempotence."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions.commun import empreinte  # noqa: E402


class TestActions(unittest.TestCase):
    def test_surfaces_meme_action(self):
        surf
… [4498 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Sondage des réponses HTTP réelles sur serveur éphémère

- **bash** `{"command": "python3 - <<'PY'\nimport http.client, json, tempfile, pathlib, threading, time, inspect\nfrom tools.interfaces import serveur as S\nfrom tools.interfaces import commandes as C\nfrom tools.interactions import actions as A\nprint('configurer sig:', inspect.signature(C.configurer))\nprint( … [5957 caractères tronqués]`

  ```
configurer sig: (*, socle_path: 'str | None' = None, store: 'SES.SessionStore | None' = None, sessions_path: 'str | None' = None, reinitialiser_store: 'bool' = False) -> 'None'
SCHEMA_REPONSE: drave.reponse
GET / 200 text/html; charset=utf-8 1831 1831 nosniff no-store default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self' jsonkeys b'<!doctype html>\n<html lang="fr'
GET /app.js 200 application/javascript; charset=utf-8 4575 4575 nosniff no-store default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self' jsonkeys b'/* app.js \xe2\x80\x94 UI minimale : ap'
GET /style.css 200 text/css; charset=utf-8 762 762 nosniff no-store default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self' jsonkeys b':root { color-scheme: light da'
GET /api/v1/sante 200 application/json; charset=utf-8 533 533 nosniff no-store default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self' jsonkeys ['schema', 'version', 'commande', 'statut', 'resultat', 'rsn', 'refus', 'trace', 'cout']
GET /api/v1/version 200 application/json; charset=utf-8 245 245 nosniff no-store default-src 'self
… [3378 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la réinitialisation propre de la configuration globale

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interfaces import commandes as C\nC.configurer(socle_path='', sessions_path='', reinitialiser_store=True)\nprint('configurer reset ok')\nPY", "description": "Tester la réinitialisation de configurer", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrin … [4 caractères tronqués]`

  ```
configurer reset ok
  ```

### 🤖 Assistant

⏵ Création du fichier de tests de contrat HTTP A42

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_contrats.py", "content": "#!/usr/bin/env python3\n\"\"\"test_api_contrats.py — A42 : contrats HTTP exhaustifs de l'API locale Drave.\n\nTests de contrat sur un serveur éphémère (`127.0.0.1:0`) avec jeton … [26591 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_contrats.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de la suite de tests A42 et chronométrage

- **bash** `{"command": "/usr/bin/time -f '\\nTEMPS=%e s' python3 -m unittest tools.tests.interactions.test_api_contrats -v; rc=$?; echo \"EXIT=$rc\"; git status --short -- tools/tests/interactions/test_api_contrats.py tools/interfaces/serveur.py; exit $rc", "description": "Lancer les tests de contrat A42 avec  … [75 caractères tronqués]`

  ```
EXIT=0
?? tools/tests/interactions/test_api_contrats.py
[stderr]
test_01_get_routes_et_entetes (tools.tests.interactions.test_api_contrats.TestApiContrats.test_01_get_routes_et_entetes) ... ok
test_02_jeton_obligatoire_et_refus (tools.tests.interactions.test_api_contrats.TestApiContrats.test_02_jeton_obligatoire_et_refus) ... ok
test_03_serveur_sans_jeton (tools.tests.interactions.test_api_contrats.TestApiContrats.test_03_serveur_sans_jeton) ... ok
test_04_session_interaction_cycle_complet (tools.tests.interactions.test_api_contrats.TestApiContrats.test_04_session_interaction_cycle_complet) ... ok
test_05_session_executeur_cycle_complet (tools.tests.interactions.test_api_contrats.TestApiContrats.test_05_session_executeur_cycle_complet) ... ok
test_06_erreurs_de_chemin (tools.tests.interactions.test_api_contrats.TestApiContrats.test_06_erreurs_de_chemin) ... ok
test_07_corps_et_methodes_invalides (tools.tests.interactions.test_api_contrats.TestApiContrats.test_07_corps_et_methodes_invalides) ... ok
test_08_serialisation_et_absence_de_fuite (tools.tests.interactions.test_api_contrats.TestApiContrats.test_08_serialisation_et_absence_de_fuite) ... ok
test_09_arret_propre_sans_thread_bl
… [228 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur au parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A42 terminée — résultat autoporteur.\n\nFichier créé (seul fichier touché, non commité) : `tools/tests/interactions/test_api_contrats.py` (unittest stdlib, français, serveur éphémère `127.0.0.1:0`, jeton optionnel testé avec et … [2464 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Résumé final de la mission A42

- **Fichier créé** : `tools/tests/interactions/test_api_contrats.py` (seul fichier touché, non commité).
- **Couverture** : 9 tests, 17 couples méthode+chemin distincts, 44 requêtes/scénarios.
  - 7 routes GET avec statut + `Content-Type` + `Content-Length` exact + `nosniff` + `no-store` + CSP.
  - Jeton : 401 `JETON_MANQUANT`, 403 `JETON_REFUSE`, 200 avec jeton, serveur sans jeton.
  - Sessions interaction et exécuteur complètes (création, événement, exécution, annulation, audit, liste, suppression puis 422 `SESSION_INCONNUE`).
  - Erreurs de chemin 422/404, corps invalides 400, sérialisation UTF-8/`schema`/`statut`/refus nommés, absence de trace d'exception et de fuite du jeton.
  - Arrêt propre `shutdown` + `server_close` vérifié sans thread résiduel.
- **Sortie exacte** :

```
test_01_get_routes_et_entetes (tools.tests.interactions.test_api_contrats.TestApiContrats.test_01_get_routes_et_entetes) ... ok
test_02_jeton_obligatoire_et_refus (tools.tests.interactions.test_api_contrats.TestApiContrats.test_02_jeton_obligatoire_et_refus) ... ok
test_03_serveur_sans_jeton (tools.tests.interactions.test_api_contrats.TestApiContrats.test_03_serveur_sans_jeton) ... ok
test_04_session_interaction_cycle_complet (tools.tests.interactions.test_api_contrats.TestApiContrats.test_04_session_interaction_cycle_complet) ... ok
test_05_session_executeur_cycle_complet (tools.tests.interactions.test_api_contrats.TestApiContrats.test_05_session_executeur_cycle_complet) ... ok
test_06_erreurs_de_chemin (tools.tests.interactions.test_api_contrats.TestApiContrats.test_06_erreurs_de_chemin) ... ok
test_07_corps_et_methodes_invalides (tools.tests.interactions.test_api_contrats.TestApiContrats.test_07_corps_et_methodes_invalides) ... ok
test_08_serialisation_et_absence_de_fuite (tools.tests.interactions.test_api_contrats.TestApiContrats.test_08_serialisation_et_absence_de_fuite) ... ok
test_09_arret_propre_sans_thread_bloquant (tools.tests.interactions.test_api_contrats.TestApiContrats.test_09_arret_propre_sans_thread_bloquant) ... ok

----------------------------------------------------------------------
Ran 9 tests in 1.694s

OK
```

- **Temps** : 1,694 s (1,92 s process complet), sous la limite de 10 s.
- **Écarts éventuels** : aucun.
- **Commit** : aucun.

