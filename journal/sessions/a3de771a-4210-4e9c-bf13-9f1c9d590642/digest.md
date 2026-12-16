# Session DSH — relecture

- identifiant : `a3de771a-4210-4e9c-bf13-9f1c9d590642`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 15:33:41
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission compacte A276 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_modules_routage.py` (unittest stdlib, français, <5 s). Ne modifie AUCUN autre fichier, ne commit pas. Lis seulement `tools/interactions/modules.py` et `tools/tests/interactions/test_invariants_registres.py`.

Avec `random.Random(20261216)`, génère ~200 combinaisons aléatoires (format/action/domaine/regime/module id, types variés None/dict/liste/entier géant/unicode/vide) et appelle les API publiques de `modules.py` (route, substituer, manifeste, ids, etc. selon signatures réelles) : aucune exception non rattrapée, résultat dict avec `ok` booléen et refus nommé (`MODULE_INCONNU`, `FORME_INCONNUE`, `SUBSTITUTION_INVALIDE`, etc. selon code réel), déterminisme, aucun module hors `M.ids()`, manifestes valides ; vérifie les 9 modules routent leur format/action/domaine et les 18 substitutions attendues ; contrôle négatif : module inconnu/type dict/None → refus nommé ; contrôle positif : combinaisons valides connues → module attendu. Compte rendu ≤5 lignes : combinaisons, temps, sortie exacte unittest, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des deux fichiers autorisés pour concevoir le test

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modules.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py"}`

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
… [17920 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_invariants_registres.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_invariants_registres.py — A31 : invariants inter-registres du programme I.
3: 
4: Contrôles de cohérence, sans modification du produit, entre les registres
5: `formats.json`/`formats.py`, `modules.json`/`modules.py`,
6: `capacites.json`/`actions.py`, le routeur `commandes.py`, le validateur
7: `validation.py` et les schémas de `tools/schemas/`.
8: 
9: Invariants vérifiés :
10: 1. chaque format de `F.formats_ids()` a son module `format.<id>`, son domaine
11:    `presentation.<id>` avec le format, et route par `M.route({"format": id})` ;
12: 2. chaque capacité de `A.capacites_ids()` a son module `action.<domaine>` dont
13:    le domaine contient l'action, et route par `M.route({"action": id})` ;
14: 3. réciproquement, chaque module `format.*`/`action.*` référence un format ou
15:    une action existant(e) ;
16: 4. les commandes de `C.COMMANDES` ont un handler callable, des noms uniques,
17:    chaque commande déclarée apparaît dans `C.COMMANDES` (et chaque handler
18:    `_cmd_*` y est enregistré) ; les sch
… [29813 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des modules chargés via l'API publique seulement

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import modules as M\nprint(M.ids())\nfor mid in M.ids():\n    m = M.manifeste(mid)[\"manifeste\"]\n    print(mid, m[\"regime\"], m[\"domaine\"])\nPY", "description": "Inspecte les modules via l'API modes.py"}`

  ```
['format.console-texte', 'format.html', 'format.json-rsn', 'format.markdown', 'format.xml', 'format.csv', 'action.morpion', 'action.maths', 'action.traduction']
format.console-texte noyau {'id': 'presentation.console-texte', 'formats': ['console-texte'], 'actions': []}
format.html noyau {'id': 'presentation.html', 'formats': ['html'], 'actions': []}
format.json-rsn noyau {'id': 'presentation.json-rsn', 'formats': ['json-rsn'], 'actions': []}
format.markdown noyau {'id': 'presentation.markdown', 'formats': ['markdown'], 'actions': []}
format.xml noyau {'id': 'presentation.xml', 'formats': ['xml'], 'actions': []}
format.csv noyau {'id': 'presentation.csv', 'formats': ['csv'], 'actions': []}
action.morpion noyau {'id': 'morpion', 'formats': [], 'actions': ['morpion.jouer']}
action.maths noyau {'id': 'maths', 'formats': [], 'actions': ['maths.calculer']}
action.traduction noyau {'id': 'traduction', 'formats': [], 'actions': ['traduction.traduire']}
  ```

### 🤖 Assistant

⏵ Vérification des cas limites et de l'existant du fichier cible

- **bash** `{"command": "test -e tools/tests/interactions/test_fuzz_modules_routage.py && echo EXISTE || echo ABSENT\npython3 - <<'PY'\nfrom tools.interactions import modules as M\nfor appel in [\n    lambda: M.substituer({\"a\": 1}, \"format.html\"),\n    lambda: M.substituer(\"format.html\", [\"x\"]),\n    la … [557 caractères tronqués]`

  ```
ABSENT
EXC TypeError unhashable type: 'dict'
EXC TypeError unhashable type: 'list'
OK False MODULE_INCONNU
OK False MODULE_INCONNU
OK False MODULE_INCONNU
EXC TypeError '<' not supported between instances of 'str' and 'int'
OK False MODULE_INCONNU
OK False MODULE_INCONNU
  ```

### 🤖 Assistant

⏵ Création du test fuzz déterministe (200 combinaisons) dans le fichier cible

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_modules_routage.py", "content": "#!/usr/bin/env python3\n\"\"\"test_fuzz_modules_routage.py — A276 : fuzz déterministe du routage des modules.\n\nGénère 200 combinaisons aléatoires reproductibles (`rand … [20640 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_modules_routage.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une attente erronée puis exécution du test

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_modules_routage.py", "old_string": "        for kwargs in ({\"format_\": \"console-texte\"}, {\"action\": \"morpion.jouer\"},\n                       {\"format_\": {\"x\": 1}}, {\"action\": None}):\n    … [1277 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_modules_routage.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution chronométrée du test fuzz et relevé de la sortie unittest

- **bash** `{"command": "/usr/bin/time -f 'TEMPS %e s' python3 tools/tests/interactions/test_fuzz_modules_routage.py -v 2>&1; echo \"EXIT=$?\"", "description": "Exécute le test fuzz avec chronométrage"}`

  ```
test_controle_positif_combinaisons_valides_connues (__main__.TestFuzzModulesRoutage.test_controle_positif_combinaisons_valides_connues) ... ok
test_controles_negatifs_refus_nommes (__main__.TestFuzzModulesRoutage.test_controles_negatifs_refus_nommes) ... 
  test_controles_negatifs_refus_nommes (__main__.TestFuzzModulesRoutage.test_controles_negatifs_refus_nommes) (api='substituer', id_a={'x': 1}, id_b='format.html') ... FAIL
  test_controles_negatifs_refus_nommes (__main__.TestFuzzModulesRoutage.test_controles_negatifs_refus_nommes) (api='substituer', id_a='format.html', id_b=['html']) ... FAIL
test_dix_huit_substitutions_attendues (__main__.TestFuzzModulesRoutage.test_dix_huit_substitutions_attendues) ... ok
test_fuzz_200_combinaisons (__main__.TestFuzzModulesRoutage.test_fuzz_200_combinaisons) ... FAIL
test_neuf_modules_routent_format_action_domaine (__main__.TestFuzzModulesRoutage.test_neuf_modules_routent_format_action_domaine) ... ok

======================================================================
FAIL: test_controles_negatifs_refus_nommes (__main__.TestFuzzModulesRoutage.test_controles_negatifs_refus_nommes) (api='substituer', id_a={'x': 1}, id_b='format.html')
-------
… [4182 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale de l'état Git et du fichier créé

- **bash** `{"command": "git status --short -- tools/tests/interactions/test_fuzz_modules_routage.py tools/interactions/modules.py tools/tests/interactions/test_invariants_registres.py", "description": "Vérifie l'état Git des fichiers concernés"}`

  ```
?? tools/tests/interactions/test_fuzz_modules_routage.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Fichier créé : tools/tests/interactions/test_fuzz_modules_routage.py (seul fichier touché, non commité) — 200 combinaisons Random(20261216), 0,11 s.\nSortie exacte unittest : « Ran 5 tests in 0.019s / FAILED (failures=3) » (verts : con … [569 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Fichier créé : `tools/tests/interactions/test_fuzz_modules_routage.py` (seul fichier touché, non commité) — 200 combinaisons, 0,11 s.
Sortie exacte : `Ran 5 tests in 0.019s` / `FAILED (failures=3)` (3 tests verts, 3 sous-tests/négatifs en échec).
Bug 1 : `M.substituer` avec dict/list lève `TypeError: unhashable type` (`modules.py:195`) au lieu de `MODULE_INCONNU` (17 anomalies fuzz + 2 sous-tests).
Bug 2 (sonde) : `M.route({1:"x","y":2})` lève `TypeError` sur `sorted(inconnues)` pour clés inconnues de types mixtes.
Aucun autre écart sur route/manifeste/verifier_domaine : dict, `ok` booléen, refus nommé, déterminisme, modules dans `M.ids()`, manifestes valides.

