# Session DSH — relecture

- identifiant : `d4a25f15-6589-4425-8335-032d8c12e634`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 15:21:05
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A252 compacte : créer UNIQUEMENT `tools/tests/interactions/test_http_limites_corps.py` (unittest stdlib, français, <8 s). Ne modifie AUCUN autre fichier, ne commit pas. Lis seulement `tools/interfaces/serveur.py` (limite de corps/Content-Length/413/400) et `tools/tests/interactions/test_fuzz_http.py`.

Serveur éphémère `127.0.0.1:0` sans jeton : teste via `http.client`/socket POST `/api/v1/commande` avec Content-Length absent, 0, corps vide, JSON invalide, corps valide `{"commande":"sante","params":{}}`, corps > limite déclarée (ex. 1 Mo, 2 Mo, 10 Mo de `a` sans envoyer tout ? vérifie le comportement sans bloquer/timeout <5 s par requête), Content-Length énorme sans corps puis fermeture ; vérifie codes {200,400,413,422} (ou réel nommé), jamais 500/Traceback, serveur sain après (`GET /api/v1/sante` 200), pas de hang, arrêt propre <2 s. Contrôles négatifs : Content-Length négatif/non numérique → 400/413 nommé ; contenu trop gros → 413 nommé, pas de crash.
Compte rendu ≤6 lignes : cas, codes, temps, sortie exacte unittest, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des deux fichiers autorisés pour comprendre le serveur et le style des tests.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/serveur.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_http.py"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_http.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_fuzz_http.py — A92 : robustesse HTTP par fuzzing déterministe.
3: 
4: Génère 80 requêtes aléatoires reproductibles (`random.Random(20261216)`) contre un
5: serveur éphémère `127.0.0.1:0` **sans jeton** : méthodes variées (GET/POST/DELETE/
6: PUT/PATCH/OPTIONS/HEAD/XYZ), chemins normaux, inconnus, sessions, `%`, `..`, très
7: long (500 caractères) et `//`, en-têtes `Content-Length` bizarres (`-1`, `abc`, `0`,
8: `1048577` sans corps), corps JSON aléatoires, invalides ou tronqués (jamais > 1 Mio
9: réellement envoyés), `Content-Type` varié, `Host: 127.0.0.1`.
10: 
11: Pour chaque requête : réponse HTTP valide sans 500 ni `Traceback`/`Internal Server
12: Error`, ou connexion fermée sans blocage ; le serveur reste vivant (`GET
13: /api/v1/sante` -> 200) et aucun thread/résidu ne subsiste après arrêt propre. Trois
14: contrôles négatifs nommés vérifient Host invalide -> 403, JSON invalide -> 400 et
15: chemin inconnu -> 404.
16: 
17: Usage : `python3 -m unittest tools.tests.interactions.test_fuzz_http -v`
18: """
19: fro
… [27218 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du fichier de test unittest sur les limites de corps HTTP.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py", "content": "#!/usr/bin/env python3\n\"\"\"test_http_limites_corps.py — A252 : limites de corps HTTP de `tools/interfaces/serveur.py`.\n\nUn serveur éphémère `127.0.0.1:0` **sans jeton … [17738 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction du test d'arrêt propre pour cibler le serveur secondaire.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py", "old_string": "    def _brut(self, nom: str, entetes: dict[str, str],\n              corps: bytes = b\"\", timeout: float = 2.0) -> Resultat:\n        brut = _construire_brut(entetes, … [727 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py", "old_string": "        for interdit in REPONSES_INTERDITES:\n            self.assertNotIn(interdit, res.texte,\n                             f\"{ctx} — trage interne interdite : {inte … [208 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py", "old_string": "        try:\n            sock_res = self._brut(\"arret_cl_trop_grand\", {\n                \"Host\": \"127.0.0.1\", \"Connection\": \"close\",\n                \"Conte … [872 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_http_limites_corps.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des tests unittest avec mesure de durée.

- **bash** `{"command": "/usr/bin/time -f \"TEMPS=%e s\" python3 -m unittest tools.tests.interactions.test_http_limites_corps -v 2>&1", "description": "Run HTTP body-limit unittest suite with timing", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
test_01_content_length_absent_zero_et_corps_vide (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_01_content_length_absent_zero_et_corps_vide) ... ok
test_02_json_invalide_et_valide (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_02_json_invalide_et_valide) ... ok
test_03_corps_superieurs_limite_sans_envoi_complet (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_03_corps_superieurs_limite_sans_envoi_complet) ... ok
test_04_content_length_enorme_sans_corps_puis_fermeture (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_04_content_length_enorme_sans_corps_puis_fermeture) ... ok
test_05_content_length_negatif_et_non_numerique (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_05_content_length_negatif_et_non_numerique) ... ok
test_06_serveur_sain_et_arret_propre (tools.tests.interactions.test_http_limites_corps.TestHttpLimitesCorps.test_06_serveur_sain_et_arret_propre) ... ok

----------------------------------------------------------------------
Ran 6 tests in 1.083s

OK
TEMPS=1.30 s
  ```

### 🤖 Assistant

⏵ Vérification du statut git et absence de modifications parasites.

- **bash** `{"command": "git status --porcelain --untracked-files=all", "description": "Check working tree for only the new test file", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
?? tools/tests/interactions/test_charge_http_finale.py
?? tools/tests/interactions/test_http_limites_corps.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A252 terminé. Fichier créé uniquement : tools/tests/interactions/test_http_limites_corps.py (aucun autre fichier modifié, pas de commit). 6 tests unittest stdlib français sur serveur éphémère 127.0.0.1:0 sans jeton via http.client/sock … [711 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu final de la mission A252.

Cas : CL absent/0/corps vide, JSON invalide/liste, corps valide sante, CL 1 Mio+1/2 Mio/10 Mio déclarés sans envoi complet, CL énorme sans corps puis fermeture, CL négatif/non numérique (`abc`, `12.5`), santé après chaque groupe, arrêt propre.
Codes : 400 `REQUETE_INVALIDE`, 413 `CORPS_TROP_GRAND`, 200 pour `sante` ; jamais 500/Traceback ni blocage.
Temps : `Ran 6 tests in 1.083s` / `OK` (total 1.30 s), arrêt <2 s.
Bugs : aucun bug serveur constaté ; `git status` montre un autre fichier non lié préexistant non modifié.
Fichier créé uniquement : `tools/tests/interactions/test_http_limites_corps.py` — aucun autre fichier modifié, pas de commit.

