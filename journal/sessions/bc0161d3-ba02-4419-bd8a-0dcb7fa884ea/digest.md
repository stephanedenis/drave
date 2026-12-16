# Session DSH — relecture

- identifiant : `bc0161d3-ba02-4419-bd8a-0dcb7fa884ea`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:41:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A39 : créer UNIQUEMENT `tools/interfaces/audit_securite.py`, `tools/tests/interactions/test_audit_securite.py`, `reports/rapport-i10e-securite.md`, `reports/i10e-securite.json` (unittest stdlib, français, déterministe, <15 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (serveur.py, vues/*, sessions.py, socle.py, commandes.py, tests I10/I12).

Audit de sécurité reproductible du programme I (CLI `--porte` et `--mesure reports/i10e-securite.json`) :
1) analyse statique de `tools/interfaces/serveur.py`, `tools/interfaces/vues/{index.html,app.js}`, `tools/interfaces/console.py`, `tools/interactions/sessions.py`, `tools/interactions/socle.py` : absence de `shell=True`, `os.system`, `eval(`, `exec(`, `pickle`, `innerHTML`, `outerHTML`, `document.write`, `new Function`, `localStorage`, `sessionStorage`, `document.cookie`, URLs externes `http(s)://` dans les vues ; présence de `hmac.compare_digest`, CSP `default-src 'self'`, `nosniff`, `no-store`, `MAX_CORPS`, allowlist Host/Origin, `0600` pour les fichiers de sessions/socle, champ jeton `type="password"`.
2) contrôles HTTP réels sur serveur éphémère `127.0.0.1:0` avec jeton et limite : en-têtes de sécurité présents sur `/` et `/api/v1/sante` ; mauvais `Host` → 403, mauvais `Origin` sur POST → 403, sans jeton → 401 `JETON_MANQUANT`, mauvais jeton → 403 `JETON_REFUSE`, bon jeton → 200, jeton non présent dans les réponses, JSON invalide → 400, `Content-Length` > 1 Mio (en-tête seul, sans envoyer le corps) → 413, chemin inconnu → 404, quota (limite 1) → 2ᵉ requête 429 + `Retry-After`, réponse jamais 500.
3) contrôle des secrets : le jeton n'apparaît ni dans les réponses ni dans les fichiers de sessions/socle créés (chercher la chaîne du jeton dans les fichiers temporaires) ; les fichiers sessions/socle sont en 0600.
4) contrôles négatifs : au moins 3 requêtes/chemins interdits rendent un code nommé, pas 200 ; un fichier de sessions corrompu est refusé ; le test échoue si une garde statique manque.
Rapport md : tableau des contrôles, dispositif, contrôle négatif, ce qui pourrait rendre faux, limites nommées (pas de pentest réseau/TLS avancé/audit dépendances/fuzzing binaire, pas de charge), reproduire, fichiers. Chiffres JSON identiques au rapport. Vérifie : `python3 -m tools.interfaces.audit_securite --porte`, `python3 -m unittest tools.tests.interactions.test_audit_securite -v`, `python3 -m tools.interfaces.audit_securite --mesure reports/i10e-securite.json`. Si tu trouves une faille réelle, ne modifie pas le produit : signale-la précisément (fichier/ligne/attendu/obtenu). Rends : contrôles OK/total, sorties exactes, écarts éventuels, fichiers créés. Ne commit pas.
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

⏵ Exploration du dépôt et lecture des fichiers cibles de l'audit

- **bash** `{"command": "git branch --show-current && git status --porcelain | head -50 && echo \"---\" && ls tools/interfaces/ tools/tests/interactions/ 2>/dev/null && echo \"---\" && ls reports/ | head -50", "description": "Show branch, status, and target directories"}`

  ```
s/v7
M  docs/pilotage/backlog/I01-formats.md
M  docs/pilotage/backlog/I05-modules.md
M  docs/pilotage/backlog/I07-corpus-sondes.md
M  docs/pilotage/backlog/I09-natifs-multisurfaces.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/pilotage/roadmap.md
M  docs/produit/interactions.md
M  docs/theorie/interactions-modules.md
 M journal/sessions/329e2c2b-74e7-4ed0-b094-d42c74b992dd/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/i01-formats.json
M  reports/i05-modules.json
M  reports/i07-corpus-interactions.json
M  reports/i07-robustesse.json
M  reports/i09-drvm.json
M  reports/i09-natifs-multisurfaces.json
M  reports/rapport-i01-formats.md
M  reports/rapport-i05-modules.md
M  reports/rapport-i07-corpus-interactions.md
M  reports/rapport-i07-robustesse.md
M  reports/rapport-i09-natifs-multisurfaces.md
M  reports/rapport-i09b-drvm.md
M  reports/rapport-i10-interfaces.md
M  tools/interactions/formats.json
M  tools/interactions/formats.py
M  tools/interactions/
… [2333 caractères tronqués]
  ```

- **bash** `{"command": "ls -la tools/interfaces/vues/ && echo \"---\" && ls -la tools/interactions/ && echo \"---\" && ls tools/tests/interactions/ 2>/dev/null", "description": "List views, interactions, and tests"}`

  ```
total 16
drwxr-xr-x. 1 stephane stephane   50 16 déc 10:33 .
drwxr-xr-x. 1 stephane stephane  280 16 déc 13:22 ..
-rw-------. 1 stephane stephane 4575 16 déc 13:09 app.js
-rw-------. 1 stephane stephane 1831 16 déc 13:09 index.html
-rw-------. 1 stephane stephane  762 16 déc 13:09 style.css
---
total 312
drwxr-xr-x. 1 stephane stephane   532 16 déc 13:29 .
drwxr-xr-x. 1 stephane stephane 23406 16 déc 12:22 ..
-rw-------. 1 stephane stephane 23141 16 déc 13:26 actions.py
-rw-------. 1 stephane stephane  1893 16 déc 10:20 capacites.json
-rw-------. 1 stephane stephane  4392 16 déc 10:18 commun.py
-rw-------. 1 stephane stephane 19047 16 déc 12:17 corpus_interactions.py
-rw-r--r--. 1 stephane stephane  4374 16 déc 13:18 diagnostic.py
-rw-------. 1 stephane stephane   405 16 déc 10:48 dictionnaire.json
-rw-r--r--. 1 stephane stephane  6418 16 déc 13:10 drvm_modeles.py
-rw-------. 1 stephane stephane 24199 16 déc 10:43 executeur.py
-rw-------. 1 stephane stephane  1862 16 déc 13:29 formats.json
-rw-------. 1 stephane stephane 33328 16 déc 13:29 formats.py
-rw-------. 1 stephane stephane   416 16 déc 10:18 __init__.py
-rw-------. 1 stephane stephane 26562 16 déc 13:26 interaction.py
-rw-
… [1254 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fichiers serveur, vues et interactions concernés

- **bash** `{"command": "wc -l tools/interfaces/serveur.py tools/interfaces/console.py tools/interfaces/vues/index.html tools/interfaces/vues/app.js tools/interactions/sessions.py tools/interactions/socle.py tools/tests/interactions/test_i10b.py tools/tests/interactions/test_i12.py tools/tests/interactions/test … [265 caractères tronqués]`

  ```
416 tools/interfaces/serveur.py
   549 tools/interfaces/console.py
    46 tools/interfaces/vues/index.html
   105 tools/interfaces/vues/app.js
   372 tools/interactions/sessions.py
   672 tools/interactions/socle.py
    34 tools/tests/interactions/test_i10b.py
    61 tools/tests/interactions/test_i12.py
    82 tools/tests/interactions/test_interfaces.py
   486 tools/interfaces/commandes.py
  2823 total
ls: cannot access 'tools/interfaces/audit_securite.py': No such file or directory
ls: cannot access 'tools/tests/interactions/test_audit_securite.py': No such file or directory
ls: cannot access 'reports/i10e-securite.json': No such file or directory
ls: cannot access 'reports/rapport-i10e-securite.md': No such file or directory
[exit code: 2]
  ```

- **bash** `{"command": "ls reports/*i10* && echo \"---\" && find . -name 'audit_securite*' -o -name '*securite*' | head -20", "description": "Find existing I10 reports and security files"}`

  ```
reports/i10b-parite-etendue.json
reports/i10c-performance.json
reports/i10d-concurrence.json
reports/i10-interfaces.json
reports/rapport-i10b-parite-etendue.md
reports/rapport-i10c-performance.md
reports/rapport-i10d-concurrence.md
reports/rapport-i10-interfaces.md
---
./work/dossier-vivant/liens/Biblio/catalogue_OLD_20260419/Inconnu(e)/004.0 Vaillancourt 2010, Le temps de l'insecurite (926)
./work/dossier-vivant/liens/Biblio/catalogue_OLD_20260419/Ministere de la Cybersecurite et du Numerique
./work/dossier-vivant/liens/Biblio/catalogue_OLD_20260419/Ministere de la Cybersecurite et du Numerique/GUIDE DES BONNES PRATIQUES D'UTILISATION DE L'INTELLIGENCE ARTIFICIELLE GENERATIVE (2982)/GUIDE DES BONNES PRATIQUES D'UTILISATION D - Ministere de la Cybersecurite et du Numeri.pdf
./work/dossier-vivant/liens/Biblio/catalogue_OLD_20260419/Ministere de la Cybersecurite et du Numerique/Enonce de principes pour une utilisation responsable de l'intelligence artificielle par les org (2985)/Enonce de principes pour une utilisation r - Ministere de la Cybersecurite et du Numeri.pdf
./work/dossier-vivant/liens/Biblio/catalogue/Inconnu(e)/004.0 Vaillancourt 2010, Le temps de l'insecurite (5696)
./w
… [646 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`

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
… [19614 caractères tronqués]
  ```

- **bash** `{"command": "for f in tools/interfaces/vues/index.html tools/interfaces/vues/app.js tools/interfaces/vues/style.css; do echo \"===== $f =====\"; cat -n \"$f\"; done", "description": "Display view files with line numbers"}`

  ```
===== tools/interfaces/vues/index.html =====
     1	<!doctype html>
     2	<html lang="fr">
     3	<head>
     4	<meta charset="utf-8">
     5	<meta name="viewport" content="width=device-width, initial-scale=1">
     6	<title>Drave — interfaces du programme I</title>
     7	<link rel="stylesheet" href="/style.css">
     8	<script src="/app.js" defer></script>
     9	</head>
    10	<body>
    11	<h1>Drave — interfaces du programme I</h1>
    12	<p>Console de commandes : <code>format</code>, <code>action</code>, <code>module</code>,
    13	<code>interaction</code> (même routeur que la console et l'API).</p>
    14	<section>
    15	<label for="requete">Requête JSON (<code>drave.commande</code>)</label>
    16	<textarea id="requete" rows="8" spellcheck="false">{
    17	 "schema": "drave.commande",
    18	 "version": 1,
    19	 "commande": "sante",
    20	 "params": {}
    21	}</textarea>
    22	<button id="envoyer" type="button">Envoyer</button>
    23	<button id="exemple-format" type="button">Exemple format</button>
    24	<button id="exemple-action" type="button">Exemple action</button>
    25	<button id="exemple-morpion" type="button">Exemple morpion</button>
    26	<button id="exem
… [7208 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de sessions.py, socle.py, console.py et tests I10/I12

- **bash** `{"command": "cat -n tools/interactions/sessions.py", "description": "Read sessions.py"}`

  ```
1	#!/usr/bin/env python3
     2	"""sessions.py — A1/I12 : sessions multi-utilisateur (interaction et exécution).
     3	
     4	Un **magasin de sessions** isole les états par utilisateur : une session d'interaction porte
     5	un `Session` de I03 ; une session d'exécution porte un `Executeur` de I04 et son état courant.
     6	Les **permissions** sont accordées à la création de la session ; une requête ne peut pas les
     7	élargir. Chaque session a un TTL (horloge injectable pour les tests), le magasin a une borne
     8	(`max_sessions`) et un compteur d'événements. Une session expirée ou fermée est refusée
     9	(`SESSION_EXPIREE`, `SESSION_INCONNUE`). Contrat :
    10	[`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
    11	[`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).
    12	
    13	Usage :
    14	  python3 -m tools.interactions.sessions --porte
    15	"""
    16	from __future__ import annotations
    17	
    18	import argparse
    19	import copy
    20	import json
    21	import os
    22	import pathlib
    23	import sys
    24	import threading
    25	import time
    26	from typing import Any, Callable
    27
… [18700 caractères tronqués]
  ```

- **bash** `{"command": "cat -n tools/interactions/socle.py", "description": "Read socle.py"}`

  ```
1	#!/usr/bin/env python3
     2	"""socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).
     3	
     4	Lien avec **Panini-FS** : un **dictionnaire** (`noyau` = structures, `nipada` = contenus,
     5	`patchs`), un **encodage** (le flou peut être dans l'encodage), un **décodage déterministe** à
     6	`(représentation, dictionnaire, patchs)` figés ; un **patch est la trace d'un échec** (un token
     7	absent du dictionnaire), stocké dans le contenu. **Le taux de compression n'est pas le critère** :
     8	ce sont la fidélité, le déterminisme et la traçabilité. Ici, c'est un **registre d'objets**
     9	(fichier/mémoire) et une **API**, pas un système de fichiers FUSE ; le capital Panini-FS (POC E2)
    10	n'est pas encore branché (Q9/D8). Contrat :
    11	[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
    12	fiche [`I06-socle-semantique.md`](../../docs/pilotage/backlog/I06-socle-semantique.md).
    13	
    14	Usage :
    15	  python3 -m tools.interactions.socle --porte
    16	  python3 -m tools.interactions.socle --mesure reports/i06-socle.json
    17	  python3 -m tools.interactions.socle --demo
    18	"
… [35466 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de console.py, commandes.py et des tests I10/I12

- **bash** `{"command": "cat -n tools/tests/interactions/test_i10b.py tools/tests/interactions/test_i12.py tools/tests/interactions/test_interfaces.py", "description": "Read I10/I12 test files"}`

  ```
1	#!/usr/bin/env python3
     2	"""test_i10b.py — A4 : parité étendue console/API et mapping des refus."""
     3	from __future__ import annotations
     4	
     5	import pathlib
     6	import sys
     7	import unittest
     8	
     9	RACINE = pathlib.Path(__file__).resolve().parents[3]
    10	if str(RACINE) not in sys.path:
    11	    sys.path.insert(0, str(RACINE))
    12	
    13	from tools.interfaces import mesure_i10b as M  # noqa: E402
    14	
    15	
    16	class TestI10b(unittest.TestCase):
    17	    def test_mesure_etendue(self):
    18	        m = M.mesurer()
    19	        ok, erreurs = M._porte(m)
    20	        self.assertTrue(ok, erreurs)
    21	        self.assertGreaterEqual(m["parite_total"], 20)
    22	        self.assertGreaterEqual(m["parite_total"], 27)
    23	        self.assertEqual(m["refus_ok"], m["refus_total"])
    24	        self.assertTrue(m["securite_inchangee"])
    25	        self.assertTrue(m["socle_lire"]["ok"])
    26	        # la commande inconnue reste une erreur d'usage 400, le métier un 422, la dépendance un 503
    27	        par_nom = {x["cas"]: x for x in m["refus"]}
    28	        self.assertEqual(par_nom["usage_commande_inconnue"]["http"]
… [7872 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"sessions\\|socle\\|configurer\\|chemin\\|0600\\|chmod\\|SESSIONS\\|SOCLE\" tools/interfaces/commandes.py | head -80; echo \"=== console ===\"; grep -n \"jeton\\|password\\|token\\|sessions\\|socle\\|chmod\\|0600\\|argument\\|add_argument\" tools/interfaces/console.py | head -8 … [58 caractères tronqués]`

  ```
40:from tools.interactions import sessions as SES  # noqa: E402
41:from tools.interactions import socle as SOC  # noqa: E402
51:_SOCLE_PATH: str | None = os.environ.get("DRAVE_SOCLE") or None
52:_STORE: SES.SessionStore = SES.SessionStore(chemin=os.environ.get("DRAVE_SESSIONS") or None)
53:_VERROU_SOCLE = threading.Lock()
56:def configurer(*, socle_path: str | None = None, store: SES.SessionStore | None = None,
57:               sessions_path: str | None = None, reinitialiser_store: bool = False) -> None:
58:    """Configure le socle persisté et le magasin de sessions (serveur, tests)."""
59:    global _SOCLE_PATH, _STORE
60:    if socle_path is not None:
61:        _SOCLE_PATH = str(socle_path) if str(socle_path) else None
64:    elif sessions_path is not None:
65:        _STORE = SES.SessionStore(chemin=sessions_path or None)
70:def _socle() -> SOC.Socle:
71:    return SOC.Socle(chemin=_SOCLE_PATH) if _SOCLE_PATH else SOC.Socle()
201:def _cmd_socle_enregistrer(p: dict) -> dict:
203:    with _VERROU_SOCLE:
204:        return _socle().enregistrer(p["texte"], langue=p.get("langue"), source=p.get("source"))
207:def _cmd_socle_decoder(p: dict) -> dict:
209:    with _VERROU_SOCLE:
210:
… [5894 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/interfaces/commandes.py; echo \"=== console lines 230-320 ===\"; sed -n '230,330p' tools/interfaces/console.py", "description": "Read commandes config and console token handling"}`

  ```
#!/usr/bin/env python3
"""commandes.py — I10 : le routeur unique de commandes du programme I.

Une requête JSON `{schema:"drave.commande", version:1, commande, params, trace}` est validée,
routée vers un noyau (I01, I02, I03, I05, I11) et transformée en **réponse canonique**
`schema:"drave.reponse"` : `statut` (`ok`, `refus`, `indisponible`, `erreur`), `resultat`, `rsn`,
`refus`, `trace`, `cout`. La console et l'API HTTP appellent **cette** fonction ; aucune logique
métier ne vit dans les adaptateurs. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.commandes --porte
  python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import threading
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F
… [7780 caractères tronqués]
  ```

- **bash** `{"command": "cat -n tools/interfaces/mesure_interfaces.py | head -260", "description": "Read mesure_interfaces.py"}`

  ```
1	#!/usr/bin/env python3
     2	"""mesure_interfaces.py — I10 : parité console/API, refus, sécurité et UI.
     3	
     4	Mesure le contrat de I10 par des appels **réels** : sous-processus de la console et requêtes
     5	HTTP à un serveur éphémère (`127.0.0.1`, port 0). Les deux adaptateurs appellent le même
     6	routeur `commandes.executer` ; la mesure vérifie que la réponse canonique est identique.
     7	Usage : `python3 -m tools.interfaces.mesure_interfaces --mesure reports/i10-interfaces.json`.
     8	"""
     9	from __future__ import annotations
    10	
    11	import argparse
    12	import http.client
    13	import json
    14	import pathlib
    15	import socket
    16	import subprocess
    17	import sys
    18	import threading
    19	import time
    20	from typing import Any
    21	
    22	RACINE = pathlib.Path(__file__).resolve().parents[2]
    23	if str(RACINE) not in sys.path:
    24	    sys.path.insert(0, str(RACINE))
    25	
    26	from tools.interfaces import commandes as C  # noqa: E402
    27	from tools.interfaces import serveur as S  # noqa: E402
    28	
    29	
    30	def _canon(obj: Any) -> str:
    31	    return json.dumps(obj, ensure_ascii=False, sort_keys=Tr
… [12105 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,200p' tools/interfaces/mesure_i12.py", "description": "Read mesure_i12 part 1"}`

  ```
#!/usr/bin/env python3
"""mesure_i12.py — A1/I12 : jeton, quota, sessions isolées, persistance du socle.

Mesure par de vrais appels HTTP sur un serveur éphémère (`127.0.0.1`, port 0) : jeton
(401/403/200, aucune fuite), quota (429 + `Retry-After`, reset de fenêtre), sessions
(interaction et exécuteur, isolation, permissions non élargissables, rejeu, annulation,
audit, fermeture, TTL direct sur `SessionStore`), persistance JSONL du socle (rechargement
fidèle, candidats), concurrence (5 requêtes simultanées).

Usage :
  python3 -m tools.interfaces.mesure_i12 --porte
  python3 -m tools.interfaces.mesure_i12 --mesure reports/i12-adaptateurs.json
"""
from __future__ import annotations

import argparse
import http.client
import json
import pathlib
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import time

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import mesure_interfaces as MI  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.interactions import actions as A 
… [9526 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/rapport-i10d-concurrence.md; echo \"=== JSON ===\"; head -60 reports/i10d-concurrence.json", "description": "Read sample report and JSON format"}`

  ```
# I10d — Concurrence HTTP locale : 160/160 commandes, 40 sessions uniques, 40/40 refus, pics max ~1 s

> **Mission** : A29 · **Ligne** : I10d (concurrence HTTP) · **Date** : 2026-12-16 · **Verdict** : ✅
> **mesure concurrente réelle** — serveur éphémère `127.0.0.1:0`, **8 threads** Python :
> **charge** 8 × 20 = **160** `POST /api/v1/commande` (`maths.calculer`, `2*x+3`, x=4) : **160/160**
> `ok`, HTTP `[200]`, aucune exception, durée **1,178789 s**, débit **135,733 req/s**, latences
> p50 **7,971 ms** · p95 **14,231 ms** · max **1044,435 ms** ; **sessions** 8 × 5 = **40**
> `session.creer` : **40/40** HTTP 200, **40 identifiants uniques**, persistance et reprise HTTP
> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95
> **26,507 ms** · max **1066,003 ms** ; **contrôle négatif** 8 × 5 = **40** commandes inconnues :
> **40/40** refus HTTP **400** `COMMANDE_INCONNUE`, enveloppes valides **40/40**, aucune exception,
> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;
> **bilan HTTP 200 : 200/200** (160 charge + 40 sessions) ; **2 serveurs arrêtés proprement**
> (thread arrêté, socket fermé).
>
> **Dispositif*
… [12085 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des motifs interdits et gardes présents dans les fichiers audités

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nfichiers = [\n \"tools/interfaces/serveur.py\",\n \"tools/interfaces/vues/index.html\",\n \"tools/interfaces/vues/app.js\",\n \"tools/interfaces/console.py\",\n \"tools/interactions/sessions.py\",\n \"tools/interactions/socle.py\",\n]\ninterdits = [\"sh … [940 caractères tronqués]`

  ```
tools/interfaces/serveur.py -> {}
tools/interfaces/vues/index.html -> {}
tools/interfaces/vues/app.js -> {}
tools/interfaces/console.py -> {}
tools/interactions/sessions.py -> {}
tools/interactions/socle.py -> {}
--- URL vues ---
tools/interfaces/vues/index.html []
tools/interfaces/vues/app.js []
--- presences ---
tools/interfaces/serveur.py PRESENT hmac.compare_digest 1
tools/interfaces/serveur.py PRESENT default-src 'self' 1
tools/interfaces/serveur.py PRESENT nosniff 2
tools/interfaces/serveur.py PRESENT no-store 2
tools/interfaces/serveur.py PRESENT MAX_CORPS 3
tools/interfaces/serveur.py PRESENT HOSTS_AUTORISES 3
tools/interfaces/serveur.py PRESENT _hote_ok 4
tools/interfaces/serveur.py PRESENT _origine_ok 3
tools/interfaces/vues/index.html PRESENT type="password" 1
tools/interactions/sessions.py PRESENT 0o600 1
tools/interactions/socle.py PRESENT 0o600 2
  ```

### 🤖 Assistant

⏵ Vérification des commandes session et du format d'appel

- **bash** `{"command": "grep -n \"_cmd_session\\|session\\.\" tools/interfaces/commandes.py | head -40; sed -n '275,360p' tools/interfaces/commandes.py", "description": "Inspect session commands in commandes.py"}`

  ```
272:def _cmd_session_creer(p: dict) -> dict:
281:def _cmd_session_lister(p: dict) -> dict:
286:def _cmd_session_evenement(p: dict) -> dict:
291:def _cmd_session_executer(p: dict) -> dict:
296:def _cmd_session_annuler(p: dict) -> dict:
301:def _cmd_session_audit(p: dict) -> dict:
306:def _cmd_session_fermer(p: dict) -> dict:
339:    "session.creer": _cmd_session_creer,
340:    "session.lister": _cmd_session_lister,
341:    "session.evenement": _cmd_session_evenement,
342:    "session.executer": _cmd_session_executer,
343:    "session.annuler": _cmd_session_annuler,
344:    "session.audit": _cmd_session_audit,
345:    "session.fermer": _cmd_session_fermer,
                        permissions=p.get("permissions", []),
                        max_noeuds=p.get("max_noeuds", 50),
                        ttl_s=p.get("ttl_s"),
                        etat_initial=p.get("etat"))


def _cmd_session_lister(p: dict) -> dict:
    _params(p)
    return _STORE.lister()


def _cmd_session_evenement(p: dict) -> dict:
    _params(p, requis=("session_id", "evenement"))
    return _STORE.evenement(p["session_id"], p["evenement"])


def _cmd_session_executer(p: dict) -> dict:
    _params(p, requis=("se
… [2686 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '265,285p' tools/interfaces/commandes.py", "description": "Read session.creer params"}`

  ```
def _cmd_socle_lire(p: dict) -> dict:
    _params(p, requis=("id",))
    with _VERROU_SOCLE:
        return _socle().lire(p["id"])


def _cmd_session_creer(p: dict) -> dict:
    _params(p, optionnels=("genre", "permissions", "max_noeuds", "ttl_s", "etat"))
    return _STORE.creer(genre=p.get("genre", "interaction"),
                        permissions=p.get("permissions", []),
                        max_noeuds=p.get("max_noeuds", 50),
                        ttl_s=p.get("ttl_s"),
                        etat_initial=p.get("etat"))


def _cmd_session_lister(p: dict) -> dict:
    _params(p)
    return _STORE.lister()
  ```

- **bash** `{"command": "sed -n '1,80p' tools/interactions/commun.py", "description": "Inspect Refus class"}`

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
    
… [1900 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du script d'audit `audit_securite.py`

