# Session DSH — relecture

- identifiant : `e5c70c44-de6b-4436-95af-2f42441f632b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 16:42:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **Chantier 3 — Corpus et gold multi-surfaces/actions/interactions**, budget généreux (~25 min), écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/corpus_interlingua.py`, `tools/tests/interactions/test_corpus_interlingua.py`, `reports/rapport-interlingua-corpus.md`, `reports/interlingua-corpus.json`. Ne modifie AUCUN fichier existant (pas docs/journal/en-cours/roadmap/AGENTS, pas corpus_interactions.py/formats.py/actions.py/interaction.py, pas fichiers 5bfd42e1). Ne commit pas.

Lis : `tools/interactions/corpus_interactions.py`, `tools/interactions/formats.py`, `tools/interactions/actions.py`, `tools/interactions/interaction.py`, `tools/interactions/sondes.py`, `tools/tests/interactions/test_corpus_interactions.py` (si présent).
Objectif : construire un **corpus/gold initial interlingua** honnête et mesuré, sans prétendre remplacer B13/T15 :
1. **Corpus parallèle multi-surfaces** : au moins **60 documents neutres** (3 classes/capacités équilibrées, splits **disjoints** 5 folds), chacun rendu dans les **6 formats** (via `formats.rendre`) → surfaces vraies + neutral/semantic labels ; ajouter des variantes **bruitées/ambiguës** contrôlées (espaces/casse/ponctuation/labels faibles) et des **contrôles négatifs** (étiquettes permutées, corpus permuté, fuite train/test = 0, unigramme) ; multi-seed (ex. 3 seeds) et mesure de tailles.
2. **Corpus d'actions/intentions** : pour les **12 actions canoniques / 3 capacités / 3 surfaces** (`actions._actions_mesure`, `_surfaces`, `interpreter`), produire des exemples neutres (intention/capacité/paramètres) ↔ surfaces ↔ action attendue, split train/dev/test disjoint par action et famille, gold minimal documenté (T15/B13 restent absents = limite nommée) ; contrôles négatifs (action inconnue, params invalides, surface corrompue).
3. **Traces d'interaction** : générer des traces déterministes via `interaction.Session`/`rejouer` (demande, clarification, confirmation, exécution, annulation/refus selon capacités) sur plusieurs surfaces, avec événements/audit rejouables et labels de tour ; split/contrôles (rejeu identique, rejeu altéré diffère).
4. API : `corpus_semantique(n=60, seed=...)`, `corpus_actions()`, `traces_interaction(...)`, `splits(...)`, `mesurer(...)` ; JSON strict sans NaN, sorties déterministes ; mesurer nombre d'exemples, formats, actions, traces, fuites=0, chutes des contrôles négatifs, temps.
5. Rapport/JSON : dispositif, chiffres, contrôles négatifs, limites (corpus synthétique/jouet, gold minimal non B13/T15, pas de locuteurs humains, traces machines), ce qui pourrait être faux. Tests <12 s.
Lance `python3 -m unittest tools.tests.interactions.test_corpus_interlingua -v`. Compte rendu ≤8 lignes : API, tailles/splits, contrôles, tests/temps, limites, fichiers. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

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

⏵ Lecture des modules interactions existants et de leurs tests

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/interactions tools/tests/interactions reports | head -80", "description": "Vérifier état git et lister les fichiers interactions"}`

  ```
M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
s/v7
reports:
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
a6.2-hc.json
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
aiguille-30b.
… [651 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """corpus_interactions.py — I07 : corpus multi-formats/actions et sondes de neutralité.
3: 
4: Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats
5: (`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,
6: `requete-http`, `evenement-ui`), des paires équivalentes et des paires négatives. Les sondes
7: sont des Naïve Bayes déterministes (`sondes.py`) sur des features du **corps** ; le découpage
8: est **par document** (8 train / 4 test) pour ne pas mesurer la mémorisation.
9: 
10: - **sonde de format** (corps → format) : doit être au **hasard** ;
11: - **sonde de classe** (corps → classe lexicale) : doit **réussir** ;
12: - **contrôles négatifs** : étiquettes de classe inversées → la sonde de classe chute ;
13:   format injecté dans le corps → la sonde de format réussit (le contrôle attrape la fuite).
14: Fiche : [`I07-corpus-sondes.md`](../../docs/pilotage/backlog/I07-corpus-sondes.md).
15: 
16: Usage :
17:   python3 -m tools.interactions.corpus_interaction
… [19837 caractères tronqués]
  ```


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
… [41077 caractères tronqués]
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
… [25239 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interactions.py"}`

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

… [28014 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py</path>
<type>file</type>
<content>
1: """sondes.py — les sondes déterministes du programme I (neutralité et informativité).
2: 
3: Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
4: de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :
5: 
6: - **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
7:   **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
8: - **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
9:   **réussir** — sinon le corps a détruit le sens.
10: 
11: Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
12: et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
13: d'un document.
14: """
15: from __future__ import annotations
16: 
17: import math
18: import re
19: import unicodedata
20: from typing import Callable, Iterable
21: 
22: _MOT = re.compile(r"[a-z0-9_]+")
23: 
24: 
25: def mots_texte(texte: str) -> list[str]:
26:     """Tonalise simplement :
… [3302 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interactions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_corpus_interactions.py — I07 : corpus, sondes, contrôles négatifs, refus."""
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
14: from tools.interactions import formats as F  # noqa: E402
15: 
16: 
17: class TestCorpusInteractions(unittest.TestCase):
18:     def test_mesure_et_controles(self):
19:         m = C.mesurer()
20:         f, s, a = m["formats"], m["sondes"], m["actions"]
21:         self.assertEqual(f["paires_equivalentes_ok"], f["documents"])
22:         self.assertEqual(f["collisions"], 0)
23:         self.assertTrue(m["controles"]["sonde_format_au_hasard"],
24:                         s["format"])
25:         self.assertTrue(m["controles"]["sonde_format_fuite_attrapee"],
26:                         s["format_fuite"])
27:         self.asse
… [895 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interactions && echo --- && ls tools/tests/interactions && echo --- && cat tools/interactions/capacites.json && echo --- && sed -n '1,120p' tools/interactions/commun.py", "description": "Lister modules, tests, registre capac … [16 caractères tronqués]`

  ```
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
capacites.json
commun.py
corpus_interactions.py
diagnostic.py
dictionnaire.json
drave_n0.py
drvm_modeles.py
executeur.py
file_execution.py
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
__init__.py
__pycache__
test_actions.py
test_adaptateur_fichiers.py
test_adaptateur_fuse.py
test_adaptateur_ontowave.py
test_api_contrats.py
test_api_diagnostic.py
test_api_enveloppes_valides.py
test_api_executeur.py
test_api_socle_corrompu.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_api_ttl_quota.py
test_artefacts_socle.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_charge_http_finale.py
test_charge_tls_roles.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_cli_sessions_typed.py
test_coherence_catalogue_diagnostic.py
test_comptes_console.py
test_comptes_magasin.py
test_comptes_pbkdf2.py
test_comptes_serveur.py
test_concurrence_promotion_processus.py
test_concurrence_promotion.py
t
… [8236 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril \"interlingua\" --include=\"*.py\" --include=\"*.md\" --include=\"*.json\" . | head -20; echo ---; sed -n '1,160p' tools/tests/interactions/test_reports_json_valides.py; echo ---; sed -n '1,200p' tools/tests/interactions/te … [91 caractères tronqués]`

  ```
./reports/restitution-udhr.json
./reports/restitution-udhr-flux.json
./reports/07/p1.md
./data/udhr/meta.json
./data/udhr/genealogie.json
./data/udhr/familles/index.json
./tools/docwatch/.venv/lib/python3.13/site-packages/docutils/writers/latex2e/__init__.py
./tools/tests/linguistique/profils_udhr.json
./journal/sessions/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/digest.md
./journal/sessions/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/rapport.md
./docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md
./docs/theorie/modele-natif.md
./build/lib/tools/tests/linguistique/profils_udhr.json
---
#!/usr/bin/env python3
"""test_reports_json_valides.py — A241 : santé des JSON de résultats du dépôt.

Vérifie sans réécrire les fichiers que :
- tous les `reports/*.json` sont du JSON strict, objets ou listes, sans NaN/Infinity,
  sauf 3 fichiers hérités hors programme I explicitement listés (`NAN_CONNUS`) ;
- les JSON du programme I présents sont non vides, déterministes et portent une clé de mesure ;
- `verifier_json` détecte un JSON cassé ou scalaire nu et accepte un JSON valide.
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

RACINE = 
… [7135 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/*corpus* reports/*i07* reports/*i0* 2>/dev/null; echo ---; sed -n '1,160p' reports/i07-corpus-interactions.json 2>/dev/null | head -80", "description": "Lister rapports corpus existants"}`

  ```
reports/b102bis-corpus-jw.json
reports/corpus-commun.json
reports/corpus-epingle-clean.json
reports/corpus-epingle.json
reports/corpus-epingle-long.json
reports/corpus-epingle-palier1.json
reports/corpus-epingle-reflow.json
reports/corpus-epingle-v2.json
reports/corpus-epingle-wikibig.json
reports/corpus-epingle-wikifr.json
reports/corpus-epingle-wikisource.json
reports/corpus-genres.json
reports/corpus-litt-propre.json
reports/corpus-multi-propre.json
reports/corpus-pdf-contamination.json
reports/corpus-pdf-documents-contamination.json
reports/corpus-pdf-documents.json
reports/corpus-pdf.json
reports/corpus-propre.json
reports/corpus-repo-propre.json
reports/corpus-wiki-ar.json
reports/corpus-wiki-ar-texte-contamination.json
reports/corpus-wiki-ar-texte.json
reports/corpus-wiki-big-propre.json
reports/corpus-wiki-de.json
reports/corpus-wiki-de-texte-contamination.json
reports/corpus-wiki-de-texte.json
reports/corpus-wiki-en.json
reports/corpus-wiki-en-propre.json
reports/corpus-wiki-en-texte-contamination.json
reports/corpus-wiki-en-texte.json
reports/corpus-wiki-es.json
reports/corpus-wiki-es-texte-contamination.json
reports/corpus-wiki-es-texte.json
reports/corpus-wiki-fr.json
r
… [4031 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module `corpus_interlingua.py` avec corpus, actions, traces et mesures

