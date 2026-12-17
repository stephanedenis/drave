# Session DSH — relecture

- identifiant : `bba172e1-f867-48e4-913c-1bbc396ee3a3`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 16:42:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **Chantier 6 — Boucle de vérification proposer→qualifier→exécuter→auditer→rejouer**, budget généreux (~25 min), écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/boucle_verification.py`, `tools/tests/interactions/test_boucle_verification.py`, `reports/rapport-interlingua-verification.md`, `reports/interlingua-verification.json`. Ne modifie AUCUN fichier existant (pas docs/journal/en-cours/roadmap/AGENTS, pas executeur.py/interaction.py/actions.py, pas fichiers 5bfd42e1). Ne commit pas.

Lis : `tools/interactions/actions.py` (12 actions canoniques, 3 surfaces, interpréter/détecter), `tools/interactions/executeur.py` (`Executeur`, qualification, permissions, audit, rejeu), `tools/interactions/interaction.py` (`Session`, `rejouer`), `tools/interactions/corpus_interactions.py`, `tools/tests/interactions/test_executeur.py`, `docs/pilotage/backlog/I04-executeur.md`.
Objectif : formaliser la **boucle de vérification** qui garantit qu'aucune proposition (symbolique ou « modèle natif ») n'exécute sans qualification, et que tout est auditable/rejouable :
- `BoucleVerification` / API : `proposer(surface, format_id, domaine=None)` ou `proposer_depuis_neutre(intention/action)` → proposition typée `{action, capacite, surface, params, provenance, confiance}` **sans exécuter** ; `qualifier(proposition, permissions)` → verdict accepté/refusé nommé (`ACTION_INCONNUE`, `PARAMS_INVALIDE`, `HORS_DOMAINE`, `PERMISSION_REFUSEE`, `PROPOSITION_INVALIDE`, `CONFIANCE_INSUFFISANTE` si seuil, `NON_QUALIFIEE`…) ; `executer(proposition_qualifiee, session/etat)` via `Executeur` ; `auditer()` (journal/événements, empreinte) ; `rejouer(evenements)` déterministe ; `verifier_rejeu()` compare empreintes/sorties.
- **Barrière de sûreté** : une proposition non qualifiée/refusée/modifiée après qualification ne peut jamais être exécutée (jeton/empreinte de qualification, refus nommé) ; un proposeur factice « neural » (ex. confiance < seuil, action inconnue, params hors schéma, action permise mais refusée) est refusé ou abstenu ; aucune action hors domaine.
- Couvrir les **3 surfaces** (`console`, `api_http`, `ui`) et les **12 actions/3 capacités** (morpion, maths, traduction) au moins par échantillon complet ; vérifier `qualifier`/`executer` sur surfaces canoniques ; `annuler`/refus/audit ; rejeu identique vs rejeu altéré (audit/empreinte diffère).
- Tests rapides (<12 s) : parcours complet 12 actions ou échantillon représentatif + 3 surfaces, barrière non-qualifiée, permissions, hors-domaine, paramètres invalides, confiance, audit, rejeu, tampering ; déterministe.
- Rapport/JSON : dispositif, chiffres (actions/surfaces qualifiées/exécutées/refusées, rejeu, temps), contrôles négatifs, limites (qualification symbolique pas preuve formelle, pas de modèle natif réel branché ici, audit local), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_boucle_verification -v`. Compte rendu ≤8 lignes : API, couverture/refus, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Lecture des fichiers de référence du chantier

- **bash** `{"command": "ls tools/interactions/ tools/tests/interactions/ reports/ | head -80; git status --short; git branch --show-current", "description": "List interaction files and git status"}`

  ```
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
aiguille-30b.md
aiguille-gpt-oss.md
alerte-ppl-73m.json
alignement-3b.json
alignement-7b.json
alignement-verne.md
analyse-litteraire.json
anneau.json
archive
archive-429.json
atomes-niveaux.json
atomes-prediction.json
atomes-prediction-mesures.json
b102bis-capacite.jso
… [653 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/executeur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/interaction.py"}`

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


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/executeur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """executeur.py — I04 : l'exécuteur d'actions (permissions, effets vérifiés, audit, annulation).
3: 
4: Une action RSN interprétée (I02) n'est **pas** exécutée par l'interprète. L'exécuteur vérifie,
5: dans cet ordre : budget, permissions, confirmation, préconditions (dans le handler), effets
6: déclarés **vérifiables** ; il applique alors le handler et **vérifie l'effet observé** ; en cas
7: d'échec, l'état n'est **jamais** modifié. Il journalise (audit), rend l'exécution idempotente
8: (même action sur le même état → même résultat, `rejoue: true`) et permet l'annulation si la
9: capacité l'autorise. Contrat :
10: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
11: fiche [`I04-executeur.md`](../../docs/pilotage/backlog/I04-executeur.md).
12: 
13: Usage :
14:   python3 -m tools.interactions.executeur --porte
15:   python3 -m tools.interactions.executeur --mesure reports/i04-executeur.json
16:   python3 -m tools.interactions.executeur --demo
17: """
18: from __future__ import annotations
19: 
20: 
… [27935 caractères tronqués]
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

… [28014 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du corpus, des tests et de la fiche I04

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_executeur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I04-executeur.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/capacites.json"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_executeur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_executeur.py — I04 : permissions, confirmation, effets vérifiés, audit, annulation."""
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
14: from tools.interactions import executeur as E  # noqa: E402
15: from tools.cas_usage import morpion as MO  # noqa: E402
16: 
17: 
18: class TestExecuteur(unittest.TestCase):
19:     def setUp(self):
20:         self.etat = MO.lire(".../.../...")["etat"]
21:         self.act = A.interpreter("jouer case:0", "commande-console")
22:         self.perms = list(self.act["permissions"])
23: 
24:     def test_execution_et_effet(self):
25:         ex = E.Executeur()
26:         r = ex.executer(self.act, self.etat, {"permissions": self.perms})
27:         self.assertTrue(r["ok"], r)
28:         self.assertEqual(r["effets"][0]["code"], "pose_symbol
… [3093 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I04-executeur.md</path>
<type>file</type>
<content>
1: # I04 — Exécuteur d'actions : permissions, effets vérifiés, audit, annulation
2: 
3: > **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I02, I03
4: > **Ligne de roadmap** : I1.2 · **Résultat** : [`rapport-i04-executeur.md`](../../../reports/rapport-i04-executeur.md) — 10/10 exécutions, effets vérifiés 10/10, idempotence 10/10, annulations 4/4, refus 7/7
5: > **Résumé** : Exécuter une action RSN seulement après vérification des préconditions, permissions et effets, avec audit, idempotence et annulation.
6: > **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [trace](../../theorie/glossaire/entrees/trace.md)
7: 
8: ## Le besoin
9: 
10: Une action interprétée n'est pas une action exécutée. Une action qui modifie l'état (partie, fichier,
11: service, message) doit vérifier ses préconditions, ses permissions, ses effets et sa réversibilité.
12: Aujourd'hui, rien de tel n'existe : les interfaces appellent directement les fonctions métier.
13: Sans exécuteur, le programme I ne peut pas promettre de sécurité ni
… [3168 caractères tronqués]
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

### 🤖 Assistant

⏵ Inspection des conventions de rapport et de tests

- **bash** `{"command": "ls tools/tests/interactions/; echo ---; sed -n 1,120p reports/rapport-i04-executeur.md 2>/dev/null; echo ---; ls reports/ | grep -i -E 'i0[0-9]|interlingua|verif|boucle'", "description": "Inspect test dir and existing report style"}`

  ```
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
test_concurrence.py
test_concurrence_sessions.py
test_console_etendue.py
test_corpus_interactions.py
test_diagnostic.py
test_doc_exemples.py
test_drvm_erreurs.py
test_drvm_modeles.py
test_executeur_12_actions.py
test_executeur.py
test_file_execution.py
test_format_csv.py
test_formats.py
test_format_xml.py
test_format_xml_securite.py
test_fuzz_actions_detection.py
test_fuzz_adversarial
… [6714 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.interactions.test_executeur -v 2>&1 | tail -20", "description": "Run existing executeur tests baseline"}`

  ```
test_execution_et_effet (tools.tests.interactions.test_executeur.TestExecuteur.test_execution_et_effet) ... ok
test_idempotence_et_annulation (tools.tests.interactions.test_executeur.TestExecuteur.test_idempotence_et_annulation) ... ok
test_mesure (tools.tests.interactions.test_executeur.TestExecuteur.test_mesure) ... ok
test_refus (tools.tests.interactions.test_executeur.TestExecuteur.test_refus) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.097s

OK
  ```

### 🤖 Assistant

⏵ Lecture des tests 12 actions et validation des JSON de rapports

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_executeur_12_actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_reports_json_valides.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_executeur_12_actions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_executeur_12_actions.py — A263 : les 12 actions canoniques dans l'exécuteur (I04).
3: 
4: Pour chacune des 12 actions canoniques de ``actions._actions_mesure()`` (4 morpion, 4 maths,
5: 4 traduction), construit l'action RSN et un état RSN adapté, puis vérifie l'exécution ou le
6: refus nommé, les refus de permission/confirmation/effet/budget, l'idempotence et les contrôles
7: négatifs d'action invalide.
8: 
9: L'API réelle de l'exécuteur est ``Executeur().executer(action, etat, contexte)`` : les permissions,
10: la confirmation, le budget et le client de traduction sont portés par le dictionnaire ``contexte``.
11: """
12: from __future__ import annotations
13: 
14: import json
15: import pathlib
16: import sys
17: import unittest
18: 
19: RACINE = pathlib.Path(__file__).resolve().parents[3]
20: if str(RACINE) not in sys.path:
21:     sys.path.insert(0, str(RACINE))
22: 
23: from tools.interactions import actions as A  # noqa: E402
24: from tools.interactions import executeur as E  # noqa: E402
25: 
26: CO
… [12446 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_reports_json_valides.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_reports_json_valides.py — A241 : santé des JSON de résultats du dépôt.
3: 
4: Vérifie sans réécrire les fichiers que :
5: - tous les `reports/*.json` sont du JSON strict, objets ou listes, sans NaN/Infinity,
6:   sauf 3 fichiers hérités hors programme I explicitement listés (`NAN_CONNUS`) ;
7: - les JSON du programme I présents sont non vides, déterministes et portent une clé de mesure ;
8: - `verifier_json` détecte un JSON cassé ou scalaire nu et accepte un JSON valide.
9: """
10: from __future__ import annotations
11: 
12: import json
13: import pathlib
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: # 3 résultats hérités hors programme I contiennent des NaN non standard (constat A241) :
20: NAN_CONNUS = {
21:     "atomes-prediction-mesures.json",
22:     "atomes-prediction.json",
23:     "ecart-natif-nipada.json",
24: }
25: 
26: # Fichiers et motifs du programme I attendus dans reports/.
27: ATTENDUS_PROGRAMME_I = (
28:     "rappo
… [5459 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du client de traduction factice

- **bash** `{"command": "sed -n 1,140p tools/cas_usage/traduction.py", "description": "Inspect traduction client contract"}`

  ```
#!/usr/bin/env python3
"""traduction.py — I11 : le contrat `BlocTraduction` honnête (mode déclaré, refus nommé).

Trois modes, **jamais implicites** :

- `natif-rsn` : la cible ; le décodeur RSN est aujourd'hui sous le plancher chrF 39,6 →
  **refus nommé** `TRADUCTION_NON_FIDELE` (jamais une sortie fausse) ;
- `professeur-api` : **opt-in**, clé côté serveur, client injecté (`client(texte, de, vers)`)
  ou refus `PROFESSEUR_INDISPONIBLE` / `CLE_ABSENTE` ; la RSN source est publiée en
  observation (`rsn_utilisee: false`) ;
- `auto` : natif s'il est fidèle (non), sinon professeur s'il y a un client/clé, sinon refus ;
- `cascade` : pas implémenté → `MODE_NON_IMPLEMENTE`.

Fiche : [`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus  # noqa: E402

MODES = ("auto", "natif", "professeur", "cascade")
LANGUES = ("fr", "en", "de", "es")
PLANCHER_CHRF = 39.6
VER
… [5798 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/; echo ---; ls reports/ | grep -E 'i0[1-8]|interlingua'", "description": "List interactions modules and reports"}`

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
i01-formats.json
i02-actions.json
i03-interaction.json
i04-executeur.json
i05-modules.json
i06-socle.json
i07-corpus-interactions.json
i07-robustesse.json
i08-promotion.json
rapport-i01-formats.md
rapport-i02-actions.md
rapport-i03-interaction.md
rapport-i04-executeur.md
rapport-i05-modules.md
rapport-i06-socle.md
rapport-i07-corpus-interactions.md
rapport-i07-robustesse.md
rapport-i08-promotion.md
  ```

### 🤖 Assistant

⏵ Écriture du module BoucleVerification

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite : écris maintenant tes 4 fichiers (module, test, rapport, JSON) même en version compacte, lance le test, puis rends le compte rendu ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Écriture des 4 fichiers du chantier

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py", "content": "#!/usr/bin/env python3\n\"\"\"boucle_verification.py — Chantier 6 : proposer → qualifier → exécuter → auditer → rejouer.\n\nFormalise la barrière de sûreté : une proposition (symbol … [55268 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/boucle_verification.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

