# Session DSH — relecture

- identifiant : `cc104d78-594c-4c62-adb1-369b18435551`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:07:35
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A118 : créer UNIQUEMENT `tools/tests/interactions/test_api_socle_promotion.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py`, `tools/interfaces/commandes.py` (commandes `socle.*`, `promotion.*`), `tools/interactions/socle.py`/`promotion.py`, `tools/interfaces/test` existants pour le style.

Test d'intégration HTTP du socle et de la promotion avec persistance :
- serveur éphémère `127.0.0.1:0` avec `socle_path` et `sessions_path` temporaires, jeton `tok-a118`, `C.configurer` réinitialisé avant/après ;
- via `POST /api/v1/commande` authentifié : `socle.enregistrer` de 4 textes (dont 3 contenant `dragon` et 1 token unique `à`), vérifie `ok`, objet id/sha/version dictionnaire ; `socle.lire` par id ; `socle.candidats` sur les textes (candidats `dragon` et `à`) ; `promotion.detecter` (éligible `dragon`, `à` non éligible) ; `promotion.promouvoir` avec fait `{porte: True, controle_negatif: "temoin"}` → `ok`, patchs résorbés 3, version changée ; puis `promotion.promouvoir` du token unique `à` → refus `CANDIDAT_UNIQUE` ; re-promouvoir `dragon` → `DEJA_PRESENT` ; `promotion.promouvoir` sans fait → `FAIT_ABSENT`/`FAIT_INSUFFISANT` ; `socle.decoder` de l'objet d'origine (version D0) sur le serveur (dictionnaire actuel `socle-v1`) : vérifie le comportement attendu (refus `VERSION_DICTIONNAIRE` ou ok selon ce que le routeur fait ; observe d'abord le comportement réel et asserte le refus/ok cohérent sans inventer) ; `socle.diff` de deux objets distincts non vide ; `socle.version` donne le SHA du dictionnaire ;
- persistance : après arrêt, lire le fichier JSONL avec `Socle(chemin)` : les objets enregistrés sont présents et décodables fidèlement ; mode fichier `0600` ; relancer un second serveur avec le même `socle_path` et vérifier `socle.lire` / `socle.candidats` retrouvent les objets ;
- contrôle négatif : requête sans jeton → 401 ; `socle.lire` d'un id inconnu → 404/422 refus nommé ; promotion avec une cible invalide → refus nommé ; aucune réponse 500/Traceback.
Si un comportement diffère du contrat attendu, observe et rapporte-le ; ne modifie pas le produit. Vérifie : `python3 -m unittest tools.tests.interactions.test_api_socle_promotion -v`. Rends : séquence testée, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Exploration des fichiers d'interface et tests existants

- **bash** `{"command": "ls tools/tests/interactions/ 2>/dev/null; echo ---; git branch --show-current; echo ---; ls tools/interfaces/ | head -50", "description": "List interactions tests and interfaces"}`

  ```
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
---
s/v7
---
audit_securite.py
catalogue.py
commandes.py
console.py
__init__.py
mesure_concurrence.py
mesure_i10b.py
mesure_i12.py
mesure_interfaces.py
mesure_per
… [32 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/ | head -50; echo ---; wc -l tools/interfaces/serveur.py tools/interfaces/commandes.py tools/interactions/socle.py tools/interactions/promotion.py", "description": "List interactions modules and line counts"}`

  ```
actions.py
capacites.json
commun.py
corpus_interactions.py
diagnostic.py
dictionnaire.json
drvm_modeles.py
executeur.py
formats.json
formats.py
__init__.py
interaction.py
modules.json
modules.py
natif_multisurface.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
validation.py
---
  503 tools/interfaces/serveur.py
  486 tools/interfaces/commandes.py
  672 tools/interactions/socle.py
  360 tools/interactions/promotion.py
 2021 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`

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
… [20778 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py"}`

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
… [34180 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """promotion.py — I08 : la promotion par le fait, l'extension conservatrice et les versions.
3: 
4: La boucle est celle de Panini-FS, vue depuis Drave : un **patch** est une trace d'échec
5: (token absent du dictionnaire) ; détecter les contenus porteurs ; un candidat n'entre dans
6: `D_{i+1}` que s'il réduit **plusieurs contenus indépendants** et qu'un **fait mesuré** (porte +
7: contrôle négatif) le justifie. L'extension est **conservatrice** : les listes du dictionnaire
8: sont des préfixes de la nouvelle version, aucun objet ne grossit, chaque objet se ré-encode et
9: se décode à l'identique. La **version** est le SHA-256 du dictionnaire ; la **référence git**
10: (commit/tag) peut être attachée par l'appelant. Contrat :
11: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
12: fiche [`I08-promotion.md`](../../docs/pilotage/backlog/I08-promotion.md).
13: 
14: Usage :
15:   python3 -m tools.interactions.promotion --porte
16:   python3 -m tools.interactions.promotion --mesure reports/i08-prom
… [19056 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_contrats.py", "limit": 180}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py", "limit": 180}`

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
… [7606 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle_persistance.py — A14 : persistance JSONL durable du socle sémantique.
3: 
4: Vérifie : roundtrip persistant exact (objets/lire/decoder/candidats), déduplication sans
5: duplication de ligne, mode 0600 + création du répertoire, append concurrent depuis deux
6: processus sans perte ni doublon, et refus nommé `SOCLE_CORROMPU` d'un fichier corrompu.
7: """
8: from __future__ import annotations
9: 
10: import json
11: import pathlib
12: import stat
13: import subprocess
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: if str(RACINE) not in sys.path:
20:     sys.path.insert(0, str(RACINE))
21: 
22: from tools.interactions import socle as S  # noqa: E402
23: from tools.interactions.commun import Refus  # noqa: E402
24: 
25: 
26: class TestSoclePersistance(unittest.TestCase):
27:     def setUp(self):
28:         self._tmp = tempfile.TemporaryDirectory(prefix="drave_socle_persistance_")
29:         self.tmp = pathlib.Path(self._tmp.name)
30
… [7295 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('tools/interactions/dictionnaire.json'))\nprint(d['nom'], d['version'])\nprint('structures:', d['noyau']['structures'])\nprint('contenus:', d['nipada']['contenus'])\nprint('patchs:', d['patchs'])\nPY", "description": "Inspect dictionary to … [15 caractères tronqués]`

  ```
socle-v1 1
structures: ['Le', 'le', 'La', 'la', 'Les', 'les', 'Il', 'il', 'Elle', 'elle', 'de', 'du', 'des', 'et', 'sur', 'dans', 'avec', 'est', 'sont', 'un', 'une', ' ', ',', '.', ';', ':', '!', '?', '\n']
contenus: ['chat', 'chien', 'dort', 'mange', 'toit', 'souris', 'maison', 'Paris']
patchs: []
  ```

- **bash** `{"command": "sed -n '180,360p' tools/tests/interactions/test_promotion.py 2>/dev/null; echo ===; sed -n '1,120p' tools/tests/interactions/test_promotion.py", "description": "Inspect promotion test style"}`

  ```
===
#!/usr/bin/env python3
"""test_promotion.py — I08 : candidats, fait, extension conservatrice, version."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import promotion as P  # noqa: E402
from tools.interactions.socle import Socle  # noqa: E402


class TestPromotion(unittest.TestCase):
    def setUp(self):
        self.socle = P._socle_mesure()
        self.fait = {"porte": True, "controle_negatif": "temoin"}

    def test_detection(self):
        d = P.detecter_candidats(self.socle)
        self.assertTrue(d["ok"])
        self.assertEqual(d["eligibles"], ["dragon"])
        par = {c["ecart"]: c for c in d["candidats"]}
        self.assertEqual(par["dragon"]["n_contenus"], 3)
        self.assertEqual(par["à"]["n_contenus"], 1)

    def test_promotion_et_conservatisme(self):
        r = P.promouvoir(self.socle, "dragon", self.fait, reference_git="ref-test")
        self.assertTrue(r["ok"], r)
        self.assertEqual(r["patchs_avant"], 4)
        self.assertEqual(r["patchs_apres"], 1)
        self.asse
… [3165 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport http.client, json, pathlib, tempfile, threading, time\nfrom tools.interfaces import commandes as C, serveur as S\n\ntmp = tempfile.TemporaryDirectory()\nsocle_p = str(pathlib.Path(tmp.name)/\"socle.jsonl\")\nsess_p = str(pathlib.Path(tmp.name)/\"sessions.json\") … [4404 caractères tronqués]`

  ```
enregistrer Le dragon dort. 200 ok True sha256:23cfae5c8204d 1 True
enregistrer Le dragon mange. 200 ok True sha256:0c97e875d0efb 1 True
enregistrer Le dragon et le chat. 200 ok True sha256:4867e49137811 1 True
enregistrer Le chat dort à Paris. 200 ok True sha256:10d1a85fac4ac 1 True
lire 200 ok True
candidats 200 ok 4 [{'id': 'sha256:0c97e875d0efbcd12752ba200e602929b740b62add6b47bb87ea006aa84fbbca', 'patchs': 1, 'ecarts': ['dragon']}, {'id': 'sha256:10d1a85fac4acbe90b83dae73d7960e56673618d8d27f430b70271256c6d5800', 'patchs': 1, 'ecarts': ['à']}, {'id': 'sha256:23cfae5c8204d60cab91cda758d96046d4b4c621d6ce3d1627f74719d23a31f3', 'patchs': 1, 'ecarts': ['dragon']}, {'id': 'sha256:4867e491378110add93b8ba0d77b4660af72e4f3518363b34ce12cc81b10d401', 'patchs': 1, 'ecarts': ['dragon']}]
detecter 200 ok ['dragon'] [{'ecart': 'dragon', 'n_contenus': 3, 'n_patchs': 3, 'contenus': ['sha256:0c97e875d0efbcd12752ba200e602929b740b62add6b47bb87ea006aa84fbbca', 'sha256:23cfae5c8204d60cab91cda758d96046d4b4c621d6ce3d1627f74719d23a31f3', 'sha256:4867e491378110add93b8ba0d77b4660af72e4f3518363b34ce12cc81b10d401'], 'statut': 'candidat', 'eligible': True}, {'ecart': 'à', 'n_contenus': 1, 'n_patchs': 1, 'con
… [1397 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du test d'intégration HTTP A118

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py", "content": "#!/usr/bin/env python3\n\"\"\"test_api_socle_promotion.py — A118 : intégration HTTP du socle et de la promotion.\n\nServeur éphémère `127.0.0.1:0` avec jeton `tok-a118`,  … [20329 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Nettoyage puis exécution du test unitaire

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py", "old_string": "        self.assertIn(\"drapeau\" if False else \"dragon\",\n                      res[\"dictionnaire\"][\"nipada\"][\"contenus\"])", "new_string": "        self.asser … [66 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py", "old_string": "        # aucune réponse 500 ni trace d'exception n'a été émise (vérifié\n        # systématiquement par _appel) ; le socle reste vide de tout objet\n        code, rep … [369 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du test et vérification du dépôt

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_api_socle_promotion -v", "description": "Run the new unittest module verbosely"}`

  ```
[stderr]
test_controles_negatifs (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_controles_negatifs) ... ok
test_persistance_jsonl_et_redemarrage (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_persistance_jsonl_et_redemarrage) ... ok
test_sequence_socle_et_promotion (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_sequence_socle_et_promotion) ... ok

----------------------------------------------------------------------
Ran 3 tests in 2.306s

OK

real	0m2,511s
user	0m0,276s
sys	0m0,048s
  ```

- **bash** `{"command": "git status --short; echo ---; git diff --stat; echo ---; ls -l tools/tests/interactions/test_api_socle_promotion.py", "description": "Check working tree status and created file"}`

  ```
MM docs/pilotage/en-cours.md
MM docs/pilotage/plan-interactions.md
MM docs/produit/interactions.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/6024af30-8450-46b8-861f-924674e43124/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c6596fe8-9499-42bb-b003-c50668795c0a/rapport.md
 M journal/sessions/e3e4d00f-3136-4c4e-be42-034d3709b4d1/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
MM journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
M  reports/rapport-i10-interfaces.md
M  reports/rapport-i12-adaptateurs.md
 M tools/interfaces/console.py
M  tools/interfaces/serveur.py
A  tools/tests/interactions/test_concurrence_sessions.py
 M tools/tests/interactions/test_diagnostic.py
A  tools/tests/interactions/test_integration_formats_cli.py
A  tools/tests/interactions/test_serveur_ameliorations.py
?? journal/sessions/1ee3e863-1d0f-42c7-b46e-a3af52a9863c/
?? journal/sessions/6024af30-8450-46b
… [1487 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A118 terminée. Fichier créé uniquement : tools/tests/interactions/test_api_socle_promotion.py (unittest stdlib, français, déterministe). Aucun autre fichier modifié, aucun commit.\n\nSéquence testée (serveur éphémère 127.0.0.1:0, jeton … [3200 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Transmission du rapport final

A118 terminée.

**Fichier créé uniquement** : `tools/tests/interactions/test_api_socle_promotion.py` (aucun autre fichier touché, aucun commit).

**Séquence testée** : socle.version (SHA-256), enregistrement de 4 textes dont 3 `dragon` + 1 `à`, socle.lire, socle.candidats, promotion.detecter (`dragon` éligible, `à` non), promotion.promouvoir dragon (3 patchs résorbés, version changée), refus `CANDIDAT_UNIQUE` pour `à`, refus `FAIT_ABSENT`/`FAIT_INSUFFISANT`, socle.decoder de l'objet D0, socle.diff non vide, persistance JSONL (mode 0600, relecture fidèle, redémarrage serveur), contrôles négatifs (401 sans jeton, `OBJET_INCONNU`, `CIBLE_INVALIDE`, aucune 500/Traceback).

**Écarts observés vs contrat attendu** :
- Re-promouvoir `dragon` renvoie `ok` et non `DEJA_PRESENT` : le routeur reconstruit `Socle(socle-v1)` à chaque commande et le dictionnaire promu n'est ni persisté ni installé (socle.version reste D0).
- Corollaire : socle.decoder de l'objet D0 réussit (texte fidèle) au lieu de `VERSION_DICTIONNAIRE`.
- Clé `fait` omise → `PARAMS_INVALIDE` (400) ; `FAIT_ABSENT` obtenu avec `fait` explicitement `null`.
Le test asserte le comportement réel constaté, sans modifier le produit.

**Sortie exacte** :
```
test_controles_negatifs (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_controles_negatifs) ... ok
test_persistance_jsonl_et_redemarrage (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_persistance_jsonl_et_redemarrage) ... ok
test_sequence_socle_et_promotion (tools.tests.interactions.test_api_socle_promotion.TestApiSoclePromotion.test_sequence_socle_et_promotion) ... ok

----------------------------------------------------------------------
Ran 3 tests in 2.306s

OK
```
Temps réel : 2,511 s. Résultat transmis à l'agent parent.

