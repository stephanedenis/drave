# Session DSH — relecture

- identifiant : `ac3c78f0-dbe5-4827-8316-4f6337bce5dc`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:53:32
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A221 : créer UNIQUEMENT `tools/tests/interactions/test_api_socle_corrompu.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interfaces/serveur.py`, `tools/interfaces/commandes.py` (sidecar `_lire_dictionnaire_actif`, A146), `tools/tests/interactions/test_api_socle_promotion.py` pour le style.

Teste le comportement HTTP quand le sidecar du dictionnaire est corrompu (A146) :
- serveur éphémère `127.0.0.1:0` sans jeton (ou avec jeton, au choix) avec `socle_path` temporaire ; enregistre 3 textes `dragon` via HTTP, promeus `dragon` via `promotion.promouvoir` → sidecar `socle.jsonl.dico.json` valide D1 ; puis corromps le sidecar (JSON cassé `{`, dictionnaire invalide `{"schema":"drave.dictionnaire"}`, fichier vide) et vérifie via HTTP : `POST /api/v1/commande` `socle.version` → HTTP 422, statut refus, code `DICTIONNAIRE_ACTIF_INVALIDE`, message non vide ; `socle.decoder` d'un objet D0 capturé → 422 `DICTIONNAIRE_ACTIF_INVALIDE` ; `socle.enregistrer` → 422 `DICTIONNAIRE_ACTIF_INVALIDE` (pas de réécriture silencieuse du sidecar : vérifier octets inchangés) ; `promotion.promouvoir` → 422 `DICTIONNAIRE_ACTIF_INVALIDE` ; aucune réponse 500 ni `Traceback` ; le sidecar corrompu n'est pas réparé/écrasé.
- vérifie que les routes non-socle restent vivantes : `GET /api/v1/sante` 200, `GET /api/v1/diagnostic` 200 (16/16), `POST /api/v1/commande` `sante` 200 ; puis restaure un sidecar valide et vérifie que `socle.version` redevient 200/D1.
- contrôle négatif : un sidecar valide D0 absent (pas de fichier) → `socle.version` 200/D0 ; un JSONL socle corrompu (ligne invalide) → `socle.version`? (observe code réel : `SOCLE_CORROMPU` 422 probable) ; asserte le refus nommé sans 500.
Si un bug réel apparaît (500, fuite, sidecar réparé silencieusement, mauvais code), ne corrige pas le produit : donne requête/attendu/obtenu et laisse échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_api_socle_corrompu -v`. Rends : cas testés, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers d'interface et du test de style

- **bash** `{"command": "git branch --show-current && git status --short", "description": "Vérifier branche et état git"}`

  ```
s/v7
 M docs/pilotage/en-cours.md
 M docs/pilotage/plan-interactions.md
 M docs/produit/interactions.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/rapport-i01-formats.md
 M reports/rapport-i10-interfaces.md
 M reports/rapport-i10d-concurrence.md
 M tools/interactions/formats.py
 M tools/tests/interactions/test_validation_schemas.py
?? tools/tests/interactions/test_artefacts_socle.py
?? tools/tests/interactions/test_format_xml_securite.py
?? tools/tests/interactions/test_parcours_complet.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py"}`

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
… [24522 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_api_socle_promotion.py — A118 : intégration HTTP du socle et de la promotion.
3: 
4: Serveur éphémère `127.0.0.1:0` avec jeton `tok-a118`, socle JSONL et sessions
5: temporaires, `C.configurer` réinitialisé avant/après. Teste via
6: `POST /api/v1/commande` authentifié : enregistrement de 4 textes (3 portant
7: `dragon`, 1 portant le token unique `à`), lecture par id, candidats, détection
8: de promotion, promotion par le fait (3 patchs résorbés, version changée), refus
9: `CANDIDAT_UNIQUE`, `FAIT_ABSENT`/`FAIT_INSUFFISANT`, décodage de l'objet
10: d'origine, diff, version du dictionnaire (SHA-256), persistance JSONL (mode
11: 0600, relecture fidèle, redémarrage d'un second serveur) et contrôles négatifs
12: (401 sans jeton, objet inconnu, cible invalide, aucune réponse 500/Traceback).
13: 
14: Écart A118 observé : le routeur `commandes` reconstruit un `Socle` sur le
15: dictionnaire `socle-v1` à chaque commande ; le dictionnaire promu rendu par
16: `promotion.promouvoir` est persisté dans le sidecar du soc
… [19810 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de commandes.py et repérage du sidecar A146

- **bash** `{"command": "wc -l tools/interfaces/commandes.py && grep -n \"dico\\|sidecar\\|DICTIONNAIRE_ACTIF\\|SOCLE_CORROMPU\\|configurer\\|socle_path\" tools/interfaces/commandes.py", "description": "Repérer le sidecar et les codes d'erreur"}`

  ```
594 tools/interfaces/commandes.py
85:def configurer(*, socle_path: str | None = None, store: SES.SessionStore | None = None,
89:    if socle_path is not None:
90:        _SOCLE_PATH = str(socle_path) if str(socle_path) else None
103:    return p.with_name(p.name + ".dico.json")
115:        raise Refus("DICTIONNAIRE_ACTIF_INVALIDE",
116:                    f"sidecar du dictionnaire illisible ou invalide : {exc}") from exc
164:    dico = _lire_dictionnaire_actif()
165:    if dico is not None:
166:        return SOC.Socle(dictionnaire=dico, chemin=_SOCLE_PATH)
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py", "limit": 300}`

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
… [11738 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py", "offset": 300, "limit": 300}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py</path>
<type>file</type>
<content>
300:         return _socle().enregistrer(p["texte"], langue=p.get("langue"), source=p.get("source"))
301: 
302: 
303: def _cmd_socle_decoder(p: dict) -> dict:
304:     _params(p, requis=("objet",))
305:     with _VERROU_SOCLE:
306:         return _socle().decoder(p["objet"])
307: 
308: 
309: def _cmd_socle_diff(p: dict) -> dict:
310:     _params(p, requis=("a", "b"))
311:     with _VERROU_SOCLE:
312:         return _socle().diff(p["a"], p["b"])
313: 
314: 
315: def _cmd_socle_version(p: dict) -> dict:
316:     _params(p, optionnels=("dictionnaire",))
317:     s = _socle()
318:     return s.versionner(p.get("dictionnaire")) if p.get("dictionnaire") is not None else s.versionner()
319: 
320: 
321: def _cmd_socle_candidats(p: dict) -> dict:
322:     _params(p, requis=("textes",))
323:     if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
324:         raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
325:     with _verrou_processus_socle(), _VERROU_SOCLE:
326:         s = _socle()
327:         for t in p["te
… [12697 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def valide_dictionnaire\\|def charger_dictionnaire\\|class Refus\\|VERSION_DICTIONNAIRE\\|SOCLE_CORROMPU\" tools/interactions/socle.py | head -40", "description": "Repérer validation dictionnaire et erreurs socle"}`

  ```
60:            raise Refus("SOCLE_CORROMPU",
63:            raise Refus("SOCLE_CORROMPU",
82:def valide_dictionnaire(dico: Any) -> dict:
116:def charger_dictionnaire(chemin: pathlib.Path | None = None) -> dict:
164:    nommé** `SOCLE_CORROMPU` (jamais d'ignorance silencieuse) ; un échec d'E/S d'écriture donne
194:            raise Refus("SOCLE_CORROMPU",
197:            raise Refus("SOCLE_CORROMPU",
224:                        raise Refus("SOCLE_CORROMPU",
396:                raise Refus("VERSION_DICTIONNAIRE",
576:                "version_dictionnaire": "VERSION_DICTIONNAIRE",
625:    if socle.decoder(obj, alt).get("refus", {}).get("code") != "VERSION_DICTIONNAIRE":
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py", "limit": 250}`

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
… [11673 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def promouvoir\\|def detecter_candidats\" tools/interactions/promotion.py; sed -n '1,120p' tools/interactions/promotion.py", "description": "Lire promotion.promouvoir"}`

  ```
55:def detecter_candidats(socle: Socle, min_contenus: int = 2) -> dict:
97:def promouvoir(socle: Socle, ecart: str, fait: dict, cible: str = "nipada",
#!/usr/bin/env python3
"""promotion.py — I08 : la promotion par le fait, l'extension conservatrice et les versions.

La boucle est celle de Panini-FS, vue depuis Drave : un **patch** est une trace d'échec
(token absent du dictionnaire) ; détecter les contenus porteurs ; un candidat n'entre dans
`D_{i+1}` que s'il réduit **plusieurs contenus indépendants** et qu'un **fait mesuré** (porte +
contrôle négatif) le justifie. L'extension est **conservatrice** : les listes du dictionnaire
sont des préfixes de la nouvelle version, aucun objet ne grossit, chaque objet se ré-encode et
se décode à l'identique. La **version** est le SHA-256 du dictionnaire ; la **référence git**
(commit/tag) peut être attachée par l'appelant. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
fiche [`I08-promotion.md`](../../docs/pilotage/backlog/I08-promotion.md).

Usage :
  python3 -m tools.interactions.promotion --porte
  python3 -m tools.interactions.promotion --mesure reports/i08-promotion.json
"""
from __fut
… [4396 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import diagnostic as D\nimport json\nd=D.diagnostic()\nprint(d.keys())\nprint({k:v for k,v in d.items() if k!='modules'})\nprint('modules:', type(d.get('modules')), d.get('modules'))\nPY", "description": "Inspecter la sortie du diagnostic"}`

  ```
dict_keys(['schema', 'version', 'ok', 'controles', 'n_ok', 'n_total'])
{'schema': 'drave.diagnostic', 'version': 1, 'ok': True, 'controles': [{'controle': 'formats_registre', 'ok': True, 'detail': '6 formats : console-texte, html, json-rsn, markdown, xml, csv'}, {'controle': 'modules_presents', 'ok': True, 'detail': '9 modules'}, {'controle': 'route_format:console-texte', 'ok': True, 'detail': 'format.console-texte'}, {'controle': 'route_format:html', 'ok': True, 'detail': 'format.html'}, {'controle': 'route_format:json-rsn', 'ok': True, 'detail': 'format.json-rsn'}, {'controle': 'route_format:markdown', 'ok': True, 'detail': 'format.markdown'}, {'controle': 'route_format:xml', 'ok': True, 'detail': 'format.xml'}, {'controle': 'route_format:csv', 'ok': True, 'detail': 'format.csv'}, {'controle': 'route_action:morpion.jouer', 'ok': True, 'detail': 'action.morpion'}, {'controle': 'route_action:maths.calculer', 'ok': True, 'detail': 'action.maths'}, {'controle': 'route_action:traduction.traduire', 'ok': True, 'detail': 'action.traduction'}, {'controle': 'schemas_charges', 'ok': True, 'detail': '33 schémas'}, {'controle': 'schemas_bien_formes', 'ok': True, 'detail': 'type object + requ
… [351 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/ | head -40 && python3 -c \"import sys; print(sys.version)\"", "description": "Lister les tests interactions existants"}`

  ```
__init__.py
__pycache__
test_actions.py
test_api_contrats.py
test_api_diagnostic.py
test_api_executeur.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_artefacts_socle.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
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
3.13.18 (main, Nov 23 2026, 21:57:18) [GCC]
  ```

### 🤖 Assistant

⏵ Écriture du test A221 du sidecar corrompu

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_corrompu.py", "content": "#!/usr/bin/env python3\n\"\"\"test_api_socle_corrompu.py — A221 : sidecar du dictionnaire corrompu (A146).\n\nServeur éphémère `127.0.0.1:0` sans jeton, socle JSONL tempor … [15963 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_corrompu.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test unitaire A221

- **bash** `{"command": "/usr/bin/time -f 'TEMPS=%e s' python3 -m unittest tools.tests.interactions.test_api_socle_corrompu -v", "description": "Lancer le test unitaire A221"}`

  ```
[stderr]
test_controle_negatif_jsonl_socle_corrompu (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_jsonl_socle_corrompu) ... ok
test_controle_negatif_sidecar_d0_absent (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_sidecar_d0_absent) ... ok
test_sidecar_corrompu_refus_et_routes_vivantes (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_sidecar_corrompu_refus_et_routes_vivantes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 1.734s

OK
TEMPS=1.95 s
  ```

### 🤖 Assistant

⏵ Vérification de l'état git après le test

- **bash** `{"command": "git status --short && test -f tools/tests/interactions/test_api_socle_corrompu.py && echo FICHIER_OK", "description": "Vérifier qu'aucun autre fichier n'a bougé"}`

  ```
M docs/pilotage/en-cours.md
 M docs/pilotage/plan-interactions.md
 M docs/produit/interactions.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M reports/rapport-i01-formats.md
 M reports/rapport-i10-interfaces.md
 M reports/rapport-i10d-concurrence.md
 M tools/interactions/formats.py
 M tools/tests/interactions/test_validation_schemas.py
?? tools/tests/interactions/test_api_socle_corrompu.py
?? tools/tests/interactions/test_artefacts_socle.py
?? tools/tests/interactions/test_format_xml_securite.py
?? tools/tests/interactions/test_parcours_complet.py
?? tools/tests/interactions/test_shell_typed_etendu.py
FICHIER_OK
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A221 terminé : fichier créé UNIQUEMENT `tools/tests/interactions/test_api_socle_corrompu.py` (aucun autre fichier modifié, aucun commit).\n\nCas testés (unittest stdlib, français, déterministe, serveur éphémère 127.0.0.1:0 sans jeton,  … [2357 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Clôture et compte rendu A221

Fichier créé uniquement : `tools/tests/interactions/test_api_socle_corrompu.py` (aucun commit, aucun autre fichier modifié).

**Cas testés**
- Sidecar valide D1 préparé via HTTP (3 textes `dragon` + `promotion.promouvoir`), objet D0 capturé.
- 3 corruptions : JSON cassé `{`, dictionnaire invalide `{"schema":"drave.dictionnaire"}`, fichier vide.
  - `socle.version`, `socle.decoder` (objet D0), `socle.enregistrer`, `promotion.promouvoir` → HTTP 422, statut `refus`, code `DICTIONNAIRE_ACTIF_INVALIDE`, message non vide.
  - Octets du sidecar corrompu et du JSONL strictement inchangés (aucune réparation/réécriture), aucune réponse 500 ni `Traceback`.
  - Routes non-socle vivantes : `GET /api/v1/sante` 200, `GET /api/v1/diagnostic` 200 (16/16), `POST /api/v1/commande` `sante` 200.
  - Restauration du sidecar valide → `socle.version` 200/D1.
- Contrôle négatif sidecar D0 absent → `socle.version` 200/D0, sans création de sidecar.
- Contrôle négatif JSONL socle corrompu → 422/refus/`SOCLE_CORROMPU`, sans 500.

**Sortie exacte**
```
test_controle_negatif_jsonl_socle_corrompu (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_jsonl_socle_corrompu) ... ok
test_controle_negatif_sidecar_d0_absent (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_controle_negatif_sidecar_d0_absent) ... ok
test_sidecar_corrompu_refus_et_routes_vivantes (tools.tests.interactions.test_api_socle_corrompu.TestApiSocleCorrompu.test_sidecar_corrompu_refus_et_routes_vivantes) ... ok

----------------------------------------------------------------------
Ran 3 tests in 1.734s

OK
```

**Temps** : 1,734 s (unittest) / 1,95 s (`/usr/bin/time`) — < 10 s.
**Écarts** : aucun bug produit observé. Résultat envoyé à l'agent parent.

