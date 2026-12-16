# Session DSH — relecture

- identifiant : `b1967b55-aaa0-4f59-9130-e1bbd3064dbf`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:18:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A30 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_adversarial.py` (unittest stdlib, français, déterministe, rapide <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (formats.py, actions.py, interaction.py, socle.py, tests existants si besoin).

Le test génère avec `random.Random(20261216)` :
1) ~300 chaînes/surfaces adversariales (très longues 5 000 car., Unicode aléatoire, octets nuls `\x00`, `\r\n`, guillemets, JSON tronqué `{"type":`, HTML malformé `<script>`, Markdown malformé `#`, `> `, `- `, chaînes vides, uniquement espaces, formats inconnus) et appelle `F.lire(s, fid)`, `F.miroir(s, fid)`, `F.detecte(s)` : AUCUNE exception ne doit sortir ; toujours une enveloppe dict avec `ok` booléen et `refus` nommé (code non vide) si `ok` est faux ; déterminisme (deux appels → même résultat canonique).
2) ~100 surfaces d'action aléatoires/invalides sur les 3 formats (`commande-console`, `requete-http`, `evenement-ui`) : `A.interpreter(surface, fmt)` ne lève jamais ; refus nommé si invalide ; déterminisme.
3) ~20 séquences aléatoires d'événements d'interaction (types valides/inconnus, surfaces aléatoires) sur une `Session()` fraîche : `evenement(evt)` ne lève jamais ; après un refus, l'état courant est inchangé (même empreinte) ; déterminisme d'une même séquence sur deux sessions.
4) ~10 textes adverses dans `Socle()` (Unicode, longueur 300, caractères de contrôle) : `enregistrer`/`decoder` ne lèvent pas, fidélité si ok, déterminisme.
Contrôles négatifs : vérifie au moins un cas où une entrée invalide rend bien un refus nommé et non un ok silencieux. Si tu trouves un vrai bug (exception non rattrapée, état modifié après refus, non-déterminisme), ne corrige pas le produit : donne entrée exacte/seed/attendu/obtenu et laisse le test échouer explicitement. Vérifie : `python3 -m unittest tools.tests.interactions.test_fuzz_adversarial -v`. Rends : nombre de cas, seed, temps, sortie exacte, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers cibles pour concevoir le test A30

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/tests/interactions/ 2>/dev/null", "description": "Check branch, status, and test dir"}`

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

- **glob** `{"pattern": "**/formats.py"}`

  ```
work/spikegpt/venv/lib/python3.13/site-packages/setuptools/config/_validate_pyproject/formats.py
work/venv-torch/lib/python3.13/site-packages/setuptools/config/_validate_pyproject/formats.py
tools/interactions/formats.py
  ```

- **glob** `{"pattern": "**/interactions/**/*.py"}`

  ```
tools/interactions/__init__.py
tools/interactions/commun.py
tools/interactions/sondes.py
tools/tests/interactions/__init__.py
tools/interactions/actions.py
tools/tests/interactions/test_actions.py
tools/tests/interactions/test_interaction.py
tools/interactions/interaction.py
tools/tests/interactions/test_cas_usage.py
tools/tests/interactions/test_executeur.py
tools/interactions/executeur.py
tools/tests/interactions/test_socle.py
tools/interactions/promotion.py
tools/tests/interactions/test_promotion.py
tools/tests/interactions/test_interfaces.py
tools/tests/interactions/test_natif_multisurface.py
tools/interactions/corpus_interactions.py
tools/tests/interactions/test_i07_robustesse.py
tools/tests/interactions/test_i10b.py
tools/tests/interactions/test_schemas_json.py
tools/tests/interactions/test_formats.py
tools/tests/interactions/test_modules.py
tools/tests/interactions/test_corpus_interactions.py
tools/interactions/natif_multisurface.py
tools/interactions/modules.py
tools/interactions/sessions.py
tools/tests/interactions/test_i12.py
tools/interactions/validation.py
tools/tests/interactions/test_validation_schemas.py
tools/interactions/drvm_modeles.py
tools/interactions/socle.py

… [377 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`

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
… [34154 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de `commun.py` et d'un test existant pour le style

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py", "limit": 120}`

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


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_proprietes_core.py — A20b : tests de propriétés du noyau interactions.
3: 
4: Propriétés visées (contrat réel des modules, sans dépendance externe) :
5: - actions : surfaces valides/invalides, refus nommés sans exception, cohérence
6:   corps/annotation, parité d'empreinte entre surfaces et synonymes ;
7: - socle : déterminisme (id/sha/corps), fidélité décodage, diff(x, x) vide,
8:   cohérence des patchs/candidats, refus nommés de dictionnaire/version ;
9: - interaction : rejeu déterministe, empreinte d'état final stable, refus sans
10:   effet sur l'état courant (hors transitions explicites du contrat), parents et
11:   statuts explicites, statuts terminaux qui ne repartent pas seuls.
12: 
13: Tout est déterministe : une graine fixe (random.Random(20261216)) décide de
14: l'ordre de parcours des cas. Aucun accès réseau, aucun fichier temporaire.
15: """
16: from __future__ import annotations
17: 
18: import copy
19: import hashlib
20: import json
21: import pathlib
22: import random
23: import re
24: import s
… [4055 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"CONFIRMATION_REFUSEE\\|BUDGET_DEPASSE\\|empreinte\\|refus\" tools/tests/interactions/test_proprietes_core.py | sed -n '1,120p'", "description": "Inspect existing property test handling of refusal state"}`

  ```
5:- actions : surfaces valides/invalides, refus nommés sans exception, cohérence
6:  corps/annotation, parité d'empreinte entre surfaces et synonymes ;
8:  cohérence des patchs/candidats, refus nommés de dictionnaire/version ;
9:- interaction : rejeu déterministe, empreinte d'état final stable, refus sans
35:from tools.interactions.commun import empreinte  # noqa: E402
132:# 12 surfaces invalides : chacune doit rendre un refus nommé, sans exception.
206:            empreintes = {}
211:                self.assertTrue(r["ok"], (action["nom"], fid, r.get("refus")))
212:                self.assertIsNone(r["refus"], (action["nom"], fid))
229:                self.assertEqual(r["empreinte"], empreinte(corps), (action["nom"], fid))
248:                    empreinte({"surface": surface}),
257:                empreintes[fid] = r["empreinte"]
259:                # idempotence : réinterpréter la même surface donne le même corps/empreinte
263:                self.assertEqual(r2["empreinte"], r["empreinte"], (action["nom"], fid))
266:                len(set(empreintes.values())), 1,
267:                f"parité des surfaces rompue pour {action['nom']} : {empreintes}",
271:    def test_synonymes_
… [3995 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/interactions/capacites.json && cat tools/interactions/dictionnaire.json | head -40", "description": "Read capacities and dictionary"}`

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
… [1093 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py", "offset": 470, "limit": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py</path>
<type>file</type>
<content>
470: 
471: 
472: def _demande_morpion(case: int = 4) -> dict:
473:     return {"type": "demande", "surface": f"jouer case:{case}",
474:             "format": "commande-console"}
475: 
476: 
477: def _demande_traduction() -> dict:
478:     return {
479:         "type": "demande",
480:         "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
481:         "format": "commande-console",
482:     }
483: 
484: 
485: def _candidats_clarification() -> list[dict]:
486:     ra = A.interpreter("jouer case:4", "commande-console")
487:     rb = A.interpreter("calculer formule:1/2+1/3", "commande-console")
488:     rt = A.interpreter(
489:         "traduire texte de=fr vers=en texte='Le chat dort.'", "commande-console"
490:     )
491:     for r in (ra, rb, rt):
492:         if not r["ok"]:
493:             raise AssertionError(f"candidat d'action invalide : {r.get('refus')}")
494:     return [ra, rb, rt]
495: 
496: 
497: class TestProprietesInteraction(unittest.TestCase):
498:     def _sequences(self) -> list[tuple[str, list[dict]]]:
499:       
… [8272 caractères tronqués]
  ```

