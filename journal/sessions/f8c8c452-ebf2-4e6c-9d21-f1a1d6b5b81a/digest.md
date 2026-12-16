# Session DSH — relecture

- identifiant : `f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:08:10
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A121 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_formats_nouveaux.py` (unittest stdlib, français, déterministe, <8 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/formats.py` (formats markdown/xml/csv) et `tools/tests/interactions/test_format_xml.py`/`test_format_csv.py` pour le style.

Test de fuzz ciblé sur les 3 derniers formats (`markdown`, `xml`, `csv`) avec `random.Random(20261216)` :
- génère ~150 surfaces adversariales par format (450 au total) : chaînes vides/espaces, très longues (5 000 car.), unicode aléatoire, `\x00`/contrôles, guillemets non fermés, backslashes, `&amp;`/`&#13;`, XML malformé (`<document><titre>` non fermé, balises inconnues, attributs interdits, commentaires, PI, texte hors racine, entité inconnue, entiers géants >4300 chiffres dans un texte), CSV malformé (en-tête absent, mauvaise largeur, guillemets non fermés, ligne vide, types inconnus, ordre invalide, `\r\n`, BOM), Markdown malformé (`#` sans espace, `> ` sans texte, `- `, lignes inconnues, titres multiples) ; appelle `F.lire(s, fid)`, `F.miroir(s, fid)`, `F.detecte(s)` : AUCUNE exception ne doit sortir (pas de `ValueError`, `csv.Error`, `ET.ParseError`), toujours une enveloppe dict avec `ok` booléen et `refus` nommé (code non vide) si faux ; déterminisme (2 appels → même résultat canonique).
- roundtrip : ~50 corps documents aléatoires (caractères variés dont `\r`, `\n`, `\r\n`, virgule, guillemets, `<`, `&`, `#`, `> `, `- `, chaînes vides, listes/paragraphes vides) pour chacun des 3 formats : `rendre` → `lire` redonne exactement le corps, empreinte identique, `miroir` exact ; note : XML 1.0 interdit certains caractères de contrôle (`\x00`..`\x08`, etc.) — n'inclus pas ces caractères interdits dans les corps du roundtrip (ou teste leur refus nommé), mais inclus-les dans le fuzz de lecture.
- contrôles négatifs : au moins 3 surfaces invalides par format rendent un refus nommé (`FORMAT_ILLISIBLE`/`FORMAT_INCONNU`) et non un ok silencieux ; un format inconnu refusé.
Si un vrai bug apparaît (exception, roundtrip inexact, détection aberrante, non-déterminisme), ne corrige pas le produit : donne surface/fid/seed/attendu/obtenu et laisse échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_fuzz_formats_nouveaux -v`. Rends : nombre de surfaces/corps, seed, temps, sortie exacte, bugs éventuels, fichier créé. Ne commit pas.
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

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_xml.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_csv.py"}`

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
… [39457 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_format_xml.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_format_xml.py — A17 : cinquième format pilote `xml`.
3: 
4: Vérifie le rendu fermé, la lecture par `xml.etree.ElementTree` avec schéma
5: fermé, l'échappement strict (& < > et CR en &#13;), le miroir, l'empreinte,
6: la détection par préfixe, les refus nommés et un contrôle négatif.
7: """
8: from __future__ import annotations
9: 
10: import pathlib
11: import sys
12: import unittest
13: 
14: RACINE = pathlib.Path(__file__).resolve().parents[3]
15: if str(RACINE) not in sys.path:
16:     sys.path.insert(0, str(RACINE))
17: 
18: from tools.interactions import formats as F  # noqa: E402
19: from tools.interactions.commun import empreinte  # noqa: E402
20: 
21: TEXTE_LONG = (
22:     "Texte long avec accents éàü et emoji simple 😀, guillemets « », "
23:     "symboles < & > et retours \\n littéraux. " * 4
24: )
25: 
26: 
27: class TestFormatXml(unittest.TestCase):
28:     def test_rendu_exact(self):
29:         corps = {"type": "document", "titre": "Titre",
30:                  "paragraphes": ["Un", "Deux"], "liste": ["
… [12407 caractères tronqués]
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
… [15765 caractères tronqués]
  ```

- **bash** `{"command": "git branch --show-current && ls tools/tests/interactions/", "description": "Show current branch and test directory"}`

  ```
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
test_concurrence_sessions.py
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
test_proprietes_formats.py
test_proprietes_promotion.py
test_schemas_commandes.py
test_schemas_json.py
test_serveur_ameliorations.py
test_sessions_persistance.py
test_shell_console.py
test_socle_persistance.py
test_socle.py
test_ui_exemples.py
test_validation_schemas.py
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport random, json, sys, csv, io\nfrom tools.interactions import formats as F\n\ndef canon(r):\n    return json.dumps(r, sort_keys=True, ensure_ascii=False)\n\ncands = [\n    \"\\x00\",\n    \"type,valeur\\nTITRE,a\\x00b\\n\",\n    \"type,valeur\\nTITRE,a\\rb\\n\",\n  … [3205 caractères tronqués]`

  ```
probe done
random probe done
  ```

