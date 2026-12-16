# Session DSH — relecture

- identifiant : `0f1e48d4-757c-4137-8a2e-fe6191a2ad3b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 16:01:44
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission compacte A282 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_formats_rendre.py` (unittest stdlib, français, <5 s). Ne modifie AUCUN autre fichier, ne commit pas. Lis seulement `tools/interactions/formats.py` et `tools/tests/interactions/test_proprietes_formats.py`.

Avec `random.Random(20261216)`, génère ~150 corps malformés (None, liste, str, int géant `10**5000`, dict sans type/type inconnu/`titre` non str/`paragraphes` non liste/éléments non str/`liste` non liste/éléments non str, flottants, chaînes avec surrogate isolé `\ud800`, `\x00`, `\r\n`, `<`, `&`, `#`, `"`, `,`, clés supplémentaires) et appelle `F.rendre(corps, fmt)` pour les 6 formats (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) : aucune exception non rattrapée, résultat dict avec `ok` booléen et refus nommé si faux (ou forme retour réelle de `rendre` si ce n'est pas une enveloppe — vérifie la signature et adapte), jamais de sortie silencieusement corrompue ; contrôle négatif : 12 corps clairement invalides → refus nommés ; contrôle positif : corps document valide rendu relu fidèlement sur les 6 formats. Compte rendu ≤5 lignes : corps/cas, temps, sortie exacte unittest, bugs (scénario/attendu/obtenu), fichier créé. Ne commit pas.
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

⏵ Lecture des deux fichiers autorisés pour comprendre `rendre` et les formats.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_formats.py"}`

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
… [39492 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_proprietes_formats.py — tests de propriétés des six formats (I01/A17/A62).
3: 
4: Génère un corpus déterministe de 80 documents neutres variés avec
5: `random.Random(20261216)`, puis vérifie pour chacun des six formats
6: (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) les propriétés du contrat
7: `drave.format` : rendu, relecture exacte, empreinte, miroir, annotation,
8: corps neutre (sans clé de format ni flottant), détection et refus nommés.
9: 
10: Contrôles négatifs : corps avec flottant (`CORPS_FLOTTANT`), surface
11: corrompue ou format inconnu (`FORMAT_ILLISIBLE` / `FORMAT_INCONNU`), surface
12: non textuelle (`FORMAT_ILLISIBLE`), `lire("")` refusé.
13: """
14: from __future__ import annotations
15: 
16: import pathlib
17: import random
18: import sys
19: import unittest
20: 
21: RACINE = pathlib.Path(__file__).resolve().parents[3]
22: if str(RACINE) not in sys.path:
23:     sys.path.insert(0, str(RACINE))
24: 
25: from tools.interactions import formats as F  # noqa: E402
26: from to
… [17560 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification rapide du comportement de `rendre` sur les cas limites clés.

- **bash** `{"command": "python3 - <<'PY'\nimport sys, pathlib\nsys.path.insert(0, pathlib.Path('.').resolve())\nfrom tools.interactions import formats as F\nfmt = F.formats_ids()\nprint(fmt)\ncases = {\n 'None': None,\n 'list': [],\n 'str': \"x\",\n 'bigint_titre': {\"type\":\"document\",\"titre\":10**5000,\"p … [1109 caractères tronqués]`

  ```
['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
None console-texte ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
None html ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
None json-rsn ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
None markdown ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
None xml ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
None csv ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list console-texte ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list html ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list json-rsn ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list markdown ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list xml ok=False refus={'code': 'CORPS_INVALIDE', 'message': 'un document neutre est un objet'}
list csv ok=False refus={'c
… [5037 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du test fuzz `test_fuzz_formats_rendre.py` avec générateur déterministe.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_formats_rendre.py", "content": "#!/usr/bin/env python3\n\"\"\"test_fuzz_formats_rendre.py — fuzz A282 de `formats.rendre` sur corps malformés.\n\nGénère 150 corps malformés déterministes avec `random.Ra … [11035 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_formats_rendre.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test unittest et mesure de la durée.

- **bash** `{"command": "start=$(python3 -c 'import time; print(time.perf_counter())'); python3 -m unittest -v tools.tests.interactions.test_fuzz_formats_rendre 2>&1; rc=$?; end=$(python3 -c 'import time; print(time.perf_counter())'); python3 - <<PY\nprint(f\"RC={$rc}\")\nprint(f\"TEMPS={float('$end')-float('$s … [69 caractères tronqués]`

  ```
test_controle_negatif_douze_corps_invalides (tools.tests.interactions.test_fuzz_formats_rendre.TestFuzzFormatsRendre.test_controle_negatif_douze_corps_invalides) ... ok
test_controle_positif_document_valide_rendu_relu (tools.tests.interactions.test_fuzz_formats_rendre.TestFuzzFormatsRendre.test_controle_positif_document_valide_rendu_relu) ... ok
test_fuzz_corps_malformes_sans_exception_ni_corruption (tools.tests.interactions.test_fuzz_formats_rendre.TestFuzzFormatsRendre.test_fuzz_corps_malformes_sans_exception_ni_corruption) ... FAIL
test_registre_et_corpus_deterministe (tools.tests.interactions.test_fuzz_formats_rendre.TestFuzzFormatsRendre.test_registre_et_corpus_deterministe) ... ok

======================================================================
FAIL: test_fuzz_corps_malformes_sans_exception_ni_corruption (tools.tests.interactions.test_fuzz_formats_rendre.TestFuzzFormatsRendre.test_fuzz_corps_malformes_sans_exception_ni_corruption)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_formats_rendre.py", line 193, in test_fuzz_co
… [2934 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Classification des anomalies détectées (exceptions surrogat, corruptions XML).

- **bash** `{"command": "python3 - <<'PY'\nimport sys, pathlib, collections\nsys.path.insert(0, pathlib.Path('.').resolve())\nfrom tools.interactions import formats as F\nfrom tools.tests.interactions import test_fuzz_formats_rendre as T\ncorps = T.generer_corps_malformes()\nc = collections.Counter()\nex = []\n … [950 caractères tronqués]`

  ```
Counter({'exception:UnicodeEncodeError': 84, 'illisible:xml:FORMAT_ILLISIBLE': 2})
exemples exceptions:
(12, 'console-texte', 'UnicodeEncodeError', "'utf-8' codec can't encode character '\\ud800' in position 11: surrogates not allowed", {'type': 'document', 'titre': '\ud800\udfff', 'paragraphes': ['x\ud800y'], 'liste': ['\ud800']})
(12, 'html', 'UnicodeEncodeError', "'utf-8' codec can't encode character '\\ud800' in position 11: surrogates not allowed", {'type': 'document', 'titre': '\ud800\udfff', 'paragraphes': ['x\ud800y'], 'liste': ['\ud800']})
exemple corruption XML:
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 27, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py", line 614, in rendre
    corps=corps, annotation=ann, empreinte_=empreinte(corps),
                                            ~~~~~~~~~^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py", line 49, in empreinte
    return hashlib.sha256(canon_json(valeur).encode("utf-8")).hexdigest()
                          ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
UnicodeEncodeError: 'utf-8' codec can't encode character '\ud80
… [56 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état git et de l'absence d'autres fichiers modifiés.

- **bash** `{"command": "git status --short --untracked-files=all", "description": "Check only new test file is shown"}`

  ```
?? tools/tests/interactions/test_fuzz_formats_rendre.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Corps/cas : 150 corps malformés ×6 formats = 900 appels `F.rendre`, + 12 corps invalides ×6 = 72 (tous refus nommés) + 1 document valide ×6 = 6 (relecture fidèle) = 978 cas.\nTemps : 0,161 s au total (unittest : 0,031 s), < 5 s.\nSorti … [761 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu final de la mission A282.

Corps/cas : 150 corps malformés ×6 formats = 900 appels `F.rendre`, + 12 corps invalides ×6 = 72 (tous refus nommés) + 1 document valide ×6 = 6 (relecture fidèle) = 978 cas.
Temps : 0,161 s au total (unittest : 0,031 s), < 5 s.
Sortie exacte unittest : `Ran 4 tests in 0.031s` / `FAILED (failures=1)` (3 ok, `test_fuzz_corps_malformes_sans_exception_ni_corruption` FAIL : `AssertionError: 86 anomalie(s)`).
Bugs (scénario/attendu/obtenu) : (1) chaîne à surrogate isolé `\ud800` (14 corps ×6 = 84 cas) → attendu enveloppe/refus nommé, obtenu `UnicodeEncodeError` non rattrapée dans `empreinte`/`canon_json` (`commun.py:49`, via `formats.py:614` ou `:616`) pour les 6 formats ; (2) `\x00` dans le titre XML (2 corps) → attendu surface relisible ou refus, obtenu `ok=True` puis `F.lire(surface,"xml")` en `FORMAT_ILLISIBLE` (XML mal formé, sortie silencieusement corrompue).
Fichier créé : `tools/tests/interactions/test_fuzz_formats_rendre.py` ; aucun autre fichier modifié, aucun commit.

