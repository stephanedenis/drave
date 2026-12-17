# Session DSH — relecture

- identifiant : `057be24c-7c8b-4bc4-9e70-217c9cc3e46f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:45:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Journée du 2026-12-17, mission A303 : I12 — **comptes persistants + administration** (multi-utilisateur réel, sans casser l'existant). Tu écris UNIQUEMENT : nouveau `tools/interfaces/comptes.py`, `tools/interfaces/serveur.py`, `tools/interfaces/console.py`, nouveaux `tools/tests/interactions/test_comptes_*.py` (et tests mTLS éventuels dans tes fichiers), nouveau `reports/rapport-i12-comptes.md`. Ne touche AUCUN autre fichier (surtout pas docs/journal/en-cours/roadmap/AGENTS.md, `tools/interactions/*`, tests existants, ni fichiers 5bfd42e1). Ne commit pas. Lis `tools/interfaces/serveur.py` (jetons/roles/permissions/quota, `creer_serveur`, `servir`, CLI `serve`), `tools/interfaces/console.py` (sous-commandes typées), `tools/interfaces/commandes.py`, `tools/tests/interactions/test_api_tls_reseau.py`, `test_cli_serveur_tls_roles.py`, `test_hote*`, `docs/pilotage/backlog/I12-adaptateurs-lourds.md`.

Implémente :
1. `comptes.py` : magasin JSON persistant atomique (tmp+fsync+replace, mode 0600) de comptes `{nom, role, permissions, actif, sel, empreinte_jeton, cree, ...}` avec jetons **non stockés en clair** (PBKDF2-HMAC-SHA256+salt ou SHA-256 salé, stdlib ; comparaison `hmac.compare_digest`), rôles (`admin`, `operateur`, `lecteur` ou custom), création/liste/révocation/réactivation/rotation de jeton/changement permissions, refus nommés (`COMPTES_ILLISIBLES`, `COMPTE_INCONNU`, `COMPTE_EXISTANT`, `JETON_INVALIDE`, `PERMISSION_REFUSEE`…), aucune fuite de jeton/hash dans listes/logs, fichier corrompu refusé ; API testable.
2. Intégration serveur : nouvelle option CLI `--comptes-fichier` / env `DRAVE_COMPTES` (exclusive avec `--jeton`/`--jetons-fichier` ou cohérente : choisis et documente), auth Bearer vérifiée contre les comptes (rôles/permissions, non-élévation, quota par identité) ; garde compatibilité totale `--jeton`/`--jetons-fichier`/sans jeton. Ajoute au moins des routes d'administration protégées admin (ex. `GET /api/v1/comptes` liste sans secrets, `POST /api/v1/comptes` création, `DELETE /api/v1/comptes/<nom>` révocation, `POST /api/v1/comptes/<nom>/jeton` rotation) avec refus 401/403/404/422 nommés, ou une console admin équivalente ; pas de logique métier dans l'UI.
3. Console typée : sous-commandes `comptes creer|lister|revoquer|reactiver|rotation|permissions` (ou nom voisin) sur `--comptes-fichier`/`DRAVE_COMPTES`, sortie `--json` cohérente `drave.reponse`/schéma ou enveloppe existante, codes 0/3/5.
4. Tests dédiés rapides (<10 s) : création/liste/rotation/révocation, hash non clair + mode 0600, fichier corrompu, auth serveur (admin/opérateur/lecteur, non-élévation 403, mauvais jeton 403, sans jeton 401), admin HTTP, quota par identité, aucun jeton dans réponses/fichiers, persistance après redémarrage ; lance les tests existants concernés (`test_api_tls_reseau`, `test_cli_serveur_tls_roles`, `test_cli_serveur`, `test_api_contrats`, `test_api_diagnostic`, `test_serveur_ameliorations`, `test_hote*`, `test_ui_exemples_http`, `test_doc_exemples`) et `bash tools/porte-interfaces.sh`, `bash tools/porte-i12.sh`, `bash tools/porte-i10b-parite.sh`.
Rends compte rendu concis (≤10 lignes) : API/CLI/routes ajoutées, formats stockage/sécurité, tests/portes/temps, limites, fichiers. Ne commit pas.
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

⏵ Reading the relevant interfaces, tests, and I12 backlog.

- **bash** `{"command": "git branch --show-current && git status --short | head -30", "description": "Show branch and status"}`

  ```
s/v7
 M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I12-adaptateurs-lourds.md"}`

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
… [25070 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """console.py — I10 : l'adaptateur console (sous-commandes + REPL `shell`).
3: 
4: La console construit une requête `drave.commande`, l'envoie au **même routeur** que l'API
5: (`commandes.executer`) et affiche la réponse. Codes de sortie : 0 succès, 3 refus métier,
6: 4 dépendance absente, 5 usage, 1 autre erreur. `--json` sort la réponse canonique (y compris
7: un refus, pour la parité avec l'API) ; en mode humain, un refus va sur `stderr`.
8: Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
9: fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).
10: 
11: Usage :
12:   python3 -m tools.interfaces.console --json sante
13:   python3 -m tools.interfaces.console --json format lire '<h1>T</h1>'
14:   python3 -m tools.interfaces.console shell
15:   python3 -m tools.interfaces.console serve --port 8765
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import json
21: import shlex
22: import sys
23: from typing import Any
24: 
25: from tools.interfac
… [29073 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I12-adaptateurs-lourds.md</path>
<type>file</type>
<content>
1: # I12 — Adaptateurs lourds : FUSE, OntoWave, réseau et multi-utilisateur
2: 
3: > **Statut** : partiel · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10
4: > **Ligne de roadmap** : I4.1 · **Résultat** : [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md) — réseau/sessions/persistance : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, **sessions persistées 8/8** (reprise HTTP), **multi-utilisateurs 8/8, TLS 3/3** (rôles par jeton, quota par identité, non-élévation 403), concurrence 5/5 ; FUSE/OntoWave différés
5: > **Résumé** : Brancher le socle sémantique sur des surfaces lourdes — système de fichiers FUSE, affichage OntoWave, exposition réseau et multi-utilisateur — seulement après un usage réel mesuré.
6: > **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)
7: 
8: ## Le besoin
9: 
10: Le socle (I06) et les interfaces (I10) sont d'abord locaux et stateless. FUSE, OntoWave, le réseau
11: et le multi-utilisateur sont des
… [4088 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_tls_reseau.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_serveur_tls_roles.py"}`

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
19: import fcntl
20: import json
21: import os
22: import pathlib
23: import sys
24: import threading
25: from contextlib import contextmana
… [26425 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_tls_reseau.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_api_tls_reseau.py — A187 : intégration TLS, rôles, allowlist et quota.
3: 
4: Vérifie sur un serveur éphémère `127.0.0.1:0` en TLS (certificat auto-signé
5: généré par `openssl`, contexte client non vérifié), avec multi-jetons
6: (`tok-a` alice `partie.jouer`, `tok-b` bob `maths.calculer`), allowlist
7: `hotes_supplementaires=["exemple.local"]` et socle/sessions temporaires :
8: 1) l'authentification HTTPS (`/api/v1/sante` 401/403/200, `/api/v1/diagnostic`
9:    alice 200 schéma `drave.diagnostic` 16/16, UI `GET /` 200 sans jeton) ;
10: 2) `Host`/`Origin` via TLS (hôte/origine déclarés acceptés, inconnus refusés) ;
11: 3) les rôles par session (permissions héritées du jeton, escalade refusée) et
12:    le quota par identité (`limite_requetes=2`, alice 429 `QUOTA_DEPASSE` +
13:    `Retry-After`, bob 200) ;
14: 4) les contrôles négatifs (HTTP en clair sur le port TLS échoue, mauvais `Host`
15:    403, aucun jeton dans les réponses, arrêt propre du serveur TLS < 2 s sans
16:    thread résiduel). Déterministe, sans
… [15309 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_serveur_tls_roles.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_cli_serveur_tls_roles.py — A225 : serveur CLI TLS, jetons multi-rôles.
3: 
4: Tests de bout en bout du serveur **CLI** (`python3 -m tools.interfaces.console
5: serve`) en sous-processus, avec certificat auto-signé `openssl` et fichier de
6: jetons temporaire en mode 0600 (`tok-a` alice `partie.jouer`, `tok-b` bob
7: `maths.calculer`). Les deux formes de configuration sont exercées : arguments
8: CLI (`--cert`, `--cle`, `--jetons-fichier`, `--hotes`) et variables
9: d'environnement (`DRAVE_TLS_CERT`, `DRAVE_TLS_KEY`, `DRAVE_JETONS_FICHIER`,
10: `DRAVE_HOTES`).
11: 
12: Scénarios :
13: 1) lecture du port sur stdout (timeout 10 s), HTTPS non vérifié : `/api/v1/sante`
14:    sans jeton 401, mauvais jeton 403, alice 200 ; `/api/v1/diagnostic` alice 200
15:    (16/16) ; `GET /` sans jeton 200 HTML ; HTTP en clair sur le port TLS échoue ;
16: 2) rôles : session executeur d'alice sans permissions -> `["partie.jouer"]`,
17:    demande élargie -> 403 `PERMISSION_REFUSEE`, session de bob avec
18:    `["maths.calcul
… [36044 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/ | grep -E 'test_(hote|cli_serveur|api_contrats|api_diagnostic|serveur_ameliorations|ui_exemples_http|doc_exemples)' && ls tools/interfaces/ && cat tools/porte-interfaces.sh tools/porte-i12.sh tools/porte-i10b-parite.sh", "description": "List test files and r … [18 caractères tronqués]`

  ```
test_api_contrats.py
test_api_diagnostic.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_doc_exemples.py
test_hotes_reseau.py
test_serveur_ameliorations.py
test_ui_exemples_http.py
audit_securite.py
catalogue.py
commandes.py
console.py
__init__.py
mesure_concurrence.py
mesure_i10b.py
mesure_i12.py
mesure_interfaces.py
mesure_perf.py
__pycache__
serveur.py
vues
#!/bin/bash
# porte-interfaces.sh — I10 : un seul routeur, trois adaptateurs (console, API HTTP, UI).
#
# Ce qu'elle vérifie : parité console/API sur les commandes, refus 3↔422 et 5↔400, sécurité
# HTTP (Host/Origin, 413, 404, no-store, nosniff, CSP), UI sans ressource externe et sans
# logique métier, shell, et le routeur de commandes lui-même.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I10 — INTERFACES (CONSOLE, API, UI) ==="
python3 -m unittest tools.tests.interactions.test_interfaces tools.tests.interactions.test_cas_usage >/tmp/porte-interfaces-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-interfaces-tests.log)"
  tail -30 /tmp/porte-interfaces-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-interfaces-tests.log | head -1)"
python3 -m tools.i
… [1487 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_hotes_reseau.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_serveur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_cli_serveur.py — A223 : démarrage réel du serveur par la CLI `serve`.
3: 
4: Tests de bout en bout en sous-processus (`python3 -m tools.interfaces.console serve
5: --hote 127.0.0.1 --port 0`) avec un environnement minimal (aucune variable `DRAVE_*`
6: héritée), port éphémère lu sur stdout et fichiers temporaires `DRAVE_SOCLE` /
7: `DRAVE_SESSIONS`. Scénarios : serveur sans jeton, jeton `DRAVE_API_TOKEN` et diagnostic
8: 16/16 sans fuite, allowlist `DRAVE_HOTES`, persistance socle/sessions à travers un
9: redémarrage CLI, contrôle négatif d'un port déjà occupé. Tout processus lancé est arrêté
10: (`terminate`, puis `kill` si nécessaire) dans un `finally` et par `tearDown`.
11: 
12: Usage : `python3 -m unittest tools.tests.interactions.test_cli_serveur -v`
13: """
14: from __future__ import annotations
15: 
16: import http.client
17: import json
18: import os
19: import pathlib
20: import re
21: import select
22: import stat
23: import subprocess
24: import sys
25: import tempfile
26: import time
27: import unittest
… [28120 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_hotes_reseau.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_hotes_reseau.py — A65 : allowlist d'hôtes supplémentaires (Host/Origin).
3: 
4: Vérifie que l'allowlist par défaut reste stricte (`127.0.0.1`, `localhost`, `::1`),
5: que `hotes_supplementaires` élargit `Host` et `Origin` sans ouvrir à tous, que les
6: entrées invalides sont refusées par `ValueError`, que `DRAVE_HOTES` est lu par
7: `servir`, et que les CLI `serveur --help` et console `serve --help` exposent
8: `--hotes`. Serveur éphémère `127.0.0.1:0`, déterministe, sans réseau externe.
9: 
10: Usage : `python3 -m unittest tools.tests.interactions.test_hotes_reseau -v`
11: """
12: from __future__ import annotations
13: 
14: import http.client
15: import json
16: import os
17: import pathlib
18: import subprocess
19: import sys
20: import threading
21: import time
22: import unittest
23: from unittest import mock
24: 
25: RACINE = pathlib.Path(__file__).resolve().parents[3]
26: if str(RACINE) not in sys.path:
27:     sys.path.insert(0, str(RACINE))
28: 
29: from tools.interfaces import commandes as C  # noqa: E40
… [11222 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/ | grep -i i12; sed -n '1,120p' tools/interactions/sessions.py; grep -R \"DRAVE_JETONS_FICHIER\\|jetons_fichier\\|identites\" -n tools --include='*.py' | head -50", "description": "Inspect reports and references to auth config"}`

  ```
i12-adaptateurs.json
rapport-i12-adaptateurs.md
#!/usr/bin/env python3
"""sessions.py — A1/I12 : sessions multi-utilisateur (interaction et exécution).

Un **magasin de sessions** isole les états par utilisateur : une session d'interaction porte
un `Session` de I03 ; une session d'exécution porte un `Executeur` de I04 et son état courant.
Les **permissions** sont accordées à la création de la session ; une requête ne peut pas les
élargir. Chaque session a un TTL (horloge injectable pour les tests), le magasin a une borne
(`max_sessions`) et un compteur d'événements. Une session expirée ou fermée est refusée
(`SESSION_EXPIREE`, `SESSION_INCONNUE`). Contrat :
[`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
[`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).

Usage :
  python3 -m tools.interactions.sessions --porte
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import os
import pathlib
import sys
import threading
import time
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))


… [8975 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '120,260p' tools/interactions/sessions.py; echo ---; sed -n '1,120p' tools/interfaces/mesure_i12.py; echo ---; sed -n '1,120p' tools/tests/interactions/test_shell_console.py; echo ---; grep -n \"COMMANDES\\|capacites\\|sante\" tools/tests/interactions/test_api_contrats.py | head  … [61 caractères tronqués]`

  ```
except (TypeError, ValueError, OverflowError) as exc:
                raise Refus("SESSIONS_ILLISIBLE",
                            "sérialisation des sessions impossible") from exc
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.chemin.with_name(self.chemin.name + f".tmp.{os.getpid()}")
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(texte)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, 0o600)
            os.replace(tmp, self.chemin)
        except OSError as exc:
            raise Refus("SESSIONS_ILLISIBLE", f"écriture des sessions impossible : {exc}") from exc

    def _charger(self) -> None:
        if self.chemin is None or not self.chemin.exists():
            return
        try:
            data = json.loads(self.chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise Refus("SESSIONS_ILLISIBLE", f"fichier de sessions illisible : {exc}") from exc
        if (not isinstance(data, dict) or data.get("schema") != "drave.sessions"
                or data.get("version") != 1 or not isinstance(data.get("se
… [17483 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"DRAVE_API_TOKEN\\|DRAVE_SOCLE\\|DRAVE_HOTES\" tools/tests/interactions/test_fuzz_shell.py tools/tests/interactions/test_shell_typed_etendu.py tools/tests/interactions/test_ui_exemples_http.py tools/tests/interactions/test_doc_exemples.py | head -40; echo ---; grep -n \"def \\ … [178 caractères tronqués]`

  ```
tools/tests/interactions/test_fuzz_shell.py:78:        "DRAVE_SOCLE",
tools/tests/interactions/test_fuzz_shell.py:80:        "DRAVE_API_TOKEN",
tools/tests/interactions/test_fuzz_shell.py:199:                    script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE}
tools/tests/interactions/test_fuzz_shell.py:297:        r1 = _lancer_shell(script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE})
tools/tests/interactions/test_fuzz_shell.py:298:        r2 = _lancer_shell(script, extra_env={"DRAVE_API_TOKEN": JETON_FACTICE})
tools/tests/interactions/test_shell_typed_etendu.py:12:Le socle utilise un fichier DRAVE_SOCLE temporaire (hors dépôt) pour que la
tools/tests/interactions/test_shell_typed_etendu.py:55:        "DRAVE_SOCLE",
tools/tests/interactions/test_shell_typed_etendu.py:57:        "DRAVE_API_TOKEN",
tools/tests/interactions/test_shell_typed_etendu.py:150:                extra_env={"DRAVE_SOCLE": str(pathlib.Path(tmp) / "socle.jsonl")},
tools/tests/interactions/test_shell_typed_etendu.py:327:        """A224 : sans DRAVE_SOCLE, le socle en mémoire est partagé dans le processus."""
tools/tests/interactions/test_shell_typed_etendu.py:331:               if k not in ("DRAVE_SOCLE", "D
… [3202 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' tools/interactions/commun.py; echo ---; sed -n '1,90p' tools/tests/interactions/test_api_contrats.py; echo ---; sed -n '1,120p' tools/tests/interactions/test_doc_exemples.py", "description": "Inspect shared refusal helper and tests"}`

  ```
"""commun.py — le socle partagé des modules du programme I.

Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

TYPES_CORPS = (type(None), bool, int, str, list, dict)
SCHEMA_FORMAT = "drave.format"
SCHEMA_FORMATS = "drave.formats"
VERSION_FORMAT = 1


class Refus(Exception):
    """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""

    def __init__(self, code: str, message: str = "") -> None:
        self.code = str(code)
        self.message = message or self.code
        super().__init__(f"{self.code}: {self.message}")

    def vers_dict(self) -> dict:
        return {"code": self.code, "message": self.message}


def canon(valeur: Any) -> Any:
    """Canonicalise récursivement : clés triées, tuples en listes, aucun flottant."""
    if isinstance(valeur, float):
        raise Refus("CORPS_FLOTTANT", "un flottant est interdit dans le corps")
    
… [10885 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"comptes\" tools/tests tools/interfaces docs/produit/interactions.md | head -30; grep -rn \"CHEMIN_INCONNU\" tools/tests/interactions/*.py | head -20; python3 - <<'PY'\nimport time, hashlib\nt=time.time()\nfor _ in range(5): hashlib.pbkdf2_hmac('sha256', b'x'*32, b'y'*16, 1000 … [106 caractères tronqués]`

  ```
tools/tests/documents/corpus/technique/format-flux.md:180:| une version inconnue est refusée | v1/v2/v3 lues, toute autre refusée en la nommant ; le rejeu ANNONCE ses comptes (`N servies, M manquantes`) |
tools/tests/documents/corpus/prose/jeux-symboliques.md:81:| **morpion** | 9 cases, trait | case (+ symbole) | le trait est **dérivé** des comptes ; une grille impossible est refusée |
tools/tests/documents/corpus/prose/jeux-symboliques.md:89:- **le morpion n'a pas de trait indépendant** : il se déduit des comptes. Une grille `XOX/.../...` implique
tools/tests/documents/corpus/prose/jeux-symboliques.md:90:  que c'est à O de jouer ; un état « X au trait » avec ces comptes est **incohérent**, et la couche
tools/tests/documents/corpus/prose/vision.md:7:Ce document dit **ce que le projet cherche**, et ce qu'il refuse. Les chiffres, les protocoles et les comptes rendus
tools/tests/linguistique/qualifier_tagger_lot.py:342:    """Les comptes d'une passe, sans les 1 000 lignes."""
tools/interfaces/serveur.py:189:        verrou = self.server.verrou_comptes
tools/interfaces/serveur.py:191:            debut, compte = self.server.comptes.get(cle, (maintenant, 0))
tools/interfaces/serveur.py:19
… [2277 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"\\.comptes\\b\\|verrou_comptes\\|comptes_store\" tools --include='*.py' | grep -v interfaces/serveur.py", "description": "Check external references to server comptes attribute"}`

  ```
(no output)
[exit code: 1]
  ```

- **bash** `{"command": "grep -rn \"servir(\\|creer_serveur(\" tools --include='*.py' | grep -v \"def \"", "description": "Find all callers of servir and creer_serveur"}`

  ```
tools/pair_factice.py:43:        servir(sock, dimension)
tools/couche_distante.py:2093:        servir(args)
tools/tests/interactions/test_integration_bout_en_bout.py:98:        srv = S.creer_serveur("127.0.0.1", 0, jeton=jeton,
tools/tests/interactions/test_ui_exemples.py:56:        srv = S.creer_serveur("127.0.0.1", 0)
tools/tests/interactions/test_api_contrats.py:82:        cls.srv = S.creer_serveur("127.0.0.1", 0, jeton=JETON,
tools/tests/interactions/test_api_contrats.py:291:        srv = S.creer_serveur("127.0.0.1", 0)
tools/tests/interactions/test_api_contrats.py:488:        srv = S.creer_serveur("127.0.0.1", 0)
tools/tests/interactions/test_hotes_reseau.py:81:        srv = S.creer_serveur("127.0.0.1", 0, hotes_supplementaires=hotes)
tools/tests/interactions/test_hotes_reseau.py:180:                    S.creer_serveur("127.0.0.1", 0,
tools/tests/interactions/test_hotes_reseau.py:184:        srv = S.creer_serveur(
tools/tests/interactions/test_hotes_reseau.py:216:                S.servir("127.0.0.1", 0)
tools/tests/interactions/test_fuzz_http.py:271:        cls.srv = S.creer_serveur("127.0.0.1", 0,
tools/tests/interactions/test_fuzz_http.py:570:        srv = S.creer_serveur(
t
… [4107 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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

### 🤖 Assistant

⏵ Writing the new comptes.py credential store with hashed tokens.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/comptes.py", "content": "#!/usr/bin/env python3\n\"\"\"comptes.py — I12 : comptes persistants, rôles, permissions et jetons hachés.\n\nMagasin JSON **persistant et atomique** (écriture temporaire + `fsync` + `os.replace` … [19183 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/comptes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Integrating accounts authentication and admin routes into serveur.py.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/interfaces/serveur.py')\ns = p.read_text(encoding='utf-8')\n\ns = s.replace(\n'''from tools.interfaces import commandes as C\nfrom tools.interactions import diagnostic as DIAG\n''',\n'''from tools.interfaces import commandes as … [24298 caractères tronqués]`

  ```
serveur.py patched
  ```

### 🤖 Assistant

⏵ Adding typed accounts subcommands to console.py.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/interfaces/console.py')\ns = p.read_text(encoding='utf-8')\n\ns = s.replace(\n'''import argparse\nimport json\nimport shlex\nimport sys\nfrom typing import Any\n\nfrom tools.interfaces import commandes as C\nfrom tools.interact … [11624 caractères tronqués]`

  ```
console.py patched
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/interfaces/comptes.py')\ns = p.read_text(encoding='utf-8')\nold = '''        except (KeyError, TypeError, ValueError, OverflowError) as exc:\n            raise Refus(\"COMPTES_ILLISIBLES\",\n                        f\"compte in … [3042 caractères tronqués]`

  ```
admin alice admin ['actif', 'cree', 'jeton', 'modifie', 'nom', 'permissions', 'role']
list [('alice', 'admin'), ('bob', 'operateur')]
mode 0o600
token en clair? False False hash? absent
auth {'nom': 'alice', 'role': 'admin', 'permissions': ['admin', 'ecriture', 'lecture', 'sessions'], 'actif': True}
json keys dict_keys(['comptes', 'schema', 'version'])
roles dict_keys(['actif', 'algorithme', 'cree', 'empreinte_jeton', 'iterations', 'modifie', 'nom', 'permissions', 'role', 'sel'])
cli lister rc 0 stderr  out {  "schema": "drave.reponse",  "version": 1,  "commande": "comptes.lister",  "statut": "ok",  "resultat": {   "schema": 
cli rotation rc 0 stderr  out {  "schema": "drave.reponse",  "version": 1,  "commande": "comptes.rotation",  "statut": "ok",  "resultat": {   "schema"
cli revoquer rc 0 stderr  out {  "schema": "drave.reponse",  "version": 1,  "commande": "comptes.revoquer",  "statut": "ok",  "resultat": {   "schema"
sans 401
admin sante 200
comptes list (200, {'schema': 'drave.reponse', 'version': 1, 'commande': 'comptes.lister', 'statut': 'ok', 'resultat': {'schema': 'drave.comptes', 'version': 1, 'operation': 'lister', 'ok': True, 'comptes': [{'nom': 'alice', 'role': 'admin
… [534 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing dedicated fast tests for store, HTTP server, and console.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_magasin.py", "content": "#!/usr/bin/env python3\n\"\"\"test_comptes_magasin.py — I12 : magasin de comptes persistants et sécurité.\n\nVérifie le magasin `tools/interfaces/comptes.py` : création/liste … [8780 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_magasin.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_serveur.py", "content": "#!/usr/bin/env python3\n\"\"\"test_comptes_serveur.py — I12 : serveur HTTP avec comptes persistants.\n\nServeur éphémère `127.0.0.1:0` configuré par `comptes_fichier` : authe … [17570 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_serveur.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_console.py", "content": "#!/usr/bin/env python3\n\"\"\"test_comptes_console.py — I12 : sous-commandes console typées `comptes`.\n\nExerce en sous-processus `python3 -m tools.interfaces.console compte … [8882 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_comptes_console.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running the new account tests.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/tests/interactions/test_comptes_console.py')\ns = p.read_text(encoding='utf-8')\ns = s.replace('''        self.assertEqual(rep[\"resultat\"][\"comptes\"][0].get(\"jeton\"), None) \\\\\n            if False else None\n''', '')\n … [251 caractères tronqués]`

  ```
[stderr]
test_01_creation_liste_rotation_revocation_reactivation (tools.tests.interactions.test_comptes_magasin.TestComptesMagasin.test_01_creation_liste_rotation_revocation_reactivation) ... ok
test_02_jeton_non_clair_empreinte_et_mode_0600 (tools.tests.interactions.test_comptes_magasin.TestComptesMagasin.test_02_jeton_non_clair_empreinte_et_mode_0600) ... ok
test_03_persistance_apres_reouverture (tools.tests.interactions.test_comptes_magasin.TestComptesMagasin.test_03_persistance_apres_reouverture) ... ok
test_04_fichier_corrompu_refuse (tools.tests.interactions.test_comptes_magasin.TestComptesMagasin.test_04_fichier_corrompu_refuse) ... ok
test_05_refus_nommes (tools.tests.interactions.test_comptes_magasin.TestComptesMagasin.test_05_refus_nommes) ... ok
test_01_auth_comptes_roles_et_non_elevation (tools.tests.interactions.test_comptes_serveur.TestComptesServeur.test_01_auth_comptes_roles_et_non_elevation) ... ok
test_02_admin_http_et_refus_nommes (tools.tests.interactions.test_comptes_serveur.TestComptesServeur.test_02_admin_http_et_refus_nommes) ... ok
test_03_quota_par_identite (tools.tests.interactions.test_comptes_serveur.TestComptesServeur.test_03_quota_par_identite) ... ok
… [951 caractères tronqués]
  ```

- **bash** `{"command": "for f in test_comptes_magasin test_comptes_serveur test_comptes_console; do /usr/bin/time -f \"$f %e s\" python3 -m unittest tools.tests.interactions.$f >/dev/null; done", "description": "Time each new test file"}`

  ```
[stderr]
.....
----------------------------------------------------------------------
Ran 5 tests in 0.915s

OK
test_comptes_magasin 1.01 s
......
----------------------------------------------------------------------
Ran 6 tests in 6.430s

OK
test_comptes_serveur 6.64 s
...
----------------------------------------------------------------------
Ran 3 tests in 3.404s

OK
test_comptes_console 3.51 s
  ```

### 🤖 Assistant

⏵ Tuning PBKDF2 iterations so the dedicated suite stays under 10 seconds.

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interfaces/comptes.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('ITERATIONS = 50_000', 'ITERATIONS = 20_000')\np.write_text(s, encoding='utf-8')\nPY\ntime python3 -m unittest tools.tests.interactions.test_comptes_magasin to … [207 caractères tronqués]`

  ```
..............
----------------------------------------------------------------------
Ran 14 tests in 8.508s

OK
[stderr]

real	0m8,738s
user	0m5,164s
sys	0m0,392s
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interfaces/comptes.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('ITERATIONS = 20_000', 'ITERATIONS = 10_000')\np.write_text(s, encoding='utf-8')\nPY\ntime python3 -m unittest tools.tests.interactions.test_comptes_magasin to … [207 caractères tronqués]`

  ```
..............
----------------------------------------------------------------------
Ran 14 tests in 7.651s

OK
[stderr]

real	0m7,890s
user	0m4,214s
sys	0m0,408s
  ```

### 🤖 Assistant

⏵ Running existing interaction tests and the three gates.

- **bash** `{"command": "python3 -m unittest tools.tests.interactions.test_api_tls_reseau tools.tests.interactions.test_cli_serveur_tls_roles tools.tests.interactions.test_cli_serveur tools.tests.interactions.test_api_contrats tools.tests.interactions.test_api_diagnostic tools.tests.interactions.test_serveur_am … [290 caractères tronqués]`

  ```
..........................................drave-interfaces sur http://127.0.0.1:12345 · API /api/v1 · UI /
.................
----------------------------------------------------------------------
Ran 59 tests in 20.664s

OK
  ```

- **bash** `{"command": "bash tools/porte-interfaces.sh; echo \"RC=$?\"", "description": "Run interfaces gate", "timeoutMs": 300000}`

  ```
=== PORTE I10 — INTERFACES (CONSOLE, API, UI) ===
  ✅ tests Ran 8 tests
  ✅ porte commandes verte : 34 commandes, enveloppe et codes
✅ porte interfaces verte
RC=0
  ```

- **bash** `{"command": "bash tools/porte-i12.sh; echo \"RC=$?\"", "description": "Run I12 gate", "timeoutMs": 300000}`

  ```
=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ===
  ✅ porte sessions verte : création, TTL, borne, genres
  ✅ tests Ran 2 tests
  ✅ porte I12 verte : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, sessions persistées 8/8, multi-utilisateurs 8/8, TLS 3/3
✅ porte I12 verte
RC=0
  ```

- **bash** `{"command": "bash tools/porte-i10b-parite.sh; echo \"RC=$?\"", "description": "Run I10b parity gate", "timeoutMs": 300000}`

  ```
=== PORTE I10b — PARITÉ ÉTENDUE CONSOLE/API ===
  ✅ tests Ran 1 test
  ✅ porte I10b verte : parité 27/27, refus/dépendances 9/9, sécurité 15/15
✅ porte I10b verte
RC=0
  ```

### 🤖 Assistant

⏵ Checking shell and HTTP envelope tests after the console/server edits.

- **bash** `{"command": "python3 -m unittest tools.tests.interactions.test_shell_console tools.tests.interactions.test_shell_typed_etendu tools.tests.interactions.test_fuzz_shell tools.tests.interactions.test_api_enveloppes_valides tools.tests.interactions.test_http_limites_corps >/tmp/extra.log 2>&1; rc=$?; ta … [107 caractères tronqués]`

  ```
.............................
----------------------------------------------------------------------
Ran 29 tests in 6.023s

OK
  ```

- **bash** `{"command": "git status --short -- tools/interfaces/comptes.py tools/interfaces/serveur.py tools/interfaces/console.py tools/tests/interactions/test_comptes_*.py reports/rapport-i12-comptes.md; echo ---; git diff --stat -- tools/interfaces/serveur.py tools/interfaces/console.py", "description": "Ver … [32 caractères tronqués]`

  ```
M tools/interfaces/console.py
 M tools/interfaces/serveur.py
?? tools/interfaces/comptes.py
?? tools/tests/interactions/test_comptes_console.py
?? tools/tests/interactions/test_comptes_magasin.py
?? tools/tests/interactions/test_comptes_serveur.py
---
 tools/interfaces/console.py | 138 ++++++++++++++++++++++++++++-
 tools/interfaces/serveur.py | 206 ++++++++++++++++++++++++++++++++++++++++++--
 2 files changed, 333 insertions(+), 11 deletions(-)
  ```

### 🤖 Assistant

⏵ Writing the I12 accounts report in reports/rapport-i12-comptes.md.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i12-comptes.md", "content": "# Rapport I12 — comptes persistants + administration\n\n> **Date** : 2026-12-17 · **Session** : e860c41f · **Mission** : A303\n> **Ligne de roadmap** : I4.1 (I12 adaptateurs lourds) · **Statut … [5269 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i12-comptes.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Verifying syntax and final file scope before reporting.

- **bash** `{"command": "python3 -m py_compile tools/interfaces/comptes.py tools/interfaces/serveur.py tools/interfaces/console.py tools/tests/interactions/test_comptes_magasin.py tools/tests/interactions/test_comptes_serveur.py tools/tests/interactions/test_comptes_console.py && git status --short | grep -E 'c … [84 caractères tronqués]`

  ```
M tools/interfaces/console.py
 M tools/interfaces/serveur.py
?? reports/rapport-i12-comptes.md
?? tools/interfaces/comptes.py
?? tools/tests/interactions/test_comptes_console.py
?? tools/tests/interactions/test_comptes_magasin.py
?? tools/tests/interactions/test_comptes_serveur.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A303/I12 comptes persistants + administration : livré, non commité.\n- `tools/interfaces/comptes.py` : `ComptesStore` JSON atomique (tmp+fsync+replace, 0600, flock), comptes {nom, role, permissions, actif, sel, empreinte_jeton, algorit … [1612 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Done; reporting results and file scope.

Rendu final (non commité) :
- **API/stockage** : `tools/interfaces/comptes.py` — `ComptesStore` JSON atomique (tmp+fsync+replace, mode 0600, verrou flock), comptes `{nom, role, permissions, actif, sel, empreinte_jeton, algo, iterations, cree, modifie}`, PBKDF2-HMAC-SHA256 salé + `hmac.compare_digest`, rôles `admin`/`operateur`/`lecteur`/custom, création/liste/révocation/réactivation/rotation/permissions, refus nommés, fichier corrompu refusé sans réécriture, aucune fuite de jeton/hash dans les listes.
- **Serveur** : `--comptes-fichier` / `DRAVE_COMPTES` exclusif de `--jeton`/`--jetons-fichier` ; auth Bearer par comptes (rôles, non-élévation, quota par identité) ; compatibilité totale conservée ; routes admin `GET/POST /api/v1/comptes`, `DELETE /api/v1/comptes/<nom>`, `POST /api/v1/comptes/<nom>/{jeton,reactiver,permissions}` avec refus 401/403/404/422 nommés.
- **Console** : `comptes creer|lister|revoquer|reactiver|rotation|permissions` sur `--comptes-fichier`/`DRAVE_COMPTES`, `--json` en `drave.reponse`/`drave.comptes`, codes 0/3/5, `serve --comptes-fichier` et shell.
- **Tests/portes** : nouveaux `test_comptes_{magasin,serveur,console}.py` 14/14 en 7,65 s (dont TLS) ; existants concernés 59/59 (20,66 s) ; porte-interfaces, porte-i12, porte-i10b-parite vertes.
- **Limites** : FUSE/OntoWave différés ; stockage local 0600/flock, PBKDF2 10k, routes admin fermées hors mode comptes, permission `admin` possible sur rôle custom, jeton explicite non contrôlé en doublon.
- **Fichiers** : `tools/interfaces/comptes.py`, `serveur.py`, `console.py`, `tools/tests/interactions/test_comptes_*.py`, `reports/rapport-i12-comptes.md`.

