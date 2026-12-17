# Session DSH — relecture

- identifiant : `4928f2bf-6f51-41ee-b8c1-ba56b9ca5453`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:49:04
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3c — enrichir corpus/gold Interlingua**, ≤15 min, écris directement. Tu peux modifier UNIQUEMENT : `tools/interactions/corpus_interlingua.py`, `tools/tests/interactions/test_corpus_interlingua.py`, `reports/rapport-interlingua-corpus.md`, `reports/interlingua-corpus.json`. Ne touche AUCUN autre fichier ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1. Lis d'abord ton fichier actuel (ou ses signatures/docstrings via `grep -n` + `sed` ciblé) et son test ; conserve les fonctions/cles existantes et fais passer les tests existants.
Ajoute / améliore :
1. `exemples_actions_stratifies()` (ou nom voisin) : depuis `corpus_actions()` (12 actions × 3 surfaces), construire des exemples **train/dev/test disjoints stratifiés par action** (toutes les actions apparaissent dans train ET test ; variantes de surface/format/params ; aucun exemple partagé), avec labels `action`/`capacite`/`params` ; contrôle fuite=0, négatifs (action inconnue, params invalides), tailles.
2. Ambiguïté/bruit réalistes contrôlés : variantes bruitées supplémentaires (casse/espaces/ponctuation/synonymes de surface ou de libellé) pour le corpus sémantique et/ou actions, avec gold conservé et contrôle négatif ; ne pas casser les chiffres existants (ajoute des champs/sections).
3. Traces d'interaction enrichies : `traces_interaction(n=60)` doit fonctionner et couvrir les actes (demande, clarification, confirmation, exécution, refus, annulation) de façon équilibrée si possible ; événements rejouables, rejeu identique/altéré ; ajoute `n_traces=60` dans `mesurer` par défaut ou une option sans casser les appelants C4 (`n_traces` arg).
4. `mesurer(...)` : ajoute sections `actions_stratifiees`, `ambiguite`, `traces` enrichies ; JSON strict sans NaN ; contrôles négatifs (chutes) ; temps ; limites (corpus synthétique, T15/B13 absents, gold mécanique).
5. Tests <15 s : exemples stratifiés toutes actions train/test, fuite=0, déterminisme, rejouabilité, contrôles négatifs, JSON strict ; conserve les 7 tests existants verts.
Rapport/JSON : mets à jour avec les nouveaux chiffres, contrôles, limites, ce qui pourrait être faux. Lance `python3 -m unittest tools.tests.interactions.test_corpus_interlingua -v` + `bash tools/porte-interlingua.sh` (sera peut-être 65 tests ; les autres modules ne doivent pas casser). Vérifie qu'aucun autre rapport suivi n'est modifié (`git status --short`). Compte rendu ≤7 lignes : ajouts, chiffres, tests/porte/temps, limites, fichiers. Ne commit pas.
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

⏵ Inspection des fichiers cibles et de l'état du dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls -la tools/interactions/corpus_interlingua.py tools/tests/interactions/test_corpus_interlingua.py reports/rapport-interlingua-corpus.md reports/interlingua-corpus.json tools/porte- … [77 caractères tronqués]`

  ```
s/v7
-rw-r--r--. 1 stephane stephane  7518 17 déc 16:58 reports/interlingua-corpus.json
-rw-------. 1 stephane stephane  3626 17 déc 16:59 reports/rapport-interlingua-corpus.md
-rw-------. 1 stephane stephane 22460 17 déc 16:58 tools/interactions/corpus_interlingua.py
-rwx--x--x. 1 stephane stephane  6917 17 déc 17:33 tools/porte-interlingua.sh
-rw-------. 1 stephane stephane  4583 17 déc 16:59 tools/tests/interactions/test_corpus_interlingua.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/interactions/corpus_interlingua.py tools/tests/interactions/test_corpus_interlingua.py reports/rapport-interlingua-corpus.md reports/interlingua-corpus.json && grep -n '^def \\|^class \\|^    def ' tools/interactions/corp … [130 caractères tronqués]`

  ```
493 tools/interactions/corpus_interlingua.py
  108 tools/tests/interactions/test_corpus_interlingua.py
   60 reports/rapport-interlingua-corpus.md
  358 reports/interlingua-corpus.json
 1019 total
tools/interactions/corpus_interlingua.py:52:def _bruiter_texte(texte: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:75:def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
tools/interactions/corpus_interlingua.py:84:def _folds_par_seed(docs: list[dict], seed: int) -> dict[int, int]:
tools/interactions/corpus_interlingua.py:99:def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
tools/interactions/corpus_interlingua.py:144:def _evaluer_seed(n: int, seed: int) -> dict:
tools/interactions/corpus_interlingua.py:219:def corpus_actions() -> dict:
tools/interactions/corpus_interlingua.py:308:def _surface_action(actions: list[dict], i: int, fid: str) -> str:
tools/interactions/corpus_interlingua.py:312:def _construire_trace(i: int, actions: list[dict]) -> dict:
tools/interactions/corpus_interlingua.py:357:def traces_interaction(n: int = 30) -> dict:
tools/interactions/corpus_interlingua.py:397:def mesurer(seeds: tuple[int, ...] = SEEDS_DEFAUT, n: int = 60
… [1107 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/porte-interlingua.sh", "description": "Read the interlingua gate script"}`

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
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes >"$LOG" 2>&1;
… [5648 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-corpus.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces).
3: 
4: Trois corpus synthétiques déterministes construits par le code, sans réseau ni dépendance :
5: 
6: 1. `corpus_semantique(n=60, seed=0)` : documents neutres à 3 classes lexicales, rendus
7:    dans les 6 formats (`formats.rendre`), variantes bruitées contrôlées (casse, espaces,
8:    ponctuation, seed), labels `{type, classe}`, 5 folds disjoints par document.
9: 2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples
10:    `{capacite, action, surface, format, params, neutre}`, split déterministe par action
11:    (8/2/2), contrôles négatifs (action inconnue, paramètres invalides, surface corrompue).
12:    Gold minimal : `{capacite, params}` ; **T15/B13 absents** (limite déclarée).
13: 3. `traces_interaction(n=30)` : traces déterministes via `interaction.Session`
14:    (demande → clarification/confirmation → exécution/refus/annulation) ; événements
15:    rejouables par `interaction.rejouer`, reje
… [23689 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces)."""
3: from __future__ import annotations
4: 
5: import json
6: import pathlib
7: import sys
8: import unittest
9: 
10: RACINE = pathlib.Path(__file__).resolve().parents[3]
11: if str(RACINE) not in sys.path:
12:     sys.path.insert(0, str(RACINE))
13: 
14: from tools.interactions import corpus_interlingua as CI  # noqa: E402
15: from tools.interactions import formats as F  # noqa: E402
16: 
17: 
18: class TestCorpusInterlingua(unittest.TestCase):
19:     @classmethod
20:     def setUpClass(cls):
21:         cls.mesure = CI.mesurer(seeds=(0, 1, 2))
22: 
23:     def test_determinisme_deux_appels(self):
24:         a = CI.corpus_semantique(30, seed=1)
25:         b = CI.corpus_semantique(30, seed=1)
26:         self.assertEqual(a, b)
27:         self.assertNotEqual(a["documents"][0]["corps"],
28:                             CI.corpus_semantique(30, seed=2)["documents"][0]["corps"])
29:         ca1, ca2 = CI.corpus_actions(), C
… [3996 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md</path>
<type>file</type>
<content>
1: # Rapport — C3b : corpus/gold interlingua
2: 
3: **Ligne** : C3b · **Module** : `tools/interactions/corpus_interlingua.py` · **Mesure** :
4: `reports/interlingua-corpus.json` · **Tests** : `tools/tests/interactions/test_corpus_interlingua.py`
5: 
6: ## Dispositif
7: 
8: Corpus **synthétiques construits par le code**, sans réseau ni dépendance :
9: 
10: 1. **Sémantique** — 60 documents neutres à 3 classes lexicales (20 chacune), rendus dans
11:    les **6 formats** (`formats.rendre` : console-texte, html, json-rsn, markdown, xml, csv),
12:    variantes **bruitées** de façon contrôlée (casse, espaces doubles, ponctuation, seed),
13:    labels `{type: document, classe}`, **5 folds disjoints par document** (attribution seedée,
14:    équilibrée par classe), **3 seeds** (0, 1, 2) → 1080 surfaces.
15:    Sonde : Naïve Bayes déterministe (`sondes.sonde`) sur features du texte de surface, découpage
16:    par document (train/test jamais le même doc).
17: 2. **Actions** — 12 actions canoniques (`actions._actions_mesure`) × 3 surfaces
18:    (`actions._surfaces` :
… [2705 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-corpus.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.interlingua_corpus",
3:  "version": 1,
4:  "seeds": [
5:   0,
6:   1,
7:   2
8:  ],
9:  "semantique": {
10:   "seeds": [
11:    0,
12:    1,
13:    2
14:   ],
15:   "n_docs": 60,
16:   "n_surfaces_par_seed": 360,
17:   "n_surfaces_total": 1080,
18:   "folds": 5,
19:   "fuite": 0,
20:   "classe_moyenne": 1.0,
21:   "classe_min": 1.0,
22:   "etiquettes_permutees_moyenne": 0.0,
23:   "corpus_permute_moyenne": 0.1926,
24:   "unigramme_moyenne": 0.3333,
25:   "chute_etiquettes_permutees": 1.0,
26:   "chute_corpus_permute": 0.8074,
27:   "chute_unigramme": 0.6667,
28:   "controles": {
29:    "fuite_zero": true,
30:    "folds_disjoints": true,
31:    "classe_reussit": true,
32:    "etiquettes_permutees_chutent": true,
33:    "corpus_permute_chute": true,
34:    "unigramme_chute": true
35:   },
36:   "par_seed": [
37:    {
38:     "seed": 0,
39:     "n_docs": 60,
40:     "n_surfaces": 360,
41:     "folds": 5,
42:     "fuite": 0,
43:     "par_fold": [
44:      {
45:       "fold": 0,
46:       "n_train": 288,
47:       "n_test": 72,
48:    
… [8160 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"corpus_interlingua\" --include='*.py' --include='*.sh' tools | head -40 && echo '---' && grep -n '^def \\|^FORMATS_ACTION\\|^    def ' tools/interactions/actions.py | head -60 && echo '---' && grep -n '^class \\|^def \\|^  … [126 caractères tronqués]`

  ```
tools/tests/interactions/test_corpus_interlingua.py:2:"""test_corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces)."""
tools/tests/interactions/test_corpus_interlingua.py:14:from tools.interactions import corpus_interlingua as CI  # noqa: E402
tools/tests/interactions/test_modele_interlingua.py:8:from tools.interactions import corpus_interlingua as C
tools/tests/interactions/test_interlingua_proprietes.py:4:modele_interlingua (et corpus_interlingua comme fournisseur de cas).
tools/tests/interactions/test_interlingua_proprietes.py:19:from tools.interactions import corpus_interlingua as CI
tools/interactions/corpus_interlingua.py:2:"""corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces).
tools/interactions/corpus_interlingua.py:19:  python3 -m tools.interactions.corpus_interlingua --mesure reports/interlingua-corpus.json
tools/interactions/contrats_modules.py:24:from tools.interactions import corpus_interlingua as CI  # noqa: E402
tools/interactions/parcours_interlingua.py:26:from tools.interactions import corpus_interlingua as C  # noqa: E402
tools/interactions/modele_interlingua.py:39:from tools.interactions import corpu
… [2314 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/interactions/actions.py && echo '=== surfaces ===' && grep -n '_surfaces' tools/interactions/actions.py", "description": "Read beginning of actions module"}`

  ```
#!/usr/bin/env python3
"""actions.py — I02 : `RSN-action`, registre de capacités et codecs d'action.

Une action est une **opération typée** : un corps `{domaine, nature, verbe, cible, parametres}`
(sans flottant), plus l'enveloppe de sa **capacité** (préconditions, effets, permissions,
confirmation, idempotence, annulation, statut, trace). Trois surfaces pilotes : commande
console, requête HTTP, événement UI. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.2 et la
fiche [`I02-actions.md`](../../docs/pilotage/backlog/I02-actions.md).

Usage :
  python3 -m tools.interactions.actions --porte
  python3 -m tools.interactions.actions --mesure reports/i02-actions.json
  python3 -m tools.interactions.actions --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import shlex
import sys
import unicodedata
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, vali
… [4066 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_corpus_interlingua -v 2>&1 | tail -25", "description": "Run existing corpus tests for baseline"}`

  ```
test_actions_12x3_et_negatifs (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_actions_12x3_et_negatifs) ... ok
test_controles_negatifs_chutent (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_controles_negatifs_chutent) ... ok
test_determinisme_deux_appels (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_determinisme_deux_appels) ... ok
test_folds_disjoints_fuite_zero (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_folds_disjoints_fuite_zero) ... ok
test_mesure_json_strict_et_tailles (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_mesure_json_strict_et_tailles) ... ok
test_surfaces_6_formats_et_labels (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_surfaces_6_formats_et_labels) ... ok
test_traces_rejouables_et_alterees (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_traces_rejouables_et_alterees) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.823s

OK
[stderr]

real	0m0,937s
user	0m0,921s
sys	0m0,018s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"CI\\.\\|C\\.\" tools/interactions/contrats_modules.py tools/interactions/parcours_interlingua.py tools/interactions/modele_interlingua.py tools/tests/interactions/test_modele_interlingua.py tools/tests/interactions/test_in … [186 caractères tronqués]`

  ```
tools/interactions/contrats_modules.py:384:    docs = CI.corpus_semantique(15, seed=0)["documents"]
tools/interactions/contrats_modules.py:445:    traces = CI.traces_interaction(5)
tools/interactions/parcours_interlingua.py:83:    cs = C.corpus_semantique(15, seed=0)
tools/interactions/parcours_interlingua.py:85:    ca = C.corpus_actions()
tools/interactions/parcours_interlingua.py:86:    ti = C.traces_interaction(5)
tools/interactions/modele_interlingua.py:47:CLASSES = tuple(sorted(C.CLASSES))
tools/interactions/modele_interlingua.py:52:FAMILLES = tuple(C.FAMILLES)
tools/interactions/modele_interlingua.py:366:    cs = C.corpus_semantique(n, seed)
tools/interactions/modele_interlingua.py:521:    cs = C.corpus_semantique(n, seed)
tools/interactions/modele_interlingua.py:566:    ca = C.corpus_actions()
tools/interactions/modele_interlingua.py:632:    ti = C.traces_interaction(n_traces)
tools/tests/interactions/test_modele_interlingua.py:19:        cls.cs = C.corpus_semantique(60, 0)
tools/tests/interactions/test_modele_interlingua.py:84:        ca = C.corpus_actions()
tools/tests/interactions/test_modele_interlingua.py:107:        ti = C.traces_interaction(30)
tools/tests/interaction
… [643 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '330,375p' tools/interactions/actions.py && echo '=== interp ===' && sed -n '254,305p' tools/interactions/actions.py && echo '=== interaction evenement ===' && sed -n '88,200p' tools/interactions/interaction.py", "description" … [69 caractères tronqués]`

  ```
trace=[{"etape": "detecte", "candidats": len(candidats)}])


# --------------------------------------------------------------------------- mesure et porte

def _actions_mesure() -> list[dict]:
    """12 actions déterministes : 4 morpion, 4 maths, 4 traduction."""
    return [
        {"domaine": "morpion", "verbe": "jouer", "cible": "case:0", "parametres": {}},
        {"domaine": "morpion", "verbe": "jouer", "cible": "case:4", "parametres": {}},
        {"domaine": "morpion", "verbe": "placer", "cible": "case:8", "parametres": {}},
        {"domaine": "morpion", "verbe": "play", "cible": "case:2", "parametres": {}},
        {"domaine": "maths", "verbe": "calculer", "cible": "formule:1/3+1/6", "parametres": {}},
        {"domaine": "maths", "verbe": "calculer", "cible": "formule:2^3", "parametres": {}},
        {"domaine": "maths", "verbe": "evaluer", "cible": "formule:2^2+3*2", "parametres": {}},
        {"domaine": "maths", "verbe": "compute", "cible": "formule:\\sqrt{144}", "parametres": {}},
        {"domaine": "traduction", "verbe": "traduire", "cible": "texte",
         "parametres": {"de": "fr", "vers": "en", "texte": "Le chat dort."}},
        {"domaine": "traduction", "ver
… [10577 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import actions as A\nacts=A._actions_mesure()\nfor i,a in enumerate(acts):\n    print(i, a['domaine'], a['verbe'], a['cible'], a['parametres'])\n    print('   ', A._surfaces(a))\nPY", "descri … [43 caractères tronqués]`

  ```
0 morpion jouer case:0 {}
    {'commande-console': 'jouer case:0', 'requete-http': '{"cible": "case:0", "domaine": "morpion", "parametres": {}, "verbe": "jouer"}', 'evenement-ui': '{"cible": "case:0", "domaine": "morpion", "evenement": "action", "parametres": {}, "verbe": "jouer"}'}
1 morpion jouer case:4 {}
    {'commande-console': 'jouer case:4', 'requete-http': '{"cible": "case:4", "domaine": "morpion", "parametres": {}, "verbe": "jouer"}', 'evenement-ui': '{"cible": "case:4", "domaine": "morpion", "evenement": "action", "parametres": {}, "verbe": "jouer"}'}
2 morpion placer case:8 {}
    {'commande-console': 'placer case:8', 'requete-http': '{"cible": "case:8", "domaine": "morpion", "parametres": {}, "verbe": "placer"}', 'evenement-ui': '{"cible": "case:8", "domaine": "morpion", "evenement": "action", "parametres": {}, "verbe": "placer"}'}
3 morpion play case:2 {}
    {'commande-console': 'play case:2', 'requete-http': '{"cible": "case:2", "domaine": "morpion", "parametres": {}, "verbe": "play"}', 'evenement-ui': '{"cible": "case:2", "domaine": "morpion", "evenement": "action", "parametres": {}, "verbe": "play"}'}
4 maths calculer formule:1/3+1/6 {}
    {'commande-console': 'ca
… [3300 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '168,255p' tools/interactions/actions.py && sed -n '230,330p' tools/interactions/interaction.py", "description": "Inspect action codecs and interaction handlers"}`

  ```
def identifiant(corps: dict) -> str:
    """L'id stable d'une action : sha256 du corps canonique (assert idempotent)."""
    return empreinte(corps)


# --------------------------------------------------------------------------- codecs de surface

def _codec_console(surface: str) -> tuple[str, str, dict, str | None]:
    try:
        try:
            jetons = shlex.split(surface)
        except ValueError as exc:
            raise Refus("FORMAT_ILLISIBLE", f"surface console illisible : {exc}") from exc
    except ValueError as exc:
        raise Refus("FORMAT_ILLISIBLE", f"commande console illisible : {exc}") from exc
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
    
… [8383 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"FAMILLES\\|famille\" tools/interactions/modele_interlingua.py tools/interactions/parcours_interlingua.py tools/tests/interactions/test_modele_interlingua.py tools/tests/interactions/test_interlingua_proprietes.py | head -6 … [117 caractères tronqués]`

  ```
tools/interactions/modele_interlingua.py:52:FAMILLES = tuple(C.FAMILLES)
tools/interactions/modele_interlingua.py:189:    "gold_labels", "target", "targets", "cible", "cibles", "famille", "familles",
tools/interactions/modele_interlingua.py:337:        self.classes = list(FAMILLES)
tools/interactions/modele_interlingua.py:638:    y_tr = [t["famille"] for t in train]
tools/interactions/modele_interlingua.py:640:    y_te = [t["famille"] for t in test]
tools/interactions/parcours_interlingua.py:175:        [t["famille"] for t in tr])
tools/tests/interactions/test_modele_interlingua.py:112:            [t["famille"] for t in tr])
tools/tests/interactions/test_modele_interlingua.py:115:        self.assertIn(r["acte"], M.FAMILLES)
    def _demande(self, evt: dict, trace: list[dict]) -> dict:
        courant = self._etats[self._courant]
        if "candidats" in evt:
            bruts = evt["candidats"]
            if not isinstance(bruts, list) or not bruts:
                raise Refus("CANDIDAT_INVALIDE", "candidats doit être une liste non vide")
            actions_res = []
            for b in bruts:
                if not isinstance(b, dict) or not b.get("ok", False):
                
… [3871 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '60,140p' tools/tests/interactions/test_modele_interlingua.py && sed -n '360,520p' tools/tests/interactions/test_interlingua_proprietes.py | grep -n \"corpus_actions\\|exemples\\|surface\" | head -30", "description": "Inspect  … [29 caractères tronqués]`

  ```
for surface, fid in (("<document><titre>incomplet", "xml"),
                             ("bonjour le monde ceci est inconnu", "console-texte")):
            with self.assertRaises(Refus) as ctx:
                e.encode(surface, fid)
            self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
        strict = M.EncodeurSemantique(seed=0, seuil_abstention=0.999999).fit(self.f_tr, self.y_tr)
        with self.assertRaises(Refus) as ctx:
            strict.predire_features(self.f_tr[0])
        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")

    def test_decodeur_fidelite_determinisme(self) -> None:
        obj = I.creer_objet("document", self.doc["corps"])
        for fid in self.formats:
            r1 = M.projeter(obj, fid)
            r2 = M.decoder(obj, fid)
            self.assertTrue(r1["ok"] and r1["surface"] == r2["surface"])
            relu = F.lire(r1["surface"], fid, langue="fr")
            self.assertTrue(relu["ok"])
            self.assertEqual(relu["corps"], obj["corps"])
            self.assertTrue(I.equivalents(obj, I.creer_objet("document", relu["corps"])))
        with self.assertRaises(Refus):
            M.projeter({"schema": "invalide"}, "markdown")
… [3450 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def features_evenement\" -A 18 tools/interactions/modele_interlingua.py && sed -n '560,650p' tools/interactions/modele_interlingua.py && sed -n '630,700p' tools/interactions/modele_interlingua.py", "description": "Inspect f … [44 caractères tronqués]`

  ```
325:def features_evenement(evenement: dict) -> dict[str, int]:
326-    """Features neutres du premier événement (surface ou candidats), sans type/label."""
327-    if "surface" in evenement:
328-        return features_texte(evenement["surface"])
329-    if "candidats" in evenement:
330-        return _features_sans_metadonnees(evenement["candidats"])
331-    return _features_sans_metadonnees(evenement)
332-
333-
334-class PolitiqueInteraction:
335-    def __init__(self, seed: int = 0, seuil_abstention: float = SEUIL_ABSTENTION,
336-                 couverture_min: float = COUVERTURE_POLITIQUE_MIN) -> None:
337-        self.classes = list(FAMILLES)
338-        self.seuil_abstention = float(seuil_abstention)
339-        self.couverture_min = float(couverture_min)
340-        self.modele = ModeleLineaire(len(self.classes), seed=seed)
341-
342-    def fit(self, features: list[dict[str, int]], labels: list[str]) -> "PolitiqueInteraction":
343-        self.classes = sorted(set(labels))
        r = A.interpreter(e["surface"], e["format"])
        out.append(r["capacite"] if r["ok"] else "__refus__")
    return out


def evaluer_interpreteur(seeds: tuple[int, ...] = (0, 1)) -> dict:
    c
… [7212 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as CI\nti=CI.traces_interaction(30)\nfrom collections import Counter\nprint(Counter(t['famille'] for t in ti['traces']))\nfor i in (0,1,2,3,4,20,21):\n    t=ti['trac … [107 caractères tronqués]`

  ```
Counter({'execution': 6, 'confirmation': 6, 'clarification': 6, 'refus': 6, 'annulation': 6})
0 execution [{'type': 'demande', 'surface': 'jouer case:0', 'format': 'commande-console'}]
1 confirmation [{'type': 'demande', 'surface': '{"cible": "texte", "domaine": "traduction", "parametres": {"de": "fr", "texte": "Le chat dort.", "vers": "en"}, "verbe": "traduire"}', 'format': 'requete-http'}, {'type': 'confirmation', 'confirme': True}]
2 clarification [{'type': 'demande', 'candidats': [{'schema': 'drave.action', 'version': 1, 'operation': 'interpreter', 'ok': True, 'format': 'commande-console', 'surface': 'jouer case:0', 'corps': {'domaine': 'morpion', 'nature': 'action', 'verbe': 'jouer', 'cible': 'case:0', 'parametres': {}}, 'annotation': {'format': 'commande-console', 'source': 'codec-action', 'confiance': 1.0, 'langue': 'und', 'surface_sha256': '8256beaf393d8e83d0b0224f047b76ce81b1b1b92e3120d9288b6cca8b2d4802'}, 'empreinte': 'c68c8a442af002ef4fb5d7d379418567dde2e4260c79cfe26224b11a79106e6d', 'candidats': [], 'refus': None, 'trace': [{'etape': 'codec', 'format': 'commande-console'}, {'etape': 'capacite', 'id': 'morpion.jouer'}], 'cout': {'octets': 12}, 'capacite': 'morpion.jouer'
… [2034 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"FAMILLES\\|n_traces\\|traces_interaction\\|evaluer_politique\" tools/tests/interactions tools/interactions/modele_interlingua.py tools/interactions/parcours_interlingua.py tools/interactions/contrats_modules.py | head -80" … [66 caractères tronqués]`

  ```
tools/tests/interactions/test_corpus_interlingua.py:31:        t1 = CI.traces_interaction(5)
tools/tests/interactions/test_corpus_interlingua.py:32:        t2 = CI.traces_interaction(5)
tools/tests/interactions/test_corpus_interlingua.py:85:        ti = CI.traces_interaction(15)
tools/tests/interactions/test_corpus_interlingua.py:89:        self.assertEqual(set(ti["tailles"]["par_famille"]), set(CI.FAMILLES))
tools/tests/interactions/test_modele_interlingua.py:107:        ti = C.traces_interaction(30)
tools/tests/interactions/test_modele_interlingua.py:115:        self.assertIn(r["acte"], M.FAMILLES)
tools/tests/interactions/test_modele_interlingua.py:133:        ev = C.traces_interaction(5)["traces"][0]["evenements"][0]
tools/interactions/modele_interlingua.py:52:FAMILLES = tuple(C.FAMILLES)
tools/interactions/modele_interlingua.py:337:        self.classes = list(FAMILLES)
tools/interactions/modele_interlingua.py:631:def evaluer_politique(seeds: tuple[int, ...] = (0, 1), n_traces: int = 30) -> dict:
tools/interactions/modele_interlingua.py:632:    ti = C.traces_interaction(n_traces)
tools/interactions/modele_interlingua.py:692:        "n_traces": n_traces, "n_train": len(train), "
… [699 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,180p' tools/interactions/parcours_interlingua.py && sed -n '420,480p' tools/interactions/contrats_modules.py", "description": "Inspect parcours and contrats usage of traces"}`

  ```
"""parcours_interlingua.py — I-7 : parcours intégral des 6 chantiers Interlingua.

Enchaîne C1 (objets neutres typés + annotations multiples), C2 (contrat des 6 surfaces),
C3 (corpus sémantique/actions/traces), C4 (encodeur/interpréteur/politique + projection),
C5 (socle, index, requête, projection, export-import exact, OntoWave) et C6 (proposition
→ qualification → exécution → audit → rejeu). Contrôles négatifs nommés intégrés ;
`mesurer()` rend un JSON strict (sans NaN) et vérifie le déterminisme sur 2 exécutions.
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys
import tempfile
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import adaptateur_fichiers as AF  # noqa: E402
from tools.interactions import boucle_verification as B  # noqa: E402
from tools.interactions import contrats_modules as CM  # noqa: E402
from tools.interactions import corpus_interlingua as C  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interlingua as IL  # noqa: E402
from tools.inte
… [9597 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/interactions/capacites.json", "description": "Read capabilities registry"}`

  ```
{
 "schema": "drave.capacites",
 "version": 1,
 "capacites": [
  {
   "id": "morpion.jouer",
   "domaine": "morpion",
   "verbe": "jouer",
   "synonymes": ["placer", "coup", "play", "joue"],
   "cible": "^case:[0-8]$",
   "parametres": {},
   "preconditions": [
    {"code": "partie_en_cours", "description": "la partie n'est pas terminée"},
    {"code": "case_vide", "description": "la case cible est vide"}
   ],
   "effets": [
    {"code": "pose_symbole", "verifiable": true}
   ],
   "permissions": ["partie.jouer"],
   "confirmation": false,
   "idempotente": false,
   "annulable": true
  },
  {
   "id": "maths.calculer",
   "domaine": "maths",
   "verbe": "calculer",
   "synonymes": ["evaluer", "compute", "calc"],
   "cible": "^formule:.+$",
   "parametres": {},
   "preconditions": [
    {"code": "formule_valide", "description": "la formule est dans le sous-ensemble LaTeX lu"}
   ],
   "effets": [
    {"code": "resultat_calcule", "verifiable": true}
   ],
   "permissions": ["maths.calculer"],
   "confirmation": false,
   "idempotente": true,
   "annulable": false
  },
  {
   "id": "traduction.traduire",
   "domaine": "traduction",
   "verbe": "traduire",
   "synonymes": ["translate
… [688 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import actions as A\ntests = [\n (\"  JOUER   case:0  \", \"commande-console\"),\n (\"jouer   case:0\", \"commande-console\"),\n (\"Jouer case:0\", \"commande-console\"),\n (\"jouer case:0 \" … [562 caractères tronqués]`

  ```
'  JOUER   case:0  ' True morpion.jouer None
'jouer   case:0' True morpion.jouer None
'Jouer case:0' True morpion.jouer None
'jouer case:0 ' True morpion.jouer None
http True morpion.jouer
http True morpion.jouer
http True morpion.jouer
http True morpion.jouer
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '116,168p' tools/interactions/actions.py", "description": "Read parameter validation implementation"}`

  ```
def valide_parametres(cap: dict, params: Any) -> dict:
    """Valide et normalise les paramètres selon le schéma de la capacité."""
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise Refus("PARAMETRE_INVALIDE", "parametres doit être un objet")
    declares = cap.get("parametres") or {}
    for cle in params:
        if cle not in declares:
            raise Refus("PARAMETRE_INCONNU",
                        f"paramètre inconnu pour {cap['id']} : {cle!r}")
    sortie: dict[str, Any] = {}
    for cle, schema in declares.items():
        if cle not in params:
            if schema.get("required"):
                raise Refus("PARAMETRE_MANQUANT",
                            f"paramètre manquant pour {cap['id']} : {cle!r}")
            continue
        valeur = params[cle]
        typ = schema.get("type", "str")
        if typ == "int":
            if isinstance(valeur, bool):
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier")
            try:
                valeur = int(valeur) if isinstance(valeur, (int, str)) else None
            except (TypeError, ValueError) as exc:
                raise Refus("PARAMETRE_INV
… [1236 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def documents_formats_robustes\" -A 80 tools/interactions/corpus_interactions.py && grep -n \"SYNONYM\\|LEXIQUE\\|classe-a\\|classe-b\\|classe-c\" -n tools/interactions/corpus_interactions.py | head -60", "description": "In … [46 caractères tronqués]`

  ```
82:def documents_formats_robustes(n: int = 60) -> list[dict]:
83-    """60 documents déterministes, 3 classes équilibrées (20 chacune), 5 folds stratifiés."""
84-    classes = list(VOCABS_CLASSES)
85-    if n % len(classes) != 0 or (n // len(classes)) % 5 != 0:
86-        raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")
87-    par_classe = n // len(classes)
88-    docs = []
89-    for i in range(n):
90-        classe = classes[i // par_classe]
91-        vocab = VOCABS_CLASSES[classe]
92-        idx = i % par_classe
93-        docs.append({
94-            "type": "document",
95-            "titre": f"Document {i} {vocab[idx % len(vocab)]}",
96-            "paragraphes": [" ".join(vocab[(idx + j) % len(vocab)] for j in range(6)),
97-                            " ".join(vocab[(idx * 3 + j) % len(vocab)] for j in range(5))],
98-            "liste": [vocab[(idx + 2) % len(vocab)]] if idx % 2 == 0 else [],
99-            "_classe": classe,
100-            "_fold": idx % 5,
101-        })
102-    return docs
103-
104-
105-def _corps(d: dict) -> dict:
106-    return {k: v for k, v in d.items() if not k.startswith("_")}
107-
108-
109-def mesurer_robustesse(n: int
… [3449 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/interactions/corpus_interactions.py", "description": "Read start of corpus_interactions"}`

  ```
#!/usr/bin/env python3
"""corpus_interactions.py — I07 : corpus multi-formats/actions et sondes de neutralité.

Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats
(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,
`requete-http`, `evenement-ui`), des paires équivalentes et des paires négatives. Les sondes
sont des Naïve Bayes déterministes (`sondes.py`) sur des features du **corps** ; le découpage
est **par document** (8 train / 4 test) pour ne pas mesurer la mémorisation.

- **sonde de format** (corps → format) : doit être au **hasard** ;
- **sonde de classe** (corps → classe lexicale) : doit **réussir** ;
- **contrôles négatifs** : étiquettes de classe inversées → la sonde de classe chute ;
  format injecté dans le corps → la sonde de format réussit (le contrôle attrape la fuite).
Fiche : [`I07-corpus-sondes.md`](../../docs/pilotage/backlog/I07-corpus-sondes.md).

Usage :
  python3 -m tools.interactions.corpus_interactions --porte
  python3 -m tools.interactions.corpus_interactions --mesure reports/i07-corpus-interactions.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
… [3961 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,180p' tools/interactions/sondes.py", "description": "Read probe feature extraction"}`

  ```
"""sondes.py — les sondes déterministes du programme I (neutralité et informativité).

Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :

- **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
  **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
- **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
  **réussir** — sinon le corps a détruit le sens.

Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
d'un document.
"""
from __future__ import annotations

import math
import re
import unicodedata
from typing import Callable, Iterable

_MOT = re.compile(r"[a-z0-9_]+")


def mots_texte(texte: str) -> list[str]:
    """Tonalise simplement : minuscules, accents retirés, mots alphanumériques."""
    t = unicodedata.normalize("NFKD", str(texte))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return _MOT.findall(t)


def featu
… [2758 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import formats as F\nfrom tools.interactions import corpus_interactions as CI\nd=CI.documents_formats_robustes(60)[0]\nc=CI._corps(d)\nfor fid in F.formats_ids():\n    print('---',fid)\n    p … [122 caractères tronqués]`

  ```
--- console-texte
TITRE: Document 0 alpha
PARAGRAPHE: alpha beta gamma delta epsilon zeta
PARAGRAPHE: alpha beta gamma delta epsilon
ITEM: gamma

--- html
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Document 0 alpha</title></head>
<body>
<h1>Document 0 alpha</h1>
<p>alpha beta gamma delta epsilon zeta</p>
<p>alpha beta gamma delta epsilon</p>
<ul>
<li>gamma</li>
</ul>
</body>
</html>

--- json-rsn
{"liste":["gamma"],"paragraphes":["alpha beta gamma delta epsilon zeta","alpha beta gamma delta epsilon"],"titre":"Document 0 alpha","type":"document"}

--- markdown
# Document 0 alpha

> alpha beta gamma delta epsilon zeta

> alpha beta gamma delta epsilon

- gamma

--- xml
<?xml version="1.0" encoding="utf-8"?>
<document><titre>Document 0 alpha</titre><paragraphes><p>alpha beta gamma delta epsilon zeta</p><p>alpha beta gamma delta epsilon</p></paragraphes><liste><item>gamma</item></liste></document>

--- csv
type,valeur
TITRE,Document 0 alpha
PARAGRAPHE,alpha beta gamma delta epsilon zeta
PARAGRAPHE,alpha beta gamma delta epsilon
ITEM,gamma
  ```

### 🤖 Assistant

⏵ Ajout des briques stratifiées, ambiguïté et traces enrichies

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "3. `traces_interaction(n=30)` : traces déterministes via `interaction.Session`\n   (demande → clarification/confirmation → exécution/refus/annulation) ; événements\n   rejouables  … [1839 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite : applique les ajouts C3c directement dans les 4 fichiers autorisés (fonctions stratifiées/ambiguïté/traces n=60 + tests + rapport/JSON), lance le test, puis rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Ajout des variantes bruitées contrôlées et du split stratifié

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "CLASSES = (\"classe-a\", \"classe-b\", \"classe-c\")\nNB_FOLDS = 5\nSEEDS_DEFAUT = (0, 1, 2)\nCHUTE_MIN = 0.40\nCLASSE_MIN = 0.85\nNEG_MAX = 0.60  # tolérance d'échantillonnage pa … [422 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "# --------------------------------------------------------------------------- 2. actions\n\ndef corpus_actions() -> dict:", "new_string": "def _synonymes_classe(classe: str) -> di … [6245 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "# --------------------------------------------------------------------------- 3. traces\n\nFAMILLES = (\"execution\", \"confirmation\", \"clarification\", \"refus\", \"annulation\ … [12575 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "def traces_interaction(n: int = 30) -> dict:\n    \"\"\"Traces déterministes rejouables ; rejeu identique, rejeu altéré différent.\"\"\"\n    if n < 1:\n        raise ValueError(\ … [5694 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Enrichissement de `mesurer()` et du JSON strict

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "def mesurer(seeds: tuple[int, ...] = SEEDS_DEFAUT, n: int = 60, n_traces: int = 30) -> dict:\n    \"\"\"Mesure agrégée JSON strict (sans NaN) : tailles, fuite, chutes, temps.\"\"\ … [8871 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification rapide des mesures et calibrage des contrôles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, time\nfrom tools.interactions import corpus_interlingua as CI\nt0=time.perf_counter()\nm=CI.mesurer(seeds=(0,1,2))\nprint('temps', round(time.perf_counter()-t0,3))\nprint('controles globaux', m['control … [906 caractères tronqués]`

  ```
temps 1.181
controles globaux {'semantique': True, 'actions': True, 'actions_stratifiees': True, 'ambiguite': True, 'traces': True}
strat {'n_exemples': 84, 'splits': {'train': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 'dev': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 'test': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]}, 'fuite': 0, 'doublons': 0, 'tailles': {'exemples': 84, 'par_split': {'train': 28, 'dev': 28, 'test': 28}, 'par_action': {'0': 6, '1': 6, '2': 6, '3': 6, '4': 6, '5': 6, '6': 6, '7': 6, '8': 9, '9': 9, '10': 9, '11': 9}, 'par_format': {'commande-console': 28, 'requete-http': 28, 'evenement-ui': 28}, 'par_variante': {'base': 36, 'surface': 36, 'params': 12}}, 'exactitude_capacite': 1.0, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 1.0, 'controles': {'fuite_zero': True, 'disjoints': True, 'toutes_actions_train_test': True, 'labels_presents': True, 'variantes_presentes': True, 'negatifs_tous': True, 'capacite_reussit': True, 'etiquettes_permutees_chutent': True}}
amb controles {'semantique': True, 'actions': True}
amb sem {'n_variantes_total': 1080, 'fuite': 0, 'gold_conserve': True, 'variantes_distinctes': True, 'bruit_moyenne': 1.0, 'bruit_min': 1.0, 'etiquettes_
… [1217 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour du CLI, des tests et du rapport

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", "old_string": "        print(f\"  actions : {ac['n_actions']} × 3 = {ac['n_surfaces']} exemples\"\n              f\" · splits {[len(ac['splits'][k]) for k in ('train', 'dev', 'test')]}\"\n       … [1665 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py", "old_string": "        self.assertEqual(m[\"semantique\"][\"n_surfaces_total\"], 1080)\n        self.assertEqual(m[\"actions\"][\"n_surfaces\"], 36)\n        self.assertEqual(m[\"trac … [6125 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py", "old_string": "        for split in (\"train\", \"dev\", \"test\"):\n            self.assertEqual(e1[\"splits\"][split], list(range(12)))\n            self.assertEqual(e1[\"tailles\"] … [316 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_corpus_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires et génération du JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_corpus_interlingua -v 2>&1 | tail -35 && python3 -m tools.interactions.corpus_interlingua --mesure reports/interlingua-corpus.json", "description": "Run corpus tests and regenera … [16 caractères tronqués]`

  ```
test_actions_12x3_et_negatifs (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_actions_12x3_et_negatifs) ... ok
test_actions_stratifiees_disjointes_toutes_actions (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_actions_stratifiees_disjointes_toutes_actions) ... ok
test_ambiguite_bruit_gold_conserve_et_negatifs (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_ambiguite_bruit_gold_conserve_et_negatifs) ... ok
test_controles_negatifs_chutent (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_controles_negatifs_chutent) ... ok
test_determinisme_deux_appels (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_determinisme_deux_appels) ... ok
test_folds_disjoints_fuite_zero (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_folds_disjoints_fuite_zero) ... ok
test_mesure_json_strict_et_tailles (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_mesure_json_strict_et_tailles) ... ok
test_mesure_nouvelles_sections_et_json_strict (tools.tests.interactions.test_corpus_interlingua.TestCorpusInterlingua.test_mes
… [1546 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour du rapport Markdown avec les nouveaux chiffres

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md", "content": "# Rapport — C3c : corpus/gold interlingua enrichi\n\n**Ligne** : C3c · **Module** : `tools/interactions/corpus_interlingua.py` · **Mesure** :\n`reports/interlingua-corpus.json` · **Test … [6082 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-corpus.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Validation par la porte Interlingua et contrôle git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time bash tools/porte-interlingua.sh 2>&1 | tail -25", "description": "Run Interlingua gate"}`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 75 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 10 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 75 tests, 5.80 s)
[stderr]

real	0m5,821s
user	0m5,669s
sys	0m0,207s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short", "description": "Check modified files only allowed"}`

  ```
M reports/interlingua-corpus.json
 M reports/interlingua-panini-hub.json
 M reports/interlingua-verification.json
 M reports/rapport-interlingua-corpus.md
 M reports/rapport-interlingua-panini-hub.md
 M reports/rapport-interlingua-verification.md
 M tools/interactions/boucle_verification.py
 M tools/interactions/corpus_interlingua.py
 M tools/interactions/panini_hub.py
 M tools/tests/interactions/test_boucle_verification.py
 M tools/tests/interactions/test_corpus_interlingua.py
 M tools/tests/interactions/test_panini_hub.py
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "C3c terminé. Ajouts dans corpus_interlingua.py : exemples_actions_stratifies() (84 ex. 28/28/28, 12 actions train/dev/test, variantes base36/surface36/params12, labels action/capacite/params, fuite=0, doublons=0, négatifs 11/11, sonde  … [1165 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Finalisation C3c et compte rendu

- Ajouts : `exemples_actions_stratifies()` (84 exemples 28/28/28, 12 actions dans chaque split, variantes base/surface/params, fuite=0, négatifs 11/11), bruit sémantique/actions (`corpus_semantique_bruite`, `corpus_actions_bruitees`, gold conservé), `traces_interaction(n=60)` (12/famille, 6 actes couverts, rejeu 60/60), `mesurer` enrichi (sections stratifiées/ambiguïté/traces, JSON strict, limites).
- Chiffres : sonde stratifiée 1.0 vs permutées 0.0 ; bruit sémantique 1080 variantes à 1.0, permutées 0.0 ; actions bruitées 72/72 gold conservé ; mesure ≈1.16 s.
- Tests : `test_corpus_interlingua` 11/11 OK (1.58 s) ; `porte-interlingua.sh` verte 75 tests (5.80 s).
- Limites : corpus synthétique, T15/B13 absents, gold mécanique/circulaire, variantes issues du registre fermé, acte « demande » omniprésent dans les traces.
- Fichiers : `corpus_interlingua.py`, `test_corpus_interlingua.py`, `rapport-interlingua-corpus.md`, `interlingua-corpus.json` ; note : `git status` montre aussi des modifications concurrentes hors périmètre non touchées par moi ; pas de commit.

