# Session DSH — relecture

- identifiant : `68236421-06c4-420d-902c-e1d0a2e45c41`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:45:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Journée du 2026-12-17, mission A304 : I12 — adaptateurs **fichiers** et **OntoWave** (sans changer le noyau). Tu écris UNIQUEMENT : nouveaux `tools/interactions/adaptateur_fichiers.py`, `tools/interactions/adaptateur_ontowave.py`, nouveaux `tools/tests/interactions/test_adaptateur_fichiers.py`, `test_adaptateur_ontowave.py`, nouveau `reports/rapport-i12-adaptateurs-fichiers.md`. Ne touche AUCUN autre fichier (surtout pas docs/journal/en-cours/roadmap/AGENTS.md, `tools/interactions/socle.py`/`sessions.py`/`natif_multisurface.py`, ni fichiers 5bfd42e1). Ne commit pas. Lis `tools/interactions/socle.py` (Socle, objets/decoder/empreinte/valide_objet), `tools/interactions/validation.py`, `reports/rapport-i12-adaptateurs.md`, `docs/pilotage/backlog/I12-adaptateurs-lourds.md`, `tools/tests/interactions/test_socle_persistance.py`.

Contexte : libfuse3 runtime présent (`/usr/lib64/libfuse3.so.3`) mais **pas d'en-têtes fuse3 ni de binding Python** (`/usr/include/fuse3` absent, pkg-config fuse3 absent) ; ne tente pas de mount noyau fragile. Construis deux adaptateurs neutres et mesurés :
1. `adaptateur_fichiers.py` : exporte un `Socle` (objets + dictionnaire + version) vers une arborescence sémantique de fichiers (ex. `index.json`, `objets/<sha256>/corps.json`, `texte.txt`, `annotation.json`, `provenance.json`, `dictionnaire.json`, `dictionnaire.dico.json`), déterministe, fichiers/dossiers en 0600/0700, `importer`/`relire` reconstruit un `Socle` (ou vérifie) avec **mêmes ids, mêmes empreintes, décodage fidèle** ; refuse nommément objets inconnus/corrompus, hash incohérent, dictionnaire absent/invalide, fichier supplémentaire interdit ou manifeste cassé ; pas de seconde source de vérité (identité/empreinte recalculées par le socle) ; limites claires. Mesure volume (octets) et temps export/import sur un corpus déterministe (ex. 10 textes).
2. `adaptateur_ontowave.py` : produit une **vue neutre** (JSON strict, schéma/version, nœuds/arêtes/annotations/classes) des objets sémantiques + dictionnaire pour une cible d'affichage (OntoWave absent) ; aucune logique métier ni exécution d'action, aucune fuite de format dans le corps ; déterministe, ordres triés, empreinte de la vue vérifiable, refus nommés si entrées invalides ; documente que c'est un adaptateur de vue, pas un remplacement d'OntoWave.
3. Tests unitaires rapides (<8 s) : aller-retour fidèle, déterminisme, permissions, refus (objet inconnu/corrompu/hash/dico/supplément), vue OntoWave neutre et stable, mesure reproductible ; le tout sans réseau ni dépendance externe.
4. Rapport `reports/rapport-i12-adaptateurs-fichiers.md` : contrat, résultats mesurés (objets/octets/temps), contrôles négatifs, limites (FUSE noyau bloqué : pas d'en-têtes/bindings ; OntoWave cible absente), ce qui pourrait être faux.
Lance tes tests : `python3 -m unittest tools.tests.interactions.test_adaptateur_fichiers tools.tests.interactions.test_adaptateur_ontowave` et `bash tools/porte-i12.sh`. Rends compte rendu concis (≤10 lignes) : API, résultats chiffrés, refus testés, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Reading socle.py, validation.py, and related I12 docs/tests.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/interactions/ && ls tools/tests/interactions/", "description": "Check repo status and interaction files"}`

  ```
M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
s/v7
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
__init__.py
__pycache__
test_actions.py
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
test_
… [2078 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/validation.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i12-adaptateurs.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I12-adaptateurs-lourds.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py"}`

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
… [35821 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/validation.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """validation.py — A15 : mini-validateur JSON Schema (stdlib) des enveloppes du programme I.
3: 
4: Valide un sous-ensemble volontairement borné de JSON Schema 2020-12 : type, const, enum,
5: required, properties, additionalProperties, items, pattern, minimum, maximum, oneOf. Aucune
6: dépendance externe. Sert à vérifier que les enveloppes réelles respectent les schémas
7: `tools/schemas/drave-*-v1.json` et que les schémas sont bien formés.
8: """
9: from __future__ import annotations
10: 
11: import json
12: import pathlib
13: import re
14: from typing import Any
15: 
16: RACINE = pathlib.Path(__file__).resolve().parents[2]
17: SCHEMAS_DIR = RACINE / "tools/schemas"
18: TYPES = {"object": dict, "array": list, "string": str, "boolean": bool,
19:          "integer": int, "number": (int, float), "null": type(None)}
20: 
21: 
22: def _court(valeur: Any, limite: int = 100) -> str:
23:     """Représentation bornée et sûre (un entier géant ne doit pas lever)."""
24:     try:
25:         texte = repr(valeur)
26:     except Exception:  # noq
… [6471 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i12-adaptateurs.md</path>
<type>file</type>
<content>
1: # I12 (partiel) — Réseau, sessions, rôles et persistance : jeton 5/5, quota 4/4, sessions 11/11, multi-utilisateurs 8/8, TLS 3/3, persistance 5/5, sessions persistées 8/8
2: 
3: > **Ligne de roadmap** : I4.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **partiel — la couche
4: > réseau/multi-utilisateur est mesurée ; FUSE et OntoWave restent différés** — **jeton 5/5**
5: > (401 sans, 403 faux, 200 vrai, non divulgué, UI statique sans jeton) ; **quota 4/4** (2 ok,
6: > 3ᵉ → 429 `QUOTA_DEPASSE` + `Retry-After`, reset de fenêtre) ; **sessions 11/11** (interaction,
7: > exécuteur, isolation, permissions non élargies, rejeu, annulation, audit, fermeture) ;
8: > **persistance 5/5** (JSONL, rechargement fidèle, candidats) ; **TTL 2/2** ; **sessions persistées 8/8** (snapshot JSON atomique 0600, reprise après redémarrage, reprise HTTP) ; **multi-utilisateurs 8/8** (rôles par jeton, quota par identité, non-élévation 403, sessions concurrentes) ; **TLS 3/3** (HTTPS, refus HTTP en clair, config incomplète refusée) ; **concurrence 5/5** ; **socle concurrent 5/5**.
9: >
1
… [11285 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I12-adaptateurs-lourds.md</path>
<type>file</type>
<content>
1: # I12 — Adaptateurs lourds : FUSE, OntoWave, réseau et multi-utilisateur
2: 
3: > **Statut** : partiel · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10
4: > **Ligne de roadmap** : I4.1 · **Résultat** : [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md) — réseau/sessions/persistance : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, **sessions persistées 8/8** (reprise HTTP), **multi-utilisateurs 8/8, TLS 3/3** (rôles par jeton, quota par identité, non-élévation 403), concurrence 5/5 ; FUSE/OntoWave différés
5: > **Résumé** : Brancher le socle sémantique sur des surfaces lourdes — système de fichiers FUSE, affichage OntoWave, exposition réseau et multi-utilisateur — seulement après un usage réel mesuré.
6: > **Glossaire** : [contrat](../../theorie/glossaire/entrees/contrat.md) · [rejeu](../../theorie/glossaire/entrees/rejeu.md)
7: 
8: ## Le besoin
9: 
10: Le socle (I06) et les interfaces (I10) sont d'abord locaux et stateless. FUSE, OntoWave, le réseau
11: et le multi-utilisateur sont des
… [4088 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle_persistance.py — A14 : persistance JSONL durable du socle sémantique.
3: 
4: Vérifie : roundtrip persistant exact (objets/lire/decoder/candidats), déduplication sans
5: duplication de ligne, mode 0600 + création du répertoire, append concurrent depuis deux
6: processus sans perte ni doublon, et refus nommé `SOCLE_CORROMPU` d'un fichier corrompu.
7: """
8: from __future__ import annotations
9: 
10: import json
11: import pathlib
12: import stat
13: import subprocess
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: if str(RACINE) not in sys.path:
20:     sys.path.insert(0, str(RACINE))
21: 
22: from tools.interactions import socle as S  # noqa: E402
23: from tools.interactions.commun import Refus  # noqa: E402
24: 
25: 
26: class TestSoclePersistance(unittest.TestCase):
27:     def setUp(self):
28:         self._tmp = tempfile.TemporaryDirectory(prefix="drave_socle_persistance_")
29:         self.tmp = pathlib.Path(self._tmp.name)
30
… [7295 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading commun.py, porte-i12.sh, test_i12.py, and conventions.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-i12.sh"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/dictionnaire.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-i12.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-i12.sh — A1/I12 : jeton, quota, sessions isolées, persistance du socle.
3: set -u
4: cd "$(dirname "$0")/.."
5: echo "=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ==="
6: python3 -m tools.interactions.sessions --porte || exit 1
7: python3 -m unittest tools.tests.interactions.test_i12 >/tmp/porte-i12-tests.log 2>&1
8: if [ $? -ne 0 ]; then
9:   echo "  ❌ tests en échec (voir /tmp/porte-i12-tests.log)"
10:   tail -30 /tmp/porte-i12-tests.log
11:   exit 1
12: fi
13: echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-i12-tests.log | head -1)"
14: python3 -m tools.interfaces.mesure_i12 --porte
15: CODE=$?
16: [ "$CODE" = 0 ] && echo "✅ porte I12 verte" || echo "❌ porte I12 ROUGE (code $CODE)"
17: exit "$CODE"

(End of file - total 17 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_i12.py — A1/I12 : jeton, quota, sessions, persistance, TTL."""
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
13: from tools.interactions import sessions as SES  # noqa: E402
14: from tools.interfaces import mesure_i12 as M  # noqa: E402
15: 
16: 
17: class TestI12(unittest.TestCase):
18:     def test_sessions_direct(self):
19:         h = {"t": 100.0}
20:         store = SES.SessionStore(horloge=lambda: h["t"], ttl_s=5.0, max_sessions=2)
21:         a = store.creer("interaction")
22:         self.assertTrue(a["ok"], a)
23:         sid = a["session_id"]
24:         r = store.evenement(sid, {"type": "demande", "surface": "jouer case:4",
25:                                   "format": "commande-console"})
26:         self.assertTrue(r["ok"], r)
27:         h["t"] += 6.0
28:         self.assertEqual(store.evenement(sid, {"type": "interruptio
… [1755 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/dictionnaire.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.dictionnaire",
3:  "version": 1,
4:  "nom": "socle-v1",
5:  "noyau": {
6:   "structures": ["Le", "le", "La", "la", "Les", "les", "Il", "il", "Elle", "elle", "de", "du", "des", "et", "sur", "dans", "avec", "est", "sont", "un", "une", " ", ",", ".", ";", ":", "!", "?", "\n"]
7:  },
8:  "nipada": {
9:   "contenus": ["chat", "chien", "dort", "mange", "toit", "souris", "maison", "Paris"]
10:  },
11:  "patchs": []
12: }

(End of file - total 12 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """natif_multisurface.py — I09 (partiel) : ports typés N1/N2/N3 et banc A/B.
3: 
4: Le contrat des ports est posé : chaque port a un **domaine `D`** déclaré, un état
5: `entraine` (sinon `PORT_NON_ENTRAINE`), et opère sur la **RSN** (jamais la surface pour N2/N3).
6: Le banc A/B compare, sur le même corpus tenu à l'écart, un **classique** (détecteur de format,
7: Naive Bayes de classe, minimax exact) à un **port neuronal de référence** (softmax linéaire
8: numpy, déterministe, entraîné par descente de gradient). Règle : le neuronal ne remplace le
9: classique que s'il **bat** ; sinon le négatif est écrit et le classique reste.
10: 
11: **Limite nommée** : le modèle natif `drave-n0` n'est pas entraîné ici (`torch` absent de la
12: machine) ; ce banc mesure le **contrat des ports et l'A/B** avec un port de référence numpy.
13: Le port natif réel (N1 par format, N2 plongement, N3 politique) reste à brancher quand un
14: modèle natif et un corpus/gold seront disponibles. Fiche :
15: [`I09-natifs-multisurfaces.md`](../../docs/pilo
… [28698 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interactions/adaptateur* tools/tests/interactions/test_adaptateur* reports/rapport-i12-adaptateurs-fichiers.md 2>&1; ls /usr/lib64/libfuse3.so.3 /usr/include/fuse3 2>&1; pkg-config --exists fuse3; echo pkg=$?; python3 -c \"i … [89 caractères tronqués]`

  ```
ls: cannot access 'tools/interactions/adaptateur*': No such file or directory
ls: cannot access 'tools/tests/interactions/test_adaptateur*': No such file or directory
ls: cannot access 'reports/rapport-i12-adaptateurs-fichiers.md': No such file or directory
ls: cannot access '/usr/lib64/libfuse3.so.3': No such file or directory
ls: cannot access '/usr/include/fuse3': No such file or directory
pkg=1
Traceback (most recent call last):
  ```

### 🤖 Assistant

⏵ Checking FUSE library paths and any OntoWave reference.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la /usr/lib64/libfuse* /usr/lib/x86_64-linux-gnu/libfuse* 2>&1 | head -20; find /usr -maxdepth 4 -name 'libfuse3.so*' 2>/dev/null | head; ls -d /usr/include/fuse* 2>&1; ls -d ../OntoWave ../ontowave 2>&1; grep -R \"OntoWave\" -n  … [152 caractères tronqués]`

  ```
ls: cannot access '/usr/lib/x86_64-linux-gnu/libfuse*': No such file or directory
-rwxr-xr-x. 1 root root 366864  9 sep 10:42 /usr/lib64/libfuse3.so.3.18.3
lrwxrwxrwx. 1 root root     18  9 sep 10:42 /usr/lib64/libfuse3.so.4 -> libfuse3.so.3.18.3
lrwxrwxrwx. 1 root root     16 18 jui  2025 /usr/lib64/libfuse.so.2 -> libfuse.so.2.9.9
-rwxr-xr-x. 1 root root 272704 18 jui  2025 /usr/lib64/libfuse.so.2.9.9
/usr/lib64/libfuse3.so.4
/usr/lib64/libfuse3.so.3.18.3
ls: cannot access '/usr/include/fuse*': No such file or directory
ls: cannot access '../ontowave': No such file or directory
../OntoWave
docs/pilotage/backlog/I12-adaptateurs-lourds.md:1:# I12 — Adaptateurs lourds : FUSE, OntoWave, réseau et multi-utilisateur
docs/pilotage/backlog/I12-adaptateurs-lourds.md:4:> **Ligne de roadmap** : I4.1 · **Résultat** : [`rapport-i12-adaptateurs.md`](../../../reports/rapport-i12-adaptateurs.md) — réseau/sessions/persistance : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, **sessions persistées 8/8** (reprise HTTP), **multi-utilisateurs 8/8, TLS 3/3** (rôles par jeton, quota par identité, non-élévation 403), concurrence 5/5 ; FUSE/OntoWave différés
docs/pilotage/backlog/I12-adap
… [1305 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_artefacts_socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_artefacts_socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_artefacts_socle.py — A206 : artefacts et permissions du socle persisté.
3: 
4: Vérifie, via le routeur `commandes` et en répertoire temporaire, les fichiers laissés par :
5: 1. `socle.enregistrer` : JSONL du socle en 0600, verrou `.lock` créé uniquement par la
6:    mutation verrouillée et en 0600, aucun sidecar ni résidu `.tmp.*` ;
7: 2. `promotion.promouvoir` : JSONL, sidecar `socle.jsonl.dico.json` et `.lock` en 0600,
8:    aucun résidu `.tmp.*`, y compris après une seconde promotion vers un autre token ;
9: 3. `C.configurer(socle_path=...)` vers un autre répertoire : l'ancien répertoire n'est rien
10:    modifié et son sidecar n'est pas lu ; `configurer(socle_path="", reinitialiser_store=True)`
11:    ne crée aucun fichier dans le cwd ;
12: 4. le refus d'une promotion sans fait valide : instantané complet (noms/octets/modes) du
13:    répertoire inchangé avant/après ;
14: 5. le contrôle négatif d'un sidecar corrompu : aucun `.tmp.*` résiduel et aucun mode
15:    différent de 0600 après l'échec.
16: """
17:
… [16753 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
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
13: from tools.interactions import natif_multisurface as N  # noqa: E402
14: 
15: 
16: class TestNatifMultisurface(unittest.TestCase):
17:     def test_ports_et_domaine(self):
18:         corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
19:         p = N.PortN2(["classe-a", "classe-b"]).entrainer([corps], ["classe-a"])
20:         self.assertEqual(p.phi(corps), p.phi(corps))
21:         with self.assertRaises(N.Refus) as ctx:
22:             N.PortN2(["classe-a"]).predire({"type": "document"})
23:         self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
24:         with self.assertRaises(N.Refus) as ctx2:
25:             p.predire({"type": "document"}, tache="autre")
26
… [2085 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting OntoWave repo briefly for any view-format contract.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub && ls -la OntoWave 2>&1 | head -20; find OntoWave -maxdepth 2 -type f 2>/dev/null | head -20", "description": "Inspect OntoWave directory contents"}`

  ```
total 20
drwxr-xr-x. 1 stephane stephane   254  5 aoû 11:13 .
drwxr-xr-x. 1 stephane stephane  2710  5 déc 08:54 ..
drwxr-xr-x. 1 stephane stephane     0 19 mai  2026 copilotage
drwxr-xr-x. 1 stephane stephane   270 26 mai  2026 docs
drwxr-xr-x. 1 stephane stephane   210  5 aoû 14:26 .git
drwxr-xr-x. 1 stephane stephane    46 26 mai  2026 .github
-rw-r--r--. 1 stephane stephane    41  5 aoû 13:57 .gitignore
-rw-r--r--. 1 stephane stephane   106 19 mai  2026 .gitmodules
drwxr-xr-x. 1 stephane stephane 10194 20 mai  2026 node_modules
-rw-r--r--. 1 stephane stephane    87 21 mai  2026 OntoWave.code-workspace
-rw-r--r--. 1 stephane stephane  3889 26 mai  2026 package.json
drwxr-xr-x. 1 stephane stephane    42 26 mai  2026 src
drwxr-xr-x. 1 stephane stephane     6 26 mai  2026 tests
-rw-r--r--. 1 stephane stephane   595 26 mai  2026 vite.config.dist.ts
drwxr-xr-x. 1 stephane stephane    26 19 mai  2026 .vscode
OntoWave/.git/description
OntoWave/.git/COMMIT_EDITMSG
OntoWave/.git/FETCH_HEAD
OntoWave/.git/REBASE_HEAD
OntoWave/.git/ORIG_HEAD
OntoWave/.git/HEAD
OntoWave/.git/packed-refs
OntoWave/.git/config
OntoWave/.git/index
OntoWave/.github/copilot-instructions.md
OntoWave/.vscode/setting
… [224 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/schemas/ | head -40 && ls reports/*.json | head -20", "description": "List schema and report json conventions"}`

  ```
drave-action-v1.json
drave-annotation-v1.json
drave-annotation-v2.json
drave-capacites-v1.json
drave-diagnostic-v1.json
drave-dictionnaire-v1.json
drave-execution-v1.json
drave-formats-v1.json
drave-format-v1.json
drave-info-v1.json
drave-interaction-v1.json
drave-modules-v1.json
drave-module-v1.json
drave-objet-v1.json
drave-promotion-v1.json
drave-reponse-v1.json
drave-requete-v1.json
drave-session-v1.json
drave-socle-v1.json
reports/0x2840-global.json
reports/0x2840-introuvable.json
reports/0x2840.json
reports/100g.json
reports/732147.json
reports/a2.6-bande-experts.json
reports/a26-bilan.json
reports/a26-lot-disque.json
reports/a6.2-residence.json
reports/a80-audit-final.json
reports/a80-indice-qualifie.json
reports/a80-melange-qualifie.json
reports/a80-pannes-ppl.json
reports/a80-porte-adaptateur.json
reports/a80-porte-budget.json
reports/a80-porte-bus.json
reports/a80-porte-bus-socket.json
reports/a80-porte-c4-retard.json
reports/a80-porte-consolidation.json
reports/a80-porte-cycle-c2.json
[stderr]
ls: write error: Broken pipe
  ```

### 🤖 Assistant

⏵ Writing adaptateur_fichiers.py with export/import, validations, and measurement.

