# Session DSH — relecture

- identifiant : `0124af69-7cbe-4330-8c32-7dfea1ae54f1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:45:47
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A201 : créer UNIQUEMENT `tools/tests/interactions/test_parcours_complet.py` (unittest stdlib, français, déterministe, <15 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement le nécessaire (serveur.py, commandes.py, formats.py, actions.py, modules.py, socle.py, promotion.py, sessions.py, diagnostic.py, tests existants pour le style).

Test de **parcours utilisateur complet** sur un serveur éphémère `127.0.0.1:0` avec TLS auto-signé (openssl tempfile), rôles multi-jetons (`alice` partie.jouer+maths.calculer, `bob` partie.jouer), `hotes_supplementaires=["exemple.local"]`, `socle_path` et `sessions_path` temporaires :
1) Authentification HTTPS : sans jeton 401, alice 200 ; Host `exemple.local` accepté, `evil` 403 ; `GET /api/v1/diagnostic` 16/16 ; `GET /api/v1/sante` liste 6 formats ; `GET /` UI 200.
2) Formats : via `POST /api/v1/commande` `format.lire`/`format.rendre` pour les 6 formats sur un document (ou un sous-ensemble représentatif), vérifie corps/empreinte et auto-détection ; puis action `action.interpreter` `jouer case:4` et `module.route` format markdown/action morpion.
3) Socle/promotion : `socle.enregistrer` 3 textes avec `dragon` + 1 `à`, `socle.candidats`, `promotion.detecter`, `promotion.promouvoir dragon` (fait), vérifie sidecar 0600 et `socle.version` D1, re-promotion `DEJA_PRESENT`, décodage d'un objet D0 capturé avant promotion → `VERSION_DICTIONNAIRE` ; `socle.diff`.
4) Sessions : alice crée session interaction, événement `demande` → settled ; crée session executeur avec état morpion, `session.executer` jouer case:0 → effet vérifié, annuler → état restauré, audit cohérent ; bob tente d'élargir les permissions → 403 ; quota/identité non nécessaire ici (déjà A187).
5) Persistance/redémarrage : arrête le serveur TLS, vérifie JSONL socle 4 lignes réécrites sous D1, sidecar 0600 valide, sessions 0600 ; redémarre un second serveur TLS sur le même socle/sessions/roles ; vérifie `socle.version` D1, `socle.lire` d'un nouvel objet D1, `session.lister` retrouve les sessions, `session.audit` cohérent, jeton jamais dans les réponses/fichiers.
6) Contrôles négatifs : Host/Origin evil 403, sans jeton 401, session inconnue 422, promotion sans fait refus nommé, aucune HTTP 500/Traceback, arrêt propre des 2 serveurs <2 s.
Si un bug réel apparaît (incohérence entre composants, persistance, 500, fuite), ne corrige pas le produit : donne étape/requête/attendu/obtenu et laisse échouer. Vérifie : `python3 -m unittest tools.tests.interactions.test_parcours_complet -v`. Rends : étapes testées, sortie exacte, temps, écarts éventuels, fichier créé. Ne commit pas.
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

⏵ Exploration du dépôt et des modules nécessaires au test d'intégration

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && ls && ls tools/tests/interactions 2>/dev/null || true", "description": "Check branch and list files"}`

  ```
s/v7
AGENTS.md
bench
build
colab
data
dist
docs
drave-core
drave.egg-info
journal
lig-fr
models
__pycache__
pyproject.toml
Qtrinet-bootstrap.md
README.md
reports
REPRISE.md
run_8bit_perfection.py
run_clusters.py
run_cpu.py
run_encoding.py
run_harness.py
run_list_mode.py
run_precision.py
run_quantify.py
run_real_clusters.py
run_sparsity.py
run_value_encoding.py
sprints
src
tools
work
__init__.py
__pycache__
test_actions.py
test_api_contrats.py
test_api_diagnostic.py
test_api_executeur.py
test_api_socle_promotion.py
test_api_tls_reseau.py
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
test_fuzz_adversarial.py
test_fuzz_cli_argv.py
test_fuzz_commandes.py
test_fuzz_formats_nouveaux.py
test_fuzz_http.py
test_fuzz
… [739 caractères tronqués]
  ```

- **glob** `{"pattern": "**/serveur.py"}`

  ```
tools/structures/serveur.py
build/lib/tools/structures/serveur.py
tools/interfaces/serveur.py
  ```

- **glob** `{"pattern": "tools/tests/**/*.py"}`

  ```
tools/tests/code/portee.py
tools/tests/code/flux.py
tools/tests/code/erreur.py
tools/tests/linguistique/anaphore.py
tools/tests/linguistique/gold.py
tools/tests/linguistique/juge.py
tools/tests/linguistique/qualifier_neuronal.py
tools/tests/linguistique/qualifier_syntagmes.py
tools/tests/qualifier_porte_drvm.py
tools/tests/linguistique/qualifier_pragmatique.py
tools/tests/qualifier_porte_mobile_drvm.py
tools/tests/qualifier_porte_bouge_drvm.py
tools/tests/qualifier_porte_sto_drvm.py
tools/tests/qualifier_porte_sto_graines.py
tools/tests/test_pensee_politique.py
tools/tests/linguistique/qualifier_cascade.py
tools/tests/qualifier_politique_drvm.py
tools/tests/qualifier_porte_minute_drvm.py
tools/tests/linguistique/miroir.py
tools/tests/linguistique/qualifier_lien_appris.py
tools/tests/linguistique/qualifier_frontiere_71.py
tools/tests/test_pensee_store.py
tools/tests/qualifier_porte_fenetre_drvm.py
tools/tests/linguistique/gold_reel.py
tools/tests/linguistique/classement_cible.py
tools/tests/linguistique/replis_cible.py
tools/tests/linguistique/gold_split.py
tools/tests/linguistique/gold_synthetique.py
tools/tests/linguistique/evaluer_gold.py
tools/tests/test_produit_libre.py
tools/t
… [3189 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && find src -maxdepth 4 -name '*.py' | head -80 && echo --- && ls tools/tests/interactions | tail -30", "description": "List source modules"}`

  ```
src/roofline.py
src/ternary.py
src/sparsity.py
src/tiny_model.py
src/encoding.py
src/gguf_min.py
src/bpe_np.py
src/transformer_np.py
---
test_fuzz_socle_fichier.py
test_hotes_reseau.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_integration_bout_en_bout.py
test_integration_formats_cli.py
test_interaction.py
test_interfaces.py
test_invariants_registres.py
test_machine_interaction.py
test_modules.py
test_natif_multisurface.py
test_paquet_programme_i.py
test_perf.py
test_promotion.py
test_proprietes_core.py
test_proprietes_formats.py
test_proprietes_promotion.py
test_schemas_commandes.py
test_schemas_json.py
test_serveur_ameliorations.py
test_sessions_persistance.py
test_shell_console.py
test_socle_persistance.py
test_socle.py
test_socle_sidecar.py
test_ui_exemples_http.py
test_ui_exemples.py
test_validation_schemas.py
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
… [24522 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interfaces tools/interactions && wc -l tools/interfaces/commandes.py tools/interactions/*.py", "description": "List interface and interaction modules"}`

  ```
tools/interactions:
actions.py
capacites.json
commun.py
corpus_interactions.py
diagnostic.py
dictionnaire.json
drvm_modeles.py
executeur.py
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

tools/interfaces:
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
   594 tools/interfaces/commandes.py
   485 tools/interactions/actions.py
   112 tools/interactions/commun.py
   408 tools/interactions/corpus_interactions.py
   103 tools/interactions/diagnostic.py
   125 tools/interactions/drvm_modeles.py
   485 tools/interactions/executeur.py
   822 tools/interactions/formats.py
     9 tools/interactions/__init__.py
   528 tools/interactions/interaction.py
   355 tools/interactions/modules.py
   568 tools/interactions/natif_multisurface.py
   360 tools/interactions/promotion.py
   458 tools/interactions/sessions.py
   672 tools/interactions/socle.py
    98 tools/interactions/sondes.py
   127 tools/interactions/validation.py
  6309 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_tls_reseau.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_socle_promotion.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_tls_reseau.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_api_tls_reseau.py — A187 : intégration TLS, rôles, allowlist et quota.
3: 
4: Vérifie sur un serveur éphémère `127.0.0.1:0` en TLS (certificat auto-signé
5: généré par `openssl`, contexte client non vérifié), avec multi-jetons
6: (`tok-a` alice `partie.jouer`, `tok-b` bob `maths.calculer`), allowlist
7: `hotes_supplementaires=["exemple.local"]` et socle/sessions temporaires :
8: 1) l'authentification HTTPS (`/api/v1/sante` 401/403/200, `/api/v1/diagnostic`
9:    alice 200 schéma `drave.diagnostic` 16/16, UI `GET /` 200 sans jeton) ;
10: 2) `Host`/`Origin` via TLS (hôte/origine déclarés acceptés, inconnus refusés) ;
11: 3) les rôles par session (permissions héritées du jeton, escalade refusée) et
12:    le quota par identité (`limite_requetes=2`, alice 429 `QUOTA_DEPASSE` +
13:    `Retry-After`, bob 200) ;
14: 4) les contrôles négatifs (HTTP en clair sur le port TLS échoue, mauvais `Host`
15:    403, aucun jeton dans les réponses, arrêt propre du serveur TLS < 2 s sans
16:    thread résiduel). Déterministe, sans
… [15309 caractères tronqués]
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

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_executeur.py"}`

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
… [25346 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_api_executeur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_api_executeur.py — A168 : tests HTTP d'exécution via le serveur.
3: 
4: Tests de contrat sur un serveur éphémère (`127.0.0.1:0`) avec jeton `tok-a168`,
5: socle et sessions temporaires : exécution directe par `POST /api/v1/commande`
6: (`executeur.executer`) pour morpion, maths et traduction (permissions,
7: préconditions, effets vérifiés, confirmation, idempotence, annulation), cycle
8: complet d'une session exécuteur (`session.executer`, `session.annuler`,
9: `session.audit`, rejeu idempotent, absence de permission) et contrôles négatifs
10: (budget 0, effet non vérifiable, aucune réponse HTTP 500 ni `Traceback`, jeton
11: obligatoire). Déterministe, sans réseau externe, sous quelques secondes.
12: 
13: Usage : `python3 -m unittest tools.tests.interactions.test_api_executeur -v`
14: """
15: from __future__ import annotations
16: 
17: import copy
18: import http.client
19: import json
20: import pathlib
21: import sys
22: import tempfile
23: import threading
24: import time
25: import unittest
26: 
27: RACINE =
… [35433 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_formats.py", "limit": 260}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modules.py", "limit": 220}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/diagnostic.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_formats.py — I01 : contrat BlocFormat, registre, miroir, invariance, refus, sondes."""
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
13: from tools.interactions import formats as F  # noqa: E402
14: from tools.interactions.commun import canon_json, empreinte  # noqa: E402
15: 
16: 
17: class TestFormats(unittest.TestCase):
18:     def setUp(self):
19:         self.docs = F._documents_mesure()
20:         self.corps = [{k: v for k, v in d.items() if not k.startswith("_")}
21:                       for d in self.docs[:6]]
22: 
23:     def test_registre_ferme(self):
24:         self.assertEqual(F.formats_ids(),
25:                          ["console-texte", "html", "json-rsn", "markdown", "xml", "csv"])
26:         r = F.lire("TITRE: x\n", "inconnu")
27:         self.assertFalse(r["ok"])
28:         self.assertEqual(r["refus"]["code"], 
… [3618 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modules.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_modules.py — I05 : manifeste fermé, domaine D, routage, substitution, refus."""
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
13: from tools.interactions import modules as M  # noqa: E402
14: 
15: 
16: class TestModules(unittest.TestCase):
17:     def test_registre_et_manifestes(self):
18:         self.assertEqual(len(M.ids()), 9)
19:         for mid in M.ids():
20:             r = M.manifeste(mid)
21:             self.assertTrue(r["ok"], mid)
22:             self.assertEqual(r["manifeste"]["id"], mid)
23:             self.assertIn(r["manifeste"]["regime"], M.REGIMES)
24:             self.assertIn("domaine", r["manifeste"])
25: 
26:     def test_routage(self):
27:         for fid in ("console-texte", "html", "json-rsn", "markdown", "xml", "csv"):
28:             r = M.route({"format": fid})
29:             self.assertTrue(r["ok"], (f
… [3224 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/diagnostic.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """diagnostic.py — A26 : diagnostic de santé du système de modules du programme I.
3: 
4: Agrège les invariants vérifiables sans réseau ni modèle : registre des formats, modules
5: (chaque format/action routé), schémas JSON, commandes du routeur, dictionnaire du socle,
6: capacités. Rend un rapport `drave.diagnostic` avec des contrôles nommés ; un échec est
7: explicite (pas de vert silencieux). CLI : `--porte` (0/1) ou `--json`.
8: """
9: from __future__ import annotations
10: 
11: import argparse
12: import json
13: import pathlib
14: import sys
15: 
16: RACINE = pathlib.Path(__file__).resolve().parents[2]
17: if str(RACINE) not in sys.path:
18:     sys.path.insert(0, str(RACINE))
19: 
20: from tools.interactions import actions as A  # noqa: E402
21: from tools.interactions import formats as F  # noqa: E402
22: from tools.interactions import modules as M  # noqa: E402
23: from tools.interactions import socle as SOC  # noqa: E402
24: from tools.interactions import validation as V  # noqa: E402
25: from tools.interfaces import comman
… [3721 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def \\|_documents_mesure\\|DOCUMENTS\" tools/interactions/formats.py | head -80 && echo === && sed -n '640,822p' tools/interactions/formats.py", "description": "Inspect formats.py functions and docs"}`

  ```
45:def valide_document(corps: Any) -> dict:
70:    def capacites(self) -> dict:
73:    def score_detection(self, surface: str) -> float:
76:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
79:    def rendre(self, corps: dict, langue: str | None = None) -> str:
83:def _echappe_console(s: str) -> str:
87:def _deséchappe_console(s: str) -> str:
111:    def score_detection(self, surface: str) -> float:
121:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
143:    def rendre(self, corps: dict, langue: str | None = None) -> str:
153:    def __init__(self) -> None:
162:    def handle_starttag(self, tag, attrs):
174:    def handle_startendtag(self, tag, attrs):
178:    def handle_data(self, data):
184:    def handle_endtag(self, tag):
203:    def termine(self) -> None:
213:    def score_detection(self, surface: str) -> float:
221:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
235:    def rendre(self, corps: dict, langue: str | None = None) -> str:
257:    def score_detection(self, surface: str) -> float:
261:    def lire(self, surface: str, langue: str | None = None) -> tup
… [10357 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def \\|commande-console\\|jouer\\|morpion\" tools/interactions/actions.py | head -80 && echo === && sed -n '1,180p' tools/interactions/actions.py", "description": "Inspect actions.py"}`

  ```
36:FORMATS_ACTION = ("commande-console", "requete-http", "evenement-ui")
44:def _norm(s: str) -> str:
53:def charger_capacites() -> list[dict]:
85:def capacites_ids() -> list[str]:
89:def resoudre_capacite(verbe: str, cible: str, domaine: str | None = None) -> dict:
116:def valide_parametres(cap: dict, params: Any) -> dict:
168:def identifiant(corps: dict) -> str:
175:def _codec_console(surface: str) -> tuple[str, str, dict, str | None]:
196:def _json_objet(surface: str) -> dict:
206:def _codec_http(surface: str) -> tuple[str, str, dict, str | None]:
222:def _codec_ui(surface: str) -> tuple[str, str, dict, str | None]:
243:    "commande-console": _codec_console,
251:def interpreter(surface: str, format_id: str, domaine: str | None = None) -> dict:
290:def assserer(corps: dict) -> str:
296:def detecte(surface: str) -> dict:
307:        candidats.append({"format": "commande-console", "confiance": 0.8})
318:def _actions_mesure() -> list[dict]:
319:    """12 actions déterministes : 4 morpion, 4 maths, 4 traduction."""
321:        {"domaine": "morpion", "verbe": "jouer", "cible": "case:0", "parametres": {}},
322:        {"domaine": "morpion", "verbe": "jouer", "cible": "case:4", "parame
… [10188 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,180p' tools/interactions/modules.py && echo === && sed -n '1,220p' tools/interactions/sessions.py", "description": "Inspect modules.py and sessions.py"}`

  ```
#!/usr/bin/env python3
"""modules.py — I05 : manifeste de module, domaine de validité `D` et routage.

Chaque module (format, action, exécuteur, encodeur) déclare un **manifeste fermé** : ports,
schémas, régime (`neuronal`, `flou`, `noyau`), permissions, coût, domaine de validité `D`,
refus, dépendances. Le routeur choisit par format, action, domaine et régime ; un module
inconnu, une clé inconnue ou un module hors de son domaine `D` est **refusé**. Deux modules de
même signature et de même contrat (ports + schémas) sont **substituables**.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
§ 2, 3.4 ; fiche [`I05-modules.md`](../../docs/pilotage/backlog/I05-modules.md).

Usage :
  python3 -m tools.interactions.modules --porte
  python3 -m tools.interactions.modules --mesure reports/i05-modules.json
  python3 -m tools.interactions.modules --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus, enveloppe, enve
… [18434 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '220,458p' tools/interactions/sessions.py", "description": "Read remainder of sessions.py"}`

  ```
except (KeyError, TypeError, ValueError, OverflowError) as exc:
            self._sessions.clear()
            raise Refus("SESSIONS_ILLISIBLE", f"session invalide : {exc}") from exc

    # -- enveloppe ---------------------------------------------------------
    def _env(self, operation: str, ok: bool, **champs: Any) -> dict:
        out = {"schema": "drave.session", "version": 1, "operation": operation,
               "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
        out.update(champs)
        return out

    def _refus(self, operation: str, code: str, message: str) -> dict:
        return enveloppe_refus("drave.session", 1, operation, None,
                               Refus(code, message).vers_dict())

    def _maintenant(self) -> float:
        return float(self.horloge())

    def _purger(self) -> None:
        maintenant = self._maintenant()
        expires = [sid for sid, s in self._sessions.items()
                   if maintenant - s["dernier"] > s["ttl_s"]]
        for sid in expires:
            self._sessions.pop(sid, None)

    def _get(self, session_id: Any) -> dict:
        if not isinstance(session_id, str) or not session_id:
            raise Refu
… [9970 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def \\|class \" tools/interactions/socle.py tools/interactions/promotion.py tools/interactions/interaction.py | head -120", "description": "Inspect socle promotion interaction APIs"}`

  ```
tools/interactions/socle.py:51:def _lire_lignes_jsonl(texte: str, origine: str) -> dict[str, dict]:
tools/interactions/socle.py:69:def _lire_fd(fd: int) -> bytes:
tools/interactions/socle.py:82:def valide_dictionnaire(dico: Any) -> dict:
tools/interactions/socle.py:110:def version_dictionnaire(dico: dict) -> str:
tools/interactions/socle.py:116:def charger_dictionnaire(chemin: pathlib.Path | None = None) -> dict:
tools/interactions/socle.py:125:def tokeniser(texte: str) -> list[str]:
tools/interactions/socle.py:135:def _diff(a: Any, b: Any, chemin: str = "corps") -> list[dict]:
tools/interactions/socle.py:155:class Socle:
tools/interactions/socle.py:168:    def __init__(self, dictionnaire: dict | None = None,
tools/interactions/socle.py:183:    def _charger_fichier(self) -> dict[str, dict]:
tools/interactions/socle.py:201:    def _ajouter_persistant(self, obj: dict) -> bool:
tools/interactions/socle.py:262:    def _env(self, operation: str, ok: bool, **champs: Any) -> dict:
tools/interactions/socle.py:269:    def _refus(self, operation: str, code: str, message: str) -> dict:
tools/interactions/socle.py:275:    def versionner(self, dictionnaire: dict | None = None) -> dict:
tools/in
… [3437 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,240p' tools/tests/interactions/test_integration_bout_en_bout.py", "description": "Read end-to-end integration test style"}`

  ```
#!/usr/bin/env python3
"""test_integration_bout_en_bout.py — A23 : chaîne complète formats → action → module → socle → session."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import threading
import time
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import promotion as P  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interactions import validation as V  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402


def _req(commande, params):
    return {"schema": C.SCHEMA_REQUETE, "version": 1, "commande": commande, "params": params}


def _api(port, commande, params, entetes=None):
    import http.client
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    body = json.dumps(_req(commande, params), ensure_ascii=False).encode("utf-
… [6158 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '40,200p' tools/interactions/socle.py && sed -n '255,485p' tools/interactions/socle.py", "description": "Read socle.py key methods"}`

  ```
DICO_PATH = pathlib.Path(__file__).resolve().with_name("dictionnaire.json")
CLES_DICO = {"schema", "version", "nom", "noyau", "nipada", "patchs"}
CLES_NOYAU = {"structures"}
CLES_NIPADA = {"contenus"}
CLES_OBJET = {"schema", "version", "id", "sha256", "corps", "annotation", "provenance",
              "dictionnaire"}
CLES_CORPS = {"type", "codec", "unites", "patchs"}
CLES_PATCH = {"position", "ecart", "raison", "contenu"}
TOKEN_RE = re.compile(r"\w+|[^\w\s]|\s+", re.UNICODE)


def _lire_lignes_jsonl(texte: str, origine: str) -> dict[str, dict]:
    """Analyse un JSONL du socle ; toute ligne non conforme est un refus nommé."""
    objets: dict[str, dict] = {}
    for numero, ligne in enumerate(texte.splitlines(), start=1):
        if not ligne.strip():
            continue
        try:
            obj = json.loads(ligne)
        except (json.JSONDecodeError, ValueError) as exc:
            raise Refus("SOCLE_CORROMPU",
                        f"{origine} ligne {numero} illisible : {exc}") from exc
        if not isinstance(obj, dict) or not isinstance(obj.get("id"), str) or not obj["id"]:
            raise Refus("SOCLE_CORROMPU",
                        f"{origine} ligne {numero} : 
… [18529 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,220p' tools/interactions/promotion.py && echo ===SIDECAR=== && sed -n '1,240p' tools/tests/interactions/test_cli_promotion_sidecar.py", "description": "Read promotion.py and sidecar test"}`

  ```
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
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).res
… [18968 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, pathlib\nd=json.loads(pathlib.Path('tools/interactions/dictionnaire.json').read_text())\nprint(d['noyau']['structures'])\nprint(d['nipada']['contenus'])\nPY", "description": "Show dictionary tokens"}`

  ```
['Le', 'le', 'La', 'la', 'Les', 'les', 'Il', 'il', 'Elle', 'elle', 'de', 'du', 'des', 'et', 'sur', 'dans', 'avec', 'est', 'sont', 'un', 'une', ' ', ',', '.', ';', ':', '!', '?', '\n']
['chat', 'chien', 'dort', 'mange', 'toit', 'souris', 'maison', 'Paris']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '180,330p' tools/interactions/actions.py && echo === && sed -n '186,322p' tools/interactions/interaction.py", "description": "Inspect action interpreter and interaction event"}`

  ```
if len(jetons) < 2:
        raise Refus("FORMAT_ILLISIBLE", "commande console : verbe et cible attendus")
    verbe, cible = jetons[0], jetons[1]
    params: dict[str, Any] = {}
    for jeton in jetons[2:]:
        if "=" not in jeton:
            raise Refus("FORMAT_ILLISIBLE", f"paramètre console sans '=' : {jeton!r}")
        cle, valeur = jeton.split("=", 1)
        if not cle:
            raise Refus("FORMAT_ILLISIBLE", "paramètre console à clé vide")
        if cle in params:
            raise Refus("PARAMETRE_INVALIDE", f"paramètre dupliqué : {cle!r}")
        params[cle] = valeur
    return verbe, cible, params, None


def _json_objet(surface: str) -> dict:
    try:
        obj = json.loads(surface)
    except (json.JSONDecodeError, ValueError) as exc:
        raise Refus("FORMAT_ILLISIBLE", f"JSON invalide : {getattr(exc, 'msg', str(exc))}") from exc
    if not isinstance(obj, dict):
        raise Refus("FORMAT_ILLISIBLE", "surface d'action : objet JSON attendu")
    return obj


def _codec_http(surface: str) -> tuple[str, str, dict, str | None]:
    obj = _json_objet(surface)
    inconnues = set(obj) - CLES_HTTP
    if inconnues:
        raise Refus("FORMAT_ILLISIBLE", f"
… [14607 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '527,652p' tools/interactions/formats.py && echo === && sed -n '1,120p' tools/interactions/commun.py", "description": "Read formats API functions and commun"}`

  ```
def formats_ids() -> list[str]:
    return [f["id"] for f in charger_registre()["formats"]]


def _bloc(format_id: str | None) -> FormatBase:
    charger_registre()
    if not isinstance(format_id, str) or format_id not in _CLASSES:
        raise Refus("FORMAT_INCONNU", f"format inconnu : {format_id!r}")
    return _CLASSES[format_id]()


# --------------------------------------------------------------------------- API publique

def detecte(surface: str) -> dict:
    """Détecte le format le plus probable d'une surface (sans rien inventer)."""
    if not isinstance(surface, str):
        return enveloppe_refus("drave.format", 1, "detecte", None,
                               Refus("FORMAT_ILLISIBLE", "surface non textuelle").vers_dict())
    try:
        charger_registre()
    except Refus as exc:
        return enveloppe_refus("drave.format", 1, "detecte", None, exc.vers_dict())
    scores = []
    for fid in formats_ids():
        score = _bloc(fid).score_detection(surface)
        scores.append({"format": fid, "confiance": round(float(score), 4)})
    scores.sort(key=lambda x: (-x["confiance"], x["format"]))
    meilleur = scores[0] if scores and scores[0]["confiance"] > 0 else 
… [9747 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,160p' tools/interactions/executeur.py && grep -n \"def audit\\|def annuler\\|def executer\" tools/interactions/executeur.py", "description": "Inspect executeur API and audit"}`

  ```
#!/usr/bin/env python3
"""executeur.py — I04 : l'exécuteur d'actions (permissions, effets vérifiés, audit, annulation).

Une action RSN interprétée (I02) n'est **pas** exécutée par l'interprète. L'exécuteur vérifie,
dans cet ordre : budget, permissions, confirmation, préconditions (dans le handler), effets
déclarés **vérifiables** ; il applique alors le handler et **vérifie l'effet observé** ; en cas
d'échec, l'état n'est **jamais** modifié. Il journalise (audit), rend l'exécution idempotente
(même action sur le même état → même résultat, `rejoue: true`) et permet l'annulation si la
capacité l'autorise. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I04-executeur.md`](../../docs/pilotage/backlog/I04-executeur.md).

Usage :
  python3 -m tools.interactions.executeur --porte
  python3 -m tools.interactions.executeur --mesure reports/i04-executeur.json
  python3 -m tools.interactions.executeur --demo
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import sys
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sy
… [6132 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '160,340p' tools/interactions/executeur.py", "description": "Read executeur execute/annuler/audit"}`

  ```
domaine=corps.get("domaine"))
            cap_id = cap["id"]
        try:
            cap = next(c for c in A.charger_capacites() if c["id"] == cap_id)
        except StopIteration as exc:
            raise Refus("ACTION_INVALIDE", f"capacité inconnue : {cap_id!r}") from exc
        out = dict(action)
        out["capacite"] = cap_id
        for cle in ("preconditions", "effets", "permissions", "confirmation",
                    "idempotente", "annulable"):
            out.setdefault(cle, cap.get(cle))
        return out

    def executer(self, action: Any, etat: dict | None = None,
                 contexte: dict | None = None) -> dict:
        """Exécute une action ; toute vérification échouée est un refus, l'état ne bouge pas."""
        etat = copy.deepcopy(etat) if isinstance(etat, dict) else {}
        contexte = dict(contexte or {})
        trace: list[dict] = []
        try:
            act = self._action_complete(action)
            cap_id = act["capacite"]
            if cap_id not in self.handlers:
                raise Refus("EFFET_NON_VERIFIABLE", f"aucun handler pour {cap_id!r}")
            # 1. budget
            budget = contexte.get("budget", 1)
            if no
… [8785 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json\nsys.path.insert(0,'.')\nfrom tools.interactions import formats as F, actions as A, modules as M\ncorps = {\"type\": \"document\", \"titre\": \"Titre parcours\",\n         \"paragraphes\": [\"Le cha … [682 caractères tronqués]`

  ```
console-texte True console-texte True True console-texte True True
html True html True True html True True
json-rsn True json-rsn True True json-rsn True True
markdown True markdown True True markdown True True
xml True xml True True xml True True
csv True csv True True csv True True
{'schema': 'drave.action', 'version': 1, 'operation': 'interpreter', 'ok': True, 'format': 'commande-console', 'surface': 'jouer case:4', 'corps': {'domaine': 'morpion', 'nature': 'action', 'verbe': 'jouer', 'cible': 'case:4', 'parametres': {}}, 'annotation': {'format': 'commande-console', 'source': 'codec-action', 'confiance': 1.0, 'langue': 'und', 'surface_sha256': '2ff5b5196248e885090413c5eefcc795b0d3a3735068526f31f79325006d4cd2'}, 'empreinte': 'a8c2b384a3354d4c61e7a821118001515e392ce6320fc936b3bcc8acddbd20d9', 'candidats': [], 'refus': None, 'trace': [{'etape': 'codec', 'format': 'commande-console'}, {'etape': 'capacite', 'id': 'morpion.jouer'}], 'cout': {'octets': 12}, 'capacite': 'morpion.jouer', 'statut': 'hypothese', 'preconditions': [{'code': 'partie_en_cours', 'description': "la partie n'est pas terminée"}, {'code': 'case_vide', 'description': 'la case cible est vide'}], 'effets': [{'code': '
… [164 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du test de parcours complet A201

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_parcours_complet.py", "content": "#!/usr/bin/env python3\n\"\"\"test_parcours_complet.py — A201 : parcours utilisateur complet sur serveur TLS éphémère.\n\nUn seul scénario déterministe, sans réseau externe, … [46903 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_parcours_complet.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test A201 et mesure du temps

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f 'TEMPS=%e s' python3 -m unittest tools.tests.interactions.test_parcours_complet -v 2>&1", "description": "Run new A201 test with timing", "timeoutMs": 60000}`

  ```
test_parcours_complet (tools.tests.interactions.test_parcours_complet.TestParcoursComplet.test_parcours_complet) ... ok

----------------------------------------------------------------------
Ran 1 test in 3.878s

OK
TEMPS=4.11 s
  ```

### 🤖 Assistant

⏵ Vérification de l'état Git et de l'absence de modifications parasites

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --porcelain && echo --- && git diff --stat && echo --- && python3 -m py_compile tools/tests/interactions/test_parcours_complet.py && echo COMPILE_OK", "description": "Check git status and compile new test"}`

  ```
M reports/rapport-i10d-concurrence.md
 M tools/tests/interactions/test_validation_schemas.py
?? tools/tests/interactions/test_format_xml_securite.py
?? tools/tests/interactions/test_parcours_complet.py
---
 reports/rapport-i10d-concurrence.md                | 10 +++++++++
 .../tests/interactions/test_validation_schemas.py  | 24 ++++++++++++++++++++++
 2 files changed, 34 insertions(+)
---
COMPILE_OK
  ```

### 🤖 Assistant

⏵ Transmission du résultat A201 à l'agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A201 terminé : un seul fichier créé, `tools/tests/interactions/test_parcours_complet.py` (aucun autre fichier touché, aucun commit).\n\nÉtapes testées (un scénario séquentiel `test_parcours_complet`, serveur 127.0.0.1:0 TLS auto-signé  … [3279 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Résultat A201 prêt : test créé, vert en 3,9 s

Fichier créé uniquement : `tools/tests/interactions/test_parcours_complet.py` (aucun autre fichier modifié, aucun commit).

**Étapes testées** (scénario séquentiel unique, serveur TLS éphémère `127.0.0.1:0`, jetons alice/bob, `hotes_supplementaires=["exemple.local"]`, socle/sessions temporaires) :
1. Auth HTTPS : sans jeton 401, alice 200, `Host` `exemple.local` accepté / `evil` 403, diagnostic 16/16, santé 6 formats, UI 200.
2. Formats : les 6 formats via `format.rendre` / `format.lire` (explicite et auto-détection), corps/empreinte invariants ; `action.interpreter` `jouer case:4` ; `module.route` markdown et morpion.
3. Socle/promotion : 4 enregistrements (3 `dragon` + 1 `à`), candidats, détection, promotion par fait (3 patchs résorbés), sidecar 0600 valide D1, `socle.version` D1, re-promotion `DEJA_PRESENT`, décodage D0 → `VERSION_DICTIONNAIRE`, `socle.diff`.
4. Sessions : interaction `demande` → `settled` ; exécuteur morpion `jouer case:0` → effet vérifié, annulation → état restauré, audit cohérent ; bob escalade permissions → 403.
5. Persistance/redémarrage : JSONL 4 lignes sous D1, sidecar 0600, sessions 0600 ; second serveur TLS : version D1, nouvel objet D1 relu, `session.lister` et audits retrouvés, jetons absents des réponses/fichiers.
6. Négatifs : Host/Origin evil 403, sans jeton 401, session inconnue 422, promotion sans fait refusée nommément, aucune 500/Traceback, arrêt propre des 2 serveurs < 2 s chacun.

**Sortie exacte** :
```
test_parcours_complet (tools.tests.interactions.test_parcours_complet.TestParcoursComplet.test_parcours_complet) ... ok

----------------------------------------------------------------------
Ran 1 test in 3.878s

OK
```
**Temps** : 3,878 s (unittest) / 4,11 s (`/usr/bin/time`).
**Écarts** : aucun bug produit détecté.

