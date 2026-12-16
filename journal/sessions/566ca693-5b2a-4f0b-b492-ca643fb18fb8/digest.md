# Session DSH — relecture

- identifiant : `566ca693-5b2a-4f0b-b492-ca643fb18fb8`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:14:41
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A20b : créer UNIQUEMENT le fichier `tools/tests/interactions/test_proprietes_core.py` (unittest stdlib, français, déterministe, rapide <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche pas aux docs/journal/roadmap/en-cours/AGENTS ni aux fichiers d'autres sessions.

Lis seulement le nécessaire : `tools/interactions/actions.py` (APIs `A.interpreter(surface, format)` ; formats `commande-console`, `requete-http`, `evenement-ui` ; exemples `jouer case:4`, formules maths, traduction), `tools/interactions/socle.py` (APIs `Socle()`, `enregistrer(texte, langue=...)`, `decoder(objet_ou_id)`, `diff(a,b)`, `candidats()`, `versionner()` ; refus nommés), `tools/interactions/interaction.py` (`Session()`, `evenement(evt)` ; événements `demande`, `choix`, `confirmation`, `interruption`, `annulation` ; états avec `statut`, `parent`, `empreinte`).

Écris des tests de propriétés avec graines fixes (`random.Random(20261216)`) :
1) **Actions** : ~20 surfaces/actions déterministes valides et invalides (morpion, maths, traduction) : vérifie que les surfaces invalides rendent un refus nommé sans exception, que les surfaces valides ont un corps/annotation cohérents, et pour les actions représentables sur plusieurs surfaces (ex. `jouer case:4` en commande-console et requete-http) l'empreinte sémantique est identique quand le contrat le permet (vérifie d'abord le code/les tests `test_actions.py` ; ne force pas une propriété fausse).
2) **Socle** : ~25 textes déterministes variés (Unicode, ponctuation, mots inconnus) : même texte → même id/sha/corps (déterminisme), `decoder(enregistrer(t))` == t, `diff(x,x)` vide, patchs cohérents avec `candidats`, dictionnaire inconnu/version invalide refusés nommés.
3) **Interaction** : rejeu déterministe de séquences valides/refusées (demande → choix/confirmation/interruption/annulation) : même séquence → même empreinte d'état final ; un refus ne modifie pas l'état courant ; chaque état a un parent (sauf racine) et un statut explicite ; les statuts terminaux ne repartent pas sans événement valide (selon le contrat réel).
Adapte chaque propriété au contrat réel (lis les tests existants `test_actions.py`, `test_socle.py`, `test_interaction.py` si besoin ; ne recopie pas tout). Vérifie : `python3 -m unittest tools.tests.interactions.test_proprietes_core -v`. Si un vrai bug produit apparaît, ne le corrige pas : donne entrée/attendu/obtenu/seed. Rends : nombre de cas, seed, temps, sortie exacte, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Inspection du dépôt et des fichiers cibles interactions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && git status --short && ls tools/interactions/ && ls tools/tests/interactions/ 2>/dev/null", "description": "Vérifier branche, état et fichiers interactions"}`

  ```
s/v7
M  docs/pilotage/backlog/I06-socle-semantique.md
M  docs/pilotage/backlog/I09-natifs-multisurfaces.md
M  docs/pilotage/backlog/I10-interfaces.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/pilotage/roadmap.md
M  docs/produit/interactions.md
A  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/i09-drvm.json
A  reports/i10c-performance.json
M  reports/rapport-i01-formats.md
M  reports/rapport-i06-socle.md
M  reports/rapport-i09b-drvm.md
M  reports/rapport-i10-interfaces.md
A  reports/rapport-i10c-performance.md
A  tools/interactions/drvm_modeles.py
M  tools/interactions/formats.py
M  tools/interactions/socle.py
A  tools/interactions/validation.py
M  tools/interfaces/console.py
A  tools/interfaces/mesure_perf.py
M  tools/interfaces/vues/app.js
M  tools/interfaces/vues/index.html
M  tools/interfaces/vues/style.css
 M tools/n1_neural_rsn.py
A  tools/tests/interactions/test_console_etendue.py
A  tools/tests/interactions/test_integration_bout_en_bout.py
A  tools/tests/interactions/test_perf.py
A  tools/tests/interactions/test_socle_persistance.py
A  tools/
… [781 caractères tronqués]
  ```

- **glob** `{"pattern": "tools/**/test_actions.py"}`

  ```
tools/tests/interactions/test_actions.py
  ```

- **glob** `{"pattern": "tools/**/test_socle.py"}`

  ```
tools/tests/interactions/test_socle.py
  ```

- **glob** `{"pattern": "tools/**/test_interaction.py"}`

  ```
tools/tests/interactions/test_interaction.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interaction.py"}`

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
… [34154 caractères tronqués]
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

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/capacites.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/__init__.py"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/__init__.py</path>
<type>file</type>
<content>
1: """Tests du programme I (formats, actions, interaction, interfaces)."""

(End of file - total 1 lines)
</content>
  ```

### 🤖 Assistant

⏵ Vérification des comportements réels (refus, formats, états)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import actions as A, socle as S, interaction as I\nfrom tools.interactions.commun import empreinte\n\n# Actions probes\ncas = [\n    (\"voler case:0\", \"commande-console\"),\n    (\"jouer ca … [3788 caractères tronqués]`

  ```
'voler case:0' commande-console False ACTION_INCONNUE
'jouer case:9' commande-console False CIBLE_INVALIDE
'jouer case:' commande-console False CIBLE_INVALIDE
'traduire texte de=fr vers=en' commande-console False PARAMETRE_MANQUANT
'traduire texte de=fr vers=en texte=x mode=ma commande-console False PARAMETRE_INVALIDE
'jouer case:4 foo=1' commande-console False PARAMETRE_INCONNU
'jouer case:4' inconnu False FORMAT_ACTION_INCONNU
'{' requete-http False FORMAT_ILLISIBLE
'{"verbe":"jouer","cible":"case:4","x":1}' requete-http False FORMAT_ILLISIBLE
'{"evenement":"autre","verbe":"jouer","cible" evenement-ui False FORMAT_ILLISIBLE
'jouer' commande-console False FORMAT_ILLISIBLE
'jouer case:4 a' commande-console False FORMAT_ILLISIBLE
'jouer case:4 a=1 a=2' commande-console False PARAMETRE_INVALIDE
123 commande-console False FORMAT_ILLISIBLE
'[1,2]' requete-http False FORMAT_ILLISIBLE
'calculer formule:' commande-console False CIBLE_INVALIDE
'{"domaine":"inconnu","verbe":"jouer","cible" requete-http False ACTION_INCONNUE
valid commande-console True 14fe67a82f93f721c07ff195f0f2799dbbdf316eeafb23fb27c737707650c807 None
valid requete-http True 14fe67a82f93f721c07ff195f0f2799dbbdf316eeafb23f
… [1024 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du fichier de tests de propriétés (actions, socle, interaction)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py", "content": "#!/usr/bin/env python3\n\"\"\"test_proprietes_core.py — A20b : tests de propriétés du noyau interactions.\n\nPropriétés visées (contrat réel des modules, sans dépendance exte … [38726 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_core.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests de propriétés avec chronométrage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f '\\nTEMPS_REEL=%e s' python3 -m unittest tools.tests.interactions.test_proprietes_core -v", "description": "Exécuter les tests de propriétés"}`

  ```
[stderr]
test_surfaces_invalides_refus_nommes_sans_exception (tools.tests.interactions.test_proprietes_core.TestProprietesActions.test_surfaces_invalides_refus_nommes_sans_exception) ... ok
test_surfaces_valides_coherentes_et_parite (tools.tests.interactions.test_proprietes_core.TestProprietesActions.test_surfaces_valides_coherentes_et_parite) ... ok
test_synonymes_meme_empreinte_sur_trois_formats (tools.tests.interactions.test_proprietes_core.TestProprietesActions.test_synonymes_meme_empreinte_sur_trois_formats) ... ok
test_etats_parents_statuts_et_empreintes (tools.tests.interactions.test_proprietes_core.TestProprietesInteraction.test_etats_parents_statuts_et_empreintes) ... ok
test_refus_au_milieu_ne_change_pas_empreinte_finale (tools.tests.interactions.test_proprietes_core.TestProprietesInteraction.test_refus_au_milieu_ne_change_pas_empreinte_finale) ... ok
test_refus_sans_effet_sur_etat_courant (tools.tests.interactions.test_proprietes_core.TestProprietesInteraction.test_refus_sans_effet_sur_etat_courant) ... ok
test_refus_transitions_explicites_du_contrat (tools.tests.interactions.test_proprietes_core.TestProprietesInteraction.test_refus_transitions_explicites_du_contrat) ...
… [823 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification déterminisme (hash seed) et propreté du dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONHASHSEED=1 python3 -m unittest tools.tests.interactions.test_proprietes_core -q && PYTHONHASHSEED=999 python3 -m unittest tools.tests.interactions.test_proprietes_core -q && git status --short tools/tests/interactions/test_prop … [173 caractères tronqués]`

  ```
?? tools/tests/interactions/test_proprietes_core.py
[stderr]
----------------------------------------------------------------------
Ran 11 tests in 0.057s

OK
----------------------------------------------------------------------
Ran 11 tests in 0.061s

OK
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A20b terminée — fichier créé UNIQUEMENT : `tools/tests/interactions/test_proprietes_core.py` (aucun autre fichier modifié, aucun commit).\n\nSeed : `GRAINE = 20261216` (`random.Random(20261216)` recréé par test, ordre des cas d … [3726 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Mission A20b terminée

Fichier créé uniquement : `tools/tests/interactions/test_proprietes_core.py` (aucun autre fichier modifié, aucun commit).

- **Seed** : `20261216` (`random.Random(20261216)`, recréé par test)
- **Cas** : 8 actions valides × 3 surfaces = 24 surfaces valides + 12 surfaces invalides + 3 paires de synonymes ; 25 textes socle ; 10 séquences d'interaction, 18 scénarios de refus sans effet, 2 transitions-refus explicites du contrat, 4 scénarios d'états, statuts terminaux et invariance d'empreinte.
- **Temps** : 0,062 s pour 11 tests (0,16 s réels avec `/usr/bin/time`).
- **Vérification** : `python3 -m unittest tools.tests.interactions.test_proprietes_core -v` → `Ran 11 tests in 0.062s` / `OK`. Déterminisme confirmé aussi avec `PYTHONHASHSEED=1` et `999`.
- **Bugs produit** : aucun. Deux nuances du contrat réel sont testées explicitement plutôt que contredites : `CONFIRMATION_REFUSEE` et `BUDGET_DEPASSE` créent un nouvel état (`ouvert` / `epuise`), et sur `epuise` une annulation reste refusée en `BUDGET_DEPASSE` sans réouverture.
- **Sortie exacte** : les 11 tests `... ok`, puis `----------------------------------------------------------------------`, `Ran 11 tests in 0.062s`, `OK`.

Résultat envoyé à l'agent parent `e860c41f-001c-405e-9c7f-5fa3ae4d492b`.

