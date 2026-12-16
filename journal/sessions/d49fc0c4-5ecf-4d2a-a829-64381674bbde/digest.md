# Session DSH — relecture

- identifiant : `d49fc0c4-5ecf-4d2a-a829-64381674bbde`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:09:07
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A20 : écrire une suite de tests de propriétés/fuzz déterministe pour le programme I.

CONTRAINTES STRICTES :
- Fichier que tu peux CRÉER/MODIFIER uniquement : `tools/tests/interactions/test_proprietes_interactions.py`.
- Ne modifie AUCUN autre fichier (pas le code produit, pas docs/reports/journal/roadmap/en-cours/AGENTS). Ne fais AUCUN commit. Ne touche pas aux fichiers de l'autre session (tools/n1_neural_rsn.py, etc.). Si un test révèle un bug du produit, NE CORRIGE PAS le produit : note le cas exact (entrée, attendu, obtenu, seed) dans ton compte rendu final ; tu peux garder le test en échec pour que le principal corrige, ou mieux : marquer le cas dans ton rapport et laisser le test échouer explicitement — le principal arbitrera.
- Lis `tools/interactions/formats.py` (4 formats : console-texte, html, json-rsn, markdown ; corps `document` {type,titre,paragraphes,liste}), `tools/interactions/actions.py`, `tools/interactions/socle.py`, `tools/interactions/interaction.py`, et les tests existants pour le style (unittest, stdlib, français).
- Le test doit être déterministe (graines fixes `random.Random(...)`), rapide (<15 s), et couvrir :
  1. **Formats** : générer ~200 documents neutres variés — titres/paragraphes/items avec Unicode (accents, emoji simple), guillemets, barres obliques inverses, `\n`, `\r`, `<html>`, `# `, `> `, `- `, chaînes vides, listes vides, textes longs (200+ caractères), caractères `|` — et vérifier pour les 4 formats : `rendre` ok, `lire` redonne exactement le corps, empreinte identique, `miroir` exact, `annotation.format == fid`, corps sans clé/format surface, `detecte(surface).format == fid` (ou documenter/rapporter si un rendu ambigu échoue), aucun flottant dans le corps ; contrôle négatif : un corps avec flottant/refus, une surface corrompue refusée nommée.
  2. **Actions** : sur des surfaces valides/invalides déterministes (morpion/maths/traduction), vérifier l'invariance de l'interprétation pour une même action sémantique entre les 3 surfaces (quand le codec le permet) et que les surfaces invalides rendent un refus nommé, jamais une exception ; inclure quelques cas hors domaine.
  3. **Socle** : sur ~30 textes déterministes variés (unicode, ponctuation, tokens inconnus), vérifier déterminisme (même texte → même id/sha/corps), fidélité `decoder(enregistrer(t)) == t`, `diff(x,x)` vide, refus d'un dictionnaire inconnu/version invalide, patchs présents pour tokens hors dictionnaire et `candidats` cohérent.
  4. **Interaction** : rejeu déterministe d'une séquence d'événements valides/refusés (demande, clarification, choix, confirmation, interruption/annulation) : même séquence → même empreinte d'état final ; un refus ne modifie pas l'état ; les statuts terminaux sont explicites.
- Organise en classes/méthodes unittest claires, avec messages d'échec incluant seed et entrée. Évite les assertions fragiles non contractuelles ; si une propriété n'est pas garantie par le contrat (ex. détection d'un document Markdown dont le titre commence par un caractère spécial), vérifie d'abord la doc/le code et adapte la propriété au contrat réel, ou rapporte-le.
- Vérifie : `python3 -m unittest tools.tests.interactions.test_proprietes_interactions -v` (et note si un test échoue à cause d'un vrai bug). Ne modifie pas les tests existants.

RENDS : nombre de cas/propriétés, seed, sortie exacte, temps d'exécution, bugs éventuels (entrée/attendu/obtenu/seed), fichiers créés. Ne commit pas.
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

⏵ Lecture des fichiers cibles et des tests existants.

- **bash** `{"command": "ls -la tools/interactions tools/tests/interactions 2>&1; git -C /home/stephane/Data13TB/stephane/GitHub/Qtrinet branch --show-current", "description": "Lister les fichiers interactions et tests"}`

  ```
tools/interactions:
total 272
drwxr-xr-x. 1 stephane stephane   450 16 déc 12:03 .
drwxr-xr-x. 1 stephane stephane 23406 16 déc 12:22 ..
-rw-------. 1 stephane stephane 23093 16 déc 10:20 actions.py
-rw-------. 1 stephane stephane  1893 16 déc 10:20 capacites.json
-rw-------. 1 stephane stephane  4392 16 déc 10:18 commun.py
-rw-------. 1 stephane stephane 19047 16 déc 12:17 corpus_interactions.py
-rw-------. 1 stephane stephane   405 16 déc 10:48 dictionnaire.json
-rw-------. 1 stephane stephane 24199 16 déc 10:43 executeur.py
-rw-------. 1 stephane stephane  1471 16 déc 12:33 formats.json
-rw-------. 1 stephane stephane 28506 16 déc 12:36 formats.py
-rw-------. 1 stephane stephane   416 16 déc 10:18 __init__.py
-rw-------. 1 stephane stephane 26412 16 déc 10:26 interaction.py
-rw-------. 1 stephane stephane  3914 16 déc 12:33 modules.json
-rw-------. 1 stephane stephane 17344 16 déc 12:36 modules.py
-rw-------. 1 stephane stephane 27150 16 déc 12:34 natif_multisurface.py
-rw-------. 1 stephane stephane 18503 16 déc 11:00 promotion.py
drwxr-xr-x. 1 stephane stephane   656 16 déc 12:41 __pycache__
-rw-------. 1 stephane stephane 17338 16 déc 12:41 sessions.py
-rw-------. 1 stephane 
… [1396 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py"}`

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
… [30521 caractères tronqués]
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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).
3: 
4: Lien avec **Panini-FS** : un **dictionnaire** (`noyau` = structures, `nipada` = contenus,
5: `patchs`), un **encodage** (le flou peut être dans l'encodage), un **décodage déterministe** à
6: `(représentation, dictionnaire, patchs)` figés ; un **patch est la trace d'un échec** (un token
7: absent du dictionnaire), stocké dans le contenu. **Le taux de compression n'est pas le critère** :
8: ce sont la fidélité, le déterminisme et la traçabilité. Ici, c'est un **registre d'objets**
9: (fichier/mémoire) et une **API**, pas un système de fichiers FUSE ; le capital Panini-FS (POC E2)
10: n'est pas encore branché (Q9/D8). Contrat :
11: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
12: fiche [`I06-socle-semantique.md`](../../docs/pilotage/backlog/I06-socle-semantique.md).
13: 
14: Usage :
15:   python3 -m tools.interactions.socle --porte
16:   python3 -m tools.interactions.socle --mesure reports/i06-socle.
… [28571 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """interaction.py — I03 : le protocole d'interaction (état + événement → état/action/refus).
3: 
4: Un **état** est une RSN plurielle : des candidats (corps canonique, annotation, statut,
5: provenance, score), un parent, une profondeur, un budget, un statut et une empreinte (hash des
6: empreintes des candidats triées). Un **événement** est typé : `demande`, `choix`,
7: `confirmation`, `interruption`, `annulation`. Le protocole tient la clarification,
8: la confirmation, l'arrêt explicite, l'historique et le rejeu ; il ne dépend d'aucun transport.
9: Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
10: § 3.3 ; fiche [`I03-interaction.md`](../../docs/pilotage/backlog/I03-interaction.md).
11: 
12: Usage :
13:   python3 -m tools.interactions.interaction --porte
14:   python3 -m tools.interactions.interaction --mesure reports/i03-interaction.json
15:   python3 -m tools.interactions.interaction --demo
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import hashlib

… [27834 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de commun.py, dictionnaire et tests existants.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py</path>
<type>file</type>
<content>
1: """commun.py — le socle partagé des modules du programme I.
2: 
3: Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
4: un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
5: empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
6: """
7: from __future__ import annotations
8: 
9: import hashlib
10: import json
11: from typing import Any
12: 
13: TYPES_CORPS = (type(None), bool, int, str, list, dict)
14: SCHEMA_FORMAT = "drave.format"
15: SCHEMA_FORMATS = "drave.formats"
16: VERSION_FORMAT = 1
17: 
18: 
19: class Refus(Exception):
20:     """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""
21: 
22:     def __init__(self, code: str, message: str = "") -> None:
23:         self.code = str(code)
24:         self.message = message or self.code
25:         super().__init__(f"{self.code}: {self.message}")
26: 
27:     def vers_dict(self) -> dict:
28:         return {"code": self.code, "message": self.message}
29: 
30: 
31: de
… [3786 caractères tronqués]
  ```

- **bash** `{"command": "cat tools/interactions/dictionnaire.json; echo ---; cat tools/interactions/formats.json; echo ---; cat tools/tests/interactions/__init__.py", "description": "Afficher dictionnaire, formats et init tests"}`

  ```
{
 "schema": "drave.dictionnaire",
 "version": 1,
 "nom": "socle-v1",
 "noyau": {
  "structures": ["Le", "le", "La", "la", "Les", "les", "Il", "il", "Elle", "elle", "de", "du", "des", "et", "sur", "dans", "avec", "est", "sont", "un", "une", " ", ",", ".", ";", ":", "!", "?", "\n"]
 },
 "nipada": {
  "contenus": ["chat", "chien", "dort", "mange", "toit", "souris", "maison", "Paris"]
 },
 "patchs": []
}
---
{
 "schema": "drave.formats",
 "version": 1,
 "formats": [
  {
   "id": "console-texte",
   "version": 1,
   "description": "Une ligne par unité : TITRE:, PARAGRAPHE:, ITEM: ; échappement \\\\, \\n, \\r.",
   "capacites": {
    "lire": true,
    "rendre": true,
    "detecte": true,
    "miroir": true
   },
   "refus": [
    "FORMAT_INCONNU",
    "FORMAT_ILLISIBLE",
    "CORPS_INVALIDE"
   ]
  },
  {
   "id": "html",
   "version": 1,
   "description": "HTML fermé : h1 pour le titre, p pour les paragraphes, ul/li pour la liste, balises inconnues refusées.",
   "capacites": {
    "lire": true,
    "rendre": true,
    "detecte": true,
    "miroir": true
   },
   "refus": [
    "FORMAT_INCONNU",
    "FORMAT_ILLISIBLE",
    "CORPS_INVALIDE"
   ]
  },
  {
   "id": "json-rsn",
   "version
… [746 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interaction.py"}`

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
24:         self.assertEqual(F.formats_ids(), ["console-texte", "html", "json-rsn", "markdown"])
25:         r = F.lire("TITRE: x\n", "inconnu")
26:         self.assertFalse(r["ok"])
27:         self.assertEqual(r["refus"]["code"], "FORMAT_INCONNU")
28: 
29:     def test_mir
… [3575 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_actions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_actions.py — I02 : RSN-action, capacités, surfaces, refus, idempotence."""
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
13: from tools.interactions import actions as A  # noqa: E402
14: from tools.interactions.commun import empreinte  # noqa: E402
15: 
16: 
17: class TestActions(unittest.TestCase):
18:     def test_surfaces_meme_action(self):
19:         surfaces = A._surfaces(A._actions_mesure()[0])
20:         r = {fid: A.interpreter(s, fid) for fid, s in surfaces.items()}
21:         for fid, res in r.items():
22:             self.assertTrue(res["ok"], (fid, res))
23:             self.assertEqual(res["empreinte"], empreinte(res["corps"]))
24:             self.assertEqual(res["annotation"]["format"], fid)
25:         self.assertEqual(len({res["empreinte"] for res in r.values()}), 1)
26: 
27:     def test_synonymes_et_assert(self):
… [2583 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle.py — I06 : fidélité, déterminisme, patchs (traces d'échec), version, refus."""
3: from __future__ import annotations
4: 
5: import copy
6: import pathlib
7: import sys
8: import unittest
9: 
10: RACINE = pathlib.Path(__file__).resolve().parents[3]
11: if str(RACINE) not in sys.path:
12:     sys.path.insert(0, str(RACINE))
13: 
14: from tools.interactions import socle as S  # noqa: E402
15: from tools.interactions.commun import empreinte  # noqa: E402
16: 
17: 
18: class TestSocle(unittest.TestCase):
19:     def setUp(self):
20:         self.socle = S.Socle()
21: 
22:     def test_encode_decode_fidele(self):
23:         for t in ("Le chat dort.", "Le chien mange la souris.",
24:                   "Le chat dort à Paris.", "Le dragon dort."):
25:             r = self.socle.enregistrer(t, langue="fr")
26:             self.assertTrue(r["ok"], r)
27:             obj = r["objet"]
28:             self.assertEqual(obj["schema"], "drave.objet")
29:             self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
30:      
… [4826 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interaction.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_interaction.py — I03 : états, clarification, confirmation, annulation, budget, rejeu."""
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
13: from tools.interactions import actions as A  # noqa: E402
14: from tools.interactions import interaction as I  # noqa: E402
15: 
16: 
17: class TestInteraction(unittest.TestCase):
18:     def test_demande_simple_settled(self):
19:         s = I.Session()
20:         r = s.evenement({"type": "demande", "surface": "jouer case:4",
21:                          "format": "commande-console"})
22:         self.assertTrue(r["ok"], r)
23:         self.assertEqual(r["etat"]["statut"], "settled")
24:         self.assertTrue(r["action"])
25:         self.assertTrue(r["etat"]["justification"])
26:         self.assertEqual(r["etat"]["parent"], "s1")
27:         self.assertEqual(len(r["etat"]["empreinte"]), 
… [4880 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la documentation du contrat et du programme I.

- **bash** `{"command": "grep -rn \"A20\\|propriétés\\|fuzz\\|détection\\|detecte\" docs/theorie/interactions-modules.md docs/pilotage/roadmap.md docs/pilotage/en-cours.md 2>/dev/null | head -60", "description": "Chercher A20 et contrat de détection dans la doc"}`

  ```
docs/theorie/interactions-modules.md:103:- **la boucle de versionnement** — contenus porteurs de patchs → détection → fonction candidate →
  ```

- **bash** `{"command": "ls docs/pilotage/backlog/ | grep -i \"A20\\|I0\\|I1\" | head -40; find docs -iname \"*A20*\" -o -iname \"*propriet*\" | head", "description": "Chercher fiches backlog A20/I"}`

  ```
I01-formats.md
I02-actions.md
I03-interaction.md
I04-executeur.md
I05-modules.md
I06-socle-semantique.md
I07-corpus-sondes.md
I08-promotion.md
I09-natifs-multisurfaces.md
I10-interfaces.md
I11-cas-usage-pilotes.md
I12-adaptateurs-lourds.md
  ```

- **bash** `{"command": "sed -n '1,240p' docs/theorie/interactions-modules.md", "description": "Lire le début du contrat des modules I"}`

  ```
# Les interactions, les formats et les actions — le système de modules sémantiques

> **Ce que ce document est.** La **théorie** du **programme I** : comment Drave passe des surfaces
> linguistiques aux **surfaces de présentation** (les formats), aux **opérations** (les actions) et
> à l'**interaction** (le protocole d'état), avec la **RSN** pour type neutre et un **socle
> sémantique modulable** — le lien avec **Panini-FS**, qui n'est pas un projet de compression. La
> charte est [`programme-i.md`](../pilotage/programme-i.md), le plan détaillé
> [`plan-interactions.md`](../pilotage/plan-interactions.md), les contrats
> [`backlog/index.md`](../pilotage/backlog/index.md). **Illustration :** aucune n'est nécessaire —
> les tables portent le contrat.

## 1. Le problème : la langue n'est qu'une surface parmi d'autres

Drave a résolu, pour la **langue**, ce que la vision demande pour **tout** : une **surface**
(texte, notation, diagramme, interface, requête) devient une **RSN** (un corps canonique et typé,
une annotation hors empreinte), et c'est sur la RSN seule que la pensée opère — deux écritures du
même sens donnent le même corps, donc la même décision
([`modele-natif.md`](modele-na
… [11510 caractères tronqués]
  ```

- **bash** `{"command": "cat tools/interactions/capacites.json", "description": "Lire le registre des capacités"}`

  ```
{
 "schema": "drave.capacites",
 "version": 1,
 "capacites": [
  {
   "id": "morpion.jouer",
   "domaine": "morpion",
   "verbe": "jouer",
   "synonymes": ["placer", "coup", "play", "joue"],
   "cible": "^case:[0-8]$",
   "parametres": {},
   "preconditions": [
    {"code": "partie_en_cours", "description": "la partie n'est pas terminée"},
    {"code": "case_vide", "description": "la case cible est vide"}
   ],
   "effets": [
    {"code": "pose_symbole", "verifiable": true}
   ],
   "permissions": ["partie.jouer"],
   "confirmation": false,
   "idempotente": false,
   "annulable": true
  },
  {
   "id": "maths.calculer",
   "domaine": "maths",
   "verbe": "calculer",
   "synonymes": ["evaluer", "compute", "calc"],
   "cible": "^formule:.+$",
   "parametres": {},
   "preconditions": [
    {"code": "formule_valide", "description": "la formule est dans le sous-ensemble LaTeX lu"}
   ],
   "effets": [
    {"code": "resultat_calcule", "verifiable": true}
   ],
   "permissions": ["maths.calculer"],
   "confirmation": false,
   "idempotente": true,
   "annulable": false
  },
  {
   "id": "traduction.traduire",
   "domaine": "traduction",
   "verbe": "traduire",
   "synonymes": ["translate
… [688 caractères tronqués]
  ```

- **bash** `{"command": "for f in docs/pilotage/backlog/I01-formats.md docs/pilotage/backlog/I02-actions.md docs/pilotage/backlog/I03-interaction.md docs/pilotage/backlog/I06-socle-semantique.md; do echo \"=== $f\"; cat \"$f\"; done", "description": "Lire les fiches I01 I02 I03 I06"}`

  ```
=== docs/pilotage/backlog/I01-formats.md
# I01 — Contrat `BlocFormat` et registre des formats

> **Statut** : mesurée · **Priorité** : P0 · **Programme** : I · **Dépend de** : —
> **Ligne de roadmap** : I0.1 · **Résultat** : [`rapport-i01-formats.md`](../../../reports/rapport-i01-formats.md) — **4 formats** (ajout Markdown, A6), miroir **96/96**, invariance 24/24, sonde format 0,25, sonde classe 1,0, 6/6 refus
> **Résumé** : Faire d'un format de présentation une **surface** comme une langue : lire et rendre par un contrat unique, sans jamais mettre le format dans le corps de la RSN.
> **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)

## Le besoin

Aujourd'hui, chaque interface écrit son format à la main (grilles de jeux, notation canonique,
HTML, JSON d'annotation) : il n'y a pas de contrat commun pour **lire** une surface de présentation
et la **rendre** depuis une RSN, ni de registre qui déclare les formats disponibles. Le même sens
ne peut donc pas être prouvé invariant d'un format à l'autre — le pendant exact de ce que la RSN a
résolu pour les langues.

## Le contrat

| élément | c
… [16858 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import formats as F\nfrom tools.interactions.commun import empreinte\n# test HTML CR handling and detection ambiguity\ncorps={\"type\":\"document\",\"titre\":\"a\\rb\",\"paragraphes\":[\"x\\ry\"],\"liste\":[]}\nr=F.rendre(corps,\"html\")\nprint( … [1148 caractères tronqués]`

  ```
'<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>a\rb</title></head>\n<body>\n<h1>a\rb</h1>\n<p>x\ry</p>\n</body>\n</html>\n'
html CR ok? True {'type': 'document', 'titre': 'a\rb', 'paragraphes': ['x\ry'], 'liste': []}
detect html-> console-texte [{'format': 'console-texte', 'confiance': 0.95}, {'format': 'html', 'confiance': 0.9}, {'format': 'json-rsn', 'confiance': 0.0}, {'format': 'markdown', 'confiance': 0.0}]
detect json-> html [{'format': 'html', 'confiance': 0.9}, {'format': 'json-rsn', 'confiance': 0.85}, {'format': 'console-texte', 'confiance': 0.0}, {'format': 'markdown', 'confiance': 0.0}]
ISSUE json-rsn '<html>' miroir True det html [{'format': 'html', 'confiance': 0.9}, {'format': 'json-rsn', 'confiance': 0.85}, {'format': 'console-texte', 'confiance': 0.0}, {'format': 'markdown', 'confiance': 0.0}]
  ```

### 🤖 Assistant

⏵ Fuzz rapide des formats et des actions invalides pour repérer les cas réels.

- **bash** `{"command": "python3 - <<'PY'\nimport random, json\nfrom tools.interactions import formats as F\nfrom tools.interactions.query import *\nPY\npython3 - <<'PY'\nimport random, json\nfrom tools.interactions import formats as F\nfrom tools.interactions.commun import canon_json, empreinte\n\nPOOL = [\n   … [2920 caractères tronqués]`

  ```
bugs: 0
amb counts:
('json-rsn', 'html') 172 exemple 0 {'type': 'document', 'titre': '</body>', 'paragraphes': ['# titreéàü', 'ligne1\nligne2# x', '\xa0nbPARAGRAPHE: ya'], 'liste': ['| pipe |l1\r\nl2', 'ligne1\n<html>', '\xa0nb']}
('html', 'console-texte') 48 exemple 4 {'type': 'document', 'titre': 'ligne1\n<html>ligne1\nTITRE: piege', 'paragraphes': [], 'liste': ['<p>x</p>', 'ligne1\nligne2# xl1\nl2 &amp;']}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
ModuleNotFoundError: No module named 'tools.interactions.query'
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import actions as A\nsurfaces = [\n    (\"\", \"commande-console\"), (\"   \", \"commande-console\"), (\"'\", \"commande-console\"),\n    ('\"unterminated', \"commande-console\"), (\"jouer\", \"commande-console\"),\n    (\"jouer case:4 extra\",  … [1572 caractères tronqués]`

  ```
OK '' commande-console -> False FORMAT_ILLISIBLE
OK '   ' commande-console -> False FORMAT_ILLISIBLE
OK "'" commande-console -> False FORMAT_ILLISIBLE
OK '"unterminated' commande-console -> False FORMAT_ILLISIBLE
OK 'jouer' commande-console -> False FORMAT_ILLISIBLE
OK 'jouer case:4 extra' commande-console -> False FORMAT_ILLISIBLE
OK 'jouer case:4 =x' commande-console -> False FORMAT_ILLISIBLE
OK 'jouer case:4 a=' commande-console -> False PARAMETRE_INCONNU
OK 'jouer case:4 a=1 a=2' commande-console -> False PARAMETRE_INVALIDE
OK 'jouer case:4 a=1' commande-console -> False PARAMETRE_INCONNU
OK '{}' requete-http -> False FORMAT_ILLISIBLE
OK '[]' requete-http -> False FORMAT_ILLISIBLE
OK 'null' requete-http -> False FORMAT_ILLISIBLE
OK '{"verbe":1,"cible":"case:4"}' requete-http -> False FORMAT_ILLISIBLE
OK '{"verbe":"jouer","cible":"case:4","para requete-http -> False PARAMETRE_INVALIDE
OK '{"evenement":"autre","verbe":"jouer","c evenement-ui -> False FORMAT_ILLISIBLE
OK '{"evenement":"action","verbe":"jouer"," evenement-ui -> True morpion.jouer
OK 'jouer case:4' inconnu -> False FORMAT_ACTION_INCONNU
OK '' inconnu -> False FORMAT_ACTION_INCONNU
EXC interpreter 'jouer case:4' [] T
… [586 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import socle as S\nimport random\ns = S.Socle()\ntexts = [\"\", \"é\", \"😀\", \"a\\x00b\", \"a\\u200bb\", \"\\r\\n\", \"Le chat dort.\", \"Le chat dort à Paris.\", \"???\", \"x\"*300]\nfor t in texts:\n    try:\n        r = s.enregistrer(t)\n    … [378 caractères tronqués]`

  ```
REFUS '' {'code': 'TEXTE_INVALIDE', 'message': 'texte vide ou non textuel'}
OK 'é' fidele True patchs 1
OK '😀' fidele True patchs 1
OK 'a\x00b' fidele True patchs 3
OK 'a\u200bb' fidele True patchs 3
OK '\r\n' fidele True patchs 1
OK 'Le chat dort.' fidele True patchs 0
OK 'Le chat dort à Paris.' fidele True patchs 1
OK '???' fidele True patchs 0
OK 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxx fidele True patchs 1
  ```

### 🤖 Assistant

⏵ Rédaction de la suite de tests de propriétés déterministe.

