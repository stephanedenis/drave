# Session DSH — relecture

- identifiant : `791a9665-94a5-458b-a44e-1edafd8c163f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 15:08:17
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A247 : créer UNIQUEMENT `tools/tests/interactions/test_promotion_cibles.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/promotion.py`, `tools/interactions/socle.py`, `tools/interfaces/console.py` (sous-commandes `promotion`, option `--cible`/`--reference-git`), `tools/tests/interactions/test_cli_promotion_sidecar.py` pour le style.

Teste les options de promotion via CLI réelle et/ou HTTP :
- corpus DRAVE_SOCLE temporaire : 3 textes avec `dragon` + 1 avec `à` ;
- `promotion promouvoir --ecart dragon --fait ... --cible noyau --reference-git ref-a247` : ok, `reference_git` == "ref-a247" dans le résultat, `dictionnaire_apres.noyau.structures` contient `dragon` (et pas `nipada.contenus`), extension conservatrice vérifiée (anciennes structures préfixe des nouvelles) ; sidecar 0600, version D1, re-promotion `DEJA_PRESENT` ;
- `cible` invalide (`inconnue`, vide, `None`) → refus nommé `CIBLE_INVALIDE` (HTTP 422 / CLI code 3), aucune écriture (comparer fichiers/octets/modes) ;
- `reference_git` absente → `reference_git` None ; `reference_git` non textuelle (objet/liste/entier) → refus nommé (`PARAMS_INVALIDE`/`REFERENCE_INVALIDE` selon le code réel), pas d'exception ; `reference_git` énorme/longue → acceptée ou refus nommé, pas de crash ;
- promotion sans `--cible` (défaut `nipada`) : `dragon` dans `nipada.contenus` ; deux promotions successives sur deux tokens (`dragon` cible noyau, puis `renard` cible nipada ou inverse) via CLI dans des processus séparés : les deux persistent, JSONL réécrit cohérent, sidecar valide, objets décodables ;
- contrôle négatif : fait invalide avec cible noyau → `FAIT_INSUFFISANT`, état inchangé.
Si un bug réel apparaît, ne corrige pas le produit : donne commande/attendu/obtenu et laisse échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_promotion_cibles -v`. Compte rendu ≤8 lignes : scénarios, sortie exacte unittest, temps, écarts, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers cibles pour comprendre l'API promotion et le style de test.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_cli_promotion_sidecar.py"}`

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

- **grep** `{"pattern": "promotion|promouvoir|\\-\\-cible|reference.git|reference_git|HTTP|422", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py"}`

  ```
Found 14 matches

tools/interfaces/console.py
Line 186:     pro = sous.add_parser("promotion", help="détecter et promouvoir les candidats du socle",
Line 188:     spro = pro.add_subparsers(dest="sous_promotion", required=True)
Line 195:     p = spro.add_parser("promouvoir", parents=[commun])
Line 202:     p.add_argument("--cible", choices=("noyau", "nipada"), default=None)
Line 203:     p.add_argument("--reference-git", default=None)
Line 235:     srv = sous.add_parser("serve", help="serveur HTTP local (API + UI)", parents=[commun])
Line 378:     if cmd == "promotion":
Line 379:         sp = args.sous_promotion
Line 386:             return _requete("promotion.detecter", p)
Line 387:         if sp == "promouvoir":
Line 392:             if args.reference_git is not None:
Line 393:                 p["reference_git"] = args.reference_git
Line 396:             return _requete("promotion.promouvoir", p)
Line 538:                   "promotion detecter|promouvoir, "
  ```

- **bash** `{"command": "wc -l tools/interfaces/console.py && git status --short && git branch --show-current", "description": "Check console size and git status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
577 tools/interfaces/console.py
 M docs/pilotage/en-cours.md
 M docs/pilotage/plan-interactions.md
 M docs/produit/interactions.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/rapport-i10-interfaces.md
?? tools/tests/interactions/test_api_ttl_quota.py
?? tools/tests/interactions/test_cli_serveur_tls_roles.py
?? tools/tests/interactions/test_reports_json_valides.py
s/v7
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 1, "limit": 280}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 280, "limit": 298}`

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
… [14495 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
280:             if args.langue is not None:
281:                 p["langue"] = args.langue
282:             return _requete("format.miroir", p)
283:         if sf == "detecte":
284:             return _requete("format.detecte", {"surface": args.surface})
285:     if cmd == "action" and args.sous_action == "interpreter":
286:         p = {"surface": args.surface, "format": args.format}
287:         if args.domaine is not None:
288:             p["domaine"] = args.domaine
289:         return _requete("action.interpreter", p)
290:     if cmd == "module":
291:         if args.sous_module == "route":
292:             p = {k: v for k, v in (("format", args.format), ("action", args.action),
293:                                    ("domaine", args.domaine), ("regime", args.regime))
294:                  if v is not None}
295:             return _requete("module.route", p)
296:         if args.sous_module == "substituer":
297:             return _requete("module.substituer", {"a": args.a, "b": args.b})
298:     if cmd == "morpion":
299:         if args.sous_morpion == "lire"
… [13609 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration du comportement réel CLI/HTTP avant d'écrire le test.

- **bash** `{"command": "ls tools/tests/interactions/ | head -50 && python3 -m tools.interfaces.console --json promotion promouvoir --help | head -40", "description": "List interaction tests and promotion CLI help", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
__init__.py
__pycache__
test_actions.py
test_api_contrats.py
test_api_diagnostic.py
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
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_cli_sessions_typed.py
test_coherence_catalogue_diagnostic.py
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
test_executeur.py
test_format_csv.py
test_formats.py
test_format_xml.py
test_format_xml_securite.py
test_fuzz_adversarial.py
test_fuzz_cli_argv.py
test_fuzz_commandes.py
test_fuzz_formats_nouveaux.py
test_fuzz_http.py
test_fuzz_sessions_fichier.py
test_fuzz_shell.py
test_fuzz_socle_fichier.py
test_fuzz_validation_schemas.py
test_hotes_reseau.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_integration_bout_en_bout.py
usage: drave-interactions promotio
… [819 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Il est à Paris.\"]\nfait={\"porte\":True,\"controle_negatif\":\"temoin\"}\nwith t … [2202 caractères tronqués]`

  ```
enreg 0 ok
enreg 0 ok
enreg 0 ok
enreg 0 ok
promo noyau 0 ok None
ref_git ref-a247 noyau? False
HTTP /api/commande err 404 b'{"schema": "drave.reponse", "version": 1, "commande": "", "statut": "refus", "resultat": null, "rsn": null, "refus": {"c'
HTTP /commande err 404 b'{"schema": "drave.reponse", "version": 1, "commande": "", "statut": "refus", "resultat": null, "rsn": null, "refus": {"c'
HTTP /api/executer err 404 b'{"schema": "drave.reponse", "version": 1, "commande": "", "statut": "refus", "resultat": null, "rsn": null, "refus": {"c'
HTTP /api/v1/commande 200 b'{"schema": "drave.reponse", "version": 1, "commande": "sante", "statut": "ok", "resultat": {"schema": "drave.info", "ver'
HTTP / err 404 b'{"schema": "drave.reponse", "version": 1, "commande": "", "statut": "refus", "resultat": null, "rsn": null, "refus": {"c'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Il est à Paris.\"]\nfait={\"porte\":True,\"controle_negatif\":\"temoin\"}\nwith t … [2367 caractères tronqués]`

  ```
KEYS ['candidat', 'cout', 'dictionnaire', 'dictionnaire_apres', 'dictionnaire_avant', 'fait', 'ok', 'operation', 'patchs_apres', 'patchs_avant', 'patchs_resorbes', 'reencodage', 'reference_git', 'refus', 'schema', 'trace', 'version']
dictionnaire_apres {"nom": "socle-v1", "version": "f3e56d82424001cc5fadd7773a0faaba9df09926c470b09d5613cab4adba303d"}
dictionnaire keys ['schema', 'version', 'nom', 'noyau', 'nipada', 'patchs'] noyau [':', '!', '?', '\n', 'dragon']
ref_git ref-a247
sidecar exists True 0o600
sidecar keys ['nipada', 'nom', 'noyau', 'patchs', 'schema', 'version']
sidecar noyau last ['?', '\n', 'dragon']
cible 'inconnue' code 3 refus {'code': 'CIBLE_INVALIDE', 'message': "cible inconnue : 'inconnue'"}
cible '' code 3 refus {'code': 'CIBLE_INVALIDE', 'message': "cible inconnue : ''"}
cible None code 3 refus {'code': 'CIBLE_INVALIDE', 'message': 'cible inconnue : None'}
refgit {'x': 1} code 3 statut refus refus {'code': 'DEJA_PRESENT', 'message': "'dragon' est déjà dans le dictionnaire"}
refgit ['a'] code 3 statut refus refus {'code': 'DEJA_PRESENT', 'message': "'dragon' est déjà dans le dictionnaire"}
refgit 123 code 3 statut refus refus {'code': 'DEJA_PRESENT', 'message': 
… [41 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile, urllib.request, urllib.error, time\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Il est à Paris.\"]\nfait={\"porte\":True,\"co … [3962 caractères tronqués]`

  ```
FRESH refgit {'x': 1} code 0 statut ok refus None result ref_git {'x': 1}
FRESH refgit ['a'] code 0 statut ok refus None result ref_git ['a']
FRESH refgit 123 code 0 statut ok refus None result ref_git 123
DEFAULT cible code 0 nipada? True noyau? False
dictionnaire_apres {'nom': 'socle-v1', 'version': '543201b97c126772e9fa0b3398d8c054a1be704ffb03837c14c3642adc8830b6'}
sidecar nipada? True
HUGE rc 0 stderr 
HUGE statut ok len ref 100000 refus None
HTTP cible 'inconnue' status 422 body b'{"schema": "drave.reponse", "version": 1, "commande": "promotion.promouvoir", "statut": "refus", "resultat": {"schema": "drave.promotion", "version": 1, "operation": "promouvoir", "ok": false, "refus"'
HTTP cible '' status 422 body b'{"schema": "drave.reponse", "version": 1, "commande": "promotion.promouvoir", "statut": "refus", "resultat": {"schema": "drave.promotion", "version": 1, "operation": "promouvoir", "ok": false, "refus"'
HTTP cible None status 422 body b'{"schema": "drave.reponse", "version": 1, "commande": "promotion.promouvoir", "statut": "refus", "resultat": {"schema": "drave.promotion", "version": 1, "operation": "promouvoir", "ok": false, "refus"'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile, urllib.request, urllib.error, time\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Il est à Paris.\"]\nfait={\"porte\":True,\"co … [1716 caractères tronqués]`

  ```
HTTP rg {'x': 1} status 200 statut ok refus None ref_git {'x': 1}
HTTP rg ['a'] status 422 body b'{"schema": "drave.reponse", "version": 1, "commande": "promotion.promouvoir", "statut": "refus", "resultat": {"schema": "drave.promotion", "version": 1, "operation": "promouvoir", "ok": false, "refus": {"code": "DEJA_PRESENT", "message": "\'dragon\' es'
HTTP rg 123 status 422 body b'{"schema": "drave.reponse", "version": 1, "commande": "promotion.promouvoir", "statut": "refus", "resultat": {"schema": "drave.promotion", "version": 1, "operation": "promouvoir", "ok": false, "refus": {"code": "DEJA_PRESENT", "message": "\'dragon\' es'
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport subprocess, sys, time\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\nt=time.time()\nfor _ in range(5):\n    subprocess.run([sys.executable,'-m','tools.interfaces.console','--json','sante'],cwd=R,capture_output=True,text=True)\nprint('avg', (time.time()-t) … [117 caractères tronqués]`

  ```
avg 0.16428380012512206
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\"]\nfait={\"porte\":True,\"controle_negatif\":\"temoin\"}\nwith tempfile.TemporaryDir … [826 caractères tronqués]`

  ```
rc 0 files ['socle.jsonl', 'socle.jsonl.dico.json', 'socle.jsonl.lock']
statut ok refus None
socle lines 3
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Le renard dort.\",\"Le renard mange.\",\"Le renard est sur le toit.\",\"Il est à  … [2380 caractères tronqués]`

  ```
promo1 0 ok None
after1 sidecar exists True socle lines 7
side1 noyau dragon? True
promo2 0 ok None
after2 lines 7 lock exists True
dico2 noyau dragon? True nipada renard? True
dico2 keys ['nipada', 'nom', 'noyau', 'patchs', 'schema', 'version']
n lines 7 dict versions Counter({'e8002741': 7})
patch ecarts {'à'}
socle version result {'schema': 'drave.socle', 'version': 1, 'operation': 'version', 'ok': True, 'refus': None, 'trace': [], 'cout': {}, 'version_dictionnaire': 'e80027418b8dc95db7c24561d95011869828a1bb0b5512f387ea45e7485623a3', 'nom': 'socle-v1'}
decode 0 ok None Le dragon mange.
decode 0 ok None Le renard dort.
decode 0 ok None Le dragon est sur le toit.
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, pathlib, subprocess, sys, tempfile\nR='/home/stephane/Data13TB/stephane/GitHub/Qtrinet'\ntextes=[\"Le dragon dort.\",\"Le dragon mange.\",\"Le dragon est sur le toit.\",\"Il est à Paris.\"]\nwith tempfile.TemporaryDirectory() as d:\n    env=dict(os.env … [1007 caractères tronqués]`

  ```
after enreg ['socle.jsonl', 'socle.jsonl.lock']
after invalid 3 {'code': 'CIBLE_INVALIDE', 'message': "cible inconnue : 'inconnue'"} ['socle.jsonl', 'socle.jsonl.lock']
  ```

### 🤖 Assistant

⏵ Rédaction du test unittest couvrant toutes les options de promotion.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_promotion_cibles.py", "content": "#!/usr/bin/env python3\n\"\"\"test_promotion_cibles.py — A247 : options de promotion (`--cible`, `--reference-git`).\"\"\"\nfrom __future__ import annotations\n\nimport json … [20880 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_promotion_cibles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de la vérification unittest demandée et mesure du temps.

- **bash** `{"command": "/usr/bin/time -f 'TEMPS=%e s' python3 -m unittest tools.tests.interactions.test_promotion_cibles -v 2>&1; echo \"EXIT=$?\"", "description": "Run the new promotion options unittest suite", "timeoutMs": 30000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
test_cible_par_defaut_nipada (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_cible_par_defaut_nipada) ... ok
test_cibles_invalides_refusees_sans_ecriture_cli_et_http (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_cibles_invalides_refusees_sans_ecriture_cli_et_http) ... ok
test_controle_negatif_fait_invalide_sans_ecriture (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_controle_negatif_fait_invalide_sans_ecriture) ... ok
test_deux_promotions_successives_processus_separes (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_deux_promotions_successives_processus_separes) ... ok
test_noyau_reference_git_extension_sidecar_et_re_promotion (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_noyau_reference_git_extension_sidecar_et_re_promotion) ... 
  test_noyau_reference_git_extension_sidecar_et_re_promotion (tools.tests.interactions.test_promotion_cibles.TestPromotionCibles.test_noyau_reference_git_extension_sidecar_et_re_promotion) [dictionnaire_apres expose noyau.structures] ... FAIL
test_reference_git_absente_non_textuelle_et_tres_longue (tools.tests.interactions.test_
… [5435 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état git et de l'absence de fichiers parasites.

- **bash** `{"command": "git status --short && pgrep -af 'tools.interfaces.console serve' || true", "description": "Check git status and leftover server processes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/README.md
 M journal/sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/digest.md
 M journal/sessions/14b1c5cc-81b4-46a0-895f-f8a9ba25d247/rapport.md
 M journal/sessions/395388c9-685b-4024-9552-cddf41a67023/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/5c5afa17-316b-4d7f-bed5-bc70e07b9f07/rapport.md
 M journal/sessions/746cc83e-2784-42ec-a24e-cfc1f745b61b/rapport.md
 M journal/sessions/7d07b5ba-25f1-489f-98fd-5954d9fe805a/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
M  pyproject.toml
M  reports/rapport-i10-interfaces.md
A  tools/tests/interactions/test_api_ttl_quota.py
A  tools/tests/interactions/test_cli_serveur_tls_roles.py
M  tools/tests/interactions/test_paquet_programme_i.py
A  tools/tests/interactions/test_reports_json_valides.py
A  tools/tests/interactions/test_
… [585 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A247 terminé — fichier créé uniquement : tools/tests/interactions/test_promotion_cibles.py (aucun autre fichier modifié, aucun commit).\nScénarios testés via CLI réelle + HTTP local : noyau/ref-a247/extension conservatrice/sidecar 0600 … [1585 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Transmission du compte rendu final A247.

Fichier créé uniquement : `tools/tests/interactions/test_promotion_cibles.py` (aucun autre fichier modifié, aucun commit).
Scénarios couverts via CLI réelle et HTTP : noyau/ref-a247/extension conservatrice/sidecar 0600/D1/re-promotion `DEJA_PRESENT` ; cibles invalides (`CIBLE_INVALIDE`, CLI code 3, HTTP 422, état inchangé) ; `reference_git` absente, non textuelle, très longue ; défaut `nipada` ; deux promotions successives en processus séparés ; contrôle négatif `FAIT_INSUFFISANT`.
Commande : `python3 -m unittest tools.tests.interactions.test_promotion_cibles -v` → exit 1, temps 6,45 s.
Sortie exacte finale : `Ran 6 tests in 6.303s` / `FAILED (failures=4)`.
Écart 1 : `resultat.dictionnaire_apres` n'expose que `{nom, version}` ; `noyau.structures` absent (dictionnaire complet sous `resultat.dictionnaire`).
Écart 2 : `reference_git` objet/liste/entier acceptée HTTP 200 `statut=ok` au lieu d'un refus nommé `PARAMS_INVALIDE`/`REFERENCE_INVALIDE`, sans exception.
Résultat envoyé au parent ; aucun serveur résiduel.

