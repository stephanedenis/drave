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

### 🤖 Assistant

⏵ Prototypage rapide du fuzz pour repérer d'éventuels bugs réels

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport random, json, traceback\nfrom tools.interactions import formats as F, actions as A, interaction as I, socle as S\n\nGRAINE=20261216\nrng=random.Random(GRAINE)\ndef uni(rng,n):\n    out=[]\n    ranges=[(0,0xD7 … [6733 caractères tronqués]`

  ```
F ok 1008 fail 0
A ok 168 fail 0
I ok 20 fail 0
FAIL S AssertionError AssertionError() 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'
FAIL S AssertionError AssertionError() '𤱈\U000a4426\U0003e036\U000e17f0𨾱\U000ec489\U000ae0a5\U0010073c\U00018e66\U000702d3\U000331a7\U000c9626\U0008cc2c𨭢\U0010ab25\U000466ba\U00100d80\U00054722\U00086010\U000bf359\U0003a8df\U000f0e61\U00090f9f鹍\U00078661\U000c7a69\U000acabe\U000b68b8\U0003a7b5\U00082bf7\U000ed5f5\U000bbab8\U0005a92e\U0010bd7d\U000d9465\U000927d3\U00011259\U000d4348\U000137db𨐷\U0006880a\U00085419◆ᐃ𩣁\U0008eb39\U0005e360𫹊繁\U000fdc39𠕺\U000812bf\U000a21d3\U000b38ca\U0010e4ba𤟽\U000cd79e\U0004397a\U000a6649\U000eae79'
FAIL S AssertionError AssertionError() '\x00\x01\x02'
FAIL S AssertionError AssertionError() 'Le chat\x00 dort.'
FAIL S AssertionError AssertionError() '\r\n\t\x0b\x0c'
FAIL S AssertionError AssertionError() 'Le chat dort.'
FAIL S AssertionError AssertionError() 'chatchatchatchatchatchatchatchatchatchatchatchatchatchatchat'
FAIL S AssertionError AssertionError() 'éééééééééééééééééééééééééééééééééééééééééééééééééééééééééééé'
FAIL S AssertionError AssertionError() '\u200f\u202é\u200f\u202é\u200f\u202é\u200f\u2
… [227 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport random, json\nfrom tools.interactions import socle as S\nrng=random.Random(20261216)\ndef uni(rng,n):\n    out=[]\n    for _ in range(n):\n        while True:\n            cp=rng.randint(0,0x10FFFF)\n         … [1129 caractères tronqués]`

  ```
'aaaaaaaaaaaaaaaaaaaa' ok True same_fresh True fidelity True dec_det True refus None
'𧀿\U000e0f81\U00068df8\U0010e164\U000fe323\U000f3ff3\U000510f0\U0008046a🪻\U00019f2f\U000ed6fb\U00101a90\U0009deb7\U000d2803\U000a0c0c\U00010b95\U000dcc60\U000df7d1\U00046c10\U000b0f2c' ok True same_fresh True fidelity True dec_det True refus None
'\x00\x01\x02' ok True same_fresh True fidelity True dec_det True refus None
'Le chat\x00 dort.' ok True same_fresh True fidelity True dec_det True refus None
'\r\n\t\x0b\x0c' ok True same_fresh True fidelity True dec_det True refus None
'Le chat dort.' ok True same_fresh True fidelity True dec_det True refus None
'chatchatchatchatchat' ok True same_fresh True fidelity True dec_det True refus None
'éééééééééééééééééééé' ok True same_fresh True fidelity True dec_det True refus None
'\u200f\u202é\u200f\u202é\u200f\u202é\u200f\u202é\u200f\u202é\u200f\u202é\u200f\u202e' ok True same_fresh True fidelity True dec_det True refus None
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import formats as F, actions as A\nfor s in [\"[\"*100, \"[\"*2000, \"[\"*5000, '{\"a\":'*1500, \"{\"*5000]:\n    for name, fn in [(\"lire\", lambda: F.lire(s,\"json-rsn\")), (\"miroir\", lam … [386 caractères tronqués]`

  ```
lire 100 ok False FORMAT_ILLISIBLE
miroir 100 ok False FORMAT_ILLISIBLE
action-http 100 ok False FORMAT_ILLISIBLE
lire 2000 ok False FORMAT_ILLISIBLE
miroir 2000 ok False FORMAT_ILLISIBLE
action-http 2000 ok False FORMAT_ILLISIBLE
lire 5000 ok False FORMAT_ILLISIBLE
miroir 5000 ok False FORMAT_ILLISIBLE
action-http 5000 ok False FORMAT_ILLISIBLE
lire 7500 ok False FORMAT_ILLISIBLE
miroir 7500 ok False FORMAT_ILLISIBLE
action-http 7500 ok False FORMAT_ILLISIBLE
lire 5000 ok False FORMAT_ILLISIBLE
miroir 5000 ok False FORMAT_ILLISIBLE
action-http 5000 ok False FORMAT_ILLISIBLE
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import formats as F, actions as A\nfor n in (100, 500, 1000, 2000):\n    s=\"[\"*n + \"]\"*n\n    for name, fn in [(\"lire\", lambda: F.lire(s,\"json-rsn\")), (\"miroir\", lambda: F.miroir(s, … [400 caractères tronqués]`

  ```
lire 100 ok False FORMAT_ILLISIBLE
miroir 100 ok False FORMAT_ILLISIBLE
action-http 100 ok False FORMAT_ILLISIBLE
detecte 100 ok True None
lire 500 ok False FORMAT_ILLISIBLE
miroir 500 ok False FORMAT_ILLISIBLE
action-http 500 ok False FORMAT_ILLISIBLE
detecte 500 ok True None
lire 1000 ok False FORMAT_ILLISIBLE
miroir 1000 ok False FORMAT_ILLISIBLE
action-http 1000 ok False FORMAT_ILLISIBLE
detecte 1000 ok True None
lire 2000 ok False FORMAT_ILLISIBLE
miroir 2000 ok False FORMAT_ILLISIBLE
action-http 2000 ok False FORMAT_ILLISIBLE
detecte 2000 ok True None
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import formats as F, actions as A\ns='{\"type\":\"document\",\"titre\":\"t\",\"paragraphes\":[' + '1'*5000 + '],\"liste\":[]}'\nfor name, fn in [(\"lire\", lambda: F.lire(s,\"json-rsn\")), (\ … [527 caractères tronqués]`

  ```
EXC lire ValueError Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() t
EXC miroir ValueError Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() t
EXC action-http ValueError Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() t
detecte ok True None
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"4300\\|int_max_str\\|5000\\|MaxStrDigits\\|huge\" tools/tests/interactions tools/interactions | head -40", "description": "Search existing tests for huge integer handling"}`

  ```
tools/tests/interactions/test_perf.py:18:BORNE_MS = 5000.0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfrom tools.interactions import formats as F, actions as A\nfor s in ['{\"type\":' + '9'*5000, '{\"type\":' + '9'*4992, '{\"a\":' + '1'*5000, '\"' + '9'*5000, '9'*5000, '[' + '9'*5000]:\n    try:\n       … [305 caractères tronqués]`

  ```
EXC lire 5008 '{"type":9999' ValueError Exceeds the limit (4300 digits) for integer string conversio
EXC lire 5000 '{"type":9999' ValueError Exceeds the limit (4300 digits) for integer string conversio
EXC lire 5005 '{"a":1111111' ValueError Exceeds the limit (4300 digits) for integer string conversio
lire 5001 "9999999 ok False FORMAT_ILLISIBLE
EXC lire 5000 '999999999999' ValueError Exceeds the limit (4300 digits) for integer string conversio
EXC lire 5001 '[99999999999' ValueError Exceeds the limit (4300 digits) for integer string conversio
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i07_robustesse.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i07_robustesse.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_i07_robustesse.py — A3/I07 : 60 docs, 3 classes, 5 folds, seuils pré-enregistrés."""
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
13: from tools.interactions import corpus_interactions as C  # noqa: E402
14: 
15: 
16: class TestRobustesseI07(unittest.TestCase):
17:     def test_corpus_robuste_deterministe(self):
18:         a = C.documents_formats_robustes(60)
19:         b = C.documents_formats_robustes(60)
20:         self.assertEqual(a, b)
21:         self.assertEqual(len(a), 60)
22:         self.assertEqual(len({d["_classe"] for d in a}), 3)
23:         self.assertEqual(len({d["_fold"] for d in a}), 5)
24:         for f in range(5):
25:             self.assertEqual(sum(1 for d in a if d["_fold"] == f), 12)
26: 
27:     def test_mesure_robuste(self):
28:         m = C.mesurer_robustesse()
29:         self.assertEqual(m["n_
… [1121 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py", "offset": 125, "limit": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py</path>
<type>file</type>
<content>
125:         "attendu": {
126:             "domaine": "traduction", "verbe": "traduire", "cible": "texte",
127:             "parametres": {"de": "en", "vers": "fr", "texte": "The cat sleeps."},
128:         },
129:     },
130: ]
131: 
132: # 12 surfaces invalides : chacune doit rendre un refus nommé, sans exception.
133: SURFACES_INVALIDES = [
134:     ("verbe_inconnu", "voler case:0", "commande-console", "ACTION_INCONNUE"),
135:     ("cible_morpion_hors_borne", "jouer case:9", "commande-console", "CIBLE_INVALIDE"),
136:     ("cible_maths_vide", "calculer formule:", "commande-console", "CIBLE_INVALIDE"),
137:     ("parametre_manquant", "traduire texte de=fr vers=en", "commande-console",
138:      "PARAMETRE_MANQUANT"),
139:     ("parametre_hors_enum",
140:      "traduire texte de=fr vers=en texte=x mode=magique", "commande-console",
141:      "PARAMETRE_INVALIDE"),
142:     ("parametre_inconnu", "jouer case:4 foo=1", "commande-console", "PARAMETRE_INCONNU"),
143:     ("format_action_inconnu", "jouer case:4", "inconnu", "FORMAT_ACTION_INCONNU"),
1
… [8141 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du test fuzz adversarial dans un nouveau fichier

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_adversarial.py", "content": "#!/usr/bin/env python3\n\"\"\"test_fuzz_adversarial.py — A30 : fuzz adversarial déterministe des interactions.\n\nGraine unique et fixe : ``random.Random(20261216)``. Chaque … [39389 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_adversarial.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de la suite de tests avec chronométrage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f \"\\nTEMPS_REEL=%es\" python3 -m unittest tools.tests.interactions.test_fuzz_adversarial -v 2>&1", "description": "Run new adversarial fuzz test suite", "timeoutMs": 120000}`

  ```
test_entrees_invalides_refus_nommes_et_non_silencieux (tools.tests.interactions.test_fuzz_adversarial.TestControlesNegatifs.test_entrees_invalides_refus_nommes_et_non_silencieux) ... ok
test_100_surfaces_action_adversariales (tools.tests.interactions.test_fuzz_adversarial.TestFuzzActions.test_100_surfaces_action_adversariales) ... FAIL
test_controle_positif_action (tools.tests.interactions.test_fuzz_adversarial.TestFuzzActions.test_controle_positif_action) ... ok
test_300_surfaces_adversariales (tools.tests.interactions.test_fuzz_adversarial.TestFuzzFormats.test_300_surfaces_adversariales) ... FAIL
test_controles_positifs_formats (tools.tests.interactions.test_fuzz_adversarial.TestFuzzFormats.test_controles_positifs_formats) ... ok
test_20_sequences_evenements_adversariaux (tools.tests.interactions.test_fuzz_adversarial.TestFuzzInteraction.test_20_sequences_evenements_adversariaux) ... FAIL
test_controle_positif_interaction (tools.tests.interactions.test_fuzz_adversarial.TestFuzzInteraction.test_controle_positif_interaction) ... ok
test_10_textes_adverses (tools.tests.interactions.test_fuzz_adversarial.TestFuzzSocle.test_10_textes_adverses) ... ok
test_controle_positif_socle (tools
… [4356 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction des compteurs et de l'entrée exacte de la séquence fautive

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport random\nfrom tools.tests.interactions import test_fuzz_adversarial as T\nrng=random.Random(T.GRAINE)\ncas_f=T._surfaces_adverses(rng)\nrng=random.Random(T.GRAINE)\ncas_a=T._surfaces_action_adverses(rng)\nrng= … [1133 caractères tronqués]`

  ```
surfaces formats: 300
surfaces actions: 100
sequences: 20 evenements total: 138
textes socle: 10
seq11 evt8 keys: dict_keys(['type', 'surface', 'format', 'domaine'])
seq11 evt8 type: demande format: requete-http domaine: traduction
seq11 evt8 surface len: 4505
prefix: '{"verbe":"jouer","cible":' queue: '9999}'
is expected construction: True
seq11 events:
0 {'type': 'inconnu'}
1 {'type': ''}
2 {'type': 'interruption'}
3 {'type': 'confirmation', 'confirme': False}
4 {'type': 'inconnu'}
5 demande requete-http 2 '# '
6 {'type': 'inconnu'}
7 {'type': 'annulation'}
8 demande requete-http 4505 '{"verbe":"jouer","ci'
  ```

### 🤖 Assistant

⏵ Amélioration des messages d'échec pour rendre l'entrée exacte

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_adversarial.py", "old_string": "def _apercu(texte: str, limite: int = 140) -> str:\n    \"\"\"Représentation lisible d'une entrée, complète si elle est courte.\"\"\"\n    if len(texte) <= limite:\n      … [1343 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_adversarial.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/tests/interactions/test_fuzz_adversarial.py\")\ns = p.read_text(encoding=\"utf-8\")\nremplacements = [\n    (\n        '''                    erreurs.append(\n                … [6600 caractères tronqués]`

  ```
ok 12 remplacements
  ```

### 🤖 Assistant

⏵ Relance de la suite pour capturer la sortie exacte finale

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f \"\\nTEMPS_REEL=%es\" python3 -m unittest tools.tests.interactions.test_fuzz_adversarial -v 2>&1", "description": "Run final adversarial fuzz test suite", "timeoutMs": 120000}`

  ```
test_entrees_invalides_refus_nommes_et_non_silencieux (tools.tests.interactions.test_fuzz_adversarial.TestControlesNegatifs.test_entrees_invalides_refus_nommes_et_non_silencieux) ... ok
test_100_surfaces_action_adversariales (tools.tests.interactions.test_fuzz_adversarial.TestFuzzActions.test_100_surfaces_action_adversariales) ... FAIL
test_controle_positif_action (tools.tests.interactions.test_fuzz_adversarial.TestFuzzActions.test_controle_positif_action) ... ok
test_300_surfaces_adversariales (tools.tests.interactions.test_fuzz_adversarial.TestFuzzFormats.test_300_surfaces_adversariales) ... FAIL
test_controles_positifs_formats (tools.tests.interactions.test_fuzz_adversarial.TestFuzzFormats.test_controles_positifs_formats) ... ok
test_20_sequences_evenements_adversariaux (tools.tests.interactions.test_fuzz_adversarial.TestFuzzInteraction.test_20_sequences_evenements_adversariaux) ... FAIL
test_controle_positif_interaction (tools.tests.interactions.test_fuzz_adversarial.TestFuzzInteraction.test_controle_positif_interaction) ... ok
test_10_textes_adverses (tools.tests.interactions.test_fuzz_adversarial.TestFuzzSocle.test_10_textes_adverses) ... ok
test_controle_positif_socle (tools
… [4918 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état Git et des fichiers touchés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git diff --stat", "description": "Check working tree changes and untracked test file"}`

  ```
M docs/implantation/modele-natif-3-niveaux.md
MM docs/pilotage/en-cours.md
 M docs/pilotage/natif-plan.md
M  docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap.md
M  docs/produit/interactions.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/7ff42ada-3e95-4bf3-a686-d97ec80115fc/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/b1967b55-aaa0-4f59-9130-e1bbd3064dbf/digest.md
 M journal/sessions/b1967b55-aaa0-4f59-9130-e1bbd3064dbf/rapport.md
 M journal/sessions/d32a2556-e116-413f-9113-81a5217c62fe/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/INDEX.md
 M reports/README.md
M  reports/rapport-i10-interfaces.md
 M reports/rapport-n1-neural.md
 M tools/n1_neural_rsn.py
A  tools/tests/interactions/test_invariants_registres.py
A  tools/tests/interactions/test_ui_exemples.py
 M tools/tests/test_n1_neural_rsn.py
?? reports/i10d-concurrence.json
?? reports/n1-neural-naturel.json
?? reports/rapport-i10d-concurrence.md
?? reports/rapport-n1-neural-naturel.md
?? t
… [1286 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent puis synthèse finale

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A30 terminée. Fichier créé : tools/tests/interactions/test_fuzz_adversarial.py (seul fichier touché par moi ; aucun commit).\n\nSeed : random.Random(20261216) (générateur neuf par test).\nCas générés :\n- formats : 300 surfaces … [3464 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Synthèse finale de la mission A30

## Fichier créé
`tools/tests/interactions/test_fuzz_adversarial.py` — seul fichier créé/modifié par moi, aucun commit, aucun autre fichier touché.

## Volumétrie et seed
- **Seed** : `random.Random(20261216)` (générateur neuf par test, déterministe).
- **Formats** : 300 surfaces adversariales exactement (7 très longues 5 000 caractères, 110 Unicode aléatoire valide, 20 `\x00`, 20 `\r\n`, 20 guillemets/échappements, 30 JSON tronqué, 30 HTML malformé, 30 Markdown malformé, 10 console malformée, 20 formats inconnus, 3 vides/espaces) ; `F.lire`, `F.miroir`, `F.detecte` × 2 appels chacune.
- **Actions** : 100 surfaces aléatoires/invalides (24 explicites + 25 console + 25 HTTP + 26 UI), × 2 appels.
- **Interaction** : 20 séquences aléatoires, **138 événements**, rejouées sur deux `Session()` fraîches.
- **Socle** : 10 textes adverses (Unicode, longueur 300, contrôles, patchs).
- **Contrôles négatifs** : 11 cas avec code de refus attendu ; contrôles positifs formats/actions/interaction/socle.

## Temps
`Ran 9 tests in 0.261s` (0,37 s réel).

## Sortie exacte (résumé fidèle de la commande)
`python3 -m unittest tools.tests.interactions.test_fuzz_adversarial -v` → **6 ok, 3 FAIL**, code retour 1 :

- `TestControlesNegatifs...` : ok
- `TestFuzzActions::test_100_surfaces_action_adversariales` : **FAIL** — 1 anomalie / 100
- `TestFuzzActions::test_controle_positif_action` : ok
- `TestFuzzFormats::test_300_surfaces_adversariales` : **FAIL** — 2 anomalies / 300
- `TestFuzzFormats::test_controles_positifs_formats` : ok
- `TestFuzzInteraction::test_20_sequences_evenements_adversariaux` : **FAIL** — 1 anomalie / 20
- `TestFuzzInteraction::test_controle_positif_interaction` : ok
- `TestFuzzSocle::test_10_textes_adverses` : ok
- `TestFuzzSocle::test_controle_positif_socle` : ok

## Bug réel trouvé (non corrigé, conformément à la consigne)
Cause unique : `json.loads()` lève un `ValueError` nu (limite Python de 4 300 chiffres pour `int(str)`) et non `JSONDecodeError` sur un entier de plus de 4 300 chiffres. `formats.JsonRsn.lire` et `actions._json_objet` ne rattrapent que `JSONDecodeError` ; `Session.evenement` ne rattrape que `Refus` → l'exception remonte.

1. **Formats** — `lire` ET `miroir` :
   - Entrée exacte : `'{"type":' + '9' * 4992` (longueur 5 000), `fid='json-rsn'`, seed `20261216`, cas `long_5000_json_tronque_entier_geant`
   - Attendu : enveloppe dict, `ok` booléen, refus nommé si faux, aucune exception
   - Obtenu : `ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 4992 digits`

2. **Actions** — `A.interpreter` :
   - Entrée exacte : `'{"verbe":"jouer","cible":' + '9' * 5000 + '}'` (longueur 5 026), `format='requete-http'`, seed `20261216`, cas `http_aleatoire_24`
   - Attendu : enveloppe avec refus nommé (cible non textuelle), aucune exception
   - Obtenu : `ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits`

3. **Interaction** — `Session.evenement` :
   - Entrée exacte : séquence 11, position 8, `{'type': 'demande', 'surface': '{"verbe":"jouer","cible":' + '9' * 4479 + '}', 'format': 'requete-http', 'domaine': 'traduction'}`, seed `20261216`
   - Attendu : aucune exception, enveloppe avec refus nommé
   - Obtenu : `ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 4479 digits`

Aucun autre bug détecté : déterminisme OK partout, empreinte d'état inchangée après tous les refus, état complet inchangé hors transitions explicites du contrat (`CONFIRMATION_REFUSEE`, `BUDGET_DEPASSE`), fidélité et déterminisme du `Socle` OK.

