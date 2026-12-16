# Session DSH — relecture

- identifiant : `1ee3e863-1d0f-42c7-b46e-a3af52a9863c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:07:35
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A116 : créer UNIQUEMENT `tools/tests/interactions/test_ui_exemples_http.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/vues/app.js`, `tools/interfaces/vues/index.html`, `tools/interfaces/serveur.py`, `tools/interfaces/mesure_i12.py`/`test_api_contrats.py` pour le style.

But : vérifier que les **9 requêtes d'exemple** embarquées dans `app.js` (boutons `exemple-format`, `exemple-action`, `exemple-morpion`, `exemple-maths`, `exemple-traduction`, `exemple-markdown`, `exemple-socle`, `exemple-promotion`, `exemple-session`) sont valides de bout en bout via l'API HTTP réelle, sans navigateur :
- définis dans le test les 9 requêtes `{"schema":"drave.commande","version":1,"commande":...,"params":...}` correspondant exactement à celles de `app.js` (vérifie qu'elles y figurent par extraction simple ou par correspondance de chaînes clés ; ne réécris pas app.js) ; ajoute un contrôle statique que chaque commande est présente dans `app.js` ;
- démarre un serveur éphémère `127.0.0.1:0` (sans jeton, socle/sessions temporaires via `C.configurer`/`creer_serveur(socle_path=..., sessions_path=...)`), envoie chaque requête en `POST /api/v1/commande` avec `Content-Type: application/json` ;
- vérifie que chaque réponse est un JSON valide avec `schema=="drave.reponse"` et un `statut` attendu : les exemples format/action/morpion/maths/markdown/socle/promotion/session rendent `ok` (ou pour `traduire` mode natif : `refus` nommé `TRADUCTION_NON_FIDELE` attendu — traite-le comme cas documenté, pas comme échec) ; aucun HTTP 500/400/422 inattendu ; aucune trace d'exception ; aucun `innerHTML`/URL externe dans l'UI (déjà A32, contrôle bref possible) ;
- vérifie que la réponse `sante`/`format.lire` contient bien les nouveaux formats (markdown/xml/csv) et que l'exemple session renvoie un `session_id` ; referme proprement le serveur et restaure `C.configurer`.
Contrôle négatif : une requête d'exemple altérée (commande inconnue ou format inexistant) rend un refus nommé HTTP 400/422, pas 200. Si un exemple de l'UI est invalide (ok attendu mais refus), ne modifie pas l'UI : donne bouton/requête/attendu/obtenu et laisse le test échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_ui_exemples_http -v`. Rends : nombre d'exemples testés, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers de référence (app.js, serveur.py, tests existants)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/tests/interactions/ 2>/dev/null || echo \"NO DIR\"", "description": "Check git status and test dir"}`

  ```
M docs/pilotage/en-cours.md
 M docs/pilotage/plan-interactions.md
 M docs/produit/interactions.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/rapport-i10-interfaces.md
 M tools/interfaces/serveur.py
?? tools/tests/interactions/test_integration_formats_cli.py
?? tools/tests/interactions/test_serveur_ameliorations.py
s/v7
__init__.py
__pycache__
test_actions.py
test_api_contrats.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_cli_persistance.py
test_concurrence.py
test_console_etendue.py
test_corpus_interactions.py
test_diagnostic.py
test_doc_exemples.py
test_drvm_erreurs.py
test_drvm_modeles.py
test_executeur.py
test_format_csv.py
test_formats.py
test_format_xml.py
test_fuzz_adversarial.py
test_fuzz_http.py
test_hotes_reseau.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_integration_bout_en_bout.py
test_integration_formats_cli.py
test_interaction.py
test_interfaces.py
test_invariants_registres.py
test_machine_interaction.py
test_modules.py
test_natif_multisurface.py
test_perf.py
test_promotion.py
test_proprietes_core.py
tes
… [267 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/vues/app.js"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/vues/index.html"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/vues/app.js</path>
<type>file</type>
<content>
1: /* app.js — UI minimale : appelle l'API, affiche avec textContent, zéro logique métier. */
2: "use strict";
3: 
4: async function envoyer(requete) {
5:   const reponse = document.getElementById("reponse");
6:   const rsn = document.getElementById("rsn");
7:   const trace = document.getElementById("trace");
8:   const statut = document.getElementById("statut");
9:   reponse.textContent = "…";
10:   if (statut) statut.textContent = "en cours…";
11:   rsn.textContent = "";
12:   trace.textContent = "";
13:   try {
14:     const r = await fetch("/api/v1/commande", {
15:       method: "POST",
16:       headers: (() => {
17:         const h = {"Content-Type": "application/json"};
18:         const j = document.getElementById("jeton");
19:         if (j && j.value) h["Authorization"] = "Bearer " + j.value;
20:         return h;
21:       })(),
22:       body: JSON.stringify(requete),
23:     });
24:     const data = await r.json();
25:     if (statut) {
26:       const refus = data.refus && data.refus.code ? " · " + data.refus.code : "";
27:       statut.textContent = "
… [3941 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/vues/index.html</path>
<type>file</type>
<content>
1: <!doctype html>
2: <html lang="fr">
3: <head>
4: <meta charset="utf-8">
5: <meta name="viewport" content="width=device-width, initial-scale=1">
6: <title>Drave — interfaces du programme I</title>
7: <link rel="stylesheet" href="/style.css">
8: <script src="/app.js" defer></script>
9: </head>
10: <body>
11: <h1>Drave — interfaces du programme I</h1>
12: <p>Console de commandes : <code>format</code>, <code>action</code>, <code>module</code>,
13: <code>interaction</code> (même routeur que la console et l'API).</p>
14: <section>
15: <label for="requete">Requête JSON (<code>drave.commande</code>)</label>
16: <textarea id="requete" rows="8" spellcheck="false">{
17:  "schema": "drave.commande",
18:  "version": 1,
19:  "commande": "sante",
20:  "params": {}
21: }</textarea>
22: <button id="envoyer" type="button">Envoyer</button>
23: <button id="exemple-format" type="button">Exemple format</button>
24: <button id="exemple-action" type="button">Exemple action</button>
25: <button id="exemple-morpion" type="button">Exemple morpion</button>
26: <button id="exemple-maths"
… [959 caractères tronqués]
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
… [24049 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_contrats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_contrats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_api_contrats.py — A42 : contrats HTTP exhaustifs de l'API locale Drave.
3: 
4: Tests de contrat sur un serveur éphémère (`127.0.0.1:0`) avec jeton optionnel et
5: socle/sessions temporaires : routes GET et en-têtes de sécurité, cycle complet des
6: sessions interaction et exécuteur, erreurs de chemin, méthodes et corps invalides,
7: sérialisation JSON (UTF-8, `schema`/`statut`, refus nommés, aucune trace d'exception,
8: aucune fuite du jeton) et arrêt propre sans thread bloquant. Déterministe, sans
9: réseau externe, sous quelques secondes.
10: 
11: Usage : `python3 -m unittest tools.tests.interactions.test_api_contrats -v`
12: """
13: from __future__ import annotations
14: 
15: import http.client
16: import json
17: import pathlib
18: import sys
19: import tempfile
20: import threading
21: import time
22: import unittest
23: 
24: RACINE = pathlib.Path(__file__).resolve().parents[3]
25: if str(RACINE) not in sys.path:
26:     sys.path.insert(0, str(RACINE))
27: 
28: from tools.interactions import actions as A  # 
… [26952 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_ui_exemples.py — A32 : exemples UI, jeton non conservé, aucun externe, en-têtes sains."""
3: from __future__ import annotations
4: 
5: import http.client
6: import json
7: import pathlib
8: import re
9: import sys
10: import threading
11: import time
12: import unittest
13: 
14: RACINE = pathlib.Path(__file__).resolve().parents[3]
15: if str(RACINE) not in sys.path:
16:     sys.path.insert(0, str(RACINE))
17: 
18: from tools.interfaces import serveur as S  # noqa: E402
19: 
20: 
21: class TestUiExemples(unittest.TestCase):
22:     def setUp(self):
23:         self.vues = RACINE / "tools/interfaces/vues"
24:         self.html = (self.vues / "index.html").read_text(encoding="utf-8")
25:         self.js = (self.vues / "app.js").read_text(encoding="utf-8")
26:         self.css = (self.vues / "style.css").read_text(encoding="utf-8")
27: 
28:     def test_boutons_et_exemples(self):
29:         ids_html = set(re.findall(r'id="([^"]+)"', self.html))
30:         for bid in ("exemple-format", "exemple-action", "exemple-morp
… [2977 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interfaces/ && sed -n '1,220p' tools/interfaces/commandes.py", "description": "Inspect interfaces and commandes module"}`

  ```
audit_securite.py
catalogue.py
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
#!/usr/bin/env python3
"""commandes.py — I10 : le routeur unique de commandes du programme I.

Une requête JSON `{schema:"drave.commande", version:1, commande, params, trace}` est validée,
routée vers un noyau (I01, I02, I03, I05, I11) et transformée en **réponse canonique**
`schema:"drave.reponse"` : `statut` (`ok`, `refus`, `indisponible`, `erreur`), `resultat`, `rsn`,
`refus`, `trace`, `cout`. La console et l'API HTTP appellent **cette** fonction ; aucune logique
métier ne vit dans les adaptateurs. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.commandes --porte
  python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import threading
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve()
… [7264 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '220,520p' tools/interfaces/commandes.py && echo '--- mesures i12 ---' && sed -n '1,120p' tools/interfaces/mesure_i12.py", "description": "Read rest of commandes and mesure_i12 style"}`

  ```
_params(p, optionnels=("dictionnaire",))
    s = _socle()
    return s.versionner(p.get("dictionnaire")) if p.get("dictionnaire") is not None else s.versionner()


def _cmd_socle_candidats(p: dict) -> dict:
    _params(p, requis=("textes",))
    if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
        raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
    with _VERROU_SOCLE:
        s = _socle()
        for t in p["textes"]:
            r = s.enregistrer(t)
            if not r["ok"]:
                return r
        return s.candidats()


def _cmd_promotion_detecter(p: dict) -> dict:
    _params(p, requis=("textes",), optionnels=("min_contenus",))
    if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
        raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
    with _VERROU_SOCLE:
        s = _socle()
        for t in p["textes"]:
            r = s.enregistrer(t)
            if not r["ok"]:
                return r
        return PRO.detecter_candidats(s, min_contenus=p.get("min_contenus", 2))


def _cmd_promotion_promouvoir(p: dict) -> dict:
    _params(p, r
… [16119 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def formats_ids\\|def lire\\|FORMATS\" tools/interactions/formats.py | head -30 && echo '--- tr ---' && grep -n \"TRADUCTION_NON_FIDELE\\|def traduire\" tools/cas_usage/traduction.py && sed -n '1,140p' tools/cas_usage/tradu … [219 caractères tronqués]`

  ```
37:FORMATS_PATH = pathlib.Path(__file__).resolve().with_name("formats.json")
76:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
121:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
221:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
261:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
284:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
331:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
430:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
502:        data = json.loads(FORMATS_PATH.read_text(encoding="utf-8"))
527:def formats_ids() -> list[str]:
566:def lire(surface: str, format_id: str | None = None, niveau: int = 4,
--- tr ---
7:  **refus nommé** `TRADUCTION_NON_FIDELE` (jamais une sortie fausse) ;
63:def traduire(texte: Any, de: Any, vers: Any, mode: str = "auto",
87:            return _refus("traduire", mode, "TRADUCTION_NON_FIDELE",
#!/usr/bin/env python3
"""traduction.py — I11 : le contrat `BlocTraduction
… [7120 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, tempfile\nfrom tools.interfaces import commandes as C\ntemp = tempfile.TemporaryDirectory()\nC.configurer(socle_path=temp.name+\"/socle.jsonl\", sessions_path=temp.name+\"/sessions.json\", reinitialiser … [2812 caractères tronqués]`

  ```
exemple-format 200 ok None
   resultat keys: ['schema', 'version', 'operation', 'ok', 'format', 'surface', 'corps', 'annotation', 'empreinte', 'candidats', 'refus', 'trace', 'cout']
exemple-action 200 ok None
exemple-morpion 200 ok None
exemple-maths 200 ok None
exemple-traduction 422 refus {'code': 'TRADUCTION_NON_FIDELE', 'message': 'le décodeur natif RSN est sous le plancher chrF 39,6 : refus honnête'}
   refus: {'code': 'TRADUCTION_NON_FIDELE', 'message': 'le décodeur natif RSN est sous le plancher chrF 39,6 : refus honnête'}
exemple-markdown 200 ok None
   resultat keys: ['schema', 'version', 'operation', 'ok', 'format', 'surface', 'corps', 'annotation', 'empreinte', 'candidats', 'refus', 'trace', 'cout']
exemple-socle 200 ok None
exemple-promotion 200 ok None
exemple-session 200 ok None
   resultat keys: ['schema', 'version', 'operation', 'ok', 'refus', 'trace', 'cout', 'session_id', 'genre', 'permissions', 'ttl_s']
formats: ['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
markdown True
xml True
csv True
mauvais format: 422 refus {'code': 'FORMAT_INCONNU', 'message': "format inconnu : 'inconnu'"}
mauvaise cmd: 400 refus {'code': 'COMMANDE_INCONNUE', 'message': 
… [33 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du test A116 des 9 exemples UI via API HTTP

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py", "content": "#!/usr/bin/env python3\n\"\"\"test_ui_exemples_http.py — A116 : les 9 exemples embarqués dans l'UI via l'API HTTP.\n\nLes requêtes d'exemple définies dans `tools/interfaces/ … [17314 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py", "old_string": "                        f\"bouton={bouton!r} : attendu HTTP 200 pour statut 'ok', \"\n                        f\"obtenu {statut_http}\")\n                    self.click_o … [210 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du test unittest demandé et chronométrage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && start=$(date +%s.%N); python3 -m unittest tools.tests.interactions.test_ui_exemples_http -v; rc=$?; end=$(date +%s.%N); echo \"EXIT=$rc\"; python3 -c \"print(f'TEMPS={float($end)-float($start):.3f}s')\"; exit $rc", "description": "Ru … [39 caractères tronqués]`

  ```
EXIT=1
TEMPS=0.845s
[stderr]
test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) ... 
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) (bouton='exemple-format') ... FAIL
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) (bouton='exemple-action') ... FAIL
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) (bouton='exemple-morpion') ... FAIL
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) (bouton='exemple-maths') ... FAIL
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) (bouton='exemple-traduction') ... FAIL
  test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http
… [12190 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py", "old_string": "                    r'commande\\s*:\\s*' + re.escape(json.dumps(requete[\"commande\"]))\n                    + r'\\b',", "new_string": "                    r'commande\\s* … [95 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_ui_exemples_http.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance du test après correction de la regex de correspondance app.js

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && start=$(date +%s.%N); python3 -m unittest tools.tests.interactions.test_ui_exemples_http -v; rc=$?; end=$(date +%s.%N); echo \"EXIT=$rc\"; python3 -c \"print(f'TEMPS={float($end)-float($start):.3f}s')\"; exit $rc", "description": "Re … [41 caractères tronqués]`

  ```
EXIT=0
TEMPS=0.833s
[stderr]
test_01_exemples_correspondent_a_app_js (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_01_exemples_correspondent_a_app_js) ... ok
test_02_ui_sans_innerhtml_ni_url_externe (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_02_ui_sans_innerhtml_ni_url_externe) ... ok
test_03_les_neuf_exemples_via_http (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_03_les_neuf_exemples_via_http) ... ok
test_04_sante_et_format_lire_nouveaux_formats (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_04_sante_et_format_lire_nouveaux_formats) ... ok
test_05_controle_negatif_refus_nommes (tools.tests.interactions.test_ui_exemples_http.TestUiExemplesHttp.test_05_controle_negatif_refus_nommes) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.605s

OK
  ```

### 🤖 Assistant

⏵ Vérification de l’état git et absence de modification hors du fichier attendu

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git diff --stat && ls -l tools/tests/interactions/test_ui_exemples_http.py", "description": "Confirm only new test file was created"}`

  ```
MM docs/pilotage/en-cours.md
MM docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/6024af30-8450-46b8-861f-924674e43124/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c6596fe8-9499-42bb-b003-c50668795c0a/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
MM journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/rapport-i10-interfaces.md
M  reports/rapport-i12-adaptateurs.md
M  tools/interfaces/serveur.py
A  tools/tests/interactions/test_concurrence_sessions.py
A  tools/tests/interactions/test_integration_formats_cli.py
A  tools/tests/interactions/test_serveur_ameliorations.py
?? journal/sessions/1ee3e863-1d0f-42c7-b46e-a3af52a9863c/
?? journal/sessions/6024af30-8450-46b8-861f-924674e43124/digest.md
?? journal/sessions/c6596fe8-9499-42bb-b003-c50668795c0a/digest.md
?? journal/sessions/cc104d78-594c-4c62-adb1-369b18435551/
?? journal/sessions/e3e4d00f-3136-4c4e-be42-034d3709b4d1/di
… [958 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && stat -c '%a %n' tools/tests/interactions/test_ui_exemples.py tools/tests/interactions/test_api_contrats.py tools/tests/interactions/test_ui_exemples_http.py", "description": "Compare test file permissions"}`

  ```
644 tools/tests/interactions/test_ui_exemples.py
600 tools/tests/interactions/test_api_contrats.py
600 tools/tests/interactions/test_ui_exemples_http.py
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur à l’agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A116 terminé — fichier créé UNIQUEMENT : tools/tests/interactions/test_ui_exemples_http.py (aucun autre fichier modifié par moi, aucun commit).\n\nContenu : unittest stdlib, français, déterministe, serveur éphémère 127.0.0.1:0 sans jet … [2150 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Mission A116 terminée.

- **Fichier créé uniquement** : `tools/tests/interactions/test_ui_exemples_http.py` (aucun autre fichier modifié, aucun commit).
- **9 exemples testés** via `POST /api/v1/commande` sur serveur éphémère `127.0.0.1:0` sans jeton, avec socle/sessions temporaires :
  - 8 exemples → HTTP 200, `schema="drave.reponse"`, `statut="ok"` ;
  - `exemple-traduction` (mode natif) → cas documenté HTTP 422, `statut="refus"`, code `TRADUCTION_NON_FIDELE`.
- **Contrôles complémentaires** : correspondance statique exacte avec `app.js`, absence d’`innerHTML`/URL externe, formats `markdown`/`xml`/`csv` présents dans `sante`, `format.lire` markdown `ok`, `session_id` présent, contrôle négatif commande inconnue → HTTP 400 `COMMANDE_INCONNUE` et format inexistant → HTTP 422 `FORMAT_INCONNU`, arrêt propre du serveur et restauration de `C.configurer`.
- **Sortie exacte** (`python3 -m unittest tools.tests.interactions.test_ui_exemples_http -v`) : `Ran 5 tests in 0.605s` — `OK`.
- **Temps total mesuré** : 0.833 s (<10 s).
- **Écarts** : aucun.

