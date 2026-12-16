# Session DSH — relecture

- identifiant : `30df7382-e062-45fd-a238-673c84591357`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:09:07
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A19 : créer un banc de performance reproductible des interfaces du programme I.

CONTRAINTES STRICTES :
- Fichiers que tu peux CRÉER/MODIFIER uniquement : `tools/interfaces/mesure_perf.py`, `tools/tests/interactions/test_perf.py`, `reports/rapport-i10c-performance.md`, `reports/i10c-performance.json`.
- Ne modifie AUCUN autre fichier (pas console.py, commandes.py, serveur.py, docs, journal, roadmap, en-cours, AGENTS). Ne fais AUCUN commit. Ne touche pas aux fichiers de l'autre session (tools/n1_neural_rsn.py, etc.).
- Lis `tools/interfaces/commandes.py`, `tools/interfaces/serveur.py`, `tools/interfaces/mesure_interfaces.py`, `reports/rapport-i10-interfaces.md` pour les conventions (enveloppes, serveur éphémère 127.0.0.1:0, tests stdlib, français, CPU seul, aucune dépendance externe).
- `mesure_perf.py` doit mesurer, de façon déterministe et rapide (< 30 s au total) :
  * latence en processus de commandes du routeur : `sante`, `format.lire` (html), `action.interpreter`, `maths.calculer`, `socle.enregistrer` (nouveau Socle ou texte varié), `promotion.detecter`, `session.creer` — par exemple 50 itérations chacune, avec échauffement, et rendre min / moyenne / p50 / p95 / max en millisecondes (utilise `time.perf_counter`, calcule p50/p95 sans numpy si possible ou avec numpy déjà présent ; format JSON arrondi 3 décimales).
  * latence HTTP locale : serveur éphémère `creer_serveur("127.0.0.1", 0)` + `http.client.HTTPConnection` : `GET /api/v1/sante` x30 et `POST /api/v1/commande` simple x20 ; mêmes statistiques ; débit (req/s) approximatif.
  * un **contrôle négatif** : par exemple latence d'une commande inconnue/refus (doit être une réponse 400/refus, pas une exception) et vérifier qu'elle est mesurée ; ou mesure à vide/lecture d'un fichier pour montrer que la mesure distingue les coûts ; écris ce que le contrôle établit.
  * des limites nommées : pas de test de charge longue, pas de réseau, machine partagée (latences indicatives), pas de GPU, pas de cache chaud/froid séparé si non mesuré.
- CLI : `python3 -m tools.interfaces.mesure_perf --porte` (vérifie que les nombres sont finis/positifs, p95 raisonnable, refus stable, serveur proprement arrêté) et `--mesure reports/i10c-performance.json` (écrit le JSON). Le test `test_perf.py` doit être rapide (<10 s) et assert seulement des propriétés robustes (pas de seuils trop serrés dépendant de la machine : ex. 0 < p50 < 5000 ms, parité/normalité, nombre d'échantillons, contrôle négatif vrai), pas des chiffres exacts.
- `rapport-i10c-performance.md` : chiffres mesurés (tableau), dispositif, contrôle négatif, ce qui pourrait rendre faux, limites nommées, reproduire, fichiers. Crée aussi le JSON via la CLI.
- Vérifie : `python3 -m tools.interfaces.mesure_perf --porte`, `python3 -m unittest tools.tests.interactions.test_perf -v`, et relance `--mesure reports/i10c-performance.json` pour que le JSON final corresponde au rapport. Ne modifie pas les tests existants.

RENDS : tableau des chiffres, fichiers créés, sorties exactes des commandes, limites. Ne commit pas.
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

⏵ Exploration des fichiers de conventions et de l'existant

- **bash** `{"command": "git status --short && git branch --show-current && ls tools/interfaces/ tools/tests/interactions/ reports/ | head -80", "description": "Vérifier état git et lister fichiers pertinents"}`

  ```
M tools/n1_neural_rsn.py
 M tools/tests/test_n1_neural_rsn.py
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
s/v7
reports/:
07
07-mesures-couche-commune.md
0x2840-global.json
0x2840-introuvable.json
0x2840.json
100g.json
732147.json
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-adaptateur.json
a80-porte-budget.json
a80-porte-bus.json
a80-porte-bus-socket.json
a80-porte-c4-retard.json
a80-porte-consolidation.json
a80-porte-cycle-c2.json
a80-porte-delais.json
a80-porte-flux.json
a80-porte-fusion.json
a80-porte-gain.json
a80-porte-pont.json
a80-porte-profondeur.json
a80-porte-reflexe.json
a80-porte-reparti.json
a80-portes-ppl.json
a80-porte-topologie.json
a80-porte-trace.json
a83a-coupe.json
a83a-flux.json
a83a-pont.json
a83b-decision.json
a83b-lot.json
a83b-regimes.json
a83c-ctx.json
a83c-lot.json
a83-defaut.json
a83d-lot-threads.json
a83e-lot.json
address-map-doc.json
adresse-mif.json
aiguille-30b.md
aiguille-gpt-oss.md
alerte-ppl-73m.json
alignement-3b.json
alignement-7b.json
alignement-verne.md
analyse-litteraire.json
a
… [547 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_interfaces.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10-interfaces.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_interfaces.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """mesure_interfaces.py — I10 : parité console/API, refus, sécurité et UI.
3: 
4: Mesure le contrat de I10 par des appels **réels** : sous-processus de la console et requêtes
5: HTTP à un serveur éphémère (`127.0.0.1`, port 0). Les deux adaptateurs appellent le même
6: routeur `commandes.executer` ; la mesure vérifie que la réponse canonique est identique.
7: Usage : `python3 -m tools.interfaces.mesure_interfaces --mesure reports/i10-interfaces.json`.
8: """
9: from __future__ import annotations
10: 
11: import argparse
12: import http.client
13: import json
14: import pathlib
15: import socket
16: import subprocess
17: import sys
18: import threading
19: import time
20: from typing import Any
21: 
22: RACINE = pathlib.Path(__file__).resolve().parents[2]
23: if str(RACINE) not in sys.path:
24:     sys.path.insert(0, str(RACINE))
25: 
26: from tools.interfaces import commandes as C  # noqa: E402
27: from tools.interfaces import serveur as S  # noqa: E402
28: 
29: 
30: def _canon(obj: Any) -> str:
31:     return json.dumps(obj, en
… [11677 caractères tronqués]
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
… [20717 caractères tronqués]
  ```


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
… [19425 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10-interfaces.md</path>
<type>file</type>
<content>
1: # I10 — Interfaces : parité console/API 12/12, refus 4/4, sécurité 15/15, UI sans CDN
2: 
3: > **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **un routeur, trois
4: > adaptateurs** — **12/12** commandes donnent la réponse canonique identique en console
5: > (`--json`) et en API HTTP (`POST /api/v1/commande`), **4/4** refus sont mappés
6: > (console 3↔422, 5↔400), **15/15** contrôles de sécurité et d'UI passent, le **shell** répond.
7: >
8: > **Dispositif** : CPU seul, bibliothèque standard (`http.server`, `urllib`, `http.client`),
9: > aucun modèle, hors ligne ; routeur [`commandes.py`](../tools/interfaces/commandes.py), console
10: > [`console.py`](../tools/interfaces/console.py), serveur [`serveur.py`](../tools/interfaces/serveur.py),
11: > UI [`vues/`](../tools/interfaces/vues/), schémas
12: > [`drave-requete-v1.json`](../tools/schemas/drave-requete-v1.json) et
13: > [`drave-reponse-v1.json`](../tools/schemas/drave-reponse-v1.json), mesure
14: > [`mesure_interfaces.py`](../tools/interfaces/mesure_interfaces.py), tests
15: > [`test_i
… [4829 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des tests existants et vérification des points d'entrée I10

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interfaces.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_interfaces.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_interfaces.py — I10 : parité console/API, refus, sécurité, UI, shell."""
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
13: from tools.interfaces import commandes as C  # noqa: E402
14: from tools.interfaces import mesure_interfaces as M  # noqa: E402
15: 
16: 
17: class TestInterfaces(unittest.TestCase):
18:     def test_enveloppe_et_codes(self):
19:         r = C.executer({"schema": "drave.commande", "version": 1, "commande": "sante",
20:                         "params": {}})
21:         self.assertEqual(r["statut"], "ok")
22:         self.assertEqual(C.code_console(r), 0)
23:         self.assertEqual(C.code_http(r), 200)
24:         r = C.executer({"commande": "format.lire",
25:                         "params": {"surface": "TITRE: x\n", "format": "inconnu"}})
26:         self.assertEqual(r["statut"], "refus")
27:         self.
… [3361 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/*i10* journal/*i10* 2>/dev/null; grep -rn \"i10c\\|I10c\\|performance\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md 2>/dev/null | head -30; python3 -c \"import numpy; print(numpy.__version__)\" 2>&1; ls tools/tests/interactions/", "description": "Chercher conventions I … [20 caractères tronqués]`

  ```
reports/i10b-parite-etendue.json
reports/i10-interfaces.json
reports/rapport-i10b-parite-etendue.md
reports/rapport-i10-interfaces.md
2.5.3
__init__.py
__pycache__
test_actions.py
test_cas_usage.py
test_corpus_interactions.py
test_executeur.py
test_formats.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_interaction.py
test_interfaces.py
test_modules.py
test_natif_multisurface.py
test_promotion.py
test_schemas_json.py
test_socle.py
  ```

### 🤖 Assistant

⏵ Vérification du comportement et du coût des commandes à mesurer

- **bash** `{"command": "python3 - <<'PY'\nimport time, sys\nsys.path.insert(0,'.')\nfrom tools.interfaces import commandes as C\nreqs = {\n 'sante': {\"commande\":\"sante\",\"params\":{}},\n 'format.lire': {\"commande\":\"format.lire\",\"params\":{\"surface\":\"<html><body><h1>Titre</h1><p>Le chat dort.</p></b … [1082 caractères tronqués]`

  ```
sante 0.064 ok None
format.lire 0.105 ok None
action.interpreter 0.111 ok None
maths.calculer 0.074 ok None
socle.enregistrer 0.37 ok None
promotion.detecter 0.501 ok None
session.creer 0.025 ok None
inconnue 0.005 refus COMMANDE_INCONNUE
  ```

- **bash** `{"command": "sed -n '1,80p' tools/interactions/socle.py; echo ---; grep -n \"def creer\\|def enregistrer\" tools/interactions/sessions.py tools/interactions/socle.py", "description": "Inspecter Socle et SessionStore"}`

  ```
#!/usr/bin/env python3
"""socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).

Lien avec **Panini-FS** : un **dictionnaire** (`noyau` = structures, `nipada` = contenus,
`patchs`), un **encodage** (le flou peut être dans l'encodage), un **décodage déterministe** à
`(représentation, dictionnaire, patchs)` figés ; un **patch est la trace d'un échec** (un token
absent du dictionnaire), stocké dans le contenu. **Le taux de compression n'est pas le critère** :
ce sont la fidélité, le déterminisme et la traçabilité. Ici, c'est un **registre d'objets**
(fichier/mémoire) et une **API**, pas un système de fichiers FUSE ; le capital Panini-FS (POC E2)
n'est pas encore branché (Q9/D8). Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
fiche [`I06-socle-semantique.md`](../../docs/pilotage/backlog/I06-socle-semantique.md).

Usage :
  python3 -m tools.interactions.socle --porte
  python3 -m tools.interactions.socle --mesure reports/i06-socle.json
  python3 -m tools.interactions.socle --demo
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import re
im
… [2827 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du banc de mesure et de ses tests

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py", "content": "#!/usr/bin/env python3\n\"\"\"mesure_perf.py — I10c : banc de performance reproductible des interfaces du programme I.\n\nMesure, en CPU seul et sans dépendance externe :\n- la latence **en p … [20613 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py", "content": "#!/usr/bin/env python3\n\"\"\"test_perf.py — I10c : invariants robustes du banc de performance des interfaces.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport math\nimp … [5759 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de la porte et des tests du banc de performance

- **bash** `{"command": "python3 -m tools.interfaces.mesure_perf --porte", "description": "Lancer la porte du banc de performance"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.005 · moy 0.005 · p50 0.005 · p95 0.006 · max 0.007 ms (n=50)
  format.lire        : min 0.078 · moy 0.083 · p50 0.08 · p95 0.096 · max 0.108 ms (n=50)
  action.interpreter : min 0.092 · moy 0.096 · p50 0.094 · p95 0.103 · max 0.123 ms (n=50)
  maths.calculer     : min 0.052 · moy 0.058 · p50 0.057 · p95 0.068 · max 0.084 ms (n=50)
  socle.enregistrer  : min 0.365 · moy 0.387 · p50 0.384 · p95 0.414 · max 0.419 ms (n=50)
  promotion.detecter : min 0.478 · moy 0.497 · p50 0.497 · p95 0.524 · max 0.539 ms (n=50)
  session.creer      : min 0.013 · moy 0.018 · p50 0.018 · p95 0.025 · max 0.033 ms (n=50)
  http get_sante     : min 0.968 · moy 1.174 · p50 1.134 · p95 1.458 · max 1.533 ms (n=30) · débit 851.892 req/s
  http post_commande : min 0.979 · moy 1.372 · p50 1.312 · p95 1.663 · max 1.698 ms (n=20) · débit 728.849 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.009 ms (n=50)
  serveur            : arrêt propre True (thread arrêté Tr
… [82 caractères tronqués]
  ```

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_perf -v", "description": "Lancer les tests de performance"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.012 · moy 0.014 · p50 0.014 · p95 0.014 · max 0.029 ms (n=50)
  format.lire        : min 0.19 · moy 0.2 · p50 0.194 · p95 0.225 · max 0.267 ms (n=50)
  action.interpreter : min 0.226 · moy 0.239 · p50 0.233 · p95 0.256 · max 0.335 ms (n=50)
  maths.calculer     : min 0.136 · moy 0.144 · p50 0.142 · p95 0.155 · max 0.165 ms (n=50)
  socle.enregistrer  : min 0.528 · moy 0.685 · p50 0.668 · p95 0.901 · max 0.915 ms (n=50)
  promotion.detecter : min 0.508 · moy 0.573 · p50 0.559 · p95 0.643 · max 0.687 ms (n=50)
  session.creer      : min 0.013 · moy 0.02 · p50 0.021 · p95 0.029 · max 0.033 ms (n=50)
  http get_sante     : min 0.897 · moy 1.221 · p50 1.178 · p95 1.568 · max 1.633 ms (n=30) · débit 818.683 req/s
  http post_commande : min 1.24 · moy 1.433 · p50 1.336 · p95 1.858 · max 2.047 ms (n=20) · débit 697.745 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.003 · max 0.004 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True, 
… [4201 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostic de l'échec partiel de session.creer

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.interfaces import commandes as C\nfrom tools.interactions import sessions as SES\nC.configurer(socle_path=\"\", reinitialiser_store=True)\nfor i in range(40):\n    r=C.executer({\"commande\":\"session.creer\",\"params\":{\ … [321 caractères tronqués]`

  ```
32 refus {'code': 'TROP_DE_SESSIONS', 'message': 'limite de 32 sessions atteinte'} {'schema': 'drave.session', 'version': 1, 'operation': 'creer', 'ok': False, 'format': None, 'surface': None, 'corps': None, 'annotation': {}, 'empreinte': None, 'candidats': [], 'refus': {'code': 'TROP_DE_SESSIONS', 'message': 'limite de 32 sessions atteinte'}, 'trace': [], 'cout': {}}

    def _purger(self) -> None:
        maintenant = self._maintenant()
        expires = [sid for sid, s in self._sessions.items()
                   if maintenant - s["dernier"] > s["ttl_s"]]
        for sid in expires:
            self._sessions.pop(sid, None)

    def _get(self, session_id: Any) -> dict:
        if not isinstance(session_id, str) or not session_id:
            raise Refus("SESSION_INCONNUE", "session_id manquant ou non textuel")
        s = self._sessions.get(session_id)
        if s is None:
            raise Refus("SESSION_INCONNUE", f"session inconnue : {session_id!r}")
        if self._maintenant() - s["dernier"] > s["ttl_s"]:
            self._sessions.pop(session_id, None)
            self._sauver()
            raise Refus("SESSION_EXPIREE", f"session expirée : {session_id!r}")
        retur
… [2730 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '75,160p' tools/interactions/sessions.py", "description": "Lire le constructeur de SessionStore"}`

  ```
etat_courant = None
            else:
                ex = s["etat"]["executeur"]
                etat_data = {"journal": copy.deepcopy(ex._journal),
                             "audit": copy.deepcopy(ex._audit)}
                etat_courant = copy.deepcopy(s["etat"]["etat"])
            sessions.append({
                "id": sid, "genre": s["genre"], "cree": s["cree"],
                "dernier": s["dernier"], "ttl_s": s["ttl_s"],
                "permissions": list(s["permissions"]), "max_noeuds": s["max_noeuds"],
                "etat": etat_data, "etat_courant": etat_courant,
                "evenements": copy.deepcopy(s["evenements"]), "executions": s["executions"],
            })
        return {"schema": "drave.sessions", "version": 1, "seq": self._seq,
                "sessions": sessions}

    def _sauver(self) -> None:
        if self.chemin is None:
            return
        try:
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            texte = json.dumps(self._serialiser(), ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")) + "\n"
            tmp = self.chemin.with_name(self.chemin.name + f".tmp.{os.getpid()}"
… [3185 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,75p' tools/interactions/sessions.py", "description": "Lire l'init de SessionStore"}`

  ```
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
import os
import pathlib
import sys
import threading
import time
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import executeur as E  # noqa: E402

… [1761 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du magasin de sessions et de l'assertion du contrôle négatif

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py", "old_string": "from tools.interfaces import commandes as C  # noqa: E402\nfrom tools.interfaces import serveur as S  # noqa: E402", "new_string": "from tools.interfaces import commandes as C  # noqa: E40 … [122 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py", "old_string": "    # Isolation : socle en mémoire (aucun fichier) et magasin de sessions neuf.\n    C.configurer(socle_path=\"\", reinitialiser_store=True)", "new_string": "    # Isolation : socle en mém … [323 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py", "old_string": "                \"percentiles\": \"p50/p95 par interpolation linéaire sur échantillons triés\",", "new_string": "                \"percentiles\": \"p50/p95 par interpolation linéaire sur é … [137 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_perf.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py", "old_string": "        self.assertIn(\"établit\", cn)\n        self.assertTrue(cn[\"etablit\"])", "new_string": "        self.assertIsInstance(cn[\"etablit\"], str)\n        self.assertIn(\"établit … [22 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_perf.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance de la porte et des tests après correction

- **bash** `{"command": "python3 -m tools.interfaces.mesure_perf --porte", "description": "Relancer la porte du banc de performance"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.007 · max 0.012 ms (n=50)
  format.lire        : min 0.077 · moy 0.08 · p50 0.079 · p95 0.087 · max 0.092 ms (n=50)
  action.interpreter : min 0.091 · moy 0.094 · p50 0.093 · p95 0.103 · max 0.108 ms (n=50)
  maths.calculer     : min 0.055 · moy 0.058 · p50 0.057 · p95 0.064 · max 0.065 ms (n=50)
  socle.enregistrer  : min 0.374 · moy 0.382 · p50 0.382 · p95 0.391 · max 0.398 ms (n=50)
  promotion.detecter : min 0.482 · moy 0.491 · p50 0.49 · p95 0.498 · max 0.502 ms (n=50)
  session.creer      : min 0.017 · moy 0.028 · p50 0.022 · p95 0.034 · max 0.274 ms (n=50)
  http get_sante     : min 0.888 · moy 1.065 · p50 1.009 · p95 1.41 · max 1.56 ms (n=30) · débit 939.166 req/s
  http post_commande : min 1.04 · moy 1.189 · p50 1.151 · p95 1.383 · max 1.412 ms (n=20) · débit 840.994 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.009 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True, 
… [122 caractères tronqués]
  ```

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_perf -v", "description": "Relancer les tests de performance"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.031 · moy 0.033 · p50 0.032 · p95 0.036 · max 0.052 ms (n=50)
  format.lire        : min 0.379 · moy 0.425 · p50 0.427 · p95 0.447 · max 0.454 ms (n=50)
  action.interpreter : min 0.301 · moy 0.379 · p50 0.37 · p95 0.433 · max 0.446 ms (n=50)
  maths.calculer     : min 0.083 · moy 0.136 · p50 0.154 · p95 0.182 · max 0.19 ms (n=50)
  socle.enregistrer  : min 0.421 · moy 0.496 · p50 0.485 · p95 0.575 · max 0.6 ms (n=50)
  promotion.detecter : min 0.497 · moy 0.51 · p50 0.507 · p95 0.538 · max 0.542 ms (n=50)
  session.creer      : min 0.017 · moy 0.021 · p50 0.02 · p95 0.025 · max 0.043 ms (n=50)
  http get_sante     : min 1.301 · moy 1.524 · p50 1.488 · p95 1.83 · max 1.958 ms (n=30) · débit 656.065 req/s
  http post_commande : min 1.512 · moy 1.608 · p50 1.594 · p95 1.674 · max 1.823 ms (n=20) · débit 621.996 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.003 · max 0.004 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True, so
… [2459 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du JSON final de mesure

- **bash** `{"command": "python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json && echo \"=== JSON ===\" && cat reports/i10c-performance.json", "description": "Écrire le JSON final et l'afficher"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.006 · max 0.011 ms (n=50)
  format.lire        : min 0.076 · moy 0.079 · p50 0.078 · p95 0.087 · max 0.09 ms (n=50)
  action.interpreter : min 0.091 · moy 0.094 · p50 0.093 · p95 0.101 · max 0.114 ms (n=50)
  maths.calculer     : min 0.054 · moy 0.057 · p50 0.056 · p95 0.062 · max 0.064 ms (n=50)
  socle.enregistrer  : min 0.374 · moy 0.385 · p50 0.382 · p95 0.397 · max 0.464 ms (n=50)
  promotion.detecter : min 0.482 · moy 0.49 · p50 0.49 · p95 0.498 · max 0.541 ms (n=50)
  session.creer      : min 0.018 · moy 0.029 · p50 0.021 · p95 0.035 · max 0.337 ms (n=50)
  http get_sante     : min 0.925 · moy 1.17 · p50 1.147 · p95 1.494 · max 1.62 ms (n=30) · débit 854.36 req/s
  http post_commande : min 1.158 · moy 1.414 · p50 1.392 · p95 1.571 · max 1.608 ms (n=20) · débit 707.306 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.01 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True, so
… [4691 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport avec les chiffres exacts du JSON

- **bash** `{"command": "date +%F", "description": "Obtenir la date du jour"}`

  ```
2026-12-16
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10c-performance.md", "content": "# I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local\n\n> **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdic … [7644 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i10c-performance.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale : porte, tests et cohérence JSON/rapport

- **bash** `{"command": "python3 -m tools.interfaces.mesure_perf --porte; echo \"EXIT_PORTE=$?\"; python3 -m unittest tools.tests.interactions.test_perf -v; echo \"EXIT_TESTS=$?\"", "description": "Exécuter porte et tests pour vérification finale"}`

  ```
mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.005 · moy 0.006 · p50 0.005 · p95 0.006 · max 0.007 ms (n=50)
  format.lire        : min 0.078 · moy 0.082 · p50 0.08 · p95 0.091 · max 0.097 ms (n=50)
  action.interpreter : min 0.093 · moy 0.097 · p50 0.095 · p95 0.105 · max 0.112 ms (n=50)
  maths.calculer     : min 0.056 · moy 0.059 · p50 0.058 · p95 0.066 · max 0.074 ms (n=50)
  socle.enregistrer  : min 0.377 · moy 0.388 · p50 0.384 · p95 0.41 · max 0.43 ms (n=50)
  promotion.detecter : min 0.487 · moy 0.494 · p50 0.492 · p95 0.505 · max 0.516 ms (n=50)
  session.creer      : min 0.018 · moy 0.028 · p50 0.023 · p95 0.03 · max 0.27 ms (n=50)
  http get_sante     : min 1.015 · moy 1.246 · p50 1.242 · p95 1.484 · max 1.558 ms (n=30) · débit 802.296 req/s
  http post_commande : min 0.945 · moy 1.033 · p50 1.004 · p95 1.139 · max 1.149 ms (n=20) · débit 968.067 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True · min 0.003 · moy 0.003 · p50 0.003 · p95 0.004 · max 0.004 ms (n=50)
  serveur            : arrêt propre True (thread arrêté True, 
… [3775 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, re, pathlib\nm=json.loads(pathlib.Path('reports/i10c-performance.json').read_text(encoding='utf-8'))\nr=pathlib.Path('reports/rapport-i10c-performance.md').read_text(encoding='utf-8')\ndef fr(x): return f\"{x:.3f}\".replace('.',',')\nmanquants=[]\nfor c in … [776 caractères tronqués]`

  ```
écarts rapport/JSON : []
 M docs/produit/interactions.md
 M tools/interactions/formats.py
 M tools/interactions/socle.py
 M tools/interfaces/console.py
 M tools/interfaces/vues/app.js
 M tools/interfaces/vues/index.html
 M tools/interfaces/vues/style.css
 M tools/n1_neural_rsn.py
 M tools/tests/test_n1_neural_rsn.py
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
?? reports/i10c-performance.json
?? reports/rapport-i10c-performance.md
?? tools/interactions/drvm_modeles.py
?? tools/interactions/validation.py
?? tools/interfaces/mesure_perf.py
?? tools/tests/interactions/.test_console_etendue.py.4006007.a17c4795-fff1-4766-8042-6a582b3ce68e.tmpdir/
?? tools/tests/interactions/test_integration_bout_en_bout.py
?? tools/tests/interactions/test_perf.py
?? tools/tests/interactions/test_socle_persistance.py
?? tools/tests/interactions/test_validation_schemas.py
 docs/produit/interactions.md      |   8 +-
 tools/interactions/formats.py     |   6 +-
 tools/interactions/socle.py       | 143 +++++++++++++++++++++++++++---
 tools/interfaces/console.py       | 182 +++++++++++++++++++++++++++++++++++++-
 tools/interfaces/vues/app.js      |  31 +++++++
 tools/interfaces/v
… [248 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent et synthèse finale

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A19 terminée (aucun commit, uniquement les 4 fichiers autorisés créés : tools/interfaces/mesure_perf.py, tools/tests/interactions/test_perf.py, reports/rapport-i10c-performance.md, reports/i10c-performance.json). Autres modifications v … [3296 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Résultat A19 transmis, synthèse prête

**Mission A19 terminée — aucun commit, seuls les 4 fichiers autorisés créés.**

## Fichiers créés
- `tools/interfaces/mesure_perf.py` — banc reproductible + CLI `--porte` / `--mesure`
- `tools/tests/interactions/test_perf.py` — 8 tests robustes (~2,2 s)
- `reports/rapport-i10c-performance.md` — rapport complet
- `reports/i10c-performance.json` — JSON final, chiffres identiques au rapport (écart vérifié : 0)

## Tableau des chiffres (JSON final)

| cas en processus | n | min | moyenne | p50 | p95 | max |
|---|---:|---:|---:|---:|---:|---:|
| `sante` | 50 | 0,005 | 0,006 | 0,005 | 0,006 | 0,011 |
| `format.lire` html | 50 | 0,076 | 0,079 | 0,078 | 0,087 | 0,090 |
| `action.interpreter` | 50 | 0,091 | 0,094 | 0,093 | 0,101 | 0,114 |
| `maths.calculer` | 50 | 0,054 | 0,057 | 0,056 | 0,062 | 0,064 |
| `socle.enregistrer` | 50 | 0,374 | 0,385 | 0,382 | 0,397 | 0,464 |
| `promotion.detecter` | 50 | 0,482 | 0,490 | 0,490 | 0,498 | 0,541 |
| `session.creer` | 50 | 0,018 | 0,029 | 0,021 | 0,035 | 0,337 |
| **contrôle négatif** `commande.inconnue` (refus 400) | 50 | 0,003 | 0,003 | 0,003 | 0,004 | 0,010 |

| HTTP local (`127.0.0.1:0`) | n | min | moyenne | p50 | p95 | max | débit |
|---|---:|---:|---:|---:|---:|---:|---:|
| `GET /api/v1/sante` | 30 | 0,925 | 1,170 | 1,147 | 1,494 | 1,620 | 854,360 req/s |
| `POST /api/v1/commande` | 20 | 1,158 | 1,414 | 1,392 | 1,571 | 1,608 | 707,306 req/s |

Débit total : **1 561,666 req/s**. Contrôle négatif : **50/50** refus `COMMANDE_INCONNUE`, HTTP 400, sans exception, stable ; établit que le chrono mesure un appel réel du routeur et que le rejet est borné et distinct en coût (~160× moins que `promotion.detecter`).

## Sorties exactes des commandes
- `python3 -m tools.interfaces.mesure_perf --porte` → `✅ porte perf verte : nombres finis/positifs, p95 raisonnable, refus stable, serveur arrêté proprement` (`exit 0`)
- `python3 -m unittest tools.tests.interactions.test_perf -v` → `Ran 8 tests in 2.185s` · `OK` (`exit 0`)
- `python3 -m tools.interfaces.mesure_perf --mesure reports/i10c-performance.json` → `écrit : reports/i10c-performance.json` + porte verte (`exit 0`)

## Limites nommées
Pas de test de charge longue (rafales 50/30/20) · pas de réseau (`127.0.0.1` seulement) · machine partagée (latences indicatives) · CPU seul, pas de GPU · pas de cache chaud/froid séparé · sans numpy (percentiles en Python standard) · port éphémère. Le rapport détaille aussi ce qui pourrait rendre les chiffres faux (bruit µs, mesure en processus, socle mémoire, magasin de sessions agrandi à 128, refus d'usage ≠ refus métier, peu de points HTTP).

