# Session DSH — relecture

- identifiant : `2abe3db5-0bee-4017-8f7b-7981b1ab0211`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 16:42:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **Chantier 1 — Interlingua neutre typé (Panini-FS/RSN)**, budget généreux (~25 min), écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/interlingua.py`, `tools/tests/interactions/test_interlingua.py`, `reports/rapport-interlingua-modele.md`, `reports/interlingua-modele.json`. Ne modifie AUCUN fichier existant (pas docs/journal/en-cours/roadmap/AGENTS/schemas, pas socle.py/formats.py, pas fichiers 5bfd42e1). Ne commit pas.

Lis pour t'aligner : `tools/interactions/socle.py` (Socle, objets, dictionnaire, annotations, patchs, provenance, hash), `tools/interactions/commun.py` (Refus, canon_json, empreinte, valide_corps/annotation), `tools/interactions/formats.py` (6 formats, RSN/corps), `docs/pilotage/backlog/I06-socle-semantique.md`, `docs/implantation/adaptateurs-i12.md`.
Objectif : Formaliser l'**interlingua sémantique** au-dessus du socle existant, **sans compression comme finalité** :
- Objet neutre typé `drave.interlingua.objet` v1 : identité/hash, **type sémantique** (ex. document, requête, action, étape_interaction, annotation), corps neutre canonique, **dictionnaire de types/rôles** (dictionnaire versionné propre, rôles autorisés, validations fermées), **annotations multiples typées** `{role, valeur, source, confiance}` (conserver la pluralité/ambiguïté, pas d'écrasement silencieux), provenance, version(s), patchs ; compatibilité/relecture des objets du socle existant (`Socle`) sans les casser.
- **Canonicalisation** déterministe (ordre des clés/listes, normalisation des annotations/roles, hash stable) et **équivalence sémantique** (mêmes sens/types/annotations/provenance selon règles explicites ; variance de surface/sérialisation non significative) ; **projection RSN ↔ socle** : encode/décode l'objet neutre vers/depuis le corps RSN/socle sans perte des informations sémantiques nécessaires (annotations/provenance/version), fidélité testée.
- API claire : `creer_objet`, `valider_objet`, `canoniser`, `empreinte_semantique`, `equivalents`, `fusionner_annotations` ou `ajouter_annotation` (multiplicité conservée), `projeter_rsn`, `depuis_socle`, `vers_socle`, `dictionnaire_interlingua` ; refus nommés (`INTERLINGUA_INVALIDE`, `TYPE_INCONNU`, `ROLE_INCONNU`, `ANNOTATION_INVALIDE`, `HASH_INCOHERENT`, `EQUIVALENCE_REFUSEE` etc), aucune réparation silencieuse.
- Tests rapides (<10 s) : création/validation/refus, canonicalisation/déterminisme 2 exécutions, équivalence positive/négative, annotations multiples (même rôle sources différentes conservées), projection fidèle RSN/socle aller-retour, contrôle négatif (objet altéré/hash faux/annotation inconnue/type inconnu refusés), aucune perte d'annotation/provenance.
- Rapport/JSON : modèle, contrat, mesures (nb objets, types/rôles, temps, fidélité), contrôles négatifs, limites (pas d'ontologie complète, pas de moteur d'inférence, pas de compression), ce qui pourrait être faux. JSON strict sans NaN.
Lance `python3 -m unittest tools.tests.interactions.test_interlingua -v`. Compte rendu ≤8 lignes : API, schéma, chiffres/tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Lecture des fichiers d'alignement du socle et des specs I06/I12.

- **bash** `{"command": "git branch --show-current && git status --short | head -20 && ls tools/interactions/ && ls tools/tests/interactions/ 2>/dev/null && ls reports/ | head -20", "description": "Check branch, status, and directory listings"}`

  ```
s/v7
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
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
test_cli
… [2644 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I06-socle-semantique.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/adaptateurs-i12.md"}`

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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.
3: 
4: Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
5: relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
6: `console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
7: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
8: fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).
9: 
10: Usage :
11:   python3 -m tools.interactions.formats --porte
12:   python3 -m tools.interactions.formats --mesure reports/i01-formats.json
13:   python3 -m tools.interactions.formats --demo
14: """
15: from __future__ import annotations
16: 
17: import argparse
18: import csv
19: import html as _html
20: import io
21: import json
22: import pathlib
23: import sys
24: import xml.etree.ElementTree as ET
25: from html.parser import HTMLParser
26: from typing import Any
27: 
28: RACINE = pathlib.Path(__file__
… [41077 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I06-socle-semantique.md</path>
<type>file</type>
<content>
1: # I06 — Socle sémantique neutre : registre d'objets, dictionnaire versionné, patchs
2: 
3: > **Statut** : mesurée · **Priorité** : P1 · **Programme** : I · **Dépend de** : I05
4: > **Ligne de roadmap** : I2.1 · **Résultat** : [`rapport-i06-socle.md`](../../../reports/rapport-i06-socle.md) — fidélité 10/10, déterminisme 10/10, traçabilité 10/10, 2 candidats, refus 7/7 ; **A14** persistance durcie (flock, fsync, 0600, déduplication, 2 processus → 32 ids sans perte, 5 tests)
5: > **Résumé** : Un registre d'objets neutres et un dictionnaire versionné (noyau + NIPADA + patchs) à décodage déterministe — le lien avec Panini-FS, sans objectif de compression.
6: > **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-semantique-neutre.md) · [contrat](../../theorie/glossaire/entrees/contrat.md)
7: 
8: ## Le besoin
9: 
10: Les objets neutres (corps canoniques, annotations, provenance) ne vivent aujourd'hui que dans des
11: fichiers ou des processus : pas de registre que l'on puisse interroger, versionner et rejouer ;
12: et Panini-FS (décompo
… [3989 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/adaptateurs-i12.md</path>
<type>file</type>
<content>
1: # Contrat des adaptateurs I12 — fichiers, FUSE, OntoWave, file, comptes, TLS
2: 
3: > **Date** : 2026-12-17 · **Programme** : I (I12) · **Théorie** : [interactions-modules.md](../theorie/interactions-modules.md)
4: > **Fiches** : [I12](../pilotage/backlog/I12-adaptateurs-lourds.md) · **Rapports** : voir la
5: > section [Rapports](#rapports) plus bas.
6: >
7: > **Principe** : un adaptateur expose le socle ou le routeur **sans changer le noyau ni les
8: > schémas**. Les objets, annotations, identifiants, empreintes, refus nommés et versions du
9: > dictionnaire restent ceux de I06/I08/I09/I10 ; l'adaptateur n'est jamais une seconde source de
10: > vérité.
11: 
12: ## 1. Adaptateurs livrés
13: 
14: | adaptateur | module | contrat |
15: |---|---|---|
16: | **fichiers** | [`tools/interactions/adaptateur_fichiers.py`](../../tools/interactions/adaptateur_fichiers.py) | `exporter(socle, dossier)` / `importer(dossier)` : arborescence déterministe (`index.json`, `dictionnaire.json`, `objets/<sha>/{corps,texte,annotation,provenance}`), 0700/0600, refus d'un fichier/
… [5022 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des tests existants, du dictionnaire et d'un rapport type pour aligner les conventions.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py", "limit": 160}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/__init__.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/dictionnaire.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle.py — I06 : fidélité, déterminisme, patchs (traces d'échec), version, refus."""
3: from __future__ import annotations
4: 
5: import copy
6: import pathlib
7: import sys
8: import unittest
9: 
10: RACINE = pathlib.Path(__file__).resolve().parents[3]
11: if str(RACINE) not in sys.path:
12:     sys.path.insert(0, str(RACINE))
13: 
14: from tools.interactions import socle as S  # noqa: E402
15: from tools.interactions.commun import empreinte  # noqa: E402
16: 
17: 
18: class TestSocle(unittest.TestCase):
19:     def setUp(self):
20:         self.socle = S.Socle()
21: 
22:     def test_encode_decode_fidele(self):
23:         for t in ("Le chat dort.", "Le chien mange la souris.",
24:                   "Le chat dort à Paris.", "Le dragon dort."):
25:             r = self.socle.enregistrer(t, langue="fr")
26:             self.assertTrue(r["ok"], r)
27:             obj = r["objet"]
28:             self.assertEqual(obj["schema"], "drave.objet")
29:             self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
30:      
… [4826 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/__init__.py</path>
<type>file</type>
<content>
1: """interactions — les modules du programme I : formats, actions, interaction, socle.
2: 
3: Programme I (voir `docs/pilotage/programme-i.md`) : les formats de présentation sont des
4: surfaces comme les langues, les actions des opérations typées, l'interaction un protocole
5: d'état transport-agnostique, et le socle sémantique un registre d'objets neutres.
6: """
7: from __future__ import annotations
8: 
9: __version__ = "0.1.0"

(End of file - total 9 lines)
</content>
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

- **bash** `{"command": "ls reports/ | grep -i -E 'i06|socle|interlingua' ; ls reports/*.md | head -5; python3 -c \"import json;d=json.load(open('reports/i06-socle.json'));print(list(d.keys()))\"", "description": "Check existing reports and JSON keys"}`

  ```
i06-socle.json
rapport-i06-socle.md
reports/07-mesures-couche-commune.md
reports/aiguille-30b.md
reports/aiguille-gpt-oss.md
reports/alignement-verne.md
reports/bilan-b11.md
['schema', 'version', 'dictionnaire', 'n_textes', 'fidelite', 'determinisme', 'tracabilite', 'candidats_porteurs', 'candidats_detection_ok', 'patchs_total', 'tailles', 'refus']
[stderr]
ls: write error: Broken pipe
  ```

### 🤖 Assistant

⏵ Recherche des mentions d'interlingua et lecture du rapport I06.

- **bash** `{"command": "grep -ril \"interlingua\" --include=\"*.md\" --include=\"*.py\" --include=\"*.json\" . 2>/dev/null | head -20", "description": "Search repo for interlingua references"}`

  ```
./reports/restitution-udhr.json
./reports/restitution-udhr-flux.json
./reports/07/p1.md
./data/udhr/meta.json
./data/udhr/genealogie.json
./data/udhr/familles/index.json
./tools/docwatch/.venv/lib/python3.13/site-packages/docutils/writers/latex2e/__init__.py
./tools/tests/linguistique/profils_udhr.json
./journal/sessions/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/digest.md
./journal/sessions/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/rapport.md
./docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md
./docs/theorie/modele-natif.md
./build/lib/tools/tests/linguistique/profils_udhr.json
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i06-socle.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i06-socle.json", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i06-socle.md</path>
<type>file</type>
<content>
1: # I06 — Socle neutre : fidélité 10/10, déterminisme 10/10, traçabilité 10/10, refus 7/7
2: 
3: > **Ligne de roadmap** : I2.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **un registre d'objets
4: > neutres et un dictionnaire versionné** — **10/10** restitutions exactes (`décodage == original`),
5: > **10/10** déterminismes (même entrée → même objet, même id), **10/10** traçabilités (chaque patch
6: > nomme l'unité et l'écart), **2** objets porteurs de patchs détectés comme **candidats** (10/10
7: > de détection, aucun faux positif), **7/7** refus nommés ; dictionnaire `socle-v1` version
8: > `9379c6c6…` (29 structures, 8 contenus).
9: >
10: > **Dispositif** : CPU seul, bibliothèque standard, sans modèle ; module
11: > [`socle.py`](../tools/interactions/socle.py), dictionnaire
12: > [`dictionnaire.json`](../tools/interactions/dictionnaire.json), schémas
13: > [`drave-objet-v1.json`](../tools/schemas/drave-objet-v1.json) et
14: > [`drave-socle-v1.json`](../tools/schemas/drave-socle-v1.json), tests
15: > [`test_socle.py`](../tools/tests/interactions/test_socle.py), `te
… [8564 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i06-socle.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.socle",
3:  "version": "9379c6c6ef23d3b4670b3ef0186fcd71ddfb0c58cba87412b3b13e1932e940bf",
4:  "dictionnaire": {
5:   "nom": "socle-v1",
6:   "version": "9379c6c6ef23d3b4670b3ef0186fcd71ddfb0c58cba87412b3b13e1932e940bf",
7:   "structures": 29,
8:   "contenus": 8
9:  },
10:  "n_textes": 10,
11:  "fidelite": 10,
12:  "determinisme": 10,
13:  "tracabilite": 10,
14:  "candidats_porteurs": 2,
15:  "candidats_detection_ok": 10,
16:  "patchs_total": 2,
17:  "tailles": [
18:   {
19:    "source": 13,
20:    "corps": 259,
21:    "unites": 6,
22:    "patchs": 0
23:   },
24:   {
25:    "source": 25,
26:    "corps": 382,
27:    "unites": 10,
28:    "patchs": 0
29:   },
30:   {
31:    "source": 27,
32:    "corps": 444,
33:    "unites": 12,
34:    "patchs": 0
35:   },
36:   {
37:    "source": 14,
38:    "corps": 259,
39:    "unites": 6,
40:    "patchs": 0
41:   },
42:   {
43:    "source": 8,
44:    "corps": 197,
45:    "unites": 4,
46:    "patchs": 0
47:   },
48:   {
49:    "source": 20,
50:    "corps": 382,
51:    "unites": 10,
52:    "patchs": 0
53:   
… [176 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des contraintes de tests globaux sur les rapports JSON et la structure du module.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_reports_json_valides.py"}`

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

- **bash** `{"command": "grep -n \"socle\\|interlingua\\|I06\" docs/theorie/interactions-modules.md | head -30; ls tools/schemas | grep -i -E \"objet|socle\"", "description": "Check theory doc and schemas references"}`

  ```
5:> à l'**interaction** (le protocole d'état), avec la **RSN** pour type neutre et un **socle
148:| socle sémantique | POC Panini-FS ; pas de FS ni de dictionnaire servi | I06 : registre/API, dictionnaire versionné, patchs ; I08 : promotion et versions |
drave-objet-v1.json
drave-socle-v1.json
  ```

