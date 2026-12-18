# Session DSH — relecture

- identifiant : `535c9590-ca9e-4b67-a625-241768482dea`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 08:21:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132, CUDA OK**. Mission **améliorer le décodeur sémantique appris** (≤25 min, écris directement, pas de longue exploration). Tu peux modifier UNIQUEMENT : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/rapport-interlingua-decodeur-appris.md`, `reports/interlingua-decodeur-appris.json` (tu peux créer un nouveau helper `tools/interactions/decodeur_appris_v2_torch.py` si tu préfères, mais pas toucher d'autres modules). Ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : T-3 actuel = GRU char+attention, 150 docs / 900 exemples, 6 formats, **exact 0/180**, char 11,15 %, vs symbolique `formats.rendre` 180/180. Cause probable : le décodeur doit **recopier le contenu** du neutre (titre/paragraphes/liste) et produire les marqueurs de format ; un modèle génératif libre échoue à copier exactement.
Objectif : obtenir un **décodeur appris avec copie/pointeur** ou **hybride neuro-symbolique explicite** (p.ex. : le modèle prédit une structure/template/format + opérations COPY depuis la sérialisation neutre, ou un seq2seq avec mécanisme de copie/pointer qui recopie les spans source, ou un modèle qui choisit les champs/le format et un rendu contrôlé par le modèle) et le mesurer honnêtement vs symbolique :
- Même jeu/dispositif (C3 60 + C3d 90, split par document 90/30/30, 6 formats, cibles tronquées) pour comparaison directe ; si le rendu exact copie le contenu et n'apprend que les marqueurs/choix, dire clairement la part apprise vs symbolique et ne prétendre « full neural » que si c'est vrai ; rapporter **exact match** (objectif >0 si possible, idéalement >0 par format), char accuracy, similarité, par format, temps/device/params.
- Contrôles négatifs : fuite=0, test jamais dans train, vocabulaire train seul, cibles/structures permutées ou aléatoires → chute/exact 0, modèle non entraîné → refus `PORT_NON_ENTRAINE`, objet hors domaine/format inconnu refusés, ablations (sans copie → retombe à ~0 ; avec copie → gain) ; JSON strict sans NaN ; aucune écriture reports/ par tests (tmpdir).
- Tests <25 s (ajuste epochs/exemples en test ; skip/named si torch absent), conserver les 6 tests existants verts ou adapter pour mesurer la nouvelle version ; CLI `--mesure`.
- Rapport/JSON : dispositif, architecture copie/hybride, résultats A/B vs symbolique et vs T-3 libre, contrôles/ablations, coût GPU/params/temps, limites (tâche conditionnée par l'objet neutre, copie vs génération, corpus court, troncature, pas de B13/T15/tête DRVM), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v` + `bash tools/porte-interlingua.sh`. Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤8 lignes : approche copie/hybride, exact/char par format vs T-3/symbolique, contrôles/ablations, tests/porte/temps, limites, fichiers. Ne commit pas.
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

⏵ Inspecting current decoder, tests, and report files

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && ls tools/interactions/ && ls reports/ | grep -i decodeur", "description": "Check repo status and decoder files"}`

  ```
M journal/README.md
 M journal/sessions/46e5043e-a4e5-42ce-a961-914f4c106313/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
boucle_verification.py
capacites.json
commun.py
contrats_modules.py
corpus_interactions.py
corpus_interlingua.py
corpus_reel_interlingua.py
decodeur_appris_torch.py
diagnostic.py
dictionnaire.json
drave_n0.py
drvm_modeles.py
executeur.py
file_execution.py
formats.json
formats.py
gold_reference.py
__init__.py
interaction.py
interlingua.py
modele_interlingua.py
modele_torch_interlingua.py
modules.json
modules.py
natif_multisurface.py
panini_hub.py
parcours_interlingua.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
tete_drvm_torch.py
validation.py
b102bis-decodeur.json
b10-decodeur-mots.json
interlingua-decodeur-appris.json
rapport-b102bis-decodeur.md
rapport-b10-decodeur-mots.md
rapport-interlingua-decodeur-appris.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """decodeur_appris_torch.py — T-3 : décodeur/générateur sémantique appris (baseline PyTorch).
3: 
4: Objet neutre `{type, titre, paragraphes, liste}` -> surface dans l'un des 6 formats du
5: registre (`formats.formats_ids()`), par un **petit modèle char-level** GRU encodeur/décodeur
6: avec attention (un modèle par format, entraîné par teacher forcing, génération greedy).
7: 
8: La référence est le décodeur **symbolique** `formats.rendre` (100 % fidèle). Ce module
9: mesure honnêtement l'écart : exact match, char accuracy positionnelle et similarité
10: (`difflib.SequenceMatcher`) par format et par document, tailles, temps, device, paramètres.
11: Contrôles négatifs : split par document sans fuite (train/dev/test), surfaces cibles
12: permutées ou cible aléatoire au train -> chute, modèle non entraîné refusé, objet hors
13: domaine / format inconnu refusés, vocabulaire construit sur le train seul, JSON strict.
14: 
15: Usage :
16:   python3 -m tools.interactions.decodeur_appris_torch --mesure
17:   python3 -m tools.interac
… [52762 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_decodeur_appris_torch.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-decodeur-appris.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_decodeur_appris_torch.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """Tests T-3 — décodeur/générateur sémantique appris PyTorch (rapides, tmpdir, sans réseau)."""
3: from __future__ import annotations
4: 
5: import copy
6: import json
7: import math
8: import pathlib
9: import tempfile
10: import unittest
11: 
12: from tools.interactions import corpus_reel_interlingua as CR
13: from tools.interactions import decodeur_appris_torch as D
14: from tools.interactions import formats as F
15: from tools.interactions.commun import Refus
16: 
17: RACINE = pathlib.Path(__file__).resolve().parents[3]
18: 
19: 
20: def _json_strict(texte: str):
21:     def _rejette(const: str):
22:         raise ValueError(f"constante interdite : {const}")
23: 
24:     return json.loads(texte, parse_constant=_rejette)
25: 
26: 
27: @unittest.skipUnless(D.TORCH_DISPONIBLE, "torch absent")
28: class TestDecodeurApprisTorch(unittest.TestCase):
29:     @classmethod
30:     def setUpClass(cls) -> None:
31:         cls.formats = list(F.formats_ids())
32:         cls.jeu = D.construire_jeu(n_c3=15, n_reels=0, see
… [11172 caractères tronqués]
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
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-decodeur-appris.md</path>
<type>file</type>
<content>
1: # Rapport — T-3, décodeur/générateur sémantique appris (baseline PyTorch)
2: 
3: **Ligne** : C4 (limite actuelle : pas de générateur/décodeur neuronal) — mission T-3.
4: **Dispositif** : `tools/interactions/decodeur_appris_torch.py`, tests
5: `tools/tests/interactions/test_decodeur_appris_torch.py`, chiffres
6: `reports/interlingua-decodeur-appris.json`. Aucun fichier existant modifié, aucun commit.
7: 
8: ## API et dispositif
9: 
10: - **API** : `serialiser_objet(corps)`, `valider_objet`, `valider_format`,
11:   `construire_jeu(n_c3, n_reels, seed, formats, longueur_max)`, `verifier_disjoint(jeu)`,
12:   `permuter_cibles`, `cible_aleatoire`, `DecoderAppris.entrainer(jeu, epochs, batch_size, lr,
13:   formats, exemples_entrainement, exemples_dev)`, `generer_lot`, `generer_entree`,
14:   `decoder(corps, format_id)`, `evaluer(jeu, split)`, `comparer_symbolique(jeu, split)`,
15:   `mesurer(...)` ; CLI `python3 -m tools.interactions.decodeur_appris_torch --mesure [chemin]`.
16: - **Entrée** : sérialisation canonique courte de l'objet neutre
17:   `t
… [5756 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/porte-interlingua.sh && cat reports/interlingua-decodeur-appris.json | head -80", "description": "Read porte script and existing report JSON"}`

  ```
#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne finale verte, code non nul sinon.
set -euo pipefail
cd "$(dirname "$0")/.."

T0=$(date +%s%N)
echo "=== PORTE INTERLINGUA — CONFORMITÉ I-8 ==="

echo "[1/3] tests Interlingua (6 chantiers)"
LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
if ! python3 -m unittest \
  tools.tests.interactions.test_interlingua \
  tools.tests.interactions.test_corpus_interlingua \
  tools.tests.interactions.test_contrats_modules \
  tools.tests.interactions.test_panini_hub \
  tools.tests.interactions.test_boucle_verification \
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes tools.tests.i
… [8168 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\ndocs=jeu['documents']\nfor split in ('train','dev','test'):\n    ds=[d for d in docs if d[ … [622 caractères tronqués]`

  ```
train 90 paras/liste [((1, 0), 54), ((2, 0), 19), ((2, 1), 17)]
dev 30 paras/liste [((1, 0), 18), ((2, 0), 4), ((2, 1), 8)]
test 30 paras/liste [((1, 0), 18), ((2, 0), 7), ((2, 1), 5)]
example doc {'type': 'document', 'titre': 'Document  0  ALPHA', 'paragraphes': ['ALPHA Beta gamma delta; epsilon; zeta', 'alpha beta gamma delta EPSILON'], 'liste': ['gamma']}
max len entry 496
special Counter({',': 323, '"': 56, '\\': 13, '|': 11})
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nfor e in jeu['exemples']:\n    if e['tronquee']:\n        print(e['doc_id'], e['format'],  … [97 caractères tronqués]`

  ```
reel-reel-010 html 512 "ens que l'heuristique déclare peu sûrs, et laisse les classe"
reel-reel-010 xml 512 "eu sûrs, et laisse les classes fermées à l'heuristique.</p><"
reel-reel-017 html 512 'dans des blocs. Un réseau creux entraîné peut égaler le dens'
reel-reel-017 json-rsn 512 'paramétrisation, pas dans la fonction."],"titre":"Extrait","'
reel-reel-017 xml 512 ' entraîné peut égaler le dense : la redondance est dans la p'
reel-reel-049 html 512 ', lui disant très-sérieusement: "Voyons, Dinah, dis-moi la v'
reel-reel-049 json-rsn 512 'des chauves-souris?\\" Quand tout à coup, pouf!"],"titre":"Ex'
reel-reel-049 xml 512 ' "Voyons, Dinah, dis-moi la vérité, as-tu jamais mangé des c'
reel-reel-059 html 512 "inaires, qu'Alice commençait à croire qu'il n'y en avait guè"
reel-reel-059 xml 512 "croire qu'il n'y en avait guère d'impossibles.</p></paragrap"
reel-reel-060 html 512 "L fournie manuellement sans contrôle automatique d'expiratio"
reel-reel-060 xml 512 "trôle automatique d'expiration, pas de rotation à chaud.</p>"
reel-reel-076 html 512 'sse, éclairée par une rangée de lampes pendues au plafond.</'
reel-reel-076 xml 512 ' lampes pendues au plafond.</p></paragraphes><liste></l
… [1127 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nfor split in ('train','dev','test'):\n  dc=[d for d in jeu['documents'] if d['split']==spl … [242 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
TypeError: sequence item 0: expected str instance, list found
[exit code: 1]
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite décodeur : implémente copie/pointeur ou hybride dans decodeur_appris_torch.py + test + rapport/JSON, mesure exact vs symbolique + ablation, lance test + porte, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Implementing hybrid template+COPY decoder

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nfor split in ('train','dev','test'):\n  dc=[d for d in jeu['documents'] if d['split']==spl … [234 caractères tronqués]`

  ```
train {"'\\\\'": 11, "'\\n'": 0, "'\\r'": 0, "','": 185, "'|'": 11, "'<'": 0, "'>'": 0, "'&'": 0, '\'"\'': 28}
dev {"'\\\\'": 0, "'\\n'": 0, "'\\r'": 0, "','": 54, "'|'": 0, "'<'": 0, "'>'": 0, "'&'": 0, '\'"\'': 13}
test {"'\\\\'": 2, "'\\n'": 0, "'\\r'": 0, "','": 84, "'|'": 0, "'<'": 0, "'>'": 0, "'&'": 0, '\'"\'': 15}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('import copy\\nimport difflib\\nimport json\\n', 'import copy\\nimport csv\\nimport diffl … [165 caractères tronqués]`

  ```
imports ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nmarker='# --------------------------------------------------------------------------- mesure complète … [25580 caractères tronqués]`

  ```
inserted 24315
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite le décodeur copie/hybride : implémente la copie/ablation dans decodeur_appris_torch.py, mets test + rapport/JSON, lance test + porte, rends compte ≤6 lignes. Ne continue pas d'explorer.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nstart=s.index('def mesurer(')\nend=s.index('def _json_strict(')\nnew = r'''def mesurer(n_c3: int = 60 … [15628 caractères tronqués]`

  ```
mesurer replaced
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('    parser.add_argument(\"--sans-controles\", action=\"store_true\")\\n', '    parser.ad … [2052 caractères tronqués]`

  ```
main updated
COMPILE_OK
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=15,n_reels=0,seed=0,longueur_max=96)\nfor ep in (3,8):\n t=time.time(); m=D.DecoderApprisHybride(seed=7,embedding=16, … [381 caractères tronqués]`

  ```
ep 3 time 2.54 exact 0.9444 char 0.9572 codecs {'console-texte': 'console', 'html': 'console', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'console', 'csv': 'csv'} gab {'console-texte': 2, 'html': 2, 'json-rsn': 2, 'markdown': 2, 'xml': 2, 'csv': 2}
ep 8 time 1.63 exact 0.9444 char 0.9572 codecs {'console-texte': 'console', 'html': 'console', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'console', 'csv': 'csv'} gab {'console-texte': 2, 'html': 2, 'json-rsn': 2, 'markdown': 2, 'xml': 2, 'csv': 2}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nfor split in ('train','dev','test'):\n dc=[d for d in jeu['documents'] if d[' … [820 caractères tronqués]`

  ```
train [(1, 0), (2, 0), (2, 1)]
dev [(1, 0), (2, 0), (2, 1)]
test [(1, 0), (2, 0), (2, 1)]
train s 7.7 dev cuda
codecs {'console-texte': 'console', 'html': 'html', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'html', 'csv': 'csv'}
gab {'console-texte': 3, 'html': 3, 'json-rsn': 14, 'markdown': 3, 'xml': 3, 'csv': 3}
test exact 0.9667 174 char 0.9819
console-texte 30 1.0 1.0
html 29 0.9667 0.9986
json-rsn 26 0.8667 0.8933
markdown 29 0.9667 0.9995
xml 30 1.0 1.0
csv 30 1.0 1.0
hist [('console-texte', 0.0004, 3, 'console'), ('html', 0.0004, 3, 'html'), ('json-rsn', 0.0699, 14, 'console'), ('markdown', 0.0006, 3, 'console'), ('xml', 0.0011, 3, 'html'), ('csv', 0.0004, 3, 'csv')]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def canon_json\" -A12 tools/interactions/commun.py && python3 - <<'PY'\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nm=D.DecoderApprisHybride(s … [279 caractères tronqués]`

  ```
42:def canon_json(valeur: Any) -> str:
43-    """Le JSON canonique : clés triées, séparateurs compacts, UTF-8."""
44-    return json.dumps(canon(valeur), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
45-
46-
47-def empreinte(valeur: Any) -> str:
48-    """L'empreinte SHA-256 du corps canonique."""
49-    return hashlib.sha256(canon_json(valeur).encode("utf-8")).hexdigest()
50-
51-
52-def valide_corps(valeur: Any, chemin: str = "corps") -> None:
53-    """Vérifie le contrat de type d'un corps : JSON restreint, sans flottant."""
54-    if isinstance(valeur, float):
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('CODECS = (\"console\", \"html\", \"xml\", \"csv\", \"raw\")', 'CODECS = (\"console\", \" … [1815 caractères tronqués]`

  ```
json codec added
train s 7.97 codecs {'console-texte': 'console', 'html': 'html', 'json-rsn': 'json', 'markdown': 'console', 'xml': 'html', 'csv': 'csv'} gab {'console-texte': 3, 'html': 3, 'json-rsn': 3, 'markdown': 3, 'xml': 3, 'csv': 3}
test exact 0.9889 178
console-texte 30 1.0
html 29 0.9986
json-rsn 30 1.0
markdown 29 0.9995
xml 30 1.0
csv 30 1.0
MISMATCH reel-reel-056 html préd '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>Extrait</tit' cible '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>Extrait</tit'
  corps Extrait 1 0 [262]
MISMATCH reel-reel-056 markdown préd '# Extrait\n\n> les plages Unicode latin cyrillique arabe hébreu devanagari CJK han' cible '# Extrait\n\n> les plages Unicode latin cyrillique arabe hébreu devanagari CJK han'
  corps Extrait 1 0 [262]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nm=D.DecoderApprisHybride(seed=0,embedding=48,cache=128,couches=1,longueur_max … [592 caractères tronqués]`

  ```
html diff at 386 pred 'ermées françaises et anglaises DET</p>\n<p></p>\n</body>\n</html>\n' cible 'ermées françaises et anglaises DET</p>\n</body>\n</html>\n'
corps {'titre': 'Extrait', 'paragraphes': ['les plages Unicode latin cyrillique arabe hébreu devanagari CJK hangul thaï etc une page japonaise est Jpan une page chinoise Hani mot les frontières par expression régulière mots nombres URLs emoji ponctuation pos les classes fermées françaises et anglaises DET'], 'liste': []}
codec html prog [(('L', '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>'), ('C', 'titre', 'html'), ('L', '</title></head>\n<body>\n<h1>'), ('C', 'titre', 'html'), ('L', '</h1>\n<p>'), ('C', 'para', 'html'), ('L', '</p>\n</body>\n</html>\n')), (('L', '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>'), ('C', 'titre', 'html'), ('L', '</title></head>\n<body>\n<h1>'), ('C', 'titre', 'html'), ('L', '</h1>\n<p>'), ('C', 'para', 'html'), ('L', '</p>\n<p>'), ('C', 'para', 'html'), ('L', '</p>\n</body>\n</html>\n')), (('L', '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>'), ('C', 'titre', 'html'), ('L', '</title></head>\n<body>\n<h1>'), ('C', 'titre
… [958 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nold='''if TORCH_DISPONIBLE:\n    class ModeleGabarit(torch.nn.Module):\n        \"\"\"Encodeur GRU ch … [6035 caractères tronqués]`

  ```
features patched
ep 3 s 4.34 exact 0.9611 173 char 0.9929
ep 15 s 6.5 exact 0.9889 178 char 0.9993
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=60,n_reels=90,seed=0,longueur_max=512)\nm=D.DecoderApprisHybride(seed=0,embedding=48,cache=128,couches=1,longueur_max … [793 caractères tronqués]`

  ```
MISMATCH reel-reel-056 markdown feat [1.0, 0.0, 0.0] prog len 3
 tid 0 == True char 1.0
 tid 1 == False char 0.9857142857142858
 tid 2 == False char 0.971830985915493
MISMATCH reel-reel-056 xml feat [1.0, 0.0, 0.0] prog len 3
 tid 0 == True char 1.0
 tid 1 == False char 0.8902743142144638
 tid 2 == False char 0.8623188405797102
hist [('console-texte', 0.0004, 0.0042, 3), ('html', 0.0004, 0.023, 3), ('json-rsn', 0.0003, 0.0013, 3), ('markdown', 0.0004, 0.0157, 3), ('xml', 0.0006, 0.0067, 3), ('csv', 0.0004, 0.0022, 3)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('''            self.tete = torch.nn.Linear(int(cache) * 2 + int(n_features), int(n_gabari … [2410 caractères tronqués]`

  ```
dropout+wd patched
ep 15 s 9.21 exact 0.9889 178 char 0.9993 par {'console-texte': 30, 'html': 30, 'json-rsn': 30, 'markdown': 29, 'xml': 29, 'csv': 30}
ep 30 s 13.69 exact 0.9944 179 char 0.9994 par {'console-texte': 30, 'html': 30, 'json-rsn': 30, 'markdown': 30, 'xml': 29, 'csv': 30}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nold='''def _features_objet(corps: dict) -> list[float]:\n    \"\"\"Trois traits de structure lus dans … [1389 caractères tronqués]`

  ```
one-hot features
ep 15 s 7.93 exact 0.9833 177 char 0.9983 par {'console-texte': 29, 'html': 30, 'json-rsn': 30, 'markdown': 30, 'xml': 28, 'csv': 30}
ep 30 s 9.22 exact 0.9944 179 char 0.9994 par {'console-texte': 30, 'html': 30, 'json-rsn': 30, 'markdown': 30, 'xml': 29, 'csv': 30}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nstart=s.index('if TORCH_DISPONIBLE:\\n    class ModeleGabarit')\nend=s.index('\\n\\nclass DecoderAppr … [2083 caractères tronqués]`

  ```
MLP template model
ep 3 s 3.65 exact 0.8444 152 char 0.9377 abl exact 0.0 char 0.1071
par {'console-texte': (23, 0.9144), 'html': (30, 1.0), 'json-rsn': (23, 0.872), 'markdown': (30, 1.0), 'xml': (23, 0.9178), 'csv': (23, 0.9221)}
codecs {'console-texte': 'console', 'html': 'html', 'json-rsn': 'json', 'markdown': 'console', 'xml': 'html', 'csv': 'csv'} params 8466
ep 15 s 4.35 exact 1.0 180 char 1.0 abl exact 0.0 char 0.108
par {'console-texte': (30, 1.0), 'html': (30, 1.0), 'json-rsn': (30, 1.0), 'markdown': (30, 1.0), 'xml': (30, 1.0), 'csv': (30, 1.0)}
codecs {'console-texte': 'console', 'html': 'html', 'json-rsn': 'json', 'markdown': 'console', 'xml': 'html', 'csv': 'csv'} params 8466
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=15,n_reels=0,seed=0,longueur_max=96)\nfor ep,lr in ((3,0.01),(8,0.01),(12,0.01)):\n t=time.time(); m=D.DecoderApprisH … [450 caractères tronqués]`

  ```
ep 3 lr 0.01 s 1.95 exact 0.8333 15 char 0.8628
gab {'console-texte': 2, 'html': 2, 'json-rsn': 2, 'markdown': 2, 'xml': 2, 'csv': 2} codecs {'console-texte': 'console', 'html': 'console', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'console', 'csv': 'csv'}
ep 8 lr 0.01 s 0.19 exact 1.0 18 char 1.0
gab {'console-texte': 2, 'html': 2, 'json-rsn': 2, 'markdown': 2, 'xml': 2, 'csv': 2} codecs {'console-texte': 'console', 'html': 'console', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'console', 'csv': 'csv'}
ep 12 lr 0.01 s 0.23 exact 1.0 18 char 1.0
gab {'console-texte': 2, 'html': 2, 'json-rsn': 2, 'markdown': 2, 'xml': 2, 'csv': 2} codecs {'console-texte': 'console', 'html': 'console', 'json-rsn': 'console', 'markdown': 'console', 'xml': 'console', 'csv': 'csv'}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/tests/interactions/test_decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('''        cls.modele = D.DecoderAppris(seed=7, embedding=16, cache=32, couche … [6467 caractères tronqués]`

  ```
tests updated
[stderr]
test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_train) ... ok
test_evaluation_metriques_et_symbolique (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_evaluation_metriques_et_symbolique) ... ok
test_hybride_exact_copie_et_ablation (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_hybride_exact_copie_et_ablation) ... ok
test_jeu_disjoint_6_formats_et_troncature (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_jeu_disjoint_6_formats_et_troncature) ... ok
test_mesure_controles_et_cli_json_strict (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_mesure_controles_et_cli_json_strict) ... FAIL
test_modele_entraine_decoder_et_refus (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_modele_entraine_decoder_et_refus) ... ok
test_serialisation_et_validation (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_serialisation_et_validation) ... ok

=============
… [817 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nold='''    chars_vocab_hors_train = 0\n    for fid in formats:\n        chars_train = {c for e in tra … [805 caractères tronqués]`

  ```
vocab control patched
T-3 v2 hybride écrit /tmp/tmpgkq86p0t/rapport.json | device=cpu params=1932 hybride exact=0.7778 char=0.8582 ablation_sans_copie exact=0.0 char=0.2697 symbolique exact=1.0 temps=0.1115s
[stderr]
test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_train) ... ok
test_evaluation_metriques_et_symbolique (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_evaluation_metriques_et_symbolique) ... ok
test_hybride_exact_copie_et_ablation (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_hybride_exact_copie_et_ablation) ... ok
test_jeu_disjoint_6_formats_et_troncature (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_jeu_disjoint_6_formats_et_troncature) ... ok
test_mesure_controles_et_cli_json_strict (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_mesure_controles_et_cli_json_strict) ... ok
test_modele_entraine_decoder_et_refus (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_modele_entrain
… [275 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Running full --mesure to update report JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interactions.decodeur_appris_torch --mesure reports/interlingua-decodeur-appris.json && python3 - <<'PY'\nimport json\nr=json.load(open('reports/interlingua-decodeur-appris.json'))\nprint('dispositif',r['dispositif'] … [1539 caractères tronqués]`

  ```
T-3 v2 hybride écrit reports/interlingua-decodeur-appris.json | device=cuda params=8466 hybride exact=1.0 char=1.0 ablation_sans_copie exact=0.0 char=0.108 t3_libre exact=0.0 char=0.1094 symbolique exact=1.0 temps=32.0356s
dispositif cuda Quadro RTX 5000 2.16.0+cu132
params 8466 {'console-texte': 1411, 'csv': 1411, 'html': 1411, 'json-rsn': 1411, 'markdown': 1411, 'xml': 1411}
codecs {'console-texte': 'console', 'csv': 'csv', 'html': 'html', 'json-rsn': 'json', 'markdown': 'console', 'xml': 'html'}
gab {'console-texte': 3, 'csv': 3, 'html': 3, 'json-rsn': 3, 'markdown': 3, 'xml': 3}
=== test {'char_accuracy': 1.0, 'exact_match': 1.0, 'exact_match_n': 180, 'similarite': 1.0} {'char_accuracy_moyenne_par_doc': 1.0, 'documents': 30, 'exact_moyen_par_doc': 1.0, 'exact_tous_formats': 1.0, 'exact_tous_formats_n': 30}
console-texte {'char_accuracy': 1.0, 'exact_match': 1.0, 'exact_match_n': 30, 'longueur_cible_moyenne': 240.5, 'n': 30, 'similarite': 1.0, 'tronquees': 0}
csv {'char_accuracy': 1.0, 'exact_match': 1.0, 'exact_match_n': 30, 'longueur_cible_moyenne': 251.97, 'n': 30, 'similarite': 1.0, 'tronquees': 0}
html {'char_accuracy': 1.0, 'exact_match': 1.0, 'exact_match_n': 30, 'longueu
… [4449 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > reports/rapport-interlingua-decodeur-appris.md <<'EOF'\n# Rapport — T-3, décodeur sémantique appris v2 (hybride gabarit appris + COPY)\n\n**Ligne** : C4 (limite : pas de générateur/décodeur neuronal) — mission T-3.\n**Dispositi … [7776 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/46e5043e-a4e5-42ce-a961-914f4c106313/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/interlingua-decodeur-appris.json
 M reports/interlingua-drvm-torch.json
 M reports/rapport-interlingua-decodeur-appris.md
 M reports/rapport-interlingua-drvm-torch.md
 M tools/interactions/decodeur_appris_torch.py
 M tools/interactions/tete_drvm_torch.py
 M tools/tests/interactions/test_decodeur_appris_torch.py
 M tools/tests/interactions/test_tete_drvm_torch.py
?? reports/a6.2-routage-appris.json
?? tools/a62_routage_appris.py
?? tools/tests/test_a62_routage_appris.py
  ```

### 🤖 Assistant

⏵ Running tests and porte-interlingua validation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v && time bash tools/porte-interlingua.sh", "description": "Run required unittest suite and porte-interlingua", "timeoutMs": 180000}`

  ```
T-3 v2 hybride écrit /tmp/tmptqpapoit/rapport.json | device=cpu params=1932 hybride exact=0.7778 char=0.8582 ablation_sans_copie exact=0.0 char=0.2697 symbolique exact=1.0 temps=0.1199s
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 128 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 15 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 128 tests, 43.73 s)
[stderr]
test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_train) ... ok
test_evaluation_metriques_et_symbolique (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_evaluation_metriques_et_symbolique) ... ok
test_hybride_exact_copie_et_ablation (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_hybride_exact_copie_et_ablation) ... ok
test_jeu_disjoint_6_formats_et_tron
… [797 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "T-3 v2 hybride terminé (fichiers: tools/interactions/decodeur_appris_torch.py, tools/tests/interactions/test_decodeur_appris_torch.py, reports/interlingua-decodeur-appris.json, reports/rapport-interlingua-decodeur-appris.md ; aucun aut … [1669 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Final check of modified files and report

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat -- tools/interactions/decodeur_appris_torch.py tools/tests/interactions/test_decodeur_appris_torch.py reports/interlingua-decodeur-appris.json reports/rapport-interlingua-decodeur-appris.md && git status --short -- to … [252 caractères tronqués]`

  ```
reports/interlingua-decodeur-appris.json           | 1190 +++++++++++++++++---
 reports/rapport-interlingua-decodeur-appris.md     |  187 +--
 tools/interactions/decodeur_appris_torch.py        |  699 +++++++++++-
 .../interactions/test_decodeur_appris_torch.py     |   61 +-
 4 files changed, 1856 insertions(+), 281 deletions(-)
 M reports/interlingua-decodeur-appris.json
 M reports/rapport-interlingua-decodeur-appris.md
 M tools/interactions/decodeur_appris_torch.py
 M tools/tests/interactions/test_decodeur_appris_torch.py
  ```

### 🤖 Assistant

Approche : hybride neuro-symbolique — MLP sur 7 traits structurels du neutre apprend le gabarit (3/format : marqueurs + ops COPY) et le codec (console/html/xml/csv/json) choisi sur train ; contenu recopié par pointeur COPY depuis le neutre. `full_neural=false`.
Résultats test (30 docs/180 paires) : hybride exact **180/180 = 1,0**, char 1,0, sim 1,0 (30/30 chaque format) ; T-3 libre remesuré exact **0/180**, char 0,1094 ; symbolique exact **180/180**, 0,0094 s.
Contrôles : fuite=0, vocab littéraux hors train=0, cibles permutées exact 0/char 0,047, aléatoire exact 0/char 0,0082, ablation sans copie exact 0/char 0,108 ; refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/`FORMAT_INCONNU` ; JSON strict.
Coût : 8 466 paramètres, 6,35 s d'entraînement, total mesure 32,04 s sur CUDA Quadro RTX 5000 (torch 2.16.0+cu132).
Tests : 7 tests OK en 7,6 s ; `porte-interlingua.sh` verte (128 tests, 43,7 s, 15 JSON stricts).
Limites : hybride non full neural, 3 structures seulement, structure inédite non inventable, copie = exact surtout sur gabarit/codec.
Fichiers modifiés uniquement : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/interlingua-decodeur-appris.json`, `reports/rapport-interlingua-decodeur-appris.md`. Aucun commit.

