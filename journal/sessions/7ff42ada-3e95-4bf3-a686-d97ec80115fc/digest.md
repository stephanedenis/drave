# Session DSH — relecture

- identifiant : `7ff42ada-3e95-4bf3-a686-d97ec80115fc`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:18:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A31 : créer UNIQUEMENT `tools/tests/interactions/test_invariants_registres.py` (unittest stdlib, français, rapide <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (formats.py/formats.json, modules.py/modules.json, actions.py/capacites.json, commandes.py, validation.py, schemas).

Vérifie les invariants inter-registres (contrôles de cohérence, pas de modification du produit) :
1) chaque format de `formats_ids()` a un module `format.<id>` dans `modules.json` / `M.ids()`, un domaine `presentation.<id>` avec le format, et son module route (`M.route({"format": id})`) ;
2) chaque capacité de `A.capacites_ids()` (ou API équivalente) a un module `action.<domaine>` dont le domaine contient l'action, et `M.route({"action": action_id})` route ;
3) réciproquement, chaque module `format.*`/`action.*` référence un format/une action existant(e) ;
4) tous les identifiants de `C.COMMANDES` ont un handler callable, noms uniques, et chaque commande apparaît dans `C.COMMANDES` ; les schémas référencés dans `modules.json`/`formats.json` existent dans `charger_schemas()` (ou sont des schémas connus de tools/schemas) ;
5) les modules ont des manifestes valides (`M.manifeste(id)["ok"]`, clés fermées, `regime` dans M.REGIMES, `domaine` avec id/formats/actions) ;
6) les 4 formats on tous `capacites` true dans formats.json ; `F.formats_ids()` non vide et sans doublon ; les actions/capacités déclarées cohérentes.
Ajoute des contrôles négatifs (module inconnu refusé, clé de manifeste inconnue refusée, format/action inconnus refusés). Si une incohérence réelle existe, ne modifie pas le produit : liste-la précisément (fichier, clé, attendu/obtenu) et laisse le test échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_invariants_registres -v`. Rends : invariants vérifiés, sortie exacte, temps, incohérences éventuelles, fichier créé. Ne commit pas.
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

⏵ Exploration des registres et modules du dépôt pour préparer le test.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/tests/interactions/ 2>/dev/null | head -50", "description": "Check git status, branch, test dir"}`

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

- **glob** `{"pattern": "tools/**/formats.*"}`

  ```
tools/interactions/formats.json
tools/interactions/formats.py
tools/interactions/__pycache__/formats.cpython-313.pyc
  ```

- **glob** `{"pattern": "tools/**/modules.*"}`

  ```
tools/interactions/modules.json
tools/interactions/modules.py
tools/interactions/__pycache__/modules.cpython-313.pyc
  ```

- **glob** `{"pattern": "tools/**/actions.*"}`

  ```
tools/interactions/actions.py
tools/interactions/__pycache__/actions.cpython-313.pyc
  ```

- **glob** `{"pattern": "tools/**/capacites.*"}`

  ```
tools/interactions/capacites.json
  ```

- **glob** `{"pattern": "tools/**/commandes.*"}`

  ```
tools/interfaces/commandes.py
tools/interfaces/__pycache__/commandes.cpython-313.pyc
  ```

- **glob** `{"pattern": "tools/**/validation.*"}`

  ```
tools/interactions/validation.py
tools/interactions/__pycache__/validation.cpython-313.pyc
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/capacites.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/validation.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """formats.py — I01 : le contrat `BlocFormat`, le registre et quatre formats pilotes.
3: 
4: Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
5: relit ; le format vit dans l'**annotation**, jamais dans le corps. Quatre formats pilotes :
6: `console-texte`, `html`, `json-rsn`, `markdown`. Le contrat est dans
7: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
8: fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).
9: 
10: Usage :
11:   python3 -m tools.interactions.formats --porte
12:   python3 -m tools.interactions.formats --mesure reports/i01-formats.json
13:   python3 -m tools.interactions.formats --demo
14: """
15: from __future__ import annotations
16: 
17: import argparse
18: import html as _html
19: import json
20: import pathlib
21: import sys
22: from html.parser import HTMLParser
23: from typing import Any
24: 
25: RACINE = pathlib.Path(__file__).resolve().parents[2]
26: if str(RACINE) not in sys.path:
27:     sys.path.
… [30673 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.formats",
3:  "version": 1,
4:  "formats": [
5:   {
6:    "id": "console-texte",
7:    "version": 1,
8:    "description": "Une ligne par unité : TITRE:, PARAGRAPHE:, ITEM: ; échappement \\\\, \\n, \\r.",
9:    "capacites": {
10:     "lire": true,
11:     "rendre": true,
12:     "detecte": true,
13:     "miroir": true
14:    },
15:    "refus": [
16:     "FORMAT_INCONNU",
17:     "FORMAT_ILLISIBLE",
18:     "CORPS_INVALIDE"
19:    ]
20:   },
21:   {
22:    "id": "html",
23:    "version": 1,
24:    "description": "HTML fermé : h1 pour le titre, p pour les paragraphes, ul/li pour la liste, balises inconnues refusées.",
25:    "capacites": {
26:     "lire": true,
27:     "rendre": true,
28:     "detecte": true,
29:     "miroir": true
30:    },
31:    "refus": [
32:     "FORMAT_INCONNU",
33:     "FORMAT_ILLISIBLE",
34:     "CORPS_INVALIDE"
35:    ]
36:   },
37:   {
38:    "id": "json-rsn",
39:    "version": 1,
40:    "description": "Le corps neutre en JSON canonique (clés triées, séparateurs compacts, aucun flottant).",
41:    "capacites": {
4
… [696 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """modules.py — I05 : manifeste de module, domaine de validité `D` et routage.
3: 
4: Chaque module (format, action, exécuteur, encodeur) déclare un **manifeste fermé** : ports,
5: schémas, régime (`neuronal`, `flou`, `noyau`), permissions, coût, domaine de validité `D`,
6: refus, dépendances. Le routeur choisit par format, action, domaine et régime ; un module
7: inconnu, une clé inconnue ou un module hors de son domaine `D` est **refusé**. Deux modules de
8: même signature et de même contrat (ports + schémas) sont **substituables**.
9: Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
10: § 2, 3.4 ; fiche [`I05-modules.md`](../../docs/pilotage/backlog/I05-modules.md).
11: 
12: Usage :
13:   python3 -m tools.interactions.modules --porte
14:   python3 -m tools.interactions.modules --mesure reports/i05-modules.json
15:   python3 -m tools.interactions.modules --demo
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import json
21: import pathlib
22: import sys
23: from
… [17906 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.modules",
3:  "version": 1,
4:  "modules": [
5:   {
6:    "id": "format.console-texte",
7:    "version": 1,
8:    "ports": {
9:     "entree": [
10:      "surface"
11:     ],
12:     "sortie": [
13:      "rsn"
14:     ]
15:    },
16:    "schemas": [
17:     "drave.format"
18:    ],
19:    "regime": "noyau",
20:    "permissions": [],
21:    "cout": {
22:     "unite": "octets",
23:     "modele": "lineaire"
24:    },
25:    "domaine": {
26:     "id": "presentation.console-texte",
27:     "formats": [
28:      "console-texte"
29:     ],
30:     "actions": []
31:    },
32:    "refus": [
33:     "FORMAT_INCONNU",
34:     "FORMAT_ILLISIBLE",
35:     "CORPS_INVALIDE"
36:    ],
37:    "dependances": []
38:   },
39:   {
40:    "id": "format.html",
41:    "version": 1,
42:    "ports": {
43:     "entree": [
44:      "surface"
45:     ],
46:     "sortie": [
47:      "rsn"
48:     ]
49:    },
50:    "schemas": [
51:     "drave.format"
52:    ],
53:    "regime": "noyau",
54:    "permissions": [],
55:    "cout": {
56:     "unite": "octets",
57:     "mode
… [4050 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """actions.py — I02 : `RSN-action`, registre de capacités et codecs d'action.
3: 
4: Une action est une **opération typée** : un corps `{domaine, nature, verbe, cible, parametres}`
5: (sans flottant), plus l'enveloppe de sa **capacité** (préconditions, effets, permissions,
6: confirmation, idempotence, annulation, statut, trace). Trois surfaces pilotes : commande
7: console, requête HTTP, événement UI. Le contrat est dans
8: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.2 et la
9: fiche [`I02-actions.md`](../../docs/pilotage/backlog/I02-actions.md).
10: 
11: Usage :
12:   python3 -m tools.interactions.actions --porte
13:   python3 -m tools.interactions.actions --mesure reports/i02-actions.json
14:   python3 -m tools.interactions.actions --demo
15: """
16: from __future__ import annotations
17: 
18: import argparse
19: import json
20: import pathlib
21: import re
22: import shlex
23: import sys
24: import unicodedata
25: from typing import Any
26: 
27: RACINE = pathlib.Path(__file__).resolve().p
… [24238 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/capacites.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.capacites",
3:  "version": 1,
4:  "capacites": [
5:   {
6:    "id": "morpion.jouer",
7:    "domaine": "morpion",
8:    "verbe": "jouer",
9:    "synonymes": ["placer", "coup", "play", "joue"],
10:    "cible": "^case:[0-8]$",
11:    "parametres": {},
12:    "preconditions": [
13:     {"code": "partie_en_cours", "description": "la partie n'est pas terminée"},
14:     {"code": "case_vide", "description": "la case cible est vide"}
15:    ],
16:    "effets": [
17:     {"code": "pose_symbole", "verifiable": true}
18:    ],
19:    "permissions": ["partie.jouer"],
20:    "confirmation": false,
21:    "idempotente": false,
22:    "annulable": true
23:   },
24:   {
25:    "id": "maths.calculer",
26:    "domaine": "maths",
27:    "verbe": "calculer",
28:    "synonymes": ["evaluer", "compute", "calc"],
29:    "cible": "^formule:.+$",
30:    "parametres": {},
31:    "preconditions": [
32:     {"code": "formule_valide", "description": "la formule est dans le sous-ensemble LaTeX lu"}
33:    ],
34:    "effets": [
35:     {"code": "resultat_calcule", "v
… [1113 caractères tronqués]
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


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/validation.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """validation.py — A15 : mini-validateur JSON Schema (stdlib) des enveloppes du programme I.
3: 
4: Valide un sous-ensemble volontairement borné de JSON Schema 2020-12 : type, const, enum,
5: required, properties, additionalProperties, items, pattern, minimum, maximum, oneOf. Aucune
6: dépendance externe. Sert à vérifier que les enveloppes réelles respectent les schémas
7: `tools/schemas/drave-*-v1.json` et que les schémas sont bien formés.
8: """
9: from __future__ import annotations
10: 
11: import json
12: import pathlib
13: import re
14: from typing import Any
15: 
16: RACINE = pathlib.Path(__file__).resolve().parents[2]
17: SCHEMAS_DIR = RACINE / "tools/schemas"
18: TYPES = {"object": dict, "array": list, "string": str, "boolean": bool,
19:          "integer": int, "number": (int, float), "null": type(None)}
20: 
21: 
22: def charger_schemas(dossier: pathlib.Path | str | None = None) -> dict[str, dict]:
23:     """Charge tous les `drave-*-v1.json` ; clé = `properties.schema.const` (ou stem)."""
24:     base = pathlib.Path(dossie
… [4662 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/schemas/ && echo '---' && head -40 tools/tests/interactions/test_proprietes_formats.py && echo '---' && cat tools/tests/interactions/__init__.py", "description": "List schemas and inspect existing test style"}`

  ```
drave-action-v1.json
drave-annotation-v1.json
drave-annotation-v2.json
drave-capacites-v1.json
drave-execution-v1.json
drave-formats-v1.json
drave-format-v1.json
drave-interaction-v1.json
drave-modules-v1.json
drave-module-v1.json
drave-objet-v1.json
drave-promotion-v1.json
drave-reponse-v1.json
drave-requete-v1.json
drave-session-v1.json
drave-socle-v1.json
---
#!/usr/bin/env python3
"""test_proprietes_formats.py — tests de propriétés des quatre formats (I01).

Génère un corpus déterministe de 80 documents neutres variés avec
`random.Random(20261216)`, puis vérifie pour chacun des quatre formats
(`console-texte`, `html`, `json-rsn`, `markdown`) les propriétés du contrat
`drave.format` : rendu, relecture exacte, empreinte, miroir, annotation,
corps neutre (sans clé de format ni flottant), détection et refus nommés.

Contrôles négatifs : corps avec flottant (`CORPS_FLOTTANT`), surface
corrompue ou format inconnu (`FORMAT_ILLISIBLE` / `FORMAT_INCONNU`), surface
non textuelle (`FORMAT_ILLISIBLE`), `lire("")` refusé.
"""
from __future__ import annotations

import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in
… [624 caractères tronqués]
  ```

- **grep** `{"pattern": "COMMANDES", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools"}`

  ```
Found 23 matches

tools/preparer_colab.sh
Line 33: cat <<COMMANDES
Line 41: COMMANDES

tools/session_report.py
Line 179:             # seules les erreurs de COMMANDES comptent : une redirection web qui

tools/interfaces/mesure_perf.py
Line 48: NOMS_COMMANDES = (
Line 371:     for nom in NOMS_COMMANDES:

tools/interfaces/mesure_i10b.py
Line 197:         "commandes_totales": len(C.COMMANDES),

tools/interfaces/commandes.py
Line 311: COMMANDES: dict[str, Callable[[dict], dict]] = {
Line 385:         if commande not in COMMANDES:
Line 390:         inner = COMMANDES[commande](params)
Line 461:     print(f"  ✅ porte commandes verte : {len(COMMANDES)} commandes, enveloppe et codes")

tools/interactions/diagnostic.py
Line 53:         _controle(controles, "commandes_routeur", len(C.COMMANDES) >= 30
Line 54:                   and all(callable(f) for f in C.COMMANDES.values()),
Line 55:                   f"{len(C.COMMANDES)} commandes")

tools/banc_cli_robuste.py
Line 34: COMMANDES = ("analyser", "evaluer", "rejouer", "restituer")
Line 124:     for commande in COMMANDES:

tools/tests/interactions/test_schemas_commandes.py
Line 96:         self.assertEqual(len(C.COMMANDES), 34)
Line 205:      
… [506 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"drave.format\\|drave.action\\|commande\" tools/schemas/ | head -60", "description": "Inspect schema names and command references"}`

  ```
tools/schemas/drave-format-v1.json:4: "title": "drave.format v1",
tools/schemas/drave-format-v1.json:10:  "schema": {"const": "drave.format"},
tools/schemas/drave-formats-v1.json:4: "title": "drave.formats v1",
tools/schemas/drave-formats-v1.json:10:  "schema": {"const": "drave.formats"},
tools/schemas/drave-action-v1.json:4: "title": "drave.action v1",
tools/schemas/drave-action-v1.json:10:  "schema": {"const": "drave.action"},
tools/schemas/drave-requete-v1.json:4: "title": "drave.commande v1",
tools/schemas/drave-requete-v1.json:5: "description": "Une requête de commande : schéma et version, nom de commande, paramètres typés. Le routeur unique la transforme en réponse drave.reponse.",
tools/schemas/drave-requete-v1.json:7: "required": ["commande"],
tools/schemas/drave-requete-v1.json:10:  "schema": {"const": "drave.commande"},
tools/schemas/drave-requete-v1.json:12:  "commande": {"type": "string"},
tools/schemas/drave-reponse-v1.json:5: "description": "La réponse canonique du routeur de commandes : statut (ok, refus, indisponible, erreur), résultat, RSN extraite, refus nommé, trace et coût. Identique en console et en API.",
tools/schemas/drave-reponse-v1.json:7: "required": ["sc
… [158 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interfaces/ && sed -n '1,80p' tools/interfaces/console.py 2>/dev/null; echo '---API---'; sed -n '1,80p' tools/interfaces/api.py 2>/dev/null; echo '---TEST SCHEMAS EXTRAIT---'; sed -n '180,225p' tools/tests/interactions/test_ … [85 caractères tronqués]`

  ```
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
#!/usr/bin/env python3
"""console.py — I10 : l'adaptateur console (sous-commandes + REPL `shell`).

La console construit une requête `drave.commande`, l'envoie au **même routeur** que l'API
(`commandes.executer`) et affiche la réponse. Codes de sortie : 0 succès, 3 refus métier,
4 dépendance absente, 5 usage, 1 autre erreur. `--json` sort la réponse canonique (y compris
un refus, pour la parité avec l'API) ; en mode humain, un refus va sur `stderr`.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.console --json sante
  python3 -m tools.interfaces.console --json format lire '<h1>T</h1>'
  python3 -m tools.interfaces.console shell
  python3 -m tools.interfaces.console serve --port 8765
"""
from __future__ import annotations

import argparse
import json
import shlex
import sys
from typing import Any

from tools.interfaces import commandes as C


class ParserUsage(argparse.ArgumentParser):
    """A
… [4754 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"COMMANDES\\|commandes\" tools/interfaces/*.py | head -80", "description": "Find declared command lists in interfaces"}`

  ```
tools/interfaces/commandes.py:2:"""commandes.py — I10 : le routeur unique de commandes du programme I.
tools/interfaces/commandes.py:13:  python3 -m tools.interfaces.commandes --porte
tools/interfaces/commandes.py:14:  python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
tools/interfaces/commandes.py:92:# --------------------------------------------------------------------------- les commandes
tools/interfaces/commandes.py:311:COMMANDES: dict[str, Callable[[dict], dict]] = {
tools/interfaces/commandes.py:385:        if commande not in COMMANDES:
tools/interfaces/commandes.py:390:        inner = COMMANDES[commande](params)
tools/interfaces/commandes.py:461:    print(f"  ✅ porte commandes verte : {len(COMMANDES)} commandes, enveloppe et codes")
tools/interfaces/console.py:2:"""console.py — I10 : l'adaptateur console (sous-commandes + REPL `shell`).
tools/interfaces/console.py:5:(`commandes.executer`) et affiche la réponse. Codes de sortie : 0 succès, 3 refus métier,
tools/interfaces/console.py:25:from tools.interfaces import commandes as C
tools/interfaces/console.py:514:            print("commandes : sante, version, capacites, format lire|rendre|miroir|
… [2886 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"drave\\.module\\|drave\\.formats\\|drave\\.capacites\\|drave\\.format\\b\\|drave\\.action\\b\" tools/schemas/*.json | head -40", "description": "Search schema names in schemas"}`

  ```
tools/schemas/drave-action-v1.json:4: "title": "drave.action v1",
tools/schemas/drave-action-v1.json:10:  "schema": {"const": "drave.action"},
tools/schemas/drave-capacites-v1.json:4: "title": "drave.capacites v1",
tools/schemas/drave-capacites-v1.json:10:  "schema": {"const": "drave.capacites"},
tools/schemas/drave-formats-v1.json:4: "title": "drave.formats v1",
tools/schemas/drave-formats-v1.json:10:  "schema": {"const": "drave.formats"},
tools/schemas/drave-format-v1.json:4: "title": "drave.format v1",
tools/schemas/drave-format-v1.json:10:  "schema": {"const": "drave.format"},
tools/schemas/drave-modules-v1.json:4: "title": "drave.modules v1",
tools/schemas/drave-modules-v1.json:10:  "schema": {"const": "drave.modules"},
tools/schemas/drave-module-v1.json:4: "title": "drave.module v1",
tools/schemas/drave-module-v1.json:10:  "schema": {"const": "drave.module"},
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '45,65p' tools/interfaces/mesure_perf.py && echo '--- console cmd construction ---' && grep -n \"_requete(\\|commande\\b\\|sous\\.add_parser\" tools/interfaces/console.py | head -80", "description": "Inspect expected command n … [26 caractères tronqués]`

  ```
HTTP_GET_SANTE = 30
HTTP_POST_COMMANDE = 20
SEUIL_P95_MS = 5000.0
NOMS_COMMANDES = (
    "sante",
    "format.lire",
    "action.interpreter",
    "maths.calculer",
    "socle.enregistrer",
    "promotion.detecter",
    "session.creer",
)
HTML_SIMPLE = "<html><body><h1>Titre</h1><p>Le chat dort.</p></body></html>"
LIMITES = [
    "pas de test de charge longue : rafales courtes (50 appels routeur, 30 GET et 20 POST HTTP)",
    "pas de réseau : serveur éphémère sur 127.0.0.1 uniquement (boucle locale)",
    "machine partagée : latences indicatives, non comparables entre machines",
    "pas de GPU : mesures CPU seul",
    "pas de cache chaud/froid séparé : même processus et même état mémoire après échauffement",
]
CONTROLE_NEGATIF_ETABLIT = (
--- console cmd construction ---
4:La console construit une requête `drave.commande`, l'envoie au **même routeur** que l'API
37:def _requete(commande: str, params: dict) -> dict:
38:    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}
67:    sous = ap.add_subparsers(dest="commande", required=False)
71:        sous.add_parser(nom, help=aide, parents=[commun])
73:    fmt = sous.add_parser("format", help="lir
… [3971 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import formats as F, modules as M, actions as A\nfrom tools.interfaces import commandes as C\nfrom tools.interactions.validation import charger_schemas\nprint('formats', F.formats_ids())\npri … [459 caractères tronqués]`

  ```
formats ['console-texte', 'html', 'json-rsn', 'markdown']
caps ['morpion.jouer', 'maths.calculer', 'traduction.traduire']
modules ['format.console-texte', 'format.html', 'format.json-rsn', 'format.markdown', 'action.morpion', 'action.maths', 'action.traduction']
schemas charge ['drave.action', 'drave.annotation', 'drave.capacites', 'drave.commande', 'drave.execution', 'drave.format', 'drave.formats', 'drave.interaction', 'drave.module', 'drave.modules', 'drave.objet', 'drave.promotion', 'drave.reponse', 'drave.session', 'drave.socle']
n commandes 34
route fmt console-texte True format.console-texte
route fmt html True format.html
route fmt json-rsn True format.json-rsn
route fmt markdown True format.markdown
route act morpion.jouer True action.morpion
route act maths.calculer True action.maths
route act traduction.traduire True action.traduction
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport ast, pathlib, json\nfrom tools.interactions import formats as F, modules as M, actions as A\nfrom tools.interfaces import commandes as C\nfrom tools.interactions.validation import charger_schemas, SCHEMAS_DIR … [1788 caractères tronqués]`

  ```
keys 34 unique 34 runtime 34
dups []
ast vs runtime True
vals vs defs True missing defs set() extra set()
non callable []
schema refs [('formats.json.schema', 'drave.formats'), ('modules.json.modules[0].schemas', 'drave.format'), ('modules.json.modules[1].schemas', 'drave.format'), ('modules.json.modules[2].schemas', 'drave.format'), ('modules.json.modules[3].schemas', 'drave.format'), ('modules.json.modules[4].schemas', 'drave.action'), ('modules.json.modules[5].schemas', 'drave.action'), ('modules.json.modules[6].schemas', 'drave.action'), ('modules.json.schema', 'drave.modules')]
missing schemas []
  ```

### 🤖 Assistant

⏵ Écriture du test d'invariants inter-registres demandé.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py", "content": "#!/usr/bin/env python3\n\"\"\"test_invariants_registres.py — A31 : invariants inter-registres du programme I.\n\nContrôles de cohérence, sans modification du produit, en … [29490 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test et vérification des fichiers modifiés.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f 'TEMPS=%e s' python3 -m unittest tools.tests.interactions.test_invariants_registres -v", "description": "Run the new invariants test with timing"}`

  ```
[stderr]
test_chaque_capacite_a_module_domaine_et_route (tools.tests.interactions.test_invariants_registres.TestCapacitesVersModules.test_chaque_capacite_a_module_domaine_et_route) ... ok
test_capacites_ids_non_vide_sans_doublon_et_coherentes (tools.tests.interactions.test_invariants_registres.TestCoherenceFormatsCapacites.test_capacites_ids_non_vide_sans_doublon_et_coherentes) ... ok
test_formats_ids_non_vide_et_sans_doublon (tools.tests.interactions.test_invariants_registres.TestCoherenceFormatsCapacites.test_formats_ids_non_vide_et_sans_doublon) ... ok
test_quatre_formats_avec_toutes_capacites_true (tools.tests.interactions.test_invariants_registres.TestCoherenceFormatsCapacites.test_quatre_formats_avec_toutes_capacites_true) ... ok
test_chaque_handler_cmd_est_enregistre (tools.tests.interactions.test_invariants_registres.TestCommandes.test_chaque_handler_cmd_est_enregistre) ... ok
test_commande_inconnue_refusee (tools.tests.interactions.test_invariants_registres.TestCommandes.test_commande_inconnue_refusee) ... ok
test_handlers_callables_et_dict_non_vide (tools.tests.interactions.test_invariants_registres.TestCommandes.test_handlers_callables_et_dict_non_vide) ... ok
test_noms_
… [2007 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo '---' && python3 -m unittest tools.tests.interactions.test_invariants_registres -v 2>&1 | tail -8", "description": "Confirm only test file added and rerun exact command"}`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/README.md
 M journal/sessions/566ca693-5b2a-4f0b-b492-ca643fb18fb8/digest.md
 M journal/sessions/566ca693-5b2a-4f0b-b492-ca643fb18fb8/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/6321d734-b4fc-47eb-8bf0-b985b4c10b44/digest.md
 M journal/sessions/6321d734-b4fc-47eb-8bf0-b985b4c10b44/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/INDEX.md
M  reports/rapport-i01-formats.md
M  reports/rapport-i02-actions.md
M  reports/rapport-i03-interaction.md
M  reports/rapport-i06-socle.md
M  reports/rapport-i10-interfaces.md
A  tools/interactions/diagnostic.py
 M tools/n1_neural_rsn.py
A  tools/tests/interactions/test_diagnostic.py
A  tools/tests/interactions/test_proprietes_core.py
A  tools/tests/interac
… [1039 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A31 terminée. Fichier créé uniquement : tools/tests/interactions/test_invariants_registres.py (aucun autre fichier modifié, aucun commit).\n\nInvariants vérifiés (19 tests, unittest stdlib, français) :\n1. chaque format de F.fo … [2460 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Mission A31 terminée et résultat transmis au parent.

**Fichier créé** : `tools/tests/interactions/test_invariants_registres.py` (seul fichier ajouté, aucun autre fichier modifié, aucun commit).

**Invariants vérifiés** (19 tests, `unittest` stdlib, français, ~0,2 s) :
1. Chaque format de `F.formats_ids()` a son module `format.<id>`, son domaine `presentation.<id>` contenant le format, et route via `M.route({"format": id})` sur `format.<id>` (route par domaine et `M.verifier_domaine` ok).
2. Chaque capacité de `A.capacites_ids()` a son module `action.<domaine>`, avec `domaine.id == domaine`, l'action dans `domaine.actions`, la route action ok, les permissions du module égales à celles de la capacité et la dépendance `capacite:<id>` présente.
3. Réciprocité : chaque module `format.*` référence un format existant, chaque module `action.*` référence une action existante, familles complètes, sans orphelin ni doublon.
4. `C.COMMANDES` : 34 commandes, handlers callables, noms uniques dans le littéral AST, source == runtime, chaque handler `_cmd_*` enregistré et réciproquement ; commande inconnue refusée (`COMMANDE_INCONNUE`) ; schémas référencés dans `formats.json`/`modules.json` présents dans `charger_schemas()` ou `tools/schemas/`.
5. Manifestes valides : `M.manifeste(id)["ok"]` pour les 7 modules, clés fermées (`CLES_MODULE`, `CLES_PORTS`, `CLES_COUT`, `CLES_DOMAINE`), `regime` dans `M.REGIMES`, domaine avec `id`/`formats`/`actions`.
6. 4 formats pilotes avec capacités `{lire, rendre, detecte, miroir}` toutes `true` ; `F.formats_ids()` non vide et sans doublon ; `A.capacites_ids()` non vide et cohérent avec `capacites.json`, clés fermées, id préfixé par le domaine ; `FORMATS_ACTION` non vide et sans doublon.
- Contrôles négatifs : module inconnu refusé (`MODULE_INCONNU`), clé de manifeste inconnue/manquante et régime inconnu refusés (`MODULE_INVALIDE`), clé de requête/régime inconnus refusés (`REQUETE_INVALIDE`), format inconnu refusé (`FORMAT_INCONNU`), action inconnue refusée (`ACTION_INCONNUE`), format d'action inconnu refusé (`FORMAT_ACTION_INCONNU`).

**Sortie exacte** :
```text
python3 -m unittest tools.tests.interactions.test_invariants_registres -v
...
Ran 19 tests in 0.021s

OK
```
(tous les 19 tests affichent `... ok`).

**Temps** : 0.021 s interne aux tests ; ~0.19 s processus complet (`/usr/bin/time`).

**Incohérences éventuelles** : aucune détectée ; aucun fichier produit modifié.

