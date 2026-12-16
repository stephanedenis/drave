# Session DSH — relecture

- identifiant : `204d383f-123e-4fea-ab71-f1a299c82f92`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:26:58
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A172 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_shell.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/console.py` (fonction `shell`) et `tools/tests/interactions/test_shell_console.py` pour le style.

Test de robustesse du mode `shell` (REPL) avec stdin scripté et `random.Random(20261216)` :
- génère ~4 scripts de 20–30 lignes (80–100 lignes au total) : commandes valides (`sante`, `version`, `format lire`, `maths calculer`, `exec --requete`), inconnues, groupes sans sous-commandes, options inconnues, JSON invalide/cassé, guillemets non fermés, lignes vides/espaces, Unicode, très longues (500 car.), `quitter`, `exit`, `q`, `aide`, `help`, `serve`, `shell` ; ajoute un test sans `quitter` (EOF) et un stdin vide.
- lance chaque script via subprocess `python3 -m tools.interfaces.console --json shell`? (vérifie si `--json` est accepté avant `shell` ; sinon `shell` sans `--json` ou selon le parseur), stdin=script, timeout 10 s, env sans DRAVE_SOCLE/DRAVE_SESSIONS/DRAVE_API_TOKEN (ou avec un jeton factice `secret-A172` pour vérifier l'absence de fuite) ;
- vérifie : code de sortie 0 (ou 5 si usage invalid du parseur ? observe le contrat de `shell` : A44 a établi 0 pour quitter/EOF), aucun `Traceback` ni blocage/timeout, stderr éventuel contient des messages d'erreur lisibles (`ligne illisible`, `erreur d'usage`, `commande indisponible dans le shell`, `refus ...`) sans crash, stdout contient `sante : ok` si `sante` valide est présent, aucune fuite de jeton, le shell continue après une ligne invalide.
- contrôle négatif : script avec une seule ligne `inconnue` puis `quitter` → code 0, pas de crash, stderr signale l'erreur ; un script entièrement vide → code 0.
- déterministe (même script → mêmes stdout/stderr/code).
Si un vrai bug (traceback, timeout, code inattendu) apparaît, ne corrige pas le produit : donne script/attendu/obtenu et laisse échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_fuzz_shell -v`. Rends : nombre de scripts/lignes, seed, temps, sortie exacte, bugs éventuels, fichier créé. Ne commit pas.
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

- **bash** `{"command": "git branch --show-current && git status --short | head -20 && ls tools/tests/interactions/", "description": "Check branch, status and test directory", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/6bdad588-dcf0-4407-96f3-31d586dcae96/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c806b1b8-40ee-436c-8a01-34c619eca8ae/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/rapport-i08-promotion.md
M  reports/rapport-i10-interfaces.md
M  tools/interactions/actions.py
M  tools/interactions/sessions.py
M  tools/interfaces/commandes.py
A  tools/tests/interactions/test_api_executeur.py
A  tools/tests/interactions/test_cli_sessions_typed.py
A  tools/tests/interactions/test_concurrence_promotion.py
M  tools/tests/interactions/test_drvm_modeles.py
A  tools/tests/interactions/test_fuzz_commandes.py
M  tools/tests/interactions/test_socle_sidecar.py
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

… [1110 caractères tronqués]
  ```

- **grep** `{"pattern": "def shell|def _cmd_shell|shell", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py"}`

  ```
Found 8 matches

tools/interfaces/console.py
Line 2: """console.py — I10 : l'adaptateur console (sous-commandes + REPL `shell`).
Line 14:   python3 -m tools.interfaces.console shell
Line 234:     sous.add_parser("shell", help="REPL interactive", parents=[commun])
Line 490:     if args.commande == "shell":
Line 491:         return shell(json_mode=bool(getattr(args, "json", False)))
Line 508: def shell(json_mode: bool = False) -> int:
Line 547:         if args.commande in ("shell", "serve"):
Line 548:             print("commande indisponible dans le shell", file=sys.stderr)
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_shell_console.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_shell_console.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_shell_console.py — A44 : tests du REPL `shell` de la console (sous-processus).
3: 
4: Le shell est testé par sous-processus avec un stdin scripté, sans DRAVE_SOCLE ni
5: DRAVE_SESSIONS (magasin de sessions en mémoire, aucun fichier du dépôt touché).
6: Les tests vérifient : démarrage, lecture ligne par ligne, commandes simples,
7: continuité après commande inconnue ou refus, persistance en processus des sessions,
8: sortie propre sur `quitter` et sur EOF (Ctrl-D), et absence de fuite de jeton/secret.
9: """
10: from __future__ import annotations
11: 
12: import json
13: import os
14: import pathlib
15: import subprocess
16: import sys
17: import tempfile
18: import unittest
19: 
20: RACINE = pathlib.Path(__file__).resolve().parents[3]
21: TIMEOUT = 10
22: 
23: 
24: def _environnement(extra: dict[str, str] | None = None) -> dict[str, str]:
25:     """Environnement propre, sans configuration persistante ni secret hérité."""
26:     env = dict(os.environ)
27:     for cle in (
28:         "DRAVE_SOCLE",
29:         
… [8112 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 500, "limit": 120}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 210, "limit": 40}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 460, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
500:         return 0
501:     if args.commande == "diagnostic":
502:         return _sortir(args, _reponse_diagnostic())
503:     req = _construire_requete(args)
504:     rep = C.executer(req)
505:     return _sortir(args, rep)
506: 
507: 
508: def shell(json_mode: bool = False) -> int:
509:     """REPL minimale : lit des lignes, les route vers le même parseur."""
510:     parseur = construire_parseur()
511:     interactif = sys.stdin.isatty()
512:     if interactif:
513:         print("drave-interactions — tapez `aide`, `sante` ou `quitter`.")
514:     while True:
515:         try:
516:             ligne = input("drave> ") if interactif else sys.stdin.readline()
517:         except EOFError:
518:             break
519:         if not ligne:
520:             break
521:         ligne = ligne.strip()
522:         if not ligne:
523:             continue
524:         try:
525:             jetons = shlex.split(ligne)
526:         except ValueError as exc:
527:             print(f"ligne illisible : {exc}", file=sys.stderr)
528:             continue
529:         if not jet
… [1976 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
210:     p.add_argument("--genre", choices=("interaction", "executeur"), default="interaction")
211:     p.add_argument("--permission", action="append", nargs="+", default=None, metavar="P",
212:                    help="permission de session (répétable)")
213:     p.add_argument("--max-noeuds", type=int, default=50)
214:     p.add_argument("--ttl", type=float, default=None, help="TTL en secondes")
215:     p.add_argument("--etat", default=None, help="état initial JSON (genre executeur)")
216:     p = sses.add_parser("lister", parents=[commun])
217:     p = sses.add_parser("evenement", parents=[commun])
218:     p.add_argument("--session-id", required=True)
219:     p.add_argument("--evenement", required=True, help="événement JSON")
220:     p = sses.add_parser("executer", parents=[commun])
221:     p.add_argument("--session-id", required=True)
222:     p.add_argument("--action", required=True, help="action RSN en JSON")
223:     p.add_argument("--contexte", default=None, help="contexte d'exécution JSON")
224:     p = sses.add_parser("annuler", parents=[commun])
225:
… [1806 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
460:         else:
461:             print(f"{res.get('operation')} · format={res.get('format')} · "
462:                   f"ok={res.get('ok')} · empreinte={res.get('empreinte')}")
463:     elif res.get("corps"):
464:         print(f"{res.get('capacite') or res.get('schema')} · empreinte={res.get('empreinte')}")
465:     elif res.get("texte_cible") is not None:
466:         print(res["texte_cible"])
467:     elif res.get("decision") is not None:
468:         print(f"decision={res['decision'].get('coup')} · methode={res['decision'].get('methode')}")
469:     elif res.get("resultat") is not None and isinstance(res.get("resultat"), dict):
470:         print(f"{res.get('operation')} : {res['resultat']}")
471:     else:
472:         print(f"{reponse['commande']} : ok")
473: 
474: 
475: def _sortir(args: argparse.Namespace, reponse: dict) -> int:
476:     if getattr(args, "json", False):
477:         print(json.dumps(reponse, ensure_ascii=False, indent=1))
478:     else:
479:         _humain(reponse)
480:     return C.code_console(reponse)
481: 
482: 
483: def _executer(ar
… [1191 caractères tronqués]
  ```

- **grep** `{"pattern": "commun|--json", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py"}`

  ```
Found 52 matches

tools/interfaces/console.py
Line 6: 4 dépendance absente, 5 usage, 1 autre erreur. `--json` sort la réponse canonique (y compris
Line 12:   python3 -m tools.interfaces.console --json sante
Line 13:   python3 -m tools.interfaces.console --json format lire '<h1>T</h1>'
Line 42: def _commun() -> ParserUsage:
Line 44:     p.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
Line 63:     commun = _commun()
Line 66:     ap.add_argument("--json", action="store_true", help="sortie JSON canonique")
Line 73:         sous.add_parser(nom, help=aide, parents=[commun])
Line 76:                           parents=[commun])
Line 78:     p = sfmt.add_parser("lire", parents=[commun])
Line 83:     p = sfmt.add_parser("rendre", parents=[commun])
Line 87:     p = sfmt.add_parser("miroir", parents=[commun])
Line 91:     p = sfmt.add_parser("detecte", parents=[commun])
Line 94:     act = sous.add_parser("action", help="interpréter une action", parents=[commun])
Line 96:     p = sact.add_parser("interpreter", parents=[commun])
Line 101:     mod = sous.add_parser("module", help="router ou substituer un module", parents=[commun])
Line 103:     p = smod.add_parser("route"
… [2412 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m tools.interfaces.console --json shell <<'EOF'\nsante\nquitter\nEOF\necho \"code=$?\"\npython3 -m tools.interfaces.console shell --json <<'EOF'\nsante\nquitter\nEOF\necho \"code2=$?\"", "description": "Test --json placement before shell", "workdir": "/home/stephane/Data13TB/st … [23 caractères tronqués]`

  ```
sante : ok
code=0
sante : ok
code2=0
[stderr]
  [json] sante
  [json] sante
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 32, "limit": 45}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py", "offset": 1, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/console.py</path>
<type>file</type>
<content>
32:     def error(self, message: str) -> None:  # type: ignore[override]
33:         self.print_usage(sys.stderr)
34:         print(f"{self.prog}: erreur d'usage : {message}", file=sys.stderr)
35:         raise SystemExit(5)
36: 
37: 
38: def _requete(commande: str, params: dict) -> dict:
39:     return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}
40: 
41: 
42: def _commun() -> ParserUsage:
43:     p = ParserUsage(add_help=False)
44:     p.add_argument("--json", action="store_true", default=argparse.SUPPRESS,
45:                    help="sortie JSON canonique")
46:     return p
47: 
48: 
49: def _json_arg(valeur: str, nom: str) -> Any:
50:     try:
51:         return json.loads(valeur)
52:     except (json.JSONDecodeError, ValueError) as exc:
53:         print(f"{nom} JSON illisible : {exc}", file=sys.stderr)
54:         raise SystemExit(5) from exc
55: 
56: 
57: def _liste(valeurs: list[list[str]] | None) -> list[str]:
58:     """Aplatit une option répétable (`--permission a b --permission c`)."""
59:     return [v for groupe in
… [1042 caractères tronqués]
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
… [269 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport subprocess, sys, os\nenv = dict(os.environ)\nfor k in (\"DRAVE_SOCLE\",\"DRAVE_SESSIONS\",\"DRAVE_API_TOKEN\",\"DRAVE_JETONS_FICHIER\",\"DRAVE_TLS_CERT\",\"DRAVE_TLS_KEY\"):\n    env.pop(k, None)\nenv[\"PYTHONDONTWRITEBYTECODE\"]=\"1\"\nenv[\"DRAVE_API_TOKEN\"]= … [835 caractères tronqués]`

  ```
CODE 5
---OUT---

---ERR---
usage: drave-interactions format [-h] [--json]
                                 {lire,rendre,miroir,detecte} ...
drave-interactions format: erreur d'usage : the following arguments are required: sous_format
usage: drave-interactions maths [-h] [--json] {calculer,deriver,resoudre} ...
drave-interactions maths: erreur d'usage : the following arguments are required: sous_maths
usage: drave-interactions exec [-h] [--json] --requete REQUETE
drave-interactions exec: erreur d'usage : the following arguments are required: --requete
usage: drave-interactions [-h] [--json] [--version]
                          {sante,version,capacites,diagnostic,format,action,module,interaction,morpion,maths,traduire,executeur,socle,promotion,session,exec,shell,serve} ...
drave-interactions: erreur d'usage : unrecognized arguments: --option-inconnue
  [json] exec --requete '{json casse'
requête JSON illisible : Expecting property name enclosed in double quotes: line 1 column 2 (char 1)

LENERR 974
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport subprocess, sys, os\nenv = dict(os.environ)\nfor k in (\"DRAVE_SOCLE\",\"DRAVE_SESSIONS\",\"DRAVE_API_TOKEN\",\"DRAVE_JETONS_FICHIER\",\"DRAVE_TLS_CERT\",\"DRAVE_TLS_KEY\"):\n    env.pop(k, None)\nenv[\"PYTHONDONTWRITEBYTECODE\"]=\"1\"\nenv[\"DRAVE_API_TOKEN\"]= … [797 caractères tronqués]`

  ```
CODE 0
---OUT---
version : ok
commandes : sante, version, capacites, format lire|rendre|miroir|detecte, action interpreter, module route|substituer, interaction rejouer, morpion lire|coup|decision, maths calculer|deriver|resoudre, traduire, executeur executer, socle enregistrer|lire|decoder|diff|version|candidats, promotion detecter|promouvoir, session creer|lister|evenement|executer|annuler|audit|fermer, exec, quitter
commandes : sante, version, capacites, format lire|rendre|miroir|detecte, action interpreter, module route|substituer, interaction rejouer, morpion lire|coup|decision, maths calculer|deriver|resoudre, traduire, executeur executer, socle enregistrer|lire|decoder|diff|version|candidats, promotion detecter|promouvoir, session creer|lister|evenement|executer|annuler|audit|fermer, exec, quitter
sante : ok

---ERR (tail)---
usage: drave-interactions format [-h] [--json]
                                 {lire,rendre,miroir,detecte} ...
drave-interactions format: erreur d'usage : the following arguments are required: sous_format
usage: drave-interactions maths [-h] [--json] {calculer,deriver,resoudre} ...
drave-interactions maths: erreur d'usage : the following arguments are
… [2204 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport subprocess, sys, os\nenv = dict(os.environ)\nfor k in (\"DRAVE_SOCLE\",\"DRAVE_SESSIONS\",\"DRAVE_API_TOKEN\",\"DRAVE_JETONS_FICHIER\",\"DRAVE_TLS_CERT\",\"DRAVE_TLS_KEY\"):\n    env.pop(k, None)\nenv[\"PYTHONDONTWRITEBYTECODE\"]=\"1\"\nenv[\"DRAVE_API_TOKEN\"]= … [738 caractères tronqués]`

  ```
=== inconnue CODE 0
OUT: ''
ERR: "usage: drave-interactions [-h] [--json] [--version]\n                          {sante,version,capacites,diagnostic,format,action,module,interaction,morpion,maths,traduire,executeur,socle,promotion,session,exec,shell,serve} ...\ndrave-interactions: erreur d'usage : argument commande: invalid choice: 'inconnue' (choose from 'sante', 'version', 'capacites', 'diagnostic', 'format', 'action', 'module', 'interaction', 'morpion', 'maths', 'traduire', 'executeur', 'socle', 'promotion', 'session', 'exec', 'shell', 'serve')\n"
=== json_casse CODE 5
OUT: ''
ERR: "  [json] exec --requete '{json casse'\nrequête JSON illisible : Expecting property name enclosed in double quotes: line 1 column 2 (char 1)\n"
=== vide CODE 0
OUT: ''
ERR: ''
=== eof CODE 0
OUT: 'sante : ok\nversion : ok\n'
ERR: '  [json] sante\n  [json] version\n'
=== format_inconnu CODE 0
OUT: 'sante : ok\n'
ERR: "  [json] format lire 'x' --format inconnu\nrefus FORMAT_INCONNU : format inconnu : 'inconnu'\n  [json] sante\n"
  ```

### 🤖 Assistant

⏵ Création du test fuzz `test_fuzz_shell.py` (seed 20261216, 4 scripts générés)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_shell.py", "content": "#!/usr/bin/env python3\n\"\"\"test_fuzz_shell.py — A172 : robustesse du REPL `shell` de la console (fuzz déterministe).\n\nGénère 4 scripts de 20 à 30 lignes (80 à 100 lignes au t … [13710 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_shell.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test fuzz et mesure du temps

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tools.tests.interactions.test_fuzz_shell -v; echo \"EXIT=$?\"", "description": "Run fuzz shell unittest suite verbosely", "timeoutMs": 120000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
EXIT=1
[stderr]
test_controle_negatif_inconnue_puis_quitter (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_controle_negatif_inconnue_puis_quitter)
Une commande inconnue suivie de `quitter` : code 0, pas de crash, erreur lisible. ... ok
test_determinisme_meme_script_memes_sorties (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_determinisme_meme_script_memes_sorties)
Deux exécutions du même script donnent le même code, stdout et stderr. ... ok
test_generation_calibrage_couverture_et_determinisme (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_generation_calibrage_couverture_et_determinisme)
La génération est déterministe, calibrée (4 scripts, 80–100 lignes) et couvrante. ... FAIL
test_json_casse_signale_sans_quitter_le_shell (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_json_casse_signale_sans_quitter_le_shell)
Contrôle ciblé : un JSON cassé doit être signalé et le shell doit continuer. ... FAIL
test_sans_quitter_eof_code_zero (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_sans_quitter_eof_code_zero)
Un script sans `quitter` se termine proprement sur EOF (code 0). ... ok
test_scripts_fuzz_robustesse (tools.tests.int
… [28255 caractères tronqués]
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nimport time\nfrom tools.tests.interactions import test_fuzz_shell as T\nscripts = T._generer_scripts()\nprint(\"scripts:\", len(scripts))\nprint(\"lignes par script:\", [len(s.splitlines()) for s in scripts], \"total:\", sum(len(s.splitlines() … [260 caractères tronqués]`

  ```
scripts: 4
lignes par script: [26, 24, 22, 26] total: 98
--- script 1 ---
version --zzz
format
  	 
zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz
maths calculer '2+2' --bavard
commande_fantome
serve
xyzzy
version --zzz
maths calculer '2+2'
version
sante
zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz
… [780 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'assertion de couverture sur `exec --requete`

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_shell.py", "old_string": "        for marqueur in (\"sante\", \"version\", FORMAT_HTML, \"maths calculer '2+2'\",\n                         \"exec --requete\", \"serve\", \"shell\", \"aide\", \"help\",\ … [510 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_shell.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance du test après correction et chronométrage

- **bash** `{"command": "start=$(date +%s%N); PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tools.tests.interactions.test_fuzz_shell -v > /tmp/a172_unittest.txt 2>&1; code=$?; end=$(date +%s%N); echo \"EXIT=$code\"; echo \"DUREE_MS=$(( (end - start) / 1000000 ))\"; grep -E \"^(test_|  test_|Ran |OK|FAILED|FAIL: … [203 caractères tronqués]`

  ```
EXIT=1
DUREE_MS=1918
test_controle_negatif_inconnue_puis_quitter (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_controle_negatif_inconnue_puis_quitter)
test_determinisme_meme_script_memes_sorties (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_determinisme_meme_script_memes_sorties)
test_generation_calibrage_couverture_et_determinisme (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_generation_calibrage_couverture_et_determinisme)
test_json_casse_signale_sans_quitter_le_shell (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_json_casse_signale_sans_quitter_le_shell)
test_sans_quitter_eof_code_zero (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_sans_quitter_eof_code_zero)
test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse)
  test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=1)
  test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=2)
  test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShel
… [1031 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"^FAIL:\" /tmp/a172_unittest.txt; grep -n \"^Ran \\|^FAILED\\|^OK\" /tmp/a172_unittest.txt; python3 - <<'PY'\nfrom tools.tests.interactions import test_fuzz_shell as T\ns = T._generer_scripts()\nprint(\"tailles:\", [len(x.splitlines()) for x in s], \"total:\", sum(len(x.splitli … [152 caractères tronqués]`

  ```
25:FAIL: test_json_casse_signale_sans_quitter_le_shell (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_json_casse_signale_sans_quitter_le_shell)
39:FAIL: test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=1)
62:FAIL: test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=2)
85:FAIL: test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=3)
108:FAIL: test_scripts_fuzz_robustesse (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_scripts_fuzz_robustesse) (script=4)
131:Ran 7 tests in 1.816s
133:FAILED (failures=5)
tailles: [26, 24, 22, 26] total: 98
  ```

- **bash** `{"command": "git diff --stat -- tools/tests/interactions/test_fuzz_shell.py; git status --short -- tools/tests/interactions/test_fuzz_shell.py; find tools/tests/interactions -maxdepth 1 -name 'test_fuzz_shell.py' -printf '%p %s octets\\n'", "description": "Verify only new test file changed", "workdi … [54 caractères tronqués]`

  ```
?? tools/tests/interactions/test_fuzz_shell.py
tools/tests/interactions/test_fuzz_shell.py 13270 octets
  ```

- **read** `{"file_path": "/tmp/a172_unittest.txt", "offset": 1, "limit": 38}`

  ```
<path>/tmp/a172_unittest.txt</path>
<type>file</type>
<content>
1: test_controle_negatif_inconnue_puis_quitter (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_controle_negatif_inconnue_puis_quitter)
2: Une commande inconnue suivie de `quitter` : code 0, pas de crash, erreur lisible. ... ok
3: test_determinisme_meme_script_memes_sorties (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_determinisme_meme_script_memes_sorties)
4: Deux exécutions du même script donnent le même code, stdout et stderr. ... ok
5: test_generation_calibrage_couverture_et_determinisme (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_generation_calibrage_couverture_et_determinisme)
6: La génération est déterministe, calibrée (4 scripts, 80–100 lignes) et couvrante. ... ok
7: test_json_casse_signale_sans_quitter_le_shell (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_json_casse_signale_sans_quitter_le_shell)
8: Contrôle ciblé : un JSON cassé doit être signalé et le shell doit continuer. ... FAIL
9: test_sans_quitter_eof_code_zero (tools.tests.interactions.test_fuzz_shell.TestFuzzShell.test_sans_quitter_eof_code_zero)
10: Un script sans `quitter` se termine prop
… [2516 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des caches Python créés et du périmètre modifié

- **bash** `{"command": "ls -l --time-style=full-iso tools/tests/interactions/__pycache__/*test_fuzz_shell* 2>/dev/null || echo \"aucun cache test_fuzz_shell\"; ls -l --time-style=full-iso tools/interactions/__pycache__/*console* 2>/dev/null | head -5", "description": "Check for generated bytecode caches", "wor … [57 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 21425 2026-12-16 14:30:41.637713103 -0500 tools/tests/interactions/__pycache__/test_fuzz_shell.cpython-313.pyc
  ```

- **bash** `{"command": "rm -v /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/__pycache__/test_fuzz_shell.cpython-313.pyc && ls tools/tests/interactions/__pycache__/*test_fuzz_shell* 2>/dev/null || echo \"cache supprimé\" && git status --short | grep -E \"test_fuzz_shell|^\\?\\?\" | he … [125 caractères tronqués]`

  ```
removed '/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/__pycache__/test_fuzz_shell.cpython-313.pyc'
cache supprimé
?? tools/tests/interactions/test_fuzz_cli_argv.py
?? tools/tests/interactions/test_fuzz_shell.py
  ```

### 🤖 Assistant

⏵ Envoi du rapport A172 à l'agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A172 terminé (partiel volontaire : bug produit réel laissé en échec, aucun correctif produit).\n\nFichier créé uniquement : `tools/tests/interactions/test_fuzz_shell.py` (13 270 octets, unittest stdlib, français). Aucun autre fichier m … [2763 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Rapport final A172 : test créé, bug produit laissé en échec

**Fichier créé** : `tools/tests/interactions/test_fuzz_shell.py` (seul fichier modifié ; aucun commit, aucun autre fichier touché, cache `.pyc` de test nettoyé).

**Vérification parseur** : `--json` est bien accepté avant `shell` (`python3 -m tools.interfaces.console --json shell` → code 0, `sante : ok`, et `[json] sante` sur stderr). Les tests utilisent donc `--json shell`.

**Génération** : `random.Random(20261216)` ; 4 scripts de `[26, 24, 22, 26]` lignes = **98 lignes** (20–30 par script, 80–100 au total). Couverture : commandes valides (`sante`, `version`, `format lire`, `maths calculer`, `exec --requete`), inconnues, groupes sans sous-commande, options inconnues, JSON cassé, guillemets non fermés, lignes vides/espaces, Unicode, lignes de 500 caractères, `quitter`/`exit`/`q`, `aide`/`help`, `serve`, `shell`. Env assaini, jeton factice `secret-A172` vérifié sans fuite, timeout 10 s.

**Commande et temps** :
`python3 -m unittest tools.tests.interactions.test_fuzz_shell -v`
→ `Ran 7 tests in 1.816s` ; `FAILED (failures=5)` (1,918 ms wall).

**Sortie exacte (résumé)** :
- ok : `test_controle_negatif_inconnue_puis_quitter` (code 0, stderr `erreur d'usage` + `inconnue`)
- ok : `test_determinisme_meme_script_memes_sorties`
- ok : `test_generation_calibrage_couverture_et_determinisme`
- ok : `test_sans_quitter_eof_code_zero`
- ok : `test_stdin_vide_code_zero`
- FAIL : `test_json_casse_signale_sans_quitter_le_shell`
- FAIL : `test_scripts_fuzz_robustesse` (script=1, 2, 3, 4)

Aucun `Traceback` ni timeout.

**Bug produit réel (cause des 5 échecs)** : un JSON cassé tue le REPL avec code 5 au lieu de continuer.
- Script : `exec --requete '{json casse'\nsante\nquitter\n`
- Attendu : code 0, stderr `requête JSON illisible ...`, puis `sante : ok`.
- Obtenu : code 5, stdout `''`, stderr :
  `  [json] exec --requete '{json casse'`
  `requête JSON illisible : Expecting property name enclosed in double quotes: line 1 column 2 (char 1)`
- Cause : dans `shell()` de `tools/interfaces/console.py`, seuls `parse_args` sont sous `try/except SystemExit` ; `_construire_requete`/`_json_arg` lèvent `SystemExit(5)` hors capture et interrompent le shell (lignes suivantes non exécutées). Aucun correctif produit appliqué, conformément à la consigne.

