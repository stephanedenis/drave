# Session DSH — relecture

- identifiant : `5fc55d93-42d3-4b27-85b1-e61458a0fd31`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:58:29
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A91 : corriger l'ambiguïté de détection CSV vs console-texte signalée en A62, avec tests.

CONTRAINTES STRICTES :
- Fichiers que tu peux MODIFIER/CRÉER uniquement : `tools/interactions/formats.py`, `tools/tests/interactions/test_format_csv.py`, `tools/tests/interactions/test_formats.py`. Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/reports/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions.
- Lis seulement `tools/interactions/formats.py` (classes Csv, ConsoleTexte, `detecte`, `score_detection`) et `test_format_csv.py`/`test_formats.py`.

PROBLÈME : un CSV multi-ligne dont un champ quoté contient une ligne commençant `TITRE: `, `PARAGRAPHE: ` ou `ITEM: ` est détecté `console-texte` (score 0.95) au lieu de `csv` (0.9) parce que `ConsoleTexte.score_detection` regarde n'importe quelle ligne et que le CSV a un score inférieur. 
SOLUTION ATTENDUE : rendre la détection CSV prioritaire quand la **première ligne non vide** (après `lstrip`) est exactement l'en-tête `type,valeur` (par ex. score CSV 0.97 > 0.95 console), OU alternative propre : dans `ConsoleTexte.score_detection`, n'accepter que si la première ligne non vide commence par `TITRE: ` (le format console a toujours le titre en premier) — vérifie que les surfaces console existantes commencent bien par `TITRE: ` et que le corpus/tests restent verts. Choisis la solution la plus robuste et documente-la dans un commentaire bref. Ne change pas les scores des autres formats sans nécessité ; vérifie que XML/HTML/JSON/Markdown/console/CSV se détectent toujours correctement, y compris CSV avec champ quoté multi-ligne contenant `TITRE: x`, et que `detecte("ceci n'est aucun format")` échoue toujours.
Ajoute à `test_format_csv.py` (et/ou `test_formats.py`) les cas : CSV avec champ quoté contenant `TITRE: ` → `detecte(surface)["format"] == "csv"` et `F.lire(surface)` auto (sans format) redonne exactement le corps ; surface console normale reste `console-texte` ; surface CSV invalide (mauvais en-tête) reste refusée.
Vérifie : `bash tools/porte-format.sh`, `bash tools/porte-corpus-interactions.sh`, `python3 -m unittest tools.tests.interactions.test_format_csv tools.tests.interactions.test_formats tools.tests.interactions.test_proprietes_formats tools.tests.interactions.test_fuzz_adversarial -v`. Rends : solution choisie, fichiers modifiés, sorties exactes, limites. Ne commit pas.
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

⏵ Lecture des fichiers ciblés formats.py et tests

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_csv.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_formats.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.
3: 
4: Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
5: relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
6: `console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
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
18: import csv
19: import html as _html
20: import io
21: import json
22: import pathlib
23: import sys
24: import xml.etree.ElementTree as ET
25: from html.parser import HTMLParser
26: from typing import Any
27: 
28: RACINE = pathlib.Path(__file__
… [39177 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_csv.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_format_csv.py — A62 : sixième format pilote `csv`.
3: 
4: Vérifie le rendu RFC 4180 strict (en-tête `type,valeur`, lignes `TITRE`,
5: `PARAGRAPHE`, `ITEM`, quoting minimal standard, `lineterminator="\\n"`), la
6: lecture avec `csv.reader` strict et `io.StringIO(newline="")` (préservation de
7: `\\r`, `\\n`, `\\r\\n`), l'échappement virgule/guillemet/retour ligne, les chaînes
8: vides, le miroir, l'empreinte, la détection par en-tête, les refus nommés et un
9: contrôle négatif.
10: """
11: from __future__ import annotations
12: 
13: import pathlib
14: import sys
15: import unittest
16: 
17: RACINE = pathlib.Path(__file__).resolve().parents[3]
18: if str(RACINE) not in sys.path:
19:     sys.path.insert(0, str(RACINE))
20: 
21: from tools.interactions import formats as F  # noqa: E402
22: from tools.interactions.commun import empreinte  # noqa: E402
23: 
24: TEXTE_LONG = (
25:     "Texte long avec accents éàü et emoji simple 😀, guillemets « », "
26:     "virgules, guillemets droits \" et retours \\n littéraux. " * 4
2
… [12264 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_formats.py — I01 : contrat BlocFormat, registre, miroir, invariance, refus, sondes."""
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
13: from tools.interactions import formats as F  # noqa: E402
14: from tools.interactions.commun import canon_json, empreinte  # noqa: E402
15: 
16: 
17: class TestFormats(unittest.TestCase):
18:     def setUp(self):
19:         self.docs = F._documents_mesure()
20:         self.corps = [{k: v for k, v in d.items() if not k.startswith("_")}
21:                       for d in self.docs[:6]]
22: 
23:     def test_registre_ferme(self):
24:         self.assertEqual(F.formats_ids(),
25:                          ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"])
26:         r = F.lire("TITRE: x\n", "inconnu")
27:         self.assertFalse(r["ok"])
28:         self.assertEqual(r["refus"]["code"], 
… [3618 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de la détection console-texte dans formats.py

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py", "old_string": "    def score_detection(self, surface: str) -> float:\n        lignes = surface.splitlines()\n        if any(l.startswith((\"TITRE: \", \"PARAGRAPHE: \", \"ITEM: \")) for l in lignes):\n     … [548 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des tests d'ambiguïté CSV/console dans test_format_csv.py

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_csv.py", "old_string": "    def test_refus_nommes(self):", "new_string": "    def test_ambiguite_csv_console(self):\n        # A91 : un champ quoté multi-ligne contenant des lignes qui ressemblent à\n … [3257 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_csv.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des portes et des tests ciblés

- **bash** `{"command": "bash tools/porte-format.sh", "description": "Run format gate script", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== PORTE I01 — BLOC FORMAT ===
  ✅ tests Ran 6 tests
  ✅ porte format verte : 6 formats (console-texte, html, json-rsn, markdown, xml, csv), miroir, invariance, refus nommés
✅ porte format verte
  ```

- **bash** `{"command": "bash tools/porte-corpus-interactions.sh", "description": "Run interactions corpus gate script", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== PORTE I07 — CORPUS ET SONDES MULTI-FORMATS / ACTIONS ===
  ✅ tests Ran 2 tests
  ✅ porte corpus verte : 12 docs × 6 formats, 12 actions × 3 surfaces, sondes format=0.1667 / classe=1.0 (fuite attrapée 1.0)
✅ porte corpus interactions verte
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.interactions.test_format_csv tools.tests.interactions.test_formats tools.tests.interactions.test_proprietes_formats tools.tests.interactions.test_fuzz_adversarial -v", "description": "Run interaction format unit tests", "timeoutMs": 120000, "workdir": "/h … [47 caractères tronqués]`

  ```
[stderr]
test_ambiguite_csv_console (tools.tests.interactions.test_format_csv.TestFormatCsv.test_ambiguite_csv_console) ... ok
test_controle_negatif (tools.tests.interactions.test_format_csv.TestFormatCsv.test_controle_negatif) ... ok
test_detection (tools.tests.interactions.test_format_csv.TestFormatCsv.test_detection) ... ok
test_echappement_strict_et_roundtrip (tools.tests.interactions.test_format_csv.TestFormatCsv.test_echappement_strict_et_roundtrip) ... ok
test_elements_vides (tools.tests.interactions.test_format_csv.TestFormatCsv.test_elements_vides) ... ok
test_lire_rendre_miroir_empreinte (tools.tests.interactions.test_format_csv.TestFormatCsv.test_lire_rendre_miroir_empreinte) ... ok
test_refus_nommes (tools.tests.interactions.test_format_csv.TestFormatCsv.test_refus_nommes) ... ok
test_rendu_exact (tools.tests.interactions.test_format_csv.TestFormatCsv.test_rendu_exact) ... ok
test_annotation_hors_empreinte (tools.tests.interactions.test_formats.TestFormats.test_annotation_hors_empreinte) ... ok
test_detection (tools.tests.interactions.test_formats.TestFormats.test_detection) ... ok
test_miroir_et_invariance (tools.tests.interactions.test_formats.TestFormats.test_miroir_
… [2663 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du diff et de l'état Git

- **bash** `{"command": "git status --short && git diff --stat -- tools/interactions/formats.py tools/tests/interactions/test_format_csv.py tools/tests/interactions/test_formats.py", "description": "Check working tree status and diff stat", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M  docs/pilotage/backlog/I01-formats.md
M  docs/pilotage/backlog/I05-modules.md
M  docs/pilotage/backlog/I07-corpus-sondes.md
M  docs/pilotage/backlog/I09-natifs-multisurfaces.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/pilotage/roadmap.md
M  docs/produit/interactions.md
M  docs/theorie/interactions-modules.md
 M journal/sessions/27892486-c04a-4907-8399-16325de0a4e4/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/i01-formats.json
M  reports/i05-modules.json
M  reports/i07-corpus-interactions.json
M  reports/i07-robustesse.json
M  reports/i09-drvm.json
M  reports/i09-natifs-multisurfaces.json
M  reports/rapport-i01-formats.md
M  reports/rapport-i03-interaction.md
M  reports/rapport-i05-modules.md
M  reports/rapport-i07-corpus-interactions.md
M  reports/rapport-i07-robustesse.md
M  reports/rapport-i09-natifs-multisurfaces.md
M  reports/rapport-i09b-drvm.md
M  reports/rapport-i10-interfaces.md
M  reports/rapport-i12-adaptateurs.md
M  tools/interactions/formats.json
M  tools/interactions/formats.py
M  tools/interactions/interaction.py
M  tools/inter
… [879 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent et synthèse finale

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A91 terminé — corrige l'ambiguïté CSV vs console-texte, sans commit.\n\nSolution choisie (alternative propre, la plus robuste) : dans `ConsoleTexte.score_detection` (`tools/interactions/formats.py`), n'accepter la surface que si la **p … [2279 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

**Solution choisie** : restreindre `ConsoleTexte.score_detection` à la première ligne non vide, qui doit commencer par `TITRE: ` (le format console commence toujours par le titre). Les scores restent inchangés (console 0.95, CSV 0.9), et un CSV multi-ligne quoté contenant `TITRE: `, `PARAGRAPHE: ` ou `ITEM: ` obtient console 0.0 face à CSV 0.9.

**Fichiers modifiés** :
- `tools/interactions/formats.py`
- `tools/tests/interactions/test_format_csv.py`

`tools/tests/interactions/test_formats.py` n'a pas été modifié (cas couverts dans `test_format_csv.py`).

**Sorties exactes** :
- `bash tools/porte-format.sh` → porte verte, 6 tests, 6 formats.
- `bash tools/porte-corpus-interactions.sh` → porte verte, 2 tests, 12 docs × 6 formats.
- Tests ciblés → `Ran 30 tests in 0.734s` / `OK`.

**Limites** : aucune autre porte globale lancée, aucun commit, autres modifications préexistantes de l'arbre non touchées.

