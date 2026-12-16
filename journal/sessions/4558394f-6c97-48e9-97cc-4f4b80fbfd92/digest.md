# Session DSH — relecture

- identifiant : `4558394f-6c97-48e9-97cc-4f4b80fbfd92`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:14:07
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A124 : créer UNIQUEMENT `tools/tests/interactions/test_cli_promotion_sidecar.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/console.py`/`commandes.py` (partie `_cmd_promotion_promouvoir` et sidecar `socle.jsonl.dico.json`), `tools/tests/interactions/test_cli_persistance.py` pour le style.

Teste la chaîne CLI réelle avec `DRAVE_SOCLE` pointant vers un fichier JSONL temporaire (sous-processus `python3 -m tools.interfaces.console --json ...`, timeout 20 s, env sans DRAVE_SESSIONS/DRAVE_API_TOKEN) :
1) enregistre via `socle enregistrer` (ou `exec`) 3 textes contenant `dragon` + 1 texte contenant `à` ; vérifie `socle version` = `socle-v1@D0` et le fichier JSONL du socle créé en `0600` ;
2) lance `promotion detecter` puis `promotion promouvoir --ecart dragon --fait '{"porte":true,"controle_negatif":"temoin"}'` : `ok`, patchs résorbés 3 ; vérifie que le **sidecar** `socle.jsonl.dico.json` existe, est en `0600`, contient `dragon` et a une version différente de D0 ;
3) dans un **nouveau processus** avec le même `DRAVE_SOCLE`, vérifie que `socle version` rend la version D1 ; re-promouvoir `dragon` → refus `DEJA_PRESENT` (code 3) ; décoder l'objet D0 via `socle decoder --objet ...` → refus `VERSION_DICTIONNAIRE` ; enregistrer un nouveau texte avec `dragon` sous D1 → aucun patch `dragon` (0 patch) et version dictionnaire D1 ;
4) `socle enregistrer` d'un texte sans `DRAVE_SOCLE` (in-memory) puis `promotion promouvoir` : aucun sidecar écrit (ou pas de fichier dans le répertoire courant), comportement nommé ;
5) contrôle négatif : promotion sans fait valide → refus nommé, version du socle inchangée, sidecar inchangé (comparer octets/mtime ou version) ; promotion du token unique `à` → `CANDIDAT_UNIQUE`.
Si un comportement diffère du contrat A123, observe et rapporte-le ; ne modifie pas le produit. Vérifie : `python3 -m unittest tools.tests.interactions.test_cli_promotion_sidecar -v`. Rends : scénario, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers CLI et du test de style pour préparer A124.

- **bash** `{"command": "git branch --show-current && git status --short && ls tools/interfaces/ tools/tests/interactions/ | head -80", "description": "Check branch, status, and list relevant files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/1ee3e863-1d0f-42c7-b46e-a3af52a9863c/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/cc104d78-594c-4c62-adb1-369b18435551/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M journal/sessions/f8c8c452-ebf2-4e6c-9d21-f1a1d6b5b81a/digest.md
M  reports/rapport-i08-promotion.md
M  reports/rapport-i10-interfaces.md
M  tools/interfaces/commandes.py
M  tools/interfaces/console.py
A  tools/tests/interactions/test_api_socle_promotion.py
M  tools/tests/interactions/test_diagnostic.py
A  tools/tests/interactions/test_ui_exemples_http.py
tools/interfaces/:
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

tools/tests/interactions/:
__init
… [1113 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_persistance.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_persistance.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_cli_persistance.py — A36 : persistance CLI inter-processus via DRAVE_SOCLE/DRAVE_SESSIONS."""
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
14: 
15: 
16: def _cli(args: list[str], env_extra: dict | None = None) -> tuple[int, dict | None, str]:
17:     env = dict(os.environ)
18:     env.pop("DRAVE_SOCLE", None)
19:     env.pop("DRAVE_SESSIONS", None)
20:     if env_extra:
21:         env.update(env_extra)
22:     cmd = [sys.executable, "-m", "tools.interfaces.console"] + args
23:     r = subprocess.run(cmd, capture_output=True, text=True, timeout=20, cwd=str(RACINE), env=env)
24:     try:
25:         data = json.loads(r.stdout)
26:     except json.JSONDecodeError:
27:         data = None
28:     return r.returncode, data, r.stderr
29: 
30: 
31: class TestCliPersistance(unittest.TestCase):
32:     def test_socle_cli_deux_processus(self)
… [2219 caractères tronqués]
  ```

- **grep** `{"pattern": "_cmd_promotion_promouvoir|socle\\.jsonl\\.dico\\.json|DEJA_PRESENT|CANDIDAT_UNIQUE|VERSION_DICTIONNAIRE|promotion", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces"}`

  ```
Found 21 matches

tools/interfaces/console.py
Line 186:     pro = sous.add_parser("promotion", help="détecter et promouvoir les candidats du socle",
Line 188:     spro = pro.add_subparsers(dest="sous_promotion", required=True)
Line 378:     if cmd == "promotion":
Line 379:         sp = args.sous_promotion
Line 386:             return _requete("promotion.detecter", p)
Line 396:             return _requete("promotion.promouvoir", p)
Line 538:                   "promotion detecter|promouvoir, "

tools/interfaces/mesure_perf.py
Line 7:   `socle.enregistrer`, `promotion.detecter`, `session.creer`) ;
Line 54:     "promotion.detecter",
Line 116:         ("promotion.detecter", lambda i: _requete("promotion.detecter", {

tools/interfaces/mesure_i10b.py
Line 121:         ("promotion.detecter", _requete("promotion.detecter", {"textes": ["Le dragon dort.", "Le dragon mange."]})),
Line 122:         ("promotion.promouvoir", _requete("promotion.promouvoir", {"textes": ["Le dragon dort.", "Le dragon mange."], "ecart": "dragon", "fait": {"porte": True, "controle_negatif": "temoin"}})),
Line 171:         ("metier_promotion_sans_fait", _requete("promotion.promouvoir", {"textes": ["Le dragon dort.", "
… [733 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de console.py et commandes.py pour comprendre la CLI et le sidecar.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py", "limit": 430}`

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
… [28861 caractères tronqués]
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
… [17579 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration du comportement réel de la CLI dans un répertoire temporaire.

- **bash** `{"command": "set -u\nD=$(mktemp -d /tmp/a124_probe_XXXXXX)\necho \"TMP=$D\"\nrun() { env -u DRAVE_SESSIONS -u DRAVE_API_TOKEN DRAVE_SOCLE=\"$D/socle.jsonl\" python3 -m tools.interfaces.console --json \"$@\"; echo \"[code=$?]\"; }\necho '--- enregistrer dragon 1'; run socle enregistrer \"Le dragon do … [938 caractères tronqués]`

  ```
TMP=/tmp/a124_probe_UYZBBF
--- enregistrer dragon 1
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "socle.enregistrer",
 "statut": "ok",
 "resultat": {
  "schema": "drave.socle",
  "version": 1,
  "operation": "enregistrer",
  "ok": true,
  "refus": null,
  "trace": [
   {
    "etape": "encoder",
    "codec": "dictionnaire-v1",
    "dictionnaire": "socle-v1"
   }
  ],
  "cout": {
   "octets_source": 15,
   "unites": 6,
   "patchs": 1,
   "nouveau": true
  },
  "version_dictionnaire": "9379c6c6ef23d3b4670b3ef0186fcd71ddfb0c58cba87412b3b13e1932e940bf",
  "objet": {
   "schema": "drave.objet",
   "version": 1,
   "id": "sha256:23cfae5c8204d60cab91cda758d96046d4b4c621d6ce3d1627f74719d23a31f3",
   "sha256": "23cfae5c8204d60cab91cda758d96046d4b4c621d6ce3d1627f74719d23a31f3",
   "corps": {
    "type": "representation",
    "codec": "dictionnaire-v1",
    "unites": [
     {
      "source": "noyau",
      "indice": 0
     },
     {
      "source": "noyau",
      "indice": 21
     },
     {
      "litteral": {
       "patch": 0
      }
     },
     {
      "source": "noyau",
      "indice": 21
     },
     {
      "source": "nipada",
      "indice": 2
     },
     {
      "source"
… [15173 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test des scénarios 3 à 5 (sidecar D1, refus, décodage D0, in-memory).

- **bash** `{"command": "set -u\nD=$(cat /tmp/a124_lastdir)\nrun() { env -u DRAVE_SESSIONS -u DRAVE_API_TOKEN DRAVE_SOCLE=\"$D/socle.jsonl\" python3 -m tools.interfaces.console --json \"$@\"; echo \"[code=$?]\"; }\necho '=== version nouveau processus'; run socle version\necho '=== re-promouvoir dragon'; run pro … [2190 caractères tronqués]`

  ```
=== version nouveau processus
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "socle.version",
 "statut": "ok",
 "resultat": {
  "schema": "drave.socle",
  "version": 1,
  "operation": "version",
  "ok": true,
  "refus": null,
  "trace": [],
  "cout": {},
  "version_dictionnaire": "543201b97c126772e9fa0b3398d8c054a1be704ffb03837c14c3642adc8830b6",
  "nom": "socle-v1"
 },
 "rsn": null,
 "refus": null,
 "trace": [],
 "cout": {}
}
[code=0]
=== re-promouvoir dragon
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "promotion.promouvoir",
 "statut": "refus",
 "resultat": {
  "schema": "drave.promotion",
  "version": 1,
  "operation": "promouvoir",
  "ok": false,
  "refus": {
   "code": "DEJA_PRESENT",
   "message": "'dragon' est déjà dans le dictionnaire"
  },
  "trace": [],
  "cout": {}
 },
 "rsn": null,
 "refus": {
  "code": "DEJA_PRESENT",
  "message": "'dragon' est déjà dans le dictionnaire"
 },
 "trace": [],
 "cout": {}
}
[code=3]
=== decoder D0 via python helper (use known object from file line?)
1042 /tmp/a124_probe_UYZBBF/obj0.json
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "socle.decoder",
 "statut": "refus",
 "resultat": {
  "schema": "drave.so
… [14394 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du scénario in-memory, de l'ordre des refus et des temps d'exécution.

- **bash** `{"command": "set -u\nR=/home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho '=== scenario 4: no DRAVE_SOCLE, cwd temp, PYTHONPATH=R'\nW=$(mktemp -d /tmp/a124_inmem_XXXXXX)\nenv -u DRAVE_SOCLE -u DRAVE_SESSIONS -u DRAVE_API_TOKEN PYTHONPATH=\"$R\" python3 -m tools.interfaces.console --json socle enr … [3264 caractères tronqués]`

  ```
=== scenario 4: no DRAVE_SOCLE, cwd temp, PYTHONPATH=R
code=0
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "socle.enregistrer",
 "statut": "ok",
files after enreg:
total 4
drwx------.   2 stephane stephane    60 16 déc 14:15 .
drwxrwxrwt. 442 root     root     18720 16 déc 14:15 ..
-rw-r--r--.   1 stephane stephane  2198 16 déc 14:15 out1.json
code=0
ok True 3 {'nom': 'socle-v1', 'version': '543201b97c126772e9fa0b3398d8c054a1be704ffb03837c14c3642adc8830b6'}
files after promo:
total 8
drwx------.   2 stephane stephane    80 16 déc 14:15 .
drwxrwxrwt. 442 root     root     18720 16 déc 14:15 ..
-rw-r--r--.   1 stephane stephane  2198 16 déc 14:15 out1.json
-rw-r--r--.   1 stephane stephane  3265 16 déc 14:15 out2.json
=== ordering invalid fait on already promoted dragon (D1 dir)
refus {'code': 'FAIT_INSUFFISANT', 'message': 'fait mesuré (porte + contrôle négatif) requis pour promouvoir'}
code=3
=== valid new candidate invalid fait D1 tigre x2; sidecar compare
before sidecar:
5d354e71cbce8ac49afdd3deba1eae4ba294bdaabd9077993ab7734dc19a157e  /tmp/a124_d1neg_UtzX27/socle.jsonl.dico.json
348 1797448555 600
code=0
after sidecar:
5d354e71cbce8ac49afdd3deba1eae4ba294bdaabd90779
… [2634 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Confirmation propre du refus `CANDIDAT_UNIQUE` et du comportement in-memory.

- **bash** `{"command": "set -u\nR=/home/stephane/Data13TB/stephane/GitHub/Qtrinet\nD3=$(ls -dt /tmp/a124_d1neg_* | head -1)\necho \"D3=$D3\"\npython3 - <<'PY'\nimport json, os, subprocess, sys, pathlib\nR = pathlib.Path(\"/home/stephane/Data13TB/stephane/GitHub/Qtrinet\")\nD3 = sorted(pathlib.Path(\"/tmp\").gl … [2044 caractères tronqués]`

  ```
D3=/tmp/a124_d1neg_UtzX27
ARGS ['socle', 'version'] CODE 0
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "socle.version",
 "statut": "ok",
 "resultat": {
  "schema": "drave.socle",
  "version": 1,
  "operation": "version",
  "ok": true,
  "refus": null,
  "trace": [],
  "cout": {},
  "version_dictionnaire": "543201b97c126772e9fa0b3398d8c054a1be704ffb03837c14c3642adc8830b6",
  "nom": "socle-v1"
 },
 "rsn": null,
 "refus": null,
 "trace": [],
 "cout": {}
}
ARGS ['promotion', 'promouvoir', '--textes', '["Il est à Paris."]', '--ecart', 'à', '--fait', '{"porte":true,"controle_negatif":"temoin"}'] CODE 3
{
 "schema": "drave.reponse",
 "version": 1,
 "commande": "promotion.promouvoir",
 "statut": "refus",
 "resultat": {
  "schema": "drave.promotion",
  "version": 1,
  "operation": "promouvoir",
  "ok": false,
  "refus": {
   "code": "CANDIDAT_UNIQUE",
   "message": "'à' ne réduit qu'un contenu (1) : patch déguisé, pas une fonction de dictionnaire"
  },
  "trace": [],
  "cout": {},
  "candidat": {
   "ecart": "à",
   "n_contenus": 1,
   "n_patchs": 1,
   "contenus": [
    "sha256:7dcd6187ac0476fc53074cfdc8f49b99c55905c9fc2efce39a149a8595a4d985"
   ],
   "statut": "candidat",
  
… [513 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du test `test_cli_promotion_sidecar.py` puis exécution ciblée.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py", "content": "#!/usr/bin/env python3\n\"\"\"test_cli_promotion_sidecar.py — A124 : promotion CLI et sidecar `dico.json` inter-processus.\"\"\"\nfrom __future__ import annotations\n\n … [9189 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du nouveau test unitaire et mesure de sa durée.

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_cli_promotion_sidecar -v", "description": "Run new promotion sidecar CLI test verbosely", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[stderr]
test_chaine_cli_promotion_et_sidecar (tools.tests.interactions.test_cli_promotion_sidecar.TestCliPromotionSidecar.test_chaine_cli_promotion_et_sidecar) ... ok
test_sans_socle_promotion_en_memoire_sans_sidecar (tools.tests.interactions.test_cli_promotion_sidecar.TestCliPromotionSidecar.test_sans_socle_promotion_en_memoire_sans_sidecar) ... ok

----------------------------------------------------------------------
Ran 2 tests in 2.890s

OK

real	0m2,987s
user	0m2,677s
sys	0m0,312s
  ```

### 🤖 Assistant

⏵ Vérification finale de l'état Git et de l'absence de fichiers parasites.

- **bash** `{"command": "git status --short -- tools/tests/interactions/test_cli_promotion_sidecar.py && find . -maxdepth 2 -name '*.dico.json' -o -name 'socle.jsonl' | head -20 && python3 -c 'import pathlib; p=pathlib.Path(\"tools/tests/interactions/test_cli_promotion_sidecar.py\"); print(p.resolve(), p.stat() … [151 caractères tronqués]`

  ```
?? tools/tests/interactions/test_cli_promotion_sidecar.py
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py 8861
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent.

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A124 terminé — fichier créé uniquement : `tools/tests/interactions/test_cli_promotion_sidecar.py` (aucun autre fichier modifié, aucun commit).\n\nScénario testé (2 tests, 17 sous-processus CLI réels `python3 -m tools.interfaces.console … [3840 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Mission A124 terminée et rapport envoyé au parent.

Fichier créé uniquement : `tools/tests/interactions/test_cli_promotion_sidecar.py` (aucun autre fichier modifié, aucun commit).

**Scénario couvert**
1. Enregistrement de 3 textes `dragon` + 1 texte avec `à` via la CLI réelle ; JSONL socle en `0600` ; `socle version` = `nom="socle-v1"` + `version_dictionnaire=D0`.
2. `promotion detecter` puis `promotion promouvoir --ecart dragon --fait '{"porte":true,"controle_negatif":"temoin"}'` : `ok`, `patchs_resorbes=3` ; sidecar `socle.jsonl.dico.json` créé en `0600`, contient `dragon`, version `D1 != D0`.
3. Nouveau processus : `socle version` rend `D1` ; re-promotion `dragon` → `DEJA_PRESENT` (code 3) ; décodage objet D0 → `VERSION_DICTIONNAIRE` (code 3) ; nouvel enregistrement avec `dragon` sous D1 → `0` patch et version D1.
4. Sans `DRAVE_SOCLE` : enregistrement + promotion en mémoire, aucun sidecar/fichier écrit ; un processus neuf reste en D0.
5. Contrôles négatifs : fait incomplet → `FAIT_INSUFFISANT` (code 3), sidecar inchangé (octets + mtime), version D1 inchangée ; token unique `à` → `CANDIDAT_UNIQUE` (code 3).

**Vérification exacte**
```
$ python3 -m unittest tools.tests.interactions.test_cli_promotion_sidecar -v
test_chaine_cli_promotion_et_sidecar ... ok
test_sans_socle_promotion_en_memoire_sans_sidecar ... ok
Ran 2 tests in 2.890s
OK
```
Durée réelle : `2,987 s` (< 10 s).

**Observations rapportées**
- `socle version` expose `nom` et `version_dictionnaire` dans deux champs distincts plutôt qu’une chaîne `socle-v1@D0` ; le format `socle-v1@<12 car.>` apparaît dans les messages de refus.
- En mode in-memory, la promotion retourne `ok`/D1 éphémère sans rien persister.
- `FAIT_INSUFFISANT` est évalué avant `DEJA_PRESENT` sur un candidat déjà promu ; le test négatif utilise un candidat neuf `tigre`.
- `git status` : seul `?? tools/tests/interactions/test_cli_promotion_sidecar.py` ajouté, aucun résidu sidecar.

