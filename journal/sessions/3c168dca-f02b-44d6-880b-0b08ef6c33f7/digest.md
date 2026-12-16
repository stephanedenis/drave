# Session DSH — relecture

- identifiant : `3c168dca-f02b-44d6-880b-0b08ef6c33f7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:32:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A183 : créer UNIQUEMENT `tools/tests/interactions/test_concurrence_promotion_processus.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/console.py`/`commandes.py` (sidecar dictionnaire actif, `_reecrire_objets_promus`, `_ecrire_dictionnaire_actif`), `tools/interactions/socle.py`, `tools/tests/interactions/test_cli_promotion_sidecar.py` pour le style.

Teste deux **processus** qui opèrent sur le même `DRAVE_SOCLE` (fichier JSONL + sidecar `socle.jsonl.dico.json` dans un répertoire temporaire) :
- prépare un corpus déterministe de 9 textes (3 tokens inconnus partagés `zorgon`, `plimbluk`, `vrakthar`, 3 contenus chacun) enregistrés via CLI/routeur ; puis lance deux sous-processus en parallèle (threads/subprocess) qui exécutent chacun `python3 -m tools.interfaces.console --json promotion promouvoir --texte ... --ecart <token différent> --fait '{"porte":true,"controle_negatif":"temoin"}'` avec le même `DRAVE_SOCLE` ;
- observe le résultat : combien de promotions `ok` (0/1/2) ? le sidecar et le JSONL sont-ils valides/cohérents ? tous les objets sont-ils décodables sous le dictionnaire actif final ? des `ERREUR_INTERNE`/exceptions/corruptions ? erreurs de verrou/perte de promotion ?
- asserte le comportement réel nommé (ne prétends pas que les deux réussissent si ce n'est pas garanti) : un échec nommé/refus ou une perte silencieuse est un **risque/limite** à signaler clairement dans le compte rendu ; si l'état est corrompu (sidecar invalide, JSONL illisible, objet non décodable, version incohérente), c'est un **bug réel** : ne corrige pas le produit, donne scénario/attendu/obtenu et laisse échouer ;
- ajoute un cas **séquentiel** témoin (processus 1 promotion A puis processus 2 promotion B) qui doit réussir 2/2 et produire un sidecar valide avec A et B (contrôle positif de référence) ;
- contrôle négatif : promotion sans fait dans un processus concurrent → refus nommé, sidecar/JSONL inchangés.
Vérifie : `python3 -m unittest tools.tests.interactions.test_concurrence_promotion_processus -v`. Rends : comportement observé (nb ok, cohérence, limites/risques, bugs), sortie exacte, temps, fichier créé. Ne commit pas.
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

⏵ Lecture ciblée des fichiers d'interface et du test de style

- **bash** `{"command": "git branch --show-current && git status --short && ls tools/tests/interactions/", "description": "Check branch, status, and test directory", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/204d383f-123e-4fea-ab71-f1a299c82f92/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/rapport-i10-interfaces.md
M  tools/interfaces/console.py
A  tools/tests/interactions/test_fuzz_cli_argv.py
A  tools/tests/interactions/test_fuzz_shell.py
M  tools/tests/interactions/test_schemas_commandes.py
?? journal/sessions/204d383f-123e-4fea-ab71-f1a299c82f92/digest.md
?? journal/sessions/86de3d08-3b33-4796-a38e-eb3f2e74c117/digest.md
__init__.py
__pycache__
test_actions.py
test_api_contrats.py
test_api_diagnostic.py
test_api_executeur.py
test_api_socle_promotion.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_sessions_typed.py
test_concurrence_promotion.py
test_concurrence.py
test_concurrence_sessions.
… [1018 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_cli_promotion_sidecar.py — A124 : promotion CLI et sidecar `dico.json` inter-processus."""
3: from __future__ import annotations
4: 
5: import json
6: import os
7: import pathlib
8: import subprocess
9: import sys
10: import tempfile
11: import unittest
12: 
13: RACINE = pathlib.Path(__file__).resolve().parents[3]
14: TEXTES_DRAGON = (
15:     "Le dragon dort.",
16:     "Le dragon mange.",
17:     "Le dragon est sur le toit.",
18: )
19: TEXTE_A = "Il est à Paris."
20: TEXTES = list(TEXTES_DRAGON) + [TEXTE_A]
21: FAIT = {"porte": True, "controle_negatif": "temoin"}
22: 
23: 
24: def _cli(args: list[str], env_extra: dict | None = None,
25:          cwd: pathlib.Path | str | None = None) -> tuple[int, dict | None, str]:
26:     env = dict(os.environ)
27:     for cle in ("DRAVE_SOCLE", "DRAVE_SESSIONS", "DRAVE_API_TOKEN"):
28:         env.pop(cle, None)
29:     if cwd is not None:
30:         pyr = env.get("PYTHONPATH")
31:         env["PYTHONPATH"] = str(RACINE) + (os.pathsep + pyr if pyr else "")
32:     i
… [8692 caractères tronqués]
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
… [34180 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de console.py et commandes.py pour la promotion/sidecar

- **bash** `{"command": "grep -n \"_reecrire_objets_promus\\|_ecrire_dictionnaire_actif\\|dico.json\\|DRAVE_SOCLE\\|promouvoir\\|ERREUR_INTERNE\\|sidecar\\|verrou\\|flock\" tools/interfaces/console.py tools/interfaces/commandes.py | head -200", "description": "Locate sidecar and promotion code", "workdir": "/ho … [46 caractères tronqués]`

  ```
tools/interfaces/console.py:186:    pro = sous.add_parser("promotion", help="détecter et promouvoir les candidats du socle",
tools/interfaces/console.py:195:    p = spro.add_parser("promouvoir", parents=[commun])
tools/interfaces/console.py:245:    srv.add_argument("--socle", default=None, help="fichier JSONL du socle (ou DRAVE_SOCLE)")
tools/interfaces/console.py:387:        if sp == "promouvoir":
tools/interfaces/console.py:396:            return _requete("promotion.promouvoir", p)
tools/interfaces/console.py:538:                  "promotion detecter|promouvoir, "
tools/interfaces/commandes.py:51:_SOCLE_PATH: str | None = os.environ.get("DRAVE_SOCLE") or None
tools/interfaces/commandes.py:74:    return p.with_name(p.name + ".dico.json")
tools/interfaces/commandes.py:87:                    f"sidecar du dictionnaire illisible ou invalide : {exc}") from exc
tools/interfaces/commandes.py:90:def _ecrire_dictionnaire_actif(dictionnaire: dict) -> None:
tools/interfaces/commandes.py:107:def _reecrire_objets_promus(ancien: SOC.Socle, dictionnaire: dict) -> None:
tools/interfaces/commandes.py:318:def _cmd_promotion_promouvoir(p: dict) -> dict:
tools/interfaces/commandes.py:328:        res 
… [552 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "limit": 400}`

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
… [20901 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de commandes.py (sidecar, réécriture, promotion)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py", "limit": 520}`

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
… [22053 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Expérimentation dans /tmp pour observer la course inter-processus

- **bash** `{"command": "cat > /tmp/exp_a183.py <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile, time\n\nRACINE = pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet')\nTOKENS = (\"zorgon\", \"plimbluk\", \"vrakthar\")\nTEXTES = [f\"Le {t} dort.\" for t in TOKENS] + [f\"Le {t} mange.\" for … [5149 caractères tronqués]`

  ```
trial 0: rc=(0,0) ok=(True,True) status=(ok,ok) refus=(None,None) sc=['zorgon', 'plimbluk'] inv=None jsonlok=True nobj=9 objvers=1 active=f24e4af7 dec_err=0
   VERSION MISMATCH sidecar INVALID:No m active f24e4af7ab2d
   duree 3.40s
trial 1: rc=(0,3) ok=(True,False) status=(ok,refus) refus=(None,REENCODAGE_NON_VERIFIE) sc=['zorgon'] inv=None jsonlok=True nobj=9 objvers=1 active=7663e66a dec_err=0
   VERSION MISMATCH sidecar INVALID:No m active 7663e66a8fe7
   duree 3.34s
trial 2: rc=(0,0) ok=(True,True) status=(ok,ok) refus=(None,None) sc=['zorgon'] inv=None jsonlok=True nobj=9 objvers=1 active=7663e66a dec_err=0
   VERSION MISMATCH sidecar INVALID:No m active 7663e66a8fe7
   duree 3.31s
trial 3: rc=(0,0) ok=(True,True) status=(ok,ok) refus=(None,None) sc=['zorgon'] inv=None jsonlok=True nobj=9 objvers=1 active=7663e66a dec_err=0
   VERSION MISMATCH sidecar INVALID:No m active 7663e66a8fe7
   duree 3.38s
trial 4: rc=(0,0) ok=(True,True) status=(ok,ok) refus=(None,None) sc=['plimbluk'] inv=None jsonlok=True nobj=9 objvers=1 active=29ea4e39 dec_err=0
   VERSION MISMATCH sidecar INVALID:No m active 29ea4e39ac3a
   duree 3.32s
trial 5: rc=(0,0) ok=(True,True) status=(ok,ok) refus=(None
… [629 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse fine des courses : cohérence sidecar/JSONL/versions

- **bash** `{"command": "cat > /tmp/exp_a183b.py <<'PY'\nimport json, os, pathlib, shutil, subprocess, sys, tempfile, time\nRACINE = pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet')\nsys.path.insert(0, str(RACINE))\nfrom tools.interactions.socle import version_dictionnaire\nTOKENS = (\"zorgon\",  … [4482 caractères tronqués]`

  ```
16 (2, ('plimbluk',), ('ok', 'ok'), (None, None), True, True, 0, True, True)
9 (2, ('zorgon',), ('ok', 'ok'), (None, None), True, True, 0, True, True)
4 (2, ('zorgon', 'plimbluk'), ('ok', 'ok'), (None, None), True, True, 0, True, True)
1 (1, ('zorgon',), ('ok', 'refus'), (None, 'REENCODAGE_NON_VERIFIE'), True, True, 0, True, True)
BAD 0
  ```

### 🤖 Assistant

⏵ Vérification du contrôle négatif et du temps de préparation via routeur

- **bash** `{"command": "cat > /tmp/exp_a183c.py <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile, time\nRACINE = pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet')\nsys.path.insert(0, str(RACINE))\nfrom tools.interfaces import commandes as C\nTOKENS = (\"zorgon\",\"plimbluk\",\"vrakthar … [2088 caractères tronqués]`

  ```
routeur prep time 0.007
fait {} -> 3 refus FAIT_INSUFFISANT ''
fait {'porte': True} -> 3 refus FAIT_INSUFFISANT ''
fait {'porte': True, 'controle_negatif': ''} -> 3 refus FAIT_INSUFFISANT ''
sans --fait -> 5 {'RAW': '', 'stderr': "usage: drave-interactions promotion promouvoir [-h] [--json]\n                                               (--texte T [T ...] |\n                                               --textes TEXTES) --ecart ECART\n                                               --fait FAIT\n                                               [--cible {noyau,nipada}]\n                                               [--reference-git REFERENCE_GIT]\n                                               [--min-contenus MIN_CONTENUS]\ndrave-interactions promotion promouvoir: erreur d'usage : the following arguments are required: --fait\n"} 'usage: drave-interactions promotion promouvoir [-h] [--json]\n                                               (--texte T ['
sidecar exists False
  ```

### 🤖 Assistant

⏵ Validation du témoin séquentiel et du contrôle négatif

- **bash** `{"command": "cat > /tmp/exp_a183d.py <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nRACINE=pathlib.Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet'); sys.path.insert(0,str(RACINE))\nfrom tools.interfaces import commandes as C\nfrom tools.interactions.socle import valide_dictionna … [2869 caractères tronqués]`

  ```
zorgon 0 ok {'ok': True, 'patchs_resorbes': 3, 'patchs_avant': 9, 'patchs_apres': 6, 'dictionnaire_apres': {'nom': 'socle-v1', 'version': '7663e66a8fe7f1149645ec2b11701006ff57139952b096812204bcaeba8ee93a'}}
plimbluk 0 ok {'ok': True, 'patchs_resorbes': 3, 'patchs_avant': 6, 'patchs_apres': 3, 'dictionnaire_apres': {'nom': 'socle-v1', 'version': 'f24e4af7ab2d8d28bc666e018e81bb589bce7e1b0ea0d4627e7ea0b7c69f5e0a'}}
nip tokens ['zorgon', 'plimbluk']
version side f24e4af7ab2d
version active ok f24e4af7ab2d
nobj 9 vers {'f24e4af7ab2d'}
dec ok True
  ```

### 🤖 Assistant

⏵ Création du test unittest de concurrence inter-processus

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence_promotion_processus.py", "content": "#!/usr/bin/env python3\n\"\"\"test_concurrence_promotion_processus.py — A183 : concurrence inter-processus de la promotion.\n\nDeux processus CLI (`python3 -m … [16611 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_concurrence_promotion_processus.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test demandé avec mesure du temps

- **bash** `{"command": "/usr/bin/time -f \"\\nTEMPS_REEL=%e s\" python3 -m unittest tools.tests.interactions.test_concurrence_promotion_processus -v", "description": "Run the new concurrency unittest verbosely", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[stderr]
test_deux_processus_promotion_concurrente (tools.tests.interactions.test_concurrence_promotion_processus.TestConcurrencePromotionProcessus.test_deux_processus_promotion_concurrente) ... ok
test_negatif_fait_vide_concurrent_refus_sans_modification (tools.tests.interactions.test_concurrence_promotion_processus.TestConcurrencePromotionProcessus.test_negatif_fait_vide_concurrent_refus_sans_modification) ... ok
test_sequentiel_deux_processus_deux_succes (tools.tests.interactions.test_concurrence_promotion_processus.TestConcurrencePromotionProcessus.test_sequentiel_deux_processus_deux_succes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.741s

OK

TEMPS_REEL=0.93 s
  ```

### 🤖 Assistant

⏵ Vérification de stabilité (répétitions) et de l'état git

- **bash** `{"command": "fails=0; for i in $(seq 1 15); do python3 -m unittest tools.tests.interactions.test_concurrence_promotion_processus >/dev/null 2>&1 || fails=$((fails+1)); done; echo \"repetitions=15 echecs=$fails\"; git status --short -- tools/tests/interactions/test_concurrence_promotion_processus.py; … [195 caractères tronqués]`

  ```
repetitions=15 echecs=0
?? tools/tests/interactions/test_concurrence_promotion_processus.py
-rw-------. 1 stephane stephane 16178 16 déc 14:38 tools/tests/interactions/test_concurrence_promotion_processus.py
  ```

### 🤖 Assistant

⏵ Nettoyage des scripts temporaires et contrôle final

- **bash** `{"command": "rm -f /tmp/exp_a183.py /tmp/exp_a183b.py /tmp/exp_a183c.py /tmp/exp_a183d.py && git status --short | grep \"test_concurrence_promotion_processus\" && git diff --stat -- tools/tests/interactions/test_concurrence_promotion_processus.py", "description": "Clean temp scripts and confirm file … [71 caractères tronqués]`

  ```
?? tools/tests/interactions/test_concurrence_promotion_processus.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A183 terminée (branche s/v7, aucun commit, aucun autre fichier modifié).\n\nFICHIER CRÉÉ (seul) : tools/tests/interactions/test_concurrence_promotion_processus.py (unittest stdlib, français, 4 tests/méthodes : concurrence, séquentiel,  … [3009 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Résumé final de la mission A183

Fichier créé uniquement : `tools/tests/interactions/test_concurrence_promotion_processus.py` (aucun autre fichier modifié, aucun commit).

**Test vérifié**
`python3 -m unittest tools.tests.interactions.test_concurrence_promotion_processus -v`

**Sortie exacte**
```
test_deux_processus_promotion_concurrente (...test_deux_processus_promotion_concurrente) ... ok
test_negatif_fait_vide_concurrent_refus_sans_modification (...test_negatif_fait_vide_concurrent_refus_sans_modification) ... ok
test_sequentiel_deux_processus_deux_succes (...test_sequentiel_deux_processus_deux_succes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.741s

OK
```
Temps : **0,741 s** (unittest), **0,93 s** réel via `/usr/bin/time` ; 15/15 répétitions vertes.

**Comportement observé**
- **Concurrence** : jamais 0 ok. Sur 30 essais complémentaires : 16 avec 2 `ok` mais seul `plimbluk` survit, 9 avec 2 `ok` mais seul `zorgon` survit (soit **25/30 pertes silencieuses**), 4 avec 2 `ok` et les deux tokens persistés, 1 avec 1 `ok` + 1 refus nommé `REENCODAGE_NON_VERIFIE`.
- **Cohérence** : dans tous les cas, sidecar valide, JSONL lisible (9 objets), versions sidecar/active/objets identiques, tous les objets décodables sous le dictionnaire actif final avec textes fidèles. Aucun `ERREUR_INTERNE`, aucune exception, aucune erreur de verrou, aucune corruption.
- **Témoin séquentiel** : 2/2 `ok`, sidecar valide avec `zorgon` et `plimbluk` (pas `vrakthar`).
- **Contrôle négatif concurrent** (`--fait '{}'`) : les deux processus retournent code 3, `refus`, `FAIT_INSUFFISANT` ; sidecar non créé, JSONL inchangé (octets + mtime), version inchangée.

**Risques/limites** : `_VERROU_SOCLE` est un verrou intra-processus (`threading.Lock`) ; la séquence promotion → réécriture JSONL → écriture sidecar n’est pas sérialisée entre processus. Les écritures atomiques évitent la corruption mais autorisent la **perte silencieuse** (2 `ok`, un seul token conservé) ou le refus `REENCODAGE_NON_VERIFIE`. **Aucun bug réel de corruption observé** ; le test échoue si sidecar/JSONL/version/décodage/textes deviennent incohérents.

