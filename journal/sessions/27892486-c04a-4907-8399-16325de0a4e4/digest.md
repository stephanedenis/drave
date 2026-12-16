# Session DSH — relecture

- identifiant : `27892486-c04a-4907-8399-16325de0a4e4`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:51:10
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A62 : ajouter un 6ᵉ format pilote `csv` (corps neutre `document` : `{type, titre, paragraphes, liste}`), module `format.csv`, en gardant tout vert.

CONTRAINTES STRICTES :
- Fichiers que tu peux MODIFIER/CRÉER uniquement : `tools/interactions/formats.py`, `tools/interactions/formats.json`, `tools/interactions/modules.json`, `tools/interactions/modules.py`, `tools/tests/interactions/test_formats.py`, `tools/tests/interactions/test_modules.py`, `tools/tests/interactions/test_proprietes_formats.py`, `tools/tests/interactions/test_invariants_registres.py`, et nouveau `tools/tests/interactions/test_format_csv.py`.
- Ne modifie AUCUN autre fichier (pas actions/commandes/serveur/docs/reports/journal/roadmap/en-cours/AGENTS). Ne commit pas. Ne touche pas aux fichiers de l'autre session.
- Lis `tools/interactions/formats.py` (classe Xml/FormatBase, `_CLASSES`, `formats.json`), `formats.json`, `modules.json`, `modules.py` (porte attend 8 modules), tests concernés.

IMPLÉMENTATION :
1. `class Csv(FormatBase)` id `"csv"` : format RFC 4180 strict, stdlib `csv` + `io.StringIO(newline="")` pour préserver `\r`/`\n` :
   - rendu : en-tête `type,valeur` puis lignes `TITRE,<titre>` (exactement une, en premier), `PARAGRAPHE,<p>` pour chaque paragraphe dans l'ordre, `ITEM,<x>` pour chaque item ; `lineterminator="\n"` ; quoting minimal standard (les contenus avec virgule/guillemet/retour ligne sont entre guillemets et relus exacts).
   - lecture : `csv.reader` strict ; en-tête exact `type,valeur` ; lignes de 2 colonnes ; types `TITRE` (une seule, avant les autres), `PARAGRAPHE`, `ITEM` ; ligne inconnue/mauvaise largeur/titre absent/dupliqué/ordre invalide → `Refus("FORMAT_ILLISIBLE", ...)` ; toute erreur `csv.Error`/`ValueError` rattrapée en `FORMAT_ILLISIBLE` ; jamais d'exception. Vérifie le roundtrip exact pour les contenus de `test_proprietes_formats` (Unicode, `\n`, `\r`, `\r\n`, guillemets, virgules, chaînes vides, listes vides, textes longs, `<html>`, etc.) — adapte le rendu/lecture si `\r` ou fins de ligne posent problème (par ex. écrire/lire via `StringIO(newline="")`).
   - `score_detection` : première ligne non vide après `lstrip` == `type,valeur` → 0.9, sinon 0.0 (ne casse pas les autres détections, surtout console `TITRE: ` et XML/HTML).
2. Ajoute `csv` dans `formats.json` (description, capacités true, refus habituels), module `format.csv` dans `modules.json` (domaine `presentation.csv`, formats `["csv"]`), passe `modules.py` à 9 modules et ajoute `csv` à la boucle formats de `porte()` ; mets à jour les listes/attentes des tests existants (5→6 formats, 8→9 modules) sans affaiblir les assertions.
3. Nouveau `test_format_csv.py` : rendu/lecture/miroir/empreinte, échappement virgule/guillemet/retour ligne/`\r`, chaînes vides, détection, refus nommés (en-tête invalide, largeur, type inconnu, titre absent/dupliqué, csv cassé), contrôle négatif.
4. Vérifie et rends les sorties exactes de : `bash tools/porte-format.sh`, `bash tools/porte-modules.sh`, `bash tools/porte-corpus-interactions.sh`, `bash tools/porte-i07-robustesse.sh`, `python3 -m unittest tools.tests.interactions.test_formats tools.tests.interactions.test_modules tools.tests.interactions.test_format_csv tools.tests.interactions.test_proprietes_formats tools.tests.interactions.test_invariants_registres tools.tests.interactions.test_fuzz_adversarial -v`, et des mesures vers /tmp : `formats --mesure /tmp/a62-i01.json`, `modules --mesure /tmp/a62-i05.json`, `corpus_interactions --mesure /tmp/a62-i07.json`, `corpus_interactions --mesure-robustesse /tmp/a62-i07r.json`. Ne lance PAS porte-natif-multisurface (DRVM lent, le principal mesurera).
Rends : 6 formats / 9 modules, chiffres exacts des 4 JSON, sorties exactes, fichiers modifiés/créés, limites. Ne commit pas.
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

⏵ Lecture des fichiers de formats et modules pour préparer l'ajout du format csv

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && git status --short && wc -l tools/interactions/formats.py tools/interactions/formats.json tools/interactions/modules.json tools/interactions/modules.py", "description": "Check branch, status, and file siz … [4 caractères tronqués]`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
A  reports/i10e-securite.json
M  reports/rapport-i10-interfaces.md
A  reports/rapport-i10e-securite.md
A  tools/interfaces/audit_securite.py
A  tools/interfaces/catalogue.py
A  tools/tests/interactions/test_audit_securite.py
A  tools/tests/interactions/test_catalogue.py
A  tools/tests/interactions/test_drvm_modeles.py
  750 tools/interactions/formats.py
   86 tools/interactions/formats.json
  290 tools/interactions/modules.json
  355 tools/interactions/modules.py
 1481 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """formats.py — I01 : le contrat `BlocFormat`, le registre et cinq formats pilotes.
3: 
4: Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
5: relit ; le format vit dans l'**annotation**, jamais dans le corps. Cinq formats pilotes :
6: `console-texte`, `html`, `json-rsn`, `markdown`, `xml`. Le contrat est dans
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
22: import xml.etree.ElementTree as ET
23: from html.parser import HTMLParser
24: from typing import Any
25: 
26: RACINE = pathlib.Path(__file__).resolve().parents[2]
27: if str(
… [35859 caractères tronqués]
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
… [1148 caractères tronqués]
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
… [4725 caractères tronqués]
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
… [17913 caractères tronqués]
  ```

